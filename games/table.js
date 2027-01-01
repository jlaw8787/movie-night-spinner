/* Reel Dinner film games: one table for every game.
   A game page calls RDTable({...}) with its rules and its screens. This file does the rest: getting everyone in (a phone
   each with a QR code, a link or a four character code, or one phone passed round), keeping secret picks secret, noticing
   when somebody drops out, and coming back to the same seat after a reload or a dead spot.
   Rooms live in the Reel Dinner Supabase project behind the table_ functions (supabase/table-games.sql). Guests never sign up. */
(function () {
  'use strict';
  /* visits are counted the same way as the rest of the site, on the real address only */
  if (/^(www\.)?reeldinner\.com$/.test(location.hostname)) { const g = document.createElement('script'); g.async = true; g.src = 'https://gc.zgo.at/count.js'; g.dataset.goatcounter = 'https://reeldinner.goatcounter.com/count'; document.head.appendChild(g) }
  const RPC = 'https://zpcgxupmclkxbzikdnfb.supabase.co/rest/v1/rpc/', KEY = 'sb_publishable_xKYQtgzsYWRLh843SrO9bQ_CfWc30ME';
  const $ = (s, el) => (el || document).querySelector(s);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const list = l => { const a = l.map((x, i) => i && x === 'You' ? 'you' : x); return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1] };
  const get = (k, s) => { try { return JSON.parse((s || localStorage).getItem(k)) } catch (e) { return null } };
  const put = (k, v, s) => { try { v == null ? (s || localStorage).removeItem(k) : (s || localStorage).setItem(k, JSON.stringify(v)) } catch (e) { } };
  const rid = () => Array.from(crypto.getRandomValues(new Uint8Array(16)), v => v.toString(16).padStart(2, '0')).join('');
  const X = '<svg aria-hidden="true" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l10 10M13 3L3 13"/></svg>';
  async function rpc(fn, body, keep) {
    const c = new AbortController(), t = setTimeout(() => c.abort(), 8000);
    try {
      const r = await fetch(RPC + fn, { method: 'POST', keepalive: !!keep, signal: c.signal, headers: { apikey: KEY, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
      if (!r.ok) throw new Error(r.status);
      return await r.json();
    } finally { clearTimeout(t) }
  }

  window.RDTable = function (G) {
    const SAVE = 'rd-table-' + G.id, el = $('#g'), say = $('#say');
    const T = { mode: 'many', step: 'name', code: '', me: 1, seats: [], open: 0, moves: {}, st: {}, v: 0, at: 1, q: [], names: [], loc: {}, held: 0, skew: 0, fresh: null };
    let timer = 0, busy = null, more = false, fails = 0, lastKey = null, lastHTML = null, note = '', member = null, friend = '', pals = null, dead = false, opening = false;
    const last = G.rounds || 0, solo1 = G.oneMin === 1 && !!G.oneHead;   /* solo1: the whole table plays as one. Otherwise the phone goes round by name */
    T.esc = esc; T.list = list; T.now = () => Date.now() + T.skew;
    T.bar = who => `<div class="bar"><button type="button" class="exit" data-do="exit">${X}Exit</button>${T.step === 'play' || T.step === 'solo' ? '<button type="button" class="htp" data-do="how">How to play</button>' : ''}<div class="who">${who || ''}</div></div>`;
    const eg = () => G.eg ? `<div class="eg"><h2>For example</h2><ul>${G.eg.map(x => `<li>${x}</li>`).join('')}</ul></div>` : '';
    /* every table starts on its own number, so two movie nights never get the same cards in the same order */
    const first = () => 1 + crypto.getRandomValues(new Uint16Array(1))[0] % 9000;
    /* card i out of n, from a shuffle every phone agrees on. No repeats until all n have been used. k keeps two packs in one game apart */
    T.deal = (n, i, k) => {
      let x = ((T.st.g || 1) * 1000003 + (k || 0) * 7919 + Math.floor(i / n) * 104729) >>> 0; const a = Array.from({ length: n }, (_, j) => j);
      const rnd = () => { x = (x + 0x6D2B79F5) >>> 0; let t = Math.imul(x ^ x >>> 15, 1 | x); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return (t ^ t >>> 14) >>> 0 };
      for (let j = n - 1; j > 0; j--) { const m = rnd() % (j + 1);[a[j], a[m]] = [a[m], a[j]] } return a[i % n];
    };
    /* turns for n players: everybody gets the same number. Two each while that fits under hi, then one each */
    T.even = (n, lo, hi) => n * 2 > hi ? n : Math.max(lo, n * 2);
    const save = () => dead || put(SAVE, T.step === 'name' || T.step === 'gone' ? null : { mode: T.mode, step: T.step, code: T.code, key: T.key, me: T.me, at: T.at, q: T.q, held: T.held, g: T.st.g, names: T.names, when: T.when, one: T.mode === 'one' ? { seats: T.seats, open: T.open, moves: T.moves, st: T.st } : null });
    T.save = save;
    T.seat = s => T.seats.find(x => x.s === s);
    T.name = (s, you) => you !== false && T.mode === 'many' && s === T.me ? 'You' : (T.seat(s) || { n: 'Someone' }).n;
    T.here = () => T.seats.filter(x => !x.x);
    T.got = (r, s) => T.moves[r] && T.moves[r][s];
    /* a player walked out before their go in round r. Games played in rounds say which rounds that spoils: dead(T, r). Everyone skips those */
    T.lost = (s, r) => T.mode === 'many' && T.got(r, s) === undefined && (T.open >= r || (T.seat(s) || { x: 1 }).x);
    const dead1 = r => T.mode === 'many' && last && r <= last && !!G.dead && !(G.over && G.over({ ...T, at: r })) && G.dead(T, r);
    /* who still has to go this round. A game can narrow it (one reader at a time on one phone) */
    T.todo = r => dead1(r) ? [] : (G.needs ? G.needs(T, r) : T.here().map(x => x.s)).filter(s => T.got(r, s) === undefined && !(T.mode === 'many' && (T.seat(s) || { x: 1 }).x));   /* nobody waits on a player who has left */
    /* the seat this phone acts for: mine, or whoever is next when one phone goes round. 0 when there is nothing to do */
    T.actor = r => { const t = T.todo(r); return T.mode === 'one' ? t[0] || 0 : t.includes(T.me) ? T.me : 0 };
    T.done = () => last && T.at > last || !!(G.over && G.over(T));

    /* ---------- the wire ---------- */
    let blank = {};   /* rounds this phone had nothing to do in, and has said so */
    function apply(s) {
      T.skew = s.now - Date.now(); const st = s.state || {};
      if (T.st.g && st.g !== T.st.g) { if (T.done() && !T.fresh_ok && st.g !== T.asked && T.seats.length) { T.fresh = s; return } T.at = 1; T.loc = {}; T.q = [] }
      T.fresh = null; T.fresh_ok = false;
      T.seats = s.seats; for (const x of T.seats) if (x.x) x.on = false; T.open = s.open; T.st = st; T.v = s.v; T.me = s.seat; T.moves = {}; blank = {};
      for (const m of s.moves) if (m.d && m.d.sitout) { if (m.s === T.me) blank[m.r] = 1 } else (T.moves[m.r] = T.moves[m.r] || {})[m.s] = m.d == null ? null : m.d;
      for (const m of T.q) (T.moves[m.r] = T.moves[m.r] || {})[T.me] = m.d;
      if (st.g && T.step === 'lobby') { T.step = 'play'; T.at = last ? Math.min(s.open, last) + 1 : 1; if (T.at > last && last) T.at = last + 1 }
      if (!st.g && T.step === 'play') { T.step = 'lobby' }
      save();
    }
    async function sync() {
      if (!T.code || T.mode !== 'many' || dead) return;
      if (busy) { more = true; return busy }
      let ok; busy = new Promise(y => { ok = y });
      try {
        while (T.q.length) { const go = T.q.slice(0, 12); await rpc('table_move', { p_code: T.code, p_key: T.key, p_moves: go }); T.q = T.q.filter(m => !go.includes(m)); save() }   /* a tap made while this was in the air stays queued */
        const s = await rpc('table_state', { p_code: T.code, p_key: T.key });
        if (!T.code || dead) return;
        if (!s) { stop(); T.step = 'gone'; T.code = ''; save(); return paint() }
        fails = 0; apply(s);
        /* a round only some players act in (a reader, a guesser, a game for two): the table only turns over when every phone is in, so the rest hand in a blank.
           Blanks never reach T.moves, so a game never sees one */
        if (G.needs && last && T.st.g && !T.fresh && T.open < last) {
          const r = T.open + 1, w = G.needs(T, r);
          if (w.length && (!w.includes(T.me) || dead1(r)) && T.got(r, T.me) === undefined && !blank[r]) { await rpc('table_move', { p_code: T.code, p_key: T.key, p_moves: [{ r, d: { sitout: 1 } }] }); blank[r] = 1 }
        }
        if (last && T.st.g && !T.fresh) {
          const r = T.open + 1;
          if (r <= last && !T.todo(r).length && T.here().length && !opening) { opening = true; try { if (await rpc('table_open', { p_code: T.code, p_key: T.key, p_round: r })) { const z = await rpc('table_state', { p_code: T.code, p_key: T.key }); if (z) apply(z) } } finally { opening = false } }
        }
      } catch (e) { fails++ } finally { busy = null; ok() }
      signal(); paint();
      if (more) { more = false; if (!fails) return sync() }
    }
    const pace = () => fails ? Math.min(6000, 1500 * fails) : T.step === 'lobby' ? 2000 : G.pace ? G.pace(T) : 1500;
    function run() { stop(); if (T.mode !== 'many' || !T.code || document.hidden || dead) return; const id = timer = setTimeout(async () => { await sync(); if (timer === id) run() }, pace()) }
    function stop() { clearTimeout(timer); timer = 0 }
    async function kick() { stop(); await sync(); run() }
    function signal() {
      const s = $('#sig'), bad = fails > 1 || (T.mode === 'many' && T.code && navigator.onLine === false);
      if (bad && s.hidden) { s.hidden = false; s.textContent = 'Signal dropped. Your seat is safe, still trying.' }
      else if (!bad && !s.hidden) { s.hidden = true; s.textContent = ''; tell('Back at the table.') }
    }
    addEventListener('online', () => { fails = 0; kick() }); addEventListener('offline', signal);
    document.addEventListener('visibilitychange', () => document.hidden ? stop() : kick());

    /* ---------- what a game can do ---------- */
    /* put picks in. rows: [[round, data], ...] */
    T.play = (rows, seat) => {
      const who = seat || T.actor(T.at) || T.me;
      for (const [r, d] of rows) { (T.moves[r] = T.moves[r] || {})[who] = d; if (T.mode === 'many') { T.q = T.q.filter(m => m.r !== r); T.q.push({ r, d }) } }
      if (T.mode === 'one') { T.held = 0; while (last && T.open < last && !T.todo(T.open + 1).length) T.open++; }
      save(); paint(); if (T.mode === 'many') kick();
    };
    /* change the shared part. fn gets a copy and changes it. Gives up quietly if somebody else got in first */
    /* mine: this change is one player's own (a call, a time), so if another phone wrote first, put it on top of theirs instead of losing it */
    T.set = async (fn, reset, mine) => {
      const st = JSON.parse(JSON.stringify(T.st)); if (fn(st) === false) return;
      if (T.mode === 'one') { T.st = st; if (reset) { T.moves = {}; T.open = 0; T.at = 1; T.loc = {}; T.held = 0 } save(); return paint() }
      if (reset) T.asked = st.g;   /* this phone asked for the new game, so it goes straight in however the replies cross */
      try {
        let ok = await rpc('table_set', { p_code: T.code, p_key: T.key, p_v: T.v, p_state: st, p_reset: !!reset });
        for (let n = 0; mine && !ok && n < 8; n++) { await sync(); if (!T.code || dead) return; const z = JSON.parse(JSON.stringify(T.st)); if (fn(z) === false) break; ok = await rpc('table_set', { p_code: T.code, p_key: T.key, p_v: T.v, p_state: z, p_reset: false }) }
        if (reset) T.fresh_ok = true; fails = 0 } catch (e) { fails++; signal(); tell('That did not go through. Try again.') }
      return kick();
    };
    T.again = fn => {
      if (T.fresh) { T.fresh_ok = true; const s = T.fresh; T.loc = {}; apply(s); return paint() } if (G.dealt && T.mode === 'many' && T.st.p) T.st.p = T.here().map(x => x.s).slice(0, G.max || 12); /* late arrivals are in, leavers are out */
      return T.set(st => { st.g = (st.g || 1) + 1; fn && fn(st) }, true) };
    T.next = () => { T.at++; T.loc = {}; save(); paint() };
    T.paint = () => paint();
    T.tell = tell;
    function tell(t) { say.textContent = ''; setTimeout(() => { say.textContent = t }, 60) }
    /* "Dan has wandered off" plus a way round it */
    T.gone = r => { if (T.mode !== 'many') return ''; /* anybody with nothing in, player or watcher: a sleeping phone holds the round up either way */ const t = T.here().map(x => x.s).filter(s => !r || T.got(r, s) === undefined).filter(s => s !== T.me && !T.seat(s).on); return t.map(s => `<button type="button" class="u" data-do="drop:${s}">${esc(T.name(s))} dropped out. Go on without them</button>`).join('') };
    /* Somebody left, or their phone has been quiet for 20 seconds, and the game is waiting on them.
       wait(T): the seat, or seats, it needs next. skip(st, s, T): how to go on without them. Left out, their turn is passed over. duel: a game for exactly two. watch: with duel, anybody else sees the board instead of a holding page */
    const quiet = s => { const x = T.seat(s); return !x || x.x || !x.on };
    const pass = st => { for (const k of ['i', 'r', 'k', 'n']) if (typeof st[k] === 'number') { st[k]++; break } for (const k of ['t0', 'ph', 'on']) if (k in st) st[k] = 0 };
    function absent(s) {
      if (T.mode !== 'many' || !G.dealt || !T.st.g || T.done() || T.fresh) return s;
      const p = T.st.p || [], nm = x => esc(T.name(x, false)), say = t => `<div class="away"><p role="status">${t}</p></div>`;
      if (G.duel) {
        const o = p.filter(x => x !== T.me), left = o.find(x => (T.seat(x) || { x: 1 }).x);
        if (left) return { key: 'left', html: T.bar(esc(G.title)) + `<div class="cover"><h2 data-head tabindex="-1">${nm(left)} has left</h2><p>This one needs two players.</p><button type="button" class="main" data-do="leave">Back to movie night</button></div>` };
        if (!p.includes(T.me) && G.watch) return { ...s, html: s.html + say('This one is for two, so you are watching.') };
        if (!p.includes(T.me)) return { key: 'watch', html: T.bar(esc(G.title)) + `<div class="cover"><h2 data-head tabindex="-1">${nm(p[0])} against ${nm(p[1])}</h2><p>This one is for two, so you are watching. The result comes up here.</p></div>` };
        return s;
      }
      if (p.length && !p.includes(T.me)) return { ...s, html: s.html + say('This game had already started. You are in from the next one.') };
      const w = G.wait ? [].concat(G.wait(T)) : [], out = w.filter(x => x != null && x !== T.me && quiet(x)); if (!out.length || w.includes(T.me)) return s;
      /* one named player: only offer it when this phone has nothing else to tap */
      if (!Array.isArray(G.wait(T)) && [...s.html.matchAll(/<button[^>]*data-do="([^"]+)"[^>]*>/g)].some(m => !/^(exit|how)$/.test(m[1]) && !/ disabled/.test(m[0]))) return s;
      return { ...s, html: s.html + `<div class="away">${out.map(x => `<p role="status">${nm(x)}${(T.seat(x) || { x: 1 }).x ? ' has left' : "'s phone has gone quiet"}.</p><button type="button" data-do="goon:${x}">Go on without ${nm(x)}</button>`).join('')}</div>` };
    }
    T.waiting = r => { const t = T.todo(r).filter(s => s !== T.me); return t.length ? 'Waiting on ' + esc(list(t.map(s => T.name(s)))) + '.' : 'Everyone is in.' };
    /* one phone: cover the screen until it is in the right hands */
    T.cover = (s, line, btn) => T.mode === 'one' && T.held !== s ? { key: 'cover' + T.at + '-' + s, html: T.bar(G.title) + `<div class="cover"><h2 data-head tabindex="-1">Pass it to ${esc(T.name(s))}</h2><p>${line}</p><button type="button" class="main" data-do="hold:${s}">${btn || "I'm " + esc(T.name(s))}</button></div>` } : null;
    T.share = async (text, url) => {
      try { if (navigator.share) { await navigator.share({ text, url }); return } } catch (e) { if (e.name === 'AbortError') return }
      try { await navigator.clipboard.writeText(text + ' ' + url); note = 'Copied. Paste it into your chat.' } catch (e) { note = url }
      tell(note); const n = $('[data-note]'); if (n) n.textContent = note;
    };
    T.member = () => member;

    /* ---------- the join screen ---------- */
    const url = () => location.origin + location.pathname + '?t=' + T.code;
    function qr(t) {
      const q = qrcode(0, 'M'); q.addData(t); q.make(); const n = q.getModuleCount(); let d = '';
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (q.isDark(y, x)) { let w = 1; while (x + w < n && q.isDark(y, x + w)) w++; d += `M${x} ${y}h${w}v1h-${w}z`; x += w - 1 }
      return `<svg class="q" role="img" aria-label="QR code to join this table" viewBox="-3 -3 ${n + 6} ${n + 6}" shape-rendering="crispEdges"><path fill="#1b1210" d="${d}"/></svg>`;
    }
    const tabs = () => `<div class="tabs"><button type="button" aria-pressed="${T.mode === 'many'}" data-do="many">A phone each</button><button type="button" aria-pressed="${T.mode === 'one'}" data-do="one">Pass this one</button></div>`;
    const head = (t, how) => T.bar(`<span style="color:#efba52">${esc(G.film)}, ${esc(G.title)}</span>`) + `<div class="lob"><h1 data-head tabindex="-1">${t}</h1>` + (how ? `<p class="how">${how}</p>${T.code ? '' : eg()}` : '');
    const myName = () => T.typed != null ? T.typed : (member && member.name) || get('rd-table-name') || '';
    function lobby() {
      if (T.step === 'gone') return { key: 'gone', html: head('Table closed') + `<p class="how">Tables clear after twelve hours. Pull up a new one.</p><div class="foot"><button type="button" class="go" data-do="reset">New table</button></div></div>` };
      if (T.join && T.step === 'name') return { key: 'join', html: head('Take a seat', G.how) + `<form class="slip" data-form="sit"><label for="nm">Your name</label><input id="nm" maxlength="18" autocomplete="nickname" enterkeyhint="go" value="${esc(myName())}" placeholder="What the table calls you"><p class="err" role="alert" data-l="err"></p></form><p class="how" style="padding-top:12px">Table ${esc(T.join)}. No sign up.</p><div class="foot"><button type="button" class="go" data-do="sit">Sit down</button></div></div>`, live: { err: note } };
      if (T.mode === 'one') {
        const ok = T.names.length >= (G.oneMin || 2);
        return { key: 'one', html: head('Get everyone in', G.how) + tabs() + (solo1 ? `<div class="slip"><p style="font:400 30px/1.1 Anton,sans-serif">${G.oneHead}</p><p style="padding-top:8px;font-weight:500">${G.oneText}</p></div>` :
          `<form class="slip" data-form="add"><label for="nm">Who is playing?</label><div class="two"><input id="nm" maxlength="18" autocomplete="off" enterkeyhint="done" placeholder="Add a name"><button type="submit">Add</button></div><p class="err" role="alert" data-l="err"></p></form><div class="seats"><h2 data-l="n"></h2><ul data-l="who"></ul></div>`) +
          `<div class="foot"><button type="button" class="go" data-do="startOne" data-l="go"></button>${extra()}</div></div>`,
          live: { err: note, n: 'At the table: ' + T.names.length, who: T.names.map((n, i) => `<li>${esc(n)}<button type="button" data-do="cut:${i}" aria-label="Remove ${esc(n)}">Remove</button></li>`).join(''), go: solo1 ? 'Start' : ok ? 'Start with ' + T.names.length : 'Add ' + (m => m === 1 ? 'one more' : (m === 2 ? 'two' : m === 3 ? 'three' : m) + (T.names.length ? ' more' : ' names'))((G.oneMin || 2) - T.names.length) }, off: { go: !ok && !solo1 } };
      }
      if (T.step === 'name') return { key: 'name', html: head('Get everyone in', G.how) + tabs() + `<form class="slip" data-form="make"><label for="nm">Your name</label><input id="nm" maxlength="18" autocomplete="nickname" enterkeyhint="go" value="${esc(myName())}" placeholder="What the table calls you"><p class="err" role="alert" data-l="err"></p></form><div class="foot"><button type="button" class="go" data-do="make">Open a table</button><button type="button" class="u" data-do="havecode">Got a code?</button>${extra()}</div></div>`, live: { err: note } };
      const host = T.here()[0] || {}, mine = host.s === T.me || (T.seat(host.s) && !host.on), n = T.here().length, min = G.min || 2;
      return { key: 'lobby', html: head('Get everyone in', G.how) + `<div class="slip qr">${qr(url())}<div><p>Point a camera at this, or type</p><div class="code" aria-label="${T.code.split('').join(' ')}">${T.code}</div><p style="font-weight:500;font-size:16px;overflow-wrap:anywhere">at ${location.host}/join<br>No sign up.</p></div></div><button type="button" class="pill" data-do="text">Text ${friend ? esc(friend) : 'them'} the link</button><div data-l="pals"></div><p class="how" style="padding:8px 0 0;overflow-wrap:anywhere" data-note></p><div class="seats"><h2 data-l="n"></h2><ul data-l="who"></ul></div>${eg()}<div class="foot"><button type="button" class="go" data-do="start" data-l="go"></button></div></div>`,
        live: { pals: !member ? '' : !pals ? '<button type="button" class="pill" data-do="pals">Ask a member friend</button>' : typeof pals === 'string' ? `<p class="how" style="padding:12px 0 0">${esc(pals)}</p>` : pals.map((x, i) => `<button type="button" class="pill" data-do="ask:${i}">Send it to ${esc(x)}</button>`).join(''), n: 'At the table: ' + n, who: T.here().map(x => `<li>${esc(x.n)}<span>${x === host ? 'Host' : x.m ? 'Member' : 'Guest'}${x.s === T.me ? ', you' : ''}${x.on ? '' : ', signal gone'}</span></li>`).join(''), go: n < min ? 'Waiting for ' + (min - n === 1 ? 'one more' : min - n + ' more') : mine ? 'Start with ' + n : 'Waiting for ' + esc(host.n) + ' to start' }, off: { go: n < min || !mine } };
    }
    const extra = () => G.extra ? G.extra(T) : '';

    /* ---------- drawing. A screen is only rebuilt when it really changes, so a slider or a focus ring is never lost to a refresh ---------- */
    function paint() {
      const playing = T.step === 'play' || T.step === 'solo';
      if (T.step === 'play' && !T.fresh) while (T.open >= T.at && dead1(T.at)) { T.at++; T.loc = {}; if (T.open < T.at) save() }
      if (playing && G.clear) { const c = T.st.g + '-' + G.clear(T); if (c !== T.turn) { if (T.turn) T.loc = {}; T.turn = c } }   /* a new turn: forget what this phone had ticked or opened */
      const s = playing ? (T.step === 'solo' ? G.solo(T) : T.step === 'play' && !T.fresh && dead1(T.at) ? { key: 'skip' + T.at, html: T.bar(esc(G.title)) + '<div class="cover"><h2 data-head tabindex="-1">One turn short</h2><p>Somebody left before their go. Moving on to the next one.</p></div>' } : absent(G.draw(T))) : lobby();
      document.body.classList.toggle('lobby', !playing); document.body.dataset.k = s.tone || '';
      const moved = s.key !== lastKey;
      if (moved || s.html !== lastHTML) {
        const f = !moved && document.activeElement && el.contains(document.activeElement) ? document.activeElement.dataset.do || '' : '';
        el.innerHTML = s.html; if (moved && lastKey !== null) { scrollTo(0, 0); const h = $('[data-head]', el); if (h) h.focus({ preventScroll: true }) } else if (f) { const b = [...el.querySelectorAll('[data-do]')].find(x => x.dataset.do === f); if (b) b.focus({ preventScroll: true }) }
        lastKey = s.key; lastHTML = s.html; fillKeep = {};
      }
      for (const k in s.live || {}) if (fillKeep[k] !== s.live[k]) { fillKeep[k] = s.live[k]; const n = el.querySelector(`[data-l="${k}"]`); if (n) n.innerHTML = s.live[k] }
      for (const k in s.off || {}) { const n = el.querySelector(`[data-l="${k}"]`); if (n) n.disabled = !!s.off[k] }
      if (playing && G.after) G.after(T, el);
    }
    let fillKeep = {};

    /* ---------- buttons ---------- */
    const nm = () => { const i = $('#nm'); return i ? i.value.replace(/\s+/g, ' ').trim() : '' };
    const oops = t => { note = t; paint() };
    async function seat(fn, body) {
      const n = nm(); T.typed = n; if (!n) { oops('Pop a name in first.'); $('#nm').focus(); return }
      put('rd-table-name', n); T.key = rid(); note = ''; const b = $('.go'); b.disabled = true;
      try {
        const r = await rpc(fn, { ...body, p_key: T.key, p_name: n, p_member: !!member });
        if (!r) { b.disabled = false; return oops('That table has closed. Ask for a new link.') }
        if (r.full) { b.disabled = false; return oops('That table is full. Twelve is the limit.') }
        if (r.game !== G.id) { location.replace('/join.html?t=' + r.code); return }
        T.code = r.code; T.me = r.seat; T.step = 'lobby'; T.mode = 'many'; T.when = Date.now(); T.join = ''; history.replaceState(null, '', location.pathname); save(); await kick();
      } catch (e) { b.disabled = false; oops('No signal. Check your connection and try again.') }
    }
    const DO = {
      many() { T.mode = 'many'; note = ''; paint() }, one() { const n = nm(); T.mode = 'one'; note = ''; if (!T.names.length && (n || myName())) T.names = [n || myName()]; paint() },
      make: () => seat('table_create', { p_game: G.id, p_show: !!G.show }), sit: () => seat('table_join', { p_code: T.join }),
      havecode() { location.assign('/join.html') },
      add() { const n = nm(); if (!n) return oops('Pop a name in first.'); if (T.names.length > 11) return oops('Twelve is the limit.'); if (T.names.some(x => x.toLowerCase() === n.toLowerCase())) return oops('Already got one of those.'); T.names.push(n); note = ''; $('#nm').value = ''; paint(); $('#nm').focus() },
      cut(i) { T.names.splice(+i, 1); paint() },
      startOne() { if (nm() && !solo1) DO.add(); const n = solo1 ? ['The table'] : T.names; if (n.length < (G.oneMin || 2)) return; T.seats = n.map((x, i) => ({ s: i + 1, n: x, on: true })); T.me = 1; T.moves = {}; T.open = G.show ? 99 : 0; T.at = 1; T.held = 0; T.loc = {}; T.step = 'play'; T.when = Date.now(); T.st = { g: first() }; G.begin && G.begin(T.st, T); save(); paint() },
      start() { T.set(st => { if (st.g) return false; st.g = first(); G.begin && G.begin(st, T) }) },
      text: () => T.share((friend ? 'Hey ' + friend + ', ' : '') + G.invite, url()),
      async pals() {
        pals = 'Finding your friends.'; paint();
        try { const r = await window.RDAuth.rpc('friends_list'); if (!r || r.status !== 'ok') throw 0; pals = (r.friends || []).slice(0, 12).map(x => String(x.name || 'Member').slice(0, 32)); if (!pals.length) pals = 'No member friends yet. The link works for anyone.' } catch (e) { pals = 'Could not reach your friends list. The link works for anyone.' }
        paint();
      },
      ask: i => T.share('Hey ' + pals[+i] + ', ' + G.invite, url()),
      hold(s) { T.held = +s; save(); paint() },
      async drop(s) { try { await rpc('table_out', { p_code: T.code, p_key: T.key, p_seat: +s }) } catch (e) { } kick() },
      goon(s) { s = +s; T.set((st) => { if (![].concat(G.wait(T)).includes(s)) return false; return (G.skip || pass)(st, s, T) }) },
      next: () => T.next(),
      reset() { put(SAVE, null); location.replace(location.pathname) },
      exit() { if (T.step === 'play' && !T.done() || T.step === 'solo' && !G.soloDone(T)) { const d = $('#leave'); $('p', d).textContent = T.mode === 'many' ? 'The others can carry on without you.' : 'This game will be cleared.'; d.showModal() } else leave() },
      how() { $('#htp').showModal() }, shut() { $('#htp').close() },
      stay() { $('#leave').close() }, leave
    };
    function leave() {
      dead = true; stop(); if (T.mode === 'many' && T.code) rpc('table_out', { p_code: T.code, p_key: T.key }, true).catch(() => { });
      put(SAVE, null);
      try { const r = new URL(document.referrer); if (r.origin === location.origin && r.pathname !== location.pathname && r.pathname !== '/join.html' && history.length > 1) return history.back() } catch (e) { }
      location.assign('/?games=1');
    }
    document.addEventListener('click', e => {
      const b = e.target.closest('[data-do]'); if (!b || b.disabled) return; const [a, x] = b.dataset.do.split(':');
      if (G.on && G.on[a]) G.on[a](T, x, b); else if (DO[a]) DO[a](x);
    });
    document.addEventListener('submit', e => { e.preventDefault(); const f = e.target.dataset.form; if (DO[f]) DO[f]() });
    document.addEventListener('input', e => { if (e.target.id === 'nm') T.typed = e.target.value; if (G.input) G.input(T, e.target) });
    addEventListener('pageshow', e => { if (e.persisted && dead) location.reload() });

    /* ---------- open ---------- */
    document.body.insertAdjacentHTML('beforeend', `<div id="sig" role="status" hidden></div><dialog id="leave" aria-labelledby="lvh"><h2 id="lvh">Leave the game?</h2><p></p><button type="button" class="main" data-do="stay">Keep playing</button><button type="button" data-do="leave">Leave</button></dialog><dialog id="htp" aria-labelledby="hth"><h2 id="hth">${esc(G.title)}</h2><p>${G.how}</p>${eg()}<button type="button" class="main" data-do="shut">Got it</button></dialog>`);
    const p = new URLSearchParams(location.search), t = (p.get('t') || '').toUpperCase(), was = get(SAVE);
    const f = get('espFriend', sessionStorage); if (f) { put('espFriend', null, sessionStorage); if (Date.now() - f.at < 60000) friend = String(f.name || '').slice(0, 32) }
    if (was && Date.now() - was.when < 432e5 && (!t || t === was.code) && (was.step === 'lobby' || was.step === 'play')) {
      Object.assign(T, { mode: was.mode, step: was.step, code: was.code, key: was.key, me: was.me, at: was.at, q: was.q || [], held: was.held, names: was.names || [], when: was.when });
      if (was.one) Object.assign(T, was.one); else { T.st = was.step === 'play' && was.g ? { g: was.g } : {}; el.innerHTML = T.bar(''); dead = false; kick().then(() => { if (!T.seats.length && T.code) { signal(); if (fails) { $('#sig').hidden = false; $('#sig').textContent = 'No signal yet. Your seat is safe, still trying.' } } }) }
    } else if (/^[A-Z]{3}[2-9]$/.test(t)) T.join = t;
    if (T.seats.length || T.step === 'name') { if (G.boot) G.boot(T); paint() }
    const ready = f => document.readyState === 'complete' ? f() : addEventListener('load', f);
    ready(() => setTimeout(async () => {
      const A = window.RDAuth; if (!A || !A.signedIn()) return;
      try { const r = await A.rpc('member_load'); if (r && r.status === 'ok' && r.no) { member = { no: r.no, name: String(r.data && r.data.member && r.data.member.name || '').trim().slice(0, 18) }; const i = $('#nm'); if (i && !i.value && T.typed == null && T.mode === 'many') i.value = member.name; if (G.member) G.member(T); paint() } } catch (e) { }
    }, 0));
    return T;
  };
  /* the next number in a shuffle, the same on every phone. Every bit is well stirred, so % 2 and % 4 are as fair as % 7.
     The old one (x * 1103515245 + 12345) lost its low bits: the replicant was always the first player */
  window.RDTable.mix = x => { x = (x + 0x9E3779B9) >>> 0; x = Math.imul(x ^ x >>> 16, 0x21F0AAAD); x = Math.imul(x ^ x >>> 15, 0x735A2D97); return (x ^ x >>> 15) >>> 0 };
  /* where each game lives, for the join page and the site's Play menu */
  window.RDTable.where = { esp: '/esp.html', 'the-cut': '/games/the-cut.html', 'fifty-seconds': '/games/fifty-seconds.html', 'beach-bingo': '/games/beach-bingo.html', 'whatever': '/games/whatever.html', 'how-many-times': '/games/how-many-times.html', 'first-clean-shot': '/games/first-clean-shot.html', 'tps-report': '/games/tps-report.html', 'undercover-report': '/games/undercover-report.html', 'what-happened-first': '/games/what-happened-first.html', 'ten-frames': '/games/ten-frames.html', 'four-elements': '/games/four-elements.html', 'an-offer': '/games/an-offer.html', 'sector-7': '/games/sector-7.html', 'dare-ladder': '/games/dare-ladder.html', 'whose-pet': '/games/whose-pet.html', 'take-it-literally': '/games/take-it-literally.html', 'last-one-standing': '/games/last-one-standing.html', 'breaking-news': '/games/breaking-news.html', 'summon-me': '/games/summon-me.html', 'wishes': '/games/wishes.html', 'count-the-beat': '/games/count-the-beat.html', 'multiply': '/games/multiply.html', 'aztec-gold': '/games/aztec-gold.html', 'night-in-order': '/games/night-in-order.html', 'bad-jokes': '/games/bad-jokes.html', 'detroit-or-bh': '/games/detroit-or-bh.html', 'excellent-or-bogus': '/games/excellent-or-bogus.html', 'barbershop-debate': '/games/barbershop-debate.html', 'take-the-stairs': '/games/take-the-stairs.html', 'hot-seat': '/games/hot-seat.html', 'hidden': '/games/hidden.html', 'shrimp-list': '/games/shrimp-list.html', 'jungle-run': '/games/jungle-run.html', 'twelve-words': '/games/twelve-words.html', 'fact-or-bluff': '/games/fact-or-bluff.html', 'one-in-a-million': '/games/one-in-a-million.html', 'ninny-muggins': '/games/ninny-muggins.html', 'six-steps': '/games/six-steps.html', 'find-someone': '/games/find-someone.html', 'food-bracket': '/games/food-bracket.html', 'fill-the-canister': '/games/fill-the-canister.html', 'say-it': '/games/say-it.html', 'dig-at-tanis': '/games/dig-at-tanis.html', 'build-the-phone': '/games/build-the-phone.html', 'excuse': '/games/excuse.html', 'speak-whale': '/games/speak-whale.html', 'most-likely': '/games/most-likely.html', 'flick-golf': '/games/flick-golf.html', 'who-cops-it': '/games/who-cops-it.html', 'stepping-stones': '/games/stepping-stones.html', 'mathletes': '/games/mathletes.html', 'higher-lower': '/games/higher-lower.html', 'battle-of-wits': '/games/battle-of-wits.html', 'sorting-hat': '/games/sorting-hat.html', 'incident-report': '/games/incident-report.html', 'the-wink': '/games/the-wink.html', 'helicopter-list': '/games/helicopter-list.html', 'stare-down': '/games/stare-down.html', 'objection': '/games/objection.html', 'guess-the-year': '/games/guess-the-year.html', 'the-tangle': '/games/the-tangle.html', 'anyone-can-cook': '/games/anyone-can-cook.html', 'combination': '/games/combination.html', 'dream-job': '/games/dream-job.html', 'explain-yourself': '/games/explain-yourself.html', 'ligers': '/games/ligers.html', 'which-fork': '/games/which-fork.html', 'mother-says': '/games/mother-says.html', 'judges-card': '/games/judges-card.html', 'clap-it-back': '/games/clap-it-back.html', 'pub-quiz': '/games/pub-quiz.html', 'trust-your-feelings': '/games/trust-your-feelings.html', 'party-hangman': '/games/party-hangman.html', 'last-brownie': '/games/last-brownie.html', 'quick-draw': '/games/quick-draw.html', 'hide-three': '/games/hide-three.html', 'in-common': '/games/in-common.html', 'sneak-up': '/games/sneak-up.html', 'judgment-day': '/games/judgment-day.html', 'fill-the-chest': '/games/fill-the-chest.html', 'contraband': '/games/contraband.html', 'out-of-the-maze': '/games/out-of-the-maze.html', 'anagrams': '/games/anagrams.html', 'twenty-questions': '/games/twenty-questions.html', 'caption-contest': '/games/caption-contest.html', 'campfire': '/games/campfire.html', 'the-order': '/games/the-order.html', 'real-paint': '/games/real-paint.html', 'twenty-one': '/games/twenty-one.html', 'crane-stance': '/games/crane-stance.html', 'who-bears-it': '/games/who-bears-it.html', 'who-said-it': '/games/who-said-it.html', 'moving-day': '/games/moving-day.html', 'sit-in-a-circle': '/games/sit-in-a-circle.html', 'last-standing': '/games/last-standing.html', 'dice-baseball': '/games/dice-baseball.html', 'kansas-or-oz': '/games/kansas-or-oz.html', 'french-portrait': '/games/french-portrait.html', 'lock-on': '/games/lock-on.html', 'categories': '/games/categories.html', 'ten-foods': '/games/ten-foods.html', 'up-and-down': '/games/up-and-down.html', 'pull-a-face': '/games/pull-a-face.html', 'what-year': '/games/what-year.html', 'gopher-holes': '/games/gopher-holes.html', 'coat-check': '/games/coat-check.html', 'heat-vision': '/games/heat-vision.html', 'whats-it-worth': '/games/whats-it-worth.html', 'sell-it': '/games/sell-it.html', 'good-vibes': '/games/good-vibes.html', 'freeze': '/games/freeze.html', 'la-or-hk': '/games/la-or-hk.html', 'bunny-home': '/games/bunny-home.html', 'then-or-now': '/games/then-or-now.html', 'over-or-under': '/games/over-or-under.html', 'the-rat': '/games/the-rat.html', 'where-to': '/games/where-to.html', 'guilty-or-not': '/games/guilty-or-not.html', 'sharp-eyes': '/games/sharp-eyes.html', 'answer-the-phone': '/games/answer-the-phone.html', 'buy-or-sell': '/games/buy-or-sell.html', 'storm-duel': '/games/storm-duel.html', 'partners': '/games/partners.html', 'talk-your-way-in': '/games/talk-your-way-in.html', 'the-swap': '/games/the-swap.html', 'find-the-pea': '/games/find-the-pea.html', 'hero-or-villain': '/games/hero-or-villain.html', 'straight-face': '/games/straight-face.html', 'sound-check': '/games/sound-check.html', 'teacher-says': '/games/teacher-says.html', 'before-or-after': '/games/before-or-after.html', 'motion-tracker': '/games/motion-tracker.html', 'twenty-seconds': '/games/twenty-seconds.html', 'real-or-rekall': '/games/real-or-rekall.html', 'spot-the-replicant': '/games/spot-the-replicant.html', 'drill-deep': '/games/drill-deep.html', 'feet-up': '/games/feet-up.html', 'ants-eye-view': '/games/ants-eye-view.html', 'stack-training': '/games/stack-training.html', 'forest-talk': '/games/forest-talk.html', 'spot-the-change': '/games/spot-the-change.html', 'big-face': '/games/big-face.html', 'grab-it': '/games/grab-it.html', 'carpet-ride': '/games/carpet-ride.html', 'what-am-i': '/games/what-am-i.html', 'mission-fix': '/games/mission-fix.html', 'highland-games': '/games/highland-games.html', 'island-time': '/games/island-time.html', 'five-notes': '/games/five-notes.html', 'bobsled-run': '/games/bobsled-run.html', 'cornfield-ball': '/games/cornfield-ball.html', 'tear-it': '/games/tear-it.html', 'bluff-the-expert': '/games/bluff-the-expert.html', 'ask-nicely': '/games/ask-nicely.html', 'engine-noise': '/games/engine-noise.html', 'coop-charades': '/games/coop-charades.html', 'campfire-clues': '/games/campfire-clues.html', 'fine-machine': '/games/fine-machine.html', 'eleven-seconds': '/games/eleven-seconds.html', 'stay-polite': '/games/stay-polite.html', 'alias': '/games/alias.html', 'rope-team': '/games/rope-team.html', 'fish-story': '/games/fish-story.html', 'product-placement': '/games/product-placement.html', 'out-of-office': '/games/out-of-office.html', 'badge-hunt': '/games/badge-hunt.html', 'keep-it-spinning': '/games/keep-it-spinning.html', 'hide-the-scarab': '/games/hide-the-scarab.html', 'hot-and-cold': '/games/hot-and-cold.html', 'beep-talk': '/games/beep-talk.html', 'chopstick-challenge': '/games/chopstick-challenge.html', 'statues': '/games/statues.html', 'the-vault': '/games/the-vault.html', 'the-invention': '/games/the-invention.html', 'imaginary-feast': '/games/imaginary-feast.html', 'princess-lessons': '/games/princess-lessons.html', 'cartoon-physics': '/games/cartoon-physics.html', 'family-dinner': '/games/family-dinner.html', 'silent-picture': '/games/silent-picture.html', 'robot-moves': '/games/robot-moves.html', 'pulp-novel': '/games/pulp-novel.html', 'race-caller': '/games/race-caller.html', 'ring-name': '/games/ring-name.html', 'shape-shift': '/games/shape-shift.html' };
  window.RDTable.look = c => rpc('table_look', { p_code: c });
})();
