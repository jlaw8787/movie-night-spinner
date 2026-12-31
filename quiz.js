/* Quiz night: the third tab in the cinema (Spin it, Match it, Quiz it). Cinema red and gold, nothing pops up on its own.
   Ways to play:
   - Daily quiz: the same 10 for everyone each day (Brisbane date), one go a day, score, streak and a share line.
     Kids' mode gets its own daily from kid-safe films.
   - Pass the phone: 2 to 6 players at the table take turns on one phone, a question each per round, scoreboard at
     the end, and the winner spins the wheel.
   - Challenge a friend: play 10, send the link. The link carries the seed, the score and the name, so the friend
     plays the same 10 in the same order with no sign-in and no database. Results side by side, then send one back.
   - Name that film: opens namefilm.js, tonight's guessing game.
   Questions: the written three per film (data/trivia.json) plus rounds built from the site's own data
   (data/quiz.json, scripts/build-quiz.cjs): a real still (which film?), three dishes off the film's menu (which film?),
   and the year. Wrong answers in the film rounds come from films that share a genre, never from the same series.
   Every game is built from a seed, so the daily and a challenge come out the same on every phone.
   Loads after friends.js and uses app.js globals: FILMS, ESC, TMDB_IMG, ensureTrivia, isKidSafe,
   kidsMode, sfx, buzz, setView, member. */
(function () {
  'use strict';
  const panel = $('quizPanel'), live = $('quizLive');
  const spinBtn = $('modeSpin'), matchBtn = $('modeMatch'), quizBtn = $('modeQuiz');
  if (!panel || !quizBtn) return;
  const deckEl = panel.closest('.deck');
  const byId = new Map(FILMS.map(f => [f.id, f]));
  const DAY0 = Math.floor(Date.UTC(2026, 10, 16) / 864e5);
  const today = () => Math.floor((Date.now() + 10 * 3600e3) / 864e5);
  const say = t => { if (live) { live.textContent = ''; setTimeout(() => { live.textContent = t }, 30) } };
  const count = (p, t) => { try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'quiz/' + p, title: t, event: true }) } catch (e) { } };
  const isKids = () => typeof kidsMode !== 'undefined' && !!kidsMode;
  const app = () => globalThis.REEL_NATIVE || !/^https?:$/.test(location.protocol) || /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  const inn = () => !!(globalThis.RDAuth && RDAuth.signedIn && RDAuth.signedIn());
  const mates = () => inn() && globalThis.RDFriends ? (RDFriends.friends() || []) : [];
  const arpc = (fn, b) => RDAuth.rpc(fn, b || {});
  const flagsOf = g => (g.kids ? 1 : 0) + (g.np ? 2 : 0);
  /* 1 you win, -1 they win, 0 dead heat: score first, then the quicker time */
  const verdict = (ms, mt, ts, tt) => ms > ts || (ms === ts && mt < tt) ? 1 : ms === ts && mt === tt ? 0 : -1;
  const siteURL = () => app() ? 'https://reeldinner.com/' : location.origin + '/';

  /* ---------- data ---------- */
  let QD = null, qdP = null;
  const loadData = () => qdP || (qdP = Promise.all([
    fetch('data/quiz.json' + (window.DATA_V && DATA_V.quiz ? '?v=' + DATA_V.quiz : '')).then(r => { if (!r.ok) throw 0; return r.json() }),
    typeof ensureTrivia === 'function' ? ensureTrivia() : Promise.resolve({})
  ]).then(([q, t]) => (QD = { q, t: t || {} })).catch(e => { qdP = null; throw e }));

  /* ---------- what this phone remembers: daily results, name, best score ---------- */
  let S = { days: {}, name: '', best: 0, played: 0 };
  try { S = Object.assign(S, JSON.parse(localStorage.getItem('rd-quiz') || '{}')) } catch (e) { }
  const saveS = () => { try { const d = today(); for (const k of Object.keys(S.days)) if (parseInt(k, 10) < d - 400) delete S.days[k]; localStorage.setItem('rd-quiz', JSON.stringify(S)) } catch (e) { } };
  const dayKey = k => today() + (k ? 'k' : '');
  function streak() {
    let d = today(), n = 0;
    if (!S.days[d] && !S.days[d + 'k']) d--;
    while (S.days[d] || S.days[d + 'k']) { n++; d-- }
    return n;
  }
  const myName = () => S.name || (typeof member !== 'undefined' && member && member.name) || '';

  /* ---------- seeded dealing ---------- */
  const rng = seed => { let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 } };
  const sh = (a, r) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1));[a[i], a[j]] = [a[j], a[i]] } return a };
  const newSeed = () => (Math.random() * 0x7fffffff) >>> 0 || 1;
  const BLOCK = ['w', 'w', 'w', 'w', 'w', 'p', 'p', 'p', 'm', 'y'];
  const ROUND = { w: '', p: 'Picture round', m: 'Menu round', y: 'Name the year' };

  function pool(kids) {
    let ids = [...byId.keys()].filter(id => QD.q[id]).sort();
    if (kids && typeof isKidSafe === 'function') ids = ids.filter(id => isKidSafe(byId.get(id)));
    return ids;
  }
  /* three wrong films that could pass for the right one: a shared genre, a nearby year, never the same series or title */
  function others(id, r, ids, k) {
    const f = byId.get(id), q = QD.q[id] || {}, g = q.g || [], y = +f.year;
    const head = t => t.toLowerCase().replace(/^(the|a|an) /, '').split(/[^a-z0-9]+/).filter(Boolean).slice(0, 2).join(' ');
    const fh = head(f.title);
    const ok = x => x !== id && byId.get(x).title !== f.title && !(q.sr && QD.q[x].sr === q.sr) && head(byId.get(x).title) !== fh;
    let c = ids.filter(x => ok(x) && (QD.q[x].g || []).some(n => g.includes(n)));
    if (c.length < 12) c = ids.filter(ok);
    c = c.map(x => [x, Math.abs(+byId.get(x).year - y) + r() * 14]).sort((a, b) => a[1] - b[1]).slice(0, 30).map(x => x[0]);
    return sh(c, r).slice(0, k);
  }
  function filmOpts(id, r, ids) {
    const o = sh([id, ...others(id, r, ids, 3)], r);
    const titles = o.map(x => byId.get(x).title);
    return { o: o.map((x, i) => titles.indexOf(titles[i]) !== titles.lastIndexOf(titles[i]) ? `${titles[i]} (${byId.get(x).year})` : titles[i]), c: o.indexOf(id) };
  }
  let NOPIC = false;
  function make(type, id, r, ids) {
    const f = byId.get(id), q = QD.q[id] || {};
    if (type === 'w') {
      const list = QD.t[id];
      if (!list || !list.length) return null;
      const w = list[Math.floor(r() * list.length)];
      const o = sh(w.a.map((t, i) => [t, i === w.c]), r);
      return { t: 'w', id, film: `${f.title} (${f.year})`, q: w.q, o: o.map(x => x[0]), c: o.findIndex(x => x[1]) };
    }
    if (type === 'p') {
      /* the app build shows no TMDB art (docs/ARTWORK-RIGHTS.md), so a written question takes the picture's place there */
      if (NOPIC) return make('w', id, r, ids);
      if (!q.s || !q.s.length) return null;
      return Object.assign({ t: 'p', id, q: 'Which film is this still from?', img: q.s[Math.floor(r() * q.s.length)] }, filmOpts(id, r, ids));
    }
    if (type === 'm') {
      if (!q.d || q.d.length < 3) return null;
      return Object.assign({ t: 'm', id, q: "Which film's menu serves all three?", dishes: q.d.slice(0, 3) }, filmOpts(id, r, ids));
    }
    if (type === 'y') {
      const y = +f.year, now = new Date().getFullYear(), set = new Set([y]);
      const steps = sh([-7, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 7], r);
      for (const s of steps) { if (set.size >= 4) break; if (y + s <= now && y + s > 1900) set.add(y + s) }
      if (set.size < 4) return null;
      const o = [...set].sort((a, b) => a - b);
      return { t: 'y', id, q: `What year did ${f.title} come out?`, o: o.map(String), c: o.indexOf(y) };
    }
    return null;
  }
  /* n questions from a seed: 5 written, 3 picture, 1 menu, 1 year in every 10, no film twice in a game */
  function deal(seed, kids, n, np) {
    NOPIC = !!(np || globalThis.REEL_APP);
    const r = rng(seed), ids = pool(kids), used = new Set(), out = [];
    let plan = [];
    while (plan.length < n) plan = plan.concat(sh(BLOCK, r));
    plan = plan.slice(0, n);
    if (plan[0] === 'y' || plan[0] === 'm') { const j = plan.findIndex(t => t === 'w' || t === 'p'); if (j > 0)[plan[0], plan[j]] = [plan[j], plan[0]] }
    for (const type of plan) {
      let q = null;
      for (let tries = 0; tries < 80 && !q; tries++) {
        const id = ids[Math.floor(r() * ids.length)];
        if (used.has(id)) continue;
        q = make(type, id, r, ids);
        if (q) used.add(id);
      }
      if (!q) for (let tries = 0; tries < 80 && !q; tries++) { const id = ids[Math.floor(r() * ids.length)]; if (!used.has(id)) { q = make('w', id, r, ids); if (q) used.add(id) } }
      if (q) out.push(q);
    }
    return out;
  }
  const dailySeed = k => ((today() * 2654435761) ^ (k ? 0x6b1d : 0x5eed)) >>> 0;

  /* ---------- the game ---------- */
  let G = null, view = 'hub', pend = null, adv = 0;
  try { const s = JSON.parse(sessionStorage.getItem('rd-quiz-game') || 'null'); if (s && s.qs && s.qs.length && s.i < s.qs.length && s.qs.every(q => byId.has(q.id))) { G = s; view = 'q' } } catch (e) { }
  const saveG = () => { try { if (G && G.i < G.qs.length) sessionStorage.setItem('rd-quiz-game', JSON.stringify(G)); else sessionStorage.removeItem('rd-quiz-game') } catch (e) { } };

  function start(kind, o) {
    o = o || {};
    const kids = o.kids != null ? o.kids : isKids();
    const players = kind === 'pass' ? o.players : [{ n: myName() || 'You', s: 0, r: '' }];
    const n = kind === 'pass' ? players.length * o.rounds : 10;
    const seed = kind === 'daily' ? dailySeed(kids) : o.seed || newSeed(), np = !!(o.np || globalThis.REEL_APP);
    G = { kind, seed, kids, np, day: today(), qs: deal(seed, kids, n, np), i: 0, players, ms: 0, t0: 0, ch: o.ch || null, rounds: o.rounds || 0, to: o.to || null, sent: [] };
    if (!G.qs.length) { G = null; return hub() }
    count(kind, 'Quiz: ' + kind);
    view = kind === 'pass' && players.length > 1 ? 'hand' : 'q'; saveG(); render();
  }
  const who = () => G.players[G.i % G.players.length];

  /* ---------- screens ---------- */
  function render() {
    if (view === 'q' && G) return question();
    if (view === 'hand' && G) return handover();
    if (view === 'end' && G) return results();
    if (view === 'pass') return passSetup();
    if (view === 'name') return nameAsk();
    if (view === 'invite' && pend) return inviteScreen();
    hub();
  }
  function hub() {
    view = 'hub';
    const k = isKids(), d = S.days[dayKey(k)], st = streak(), no = today() - DAY0 + 1;
    const nextIn = () => { const ms = 864e5 - ((Date.now() + 10 * 3600e3) % 864e5), h = Math.floor(ms / 3600e3), m = Math.floor(ms % 3600e3 / 60e3); return h ? `${h}h ${m}m` : `${m}m` };
    panel.innerHTML = `<div class="mn-head"><p class="mn-tk">Quiz it</p><h2 class="mn-t">Quiz night</h2>
      <p class="mn-k">How well do you know your films? Stills, menus, quotes and cast from all ${byId.size.toLocaleString('en-AU')} films on the wheel.</p></div>
      <div class="qz-cards">
        <section class="qz-card qz-daily"><p class="qz-ck">${k ? "Kids' daily" : 'Daily quiz'} No. ${no}</p>
          ${d ? `<p class="qz-big">${d.s}<small>/10</small></p><p class="qz-grid" role="img" aria-label="${d.s} right out of 10">${stubs(d.r)}</p>
            <p class="qz-cs">Done for today. New quiz in ${nextIn()}.${st > 1 ? ` <b>${st} day streak.</b>` : ''}</p>
            <div class="mn-actions"><button type="button" class="mn-ghost" id="qzShareDay">Share my score</button><button type="button" class="mn-ghost" id="qzCard">Score card</button></div>`
          : `<p class="qz-cs">Ten questions, the same for everyone today. One go.${st ? ` <b>${st} day streak</b>, keep it going.` : ''}</p>
            <div class="mn-actions"><button type="button" class="mn-go" id="qzDaily">Play today's quiz</button></div>`}
        </section>
        <section class="qz-card"><p class="qz-ck">Pass the phone</p><p class="qz-cs">2 to 6 players at the table, a question each per round. Winner spins the wheel.</p>
          <div class="mn-actions"><button type="button" class="mn-go" id="qzPass">Set up players</button></div></section>
        <section class="qz-card"><p class="qz-ck">Challenge a friend</p><p class="qz-cs">${inn() ? 'Play 10, then send them to friends on Reel Dinner or as a link.' : 'Play 10, send the link. They get the same 10 and see if they can beat you. No sign-in needed.'}</p>
          <div id="qzIncoming"></div><div class="mn-actions"><button type="button" class="mn-go" id="qzChal">Play and send</button></div></section>
        <section class="qz-card"><p class="qz-ck">Name that film</p><p class="qz-cs">One dish, one blurry still. Fewer clues, bigger score. A new film every night.</p>
          <div class="mn-actions"><button type="button" class="mn-ghost" id="qzWin">Take a guess</button></div></section>
      </div>${S.played ? `<p class="qz-foot">Games played on this phone: ${S.played}. Best score: ${S.best}/10.</p>` : ''}`;
    const on = (id, fn) => { const b = $(id); if (b) b.onclick = fn };
    on('qzDaily', () => need(() => start('daily')));
    on('qzShareDay', e => shareDaily(e.currentTarget));
    on('qzCard', e => shareCard(e.currentTarget, true));
    on('qzPass', () => { view = 'pass'; render() });
    on('qzChal', () => { if (myName()) need(() => start('chal')); else { view = 'name'; render() } });
    on('qzWin', () => { if (window.RDNameFilm) RDNameFilm.open() });
    if (inn()) incoming();
  }
  /* challenges from friends waiting on you, straight on the hub */
  async function incoming() {
    let r; try { r = await arpc('quiz_list') } catch (e) { return }
    const box = $('qzIncoming'); if (!box || view !== 'hub' || !r || r.status !== 'ok') return;
    const mine = (r.quizzes || []).filter(q => q.turn === 'you');
    if (!mine.length) { box.innerHTML = ''; return }
    box.innerHTML = `<ul class="qz-inc">${mine.slice(0, 5).map(q => `<li><span><b>${ESC((q.friend && q.friend.name) || 'A friend')}</b> got ${q.from_score}/10. Your turn.</span><button type="button" class="mn-ghost qz-sm" data-play="${ESC(q.id)}">Play</button></li>`).join('')}</ul>`;
    box.querySelectorAll('[data-play]').forEach(b => b.onclick = () => { const q = mine.find(x => x.id === b.dataset.play); if (q) play(q) });
  }
  function play(q) {
    const ch = { n: (q.friend && q.friend.name) || 'Your friend', s: q.from_score, t: q.from_secs, id: q.id, fid: q.friend && q.friend.id };
    open('hub'); need(() => start('chal', { seed: +q.seed, kids: !!(q.flags & 1), np: !!(q.flags & 2), ch }));
  }
  /* a finished challenge, shown without playing it again */
  function result(q) {
    open('hub');
    const mine = q.me === 1 ? [q.from_score, q.from_secs] : [q.to_score, q.to_secs], theirs = q.me === 1 ? [q.to_score, q.to_secs] : [q.from_score, q.from_secs];
    const n = (q.friend && q.friend.name) || 'Your friend', w = verdict(mine[0], mine[1], theirs[0], theirs[1]);
    view = 'shown';
    panel.innerHTML = `<div class="mn-hand qz-end"><p class="mn-tk">Quiz night challenge</p><h2 class="mn-t">${w > 0 ? `You beat ${ESC(n)}` : w < 0 ? `${ESC(n)} won this one` : 'Dead heat'}</h2>
      <div class="qz-vs"><p><span>You</span><b>${mine[0]}</b><small>${mine[1]}s</small></p><p><span>${ESC(n)}</span><b>${theirs[0]}</b><small>${theirs[1]}s</small></p></div>
      <div class="mn-actions"><button type="button" class="mn-go" id="qzRe">Rematch: new 10 for ${ESC(n)}</button><button type="button" class="mn-ghost" id="qzHub">Back to Quiz night</button></div></div>`;
    $('qzRe').onclick = () => challenge({ id: q.friend && q.friend.id, name: n });
    $('qzHub').onclick = hub;
  }
  /* play a fresh 10 aimed at one friend */
  function challenge(f) { open('hub'); need(() => start('chal', { to: f && f.id ? { id: f.id, name: f.name || 'your friend' } : null })) }
  function need(fn) {
    if (QD) return fn();
    panel.innerHTML = `<p class="mn-k qz-wait">Shuffling the question cards...</p>`;
    loadData().then(fn, () => { panel.innerHTML = `<p class="mn-k">The quiz needs the question list. Check your connection and try again.</p><div class="mn-actions"><button type="button" class="mn-ghost" id="qzBack">Back</button></div>`; $('qzBack').onclick = hub });
  }
  function nameAsk(after) {
    view = 'name';
    panel.innerHTML = `<div class="mn-head"><p class="mn-tk">Challenge a friend</p><h2 class="mn-t">Who's playing?</h2><p class="mn-k">Your name goes on the challenge so they know who to beat.</p></div>
      <form class="qz-form" id="qzNameF"><label class="qz-lab" for="qzName">Your name</label><input id="qzName" maxlength="20" autocomplete="given-name" value="${ESC(myName())}" required>
      <div class="mn-actions"><button type="submit" class="mn-go">Start the 10</button></div></form><button type="button" class="mn-quit" id="qzBack">Back</button>`;
    $('qzName').focus();
    $('qzNameF').onsubmit = e => { e.preventDefault(); const v = $('qzName').value.trim().slice(0, 20); if (!v) return; S.name = v; saveS(); need(after || (() => start('chal'))) };
    $('qzBack').onclick = () => { pend = null; hub() };
  }
  let passP = null, passR = 5;
  function passSetup() {
    if (!passP) passP = [myName() || '', ''];
    panel.innerHTML = `<div class="mn-head"><p class="mn-tk">Pass the phone</p><h2 class="mn-t">Who's playing?</h2><p class="mn-k">Each player gets their own question, then hands the phone on. No peeking.</p></div>
      <form class="qz-form" id="qzPassF">${passP.map((n, i) => `<div class="qz-row"><label class="sr" for="qzP${i}">Player ${i + 1}</label><input id="qzP${i}" data-p="${i}" maxlength="16" placeholder="Player ${i + 1}" value="${ESC(n)}">${passP.length > 2 ? `<button type="button" class="mn-x" data-drop="${i}" aria-label="Remove player ${i + 1}"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>` : ''}</div>`).join('')}
      ${passP.length < 6 ? `<button type="button" class="mn-link qz-add" id="qzAdd">Add a player</button>` : ''}
      <fieldset class="mn-set"><legend>Rounds</legend><div class="mn-chips" role="radiogroup">${[3, 5, 10].map(n => `<button type="button" class="mn-chip" role="radio" aria-checked="${n === passR}" data-r="${n}">${n}<small>${n === 3 ? 'Quick' : n === 5 ? 'Standard' : 'Long'}</small></button>`).join('')}</div></fieldset>
      <div class="mn-actions"><button type="submit" class="mn-go">Start the quiz</button></div></form><button type="button" class="mn-quit" id="qzBack">Back</button>`;
    const grab = () => panel.querySelectorAll('[data-p]').forEach(x => { passP[+x.dataset.p] = x.value });
    panel.querySelectorAll('[data-drop]').forEach(b => b.onclick = () => { grab(); passP.splice(+b.dataset.drop, 1); passSetup() });
    const add = $('qzAdd'); if (add) add.onclick = () => { grab(); passP.push(''); passSetup(); const x = $('qzP' + (passP.length - 1)); x && x.focus() };
    panel.querySelectorAll('[data-r]').forEach(b => b.onclick = () => { grab(); passR = +b.dataset.r; passSetup() });
    $('qzPassF').onsubmit = e => {
      e.preventDefault(); grab();
      const players = passP.map((n, i) => ({ n: n.trim().slice(0, 16) || `Player ${i + 1}`, s: 0, r: '' }));
      need(() => start('pass', { players, rounds: passR }));
    };
    $('qzBack').onclick = hub;
  }
  function handover() {
    const p = who(), rd = Math.floor(G.i / G.players.length) + 1;
    panel.innerHTML = `<div class="mn-hand"><p class="mn-tk">Round ${rd} of ${G.rounds}</p><p class="mn-k">Pass the phone to</p><p class="mn-big qz-who">${ESC(p.n)}</p>
      <div class="mn-actions"><button type="button" class="mn-go" id="qzReady">I'm ${ESC(p.n)}, show me</button></div>${scoreLine()}<button type="button" class="mn-quit" id="qzQuit">End the game</button></div>`;
    $('qzReady').onclick = () => { view = 'q'; render() };
    $('qzReady').focus();
    $('qzQuit').onclick = quit;
    say(`Pass the phone to ${p.n}`);
  }
  const scoreLine = () => G.players.length > 1 ? `<p class="qz-scores">${G.players.map(p => `<span>${ESC(p.n)} <b>${p.s}</b></span>`).join('')}</p>` : '';
  function question() {
    const q = G.qs[G.i], p = who(), solo = G.players.length === 1;
    const n = solo ? G.i + 1 : Math.floor(G.i / G.players.length) + 1, of = solo ? G.qs.length : G.rounds;
    const head = q.t === 'w' ? `<p class="qz-film">${ESC(q.film)}</p>` : `<p class="qz-round">${ROUND[q.t]}</p>`;
    const media = q.t === 'p' ? `<div class="qz-still"><img alt="A still from the film" src="${TMDB_IMG}w780${ESC(q.img)}" decoding="async"></div><p class="qz-clue" hidden>The picture didn't load. Clue: it came out in ${ESC(byId.get(q.id).year)}${QD.q[q.id] && QD.q[q.id].d ? ` and its menu serves ${ESC(QD.q[q.id].d[0])}` : ''}.</p>`
      : q.t === 'm' ? `<ul class="qz-dishes">${q.dishes.map(d => `<li>${ESC(d)}</li>`).join('')}</ul>` : '';
    panel.innerHTML = `<div class="qz-game"><div class="qz-top"><span>${solo ? '' : `${ESC(p.n)} · `}Question ${n} of ${of}</span><span>${solo ? `Score ${p.s}` : ''}</span></div>
      ${solo ? `<div class="qz-dots" aria-hidden="true">${G.qs.map((x, i) => `<i class="${i < G.i ? (p.r[i] === '1' ? 'ok' : 'no') : i === G.i ? 'now' : ''}"></i>`).join('')}</div>` : ''}
      ${head}<h3 class="qz-q" tabindex="-1">${ESC(q.q)}</h3>${media}
      <div class="qz-opts">${q.o.map((t, i) => `<button type="button" data-o="${i}">${ESC(t)}</button>`).join('')}</div>
      <p class="qz-after" aria-live="polite"></p><button type="button" class="mn-quit" id="qzQuit">${G.kind === 'daily' ? "Leave (this counts as today's go)" : 'End the game'}</button></div>`;
    G.t0 = Date.now();
    const im = panel.querySelector('.qz-still img');
    if (im) im.onerror = () => { im.parentNode.hidden = true; const c = panel.querySelector('.qz-clue'); if (c) c.hidden = false };
    const h = panel.querySelector('.qz-q'); h.focus({ preventScroll: true });
    /* review 31: on a phone the question and all four answers sit on screen together: the game scrolls to the top of the screen
       (the marquee and tabs scroll away) and the still is held to about 40 per cent of the screen height in CSS */
    if (window.matchMedia && matchMedia('(max-width: 700px)').matches) { const g = panel.querySelector('.qz-game'); if (g) { const y = g.getBoundingClientRect().top + window.scrollY - ((document.querySelector('.top') || {}).offsetHeight || 0) - 8; if (Math.abs(window.scrollY - y) > 4) window.scrollTo({ top: y, behavior: G.i ? 'auto' : 'smooth' }) } }
    panel.querySelectorAll('[data-o]').forEach(b => b.onclick = () => answer(+b.dataset.o));
    $('qzQuit').onclick = quit;
    /* the next picture loads while this one is answered */
    const nx = G.qs[G.i + 1]; if (nx && nx.t === 'p') { const im = new Image(); im.src = TMDB_IMG + 'w780' + nx.img }
  }
  function answer(k) {
    if (panel.querySelector('.qz-opts.done')) return;
    const q = G.qs[G.i], p = who(), ok = k === q.c;
    G.ms += Math.min(Date.now() - G.t0, 60000);
    panel.querySelector('.qz-opts').classList.add('done');
    panel.querySelectorAll('[data-o]').forEach((b, n) => { b.disabled = true; if (n === q.c) b.classList.add('ok'); else if (n === k) b.classList.add('no') });
    p.r += ok ? '1' : '0'; p.k = (p.k || '') + k; if (ok) p.s++;
    try { if (ok && sfx.beep) sfx.beep(); if (typeof buzz === 'function') buzz(ok ? 12 : [20, 40, 20]) } catch (e) { }
    const f = byId.get(q.id), tell = q.t === 'p' || q.t === 'm' || q.t === 'y' ? ` ${f.title} (${f.year}).` : '';
    const after = panel.querySelector('.qz-after');
    after.innerHTML = `${ok ? '<b class="qz-yes">Right.</b>' : '<b class="qz-nope">Not quite.</b>'}${ESC(tell)} <button type="button" class="mn-link" id="qzNext">${G.i + 1 >= G.qs.length ? 'See the scores' : 'Next'}</button>`;
    G.i++; saveG();
    const go = () => { clearTimeout(adv); next() };
    $('qzNext').onclick = go;
    $('qzNext').focus({ preventScroll: true });
    adv = setTimeout(go, ok ? (q.t === 'w' ? 1400 : 2200) : 3400);
  }
  function next() {
    if (!G) return;
    if (G.i >= G.qs.length) return finish();
    view = G.players.length > 1 ? 'hand' : 'q'; render();
  }
  function finish() {
    const me = G.players[0];
    if (G.kind === 'daily') { S.days[(G.day || today()) + (G.kids ? 'k' : '')] = { s: me.s, r: me.r.padEnd(10, '0').slice(0, 10) }; }
    if (G.players.length === 1 && G.qs.length === 10) { S.played = (S.played || 0) + 1; S.best = Math.max(S.best || 0, me.s) }
    saveS(); view = 'end'; saveG(); render();
    try { if (typeof fanfare === 'function' && me.s >= 8) fanfare() } catch (e) { }
  }
  function quit() {
    clearTimeout(adv);
    if (G && G.kind === 'daily' && G.i > 0 && !S.days[dayKey(G.kids)]) { const r = G.players[0].r; S.days[dayKey(G.kids)] = { s: G.players[0].s, r: r.padEnd(10, '0') }; saveS() }
    G = null; saveG(); hub();
  }
  const grid = r => String(r || '').split('').map(c => c === '1' ? '🟩' : '🟥').join('');
  /* on screen the score row is ticket stubs drawn in CSS (gold for right, dark red for wrong); the emoji stay in the shared text only */
  const stubs = r => String(r || '').split('').map(c => `<i class="qz-stub${c === '1' ? ' ok' : ''}" aria-hidden="true"></i>`).join('');
  /* the card is read by someone else, so its verdicts carry no "you" */
  const cardLine = s => s >= 9 ? 'Projectionist level.' : s >= 7 ? 'Proper film buff.' : s >= 5 ? 'Solid night at the movies.' : s >= 3 ? 'Due for a rewatch.' : 'Popcorn first, study later.';
  const lineFor = s => s >= 9 ? 'Projectionist level.' : s >= 7 ? 'You know your films.' : s >= 5 ? 'Solid night at the movies.' : s >= 3 ? 'Time for a rewatch.' : 'Grab the popcorn and start studying.';

  /* ---------- score card (3 Dec): a 1080x1350 image in the post card's cinema look, for a feed post, a story or a text ----------
     No posters or film names on it: the daily is the same 10 for everyone, so the card never gives away what's in today's quiz */
  async function scoreCanvas(o) {
    const W = 1080, H = 1350, c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d');
    try { await Promise.all(['700 60px "Oswald"', '500 30px "Oswald"', '100px "Limelight"', '500 36px "Jost"'].map(n => document.fonts.load(n))) } catch (e) { }
    const g = x.createRadialGradient(W / 2, 480, 60, W / 2, 600, 1000); g.addColorStop(0, '#7a1428'); g.addColorStop(.45, '#5a0f1f'); g.addColorStop(1, '#2a070f'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    const BRASS = '#e7c069', CREAM = '#f4e6c8', SOFT = '#e9d9b8';
    const spaced = (t, y, font, col, sp) => { x.font = font; x.fillStyle = col; const ch = [...t], w = ch.reduce((a, k) => a + x.measureText(k).width, 0) + sp * (ch.length - 1); let cx = (W - w) / 2; for (const k of ch) { x.fillText(k, cx, y); cx += x.measureText(k).width + sp } };
    const fit = (t, font, size, max) => { let s = size; do { x.font = font.replace('#', s); if (x.measureText(t).width <= max) break; s -= 2 } while (s > 20); return s };
    const bulb = (bx, by, r) => { x.beginPath(); x.arc(bx, by, r, 0, Math.PI * 2); x.fillStyle = '#ffe9a8'; x.shadowColor = 'rgba(255,214,120,.9)'; x.shadowBlur = 16; x.fill(); x.shadowBlur = 0 };
    x.textAlign = 'left'; x.textBaseline = 'alphabetic';
    spaced('REEL DINNER QUIZ NIGHT', 110, '700 40px "Oswald"', BRASS, 8);
    spaced(o.kick.toUpperCase(), 156, '500 28px "Oswald"', SOFT, 9);
    /* the marquee board: brass frame, a run of bulbs round it, the score on the dark board */
    const bx = 130, by = 214, bw = W - 260, bh = 560;
    x.fillStyle = BRASS; x.fillRect(bx, by, bw, bh); x.fillStyle = '#3a0a14'; x.fillRect(bx + 14, by + 14, bw - 28, bh - 28); x.fillStyle = '#1a0409'; x.fillRect(bx + 44, by + 44, bw - 88, bh - 88);
    for (let i = 0; i < 15; i++) { const t = 29 + i * (bw - 58) / 14; bulb(bx + t, by + 29, 7); bulb(bx + t, by + bh - 29, 7) }
    for (let i = 1; i < 9; i++) { const t = 29 + i * (bh - 58) / 9; bulb(bx + 29, by + t, 7); bulb(bx + bw - 29, by + t, 7) }
    x.textAlign = 'center';
    let y = by + 130;
    if (o.top) { const t = o.top.toUpperCase(), fs = fit(t, '500 #px "Oswald"', 36, bw - 160); spaced(t, y, `500 ${fs}px "Oswald"`, SOFT, 7) }
    /* the score: big number in cream, "/10" in brass, centred as one */
    y = by + 390;
    x.font = '280px "Limelight"'; const sw = x.measureText(String(o.s)).width; x.font = '110px "Limelight"'; const ow = x.measureText('/' + o.of).width;
    let sx = (W - sw - ow - 12) / 2; x.textAlign = 'left';
    x.fillStyle = CREAM; x.font = '280px "Limelight"'; x.shadowColor = 'rgba(255,200,90,.35)'; x.shadowBlur = 30; x.fillText(String(o.s), sx, y); x.shadowBlur = 0;
    x.fillStyle = BRASS; x.font = '110px "Limelight"'; x.fillText('/' + o.of, sx + sw + 12, y);
    /* the ticket stub row, gold for right and dark red for wrong, notched top and bottom like the ones on screen */
    /* Pass the phone: the scoreboard sits where the stubs go, on two lines when it runs long */
    if (o.board) {
      const items = o.board.map(([nm, sc]) => `${nm.toUpperCase()} ${sc}`), one = items.join('   ·   ');
      x.font = '600 34px "Oswald"'; const two = x.measureText(one).width + one.length * 3 > bw - 140 && items.length > 2;
      const rows = two ? [items.slice(0, Math.ceil(items.length / 2)), items.slice(Math.ceil(items.length / 2))] : [items];
      rows.forEach((row, i) => { const t = row.join('   ·   '), fs = fit(t, '600 #px "Oswald"', 34, bw - 160); spaced(t, by + (two ? 456 : 486) + i * 46, `600 ${fs}px "Oswald"`, BRASS, 3) });
    } else {
    const r = String(o.r || '').padEnd(o.of, '0').slice(0, o.of), n = r.length, stw = n > 10 ? 40 : 46, gap = n > 10 ? 12 : 16, sth = Math.round(stw * 1.45), nr = 8;
    let tx = (W - (n * stw + (n - 1) * gap)) / 2; const ty = by + 432;
    for (const ch of r) {
      const mx = tx + stw / 2;
      x.save(); x.beginPath(); x.rect(tx, ty, stw, sth); x.moveTo(mx + nr, ty); x.arc(mx, ty, nr, 0, Math.PI * 2); x.moveTo(mx + nr, ty + sth); x.arc(mx, ty + sth, nr, 0, Math.PI * 2); x.clip('evenodd');
      if (ch === '1') { const sg = x.createLinearGradient(0, ty, 0, ty + sth); sg.addColorStop(0, '#f3d27a'); sg.addColorStop(1, '#d9a83a'); x.fillStyle = sg } else x.fillStyle = '#5a1420';
      x.fillRect(tx, ty, stw, sth); if (ch !== '1') { x.strokeStyle = 'rgba(255,255,255,.14)'; x.lineWidth = 3; x.strokeRect(tx, ty, stw, sth) } x.restore(); tx += stw + gap;
    }
    }
    /* under the board: the verdict or the line, then the streak */
    /* centred in the space between the board and the rule */
    const ry = H - 300, blk = o.sub ? 118 : 60;
    x.textAlign = 'center'; y = by + bh + (ry - by - bh - blk) / 2 + 50;
    const head = o.head, hs = fit(head, '#px "Limelight"', 60, W - 160); x.fillStyle = CREAM; x.font = `${hs}px "Limelight"`; x.fillText(head, W / 2, y);
    y += 58; if (o.sub) spaced(o.sub.toUpperCase(), y, '500 30px "Oswald"', BRASS, 6);
    y = ry; x.strokeStyle = 'rgba(231,192,105,.5)'; x.lineWidth = 2; x.beginPath(); x.moveTo(140, y); x.lineTo(W - 140, y); x.stroke();
    spaced(o.ask1.toUpperCase(), y + 66, '500 28px "Oswald"', SOFT, 7);
    const as = fit(o.ask2, '#px "Limelight"', 58, W - 160); x.textAlign = 'center'; x.fillStyle = BRASS; x.font = `${as}px "Limelight"`; x.fillText(o.ask2, W / 2, y + 138);
    const site = globalThis.REEL_APP && globalThis.REEL ? REEL.site.replace(/^https:\/\//, '').replace(/\/$/, '') : 'reeldinner.com';
    spaced('PLAY AT', H - 92, '500 24px "Oswald"', SOFT, 7);
    x.textAlign = 'center'; x.fillStyle = BRASS; x.font = '600 32px "Jost"'; x.fillText(site + '  ·  @reeldinner', W / 2, H - 46);
    return c;
  }
  /* what goes on the card and in the share text, from the game just played or from today's saved daily */
  function cardInfo(fromHub) {
    const no = today() - DAY0 + 1, nm = (myName() || '').trim().slice(0, 20), st = streak();
    if (!fromHub && G.kind === 'pass') {
      const rank = G.players.slice().sort((a, b) => b.s - a.s), top = rank.filter(p => p.s === rank[0].s), names = top.map(p => p.n);
      const tie = top.length > 1, who = tie ? (names.length > 2 ? names.slice(0, -1).join(', ') + ' and ' + names.at(-1) : names.join(' and ')) : names[0];
      return { kick: `Pass the phone · ${G.rounds} round${G.rounds === 1 ? '' : 's'}`, top: tie ? `${who} tie on` : `${who} wins with`, s: rank[0].s, of: G.rounds, board: rank.map(p => [p.n, p.s]),
        head: tie ? 'Tied at the top.' : 'Quiz night champion.', sub: tie ? 'The wheel settles it' : 'Winner spins for the film',
        ask1: '2 to 6 players, one phone', ask2: "Who's the film buff in your house?",
        text: `${tie ? `${who} tied on` : `${who} won`} Reel Dinner Quiz night, ${rank[0].s}/${G.rounds}.\n${rank.map(p => `${p.n} ${p.s}`).join(', ')}\n${siteURL()}?quiz=daily`, file: 'reel-dinner-quiz-night' };
    }
    if (fromHub || G.kind === 'daily') {
      const k = fromHub ? isKids() : G.kids, d = fromHub ? S.days[dayKey(k)] : { s: G.players[0].s, r: G.players[0].r }; if (!d) return null;
      const url = siteURL() + '?quiz=daily';
      return { kick: `${k ? "Kids' daily" : 'Daily quiz'} No. ${no}`, top: nm ? nm + ' got' : '', s: d.s, of: 10, r: d.r, head: cardLine(d.s), sub: st > 1 ? `${st} day streak` : '',
        ask1: 'Same 10 questions for everyone today', ask2: 'Think you can beat it?',
        text: `Reel Dinner ${k ? "Kids' daily" : 'Daily quiz'} No. ${no}\n${d.s}/10 ${grid(d.r)}${st > 1 ? `\n${st} day streak` : ''}\n${url}`, file: `reel-dinner-daily-${no}` };
    }
    const me = G.players[0], ch = G.ch, secs = Math.round(G.ms / 1000), of = G.qs.length;
    if (ch) {
      const w = verdict(me.s, secs, ch.s, ch.t), them = ch.n || 'my mate';
      return { kick: `${them}'s challenge`, top: nm ? nm + ' got' : '', s: me.s, of, r: me.r, head: w > 0 ? `I beat ${them}.` : w < 0 ? `${them} wins this one.` : 'Dead heat.',
        sub: `${me.s} v ${ch.s}${me.s === ch.s && w ? ` · ${secs}s v ${ch.t}s` : ''}`, ask1: 'Ten film questions a day', ask2: "Try today's quiz",
        text: `${w > 0 ? `I beat ${them}` : w < 0 ? `${them} beat me` : `Dead heat with ${them}`} on the Reel Dinner film quiz, ${me.s} v ${ch.s}.\n${siteURL()}?quiz=daily`, file: 'reel-dinner-quiz' };
    }
    const url = `${siteURL()}?quiz=c-${G.seed.toString(36)}-${me.s}-${secs}-${(G.kids ? 1 : 0) + (G.np ? 2 : 0)}&by=${encodeURIComponent(me.n)}`;
    return { kick: 'Film quiz challenge', top: nm ? nm + ' got' : '', s: me.s, of, r: me.r, head: cardLine(me.s), sub: `${secs}s on the clock`,
      ask1: 'Same 10 questions, same order', ask2: 'Think you can beat me?',
      text: `I got ${me.s}/10 on the Reel Dinner film quiz. Same 10 questions, think you can beat me?\n${url}`, file: 'reel-dinner-quiz-challenge' };
  }
  async function shareCard(b, fromHub) {
    const o = cardInfo(fromHub); if (!o) return;
    const was = b.textContent; b.disabled = true; b.textContent = 'Making your card...';
    try {
      const c = await scoreCanvas(o), data = await new Promise(r => c.toBlob(r, 'image/jpeg', .9)), name = o.file + '.jpg';
      if (typeof shareable === 'function' && shareable(data, name)) showOverlay(URL.createObjectURL(data), new File([data], name, { type: 'image/jpeg' }), 'card', { text: o.text, title: 'Reel Dinner Quiz night', label: 'Share your score card', alt: 'Quiz score card', msg: 'Your score card is ready. Tap Share, then send it to a mate or pick Instagram. Tag @reeldinner.', btn: 'Share my score', done: 'Score card shared.' });
      else plainDownload(data, name);
      count('share-card', 'Quiz: score card');
    } catch (e) { console.warn('score card', e); say("Couldn't make the score card. Try again.") }
    b.disabled = false; b.textContent = was;
  }
  function results() {
    const P = G.players, me = P[0], secs = Math.round(G.ms / 1000);
    let body = '';
    if (G.kind === 'pass') {
      const rank = P.slice().sort((a, b) => b.s - a.s), top = rank.filter(p => p.s === rank[0].s);
      body = `<p class="mn-tk">Final scores</p><h2 class="mn-t">${top.length > 1 ? `It's a tie: ${top.map(p => ESC(p.n)).join(' and ')}` : `${ESC(top[0].n)} wins`}</h2>
        <ol class="qz-board">${rank.map(p => `<li${p.s === rank[0].s ? ' class="qz-win"' : ''}><span>${ESC(p.n)}</span><b>${p.s}/${G.rounds}</b></li>`).join('')}</ol>
        <p class="mn-k">${top.length > 1 ? 'Tied at the top? The wheel settles it.' : `${ESC(top[0].n)} gets to spin for tonight's film.`}</p>
        <div class="mn-actions"><button type="button" class="mn-go" id="qzSpin">${top.length > 1 ? 'Spin the wheel' : `${ESC(top[0].n)} spins the wheel`}</button><button type="button" class="mn-ghost" id="qzAgain">Play again</button><button type="button" class="mn-ghost" id="qzCard">Score card</button></div><button type="button" class="mn-quit" id="qzHub">Back to Quiz night</button>`;
    } else {
      const ch = G.ch, line = lineFor(me.s);
      let vs = '';
      if (ch) { const w = me.s > ch.s || (me.s === ch.s && secs < ch.t) ? 1 : me.s === ch.s && secs === ch.t ? 0 : -1; vs = `<div class="qz-vs"><p><span>You</span><b>${me.s}</b><small>${secs}s</small></p><p><span>${ESC(ch.n)}</span><b>${ch.s}</b><small>${ch.t}s</small></p></div><p class="mn-k qz-verdict">${w > 0 ? `You beat ${ESC(ch.n)}.` : w < 0 ? `${ESC(ch.n)} wins this one.` : 'Dead heat.'}${me.s === ch.s && w ? ' Same score, so the quicker time takes it.' : ''}</p>` }
      body = `<p class="mn-tk">${G.kind === 'daily' ? `${G.kids ? "Kids' daily" : 'Daily quiz'} No. ${today() - DAY0 + 1}` : ch ? `${ESC(ch.n)}'s challenge` : 'Your score'}</p>
        <p class="qz-big">${me.s}<small>/${G.qs.length}</small></p><p class="qz-grid" role="img" aria-label="${me.s} right out of ${G.qs.length}">${stubs(me.r)}</p>
        ${vs || `<p class="mn-k">${line}</p>`}
        <div class="mn-actions">${G.kind === 'daily' ? `<button type="button" class="mn-go" id="qzShareDay">Share my score</button>`
          : ch && ch.id ? `<button type="button" class="mn-go" id="qzRe">Rematch: new 10 for ${ESC(ch.n)}</button>`
          : G.to ? `<button type="button" class="mn-go" id="qzTo" data-to="${ESC(G.to.id)}">${G.sent.includes(G.to.id) ? `Sent to ${ESC(G.to.name)}` : `Send to ${ESC(G.to.name)}`}</button>`
          : `<button type="button" class="${!ch && mates().length ? 'mn-ghost' : 'mn-go'}" id="qzSend">${ch ? `Send it back to ${ESC(ch.n)}` : mates().length ? 'Send as a link' : 'Send this challenge'}</button>`}
          <button type="button" class="mn-ghost" id="qzCard">Score card</button><button type="button" class="mn-ghost" id="qzHub">Back to Quiz night</button></div>
        ${ch && ch.id ? `<p class="qz-cs" id="qzAns">${G.answered ? `${ESC(ch.n)} can see your score now.` : 'Sending your score...'}</p>` : ''}
        ${G.kind === 'chal' && !ch && mates().filter(f => !G.to || f.id !== G.to.id).length ? `<div class="qz-send"><p class="mn-tk">Send to friends on Reel Dinner</p><div class="mn-chips">${mates().filter(f => !G.to || f.id !== G.to.id).map(f => `<button type="button" class="mn-chip" data-to="${ESC(f.id)}"${G.sent.includes(f.id) ? ' aria-pressed="true" disabled' : ''}>${ESC(f.name || 'Friend')}${G.sent.includes(f.id) ? '<small>Sent</small>' : ''}</button>`).join('')}</div>
          ${G.to ? '' : `<p class="qz-cs">They get these same 10 in their inbox and you'll see their score when they play.</p>`}</div>`
          : G.kind === 'chal' && !ch && !G.to ? `<p class="qz-cs">Your friend gets these same 10 questions and sees your score at the end.</p>` : ''}`;
    }
    panel.innerHTML = `<div class="mn-hand qz-end">${body}</div><details class="qz-review"><summary>See the answers</summary><ol>${G.qs.map((q, i) => {
      const f = byId.get(q.id), pl = G.players[i % P.length], r = pl.r[Math.floor(i / P.length)] === '1', pk = pl.k ? +pl.k[Math.floor(i / P.length)] : NaN;
      /* review 29: a miss shows what was picked, then the right answer, so the right one never reads as wrong */
      const said = !r && q.o[pk] != null ? `<em class="qz-said">${P.length > 1 ? ESC(pl.n) + ' said' : 'You said'} ${ESC(q.o[pk])}</em>` : '';
      return `<li class="${r ? 'ok' : 'no'}"><span>${P.length > 1 ? ESC(pl.n) + ': ' : ''}${ESC(q.t === 'w' ? q.film + ': ' + q.q : q.q)}</span>${said}<b>${r ? '' : 'Answer: '}${ESC(q.o[q.c])}</b><button type="button" class="mn-link" data-film="${ESC(q.id)}">Open the ${ESC(f.title)} menu</button></li>`
    }).join('')}</ol></details>`;
    const on = (id, fn) => { const b = $(id); if (b) b.onclick = fn };
    on('qzShareDay', e => shareDaily(e.currentTarget));
    on('qzSend', e => shareChal(e.currentTarget));
    on('qzCard', e => shareCard(e.currentTarget, false));
    on('qzRe', () => challenge({ id: G.ch.fid, name: G.ch.n }));
    panel.querySelectorAll('[data-to]').forEach(b => b.onclick = () => sendTo(b));
    if (G.ch && G.ch.id && !G.answered) answerBack();
    on('qzHub', () => { G = null; saveG(); hub() });
    on('qzAgain', () => { const players = G.players.map(p => ({ n: p.n, s: 0, r: '' })); need(() => start('pass', { players, rounds: G.rounds })) });
    on('qzSpin', () => { G = null; saveG(); spinBtn.click(); setTimeout(() => { const s = $('spin'); s && s.click() }, 350) });
    panel.querySelectorAll('[data-film]').forEach(b => b.onclick = () => { const f = byId.get(b.dataset.film); if (f && typeof show === 'function') { spinBtn.click(); show(f) } });
    const g = panel.querySelector('.mn-go'); g && g.focus();
    say(G.kind === 'pass' ? 'Final scores are in.' : `You got ${me.s} out of ${G.qs.length}.`);
  }

  /* ---------- sharing ---------- */
  async function send(text, url, b, title) {
    try { if (navigator.share) { await navigator.share({ title: title || 'Reel Dinner Quiz night', text }); return } } catch (e) { return }
    try { await navigator.clipboard.writeText(text); if (b) b.textContent = 'Copied, paste it in a text' } catch (e) { if (b) b.textContent = url }
  }
  function shareDaily(b) {
    const k = isKids(), d = S.days[dayKey(k)]; if (!d) return;
    const url = siteURL() + '?quiz=daily';
    send(`Reel Dinner ${k ? "Kids' daily" : 'Daily quiz'} No. ${today() - DAY0 + 1}\n${d.s}/10 ${grid(d.r)}${streak() > 1 ? `\n${streak()} day streak` : ''}\n${url}`, url, b);
    count('share-daily', 'Quiz: share daily');
  }
  async function sendTo(b) {
    const id = b.dataset.to, me = G.players[0], f = mates().find(x => x.id === id) || (G.to && G.to.id === id ? G.to : null);
    const name = (f && f.name) || 'your friend';
    if (G.sent.includes(id)) return;
    b.disabled = true;
    let r; try { r = await arpc('quiz_send', { p_friend: id, p_seed: G.seed, p_flags: flagsOf(G), p_score: me.s, p_secs: Math.round(G.ms / 1000) }) } catch (e) { r = null }
    const s = r && r.status;
    if (s === 'ok' || s === 'already') { G.sent.push(id); saveG(); count('send-friend', 'Quiz: send to a friend'); say(`Sent to ${name}.`); results(); try { RDFriends.refresh() } catch (e) { } return }
    b.disabled = false;
    const msg = s === 'slow' ? "That's a lot of challenges for one day. Try again tomorrow." : s === 'toomany' ? `${name} already has 5 of yours waiting. Give them a chance to catch up.` : s === 'notfriends' ? `You and ${name} aren't friends on Reel Dinner any more.` : "Couldn't send that. Check your connection and try again.";
    const cs = panel.querySelector('.qz-send .qz-cs') || panel.querySelector('.qz-end .mn-actions'); if (cs) { let e = panel.querySelector('.qz-err'); if (!e) { e = document.createElement('p'); e.className = 'qz-cs qz-err'; e.setAttribute('role', 'alert'); cs.after(e) } e.textContent = msg }
  }
  async function answerBack() {
    const g = G, me = g.players[0];
    let r; try { r = await arpc('quiz_answer', { p_id: g.ch.id, p_score: me.s, p_secs: Math.round(g.ms / 1000) }) } catch (e) { r = null }
    const el = $('qzAns');
    if (r && (r.status === 'ok' || r.status === 'done')) { g.answered = 1; if (G === g) saveG(); if (el) el.textContent = `${g.ch.n} can see your score now.`; try { RDFriends.refresh() } catch (e) { } }
    else if (el) { el.innerHTML = `Couldn't send your score yet. <button type="button" class="mn-link" id="qzAnsGo">Try again</button>`; $('qzAnsGo').onclick = () => { el.textContent = 'Sending your score...'; answerBack() } }
  }
  function shareChal(b) {
    const me = G.players[0], secs = Math.round(G.ms / 1000);
    const url = `${siteURL()}?quiz=c-${G.seed.toString(36)}-${me.s}-${secs}-${(G.kids ? 1 : 0) + (G.np ? 2 : 0)}&by=${encodeURIComponent(me.n)}`;
    send(`I got ${me.s}/10 on the Reel Dinner film quiz. Same 10 questions, think you can beat me?\n${url}`, url, b);
    count('share-challenge', 'Quiz: send challenge');
  }

  /* ---------- a challenge link: who sent it, their score, then the same 10 ---------- */
  function inviteScreen() {
    view = 'invite';
    panel.innerHTML = `<div class="mn-hand"><p class="mn-tk">Quiz night challenge</p><h2 class="mn-t">${ESC(pend.n)} got ${pend.s}/10</h2>
      <p class="mn-k">Same 10 film questions, same order. Beat the score, or match it quicker.${pend.kids ? ' Kid-safe films only.' : ''}</p>
      <div class="mn-actions"><button type="button" class="mn-go" id="qzTake">Take the challenge</button></div><button type="button" class="mn-quit" id="qzBack">Not now</button></div>`;
    $('qzTake').focus();
    $('qzTake').onclick = () => { const ch = { n: pend.n, s: pend.s, t: pend.t }, o = { seed: pend.seed, kids: pend.kids, np: pend.np, ch }; pend = null; need(() => start('chal', o)) };
    $('qzBack').onclick = () => { pend = null; hub() };
  }

  /* ---------- the tab: Spin it, Match it, Quiz it ---------- */
  let on = false;
  function open(v) {
    if (!on) { if (matchBtn.getAttribute('aria-selected') === 'true') spinBtn.click() }
    on = true;
    spinBtn.setAttribute('aria-selected', 'false'); matchBtn.setAttribute('aria-selected', 'false'); quizBtn.setAttribute('aria-selected', 'true');
    deckEl.classList.add('quizzing'); document.body.classList.add('quizzing'); panel.hidden = false;
    if (v) view = v;
    if (view === 'q' || view === 'hand' || view === 'end') need(render); else render();
  }
  function close() {
    if (!on) return; on = false; clearTimeout(adv);
    quizBtn.setAttribute('aria-selected', 'false');
    deckEl.classList.remove('quizzing'); document.body.classList.remove('quizzing'); panel.hidden = true;
    /* a game left mid-question picks up where it was when the tab comes back */
    if (G && view === 'q' && panel.querySelector('.qz-opts.done')) view = G.i >= G.qs.length ? 'end' : G.players.length > 1 ? 'hand' : 'q';
  }
  quizBtn.addEventListener('click', () => open());
  spinBtn.addEventListener('click', close);
  matchBtn.addEventListener('click', close);
  /* kids' mode switching while the hub is open swaps the daily over */
  document.addEventListener('change', () => { if (on && view === 'hub') setTimeout(hub, 0) });

  /* ?quiz=daily or ?quiz=c-SEED-SCORE-SECS-KIDS&by=NAME opens straight to it */
  const u = new URLSearchParams(location.search), qp = u.get('quiz'), by = u.get('by');
  if (qp) {
    try { u.delete('quiz'); u.delete('by'); history.replaceState(null, '', location.pathname + (u.toString() ? '?' + u : '')) } catch (e) { }
    const m = /^c-([0-9a-z]{1,8})-(\d{1,2})-(\d{1,5})-([0-3])$/.exec(qp);
    if (typeof setView === 'function') try { setView('wheel') } catch (e) { }
    if (m && parseInt(m[1], 36)) { pend = { seed: parseInt(m[1], 36), s: Math.min(10, +m[2]), t: +m[3], kids: !!(+m[4] & 1), np: !!(+m[4] & 2), n: String(by || '').trim().slice(0, 20) || 'A friend' }; G = null; saveG(); open('invite') }
    else if (qp === 'daily') { G = null; saveG(); open('hub') }
    count('link', 'Quiz: opened a link');
  }
  else if (G) { /* a game in progress survives a reload, but the tab only opens when the person taps it */ }
  window.RDQuiz = { open, play, result, challenge, deal: (seed, kids, n, np) => loadData().then(() => deal(seed, kids, n, np)) };
})();
