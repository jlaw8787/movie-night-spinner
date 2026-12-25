/* Name that film: the nightly guessing game in the cinema (26 Dec 2026, takes over from Trivia spin).
   One dish off a real menu, a still that starts out of focus, then a quote, then the cast and four tickets.
   - Points: 100 on the dish alone, 25 less for every clue. A wrong typed guess costs a take, three wrong and it's "Fin."
   - The last clue is one go at four tickets. Losing still counts for the streak: the point is coming back tomorrow.
   - Tonight's film is the same for everyone, turning over at midnight Brisbane time like the daily quiz. Kids' mode has its own run.
   - Play any film deals one of the other rounds, never tonight's, and no repeats until they have all come up. It never touches the streak.
   Rounds: data/name-film-src.txt, built and checked by scripts/build-namefilm.cjs into data/name-film.json.
   Remembers on this phone only (rd-namefilm). Nothing is sent anywhere.
   The focus pull is drawn on canvases, not a CSS blur: Safari draws CSS filters on cropped pictures wrong.
   Loads after quiz.js and uses app.js globals: FILMS, ESC, filmScore, isKidSafe, kidsMode, mountModal, dismissModal, sfx, fanfare,
   goatEvent, setView, replay, addHistory, toMenu, seeWholeMenu, TMDB_POSTERS, SERIES, DATA_V. */
(function () {
  'use strict';
  const doc = document, IMG = 'https://image.tmdb.org/t/p/', byId = new Map(FILMS.map(f => [f.id, f]));
  const DAY0 = Math.floor(Date.UTC(2026, 11, 26) / 864e5), today = () => Math.floor((Date.now() + 10 * 3600e3) / 864e5);
  const kids = () => typeof kidsMode !== 'undefined' && !!kidsMode, still = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const poster = id => { const p = typeof TMDB_POSTERS !== 'undefined' && TMDB_POSTERS[id]; return p ? IMG + 'w500' + p : '' };
  const count = (p, t) => { try { goatEvent('namefilm/' + p, 'Name that film: ' + t) } catch (e) { } };
  const play = n => { try { n === 'win' ? fanfare() : sfx[n] && sfx[n]() } catch (e) { } };

  /* ---------- what this phone remembers ---------- */
  let S = { days: {}, cur: null, seen: [], best: 0, played: 0 };
  try { S = Object.assign(S, JSON.parse(localStorage.getItem('rd-namefilm') || '{}')) } catch (e) { }
  const saveS = () => { try { const d = today(); for (const k of Object.keys(S.days)) if (parseInt(k, 10) < d - 400) delete S.days[k]; localStorage.setItem('rd-namefilm', JSON.stringify(S)) } catch (e) { } };
  const dayKey = (d, k) => (d == null ? today() : d) + (k ? 'k' : '');
  function streak() { const k = kids(); let d = today(), n = 0; if (!S.days[dayKey(d, k)]) d--; while (S.days[dayKey(d, k)]) { n++; d-- } return n }

  /* ---------- the rounds ---------- */
  let D = null, loading = null;
  const load = () => D ? Promise.resolve(D) : loading || (loading = fetch('data/name-film.json' + (window.DATA_V && DATA_V.namefilm ? '?v=' + DATA_V.namefilm : ''))
    .then(r => { if (!r.ok) throw 0; return r.json() }).then(j => { D = j.filter(r => byId.has(r.id)); if (!D.length) throw 0; return D }).catch(e => { loading = null; throw e }));
  const pool = k => k ? D.filter(r => isKidSafe(byId.get(r.id))) : D;
  const roundFor = (d, k) => { const p = pool(k), n = d - DAY0; return p[((n % p.length) + p.length) % p.length] };
  const rnd = seed => { let s = seed >>> 0 || 1; return () => (s = (s * 16807) % 2147483647) / 2147483647 };
  const num = () => Math.max(1, today() - DAY0 + 1);

  let G = null, R = null, dlg = null, view = 'home', from = null;
  const pts = c => Math.max(0, Math.min(100, 100 - 25 * ((c || G.clue) - 1) + (G && G.free ? 25 : 0)));
  function tickets() {
    /* the same four in the same order all night for everyone; kids' mode never prints a film it wouldn't show */
    const k = G.kids, ok = R.w.filter(id => byId.has(id) && (!k || isKidSafe(byId.get(id)))), r = rnd([...R.id].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 2147483647, 7));
    if (ok.length < 3) for (const x of pool(k)) if (ok.length < 3 && x.id !== R.id && !ok.includes(x.id)) ok.push(x.id);
    const t = [R.id, ...ok.slice(0, 3)]; for (let i = 3; i > 0; i--) { const j = Math.floor(r() * (i + 1));[t[i], t[j]] = [t[j], t[i]] } return t;
  }
  function begin(kind) {
    const k = kids();
    if (kind === 'daily') {
      const key = dayKey(null, k), c = S.cur;
      R = roundFor(today(), k); G = { id: R.id, kind, key, kids: k, clue: 1, wrong: [] };
      if (c && c.key === key && c.id === R.id) Object.assign(G, { clue: c.clue, wrong: c.wrong || [], free: c.free });
      else count('daily', 'started tonight\'s film');
      S.cur = G; saveS();
    } else {
      const tn = roundFor(today(), k).id; let p = pool(k).filter(r => r.id !== tn && !S.seen.includes(r.id));
      if (!p.length) { S.seen = S.seen.filter(id => !pool(k).some(r => r.id === id)); p = pool(k).filter(r => r.id !== tn) }
      R = p[Math.floor(Math.random() * p.length)]; G = { id: R.id, kind: 'any', kids: k, clue: 1, wrong: [] }; count('any', 'played another film');
    }
    go('play');
  }
  function finish(ok) {
    G.ok = ok; G.p = ok ? pts() : 0; G.done = true; S.played++; if (ok) S.best = Math.max(S.best, G.p);
    if (G.kind === 'daily') { S.days[G.key] = { p: G.p, c: G.clue, w: G.wrong.length, ok: ok ? 1 : 0 }; S.cur = null; count(ok ? 'daily-won' : 'daily-missed', ok ? 'got tonight\'s film' : 'missed tonight\'s film') }
    if (!S.seen.includes(G.id)) S.seen.push(G.id); saveS(); card(); play(ok ? 'win' : 'clunk'); go(ok ? 'won' : 'missed');
  }
  const near = id => (typeof SERIES !== 'undefined' ? SERIES : []).some(s => { const l = s.release || s.films || []; return l.includes(id) && l.includes(G.id) });
  function guess(id) {
    if (!G || G.done || G.wrong.includes(id)) return;
    if (id === G.id) return finish(true);
    G.wrong.push(id); if (G.kind === 'daily') saveS();
    if (G.clue >= 4 || G.wrong.length >= 3) return finish(false);
    const f = byId.get(id), left = 3 - G.wrong.length;
    G.said = near(id) ? `So close. Right series, wrong film.` : [`Cut! Not ${f.title}.`, `Not ${f.title}. Back to one.`][(G.wrong.length - 1) % 2];
    G.said += left === 1 ? ' Last take.' : '';
    play('clunk'); render(); const s = dlg.querySelector('.nf-say'); if (s && !still()) s.classList.add('shake'); focusField(true);
  }
  function nextClue() {
    G.clue++; G.said = '';
    if (G.clue === 2 && noPic) { G.free = 1; G.said = "No picture, so that clue's free." }
    if (G.kind === 'daily') saveS(); play(G.clue === 4 ? 'print' : 'beep'); render(); focusField();
  }

  /* ---------- the picture: four steps of focus on canvases, then the real still ---------- */
  let shown = '', noPic = false, small = null;
  function boxBlur(px, w, h, r) {
    /* three box passes read as a true soft focus; edges hold their colour so nothing goes dark round the outside */
    const t = new Uint8ClampedArray(px.length), n = 2 * r + 1;
    for (let pass = 0; pass < 3; pass++) for (const [a, b, W, H, sx, sy] of [[px, t, w, h, 4, w * 4], [t, px, h, w, w * 4, 4]])
      for (let y = 0; y < H; y++) for (let c = 0; c < 3; c++) {
        const o = y * sy + c; let sum = a[o] * (r + 1); for (let i = 1; i <= r; i++) sum += a[o + Math.min(i, W - 1) * sx];
        for (let x = 0; x < W; x++) { b[o + x * sx] = sum / n; sum += a[o + Math.min(x + r + 1, W - 1) * sx] - a[o + Math.max(x - r, 0) * sx] }
      }
  }
  /* a dark still is lifted before it goes out of focus, so the clue is a shape and not a black hole */
  function gainFor(im, f) {
    const c = doc.createElement('canvas'); c.width = 64; c.height = 36; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0, 64, 36);
    const a = x.getImageData(Math.max(0, Math.min(37, Math.round(64 * f / 100 - 13))), 4, 27, 28).data; let s = 0; for (let i = 0; i < a.length; i += 4) s += .3 * a[i] + .59 * a[i + 1] + .11 * a[i + 2];
    return Math.max(1, Math.min(2.1, 104 / (s / (a.length / 4) + 1)));
  }
  function drawLevel(im, r, gain) {
    const c = doc.createElement('canvas'), w = 640, h = Math.round(640 * im.naturalHeight / im.naturalWidth); c.width = w; c.height = h;
    const x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, w, h);
    const d = x.getImageData(0, 0, w, h), a = d.data; if (gain > 1.04) for (let i = 0; i < a.length; i++) a[i] = 255 * (1 - Math.pow(1 - a[i] / 255, gain)); for (let i = 3; i < a.length; i += 4) a[i] = 255; boxBlur(a, w, h, r); for (let i = 3; i < a.length; i += 4) a[i] = 255; x.putImageData(d, 0, 0); return c;
  }
  const RAD = [13, 6, 3, 1];
  function picture() {
    const pic = dlg.querySelector('.nf-pic'), r = view === 'home' ? roundFor(today(), kids()) : R; if (!r) return;
    const lit = view === 'won' || view === 'missed', hideTonight = view === 'home' || view === 'play' || view === 'share', lvl = view === 'play' ? G.clue - 1 : 0;
    pic.dataset.f = r.f; pic.style.setProperty('--z', lit ? 1 : [1.3, 1.2, 1.12, 1.07][lvl]);
    if (shown !== r.s) {
      shown = r.s; noPic = false; small = null; pic.innerHTML = ''; pic.style.background = `radial-gradient(90% 60% at 60% 38%, ${r.g}, #0d0508 78%)`;
      const im = new Image(), want = r.s; im.crossOrigin = 'anonymous';
      im.onload = () => {
        if (shown !== want || !dlg) return;
        try {
          small = im; im._g = gainFor(im, r.f); RAD.forEach((q, i) => { const c = drawLevel(im, q, im._g); c.className = 'nf-l'; c.dataset.l = i; pic.append(c) });
          const bk = dlg.querySelector('.nf-back'), c = drawLevel(im, 24, im._g); bk.replaceChildren(c); aim();
        } catch (e) { noPic = true; small = null }
        focusTo(pic);
      };
      im.onerror = () => { if (shown === want) noPic = true }; im.src = IMG + 'w300' + r.s;
    }
    /* the full picture is only fetched once it is needed or nearly needed, and never named as the answer */
    if ((lit || (view === 'play' && G.clue > 1)) && !pic.querySelector('img')) { const b = new Image(); b.className = 'nf-l'; b.alt = ''; b.decoding = 'async'; b.src = IMG + 'w1280' + r.s; b.onload = () => focusTo(pic); pic.append(b) }
    pic.dataset.want = lit ? 'full' : hideTonight ? String(lvl) : '0'; focusTo(pic);
  }
  /* point the crop at the part of the still that matters, whatever shape the screen is */
  function aim() {
    if (!dlg) return; const pic = dlg.querySelector('.nf-pic'), w = pic.clientWidth, h = pic.clientHeight; if (!w || !h) return;
    const seen = Math.min(1, w / (h * 16 / 9)), p = seen >= .99 ? .5 : Math.max(0, Math.min(1, (pic.dataset.f / 100 - seen / 2) / (1 - seen))); dlg.querySelector('.nf').style.setProperty('--fx', (p * 100).toFixed(1) + '%');
  }
  function focusTo(pic) {
    aim();
    const w = pic.dataset.want, full = pic.querySelector('img'), ready = full && full.complete && full.naturalWidth;
    pic.querySelectorAll('.nf-l').forEach(e => e.classList.toggle('on', w === 'full' ? (ready ? e === full : e.dataset.l === '3') : e.dataset.l === w));
  }

  /* ---------- the big word behind the poster: the same trick as the front stage, so any title fits ---------- */
  const SMALL = new Set('the a an of and in at on to for with from my your part vol'.split(' '));
  function bigWord(t) {
    if (R.t) return R.t;
    const w = t.replace(/[:.,!?]/g, ' ').split(/\s+/).filter(Boolean), keep = w.filter(x => !SMALL.has(x.toLowerCase()) && !/^\d+$/.test(x)), p = keep.length ? keep : w;
    let b = p.reduce((a, x) => x.replace(/[^A-Za-z]/g, '').length > a.replace(/[^A-Za-z]/g, '').length ? x : a, p[0]).replace(/'s$/i, '');
    const all = t.replace(/[:.,!?]/g, '').trim(); if (b.replace(/[^A-Za-z]/g, '').length < 6 && all.length <= 12) b = all; return b;
  }
  /* the film's own colour, lifted until it reads on the dark stage */
  function ink(hex) {
    const n = parseInt(hex.slice(1), 16); let r = (n >> 16) / 255, g = (n >> 8 & 255) / 255, b = (n & 255) / 255; const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn; let h = 0, l = (mx + mn) / 2;
    if (d) h = mx === r ? ((g - b) / d + 6) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; const s = d ? d / (1 - Math.abs(2 * l - 1)) : 0;
    return `hsl(${Math.round(h * 60)} ${Math.round(s < .08 ? 0 : Math.max(.62, s) * 100)}% ${Math.round(Math.max(.58, Math.min(.68, l)) * 100)}%)`;
  }

  /* ---------- screens ---------- */
  const go = v => { view = v; render(); const b = dlg.querySelector('.nf-in'); b.scrollTop = 0; const h = b.querySelector('h1,h2'); if (h && v !== 'play') { h.tabIndex = -1; h.focus({ preventScroll: true }) } else if (v === 'play') focusField() };
  const fine = () => matchMedia('(pointer: fine)').matches;
  function focusField(keep) { const f = dlg.querySelector('#nfGuess'); if (f && (fine() || (keep && dlg.classList.contains('kb')))) f.focus({ preventScroll: true }) }
  const nextIn = () => { const ms = 864e5 - ((Date.now() + 10 * 3600e3) % 864e5), h = Math.floor(ms / 3600e3), m = Math.max(1, Math.floor(ms % 3600e3 / 60e3)); return h ? `${h}h ${m}m` : `${m}m` };
  const clues = c => c === 1 ? 'From the dish alone' : `In ${c} clues`;
  const nights = n => `${n} night${n === 1 ? '' : 's'} running`;
  const docket = (o) => `<div class="nf-dk${o.cls ? ' ' + o.cls : ''}"><div class="nf-paper">${o.top ? `<div class="nf-dt"><span>${o.top[0]}</span><span>${o.top[1]}</span></div>` : ''}<p class="nf-dn">${ESC(o.name)}</p><p class="nf-dx">${ESC(o.line)}</p></div>${o.stamp ? `<b class="nf-stamp">${o.stamp}</b>` : ''}</div>`;
  function week() {
    const k = kids(), t = today(), dow = (new Date(t * 864e5).getUTCDay() + 6) % 7;
    return `<ol class="nf-week" aria-label="This week">${['M', 'T', 'W', 'T', 'F', 'S', 'S'].map((d, i) => { const n = t - dow + i, on = !!S.days[dayKey(n, k)], now = i === dow; return `<li class="${on ? 'on' : ''}${now ? ' now' : ''}"><i></i><span aria-hidden="true">${now ? 'Today' : d}</span><span class="sr">${['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][i]}: ${on ? 'played' : now ? 'not played yet' : i > dow ? 'to come' : 'missed'}</span></li>` }).join('')}</ol>`;
  }
  const btn = (id, t, cls) => `<button type="button" class="nf-b${cls ? ' ' + cls : ''}" data-a="${id}">${t}</button>`;

  const SCREENS = {
    home() {
      const d = S.days[dayKey(null, kids())], n = streak(), mid = S.cur && S.cur.key === dayKey(null, kids()), f = d && byId.get(roundFor(today(), kids()).id);
      return `<div class="nf-sign"><div class="nf-board"><img src="assets/hero/palace-1000.webp" alt=""><span aria-hidden="true">${d ? 'ALL DONE' : "WHAT'S ON?"}</span></div></div>
        <div class="nf-home"><h1>Name that film</h1>
        ${d ? `<p class="nf-done">${d.ok ? `You got <b>${ESC(f.title)}</b> for <b>${d.p} points</b>.` : `Tonight's was <b>${ESC(f.title)}</b>. It got away.`}<br>Next film in ${nextIn()}.</p>`
          : `<ul class="nf-rules"><li>Start with the dish. Guess it for 100 points.</li><li>Each clue costs you 25.</li><li>Three wrong takes and it's over.</li></ul>`}
        <div class="nf-run"><p class="nf-gold">${n ? nights(n) : 'Start a streak tonight'}</p>${week()}</div>
        <div class="nf-acts">${d ? btn('any', 'Play another film') + btn('back', "See tonight's result", 'ghost') : btn('daily', mid ? "Finish tonight's film" : "Play tonight's film") + btn('any', 'Play any film', 'ghost')}</div></div>`;
    },
    play() {
      const c = G.clue, last = c >= 4;
      return `<div class="nf-left">${docket({ top: ['ORDER UP', G.kind === 'daily' ? 'NO. ' + num() : 'TABLE ?'], name: '1 x ' + R.d, line: R.x })}</div>
        <div class="nf-clues">${c >= 3 ? `<p class="nf-sub">"${ESC(R.q)}"</p>` : ''}${last ? `<p class="nf-cast">${R.c.map(x => `<span>${ESC(x)}</span>`).join(' ')}</p>` : ''}</div>
        <div class="nf-ctl">${last ? `<h2 class="nf-pick">Pick a ticket. One go.</h2><div class="nf-tix">${tickets().map(id => `<button type="button" class="nf-t${G.wrong.includes(id) ? ' void' : ''}" style="${byId.get(id).title.length > 38 ? 'font-size:14.5px' : byId.get(id).title.length > 20 ? 'font-size:17px' : ''}" data-g="${ESC(id)}"${G.wrong.includes(id) ? ' disabled' : ''}><span>${ESC(byId.get(id).title)}</span>${G.wrong.includes(id) ? '<b>Void</b>' : ''}</button>`).join('')}</div>${btn('quit', 'I give up', 'ghost')}`
          : `<p class="nf-say" role="status">${ESC(G.said || '')}</p>
          <div class="nf-field"><div class="nf-list" id="nfList" role="listbox" aria-label="Films" hidden></div><input id="nfGuess" type="text" placeholder="Name the film" aria-label="Name the film" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="nfList" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="done"></div>
          <div class="nf-meta"><span>Clue ${c} of 4</span><span class="nf-takes" role="img" aria-label="${3 - G.wrong.length} takes left">Takes left ${[0, 1, 2].map(i => `<i class="${i < 3 - G.wrong.length ? 'on' : ''}"></i>`).join('')}</span></div>
          ${btn('next', ['Focus the picture, lose 25', 'Hear a quote, lose 25', 'Cast and four tickets, lose 25'][c - 1])}`}</div>`;
    },
    won() {
      const f = byId.get(R.id), w = bigWord(f.title), whole = f.title.length <= 12, n = streak(), day = G.kind === 'daily';
      return `<div class="nf-hero"><h1 class="nf-big" aria-label="You got it: ${ESC(f.title)}" style="color:${ink(R.g)}">${ESC(w)}</h1><img class="nf-poster" src="${poster(R.id)}" alt="${ESC(f.title)} poster"><div class="nf-big line" aria-hidden="true">${ESC(w)}</div></div>
        <div class="nf-res"><div><p class="nf-got${whole ? '' : ' long'}">${whole ? 'You got it' : ESC(f.title)}</p><p class="nf-how">${whole ? '' : 'You got it. '}${clues(G.clue)}.${day && n > 1 ? ` ${nights(n)}.` : ''}</p></div><p class="nf-plus" aria-label="${G.p} points">+${G.p}</p></div>
        <button type="button" class="nf-menu" data-a="menu" aria-label="Open the ${ESC(f.title)} menu"><img src="assets/menu-previews/${slug(R.id)}.jpg" alt="" onerror="this.parentNode.remove()" style="--mx:${R.m[0]};--my:${R.m[1]};--mw:${R.m[2] - R.m[0]}"></button>
        <div class="nf-acts">${btn('menu', 'Open the menu you won')}<div class="nf-two">${btn('share', 'Share my score', 'ghost')}${btn('any', day ? 'Play another' : 'Next film', 'ghost')}</div></div>`;
    },
    missed() {
      const f = byId.get(R.id), day = G.kind === 'daily';
      return `<div class="nf-hero fin"><h1 class="nf-fin" aria-label="Fin. It was ${ESC(f.title)}">Fin.</h1></div>
        <div class="nf-was"><img class="nf-poster" src="${poster(R.id)}" alt="${ESC(f.title)} poster"><div><p class="nf-got${f.title.length > 16 ? ' long' : ''}">It was ${ESC(f.title)}</p><p class="nf-how">${day ? 'No points, but you keep your streak.' : 'No points. You still get fed.'}</p></div></div>
        ${docket({ cls: 'booby', name: R.b, line: R.y, stamp: 'Booby prize' })}
        <div class="nf-acts">${btn('menu', 'Cook it anyway')}<div class="nf-two">${btn('share', 'Share my score', 'ghost')}${btn('any', 'Try another film', 'ghost')}</div></div>`;
    },
    share() {
      return `<div class="nf-card"><h1 class="sr">Your score card</h1><img alt="Score card: ${ESC(R.d)}, ${G.p} points" hidden><p class="nf-wait">Printing your card.</p></div>
        <div class="nf-acts"><p class="nf-safe" role="status">Shows the dish, never the film.</p>${btn('send', 'Send it to a friend')}<div class="nf-two">${btn('save', 'Save picture', 'ghost')}${btn('result', 'Back', 'ghost')}</div></div>`;
    }
  };
  function render() {
    if (!dlg) return; const b = dlg.querySelector('.nf-in'), f = b.querySelector('#nfGuess');
    b.className = 'nf-in ' + view; dlg.dataset.v = view; b.innerHTML = SCREENS[view](); list = []; at = -1;
    const p = dlg.querySelector('.nf-pts'); p.hidden = view !== 'play'; if (view === 'play') { p.textContent = pts(); p.setAttribute('aria-label', pts() + ' points if you get it now') }
    dlg.querySelector('.nf-name').hidden = view !== 'play';
    const m = b.querySelector('.nf-menu img'); if (m) { const z = () => { const h = m.offsetHeight * (1 - R.m[1] / 100) - 4; if (m.naturalWidth && h > 60) m.parentNode.style.maxHeight = Math.min(h, matchMedia('(min-width:900px)').matches ? 380 : 250) + 'px' }; if (m.complete) z(); else m.onload = z }
    picture(); fitWord(); if (view === 'share') makeCard();
  }
  function fitWord() {
    aim();
    const go1 = () => dlg && dlg.querySelectorAll('.nf-big').forEach(e => { const w = e.parentNode.clientWidth; if (!w) return; e.style.fontSize = '100px'; const x = doc.createRange(); x.selectNodeContents(e); const r = x.getBoundingClientRect().width; if (r) e.style.fontSize = Math.min(e.textContent.length < 4 ? 330 : w > 560 ? 300 : 196, Math.floor(100 * (w - 26) / r)) + 'px' });
    go1(); try { doc.fonts.load('100px Anton').then(go1) } catch (e) { }
  }

  /* ---------- typing a guess ---------- */
  let list = [], at = -1;
  function search(q) {
    const k = G.kids; if (!q.trim()) return [];
    return FILMS.map(f => [filmScore(q, f), f]).filter(([s, f]) => s >= 0 && !G.wrong.includes(f.id) && (!k || isKidSafe(f)))
      .sort((a, b) => a[0] - b[0] || a[1].title.length - b[1].title.length || a[1].year - b[1].year).slice(0, dlg.classList.contains('kb') && dlg.clientHeight < 420 ? 3 : 4).map(x => x[1]);
  }
  /* Done on the keyboard only counts a clear match: the whole title, or the only film left in the list */
  const bare = s => s.toLowerCase().replace(/^the /, '').replace(/[^a-z0-9]+/g, '');
  function suggest(i) {
    const q = i.value; list = search(q); at = list.length && (list.length === 1 || bare(list[0].title) === bare(q)) ? 0 : -1; const l = dlg.querySelector('#nfList');
    l.innerHTML = list.map((f, n) => `<button type="button" role="option" id="nfO${n}" tabindex="-1" aria-selected="${n === at}" data-g="${ESC(f.id)}"><span>${ESC(f.title)}</span><small>${f.year}</small></button>`).join('') || (q.trim().length > 2 ? '<p>No film by that name on our menus.</p>' : '');
    l.hidden = !l.innerHTML; i.setAttribute('aria-expanded', String(!!list.length)); mark(i); fitList();
  }
  /* keyboard up: the field always stays in sight. Matches drop off the bottom of the list first, then the docket steps aside */
  function fitList() {
    if (!dlg || view !== 'play') return; dlg.classList.remove('tiny'); if (!dlg.classList.contains('kb')) return;
    const b = dlg.querySelector('.nf-in'), l = dlg.querySelector('#nfList'), over = () => b.scrollHeight > b.clientHeight + 1; if (!l) return;
    while (over() && list.length > 3) { list.pop(); l.lastElementChild.remove() }
    if (over()) dlg.classList.add('tiny'); while (over() && list.length > 1) { list.pop(); l.lastElementChild.remove() }
    b.scrollTop = b.scrollHeight;
  }
  function mark(i) { dlg.querySelectorAll('#nfList [role=option]').forEach((o, n) => o.setAttribute('aria-selected', String(n === at))); at >= 0 ? i.setAttribute('aria-activedescendant', 'nfO' + at) : i.removeAttribute('aria-activedescendant') }

  /* ---------- the score card: 1080x1350, the dish and the score, never the film ---------- */
  let made = null;
  async function cardCanvas() {
    const W = 1080, H = 1350, c = doc.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'), logo = new Image();
    logo.src = 'assets/app/reel-dinner-logo-640.webp';
    try { await Promise.all([doc.fonts.load('100px Anton'), doc.fonts.load('600 40px Jost'), doc.fonts.load('500 40px Jost'), logo.decode()]) } catch (e) { }
    x.fillStyle = '#0d0508'; x.fillRect(0, 0, W, H);
    if (small) { const b = drawLevel(small, RAD[0], small._g), s = Math.max(W / b.width, H / b.height) * 1.12, w = b.width * s, h = b.height * s; x.imageSmoothingQuality = 'high'; x.drawImage(b, Math.max(W - w, Math.min(0, W / 2 - w * R.f / 100)), (H - h) / 2, w, h) }
    else { const g = x.createRadialGradient(W / 2, 520, 60, W / 2, 560, 900); g.addColorStop(0, R.g); g.addColorStop(1, '#0d0508'); x.fillStyle = g; x.fillRect(0, 0, W, H) }
    const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(13,5,8,.62)'); g.addColorStop(.28, 'rgba(13,5,8,.22)'); g.addColorStop(.62, 'rgba(13,5,8,.74)'); g.addColorStop(1, '#0d0508'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    x.strokeStyle = '#d9a441'; x.lineWidth = 4; x.strokeRect(34, 34, W - 68, H - 68);
    x.textBaseline = 'alphabetic'; x.textAlign = 'left'; x.font = '78px Anton'; const tt = 'NAME THAT FILM', tw = x.measureText(tt).width, lx = (W - tw - 132) / 2;
    if (logo.naturalWidth) x.drawImage(logo, lx, 78, 108, 108); x.fillStyle = '#f4ede3'; x.fillText(tt, lx + 132, 162);
    x.textAlign = 'center'; const fit = (t, f, s, m) => { do { x.font = f.replace('#', s); if (x.measureText(t).width <= m) break; s -= 2 } while (s > 24) };
    /* the docket */
    const dish = ('1 x ' + R.d).toUpperCase(); fit(dish, '#px Anton', 104, 760); const dw = x.measureText(dish).width + 110;
    x.save(); x.translate(W / 2, 346); x.rotate(-.045); x.shadowColor = 'rgba(0,0,0,.6)'; x.shadowBlur = 40; x.shadowOffsetY = 18; x.fillStyle = '#f3e8cf'; x.beginPath(); x.moveTo(-dw / 2, -92); x.lineTo(dw / 2, -92); x.lineTo(dw / 2, 78);
    const n = Math.round(dw / 44); for (let i = 1; i <= n; i++) { x.lineTo(dw / 2 - (i - .5) * dw / n, 100); x.lineTo(dw / 2 - i * dw / n, 78) } x.closePath(); x.fill(); x.shadowColor = 'transparent'; x.fillStyle = '#1f120b'; x.textBaseline = 'middle'; x.fillText(dish, 0, -4); x.restore();
    /* the score, the four tickets, the words */
    x.textBaseline = 'alphabetic'; x.fillStyle = '#ffd76a'; x.shadowColor = 'rgba(0,0,0,.55)'; x.shadowBlur = 40;
    if (G.ok) { x.font = '430px Anton'; x.fillText(String(G.p), W / 2, 884) } else { x.fillStyle = '#fff'; x.font = '400px Anton'; x.fillText('Fin.', W / 2, 874) } x.shadowBlur = 0; x.shadowColor = 'transparent';
    const pw = 176, ph = 92, gap = 22, x0 = (W - pw * 4 - gap * 3) / 2, py = 936;
    for (let i = 1; i <= 4; i++) { const px = x0 + (i - 1) * (pw + gap), hit = G.ok && i === G.clue, used = i <= G.clue; x.fillStyle = hit ? '#ffd76a' : used ? '#f3e8cf' : '#574c4b'; x.beginPath(); x.moveTo(px, py); x.lineTo(px + pw, py); x.arc(px + pw, py + ph / 2, 15, -Math.PI / 2, Math.PI / 2, true); x.lineTo(px + pw, py + ph); x.lineTo(px, py + ph); x.arc(px, py + ph / 2, 15, Math.PI / 2, -Math.PI / 2, true); x.closePath(); x.fill(); if (used) { x.fillStyle = '#1f120b'; x.font = '46px Anton'; x.fillText(hit ? 'GOT IT' : String(i), px + pw / 2, py + 63) } }
    x.fillStyle = '#f4ede3'; const l1 = G.ok ? clues(G.clue) + '. Beat that.' : 'It got away. Can you name it?'; fit(l1, '600 #px Jost', 56, W - 160); x.fillText(l1, W / 2, 1120);
    const st = streak(), l2 = [G.kind === 'daily' ? `No. ${num()}${G.kids ? ' for kids' : ''}` : '', new Date(today() * 864e5).toLocaleDateString('en-AU', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' }), G.kind === 'daily' && st > 1 ? nights(st) : ''].filter(Boolean).join('  ·  ');
    x.font = '500 38px Jost'; x.fillStyle = '#d9cbbb'; x.fillText(l2, W / 2, 1186); x.font = '600 44px Jost'; x.fillStyle = '#ffd76a'; x.fillText('reeldinner.com', W / 2, 1262);
    return c;
  }
  async function makeCard() {
    const me = G; made = null;
    try {
      const c = await cardCanvas(), blob = await new Promise((y, n) => c.toBlob(b => b ? y(b) : n(0), 'image/jpeg', .92)); if (G !== me || !dlg) return;
      made = new File([blob], 'reel-dinner-name-that-film.jpg', { type: 'image/jpeg' }); if (view !== 'share') return;
      const i = dlg.querySelector('.nf-card img'); i.src = URL.createObjectURL(blob); i.onload = () => { i.hidden = false; const w = dlg.querySelector('.nf-wait'); if (w) w.remove() };
    } catch (e) { const w = dlg && dlg.querySelector('.nf-wait'); if (w) w.textContent = "The picture didn't print, but you can still send your score." }
  }
  const site = () => globalThis.REEL_SITE && globalThis.REEL_APP ? globalThis.REEL_SITE.replace(/\/?$/, '/') : location.origin + location.pathname.replace(/index\.html$/, '');
  const words = () => `Reel Dinner, Name that film${G.kind === 'daily' ? ' No. ' + num() : ''}\n1 x ${R.d}\n${G.ok ? `${G.p} points. ${clues(G.clue)}.` : 'It got away from me.'} ${[1, 2, 3, 4].map(i => G.ok && i === G.clue ? '🟨' : i <= G.clue ? '⬜' : '⬛').join('')}\n${site()}?play=film`;
  const tell = t => { const s = dlg && dlg.querySelector('.nf-safe'); if (s) s.textContent = t };
  async function send() {
    const text = words(), d = { title: 'Name that film', text }; count('share', 'shared a score');
    try {
      const nat = typeof REEL !== 'undefined' && REEL.share && await REEL.share({ title: d.title, text, files: made ? [{ blob: made, name: made.name }] : [] }); if (nat) return;
      if (navigator.share) { if (made && navigator.canShare && navigator.canShare({ files: [made], text })) d.files = [made]; await navigator.share(d); return tell('Sent.') }
    } catch (e) { if (e && e.name === 'AbortError') return }
    try { await navigator.clipboard.writeText(text); tell('Copied. Paste it in a message.') } catch (e) { tell(site() + '?play=film') }
  }
  async function savePic() {
    if (!made) return tell('Still printing. Try again in a second.');
    try {
      if (typeof REEL !== 'undefined' && REEL.share && await REEL.share({ title: 'Name that film', files: [{ blob: made, name: made.name }] })) return;
      if (matchMedia('(pointer: coarse)').matches && navigator.canShare && navigator.canShare({ files: [made] })) { await navigator.share({ files: [made] }); return }
    } catch (e) { if (e && e.name === 'AbortError') return }
    const a = doc.createElement('a'); a.href = URL.createObjectURL(made); a.download = made.name; doc.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); tell('Saved.');
  }

  /* ---------- the pop-up ---------- */
  function openMenu() {
    const f = byId.get(R.id); count('menu', 'opened the menu'); dismissModal(dlg);
    try { setView('wheel') } catch (e) { } addHistory(f); replay(f); toMenu(); seeWholeMenu(f, doc.getElementById('trivBtn'));
  }
  const ACT = {
    daily: () => begin('daily'), any: () => begin('any'), next: nextClue, quit: () => finish(false), menu: openMenu, share: () => go('share'), send, save: savePic,
    result: () => go(G.ok ? 'won' : 'missed'),
    back() { const k = kids(), d = S.days[dayKey(null, k)]; R = roundFor(today(), k); G = { id: R.id, kind: 'daily', key: dayKey(null, k), kids: k, clue: d.c, wrong: [], ok: !!d.ok, p: d.p, done: true }; go(d.ok ? 'won' : 'missed') }
  };
  function sizer() {
    /* the keyboard: shrink to what's left above it, so the docket, the matches and the field all stay in sight */
    if (!dlg) return; const v = window.visualViewport, h = v ? v.height : innerHeight, kb = !!(v && innerHeight - v.height > 130 && doc.activeElement && doc.activeElement.id === 'nfGuess');
    dlg.classList.toggle('kb', kb); dlg.classList.toggle('short', kb && h < 440); const b = dlg.querySelector('.nf'); b.style.height = kb ? h + 'px' : ''; b.style.top = kb ? (v.offsetTop || 0) + 'px' : ''; fitList();
  }
  async function open(start) {
    if (dlg) return; from = doc.activeElement; css();
    try { await load() } catch (e) { const s = doc.getElementById('status'); if (s) s.textContent = "Name that film couldn't load. Check your connection and try again."; return }
    if (dlg) return; dlg = doc.createElement('dialog'); dlg.className = 'nfd'; dlg.setAttribute('aria-label', 'Name that film');
    dlg.innerHTML = `<div class="nf"><div class="nf-back" aria-hidden="true"></div><div class="nf-pic" aria-hidden="true"></div><div class="nf-shade" aria-hidden="true"></div><header class="nf-top"><span class="nf-name"><img src="assets/app/icon-72.webp" alt="" width="40" height="40">Name that film</span><b class="nf-pts" role="img"></b><button type="button" class="x nf-x" aria-label="Close">×</button></header><div class="nf-in"></div></div>`;
    shown = ''; dlg.querySelector('.nf-x').onclick = () => dismissModal(dlg);
    dlg.addEventListener('click', e => { const o = e.target.closest('[data-g]'); if (o) return guess(o.dataset.g); const a = e.target.closest('[data-a]'); if (a && ACT[a.dataset.a]) ACT[a.dataset.a]() });
    dlg.addEventListener('input', e => { if (e.target.id === 'nfGuess') suggest(e.target) });
    /* keeps the keyboard up while a match is tapped. It has to be mousedown: stopping pointerdown makes Safari's engine swallow the tap */
    dlg.addEventListener('mousedown', e => { if (e.target.closest('#nfList')) e.preventDefault() });
    dlg.addEventListener('keydown', e => {
      if (e.target.id !== 'nfGuess') return; const n = list.length;
      if (e.key === 'ArrowDown' && n) { e.preventDefault(); at = (at + 1) % n; mark(e.target) } else if (e.key === 'ArrowUp' && n) { e.preventDefault(); at = (at - 1 + n) % n; mark(e.target) }
      else if (e.key === 'Enter') { e.preventDefault(); if (at >= 0 && e.target.value.trim().length > 1) guess(list[at].id); else if (n) { G.said = 'Tap the film in the list.'; dlg.querySelector('.nf-say').textContent = G.said } }
      else if (e.key === 'Escape' && e.target.value) { e.preventDefault(); e.stopPropagation(); e.target.value = ''; suggest(e.target) }
    });
    dlg.addEventListener('focusin', () => setTimeout(sizer, 60)); dlg.addEventListener('focusout', () => setTimeout(sizer, 60));
    const v = window.visualViewport; if (v) { v.addEventListener('resize', sizer); v.addEventListener('scroll', sizer) } addEventListener('resize', fitWord);
    view = 'home'; doc.body.append(dlg);
    mountModal(dlg, '.nf-x', from, () => { if (v) { v.removeEventListener('resize', sizer); v.removeEventListener('scroll', sizer) } removeEventListener('resize', fitWord); dlg = null; card() });
    render(); const h = dlg.querySelector('h1'); h.tabIndex = -1; h.focus({ preventScroll: true }); count('open', 'opened'); if (start === 'daily' && !S.days[dayKey(null, kids())]) begin('daily');
  }

  /* ---------- the strip in the box office: tonight's dish, so there is a reason to tap ---------- */
  function card() {
    const s = doc.getElementById('nfStrip'); if (!s) return;
    load().then(() => {
      const k = kids(), r = roundFor(today(), k), d = S.days[dayKey(null, k)], n = streak(); css();
      s.innerHTML = `<p class="nfs-k">Name that film <span>No. ${num()}</span></p><p class="nfs-d">${d ? (d.ok ? `+${d.p} tonight` : 'It got away') : ESC(r.d)}</p><p class="nfs-l">${d ? `Next film in ${nextIn()}.${n > 1 ? ' ' + nights(n) + '.' : ''}` : `It's on the menu in one of our films. Which one?${n ? ' ' + nights(n) + '.' : ''}`}</p><button type="button">${d ? 'Play another' : 'Take a guess'}</button>`;
      s.hidden = false; s.querySelector('button').onclick = () => open(d ? '' : 'daily');
    }).catch(() => { s.hidden = true });
  }
  let styled = false;
  function css() { if (styled) return; styled = true; const l = doc.createElement('style'); l.textContent = CSS_TEXT; doc.head.append(l) }
  const CSS_TEXT = `@font-face{font-family:'Courier Prime';font-weight:400;font-display:swap;src:url(assets/fonts/files/courier-prime-c5de710dac.woff2) format('woff2')}
@font-face{font-family:'Courier Prime';font-weight:700;font-display:swap;src:url(assets/fonts/files/courier-prime-ce1bcc36ae.woff2) format('woff2')}
#nfStrip{position:relative;overflow:hidden;margin:14px 0;padding:16px 18px 18px;border-radius:18px;background:radial-gradient(90% 140% at 100% 0,rgba(217,164,65,.2),transparent 60%),rgba(13,5,8,.8);box-shadow:inset 0 0 0 1px rgba(217,164,65,.35),0 18px 40px rgba(0,0,0,.45);color:#f4ede3}
body.in-shop #nfStrip,body.matching #nfStrip,body.quizzing #nfStrip,#nfStrip[hidden]{display:none!important}
#nfStrip p{margin:0}
#nfStrip .nfs-k{font:500 13px/1.2 Oswald,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#e6b552}
#nfStrip .nfs-k span{color:#c4b3a4;letter-spacing:.06em;margin-left:6px}
#nfStrip .nfs-d{font:400 clamp(26px,6.4vw,34px)/1.06 Anton,Impact,sans-serif;text-transform:uppercase;margin:8px 0 4px}
#nfStrip .nfs-l{font:400 16px/1.4 Jost,sans-serif;color:#d8cabb}
#nfStrip button{margin-top:14px;min-height:46px;padding:0 24px;border:0;border-radius:24px;background:#d9a441;color:#1d1404;font:600 15px/1 Oswald,sans-serif;letter-spacing:.07em;text-transform:uppercase;cursor:pointer}
#nfStrip button:focus-visible{outline:2px solid #ffe3a1;outline-offset:3px}
dialog.nfd{padding:0;background:#0d0508;overflow:hidden}
dialog.nfd::backdrop{background:#0d0508}
.nf{position:fixed;left:0;right:0;top:0;height:100%;overflow:hidden;background:#0d0508;color:#f4ede3;font:400 17px/1.4 Jost,sans-serif;-webkit-text-size-adjust:100%;text-align:left}
.nf *{box-sizing:border-box}.nf p,.nf h1,.nf h2,.nf ul,.nf ol{margin:0;padding:0;list-style:none}.nf [hidden]{display:none!important}
.nf h1:focus,.nf h2:focus{outline:none}.nf h1,.nf h2{color:#f4ede3;letter-spacing:0}
.nf-back{position:absolute;inset:0;opacity:.8}.nf-back canvas{width:100%;height:100%;object-fit:cover;object-position:var(--fx,50%) 50%}
.nf-pic{position:absolute;inset:0;transform:scale(var(--z,1));transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.nf-l{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:var(--fx,50%) 50%;opacity:0;transition:opacity .5s ease .9s}
.nf-l.on{opacity:1;z-index:1;transition:opacity 1.2s ease}
@media (max-width:899px){[data-v=home] .nf-pic,[data-v=play] .nf-pic{top:17%;bottom:21%;-webkit-mask-image:linear-gradient(transparent,#000 20%,#000 76%,transparent);mask-image:linear-gradient(transparent,#000 20%,#000 76%,transparent)}}
.nf-shade{position:absolute;inset:0;background:linear-gradient(rgba(13,5,8,.78) 0,rgba(13,5,8,.12) 120px,rgba(13,5,8,0) 44%,rgba(13,5,8,.58) 60%,rgba(13,5,8,.9) 74%,#0d0508 88%)}
[data-v=home] .nf-shade{background:linear-gradient(rgba(13,5,8,0) 22%,rgba(13,5,8,.84) 50%,#0d0508 76%)}
[data-v=won] .nf-shade,[data-v=missed] .nf-shade{background:linear-gradient(rgba(13,5,8,.34) 0,rgba(13,5,8,.4) 32%,rgba(13,5,8,.92) 58%,#0d0508 76%)}
[data-v=share] .nf-shade{background:rgba(13,5,8,.84)}
.nf-top{position:absolute;z-index:4;left:0;right:0;top:0;display:flex;align-items:center;gap:12px;padding:max(12px,env(safe-area-inset-top)) 14px 0 20px;pointer-events:none}
.nf-top>*{pointer-events:auto}
.nf-name{display:flex;align-items:center;gap:10px;font:400 clamp(19px,5.6vw,25px)/1 Anton,Impact,sans-serif;text-transform:uppercase;white-space:nowrap;text-shadow:0 2px 10px rgba(0,0,0,.6)}
.nf-name img{width:40px;height:40px;border-radius:50%}
.nf-pts{margin-left:auto;font:400 44px/1 Anton,Impact,sans-serif;color:#ffd76a;text-shadow:0 2px 14px rgba(0,0,0,.7)}
.nf-x{margin-left:auto;flex:none;width:44px;height:44px;border:0;border-radius:50%;background:rgba(13,5,8,.62);box-shadow:inset 0 0 0 1px rgba(244,237,227,.35);color:#f4ede3;font:400 27px/1 Jost,sans-serif;cursor:pointer;position:static}
.nf-pts:not([hidden])+.nf-x{margin-left:0}
.nf-in{position:absolute;z-index:2;inset:0;overflow:hidden auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;display:flex;flex-direction:column;gap:14px;width:100%;max-width:480px;margin:0 auto;padding:calc(max(12px,env(safe-area-inset-top)) + 62px) 20px max(18px,env(safe-area-inset-bottom))}
.nf-in>*{flex:none}
.nf-b{display:block;width:100%;min-height:54px;border:0;border-radius:27px;background:#d9a441;color:#1d1404;font:600 16px/1.15 Oswald,sans-serif;letter-spacing:.07em;text-transform:uppercase;padding:8px 14px;cursor:pointer;transition:transform .12s,background .15s}
.nf-b:hover{background:#e6b552}.nf-b:active{transform:scale(.975)}
.nf-b.ghost{min-height:50px;background:#1a0a0f;box-shadow:inset 0 0 0 1px #a88040;color:#f4ede3;font-size:15px}.nf-b.ghost:hover{background:#2a1118}
.nf button:focus-visible{outline:3px solid #ffe3a1;outline-offset:2px}
.nf-acts{position:relative;z-index:2;margin-top:auto;display:flex;flex-direction:column;gap:10px}.nf-two{display:grid;grid-template-columns:1fr 1fr;gap:10px}.nf-two .nf-b{padding:8px}
.nf-sign{position:relative;height:clamp(150px,29vh,250px);margin:calc(-62px - max(12px,env(safe-area-inset-top))) -20px 0;overflow:hidden;-webkit-mask-image:linear-gradient(#000 66%,transparent);mask-image:linear-gradient(#000 66%,transparent)}
.nf-board{position:absolute;left:-3.5%;top:0;width:max(121%,58vh);aspect-ratio:2/1;container-type:inline-size}
.nf-board img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.nf-board span{position:absolute;left:7.6%;top:42.6%;width:70%;text-align:center;transform:rotate(7.5deg) skewX(4deg);font:400 46px/1 Anton,Impact,sans-serif;font-size:9.6cqw;letter-spacing:.03em;color:#17100c}
.nf-home{margin-top:auto;display:flex;flex-direction:column;gap:clamp(12px,2.2vh,18px)}
.nf-home h1{font:400 clamp(52px,20vw,80px)/.95 Anton,Impact,sans-serif;text-transform:uppercase;text-shadow:0 6px 30px rgba(0,0,0,.6)}
.nf-rules li{font-size:18px;line-height:1.42}.nf-done{font-size:19px;line-height:1.45}.nf-done b{font-weight:600;color:#ffd76a}
.nf-run{border-top:1px solid #7b5a2c;padding-top:clamp(10px,1.8vh,16px)}
.nf-gold{font:400 24px/1.1 Anton,Impact,sans-serif;text-transform:uppercase;color:#ffd76a}
.nf-week{display:flex;justify-content:space-between;margin-top:12px!important}
.nf-week li{width:44px;text-align:center;font-size:15px;font-weight:500}
.nf-week i{display:block;width:30px;height:30px;margin:0 auto 6px;border-radius:50%;border:2px solid #85705a;background:rgba(255,255,255,.07)}
.nf-week .now i{border-color:#ffd76a}.nf-week .on i{background:#ffd76a;border-color:#ffd76a;box-shadow:0 0 16px rgba(255,206,90,.75)}
.nf-dk{position:relative;width:min(292px,84%);transform:rotate(-2.5deg);margin-left:2px;filter:drop-shadow(0 16px 20px rgba(0,0,0,.5))}
.nf-paper{color:#1f120b;padding:16px 20px 28px;background:#f3e8cf url(assets/hero/paper.webp) center/420px;background-blend-mode:multiply;font:400 15px/1.36 "Courier Prime",monospace;clip-path:polygon(0 0,100% 0,100% calc(100% - 10px),95% 100%,90% calc(100% - 10px),85% 100%,80% calc(100% - 10px),75% 100%,70% calc(100% - 10px),65% 100%,60% calc(100% - 10px),55% 100%,50% calc(100% - 10px),45% 100%,40% calc(100% - 10px),35% 100%,30% calc(100% - 10px),25% 100%,20% calc(100% - 10px),15% 100%,10% calc(100% - 10px),5% 100%,0 calc(100% - 10px))}
.nf-dt{display:flex;justify-content:space-between;font-weight:700;padding-bottom:7px;margin-bottom:9px;border-bottom:2px dashed #6b5545}
.nf-dn{font:400 clamp(27px,7.8vw,32px)/1.06 Anton,Impact,sans-serif;text-transform:uppercase;text-wrap:balance}
.nf-dx{margin-top:7px!important;text-wrap:pretty}
.nf-clues{margin-top:auto;display:flex;flex-direction:column;gap:10px;text-align:center}
.nf-sub{font-size:clamp(20px,5.8vw,23px);line-height:1.26;font-weight:500;color:#ffe98a;text-shadow:0 2px 4px #000,0 0 14px rgba(0,0,0,.85);text-wrap:balance}
.nf-cast{font:500 18px/1.32 Oswald,sans-serif;letter-spacing:.03em;text-transform:uppercase;text-shadow:0 1px 6px #000}
.nf-cast span{display:inline-block;margin:0 7px}
.nf-ctl{display:flex;flex-direction:column;gap:11px}
.nf-say{min-height:26px;text-align:center;font-size:19px;line-height:26px;font-weight:600;color:#ffb9ae;text-shadow:0 1px 6px #000}
.nf-say.shake{animation:nfShake .42s}
@keyframes nfShake{20%{transform:translateX(-9px)}40%{transform:translateX(8px)}60%{transform:translateX(-5px)}80%{transform:translateX(3px)}}
.nf-field{position:relative}
.nf-field input{display:block;width:100%;height:58px;border:0;border-radius:4px;margin:0;background:#fffaf0;color:#1f120b;padding:0 18px;font:500 20px/1.2 Jost,sans-serif;-webkit-appearance:none;appearance:none;box-shadow:0 10px 26px rgba(0,0,0,.45)}
.nf-field input::placeholder{color:#6f5f50;opacity:1}
.nf-field input:focus{outline:3px solid #d9a441;outline-offset:0}
.nf-list{position:absolute;left:0;right:0;bottom:100%;background:#f6ecd6;color:#1f120b;border-radius:4px 4px 0 0;overflow:hidden;box-shadow:0 -14px 34px rgba(0,0,0,.5);z-index:3}
.nf-list button{display:flex;align-items:center;justify-content:space-between;gap:14px;width:100%;min-height:50px;padding:7px 18px;border:0;border-bottom:1px solid #d8c7a4;background:none;color:inherit;font:500 18px/1.2 Jost,sans-serif;text-align:left;cursor:pointer}
.nf-list button[aria-selected=true]{background:#fff6dd;box-shadow:inset 5px 0 0 #d9a441}.nf-list button:hover{background:#fffaf0}
.nf-list small{font-size:16px;color:#66564a}.nf-list p{padding:14px 18px;font-size:17px}
.nf-meta{display:flex;justify-content:space-between;align-items:center;font-size:16px;font-weight:500;text-shadow:0 1px 6px #000}
.nf-takes{display:flex;align-items:center;gap:6px}.nf-takes i{width:15px;height:20px;border-radius:2px;box-shadow:inset 0 0 0 1.5px #ffd76a}.nf-takes i:first-of-type{margin-left:4px}.nf-takes i.on{background:#ffd76a}
.nf-pick{text-align:center;font:400 27px/1.1 Anton,Impact,sans-serif;text-transform:uppercase}
.nf-tix{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.nf-t{position:relative;min-height:66px;border:0;padding:8px 18px;color:#1f120b;background:radial-gradient(circle at 0 50%,transparent 9px,#f6ecd6 9.5px) 0 0/51% 100% no-repeat,radial-gradient(circle at 100% 50%,transparent 9px,#f6ecd6 9.5px) 100% 0/51% 100% no-repeat;font:400 20px/1.1 Anton,Impact,sans-serif;text-transform:uppercase;cursor:pointer;transition:transform .12s;overflow-wrap:break-word;hyphens:manual}
.nf-t:hover{transform:translateY(-2px)}.nf-t:active{transform:scale(.97)}
.nf-t.void{filter:saturate(.5) brightness(.8);cursor:default;transform:none}.nf-t.void b{position:absolute;right:16px;top:50%;margin-top:-16px;transform:rotate(-12deg);border:2.5px solid #b3182a;color:#b3182a;background:#e9dcc0;padding:5px 8px 4px;font:600 16px/1 Oswald,sans-serif;letter-spacing:.08em}
.nf-hero{position:relative;height:clamp(176px,36.5vh,340px);margin:-34px -10px 0;display:flex;align-items:center;justify-content:center}
.nf-poster{display:block;border-radius:6px;background:#1a0a0f;box-shadow:0 26px 60px rgba(0,0,0,.8);transform:rotate(-4deg)}
.nf-hero .nf-poster{height:100%;aspect-ratio:2/3;object-fit:cover;position:relative;z-index:1;animation:nfDrop .7s cubic-bezier(.2,1.2,.3,1)}
@keyframes nfDrop{from{transform:translateY(-60px) rotate(5deg) scale(1.12);opacity:0}}
.nf-big{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;white-space:nowrap;font:400 100px/1 Anton,Impact,sans-serif;text-transform:uppercase}
.nf-big.line{z-index:2;color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,.78);pointer-events:none}
.nf-res{position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:16px}
.nf-got{font:400 34px/1.1 Anton,Impact,sans-serif;text-transform:uppercase;text-wrap:balance}.nf-got.long{font-size:25px;line-height:1.14}
.nf-how{font-size:18px;line-height:1.35;color:#e4d8ca;margin-top:4px!important}
.nf-plus{flex:none;font:400 72px/.95 Anton,Impact,sans-serif;color:#ffd76a}
.nf-in>.nf-menu{position:relative;display:block;flex:1 1 150px;min-height:120px;max-height:250px;margin:4px -8px 2px;padding:0;border:0;overflow:hidden;background:#1a0a0f;transform:rotate(1.4deg);box-shadow:0 0 44px rgba(0,0,0,.65);cursor:zoom-in}
.nf-menu img{position:absolute;left:0;top:0;width:calc(10000%/var(--mw));max-width:none;height:auto;transform:translate(calc(var(--mx)*-1%),calc(var(--my)*-1%))}
.nf-hero.fin{height:clamp(130px,25vh,220px);margin-top:-30px}
.nf .nf-fin{color:#fff}.nf-fin{font:400 clamp(150px,26vh,216px)/1 Anton,Impact,sans-serif;color:#fff;text-shadow:0 10px 50px rgba(0,0,0,.6)}
.nf-was{display:flex;align-items:flex-end;gap:18px;margin-top:auto}.nf-was .nf-poster{flex:none;width:clamp(84px,27vw,116px);aspect-ratio:2/3;object-fit:cover}.nf-was .nf-got{font-size:36px}.nf-was .nf-got.long{font-size:25px}
.nf-dk.booby{width:auto;transform:rotate(1.6deg);margin:18px 10px 14px}.booby .nf-paper{clip-path:none;padding:16px 20px 18px;border-radius:3px}
.nf-stamp{position:absolute;right:-8px;top:-20px;transform:rotate(7deg);background:#b3182a;color:#fff;padding:9px 13px 8px;font:600 15px/1 Oswald,sans-serif;letter-spacing:.07em;text-transform:uppercase}
.nf-in.share{align-items:stretch}
.nf-card{flex:1 1 auto!important;min-height:200px;display:flex;align-items:center;justify-content:center;position:relative}
.nf-card img{position:absolute;inset:0;margin:auto;max-width:100%;max-height:100%;border-radius:10px;box-shadow:0 26px 70px rgba(0,0,0,.8)}
.nf-safe{text-align:center;font-size:18px;font-weight:500;padding-bottom:4px!important}
.nfd.kb .nf-clues,.nfd.kb .nf-ctl>.nf-b{display:none}.nfd.kb .nf-ctl{margin-top:auto}.nfd.kb .nf-in{padding-bottom:12px;gap:8px}
.nfd.kb .nf-say:empty{display:none}.nfd.kb .nf-list{position:static;box-shadow:none}.nfd.kb .nf-dk{transform:none}.nfd.kb.short .nf-dt,.nfd.kb.short .nf-dx{display:none}.nfd.kb.short .nf-paper{padding:10px 16px 18px}.nfd.kb.tiny .nf-left{display:none}
@media (max-height:700px) and (max-width:899px){.nf-in{gap:10px}.nf-paper{padding:12px 16px 22px;font-size:14px}.nf-dn{font-size:26px}.nf-home h1{font-size:54px}.nf-rules li{font-size:16.5px}.nf-b{min-height:48px}.nf-b.ghost{min-height:46px}.nf-t{min-height:56px;font-size:18px}.nf-pick{font-size:23px}.nf-plus{font-size:58px}.nf-week i{width:26px;height:26px}.booby .nf-paper{padding:12px 16px 14px}.nf-dk.booby{margin:14px 8px 6px}.nf-hero.fin{height:clamp(84px,17vh,118px);margin-top:-26px}.nf-fin{font-size:clamp(104px,20vh,136px)}.nf-was .nf-poster{width:84px}.nf-was .nf-got{font-size:31px}.nf-got.long{font-size:24px}.nf-in>.nf-menu{min-height:92px}}
@media (max-height:645px) and (max-width:899px){.nf-in.play{gap:7px}.nf-in>.nf-menu{min-height:60px}.nf-hero:not(.fin){height:clamp(150px,33vh,230px)}.nf-t{min-height:50px}.nf-sub{font-size:19px}.nf-cast{font-size:15px}.nf-paper{padding:10px 14px 18px}.nf-got.long{font-size:21px}}
@media (min-width:900px){
.nf-acts{margin-top:0}
.nf-top{padding:26px 40px 0 5vw}.nf-name{font-size:30px}.nf-name img{width:50px;height:50px}.nf-pts{font-size:72px;margin-right:14px}
.nf-in{max-width:none;display:grid;padding:110px 5vw 44px;gap:18px 5vw;align-content:stretch}
.nf-shade{background:linear-gradient(90deg,rgba(13,5,8,.92) 0,rgba(13,5,8,.62) 34%,rgba(13,5,8,.05) 62%),linear-gradient(rgba(13,5,8,.5),transparent 26%,transparent 60%,rgba(13,5,8,.75))}
.nf-in.play{grid-template-columns:430px minmax(0,1fr);grid-template-rows:1fr auto}
.nf-in.play .nf-left{grid-area:1/1}.nf-in.play .nf-ctl{grid-area:2/1}.nf-in.play .nf-clues{grid-area:1/2/3/3;align-self:end;margin:0 0 8px;gap:20px}
.nf-dk{width:400px}.nf-paper{padding:24px 28px 38px;font-size:18px}.nf-dn{font-size:44px}
.nf-sub{font-size:clamp(28px,2.9vw,42px)}.nf-cast{font-size:clamp(20px,1.8vw,26px)}
[data-v=home] .nf-shade{background:linear-gradient(90deg,#0d0508 26%,rgba(13,5,8,.55) 60%,rgba(13,5,8,.15))}
.nf-in.home{grid-template-columns:minmax(0,560px) 1fr;align-content:center;padding-top:60px}
.nf-sign{position:absolute;right:0;top:0;width:66vw;height:33vw;margin:0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 30%),linear-gradient(#000 62%,transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent,#000 30%),linear-gradient(#000 62%,transparent);mask-composite:intersect}
.nf-board{left:0;width:100%}
.nf-home{grid-area:1/1;position:relative;margin:0;gap:24px}.nf-home h1{font-size:clamp(84px,8.4vw,128px)}.nf-rules li{font-size:21px}.nf-week{max-width:440px}.nf-home .nf-acts{flex-direction:row}.nf-home .nf-b{flex:1}
[data-v=won] .nf-shade,[data-v=missed] .nf-shade{background:rgba(13,5,8,.72)}
.nf-in.won,.nf-in.missed,.nf-in.share{grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);align-content:center;max-width:1320px}
.nf-in.won{grid-template-rows:auto minmax(200px,340px) auto}.nf-hero{grid-area:1/1/4/2;height:min(66vh,600px);margin:0;align-self:center}
.nf-in.won .nf-res{grid-area:1/2}.nf-in>.nf-menu{grid-area:2/2;max-height:none;margin:0}.nf-in.won .nf-acts{grid-area:3/2}
.nf-got{font-size:52px}.nf-got.long{font-size:36px}.nf-how{font-size:21px}.nf-plus{font-size:112px}
.nf-in.missed{grid-template-rows:auto auto auto}.nf-hero.fin{height:auto;margin:0}.nf-fin{font-size:clamp(220px,25vw,380px)}.nf-in.missed .nf-was{grid-area:1/2;margin:0}.nf-dk.booby{grid-area:2/2;margin:22px 10px}.nf-in.missed .nf-acts{grid-area:3/2}.nf-was .nf-poster{width:150px}.nf-was .nf-got{font-size:46px}.nf-was .nf-got.long{font-size:32px}
.nf-in.share .nf-card{height:min(76vh,720px)}.nf-in.share .nf-acts{align-self:center;max-width:460px}
.nf-t{font-size:22px;min-height:74px}}
@media (min-width:900px) and (max-height:680px){.nf-in{padding-top:99px;padding-bottom:24px}.nf-dk{width:340px}.nf-paper{padding:16px 22px 28px;font-size:16px}.nf-dn{font-size:34px}.nf-home{gap:16px}.nf-home h1{font-size:76px}.nf-in.missed{gap:8px 5vw}.nf-was .nf-poster{width:112px}.nf-dk.booby{margin:18px 8px 10px}.nf-was .nf-got{font-size:38px}}
@media (prefers-reduced-motion:reduce){.nf-pic,.nf-l,.nf-l.on,.nf-shade,.nf-b,.nf-t{transition:none}.nf-hero .nf-poster,.nf-say.shake{animation:none}}`;

  const b = doc.getElementById('trivBtn'); if (b) b.addEventListener('click', () => open());
  doc.addEventListener('change', () => setTimeout(card, 0));
  const start = () => card(); if (doc.readyState === 'complete') setTimeout(start, 400); else addEventListener('load', () => setTimeout(start, 400));
  doc.addEventListener('visibilitychange', () => { if (!doc.hidden) card() });
  const u = new URLSearchParams(location.search);
  if (u.get('play') === 'film') { u.delete('play'); try { history.replaceState(null, '', location.pathname + (u.toString() ? '?' + u : '')) } catch (e) { } count('link', 'came from a shared score'); open() }
  window.RDNameFilm = { open, roundFor, load, state: () => ({ G, view, S }) };
})();
