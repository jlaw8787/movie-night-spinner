/* Mystery night: cook a real film's menu without anyone knowing the film (rebuilt 26 Dec 2026 from the locked mock ups).
   - Surprise us all: even the cook doesn't know. I'm hosting: the host picks, guests only get the sealed menu link.
   - The sealed menu blacks out one word a dish. A peek shows its first letter and takes a point off every guess after it.
   - A clue comes out with each course: a very close picture, then wider and a quote, then the whole shot and a last line.
   - Guesses are sealed one each: 3 points at snacks, 2 at mains, 1 at dessert, never less than 1. The envelope tells who was right.
   - The cook's copy has the shopping and every method, scaled to the table, with the giveaways swapped out.
   Menus: data/mystery-src.txt, built and checked by scripts/build-mystery.cjs into data/mystery.json.
   Remembers on this phone only (rd-mystery, rd-mystery-seen). A guest link carries a short code, never the film's name.
   Loads after namefilm.js and uses app.js globals: FILMS, ESC, filmScore, isKidSafe, kidsMode, DIET, dietAF, dryFilm, planDish, ensureExact,
   shopTidy, shopLines, shopGroups, dishIngList, dishTimes, planMin, scaleStep, stepTimed, degC, baseOf, baseG, USUAL, mountModal, dismissModal,
   addHistory, goView, replay, toMenu, startShow, seeWholeMenu, sfx, fanfare, goatEvent, TMDB_POSTERS, DATA_V. */
(function () {
  'use strict';
  const doc = document, IMG = 'https://image.tmdb.org/t/p/', byId = new Map(FILMS.map(f => [f.id, f])), btnEl = doc.getElementById('mysBtn');
  const kids = () => typeof kidsMode !== 'undefined' && !!kidsMode, still = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const poster = (id, w) => { const p = typeof TMDB_POSTERS !== 'undefined' && TMDB_POSTERS[id]; return p ? IMG + (w || 'w500') + p : '' };
  const count = (p, t) => { try { goatEvent('mystery/' + p, 'Mystery night: ' + t) } catch (e) { } };
  const play = n => { try { n === 'win' ? fanfare() : sfx[n] && sfx[n]() } catch (e) { } };
  const plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;

  /* ---------- what this phone remembers: tonight's envelope, and which films have been done ---------- */
  let T = null, seen = [];
  try { T = JSON.parse(localStorage.getItem('rd-mystery') || 'null'); seen = JSON.parse(localStorage.getItem('rd-mystery-seen') || '[]'); localStorage.removeItem('mns-mystery') } catch (e) { }
  if (T && !byId.has(T.id)) T = null;
  const save = () => { try { T ? localStorage.setItem('rd-mystery', JSON.stringify(T)) : localStorage.removeItem('rd-mystery'); localStorage.setItem('rd-mystery-seen', JSON.stringify(seen.slice(-200))) } catch (e) { } light() };
  function light() { if (!btnEl) return; btnEl.textContent = T ? 'Your mystery night' : 'Mystery night'; btnEl.classList.toggle('on', !!T) }

  /* ---------- the menus ---------- */
  let D = null, loading = null, R = null;
  const load = () => D ? Promise.resolve(D) : loading || (loading = fetch('data/mystery.json' + (window.DATA_V && DATA_V.mystery ? '?v=' + DATA_V.mystery : ''))
    .then(r => { if (!r.ok) throw 0; return r.json() }).then(j => D = j).catch(e => { loading = null; throw e }));
  /* what tonight's table eats: 1 vegetarian, 2 no alcohol. A guest link carries the host's, so both read the same menu */
  const flags = () => (typeof DIET !== 'undefined' && DIET.veg ? 1 : 0) + (typeof dietAF === 'function' && dietAF() ? 2 : 0);
  let guestFlags = null;
  function dishes(r) {
    const fl = guestFlags == null ? flags() : guestFlags, veg = fl & 1, af = fl & 2 || (typeof dryFilm === 'function' && dryFilm(byId.get(r.id)));
    return r.d.filter(x => !(veg && x.meat && !x.v) && !(af && (x.o || 0) & (veg && x.meat ? 2 : 1))).map(x => { let t = [x.p, x.l]; if (veg && x.meat) t = x.v; if (af && x.wet && x.a && (x.k === 'd' || !(veg && x.meat))) t = x.a; return { n: x.n, k: x.k, h: x.h, w: x.w, p: t[0], l: t[1] } });
  }
  const pool = () => D.filter(r => byId.has(r.id) && (!kids() || isKidSafe(byId.get(r.id))) && dishes(r).some(x => x.k === 'm'));
  const HEAD = { s: 'To begin', m: 'Mains', w: 'Dessert', d: 'From the bar' }, COURSE = ['Snacks', 'Mains', 'Dessert'];

  /* ---------- the guest link: four letters that say nothing. Film number, diet and a pinch of salt, stirred by a prime ---------- */
  const P = 1048573, MUL = 48271, AZ = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  const inv = (() => { let [a, b, x, y] = [MUL, P, 1, 0]; while (b) { const q = Math.floor(a / b);[a, b] = [b, a - q * b];[x, y] = [y, x - q * y] } return (x % P + P) % P })();
  const code = () => { let n = D.indexOf(R) + 1000 * flags() + 4000 * (T.salt || 0), o = ''; n = (n + 7) * MUL % P; for (let i = 0; i < 4; i++) { o += AZ[n % 32]; n = Math.floor(n / 32) } return o };
  function decode(c) { let n = 0; for (const ch of [...c.toUpperCase()].reverse()) { const i = AZ.indexOf(ch); if (i < 0) return null; n = n * 32 + i } n = n * inv % P - 7; const i = n % 1000, r = D[i]; return n >= 0 && r && byId.has(r.id) && c.length === 4 ? { r, fl: Math.floor(n / 1000) % 4 } : null }
  const site = () => globalThis.REEL_SITE && globalThis.REEL_APP ? globalThis.REEL_SITE.replace(/\/?$/, '/') : location.origin + location.pathname.replace(/index\.html$/, '');

  /* ---------- a night ---------- */
  let dlg = null, view = 'home', tab = 'shop', armed = '', note = '', turn = null, pick = null, end = null;
  function start(mode, id) {
    let r = id && D.find(x => x.id === id);
    if (!r) { let p = pool().filter(x => !seen.includes(x.id)); if (!p.length) { seen = seen.filter(i => !pool().some(x => x.id === i)); p = pool() } r = p[Math.floor(Math.random() * p.length)] }
    const keep = again || T || {}; again = null; tab = 'shop'; R = r; T = { id: r.id, mode, course: 0, peeks: [], people: keep.people ? keep.people.map(p => ({ n: p.n })) : [], serves: keep.serves || (typeof USUAL !== 'undefined' ? USUAL : 4), ticks: {}, salt: Math.floor(Math.random() * 250) };
    count(mode === 'host' ? 'host' : 'surprise', mode === 'host' ? 'host picked a film' : 'surprise us all');
  }
  const worth = c => Math.max(1, 3 - (c == null ? T.course : c) - T.peeks.length);
  const left = () => T.people.filter(p => !p.g);

  /* ---------- the cook's copy: real recipes under the sealed names ---------- */
  function kitchen() {
    const f = byId.get(R.id), r2 = f._r2 && f._r2.dishes; if (!r2) return null;
    const k = T.serves / (f._r2.serves || 4), swap = (n, t) => { for (const q of R.f || []) if (q[0] === n && t.startsWith(q[1])) t = q[2]; for (const q of R.j || []) if (q[0] === n) t = t.replace(q[1], q[2]).trim(); return t };
    const list = dishes(R).map(x => {
      const d0 = r2[x.n]; if (!d0) return null; let d = planDish(f, d0); if (d.blocked) d = d0;
      d = Object.assign({}, d, { n: x.p, steps: (d.steps || []).map(s => Object.assign({}, s, { text: swap(x.n, s.text) })).filter(s => s.text), ingredients: (d.ingredients || []).map(i => { let t = i.item; for (const q of R.i || []) if (q[0] === x.n) t = t.replace(q[1], q[2]); return t === i.item ? i : Object.assign({}, i, { item: t }) }) });
      return { x, d };
    }).filter(Boolean);
    const groups = shopGroups({ s: [], m: [], w: [], d: [], shopping: shopTidy(shopLines(list.map(({ d }) => ({ d, k })))) });
    const how = list.map(({ x, d }) => { let t = null; try { t = dishTimes(d, k) } catch (e) { } return { x, time: t ? ['Prep ' + planMin(t.prep || 5), t.cook ? 'cook ' + planMin(t.cook) : '', t.wait ? planMin(t.wait) + ' waiting' : ''].filter(Boolean).join(', ') : '', ahead: /ahead|day|chill|keep|hour|airtight/i.test(d.make_ahead || '') ? d.make_ahead : '',
      ing: dishIngList(d, k), steps: (d.ingredients || []).filter(baseOf).map(i => baseOf(i).step(baseG(i.q, i) * k, i)).concat(d.steps.map(s => degC(stepTimed(scaleStep(s.text, k), s.min)))) } });
    return { groups, how };
  }

  /* ---------- the picture: one still, three distances ---------- */
  function shot() {
    const im = dlg.querySelector('.mysn-shot'), c = T ? T.course : 0; if (!im || !R) return; const on = view === 'clue' || view === 'guess'; im.hidden = !on; if (!on) return;
    if (im.dataset.s !== R.s) { im.dataset.s = R.s; im.classList.remove('up'); dlg.querySelector('.mysn').style.setProperty('--g', R.g); im.onload = () => { im.classList.add('up'); aim(false) }; im.onerror = () => im.classList.add('lost'); im.src = IMG + 'w1280' + R.s }
    im.alt = ['Clue: a very close piece of a scene from the film', 'Clue: the same scene from further back', 'Clue: the whole scene'][c]; aim(true);
  }
  let pan = null;
  function aim(move) {
    const im = dlg && dlg.querySelector('.mysn-shot'); if (!im || im.hidden) return; const w = dlg.clientWidth, h = dlg.clientHeight, c = T.course, wide = w > 700, base = Math.max(w, h * 16 / 9);
    const W = Math.max(base, w / [wide ? .3 : .15, wide ? .55 : .27, 1][c]), H = W * 9 / 16, [x, y] = [R.z, R.m, [R.x, 50]][c], at = px => Math.min(0, Math.max(w - W, w / 2 - W * px / 100)), ty = Math.min(0, Math.max(h - H, h * .42 - H * y / 100));
    const tr = px => `translate(${at(px).toFixed(1)}px,${ty.toFixed(1)}px)`; if (pan) { pan.cancel(); pan = null }
    im.style.transition = move && !still() ? '' : 'none'; im.style.width = W + 'px'; im.style.height = H + 'px'; im.style.transform = tr(x);
    /* the last clue is the whole scene: a phone only fits a slice, so it pans across once and settles */
    if (c === 2 && view === 'clue' && W > w * 1.15 && !still() && im.animate && im.classList.contains('up')) pan = im.animate([{ transform: tr(x) }, { transform: tr(0), offset: .22 }, { transform: tr(100), offset: .78 }, { transform: tr(x) }], { duration: 11000, easing: 'ease-in-out', delay: 900 });
  }

  /* ---------- screens ---------- */
  const b = (a, t, cls) => `<button type="button" class="mysn-b${cls ? ' ' + cls : ''}" data-a="${a}">${t}</button>`;
  const big = (a, t, s, cls) => `<button type="button" class="mysn-big${cls ? ' ' + cls : ''}" data-a="${a}"><b>${t}</b><span>${s}</span></button>`;
  const ENV = '<svg viewBox="0 0 326 222" aria-hidden="true"><rect width="326" height="222" rx="6" fill="#ecdcb6"/><path d="M0 222 130 104M326 222 196 104" stroke="#c6ab78" stroke-width="1.5"/><path d="M0 4Q0 0 4 0H322Q326 0 326 4L163 128Z" fill="#dfc997" stroke="#bfa26a" stroke-width="1.5"/></svg>';
  const OPEN = '<svg class="mysn-open" viewBox="0 0 390 212" aria-hidden="true"><path d="M14 14 195 124 376 14V206H14Z" fill="#ecdcb6"/><path d="M14 14 195 124 376 14" fill="none" stroke="#bfa26a" stroke-width="1.5"/><path d="M14 206 162 104M376 206 228 104" stroke="#c6ab78" stroke-width="1.5"/><g transform="translate(150 136) rotate(-18)"><path d="M6-42A42 42 0 0 0 6 42L-3 18 9 3-5-15Z" fill="#a11722" stroke="#7c0f19" stroke-width="5"/></g><g transform="translate(240 138) rotate(20)"><path d="M-6-42A42 42 0 0 1-6 42L-15 18-3 3-17-15Z" fill="#a11722" stroke="#7c0f19" stroke-width="5"/></g></svg>';
  const paper = guest => `<div class="mysn-paper"><div class="mysn-pin"><div class="mysn-ph"><h1>Chez Redacted</h1><p>Kitchen open. Film closed.</p></div>${['s', 'm', 'w', 'd'].map(k => { const l = dishes(R).filter(x => x.k === k); return l.length ? `<section><h2>${HEAD[k]}</h2>${l.map(x => {
    const up = !guest && T.peeks.includes(x.n), bar = `<span class="mysn-dn">${up ? `<i>${x.h}</i>` : ''}<s style="width:${(up ? x.w - 1 : x.w) * 11}px"></s><span>${ESC(x.p)}</span></span><span class="mysn-dl">${ESC(x.l)}</span>`;
    return guest || up ? `<div class="mysn-dish">${up ? `<span class="sr">Starts with ${x.h}.</span>` : ''}${bar}</div>` : `<button type="button" class="mysn-dish" data-peek="${x.n}" aria-label="Blacked out word, ${ESC(x.p)}. ${ESC(x.l)} Peek at one letter">${bar}</button>` }).join('')}</section>` : '' }).join('')}</div><b class="mysn-stamp">Sealed</b></div>`;
  const chips = () => T.people.map((p, i) => `<li><span>${ESC(p.n)}</span><button type="button" data-drop="${i}" aria-label="Take ${ESC(p.n)} off the table">×</button></li>`).join('');
  const nameField = (t) => `<form class="mysn-add" data-f="name"><input id="mnName" type="text" maxlength="14" placeholder="${t}" aria-label="${t}" autocomplete="off" autocapitalize="words" enterkeyhint="done"><button type="submit">Add</button></form>`;

  const SCREENS = {
    home() {
      return `<div class="mysn-env">${ENV}<b class="mysn-seal">?</b></div><div class="mysn-foot"><h1 class="mysn-t">Mystery night</h1><p class="mysn-sub">Dinner's served. The film's a secret.</p>
        ${big('us', 'Surprise us all', "Even the cook doesn't know the film.")}${big('host', "I'm hosting", 'You pick. Guests only get the sealed menu.', 'dark')}
        <p class="mysn-fine">Real menu, real recipes. One clue with every course.</p></div>`;
    },
    pick() {
      return `<div class="mysn-head"><h1 class="mysn-t two">Pick the film</h1><p class="mysn-sub">Keep a straight face.</p></div><ul class="mysn-grid">${pool().slice().sort((p, q) => p.id.replace(/^The /, '').localeCompare(q.id.replace(/^The /, ''))).map(r => `<li><button type="button" data-pick="${ESC(r.id)}"><img src="${poster(r.id, 'w185')}" alt="" loading="lazy" width="185" height="278"><span>${ESC(byId.get(r.id).title)}</span></button></li>`).join('')}</ul>`;
    },
    table() {
      return `<div class="mysn-head"><h1 class="mysn-t two">Who's eating?</h1><p class="mysn-sub">${T.mode === 'host' ? "Everyone but you. You know too much." : 'Names go on the place cards for scoring.'}</p></div>
        <div class="mysn-step"><span>Cooking for</span><button type="button" data-a="less" aria-label="One less">−</button><b aria-live="polite">${T.serves}</b><button type="button" data-a="more" aria-label="One more">+</button></div>
        <div><ul class="mysn-chips">${chips()}</ul>${T.people.length < 8 ? nameField(T.people.length ? 'Next name' : 'First name') : '<p class="mysn-fine">Eight is a full table.</p>'}</div>
        <div class="mysn-acts">${b('seal', T.people.length ? 'Seal the envelope' : 'Skip the names')}<p class="mysn-fine">You can add people on the night too.</p></div>`;
    },
    menu() {
      return `${paper()}<div class="mysn-acts stick"><p class="mysn-say" role="status">${note || (T.peeks.length ? `Peeked ${T.peeks.length === 1 ? 'once' : T.peeks.length + ' times'}. Right guesses are worth ${T.peeks.length} less.` : 'Tap a black bar to peek at one letter.')}</p>
        ${b('clue', T.course || T.dealt ? 'Back to the clue' : 'Snacks are out')}<div class="mysn-two">${b('cook', "Cook's copy", 'ghost')}${b('send', 'Send to guests', 'ghost')}</div><div class="mysn-links"><button type="button" data-a="swap">${armed === 'swap' ? 'Tap again to swap it' : T.mode === 'host' ? 'Pick another film' : 'Different menu'}</button><button type="button" data-a="off">${armed === 'off' ? 'Tap again to call it off' : 'Call it off'}</button></div></div>`;
    },
    cook() {
      const K = kitchen(); if (!K) return `<div class="mysn-head"><h1 class="mysn-t two">Cook's copy</h1><p class="mysn-sub">The recipes didn't load. Check your connection and try again.</p></div><div class="mysn-acts">${b('cook', 'Try again')}${b('menu', 'Back to the menu', 'ghost')}</div>`;
      const all = K.groups.flatMap(g => g[1]), got = all.filter(x => T.ticks[x]).length;
      return `<div class="mysn-head"><h1 class="mysn-t two">Cook's copy</h1><p class="mysn-sub">For ${T.serves}. ${T.mode === 'host' ? 'Safe to leave on the bench.' : "Safe to read. It won't tell you."}</p></div>
        <div class="mysn-tabs" role="tablist"><button type="button" role="tab" aria-selected="${tab === 'shop'}" data-tab="shop">Shopping</button><button type="button" role="tab" aria-selected="${tab === 'how'}" data-tab="how">Methods</button></div>
        ${tab === 'shop' ? `<div class="mysn-list"><p class="mysn-prog" id="mnProg">${got} of ${all.length} in the trolley</p>${K.groups.map(([g, l]) => `<h2>${ESC(g)}</h2><ul>${l.map(x => `<li><label><input type="checkbox" data-t="${ESC(x)}"${T.ticks[x] ? ' checked' : ''}><span>${ESC(x)}</span></label></li>`).join('')}</ul>`).join('')}</div>`
          : `<div class="mysn-how">${K.how.map(({ x, time, ahead, ing, steps }) => `<details><summary><span class="mysn-hk">${HEAD[x.k]}</span><b>${ESC(x.p[0].toUpperCase() + x.p.slice(1))}</b><span>${ESC(time)}</span></summary>${ahead ? `<p class="mysn-ahead">${ESC(ahead.replace(/\.?$/, '.'))}</p>` : ''}<h3>You need</h3><ul>${ing.map(i => `<li>${ESC(i)}</li>`).join('')}</ul><h3>Method</h3><ol>${steps.map(s => `<li>${ESC(s)}</li>`).join('')}</ol></details>`).join('')}</div>`}
        <div class="mysn-acts stick"><p class="mysn-say" role="status">${note}</p>${tab === 'shop' ? b('list', 'Send the shopping list') : ''}${b('menu', 'Back to the menu', tab === 'shop' ? 'ghost' : '')}</div>`;
    },
    clue() {
      const c = T.course;
      return `<div class="mysn-head left"><h1 class="mysn-t two">${COURSE[c]}</h1><p class="mysn-sub">${['One very close clue.', 'The shot pulls back. And somebody talks.', 'The whole picture. Last chance.'][c]}</p></div>
        <div class="mysn-acts">${dlg.querySelector('.mysn-shot.lost') ? '<p class="mysn-say">The picture needs a connection. The words still count.</p>' : ''}${c >= 1 ? `<p class="mysn-q${c === 2 ? ' sm' : ''}">"${ESC(R.q)}"</p>` : ''}${c === 2 ? `<p class="mysn-tag">${ESC(R.t)}</p>` : ''}
        ${left().length || !T.people.length ? b('guess', `I know it, ${plural(worth(), 'point')}`) : '<p class="mysn-say">Everyone has sealed a guess.</p>'}${c < 2 ? b('next', ['No idea. Bring the mains', 'No idea. Bring dessert'][c], 'ghost') : b('open', 'Open the envelope', left().length || !T.people.length ? 'ghost' : '')}
        <div class="mysn-links"><button type="button" data-a="menu">See the menu</button></div></div>`;
    },
    guess() {
      const p = T.people[turn], n = left();
      return `<div class="mysn-head"><h1 class="mysn-t two">Who's calling it?</h1><p class="mysn-sub">Guess early, score more.</p></div>
        <ul class="mysn-cards">${T.people.map((q, i) => `<li><button type="button" data-turn="${i}" class="mysn-pc${i === turn && !q.g ? ' on' : ''}"${q.g ? ' disabled' : ''}><b>${ESC(q.n)}</b><span>${q.g ? 'Called it at ' + COURSE[q.c].toLowerCase() : i === turn ? 'Your turn' : 'Still thinking'}</span>${q.g ? `<i aria-label="${plural(q.p, 'point')} if right">${q.p}</i>` : ''}</button></li>`).join('')}</ul>
        <div class="mysn-acts">${p && !p.g ? `<form data-f="guess"><label for="mnGuess" class="mysn-ask">${ESC(p.n)}, what's the film?</label><div class="mysn-field"><div class="mysn-sug" id="mnSug" role="listbox" aria-label="Films" hidden></div><input id="mnGuess" type="text" placeholder="Type it. No peeking." role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="mnSug" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="done"></div><p class="mysn-say" role="status">${note}</p>${b('lock', `Seal it for ${plural(worth(), 'point')}`)}</form>` : `<p class="mysn-say" role="status">${note || (T.people.length ? (n.length ? 'Tap your place card.' : 'All sealed. Nobody say a word.') : 'Put your name on a place card first.')}</p>`}
        ${(!p || p.g) && T.people.length < 8 ? nameField(T.people.length ? 'Someone new?' : 'Your name') : ''}${b('clue', 'Back to the clue', 'ghost')}</div>`;
    },
    reveal() {
      const f = byId.get(R.id), ps = end.people, top = Math.max(0, ...ps.map(p => p.g === R.id ? p.p : 0)), win = ps.filter(p => p.g === R.id && p.p === top), rest = ps.filter(p => !win.includes(p)), names = win.map(p => ESC(p.n)), who = names.length > 1 ? names.slice(0, -1).join(', ') + ' and ' + names[names.length - 1] : names[0];
      return `<div class="mysn-out"><img class="mysn-pv" src="assets/menu-previews/${slug(R.id)}.jpg" alt="" onerror="this.remove()"><img class="mysn-po" src="${poster(R.id)}" alt="${ESC(f.title)} poster">${OPEN}</div>
        <div class="mysn-foot"><h1 class="mysn-t film${f.title.length > 26 ? ' xs' : f.title.length > 14 ? ' sm' : ''}">${ESC(f.title)}</h1><p class="mysn-sub">${ESC(R.r)}</p>
        ${ps.length ? `<div class="mysn-win"><div><b>${win.length ? `${who} ${win.length > 1 ? 'tie' : 'wins'}` : 'Nobody got it'}</b><span>${win.length ? `Knew it at ${COURSE[win[0].c].toLowerCase()}` : 'The kitchen wins'}</span></div>${win.length ? `<i aria-label="${plural(top, 'point')}">+${top}</i>` : ''}</div>${rest.length ? `<ul class="mysn-rest">${rest.map(p => `<li><b>${ESC(p.n)}</b><span>${p.g ? `${ESC(byId.has(p.g) ? byId.get(p.g).title : p.g)}${p.g === R.id ? `, +${p.p}` : ''}` : 'Never called it'}</span></li>`).join('')}</ul>` : ''}` : ''}
        ${b('show', 'Lights down, start the show')}<div class="mysn-two">${b('real', 'See the real menu', 'ghost')}${b('again', 'Set up another', 'ghost')}</div></div>`;
    },
    guest() {
      return `<p class="mysn-inv">You're invited to a mystery night</p>${paper(true)}<div class="mysn-acts stick"><p class="mysn-say">Come hungry. Guess the film at the table.</p>${b('look', 'Have a look around Reel Dinner', 'ghost')}</div>`;
    },
    lost() { return `<div class="mysn-env">${ENV}<b class="mysn-seal">?</b></div><div class="mysn-foot"><h1 class="mysn-t two">That invite's not right</h1><p class="mysn-sub">Ask the cook to send the link again.</p>${b('own', T ? 'Back to your mystery night' : 'Set up your own mystery night')}</div>` }
  };
  function go(v, keep) { view = v; if (!keep) { note = ''; armed = '' } if (T && !end && ['table', 'menu', 'clue', 'guess'].includes(v)) { T.step = v === 'guess' ? 'clue' : v; save() } render(); const i = dlg.querySelector('.mysn-in'); if (!keep) { i.scrollTop = 0; const h = i.querySelector('h1'); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }) } } }
  function render() { if (!dlg) return; const i = dlg.querySelector('.mysn-in'); i.className = 'mysn-in ' + view; dlg.dataset.v = view; dlg.querySelector('.mysn').dataset.c = T ? T.course : 0; i.innerHTML = SCREENS[view](); sug = []; at = -1; dlg.classList.remove('kb'); dlg.querySelector('.mysn').removeAttribute('style'); if (R) dlg.querySelector('.mysn').style.setProperty('--g', R.g); shot() }

  /* ---------- typing a guess ---------- */
  let sug = [], at = -1;
  function suggest(i) {
    const q = i.value; pick = null; sug = q.trim() ? FILMS.map(f => [filmScore(q, f), f]).filter(([s, f]) => s >= 0 && (!kids() || isKidSafe(f))).sort((x, y) => x[0] - y[0] || x[1].title.length - y[1].title.length || x[1].year - y[1].year).slice(0, dlg.classList.contains('kb') ? 3 : 4).map(x => x[1]) : []; at = -1;
    const l = dlg.querySelector('#mnSug'); l.innerHTML = sug.map((f, n) => `<button type="button" role="option" id="mnO${n}" tabindex="-1" aria-selected="false" data-g="${ESC(f.id)}"><span>${ESC(f.title)}</span><small>${f.year}</small></button>`).join(''); l.hidden = !sug.length; i.setAttribute('aria-expanded', String(!!sug.length)); i.removeAttribute('aria-activedescendant'); toField();
  }
  function choose(id) { const f = byId.get(id), i = dlg.querySelector('#mnGuess'), l = dlg.querySelector('#mnSug'); if (!f || !i) return; i.value = f.title; pick = id; l.hidden = true; sug = []; i.setAttribute('aria-expanded', 'false'); i.blur(); const k = dlg.querySelector('[data-a=lock]'); if (k) setTimeout(() => k.focus({ preventScroll: true }), 80) }
  /* a typed name only counts when it is clearly one film: the whole title, or the only match */
  const clear = q => { const n = s => s.toLowerCase().replace(/^the /, '').replace(/[^a-z0-9]+/g, ''), hit = FILMS.filter(f => n(f.title) === n(q)); return hit.length === 1 ? hit[0].id : sug.length === 1 ? sug[0].id : null };
  function lock() {
    const i = dlg.querySelector('#mnGuess'), p = T.people[turn]; if (!p || p.g) return; const id = pick || (i.value.trim() && clear(i.value));
    if (!id) { note = i.value.trim() ? 'Tap the film in the list so we know which one.' : 'Type a film first.'; const s = dlg.querySelector('.mysn-say'); s.textContent = note; i.focus(); return }
    Object.assign(p, { g: id, c: T.course, p: worth() }); pick = null; play('clunk'); count('guess', 'sealed a guess'); note = `Sealed. Pass the phone${left().length ? '' : ' back to the cook'}.`; turn = null; save(); go('guess', true); dlg.querySelector('.mysn-in').scrollTop = 0;
  }
  const toField = () => { const i = doc.activeElement, s = dlg && dlg.querySelector('.mysn-in'); if (dlg && dlg.classList.contains('kb') && i && s.contains(i)) { const r = i.getBoundingClientRect(), l = dlg.querySelector('#mnSug'), h = s.getBoundingClientRect(); s.scrollTop += r.bottom - h.bottom + 14; if (l && !l.hidden) { const t = l.getBoundingClientRect().top; if (t < h.top + 6) { while (sug.length > 1 && l.getBoundingClientRect().top < h.top + 6) { sug.pop(); l.lastElementChild.remove() } } } } };
  function sizer() {
    if (!dlg) return; const v = window.visualViewport, h = v ? v.height : innerHeight, a = doc.activeElement, kb = !!(v && innerHeight - v.height > 130 && a && a.tagName === 'INPUT' && a.type === 'text' && dlg.contains(a)); dlg.classList.toggle('kb', kb);
    const m = dlg.querySelector('.mysn'); m.style.height = kb ? h + 'px' : ''; m.style.top = kb ? (v.offsetTop || 0) + 'px' : ''; if (kb) toField();
  }

  /* ---------- sending things ---------- */
  async function share(title, text, done) {
    try { if (typeof REEL !== 'undefined' && REEL.share && await REEL.share({ title, text })) return done('Sent.'); if (navigator.share) { await navigator.share({ title, text }); return done('Sent.') } } catch (e) { if (e && e.name === 'AbortError') return }
    try { await navigator.clipboard.writeText(text); done('Copied. Paste it in a message.') } catch (e) { done(title === 'Mystery night' ? text.split('\n').pop() : "Couldn't share from here.") }
  }
  const tell = t => { note = t; const s = dlg && dlg.querySelector('.mysn-say'); if (s) s.textContent = t };
  const arm = (k, fn) => { if (armed === k) { armed = ''; return fn() } armed = k; render(); const e = dlg.querySelector(`[data-a=${k}]`); if (e) e.focus({ preventScroll: true }) };
  function leave(fn) { const f = byId.get(R.id); dismissModal(dlg); fn(f) }

  const ACT = {
    home: () => { T = null; end = null; save(); go('home') }, us: () => { start('us'); go('table') }, host: () => go('pick'),
    own: () => { guestFlags = null; R = T && D.find(r => r.id === T.id); go(T && R ? T.step || 'menu' : 'home') },
    less: () => { T.serves = Math.max(1, T.serves - 1); save(); render(); dlg.querySelector('[data-a=less]').focus() }, more: () => { T.serves = Math.min(60, T.serves + 1); save(); render(); dlg.querySelector('[data-a=more]').focus() },
    seal: () => { play('clunk'); go('menu') }, menu: () => go('menu'),
    async cook() { note = ''; const m = R; await ensureExact(byId.get(R.id)); if (dlg && R === m) go('cook') },
    list() { const K = kitchen(); share('Mystery night shopping', `Mystery night shopping, serves ${T.serves}\n` + K.groups.map(([g, l]) => [g, l.filter(x => !T.ticks[x])]).filter(g => g[1].length).map(([g, l]) => `\n${g}\n${l.map(x => '- ' + x).join('\n')}`).join('\n'), tell) },
    send() { count('link', 'sent the sealed menu'); share('Mystery night', `You're invited to a mystery night.\nDinner's served. The film's a secret.\nHere's the menu:\n${site()}?mystery=${code()}`, tell) },
    swap: () => arm('swap', () => { if (!seen.includes(T.id)) seen.push(T.id); if (T.mode === 'host') return go('pick'); start('us'); go('menu') }), off: () => arm('off', () => ACT.home()),
    clue: () => { T.dealt = 1; turn = null; go('clue') }, next: () => { T.course = Math.min(2, T.course + 1); play('beep'); go('clue') },
    guess: () => { const n = left(); turn = n.length === 1 ? T.people.indexOf(n[0]) : null; go('guess') }, lock,
    open() { end = T; if (!seen.includes(T.id)) seen.push(T.id); T = null; save(); count('reveal', 'opened the envelope'); play('win'); go('reveal') },
    show: () => leave(f => { addHistory(f); goView('wheel', true); replay(f, true).then(() => toMenu()); setTimeout(() => startShow(f), still() ? 0 : 300) }),
    real: () => leave(f => { try { setView('wheel') } catch (e) { } addHistory(f); replay(f); toMenu(); seeWholeMenu(f, btnEl) }),
    again: () => { const people = end.people.map(p => ({ n: p.n })), serves = end.serves; end = null; T = null; save(); again = { people, serves }; go('home') }, look: () => dismissModal(dlg)
  };
  let again = null;

  async function open(link) {
    if (dlg) return; const from = doc.activeElement; css();
    try { await load() } catch (e) { const s = doc.getElementById('status'); if (s) s.textContent = "Mystery night couldn't load. Check your connection and try again."; return }
    if (dlg) return; end = null; guestFlags = null; again = null; turn = null; R = T && D.find(r => r.id === T.id); if (T && !R) { T = null; save() } view = T ? T.step || 'menu' : 'home';
    if (link) { const g = decode(link); if (g) { R = g.r; guestFlags = g.fl; view = 'guest'; count('guest', 'opened an invite') } else view = 'lost' }
    dlg = doc.createElement('dialog'); dlg.className = 'mysnd'; dlg.setAttribute('aria-label', 'Mystery night');
    dlg.innerHTML = '<div class="mysn"><div class="mysn-bg" aria-hidden="true"></div><img class="mysn-shot" alt="" hidden><div class="mysn-shade" aria-hidden="true"></div><button type="button" class="x mysn-x" aria-label="Close">×</button><div class="mysn-in"></div></div>';
    dlg.querySelector('.mysn-x').onclick = () => dismissModal(dlg);
    dlg.addEventListener('click', e => {
      const q = s => e.target.closest(s); let x;
      if (x = q('[data-g]')) return choose(x.dataset.g);
      if (x = q('[data-pick]')) { start('host', x.dataset.pick); return go('table') }
      if (x = q('[data-drop]')) { T.people.splice(+x.dataset.drop, 1); save(); return render() }
      if (x = q('[data-turn]')) { turn = +x.dataset.turn; note = ''; go('guess', true); const f = dlg.querySelector('#mnGuess'); if (f) f.focus({ preventScroll: true }); return }
      if (x = q('[data-tab]')) { tab = x.dataset.tab; note = ''; render(); return dlg.querySelector(`[data-tab=${tab}]`).focus({ preventScroll: true }) }
      if (x = q('[data-peek]')) { const n = +x.dataset.peek; if (armed === 'p' + n) { armed = ''; note = ''; T.peeks.push(n); save(); play('beep'); render() } else if (T.peeks.length >= 3) tell('Three peeks is the limit.'); else { armed = 'p' + n; tell('Tap it again to peek. Everyone\'s guesses are worth a point less.') } return }
      if (x = q('[data-a]')) { if (x.dataset.a === 'lock') e.preventDefault(); const a = ACT[x.dataset.a]; if (a) a() }
    });
    dlg.addEventListener('submit', e => { e.preventDefault(); if (e.target.dataset.f === 'guess') return lock(); const i = dlg.querySelector('#mnName'), n = i.value.trim().slice(0, 14); if (!n) return i.focus(); if (T.people.some(p => p.n.toLowerCase() === n.toLowerCase())) { i.value = ''; i.placeholder = `${n} is already here`; return } T.people.push({ n }); save(); if (view === 'guess') { turn = T.people.length - 1; note = ''; go('guess', true); const g = dlg.querySelector('#mnGuess'); if (g) g.focus({ preventScroll: true }) } else { render(); const f = dlg.querySelector('#mnName'); if (f) { f.focus({ preventScroll: true }); setTimeout(sizer, 0) } } });
    dlg.addEventListener('change', e => { const k = e.target.dataset.t; if (!k) return; if (e.target.checked) T.ticks[k] = 1; else delete T.ticks[k]; save(); const a = [...dlg.querySelectorAll('[data-t]')]; dlg.querySelector('#mnProg').textContent = `${a.filter(x => x.checked).length} of ${a.length} in the trolley` });
    dlg.addEventListener('input', e => { if (e.target.id === 'mnGuess') suggest(e.target) });
    dlg.addEventListener('mousedown', e => { if (e.target.closest('#mnSug')) e.preventDefault() });
    dlg.addEventListener('keydown', e => { if (e.target.id !== 'mnGuess') return; const n = sug.length; if (/^Arrow(Up|Down)$/.test(e.key) && n) { e.preventDefault(); at = (at + (e.key === 'ArrowDown' ? 1 : n - 1 + (at < 0))) % n; dlg.querySelectorAll('#mnSug [role=option]').forEach((o, i) => o.setAttribute('aria-selected', String(i === at))); e.target.setAttribute('aria-activedescendant', 'mnO' + at) } else if (e.key === 'Enter' && at >= 0 && n) { e.preventDefault(); choose(sug[at].id) } });
    dlg.addEventListener('focusin', () => setTimeout(sizer, 60)); dlg.addEventListener('focusout', () => setTimeout(sizer, 60));
    const v = window.visualViewport, rs = () => aim(false); if (v) { v.addEventListener('resize', sizer); v.addEventListener('scroll', sizer) } addEventListener('resize', rs);
    doc.body.append(dlg); mountModal(dlg, '.mysn-x', from, () => { if (v) { v.removeEventListener('resize', sizer); v.removeEventListener('scroll', sizer) } removeEventListener('resize', rs); if (pan) pan.cancel(); pan = null; dlg = null; guestFlags = null; light() });
    render(); const h = dlg.querySelector('h1'); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }) } count('open', 'opened'); if (R) ensureExact(byId.get(R.id));
  }

  let styled = false;
  function css() { if (styled) return; styled = true; const l = doc.createElement('style'); l.textContent = CSS_TEXT; doc.head.append(l) }
  const CSS_TEXT = `@font-face{font-family:'Cormorant Garamond';font-style:normal;font-weight:300 700;font-display:swap;src:url(assets/fonts/files/cormorant-garamond-74db058fe0.woff2) format('woff2')}
@font-face{font-family:'Cormorant Garamond';font-style:italic;font-weight:300 700;font-display:swap;src:url(assets/fonts/files/cormorant-garamond-52ea38a7d8.woff2) format('woff2')}
dialog.mysnd{padding:0;background:#0d0508;overflow:hidden}dialog.mysnd::backdrop{background:#0d0508}
.mysn{position:fixed;left:0;right:0;top:0;height:100%;overflow:hidden;background:#0d0508;color:#f4ede3;font:400 17px/1.4 Jost,sans-serif;-webkit-text-size-adjust:100%;text-align:left}
.mysn *{box-sizing:border-box}.mysn p,.mysn h1,.mysn h2,.mysn h3,.mysn ul,.mysn ol{margin:0;padding:0;list-style:none}.mysn [hidden]{display:none!important}.mysn h1:focus{outline:none}.mysn button{font-family:inherit}
.mysn-bg{position:absolute;inset:0;background:radial-gradient(320px 300px at 50% 26%,rgba(255,206,130,.3),rgba(13,5,8,.35) 72%,rgba(13,5,8,.78)),url(assets/hero/curtain.webp) 50% 0/cover}
[data-v=menu] .mysn-bg,[data-v=cook] .mysn-bg,[data-v=table] .mysn-bg,[data-v=pick] .mysn-bg,[data-v=guest] .mysn-bg{background:linear-gradient(rgba(13,5,8,.62),rgba(13,5,8,.82)),url(assets/hero/curtain.webp) 50% 0/cover}
[data-v=clue] .mysn-bg,[data-v=guess] .mysn-bg{background:radial-gradient(90% 60% at 60% 38%,var(--g,#7a1428),#0d0508 80%)}
.mysn-shot{position:absolute;left:0;top:0;max-width:none;object-fit:cover;opacity:0;transition:transform 1.6s cubic-bezier(.2,.7,.2,1),width 1.6s cubic-bezier(.2,.7,.2,1),height 1.6s cubic-bezier(.2,.7,.2,1),opacity .8s}
.mysn-shot.up{opacity:1}.mysn-shot.lost{display:none}
.mysn-shade{position:absolute;inset:0;pointer-events:none}
[data-v=home] .mysn-shade,[data-v=lost] .mysn-shade,[data-v=reveal] .mysn-shade{background:linear-gradient(rgba(13,5,8,0) 34%,rgba(13,5,8,.88) 58%,#0d0508 82%)}
[data-v=clue] .mysn-shade{background:linear-gradient(rgba(13,5,8,.84) 0,rgba(13,5,8,.2) 170px,rgba(13,5,8,0) 46%,rgba(13,5,8,.86) 72%,#0d0508 92%)}
[data-v=clue] .mysn[data-c="2"] .mysn-shade{background:linear-gradient(rgba(13,5,8,.84) 0,rgba(13,5,8,.2) 170px,rgba(13,5,8,0) 36%,rgba(13,5,8,.88) 60%,#0d0508 84%)}
[data-v=guess] .mysn-shade{background:linear-gradient(rgba(13,5,8,.8),rgba(13,5,8,.66) 40%,#0d0508 88%)}
.mysn-x{position:absolute;z-index:5;right:14px;top:max(12px,env(safe-area-inset-top));width:44px;height:44px;min-height:44px;padding:0;border:0;border-radius:50%;background:rgba(13,5,8,.72);box-shadow:inset 0 0 0 1px rgba(244,237,227,.35);color:#f4ede3;font:400 27px/1 Jost,sans-serif;cursor:pointer}
.mysn-in{position:absolute;z-index:2;inset:0;overflow:hidden auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;display:flex;flex-direction:column;gap:16px;width:100%;max-width:520px;margin:0 auto;padding:max(18px,env(safe-area-inset-top)) 20px max(18px,env(safe-area-inset-bottom))}
.mysn-in>*{flex:none}
.mysn-t{font:400 clamp(54px,17vw,72px)/.96 Anton,Impact,sans-serif;text-transform:uppercase;letter-spacing:0;color:#f4ede3;text-shadow:0 6px 30px rgba(0,0,0,.6);text-align:center;text-wrap:balance}
.mysn-t.two{font-size:clamp(38px,12vw,50px);line-height:1}
.mysn-sub{font-size:18px;line-height:1.35;font-weight:500;color:#f0e4d6;text-align:center;text-shadow:0 1px 8px #000;text-wrap:balance}
.mysn-fine{text-wrap:balance;font-size:15.5px;line-height:1.4;color:#d3c4b4;text-align:center}
.mysn-head{display:flex;flex-direction:column;gap:6px;padding:4px 44px 0}.mysn-head.left{padding:4px 52px 0 0}.mysn-head.left *{text-align:left}
.mysn-foot,.mysn-acts{margin-top:auto;display:flex;flex-direction:column;gap:12px}
.mysn-foot .mysn-sub{margin-bottom:6px}
.mysn-b{display:block;width:100%;min-height:54px;border:0;border-radius:27px;background:#d9a441;color:#1d1404;font:600 16px/1.15 Oswald,sans-serif!important;letter-spacing:.07em;text-transform:uppercase;padding:8px 12px;cursor:pointer;transition:transform .12s,background .15s}
.mysn-b:hover{background:#e6b552}.mysn-b:active,.mysn-big:active{transform:scale(.98)}
.mysn-b.ghost{min-height:50px;background:#1a0a0f;box-shadow:inset 0 0 0 1px #a88040;color:#f4ede3;font-size:15px!important}.mysn-b.ghost:hover{background:#2a1118}
.mysn button:focus-visible,.mysn label:focus-within{outline:3px solid #ffe3a1;outline-offset:2px}
.mysn-two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mysn-links{display:flex;justify-content:center;gap:8px 26px;flex-wrap:wrap}.mysn-links button{min-height:44px;border:0;background:none;color:#e8d9c8;font-size:16px;text-decoration:underline;text-decoration-color:#a88040;text-underline-offset:4px;cursor:pointer;padding:0 6px}
.mysn-big{text-align:left;border:0;border-radius:16px;background:#d9a441;color:#1d1404;padding:15px 18px;display:flex;flex-direction:column;gap:3px;cursor:pointer;transition:transform .12s}
.mysn-big b{font:400 27px/1.1 Anton,Impact,sans-serif;text-transform:uppercase}.mysn-big span{font-size:16px;font-weight:500;line-height:1.35}
.mysn-big.dark{background:#230d13;box-shadow:inset 0 0 0 1px #a88040;color:#f4ede3}.mysn-big.dark span{font-weight:400;color:#e4d8ca}
.mysn-env{position:relative;width:min(326px,84%,48vh);margin:clamp(24px,8vh,80px) auto 0;transform:rotate(-3deg);filter:drop-shadow(0 28px 34px rgba(0,0,0,.65));animation:mnIn .8s cubic-bezier(.2,1.1,.3,1)}
.mysn-env svg{display:block;width:100%;height:auto}@keyframes mnIn{from{transform:translateY(-70px) rotate(5deg);opacity:0}}
.mysn-seal{position:absolute;left:50%;top:55%;width:27%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:48% 52% 50% 50%/52% 49% 51% 48%;background:radial-gradient(circle at 36% 30%,#d8323f,#a11722 55%,#7c0f19);box-shadow:inset 0 0 0 7px rgba(90,8,16,.5),0 6px 12px rgba(50,15,0,.5);display:flex;align-items:center;justify-content:center;font:700 50px/1 "Cormorant Garamond",serif;color:#ffe2cf}
.mysn-paper{position:relative;transform:rotate(-.6deg);box-shadow:0 24px 60px rgba(0,0,0,.7);background:#f1e5cc url(assets/hero/paper.webp) center/420px;background-blend-mode:multiply;color:#1f120b;padding:9px;margin-top:4px}
.mysn-pin{border:1px solid #8a1a2c;padding:18px 16px 14px;display:flex;flex-direction:column;gap:15px}
.mysn-ph{text-align:center}.mysn-ph h1{font:700 clamp(37px,11.4vw,46px)/1 "Cormorant Garamond",serif;color:#1f120b;letter-spacing:0}.mysn-ph p{font:italic 600 19px/1.3 "Cormorant Garamond",serif;color:#7a1526;margin-top:4px}
.mysn-pin h2{font:600 15px/1 Oswald,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#8a1a2c;margin-bottom:3px}
.mysn-dish{display:flex;flex-direction:column;justify-content:center;gap:2px;width:100%;min-height:52px;padding:5px 0;border:0;background:none;color:#1f120b;text-align:left}
button.mysn-dish{cursor:pointer}.mysn-dn{font:700 22px/1.16 "Cormorant Garamond",serif}
.mysn-dn s{display:inline-block;height:19px;margin-right:7px;vertical-align:-3px;background:#17100c;transform:rotate(-.8deg);text-decoration:none}.mysn-dn i{font-style:normal;color:#a11722;font-size:25px;margin-right:3px}
.mysn-dl{font-size:15.5px;line-height:1.3;color:#463127}
.mysn-stamp{position:absolute;right:-6px;top:106px;transform:rotate(11deg);border:3px solid #b3182a;border-radius:4px;color:#b3182a;padding:5px 10px 4px;font:600 18px/1 Oswald,sans-serif;letter-spacing:.08em;text-transform:uppercase;background:#f1e5cc}
.mysn-acts.stick{position:sticky;bottom:calc(-1*max(18px,env(safe-area-inset-bottom)));z-index:3;margin:auto -20px calc(-1*max(18px,env(safe-area-inset-bottom)));padding:14px 20px max(10px,env(safe-area-inset-bottom));background:linear-gradient(rgba(13,5,8,0),rgba(13,5,8,.94) 16px,#0d0508);gap:9px}
.mysn-in.menu,.mysn-in.guest{padding-top:max(68px,calc(env(safe-area-inset-top) + 56px))}.mysn-in.menu .mysn-links{margin:-4px 0}
.mysn-say{text-align:center;font-size:16px;line-height:1.35;font-weight:500;color:#ffe3a1;text-shadow:0 1px 6px #000}.mysn-say:empty{display:none}
.mysn-inv{position:absolute;left:20px;right:70px;top:max(20px,calc(env(safe-area-inset-top) + 8px));font:400 20px/1.1 Anton,Impact,sans-serif;text-transform:uppercase;color:#ffd76a}
.mysn-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px 12px}.mysn-grid button{display:block;width:100%;border:0;background:none;padding:0;color:#f4ede3;font-size:15px;line-height:1.25;cursor:pointer;text-align:left}.mysn-grid img{display:block;width:100%;height:auto;aspect-ratio:2/3;object-fit:cover;border-radius:6px;background:#2a1118;margin-bottom:7px;box-shadow:0 10px 22px rgba(0,0,0,.5)}
.mysn-step{display:flex;align-items:center;gap:12px;padding:12px 14px 12px 18px;border-radius:16px;background:#230d13;box-shadow:inset 0 0 0 1px #6b4a2a;font-size:19px;font-weight:500}.mysn-step span{margin-right:auto}.mysn-step b{min-width:44px;text-align:center;font:400 34px/1 Anton,Impact,sans-serif;color:#ffd76a}.mysn-step button{width:48px;height:48px;border:0;border-radius:50%;background:#d9a441;color:#1d1404;font-size:28px;line-height:1;font-weight:500;cursor:pointer}
.mysn-chips{display:flex;flex-wrap:wrap;gap:10px}.mysn-chips:not(:empty){margin-bottom:12px!important}.mysn-chips li{display:flex;align-items:center;background:#f1e5cc url(assets/hero/paper.webp) center/300px;background-blend-mode:multiply;color:#1f120b;border-radius:3px;padding-left:14px;font:italic 600 25px/1 "Cormorant Garamond",serif}.mysn-chips button{width:44px;height:48px;border:0;background:none;color:#7a1526;font-size:22px;cursor:pointer}
.mysn-add{display:flex;gap:10px}.mysn-add button{flex:none;min-width:80px;border:0;border-radius:4px;background:#1a0a0f;box-shadow:inset 0 0 0 1px #a88040;color:#f4ede3;font:600 15px/1 Oswald,sans-serif;letter-spacing:.07em;text-transform:uppercase;cursor:pointer}
.mysn input[type=text]{display:block;width:100%;min-width:0;height:56px;border:0;border-radius:4px;margin:0;background:#fffaf0;color:#1f120b;padding:0 16px;font:500 19px/1.2 Jost,sans-serif;-webkit-appearance:none;appearance:none}.mysn input::placeholder{color:#6f5f50;opacity:1}.mysn input[type=text]:focus{outline:3px solid #d9a441;outline-offset:0}
.mysn-tabs{display:grid;grid-template-columns:1fr 1fr;border-radius:25px;background:#1a0a0f;box-shadow:inset 0 0 0 1px #a88040}.mysn-tabs button{min-height:48px;border:0;border-radius:24px;background:none;color:#f4ede3;font:600 15px/1 Oswald,sans-serif;letter-spacing:.07em;text-transform:uppercase;cursor:pointer}.mysn-tabs [aria-selected=true]{background:#d9a441;color:#1d1404}
.mysn-list,.mysn-how details{background:#f1e5cc url(assets/hero/paper.webp) center/420px;background-blend-mode:multiply;color:#1f120b;box-shadow:0 16px 40px rgba(0,0,0,.55)}
.mysn-list{padding:16px 18px 20px}.mysn-prog{font-weight:600;font-size:17px}.mysn-list h2{font:600 15px/1 Oswald,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#8a1a2c;margin:18px 0 2px}
.mysn-list li{border-bottom:1px solid rgba(122,84,40,.28)}.mysn-list label{display:flex;align-items:center;gap:12px;min-height:46px;padding:7px 0;cursor:pointer;font-size:17px;line-height:1.3}.mysn-list input{flex:none;width:24px;height:24px;margin:0;accent-color:#8a1a2c;color-scheme:light}.mysn-list input:checked+span{text-decoration:line-through;color:#6d594b}
.mysn-how{display:flex;flex-direction:column;gap:12px}.mysn-how summary{list-style:none;cursor:pointer;display:flex;flex-direction:column;gap:2px;padding:14px 46px 14px 18px;position:relative;font-size:15.5px;color:#463127}.mysn-how summary::-webkit-details-marker{display:none}.mysn-how summary::after{content:"+";position:absolute;right:18px;top:50%;margin-top:-17px;font:400 30px/34px Jost,sans-serif;color:#8a1a2c}.mysn-how [open] summary::after{content:"−"}
.mysn-how summary b{font:700 24px/1.12 "Cormorant Garamond",serif;color:#1f120b}.mysn-hk,.mysn-how h3{font:600 14px/1.2 Oswald,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#8a1a2c}.mysn-how details>:not(summary){margin:0 18px 12px}.mysn-how h3{margin-bottom:4px!important}.mysn-how ul li{font-size:16.5px;line-height:1.5}.mysn-how ol{counter-reset:s}.mysn-how ol li{counter-increment:s;position:relative;padding:0 0 10px 30px;font-size:17px;line-height:1.42}.mysn-how ol li::before{content:counter(s);position:absolute;left:0;top:1px;font:400 20px/1.15 Anton,Impact,sans-serif;color:#8a1a2c}.mysn-ahead{font-size:16px;font-weight:500;color:#5d2016}
.mysn-q{font-size:clamp(20px,5.8vw,24px);line-height:1.26;font-weight:500;color:#ffe98a;text-align:center;text-shadow:0 2px 4px #000,0 0 14px rgba(0,0,0,.85);text-wrap:balance}.mysn-q.sm{font-size:18px}
.mysn-tag{font:400 clamp(24px,7.2vw,30px)/1.15 Anton,Impact,sans-serif;text-transform:uppercase;text-align:center;text-wrap:balance;text-shadow:0 2px 10px #000}
.mysn-in.clue .mysn-links{margin:-6px 0}
.mysn-cards{display:grid;grid-template-columns:1fr 1fr;gap:26px 14px;padding-bottom:18px!important}.mysn-pc{position:relative;width:100%;min-height:118px;border:0;padding:32px 8px 18px;color:#1f120b;background:linear-gradient(rgba(122,84,40,.2) 24px,rgba(122,84,40,.45) 24px,transparent 25px),#f1e5cc url(assets/hero/paper.webp) center/320px;background-blend-mode:multiply;box-shadow:0 14px 26px rgba(0,0,0,.6);transform:rotate(-1.5deg);cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}
.mysn-cards li:nth-child(even) .mysn-pc{transform:rotate(1.4deg)}.mysn-pc.on{outline:3px solid #ffd76a}.mysn-pc:disabled{cursor:default;padding-bottom:30px}.mysn-pc b{font:italic 600 33px/1.05 "Cormorant Garamond",serif;overflow-wrap:anywhere}.mysn-pc span{font-size:15.5px;line-height:1.25;font-weight:500;color:#463127}
.mysn-pc i,.mysn-win i{font:400 21px/1 Anton,Impact,sans-serif;color:#ffe9dc;display:flex;align-items:center;justify-content:center;border-radius:48% 52% 50% 50%/52% 49% 51% 48%;background:radial-gradient(circle at 36% 30%,#d8323f,#a11722 55%,#7c0f19);box-shadow:inset 0 0 0 5px rgba(90,8,16,.5),0 5px 10px rgba(0,0,0,.5)}.mysn-pc i{position:absolute;left:50%;bottom:-22px;width:48px;height:48px;margin-left:-24px}
.mysn-ask{display:block;font:400 26px/1.1 Anton,Impact,sans-serif;text-transform:uppercase;text-align:center;margin-bottom:12px}.mysn-acts form{display:flex;flex-direction:column;gap:12px}.mysn-acts form.mysn-add{flex-direction:row}.mysn-acts form .mysn-ask{margin:0}
.mysn-field{position:relative}.mysn-sug{position:absolute;left:0;right:0;bottom:100%;background:#f6ecd6;color:#1f120b;border-radius:4px 4px 0 0;overflow:hidden;box-shadow:0 -14px 34px rgba(0,0,0,.6);z-index:3}.mysn-sug button{display:flex;align-items:center;justify-content:space-between;gap:14px;width:100%;min-height:50px;padding:7px 16px;border:0;border-bottom:1px solid #d8c7a4;background:none;color:inherit;font-size:18px;line-height:1.2;font-weight:500;text-align:left;cursor:pointer}.mysn-sug button[aria-selected=true],.mysn-sug button:hover{background:#fff6dd}.mysn-sug small{font-size:16px;color:#66564a}
.mysnd.kb .mysn-cards,.mysnd.kb .mysn-head,.mysnd.kb .mysn-step,.mysnd.kb form+.mysn-b,.mysnd.kb .mysn-acts>.mysn-b{display:none}.mysnd.kb .mysn-in{gap:10px;padding-bottom:12px}
.mysn-out{position:relative;height:clamp(210px,43vh,400px);width:min(100%,56vh);min-width:300px;margin:16px auto -26px}.mysn-po{position:absolute;left:4%;top:2%;height:86%;aspect-ratio:2/3;object-fit:cover;border-radius:4px;background:#1a0a0f;transform:rotate(-5deg);box-shadow:0 16px 44px rgba(0,0,0,.75);animation:mnUp .9s .15s cubic-bezier(.2,1.1,.3,1) both}.mysn-pv{position:absolute;right:4%;top:0;width:47%;max-height:92%;object-fit:cover;object-position:top;transform:rotate(6deg);box-shadow:0 16px 40px rgba(0,0,0,.7);animation:mnUp .9s cubic-bezier(.2,1.1,.3,1) both}@keyframes mnUp{from{translate:0 60%;opacity:0}}
.mysn-open{position:absolute;left:0;right:0;bottom:-16%;width:100%;height:auto;filter:drop-shadow(0 18px 26px rgba(0,0,0,.6))}
.mysn-in.reveal .mysn-foot{position:relative;z-index:1;padding-top:18px}.mysn-in.reveal .mysn-foot::before{content:"";position:absolute;z-index:-1;left:-20px;right:-20px;top:-56px;bottom:-20px;background:linear-gradient(rgba(13,5,8,0),rgba(13,5,8,.94) 62px,#0d0508 110px)}
.mysn-t.film{color:#ffe000;font-size:clamp(48px,15.6vw,66px)}.mysn-t.film.sm{font-size:clamp(34px,10.4vw,46px)}.mysn-t.film.xs{font-size:clamp(25px,7.4vw,34px);line-height:1.08}
.mysn-win{color:#1f120b;padding:13px 16px 13px 18px;display:flex;align-items:center;justify-content:space-between;gap:12px;transform:rotate(-1deg);background:#f1e5cc url(assets/hero/paper.webp) center/420px;background-blend-mode:multiply;box-shadow:0 10px 24px rgba(0,0,0,.5)}.mysn-win b{display:block;font:italic 600 34px/1.02 "Cormorant Garamond",serif}.mysn-win span{font-size:16px;font-weight:500;color:#463127}.mysn-win i{flex:none;width:58px;height:58px;font-size:25px}
.mysn-rest{display:flex;flex-direction:column;gap:4px;padding:2px 4px!important}.mysn-rest li{display:flex;justify-content:space-between;gap:16px;font-size:16.5px;line-height:1.35;color:#e4d8ca}.mysn-rest span{text-align:right}
@media (max-height:700px) and (max-width:699px){.mysn-in{gap:12px}.mysn-env{margin-top:18px;width:min(270px,40vh)}.mysn-t{font-size:52px}.mysn-foot,.mysn-acts{gap:10px}.mysn-big{padding:12px 16px}.mysn-big b{font-size:24px}.mysn-b{min-height:50px}.mysn-b.ghost{min-height:48px}.mysn-win{padding:10px 14px}.mysn-win b{font-size:29px}.mysn-win i{width:50px;height:50px;font-size:22px}.mysn-out{height:38vh}}
@media (min-width:700px){.mysn-in{padding-top:36px;padding-bottom:30px}.mysn-in.menu,.mysn-in.guest{padding-top:64px}.mysn-acts.stick{bottom:-30px;margin-bottom:-30px}.mysn-in.pick{max-width:860px}.mysn-grid{grid-template-columns:repeat(6,1fr)}.mysn-x{right:28px;top:24px}.mysn-in.clue{max-width:640px}.mysn-in.clue .mysn-head *{text-align:center}.mysn-in.clue .mysn-head{padding:0}.mysn-t{font-size:84px}.mysn-t.two{font-size:64px}.mysn-in.guess{max-width:600px}.mysn-bg,[data-v] .mysn-bg{background-size:auto,auto 100%}}
@media (prefers-reduced-motion:reduce){.mysn-shot,.mysn-b,.mysn-big{transition:none}.mysn-env,.mysn-po,.mysn-pv{animation:none}}`;

  if (btnEl) btnEl.addEventListener('click', () => open()); light();
  const u = new URLSearchParams(location.search), q = u.get('mystery');
  if (q) { u.delete('mystery'); try { history.replaceState(null, '', location.pathname + (u.toString() ? '?' + u : '')) } catch (e) { } open(q.replace(/[^A-Za-z0-9]/g, '').slice(0, 8)) }
  window.RDMystery = { open, load, decode, state: () => ({ T, R, view, end }) };
})();
