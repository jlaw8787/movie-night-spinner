/* Reel Dinner members area (Phase 2): the card button in the top bar opens My account, the home for friends,
   Dinner Duels (the Now Showing board), the inbox and alert settings. Guests see their guest pass and the offer.
   Everything talks to the Reel Dinner Supabase project through the functions in supabase/friends.sql, and only
   for the signed-in member. Invite links (reeldinner.com/?invite=CODE) land here: a guest sees who sent it and
   gets the member card offer, a member is added as a friend straight away (and handed the duel, if it's a duel link).
   Loads after app.js, account.js and match.js, and uses their globals: RDAuth, RDMatch, FILMS, member, saveMember,
   renderMember, openJoin, acctSignOut, acctDelete, mountModal, dismissModal, ESC, buzz. */
(function () {
  'use strict';
  const btn = document.getElementById('acctBtn');
  if (!btn) return;
  const inn = () => !!(globalThis.RDAuth && RDAuth.signedIn());
  const rpc = (fn, b) => RDAuth.rpc(fn, b || {});
  const dot = document.getElementById('acctDot');
  let FR = { friends: [], incoming: [], outgoing: [] }, frLoaded = false, DUELS = [], INBOX = [], PREFS = null, counts = { unread: 0, turns: 0 };
  let box = null, tab = 'card';

  const title = id => { const f = typeof FILMS !== 'undefined' && FILMS.find(x => x.id === id); return f ? f.title : String(id || '').replace(/ \(\d{4}\)$/, '') };
  const nm = w => (w && w.name) || 'A Galaxy Video member';
  const noFmt = n => n ? `No. ${String(n).slice(0, 3)} ${String(n).slice(3)}` : '';
  const VIBE = { comedy: 'Comedy', horror: 'Horror', family: 'Family', date: 'Date night', action: 'Action', any: 'Surprise me' };
  function ago(t) {
    const s = (Date.now() - new Date(t).getTime()) / 1000;
    if (s < 90) return 'Just now'; if (s < 3600) return `${Math.round(s / 60)} min ago`; if (s < 86400) return `${Math.round(s / 3600)}h ago`;
    const d = Math.round(s / 86400); return d === 1 ? 'Yesterday' : d < 7 ? `${d} days ago` : new Date(t).toLocaleDateString('en-AU', { day: 'numeric', month: 'short' });
  }
  const app = () => globalThis.REEL_NATIVE || !/^https?:$/.test(location.protocol) || /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  const inviteURL = c => (app() ? 'https://reeldinner.com/' : location.origin + '/') + '?invite=' + c;
  async function share(text, url, b) {
    try { if (navigator.share) { await navigator.share({ title: 'Reel Dinner', text }); return true } } catch (e) { return false }
    try { await navigator.clipboard.writeText(text); if (b) b.textContent = 'Copied, paste it in a text'; return true } catch (e) { if (b) b.textContent = url; return false }
  }
  /* a short line at the bottom of the screen */
  let toastEl = null, toastT = 0;
  function toast(t) {
    if (!toastEl) { toastEl = document.createElement('p'); toastEl.className = 'rd-toast'; toastEl.setAttribute('role', 'status'); document.body.appendChild(toastEl) }
    toastEl.textContent = t; toastEl.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => toastEl.classList.remove('on'), 5000);
  }

  /* ---------- the bell on the card button ---------- */
  function badge() {
    const n = inn() ? counts.unread + counts.turns : 0;
    if (dot) { dot.textContent = n > 9 ? '9+' : String(n); dot.hidden = !n }
    btn.setAttribute('aria-label', !inn() ? 'My account: guest pass' : n ? `My account: ${n} waiting` : 'My account');
    btn.classList.toggle('is-member', inn());
  }
  let pinging = false;
  async function ping() {
    if (!inn() || pinging || navigator.onLine === false) return badge();
    pinging = true;
    try {
      const r = await rpc('inbox_unread');
      if (r && r.status === 'ok') counts = { unread: +r.unread || 0, turns: +r.turns || 0 };
      if (!frLoaded) await loadFriends();
    } catch (e) { /* offline or signed out: the badge just stays as it was */ }
    pinging = false; badge();
  }
  let pt = 0;
  const startPing = () => { clearInterval(pt); if (!document.hidden && inn()) { ping(); pt = setInterval(ping, 60000) } else badge() };
  document.addEventListener('visibilitychange', startPing);
  addEventListener('rd-auth-lost', () => { counts = { unread: 0, turns: 0 }; badge() });

  async function loadFriends() {
    try { const r = await rpc('friends_list'); if (r && r.status === 'ok') { FR = r; frLoaded = true; if (globalThis.RDMatch) RDMatch.refresh() } } catch (e) { }
  }
  window.RDFriends = { friends: () => FR.friends || [], open: t => openPanel(t), refresh: () => { ping(); if (box && box.open) draw() } };

  /* ---------- My account ---------- */
  function openPanel(t) {
    if (box && box.open) { if (t) { tab = t; draw() } return }
    tab = t || (counts.turns ? 'duels' : counts.unread ? 'inbox' : 'card');
    box = document.createElement('dialog'); box.className = 'acct' + (cinema() ? ' cinema' : ''); box.setAttribute('aria-label', 'My account');
    box.innerHTML = `<div class="acct-in"><div class="acct-head" id="acctHead"></div><div class="acct-tabs" role="tablist" aria-label="My account" id="acctTabs"></div><div class="acct-body" id="acctBody" role="tabpanel"></div></div>`;
    box.addEventListener('click', e => { if (e.target === box) dismissModal(box) });
    mountModal(box, null, btn, () => { box = null });
    draw();
  }
  /* review 30: opened anywhere but Galaxy Video, the account is the cinema's (red and gold, a ticket) */
  const cinema = () => !document.body.classList.contains('in-shop');
  function head() {
    const h = box.querySelector('#acctHead');
    const brand = box.classList.contains('cinema') ? 'Reel Dinner' : 'Galaxy Video';
    if (!inn()) { h.innerHTML = `<p class="acct-k">${brand}</p><h2 class="acct-t">Guest pass</h2>`; return }
    const T = tier();
    h.innerHTML = `<p class="acct-k">${brand} <span class="acct-tier t-${T.k}">${ESC(T.name)}</span></p><h2 class="acct-t">${ESC((member && member.name) || 'Member')}</h2><p class="acct-no">${ESC(noFmt(member && member.no))}</p>`;
  }
  function tabs() {
    const T = [['card', 'My card', 0], ['duels', 'Duels', counts.turns], ['inbox', 'Inbox', counts.unread], ['friends', 'Friends', (FR.incoming || []).length], ['settings', 'Settings', 0]];
    const el = box.querySelector('#acctTabs');
    el.hidden = !inn();
    el.innerHTML = T.map(([k, l, n]) => `<button type="button" role="tab" data-tab="${k}" aria-selected="${tab === k}">${l}${n ? `<span class="acct-n" aria-label="${n} new">${n > 9 ? '9+' : n}</span>` : ''}</button>`).join('');
    el.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => { tab = b.dataset.tab; sub = null; draw() });
  }
  function draw() {
    if (!box) return;
    head(); tabs();
    const body = box.querySelector('#acctBody');
    if (!inn()) return guest(body);
    if (tab === 'card') return sub ? statPage(body, sub) : card(body);
    if (tab === 'duels') return duels(body);
    if (tab === 'inbox') return inbox(body);
    if (tab === 'friends') return friends(body);
    return settings(body);
  }
  const loading = (body, t) => { body.innerHTML = `<p class="acct-wait">${t}</p>` };
  const failed = (body, again) => { body.innerHTML = `<p class="acct-wait">${navigator.onLine === false ? "You're offline. Friends and duels need a connection." : "Couldn't reach Reel Dinner. Check your connection."}</p><div class="acct-acts"><button type="button" class="acct-go" id="acctAgain">Try again</button></div>`; body.querySelector('#acctAgain').onclick = again };

  function guest(body) {
    body.innerHTML = `${cardArt(true)}<p>You're on a guest pass. Everything works, saved on this device only.</p>
      <p>A free member card adds:</p>
      <ul class="acct-list"><li>Dinner Duel: swipe a deck, send it to a friend, and they swipe when they get to it</li><li>A friends list and an inbox for your turns and matches</li><li>Your picks, ticks, rentals, and saved drinks orders on every device you sign in on</li></ul>
      <div class="acct-acts"><button type="button" class="acct-go" id="acctJoin">Get your member card</button></div>
      <p class="acct-small"><a href="privacy.html">Privacy policy</a></p>`;
    body.querySelector('#acctJoin').onclick = () => { dismissModal(box); if (typeof openJoin === 'function') openJoin() };
  }

  /* ---------- My card: the card itself, your tier, the stats board, stamps and what you've got out ---------- */
  const TIERS = [
    { k: 'silver', name: 'Silver member', at: 0 },
    { k: 'gold', name: 'Gold member', at: 10 },
    { k: 'plat', name: 'Platinum member', at: 25 },
    { k: 'elite', name: 'Galaxy Elite', at: 50 }
  ];
  /* review 31: rentals and late fees are Galaxy Video's. Opened at the cinema the card counts films seen, on the cinema's own tiers */
  const CTIERS = [
    { k: 'silver', name: 'Matinee member', at: 0, u: 'film' },
    { k: 'gold', name: 'Gold Class', at: 10, u: 'film' },
    { k: 'plat', name: 'Front Row Club', at: 25, u: 'film' },
    { k: 'elite', name: 'Premiere Club', at: 50, u: 'film' }
  ];
  function tier() {
    const cin = !!(box && box.classList.contains('cinema'));
    const L = cin ? CTIERS : TIERS;
    const n = cin ? ((typeof watched !== 'undefined' && watched.size) || 0) : ((member && member.rentals) || 0);
    let i = 0; L.forEach((t, j) => { if (n >= t.at) i = j });
    return Object.assign({ n, u: cin ? 'film' : 'rental', cin, next: L[i + 1] || null }, L[i]);
  }
  function cardArt(guestCard) {
    const m = member || {}, no = String(m.no || '');
    if (box && box.classList.contains('cinema')) return `<div class="acct-tix" role="img" aria-label="${guestCard ? 'Your Reel Dinner guest pass' : `Your Reel Dinner member ticket, number ${ESC(no)}`}"><span class="tx-k">Admit one</span><span class="tx-n">${guestCard ? 'Guest pass' : ESC(m.name || 'Member')}</span>${guestCard ? '' : `<span class="tx-no">${ESC(noFmt(no))}</span>`}</div>`;
    const since = m.since ? new Date(m.since).toLocaleString('en-AU', { month: '2-digit', year: '2-digit' }) : '';
    return `<div class="acct-mc"><div class="mc${guestCard ? ' guest' : ''}" role="img" aria-label="${guestCard ? 'Your Galaxy Video guest pass' : `Your Galaxy Video member card, number ${ESC(no)}`}"><img class="mc-art" src="assets/brand/member-card.webp" alt="" width="1012" height="638" decoding="async">${guestCard ? '<span class="mc-guest" aria-hidden="true">Guest pass</span>' : ''}<p class="mc-no foil" aria-hidden="true">${ESC(no.slice(0, 3))} ${ESC(no.slice(3))}</p>${since ? `<p class="mc-since foil" aria-hidden="true">Member since ${ESC(since)}</p>` : ''}${typeof code39 === 'function' ? code39('GV' + no) : ''}${m.name ? `<span class="mc-sig" aria-hidden="true">${ESC(m.name)}</span><span class="mc-name-show foil" aria-hidden="true">${ESC(m.name)}</span>` : ''}</div></div>`;
  }
  /* stamps: once earned they stay on the card (saved with the member card, so they follow you to other phones) */
  const STAMPS = [
    ['rent1', 'First rental', 'Rent your first tape', s => s.rentals >= 1],
    ['rent10', 'Regular', 'Rent 10 tapes', s => s.rentals >= 10],
    ['rent25', 'Back room pass', 'Rent 25 tapes', s => s.rentals >= 25],
    ['seen25', 'Film buff', 'Tick off 25 films as seen', s => s.seen >= 25],
    ['stars10', 'Critic', 'Give 10 films your stars', s => s.rated >= 10],
    ['aisles5', 'Aisle hopper', 'Rent from 5 different aisles', s => s.aisles >= 5],
    ['friend1', 'Plus one', 'Make your first friend', s => s.friends >= 1],
    ['friend5', 'Dinner party', 'Have 5 friends', s => s.friends >= 5],
    ['match1', 'First match', 'Match a film in a Dinner Duel', s => s.matches >= 1],
    ['streak3', 'On a roll', '3 duel matches in a row with one friend', s => s.streak >= 3],
    ['clean', 'Good member', 'Rent 5 tapes with no late fees owing', s => s.rentals >= 5 && !s.late]
  ];
  function stats() {
    const m = member || {};
    const seenSet = typeof watched !== 'undefined' ? watched : new Set();
    const live = DUELS || [], fr = FR.friends || [];
    const done = live.filter(d => d.turn === 'done');
    const finished = live.filter(d => d.turn === 'done' || d.turn === 'decide');
    const late = typeof lateFees === 'function' ? lateFees() : [];
    return {
      rentals: m.rentals || 0, seen: seenSet.size || 0,
      rated: Object.keys(m.stars || {}).length, top: Object.values(m.stars || {}).filter(n => n >= 4).length,
      aisles: Object.keys(m.aisles || {}).length,
      fav: (Object.entries(m.aisles || {}).sort((a, b) => b[1] - a[1])[0] || [])[0] || '',
      friends: fr.length, streak: fr.reduce((n, f) => Math.max(n, f.streak || 0), 0),
      matches: Math.max(done.filter(d => d.state === 'matched').length, fr.some(f => (f.streak || 0) > 0) ? 1 : 0),
      duels: live.length, finished: finished.length, matchedN: done.filter(d => d.state === 'matched').length,
      late: late.length, owe: late.reduce((n, x) => n + Math.min(x.days, 10), 0),
      out: (m.out || []).filter(r => !seenSet.has(r.id)).map(r => ({ r, f: typeof FILMS !== 'undefined' && FILMS.find(x => x.id === r.id) })).filter(x => x.f)
    };
  }
  function earn(s) {
    if (!member) return [];
    member.stamps = member.stamps || {};
    const fresh = [];
    STAMPS.forEach(([k, name, , test]) => { if (!member.stamps[k] && test(s)) { member.stamps[k] = Date.now(); fresh.push(name) } });
    if (fresh.length) saveMember();
    return fresh;
  }
  async function card(body) {
    const paint = (loaded) => {
      if (!box || tab !== 'card') return;
      const s = stats(), T = tier(), fresh = loaded ? earn(s) : [];
      /* at the cinema, the stamps that are not about rentals or late fees */
      const SH = T.cin ? STAMPS.filter(x => !/^(rent|clean)/.test(x[0])) : STAMPS;
      const got = (member && member.stamps) || {};
      const pct = T.next ? Math.min(100, Math.round((T.n - T.at) / (T.next.at - T.at) * 100)) : 100;
      const left = T.next ? T.next.at - T.n : 0;
      const dash = v => loaded ? v : '<span class="acct-dim">..</span>';
      const rate = s.finished ? `${Math.round(s.matchedN / s.finished * 100)}%` : '0%';
      const tile = (n, l, sm, key) => `<li><button type="button" class="acct-stat" data-stat="${key}" aria-label="${ESC(l)}: ${String(n).replace(/<[^>]+>/g, '')}. Open the page"><b>${n}</b><span>${l}</span>${sm ? `<small>${sm}</small>` : ''}<i class="acct-more" aria-hidden="true">More</i></button></li>`;
      body.innerHTML = `${cardArt(false)}
        <div class="acct-tierbox t-${T.k}"><div class="acct-tierrow"><b>${ESC(T.name)}</b><small>${T.n} ${T.u}${T.n === 1 ? '' : 's'}${T.cin ? ' seen' : ''}</small></div>
          <div class="acct-bar" role="progressbar" aria-label="Progress to ${ESC(T.next ? T.next.name : 'the top')}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${pct}"><i style="width:${pct}%"></i></div>
          <p class="acct-small">${T.next ? `${left} more ${T.u}${left === 1 ? '' : 's'} to ${ESC(T.next.name)}.` : T.cin ? 'Top of the house. Best seat is yours.' : 'Top of the shop. The staff know your name.'}</p></div>
        ${fresh.length ? `<p class="acct-hint">New stamp${fresh.length > 1 ? 's' : ''}: ${fresh.map(ESC).join(', ')}.</p>` : ''}
        <h3 class="acct-h">Your stats</h3>
        <ul class="acct-stats">
          ${T.cin ? '' : tile(s.rentals, 'Rentals', s.fav ? `Usually in ${ESC(s.fav)}` : '', 'rentals')}
          ${tile(s.seen, 'Films seen', '', 'seen')}
          ${tile(s.top, 'On your top shelf', `${s.rated} rated`, 'top')}
          ${tile(dash(s.friends), 'Friends', '', 'friends')}
          ${tile(dash(s.duels), 'Duels on the board', 'Last 30 days', 'duels')}
          ${tile(dash(rate), 'Match rate', loaded ? `${s.matchedN} of ${s.finished} finished` : '', 'rate')}
          ${tile(dash(s.streak), 'Best streak', 'Matches in a row', 'streak')}
          ${globalThis.RDDrinks ? tile(RDDrinks.list('d').length + RDDrinks.list('o').length, 'Saved drinks', 'Drinks and orders', 'drinks') : ''}
          ${T.cin ? '' : tile(s.late ? `$${s.owe}.00` : '$0.00', 'Late fees', s.late ? `${s.late} tape${s.late > 1 ? 's' : ''} overdue` : 'Good member', 'late')}
        </ul>
        ${T.cin ? '<p class="acct-small">Your Galaxy Video card and rentals live inside the store.</p>' : ''}${!T.cin && s.out.length ? `<h3 class="acct-h">Out on rental</h3><ul class="acct-cards">${s.out.map(({ r, f }) => {
          const over = r.due < Date.now();
          return `<li class="acct-card${over ? ' hot' : ''}"><div class="acct-ct"><b>${ESC(f.title)}</b><small>${over ? '<span class="acct-fee">Overdue</span>' : ''}Due ${ESC(new Date(r.due).toLocaleString('en-AU', { weekday: 'short', day: 'numeric', month: 'short' }))}</small></div><div class="acct-cb"><button type="button" class="acct-go sm" data-rent="${ESC(f.id)}">Open the menu</button></div></li>` }).join('')}</ul>` : ''}
        <h3 class="acct-h">Stamps <small class="acct-small">${SH.filter(x => got[x[0]]).length} of ${SH.length}</small></h3>
        <ul class="acct-stamps">${SH.map(([k, name, how]) => `<li class="acct-stamp${got[k] ? ' on' : ''}"><span class="acct-ink" aria-hidden="true">${got[k] ? '&#9733;' : ''}</span><b>${ESC(name)}</b><small>${got[k] ? `Earned ${ESC(new Date(got[k]).toLocaleDateString('en-AU', { day: 'numeric', month: 'short', year: 'numeric' }))}` : ESC(how)}</small></li>`).join('')}</ul>
        <div class="acct-acts"><button type="button" class="acct-ghost" id="acctShop">Go to Galaxy Video</button></div>`;
      body.querySelectorAll('[data-rent]').forEach(b => b.onclick = () => { const f = FILMS.find(x => x.id === b.dataset.rent); if (!f) return; dismissModal(box); if (typeof openRentalMenu === 'function') openRentalMenu(f) });
      body.querySelector('#acctShop').onclick = () => { dismissModal(box); const b = document.getElementById('viewShopBtn'); if (b) b.click() };
      body.querySelectorAll('[data-stat]').forEach(b => b.onclick = () => {
        if (b.dataset.stat === 'duels') { tab = 'duels'; sub = null; return draw() }
        sub = b.dataset.stat; statBack = b.dataset.stat; draw(); const top = box && box.querySelector('.acct-body'); if (top) top.scrollTop = 0;
      });
      if (statBack) { const b = body.querySelector(`[data-stat="${statBack}"]`); if (loaded) statBack = null; if (b) b.focus() }
    };
    paint(false);
    try { const [r] = await Promise.all([rpc('duels_list'), loadFriends()]); if (r && r.status === 'ok') DUELS = r.duels || [] } catch (e) { }
    paint(true);
  }

  /* ---------- My card, stat pages: each tile on the stats board opens the list behind its number ---------- */
  let sub = null, statBack = null, drinkOff = null;
  addEventListener('rd-drinks', () => { if (box && box.open && inn() && tab === 'card' && sub === 'drinks') draw() });
  const filmOf = id => typeof FILMS !== 'undefined' ? FILMS.find(x => x.id === id) : null;
  const thumb = f => typeof TMDB_POSTERS !== 'undefined' && f && TMDB_POSTERS[f.id] ? `<img class="acct-th" src="${TMDB_IMG}w92${TMDB_POSTERS[f.id]}" alt="" loading="lazy" crossorigin="anonymous" onerror="this.remove()">` : '<span class="acct-th" aria-hidden="true"></span>';
  const starsOf = id => { const n = (member && member.stars && member.stars[id]) || 0; return n ? `<span class="acct-stars" aria-label="${n} star${n > 1 ? 's' : ''}">${'&#9733;'.repeat(n)}<i>${'&#9733;'.repeat(5 - n)}</i></span>` : '' };
  const day = t => new Date(t).toLocaleDateString('en-AU', { day: 'numeric', month: 'short', year: 'numeric' });
  const filmRow = (f, sm, extra) => `<li class="acct-fr">${thumb(f)}<div class="acct-frt"><b>${ESC(f.title)} <span>${f.year}</span></b>${sm ? `<small>${sm}</small>` : ''}</div><div class="acct-frb">${extra || ''}<button type="button" class="acct-go sm" data-film="${ESC(f.id)}">Menu</button></div></li>`;
  async function statPage(body, key) {
    if (key !== 'drinks' && (!frLoaded || !DUELS.length)) { try { const [r] = await Promise.all([rpc('duels_list'), frLoaded ? 0 : loadFriends()]); if (r && r.status === 'ok') DUELS = r.duels || [] } catch (e) { } }
    if (!box || tab !== 'card' || sub !== key) return;
    const s = stats(), m = member || {}, seenSet = typeof watched !== 'undefined' ? watched : new Set();
    const top = (h, k) => `<button type="button" class="acct-back" id="acctBack">Back to My card</button><h3 class="acct-h acct-sh">${h}</h3>${k ? `<p class="acct-small acct-sk">${k}</p>` : ''}`;
    const done = (DUELS || []).filter(d => d.turn === 'done' || d.turn === 'decide');
    let html = '';
    if (key === 'rentals') {
      const aisles = Object.entries(m.aisles || {}).sort((a, b) => b[1] - a[1]), most = aisles.length ? aisles[0][1] : 1;
      const log = (m.log || []).map(r => ({ r, f: filmOf(r.id) })).filter(x => x.f);
      html = top(`${s.rentals} rental${s.rentals === 1 ? '' : 's'}`, tier().next ? `${tier().next.at - s.rentals} more to ${ESC(tier().next.name)}.` : 'Top of the shop.')
        + (s.out.length ? `<h4 class="acct-h4">Out on rental</h4><ul class="acct-frs">${s.out.map(({ r, f }) => filmRow(f, `${r.due < Date.now() ? '<span class="acct-fee">Overdue</span> ' : ''}Due ${ESC(day(r.due))}`)).join('')}</ul>` : '')
        + `<h4 class="acct-h4">Recent rentals</h4>${log.length ? `<ul class="acct-frs">${log.slice(0, 30).map(({ r, f }) => filmRow(f, `Rented ${ESC(day(r.at))}`)).join('')}</ul>` : `<p class="acct-small">Your rentals show up here from your next one on. Older ones only kept a count.</p>`}`
        + (aisles.length ? `<h4 class="acct-h4">Your aisles</h4><ul class="acct-bars">${aisles.map(([a, n]) => `<li><span>${ESC(a)}</span><i style="--w:${Math.round(n / most * 100)}%"></i><b>${n}</b></li>`).join('')}</ul>` : '');
    } else if (key === 'seen') {
      const list = [...seenSet].map(filmOf).filter(Boolean).sort((a, b) => a.title.localeCompare(b.title));
      html = top(`${list.length} film${list.length === 1 ? '' : 's'} seen`, list.length ? 'Every film you\'ve ticked off, with your stars.' : 'Tick a film as seen from its menu and it lands here.')
        + (list.length > 6 ? `<input type="search" class="acct-find" id="acctFind" placeholder="Find a film" aria-label="Find a film you've seen" autocomplete="off">` : '')
        + `<ul class="acct-frs" id="acctList">${list.map(f => filmRow(f, starsOf(f.id) || '<span class="acct-dim">Not rated</span>')).join('')}</ul>`;
    } else if (key === 'top') {
      const rated = Object.entries(m.stars || {}).map(([id, n]) => ({ f: filmOf(id), n })).filter(x => x.f && x.n);
      html = top(`Your top shelf`, rated.length ? `${s.top} film${s.top === 1 ? '' : 's'} on 4 or 5 stars, ${rated.length} rated in all. Change stars from a film's menu.` : 'Give a film your stars from its menu and it lands here.')
        + [5, 4, 3, 2, 1].map(n => { const l = rated.filter(x => x.n === n).sort((a, b) => a.f.title.localeCompare(b.f.title)); return l.length ? `<h4 class="acct-h4">${'&#9733;'.repeat(n)} <small>${n} star${n > 1 ? 's' : ''}, ${l.length}</small></h4><ul class="acct-frs">${l.map(x => filmRow(x.f, '')).join('')}</ul>` : '' }).join('');
    } else if (key === 'friends' || key === 'streak') {
      const fr = (FR.friends || []).slice().sort((a, b) => key === 'streak' ? (b.streak || 0) - (a.streak || 0) || nm(a).localeCompare(nm(b)) : nm(a).localeCompare(nm(b)));
      const together = f => done.filter(d => d.friend && d.friend.id === f.id && d.state === 'matched').length;
      const best = Math.max(1, ...fr.map(f => f.streak || 0));
      html = top(key === 'streak' ? `Best streak: ${s.streak}` : `${fr.length} friend${fr.length === 1 ? '' : 's'}`, key === 'streak' ? 'Dinner Duel matches in a row with each friend.' : fr.length ? 'Your friends on Reel Dinner and how your duels go.' : 'Send your invite link from the Friends tab.')
        + (fr.length ? `<ul class="acct-cards">${fr.map(f => `<li class="acct-card"><div class="acct-ct"><b>${ESC(nm(f))}</b><small>${f.streak > 0 ? `${f.streak} match${f.streak > 1 ? 'es' : ''} in a row` : 'No streak yet'}</small></div>
            ${key === 'streak' ? `<div class="acct-bars one"><i style="--w:${Math.round((f.streak || 0) / best * 100)}%"></i></div>` : `<p class="acct-cl">${together(f)} match${together(f) === 1 ? '' : 'es'} on the board</p>`}
            <div class="acct-cb"><button type="button" class="acct-go sm" data-duelto="${ESC(f.id)}">Send a duel</button></div></li>`).join('')}</ul>` : '')
        + `<div class="acct-acts"><button type="button" class="acct-ghost" data-tabgo="friends">Manage friends</button></div>`;
    } else if (key === 'rate') {
      html = top(`Match rate: ${s.finished ? Math.round(s.matchedN / s.finished * 100) : 0}%`, s.finished ? `${s.matchedN} of ${s.finished} finished duels matched in the last 30 days.` : 'Finish a Dinner Duel and it counts here.')
        + (done.length ? `<ul class="acct-cards">${done.map(d => { const f = filmOf(d.match); return `<li class="acct-card"><div class="acct-ct"><b>${d.friend ? ESC(nm(d.friend)) : 'Link duel'}</b><small>${ESC(ago(d.at))}</small></div>
            <p class="acct-cl">${d.state === 'matched' ? `Matched on <b>${ESC(f ? f.title : title(d.match))}</b>` : d.state === 'settled' ? `No match. The wheel picked <b>${ESC(f ? f.title : title(d.match))}</b>` : 'No match yet. Spin for it.'}</p>
            ${f ? `<div class="acct-cb"><button type="button" class="acct-go sm" data-film="${ESC(f.id)}">Open the menu</button></div>` : ''}</li>` }).join('')}</ul>` : '')
        + `<div class="acct-acts"><button type="button" class="acct-ghost" data-tabgo="duels">Open the board</button></div>`;
    } else if (key === 'late') {
      const late = typeof lateFees === 'function' ? lateFees() : [];
      html = top(late.length ? `Late fees: $${s.owe}.00` : 'No late fees', late.length ? 'A dollar a day per tape, never more than $10 a tape. Joke money, real guilt. Return a tape or tick the film as seen and the fee goes.' : 'Good member. Nothing overdue.')
        + (late.length ? `<ul class="acct-frs">${late.map(x => filmRow(x.f, `<span class="acct-fee">${x.days} day${x.days > 1 ? 's' : ''} late</span> $${Math.min(x.days, 10)}.00`, `<button type="button" class="acct-ghost sm" data-return="${ESC(x.f.id)}">Return</button>`)).join('')}</ul>` : '')
        + (s.out.length && !late.length ? `<h4 class="acct-h4">Out on rental</h4><ul class="acct-frs">${s.out.map(({ r, f }) => filmRow(f, `Due ${ESC(day(r.due))}`)).join('')}</ul>` : '');
    }
    if (key === 'drinks') {
      /* saved at the Refreshment Station (saved-drinks.js). Drinks off a grown-up menu stay hidden with Kids mode or No alcohol on */
      let dry = typeof kidsMode !== 'undefined' && kidsMode; try { dry = dry || !!JSON.parse(localStorage.getItem('mns-diet') || '{}').af } catch (e) { }
      const show = l => l.map(i => Object.assign({}, i, { r: i.r.filter(r => !dry || !r[5]) })).filter(i => i.r.length);
      const O = show(RDDrinks.list('o')), D = show(RDDrinks.list('d')), film = u => u.replace(/ \(\d{4}\)$/, '');
      const go = i => i.k === 'd' && !/^menu\|/.test(i.r[0][0]) ? '/refreshments?mix=' + encodeURIComponent(i.r[0][0]) : '/refreshments#saved=' + encodeURIComponent(i.id);
      const off = (i, n) => `<button type="button" class="acct-x" data-doff="${ESC(i.id)}" aria-label="Take ${ESC(n)} off My card">&times;</button>`;
      html = top('Saved drinks', O.length || D.length ? '' : 'Nothing saved yet. Make a drink or an order at the Refreshment Station, then tap Save to My card.')
        + (drinkOff ? `<div class="acct-hint acct-undo"><span>Taken off</span><button type="button" class="acct-ghost sm" id="acctUndo">Undo</button></div>` : '')
        + (O.length ? `<h4 class="acct-h4">Orders</h4><ul class="acct-cards">${O.map(i => { const c = i.r.reduce((a, r) => a + r[2], 0), n = i.u ? film(i.u) : 'Drinks order'; return `<li class="acct-card"><div class="acct-ct"><b>${ESC(n)}</b><small>${c} cup${c === 1 ? '' : 's'}, ${ESC(day(i.t))}</small></div>
            <p class="acct-cl">${i.r.map(r => `${r[1] ? `<b>${ESC(r[1])}:</b> ` : ''}${r[2] > 1 ? r[2] + ' x ' : ''}${ESC(r[3])}`).join('<br>')}</p><div class="acct-cb"><a class="acct-go sm" href="${go(i)}">Order it again</a>${off(i, 'the ' + n + ' order')}</div></li>` }).join('')}</ul>` : '')
        + (D.length ? `<h4 class="acct-h4">Drinks</h4><ul class="acct-frs">${D.map(i => `<li class="acct-fr"><span class="acct-cup" style="background:${ESC(i.r[0][4])}" aria-hidden="true"></span><div class="acct-frt"><b>${ESC(i.r[0][3])}</b>${i.u ? `<small>${ESC(film(i.u))}</small>` : ''}</div><div class="acct-frb"><a class="acct-go sm" href="${go(i)}" aria-label="Pour the ${ESC(i.r[0][3])} again">Pour it</a>${off(i, i.r[0][3])}</div></li>`).join('')}</ul>` : '')
        + '<div class="acct-acts"><a class="acct-ghost" href="/refreshments">Go to the Refreshment Station</a></div>';
    }
    body.innerHTML = `<div class="acct-statpage">${html}</div>`;
    body.querySelectorAll('[data-doff]').forEach(b => b.onclick = () => { drinkOff = RDDrinks.remove(b.dataset.doff); if (typeof queueSync === 'function') queueSync(); statPage(body, key) });
    const un = body.querySelector('#acctUndo'); if (un) un.onclick = () => { RDDrinks.add(drinkOff); drinkOff = null; if (typeof queueSync === 'function') queueSync(); statPage(body, key) };
    const back = body.querySelector('#acctBack'); back.onclick = () => { sub = null; drinkOff = null; draw() }; back.focus();
    body.querySelectorAll('[data-film]').forEach(b => b.onclick = () => { const f = filmOf(b.dataset.film); if (!f) return; dismissModal(box); if (typeof openRentalMenu === 'function') openRentalMenu(f) });
    body.querySelectorAll('[data-tabgo]').forEach(b => b.onclick = () => { tab = b.dataset.tabgo; sub = null; draw() });
    body.querySelectorAll('[data-duelto]').forEach(b => b.onclick = () => { const f = (FR.friends || []).find(x => x.id === b.dataset.duelto); dismissModal(box); if (globalThis.RDMatch) RDMatch.newDuel(f ? { id: f.id, name: nm(f) } : undefined) });
    body.querySelectorAll('[data-return]').forEach(b => b.onclick = () => { m.out = (m.out || []).filter(r => r.id !== b.dataset.return); if (typeof saveMember === 'function') saveMember(); if (typeof renderMember === 'function') renderMember(); statPage(body, key) });
    const find = body.querySelector('#acctFind');
    if (find) find.oninput = () => { const q = find.value.trim().toLowerCase(); body.querySelectorAll('#acctList .acct-fr').forEach(li => { li.hidden = !!q && !li.querySelector('b').textContent.toLowerCase().includes(q) }) };
  }

  /* Now Showing: every live duel and whose turn it is */
  async function duels(body) {
    loading(body, 'Checking the board');
    let r, qz = null; try { [r, qz] = await Promise.all([rpc('duels_list'), rpc('quiz_list').catch(() => null)]) } catch (e) { return failed(body, () => duels(body)) }
    if (!box || tab !== 'duels') return;
    DUELS = (r && r.duels) || [];
    const QZ = (qz && qz.quizzes) || [];
    counts.turns = DUELS.filter(d => d.turn === 'you' && d.friend || d.turn === 'decide').length + QZ.filter(q => q.turn === 'you').length; badge(); tabs();
    const line = d => {
      const who = d.friend ? ESC(nm(d.friend)) : 'your link';
      if (d.turn === 'done') return `${d.state === 'settled' ? 'The wheel picked' : 'Matched on'} <b>${ESC(title(d.match))}</b>`;
      if (d.turn === 'decide') return 'No match. Spin for it.';
      if (d.final && d.fc && d.fc.round > 1 || d.final && d.fc && d.fc.phase === 'h2h') { const at = d.fc.phase === 'h2h' ? 'head to head' : `round ${d.fc.round}`; return d.turn === 'you' ? `Final Cut, ${at}. Your turn.` : `Final Cut, ${at}. Waiting on ${who}.` }
      if (d.turn === 'you') return d.mine ? `Your turn. ${d.mine} of ${d.n} swiped.` : 'Your turn.';
      return d.friend ? `Waiting on ${who}. ${d.their_n} of ${d.n} swiped.` : 'Nobody has opened your link yet.';
    };
    const act = d => d.turn === 'done' ? 'Open the menu' : d.turn === 'decide' ? 'Spin for it' : d.turn === 'you' ? (d.final && d.fc && (d.fc.round > 1 || d.fc.phase === 'h2h') ? 'Play your turn' : d.mine ? 'Keep swiping' : 'Play') : d.friend ? 'Have a look' : 'Send the link';
    body.innerHTML = `<div class="acct-acts"><button type="button" class="acct-go" id="acctNewDuel">New Dinner Duel</button></div>
      ${DUELS.length ? `<ul class="acct-cards">${DUELS.map(d => `<li class="acct-card${d.turn === 'you' || d.turn === 'decide' ? ' hot' : ''}">
        <div class="acct-ct"><b>${d.friend ? ESC(nm(d.friend)) : 'Link duel'}</b><small>${d.final ? 'Final Cut · ' : ''}${ESC(VIBE[d.vibe] || 'Surprise me')} · ${ESC(ago(d.at))}</small></div>
        <p class="acct-cl">${line(d)}</p>
        <div class="acct-cb"><button type="button" class="acct-go sm" data-duel="${ESC(d.id)}">${act(d)}</button><button type="button" class="acct-ghost sm" data-close="${ESC(d.id)}">Close</button></div></li>`).join('')}</ul>`
        : `<p class="acct-wait">No duels going. Start one and send it to a friend, they swipe whenever they get to it.</p>`}
      <h3 class="acct-h">Quiz challenges</h3>
      ${QZ.length ? `<ul class="acct-cards">${QZ.map(q => { const n = ESC(nm(q.friend)), mine = q.me === 1 ? q.from_score : q.to_score, theirs = q.me === 1 ? q.to_score : q.from_score;
        const ln = q.turn === 'you' ? `${n} got ${q.from_score}/10. Your turn.` : q.turn === 'them' ? `You got ${q.from_score}/10. Waiting on ${n}.` : `You ${mine}, ${n} ${theirs}.`;
        return `<li class="acct-card${q.turn === 'you' ? ' hot' : ''}"><div class="acct-ct"><b>${n}</b><small>${ESC(ago(q.at))}</small></div><p class="acct-cl">${ln}</p>
        <div class="acct-cb"><button type="button" class="acct-go sm" data-qz="${ESC(q.id)}">${q.turn === 'you' ? 'Play' : q.turn === 'done' ? 'See the result' : 'Rematch'}</button><button type="button" class="acct-ghost sm" data-qclose="${ESC(q.id)}">Close</button></div></li>` }).join('')}</ul>`
        : `<p class="acct-wait">No quiz challenges yet. Play one in Quiz night, or tap Quiz next to a friend.</p>`}`;
    body.querySelectorAll('[data-qz]').forEach(b => b.onclick = () => {
      const q = QZ.find(x => x.id === b.dataset.qz); if (!q) return; dismissModal(box);
      if (q.turn === 'you') RDQuiz.play(q); else if (q.turn === 'done') RDQuiz.result(q); else RDQuiz.challenge({ id: q.friend && q.friend.id, name: nm(q.friend) });
    });
    body.querySelectorAll('[data-qclose]').forEach(b => b.onclick = async () => {
      if (!b.classList.contains('arm')) { b.classList.add('arm'); b.textContent = 'Tap again to close'; setTimeout(() => { if (b.isConnected) { b.classList.remove('arm'); b.textContent = 'Close' } }, 5000); return }
      b.disabled = true;
      try { await rpc('quiz_close', { p_id: b.dataset.qclose }); duels(body) } catch (e) { b.disabled = false; toast("Couldn't close it. Check your connection.") }
    });
    body.querySelector('#acctNewDuel').onclick = () => { dismissModal(box); RDMatch.newDuel() };
    body.querySelectorAll('[data-duel]').forEach(b => b.onclick = async () => {
      const d = DUELS.find(x => x.id === b.dataset.duel); if (!d) return;
      if (d.turn === 'them' && !d.friend && d.code) {
        const url = inviteURL(d.code);
        return share(`${(member && member.name) || 'Your friend'} sent you a Dinner Duel on Reel Dinner. Swipe ${d.n} films and if we both keep one, dinner's sorted: ${url}`, url, b);
      }
      dismissModal(box);
      if (d.turn === 'done' && d.match) RDMatch.openFilm(d.match); else RDMatch.openDuel(d.id);
    });
    body.querySelectorAll('[data-close]').forEach(b => b.onclick = async () => {
      if (!b.classList.contains('arm')) { b.classList.add('arm'); b.textContent = 'Tap again to close'; setTimeout(() => { if (b.isConnected) { b.classList.remove('arm'); b.textContent = 'Close' } }, 5000); return }
      b.disabled = true;
      try { await rpc('duel_close', { p_id: b.dataset.close }); duels(body) } catch (e) { b.disabled = false; toast("Couldn't close it. Check your connection.") }
    });
  }

  /* the inbox: only things a friend did */
  const LINES = {
    friend_joined: i => [`<b>${ESC(nm(i.from))}</b> opened your invite. You're friends now.`, 'Send a duel', 'duelfriend'],
    friend_request: i => [`<b>${ESC(nm(i.from))}</b> wants to add you as a friend.`, null, 'request'],
    friend_accepted: i => [`<b>${ESC(nm(i.from))}</b> said yes. You're friends now.`, 'Send a duel', 'duelfriend'],
    duel_new: i => [`<b>${ESC(nm(i.from))}</b> sent you a Dinner Duel. Your turn.`, 'Play', 'duel'],
    duel_match: i => [`You and <b>${ESC(nm(i.from))}</b> both kept <b>${ESC(title(i.film))}</b>. Dinner's sorted.`, 'Open the menu', 'film'],
    duel_turn: i => [`Your turn in your Final Cut with <b>${ESC(nm(i.from))}</b>. The shortlist got shorter.`, 'Play your turn', 'duel'],
    duel_nomatch: i => [`No match with <b>${ESC(nm(i.from))}</b>. Time for a tie-breaker spin.`, 'Spin for it', 'duel'],
    duel_settled: i => [`The wheel picked <b>${ESC(title(i.film))}</b> for you and <b>${ESC(nm(i.from))}</b>.`, 'Open the menu', 'film'],
    quiz_new: i => { const q = i.quiz || {}; return [`<b>${ESC(nm(i.from))}</b> challenged you to Quiz night. They got <b>${+q.from_score}/10</b>.${q.turn === 'done' ? ' You played it.' : ''}`, q.turn === 'you' ? 'Play' : 'See the result', 'quiz'] },
    quiz_done: i => { const q = i.quiz || {}, w = q.to_score > q.from_score || (q.to_score === q.from_score && q.to_secs < q.from_secs) ? -1 : q.to_score === q.from_score && q.to_secs === q.from_secs ? 0 : 1;
      return [`<b>${ESC(nm(i.from))}</b> played your quiz: ${ESC(nm(i.from))} ${+q.to_score}, you ${+q.from_score}. ${w > 0 ? 'You win.' : w < 0 ? 'They win.' : 'Dead heat.'}`, 'Rematch', 'quizfriend'] },
    late_fee: i => [`<span class="acct-fee">Galaxy Video late fee</span> Your copy of <b>${ESC(title(i.film))}</b> is overdue. Please be kind, rewind and swipe. <b>${ESC(nm(i.from))}</b> is waiting.`, 'Swipe now', 'duel']
  };
  async function inbox(body) {
    loading(body, 'Checking your inbox');
    let r; try { r = await rpc('inbox_list') } catch (e) { return failed(body, () => inbox(body)) }
    if (!box || tab !== 'inbox') return;
    INBOX = (r && r.items) || [];
    const pending = new Set((FR.incoming || []).map(f => f.id));
    body.innerHTML = INBOX.length ? `<ul class="acct-cards">${INBOX.map(i => {
      const L = LINES[i.kind]; if (!L) return '';
      const [text, label, kind] = L(i);
      const req = kind === 'request' && i.from && pending.has(i.from.id);
      return `<li class="acct-card${i.read ? '' : ' new'}"><p class="acct-cl">${text}</p><div class="acct-cb"><small>${ESC(ago(i.at))}</small>
        ${req ? `<button type="button" class="acct-go sm" data-yes="${ESC(i.from.id)}">Accept</button><button type="button" class="acct-ghost sm" data-no="${ESC(i.from.id)}">No thanks</button>`
          : label && (kind !== 'duel' || i.duel) && (kind !== 'film' || i.film) && (kind !== 'duelfriend' && kind !== 'quizfriend' || i.from) && (kind !== 'quiz' || i.quiz) ? `<button type="button" class="acct-go sm" data-act="${kind}" data-i="${i.id}">${label}</button>` : ''}
        <button type="button" class="acct-x" data-del="${i.id}" aria-label="Delete this line">&times;</button></div></li>`;
    }).join('')}</ul><div class="acct-acts"><button type="button" class="acct-ghost sm" id="acctClear">Clear all</button></div>` : `<p class="acct-wait">Nothing yet. Turns, matches, quiz challenges and friend requests land here.</p>`;
    wireRequests(body, () => inbox(body));
    body.querySelectorAll('[data-act]').forEach(b => b.onclick = () => {
      const i = INBOX.find(x => String(x.id) === b.dataset.i); if (!i) return;
      dismissModal(box);
      if (b.dataset.act === 'quiz') return i.quiz.turn === 'you' ? RDQuiz.play(i.quiz) : RDQuiz.result(i.quiz);
      if (b.dataset.act === 'quizfriend') return RDQuiz.challenge({ id: i.from.id, name: nm(i.from) });
      if (b.dataset.act === 'duel') RDMatch.openDuel(i.duel);
      else if (b.dataset.act === 'film') RDMatch.openFilm(i.film);
      else RDMatch.newDuel({ id: i.from.id, name: nm(i.from) });
    });
    body.querySelectorAll('[data-del]').forEach(b => b.onclick = async () => {
      b.disabled = true;
      try { await rpc('inbox_delete', { p_ids: [+b.dataset.del] }); const li = b.closest('li'); li && li.remove(); INBOX = INBOX.filter(x => String(x.id) !== b.dataset.del); if (!INBOX.length) inbox(body) }
      catch (e) { b.disabled = false; toast("Couldn't delete that. Check your connection.") }
    });
    const clr = body.querySelector('#acctClear');
    if (clr) clr.onclick = async () => {
      if (!clr.classList.contains('arm')) { clr.classList.add('arm'); clr.textContent = 'Tap again to clear all'; setTimeout(() => { if (clr.isConnected) { clr.classList.remove('arm'); clr.textContent = 'Clear all' } }, 5000); return }
      clr.disabled = true;
      try { await rpc('inbox_delete', { p_ids: null }); counts.unread = 0; badge(); tabs(); inbox(body) } catch (e) { clr.disabled = false; toast("Couldn't clear it. Check your connection.") }
    };
    if (INBOX.some(i => !i.read)) { try { await rpc('inbox_read', { p_ids: null }); counts.unread = 0; badge(); tabs() } catch (e) { } }
  }
  function wireRequests(body, after) {
    body.querySelectorAll('[data-yes],[data-no]').forEach(b => b.onclick = async () => {
      const yes = !!b.dataset.yes, id = b.dataset.yes || b.dataset.no; b.disabled = true;
      try { await rpc('friend_respond', { p_from: id, p_accept: yes }); await loadFriends(); if (yes) toast("You're friends now. Send them a duel."); after() }
      catch (e) { b.disabled = false; toast("Couldn't reach Reel Dinner. Check your connection.") }
    });
  }

  /* friends: invite link, add by member number, requests, the list */
  async function friends(body) {
    loading(body, 'Getting your friends');
    await loadFriends();
    if (!box || tab !== 'friends') return;
    if (!frLoaded) return failed(body, () => friends(body));
    const f = FR.friends || [], inc = FR.incoming || [], out = FR.outgoing || [];
    const noName = !(member && member.name && member.name.trim());
    body.innerHTML = `${noName ? `<p class="acct-hint">Friends see the name on your member card. <button type="button" class="acct-link" id="acctNameGo">Add your name</button> so they know it's you.</p>` : ''}
      <div class="acct-acts"><button type="button" class="acct-go" id="acctInvite">Invite a friend</button><button type="button" class="acct-ghost" id="rdGames">Play with friends</button></div>
      <form class="acct-add" id="acctAdd"><label for="acctNo">Or add someone by their member number</label><div><input id="acctNo" inputmode="numeric" autocomplete="off" maxlength="7" placeholder="123 456"><button type="submit" class="acct-ghost">Add</button></div><p class="acct-err" id="acctErr" role="alert"></p></form>
      ${inc.length ? `<h3 class="acct-h">Want to be friends</h3><ul class="acct-cards">${inc.map(p => `<li class="acct-card new"><div class="acct-ct"><b>${ESC(nm(p))}</b><small>${ESC(noFmt(p.no))}</small></div><div class="acct-cb"><button type="button" class="acct-go sm" data-yes="${ESC(p.id)}">Accept</button><button type="button" class="acct-ghost sm" data-no="${ESC(p.id)}">No thanks</button></div></li>`).join('')}</ul>` : ''}
      <h3 class="acct-h">Your friends${f.length ? ` (${f.length})` : ''}</h3>
      ${f.length ? `<ul class="acct-cards">${f.map(p => `<li class="acct-card"><div class="acct-ct"><b>${ESC(nm(p))}</b><small>${ESC(noFmt(p.no))}${p.streak > 1 ? ` · ${p.streak} matches in a row` : ''}</small></div>
        <div class="acct-cb"><button type="button" class="acct-go sm" data-esp="${ESC(p.id)}">Play</button><button type="button" class="acct-ghost sm" data-more="${ESC(p.id)}" aria-expanded="false">More</button></div>
        <div class="acct-more" hidden><button type="button" class="acct-ghost sm" data-rm="${ESC(p.id)}">Remove</button><button type="button" class="acct-ghost sm danger" data-block="${ESC(p.id)}">Block</button><small>Blocking removes them and stops their links, requests and duels reaching you.</small></div></li>`).join('')}</ul>`
        : `<p class="acct-wait">No one yet. Send your invite link to the people you have dinner with.</p>`}
      ${out.length ? `<h3 class="acct-h">Waiting to hear back</h3><ul class="acct-cards">${out.map(p => `<li class="acct-card"><div class="acct-ct"><b>${ESC(noFmt(p.no) || nm(p))}</b><small>Asked ${ESC(ago(p.at))}</small></div><div class="acct-cb"><button type="button" class="acct-ghost sm" data-rm="${ESC(p.id)}">Take it back</button></div></li>`).join('')}</ul>` : ''}`;
    const ng = body.querySelector('#acctNameGo'); if (ng) ng.onclick = () => { tab = 'settings'; draw() };
    body.querySelector('#rdGames').onclick=()=>{dismissModal(box); window.RDPlay.lobby()};
    body.querySelector('#acctInvite').onclick = async e => {
      const b = e.currentTarget; b.disabled = true;
      let r; try { r = await rpc('friend_invite') } catch (x) { b.disabled = false; return toast("Couldn't make a link. Check your connection.") }
      b.disabled = false;
      if (!r || r.status !== 'ok') return toast(r && r.status === 'slow' ? "That's a lot of links for one day. Try again tomorrow." : "Couldn't make a link. Try again.");
      const url = inviteURL(r.code);
      share(`Add me on Reel Dinner and we can send each other Dinner Duels. Swipe films, match one, and the menu's sorted: ${url}`, url, b);
    };
    body.querySelector('#acctAdd').onsubmit = async e => {
      e.preventDefault(); const er = body.querySelector('#acctErr'), inp = body.querySelector('#acctNo'), n = inp.value.replace(/\D/g, '');
      er.textContent = '';
      if (n.length !== 6) { er.textContent = 'Member numbers are 6 numbers, like 123 456.'; return }
      let r; try { r = await rpc('friend_request_by_no', { p_no: n }) } catch (x) { er.textContent = "Couldn't reach Reel Dinner. Check your connection."; return }
      const s = r && r.status;
      if (s === 'sent') { inp.value = ''; toast(`Request sent to ${noFmt(n)}. They'll see it in their inbox.`); return friends(body) }
      if (s === 'friends') { inp.value = ''; toast(`You and ${nm(r.friend)} are friends now.`); return friends(body) }
      er.textContent = s === 'notfound' ? "No member with that number. Check it with them." : s === 'self' ? "That's your own number." : s === 'already' ? "You're already friends." : s === 'slow' ? "That's a lot of requests for one day. Try again tomorrow." : "Couldn't send that. Try again.";
    };
    wireRequests(body, () => friends(body));
    body.querySelectorAll('[data-esp]').forEach(b => b.onclick = () => {
      const p=f.find(x=>x.id===b.dataset.esp)
      if(!p)return
      dismissModal(box); window.RDPlay.lobby({id:p.id,name:nm(p)})
    })
    body.querySelectorAll('[data-more]').forEach(b => b.onclick = () => { const m = b.closest('li').querySelector('.acct-more'); m.hidden = !m.hidden; b.setAttribute('aria-expanded', String(!m.hidden)) });
    const arm = (b, label, go) => b.onclick = async () => {
      if (!b.classList.contains('arm')) { const was = b.textContent; b.classList.add('arm'); b.textContent = label; setTimeout(() => { if (b.isConnected) { b.classList.remove('arm'); b.textContent = was } }, 5000); return }
      b.disabled = true; try { await go(); await loadFriends(); friends(body) } catch (e) { b.disabled = false; toast("Couldn't reach Reel Dinner. Check your connection.") }
    };
    body.querySelectorAll('[data-rm]').forEach(b => arm(b, 'Tap again', () => rpc('friend_remove', { p_friend: b.dataset.rm })));
    body.querySelectorAll('[data-block]').forEach(b => arm(b, 'Tap again to block', () => rpc('friend_block', { p_user: b.dataset.block })));
  }

  /* settings: the name friends see, email alerts, late fees, the account itself */
  async function settings(body) {
    const email = (RDAuth.email && RDAuth.email()) || '';
    body.innerHTML = `<form class="acct-name" id="acctNameF"><label for="acctName">Your name for friends</label><div><input id="acctName" maxlength="24" autocomplete="nickname" value="${ESC((member && member.name) || '')}" placeholder="Add your name"><button type="submit" class="acct-ghost">Save</button></div><p class="acct-small">It's the name on your member card. Leave it blank and friends see your member number.</p></form>
      <h3 class="acct-h">Alerts</h3><div id="acctPrefs"><p class="acct-wait">Getting your settings</p></div>
      <h3 class="acct-h">Your account</h3><p class="acct-small" id="syncNote">${email ? `Signed in as ${ESC(email)}.` : ''}</p>
      <div class="acct-acts left"><button type="button" class="acct-ghost" id="acctOut">Sign out</button><button type="button" class="acct-ghost danger" id="acctDel">Delete my account</button></div>
      <p class="acct-small">Deleting removes your card, friends, duels and inbox for good, on every device. <a href="privacy.html">Privacy policy</a></p>`;
    body.querySelector('#acctNameF').onsubmit = e => {
      e.preventDefault(); const v = body.querySelector('#acctName').value.trim().slice(0, 24);
      member.name = v; saveMember(); if (typeof renderMember === 'function') renderMember(); head(); toast(v ? `Friends will see ${v}.` : 'Friends will see your member number.');
    };
    body.querySelector('#acctOut').onclick = e => acctSignOut(e.currentTarget);
    body.querySelector('#acctDel').onclick = e => acctDelete(e.currentTarget);
    let p; try { p = PREFS || await rpc('alert_prefs_get') } catch (e) { p = null }
    const el = box && box.querySelector('#acctPrefs'); if (!el) return;
    if (!p || p.status !== 'ok') { el.innerHTML = `<p class="acct-wait">Couldn't get your alert settings. Check your connection.</p>`; return }
    PREFS = p;
    const row = (k, t, s) => `<label class="acct-sw"><input type="checkbox" role="switch" data-pref="${k}" ${p[k] ? 'checked' : ''}><span><b>${t}</b><small>${s}</small></span></label>`;
    el.innerHTML = row('email', 'Email me', 'When a friend sends a duel, a match lands or someone wants to be friends. One email a day at most, never 9pm to 8am.')
      + row('digest', 'Monday catch-up', 'One email on Monday, only if a friend is waiting on you.')
      + row('late_fees', 'Galaxy Video late fees', 'A joke late fee notice when you sit on a duel for two days.');
    el.querySelectorAll('[data-pref]').forEach(c => c.onchange = async () => {
      const next = Object.assign({}, PREFS, { [c.dataset.pref]: c.checked });
      try { const r = await rpc('alert_prefs_set', { p_email: next.email, p_digest: next.digest, p_late_fees: next.late_fees }); if (r && r.status === 'ok') PREFS = r }
      catch (e) { c.checked = !c.checked; toast("Couldn't save that. Check your connection.") }
    });
  }
  btn.addEventListener('click', () => openPanel());

  /* ---------- invite links ---------- */
  let handling = false;
  async function handleInvite(code) {
    if (handling) return; handling = true;
    try {
      if (inn()) {
        try { localStorage.removeItem('rd-invite') } catch (e) { }
        let r; try { r = await rpc('invite_accept', { p_code: code }) } catch (e) { try { localStorage.setItem('rd-invite', code) } catch (x) { } return }
        const s = r && r.status;
        if (s === 'self') { if (r.duel) RDMatch.openDuel(r.duel); else toast("That's your own invite link. Send it to a friend."); return }
        if (s === 'expired') return note('That link has expired', 'Invite links last two weeks. Ask them to send a new one.');
        if (s !== 'ok') return note("That link doesn't work any more", 'Ask them to send a new one.');
        await loadFriends(); ping();
        const who = nm(r.friend);
        if (r.duel) { toast(`You and ${who} are friends now. Here's their duel.`); RDMatch.openDuel(r.duel) }
        else if (r.taken) note(`You and ${who} are friends now`, 'Someone else already took that duel, but you can send each other new ones from My account.');
        else { toast(`You and ${who} are friends now.`); openPanel('friends') }
        return;
      }
      /* a guest: show who sent it, then the member card offer. The code waits on this phone until they sign in */
      let p; try { p = await RDAuth.rpcGuest('invite_peek', { p_code: code }) } catch (e) { return }
      if (!p || p.status !== 'ok') { try { localStorage.removeItem('rd-invite') } catch (e) { } if (p && (p.status === 'expired' || p.status === 'gone')) note('That link has expired', 'Ask them to send a new one. You can still spin, match and print menus as a guest.'); return }
      await walkinGone();
      const from = ESC(p.from || 'A friend');
      offer(p.duel && !p.taken ? `${from} sent you a Dinner Duel` : `${from} wants you on their friends list`,
        p.duel && !p.taken ? `Swipe ${p.n || 20} films. If you both keep one, dinner's sorted, menu and all. Grab a free member card to play.` : 'Friends on Reel Dinner send each other Dinner Duels: swipe a deck, match a film, cook the menu. Grab a free member card to join in.');
    } finally { handling = false }
  }
  /* the walk-in welcome goes first on a first visit */
  const walkinGone = () => new Promise(res => { let n = 0; const w = document.getElementById('walkin'); const t = () => (!w || w.hidden || ++n > 120) ? res() : setTimeout(t, 500); t() });
  function note(h, k) {
    const o = document.createElement('dialog'); o.className = 'counter galaxy'; o.setAttribute('aria-label', h);
    o.innerHTML = `<div class="syncbox"><h3>${ESC(h)}</h3><p>${ESC(k)}</p><div class="acts"><button type="button" class="go" data-a="ok">OK</button></div></div>`;
    o.addEventListener('click', e => { if (e.target === o || (e.target.dataset && e.target.dataset.a)) dismissModal(o) });
    mountModal(o, '.go', document.activeElement);
  }
  function offer(h, k) {
    const o = document.createElement('dialog'); o.className = 'counter galaxy'; o.setAttribute('aria-label', 'Invite');
    o.innerHTML = `<div class="syncbox"><h3>${h}</h3><p>${ESC(k)}</p><div class="acts"><button type="button" data-a="no">Not now</button><button type="button" class="go" data-a="join">Get my card</button></div><p class="acct-small dark">Not now keeps the invite on this phone. Tap the card button up top when you're ready.</p></div>`;
    o.addEventListener('click', e => {
      const a = e.target.dataset && e.target.dataset.a;
      if (e.target === o || a === 'no') dismissModal(o);
      if (a === 'join') { dismissModal(o); if (typeof openJoin === 'function') openJoin() }
    });
    mountModal(o, '.go', document.activeElement);
  }
  addEventListener('rd-signed-in', () => {
    frLoaded = false; startPing();
    let c = null; try { c = localStorage.getItem('rd-invite') } catch (e) { }
    if (c) handleInvite(c);
  });

  /* ?invite=CODE: keep the code on this phone, tidy the address bar */
  try {
    const q = new URLSearchParams(location.search).get('invite');
    if (q && /^[A-Za-z2-9]{8}$/.test(q)) {
      localStorage.setItem('rd-invite', q.toUpperCase());
      const u = new URLSearchParams(location.search); u.delete('invite');
      history.replaceState(history.state, '', location.pathname + (u.toString() ? '?' + u : '') + location.hash);
    }
  } catch (e) { }
  let waiting = null; try { waiting = localStorage.getItem('rd-invite') } catch (e) { }
  /* a Google sign-in on its way back finishes first; its rd-signed-in event picks the invite up */
  if (waiting && !(globalThis.RDAuth && RDAuth.fromGoogle())) handleInvite(waiting);
  if(new URLSearchParams(location.search).get('espJoin')==='1'||globalThis.RDAuth?.fromGoogle()){
    const back=()=>{let state;try{state=JSON.parse(sessionStorage.getItem('espReturn'))}catch{}
      if(state&&Date.now()-state.at<900000&&/^[0-9a-f]{8}$/.test(state.seed))location.replace('/esp.html#'+state.seed)
    }
    if(globalThis.RDAuth?.fromGoogle())addEventListener('rd-signed-in',back,{once:true})
    else if(inn())back()
    else if(typeof openJoin==='function'){
      addEventListener('rd-signed-in',back,{once:true})
      setTimeout(openJoin,200)
    }
  }
  /* ?card=drinks, from the Refreshment Station: straight to the saved drinks. A guest signs in first, by code or Google, then lands there */
  try {
    const FLAG = 'rd-card', u = new URLSearchParams(location.search), asked = u.get('card') === 'drinks', google = !!(globalThis.RDAuth && RDAuth.fromGoogle());
    const open = () => { try { sessionStorage.removeItem(FLAG) } catch (e) { } sub = 'drinks'; openPanel('card') };
    const late = () => { let at = 0; try { at = +sessionStorage.getItem(FLAG) } catch (e) { } if (Date.now() - at < 900000) setTimeout(open, 600) };
    if (asked) {
      u.delete('card'); history.replaceState(history.state, '', location.pathname + (u.toString() ? '?' + u : '') + location.hash);
      if (inn()) setTimeout(open, 200);
      else if (typeof openJoin === 'function') { try { sessionStorage.setItem(FLAG, Date.now()) } catch (e) { } addEventListener('rd-signed-in', late, { once: true });
        /* say the drink or order they just tapped to keep is safe, before asking them to sign in */
        const k = globalThis.RDDrinks && RDDrinks.list()[0], one = k && Date.now() - k.t < 600000;
        setTimeout(() => openJoin(one ? `${k.k === 'o' ? 'Your order' : k.r[0][3]} is kept on this phone. Sign in and it goes on your card.` : ''), 200) }
    } else if (google) addEventListener('rd-signed-in', late, { once: true });
  } catch (e) { }
  startPing();
})();

;/* Shared beta game launcher. No changes to member data or message tables. */
(()=>{
const dlg=document.createElement('dialog')
dlg.id='rdTogether'
const css=document.createElement('style')
css.textContent=`
#rdTogether{background:#23151c;color:#fff3d6;width:min(94vw,470px);border:1px solid #86574b;border-radius:18px;padding:18px;margin:auto;max-height:92dvh;box-sizing:border-box;text-align:left;font:16px/1.4 system-ui;overflow:auto;overscroll-behavior:contain;color-scheme:dark}
#rdTogether::backdrop{background:#10090ce8}
#rdTogether .gt{display:flex;align-items:center;justify-content:space-between;font:bold 11px monospace;letter-spacing:2px;color:#ffc370}
#rdTogether h2{font:700 29px/1.1 Georgia;margin:14px 0;color:#fff2d0;overflow-wrap:anywhere}
#rdTogether .gt button{width:44px;margin:0}
#rdTogether button,.rdKitPlay{background:#f8c473;color:#301320;width:100%;font:700 16px/1.25 system-ui;min-height:46px;border:0;border-radius:9px;padding:12px 8px;cursor:pointer;white-space:normal;margin:5px 0}
#rdTogether .rdSub{background:#412630;color:#fff1cf;border:1px solid #72504d}
#rdTogether button small{display:block;font:13px/1.4 system-ui;opacity:.86;margin-top:3px}
#rdTogether .gd{color:#edd7ba;font:15px/1.4 system-ui;margin:10px 0;overflow-wrap:anywhere}
#rdTogether .gflex{display:flex;gap:6px}
#rdTogether input{font:16px system-ui;width:100%;box-sizing:border-box;border:1px solid #87625a;border-radius:7px;padding:12px;margin:7px 0;color:#fff8e4;background:#170e12}
#rdTogether .pg{overflow:auto;max-height:56dvh;background:white;position:relative}
#rdTogether .holder{position:relative;overflow:hidden}
#rdTogether canvas.pen{position:absolute;inset:0;width:100%;height:100%;touch-action:none;cursor:crosshair;z-index:8}
#rdTogether .slotpage{position:absolute;top:0;left:0;transform-origin:0 0}
#rdTogether .slotpage .kit-page{display:block!important;margin:0!important}
`
document.head.append(css);document.body.append(dlg)
let friend=null,film=null,peer='',questions,round,points,previous=[],turn=0
const all=()=>typeof FILMS==='undefined'?[]:typeof kidsMode!=='undefined'&&kidsMode?FILMS.filter(isKidSafe):FILMS
const key=f=>f.id.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')
const find=k=>all().find(f=>key(f)===k)
const el=(tag,t,cls='',par=dlg)=>{const e=document.createElement(tag);e.className=cls;if(t!=null)e.textContent=t;par.append(e);return e}
function close(){turn++;dlg.close()}
function page(t,desc){dlg.setAttribute("aria-label",t);turn++;dlg.replaceChildren();if(!dlg.open)dlg.showModal();dlg.scrollTop=0
const top=el('div','REEL DINNER   /   PLAY','gt');const x=button('×',close,true,top);x.setAttribute('aria-label','Close');el('h2',t);if(desc)note(desc)}
const note=t=>el('p',t,'gd')
function button(t,fn,sub=true,par=dlg,hint){const e=el('button',t,sub?'rdSub':'',par);e.type='button';e.onclick=fn;if(hint)el('small',hint,'',e);return e}
const go=fn=>()=>{close();fn()}
async function share(text,url){
 try{if(navigator.share){await navigator.share({text,url});return}}catch(e){if(e.name==='AbortError')return}
 try{await navigator.clipboard.writeText(text+' '+url);note('Copied. Paste it into your chat.')}catch{const i=el('input');i.readOnly=true;i.value=url;i.select()}
}
function link(f,kind,rows=[]){
 let u=new URL('/',location.href);u.searchParams.set('table',key(f));u.searchParams.set('game',kind);if(new URLSearchParams(location.search).get('play')==='night')u.searchParams.set('play','night')
 if(rows.length)u.hash='scores='+encodeURIComponent(JSON.stringify(rows.slice(-8)))
 return u.href
}
function send(f,k,rows=[]){return share((friend?'Hey '+friend.name+', ':'')+'play '+f.title+' with me on Reel Dinner.',link(f,k,rows))}
/* games made from a table kit card. The film's kit and the Play menu both open them */
const GAMES={
 'ghostbusters-1984':['/esp.html','ESP Test','Read each other’s minds. Science is watching.'],
 'the-big-lebowski-1998':['/games/ten-frames.html','Ten Frames','See it first for a strike. Miss it and it’s a gutter.',1],
 'pulp-fiction-1994':['/games/what-happened-first.html','What Really Happened First?','Put the film back in order. Then spot nine things.',1],
 'the-godfather-1972':['/games/an-offer.html','An Offer They Can’t Refuse','Twenty favours, six prizes, sealed envelopes.'],
 'point-break-1991':['/games/undercover-report.html','Undercover Report','Name the masks. File what you see.',1],
 'office-space-1999':['/games/tps-report.html','TPS Report','Watch the film, then decide who washes up.',1],
 'the-fifth-element-1997':['/games/four-elements.html','Four Elements','Rock, paper, scissors, plus one that beats the lot.'],
 'transformers-2007':['/games/sector-7.html','Sector 7 Inspection','One of your friends will not pass.',1],
 'jaws-1975':['/games/beach-bingo.html','Beach Bingo','Four in a row picks the next film.',1],
 'groundhog-day-1993':['/games/how-many-times.html','How Many Times?','Guess first, then count. Again. And again.',1],
 'independence-day-1996':['/games/first-clean-shot.html','First Clean Shot','Lowest number nobody else picked.'],
 'clueless-1995':['/games/whatever.html','Whatever, As If, Totally','Scissors, paper, rock, but better dressed.'],
 'goodfellas-1990':['/games/the-cut.html','The Cut','A pot of 100. The greediest gets nothing.'],
 'speed-1994':['/games/fifty-seconds.html','Fifty Seconds','Talk without slowing down.'],
 'a-christmas-story-1983':['/games/dare-ladder.html','The Dare Ladder','Climb all the way to the triple dog dare.'],
 'ace-ventura-pet-detective-1994':['/games/whose-pet.html','Whose Pet Is Whose','Four flats, four hidden pets, one landlord.'],
 'airplane-1980':['/games/take-it-literally.html','Take It Literally','Answer it literally. Do not laugh.'],
 'alien-1979':['/games/last-one-standing.html','Last One Standing','Eight on board. Who leaves first?',1],
 'anchorman-the-legend-of-ron-burgundy-2004':['/games/breaking-news.html','Breaking News','Blind words, read live off the autocue.'],
 'beetlejuice-1988':['/games/summon-me.html','Summon Me','Get them to say it three times.'],
 'big-1988':['/games/wishes.html','Wishes','Make a wish. Guess everyone else’s.'],
 'dirty-dancing-1987':['/games/count-the-beat.html','Count the Beat','Mambo on every three. Keep the beat.'],
 'gremlins-1984':['/games/multiply.html','Multiply','Dots and boxes. Close one, a critter moves in.'],
 'pirates-of-the-caribbean-the-curse-of-the-black-pearl-2003':['/games/aztec-gold.html','Aztec Gold','Three coins each and a lot of lying.'],
 'back-to-the-future-1985':['/games/night-in-order.html','Put the Night in Order','Ten moments, knocked out of order. Fix them.',1],
 'batman-1989':['/games/bad-jokes.html','Bad Jokes','Terrible jokes. Keep a straight face.'],
 'beverly-hills-cop-1984':['/games/detroit-or-bh.html','Detroit or Beverly Hills?','Same street, eight differences. Race.'],
 'bill-ted-s-excellent-adventure-1989':['/games/excellent-or-bogus.html','Excellent or Bogus','History, true or totally false.'],
 'coming-to-america-1988':['/games/barbershop-debate.html','The Barbershop Debate','Pick a side. Most voices wins.'],
 'die-hard-1988':['/games/take-the-stairs.html','Take the Stairs','Forty floors, twelve moments, no lift.',1],
 'dodgeball-a-true-underdog-story-2004':['/games/hot-seat.html','The Hot Seat','Dodge three questions in a row.'],
 'fight-club-1999':['/games/hidden.html','Hidden','Fourteen words, one grid, race.'],
 'forrest-gump-1994':['/games/shrimp-list.html','The Shrimp List','Five seconds each. No repeats.'],
 'jumanji-1995':['/games/jungle-run.html','The Jungle Run','Roll, move, survive the jungle squares.'],
 'chef-2014':['/games/twelve-words.html','Twelve Word Review','Review a dish in twelve words. Guess it.'],
 'crocodile-dundee-1986':['/games/fact-or-bluff.html','Bush Fact or Bluff','Straight-faced bush stories. Call the bluff.'],
 'dumb-and-dumber-1994':['/games/one-in-a-million.html','One in a Million','Ten bets, locked before the film.',1],
 'elf-2003':['/games/ninny-muggins.html','Ninny Muggins','Three words they must not say.'],
 'footloose-1984':['/games/six-steps.html','Six Steps to Kevin Bacon','Link any star in six films or fewer.'],
 'galaxy-quest-1999':['/games/find-someone.html','Find Someone Who','Nine squares, a different guest each.'],
 'gladiator-2000':['/games/food-bracket.html','The Food Bracket','Eight foods enter. One leaves.',1],
 'monsters-inc-2001':['/games/fill-the-canister.html','Fill the Canister','Push your luck. Roll a 1 and lose it all.'],
 'mrs-doubtfire-1993':['/games/say-it.html','Say It Without Saying It','Sixty seconds. Any accent you like.'],
 'raiders-of-the-lost-ark-1981':['/games/dig-at-tanis.html','Dig at Tanis','Hide the Ark, dodge the snakes.'],
 'e-t-the-extra-terrestrial-1982':['/games/build-the-phone.html','Build the Phone','Six parts, one call home.',1],
 'ferris-bueller-s-day-off-1986':['/games/excuse.html','Write Your Own Excuse','Thirteen gaps, filled blind.'],
 'finding-nemo-2003':['/games/speak-whale.html','Speak Whale','Low, slow, one long breath.'],
 'grease-1978':['/games/most-likely.html','Most Likely To','The senior vote, in private.'],
 'happy-gilmore-1996':['/games/flick-golf.html','Flick Golf','Nine holes round the table.'],
 'home-alone-1990':['/games/who-cops-it.html','Who Cops It?','Ten traps, two burglars.',1],
 'indiana-jones-and-the-last-crusade-1989':['/games/stepping-stones.html','The Stepping Stones','Spell it across. Choose wisely.'],
 'mean-girls-2004':['/games/mathletes.html','Mathletes Final','Same sum, fastest wins.'],
 'ocean-s-eleven-2001':['/games/higher-lower.html','Higher or Lower','Five runs each. Know when to bank.'],
 'the-princess-bride-1987':['/games/battle-of-wits.html','A Battle of Wits','Two goblets, one poisoned.'],
 'harry-potter-and-the-philosopher-s-stone-2001':['/games/sorting-hat.html','The Sorting Hat','Six questions. The hat decides.'],
 'hot-fuzz-2007':['/games/incident-report.html','Incident Report','A crime at this table. Name the culprit.'],
 'john-wick-2014':['/games/the-wink.html','The Wink','One wink and you are out.'],
 'jurassic-park-1993':['/games/helicopter-list.html','The Helicopter List','Ten people, one helicopter.',1],
 'kill-bill-vol-1-2003':['/games/stare-down.html','The Stare Down','Three courses. No blinking.'],
 'legally-blonde-2001':['/games/objection.html','Objection!','Argue it, object once, the judge rules.'],
 'lethal-weapon-1987':['/games/guess-the-year.html','Guess the Year','Twelve years. Spot on scores three.'],
 'national-lampoon-s-christmas-vacation-1989':['/games/the-tangle.html','The Tangle','Six plugs, six bulbs, one knot.'],
 'ratatouille-2007':['/games/anyone-can-cook.html','Anyone Can Cook','Three rolls, one dish, a hard critic.'],
 'spaceballs-1987':['/games/combination.html','Guess the Combination','Crack it. Never 1 2 3 4 5.'],
 'meet-the-parents-2000':['/games/dream-job.html','Dream Job','A secret job and a lie detector.'],
 'men-in-black-1997':['/games/explain-yourself.html','Explain Yourself','The reason matters more than the answer.'],
 'napoleon-dynamite-2004':['/games/ligers.html','Ligers and Other Mixes','Real animal mixes, then draw your own.'],
 'pretty-woman-1990':['/games/which-fork.html','Which Fork?','Eight pieces, one place setting.',1],
 'psycho-1960':['/games/mother-says.html','Mother Says','Only if Mother says. Twelve lights each.'],
 'rocky-1976':['/games/judges-card.html','Judges\' Scorecard','Score the big fight round by round.',1],
 'school-of-rock-2003':['/games/clap-it-back.html','Clap It Back','Copy the pattern, add one.'],
 'shaun-of-the-dead-2004':['/games/pub-quiz.html','Pub Quiz','Ten questions down the pub.'],
 'star-wars-1977':['/games/trust-your-feelings.html','Trust Your Feelings','Three blind shots at the port.'],
 'superbad-2007':['/games/party-hangman.html','Hangman, Party Words','Ten cups. Be cool about it.'],
 'notting-hill-1999':['/games/last-brownie.html','The Last Brownie','The saddest story wins it.'],
 'planes-trains-and-automobiles-1987':['/games/quick-draw.html','Quick Draw, Travel Words','Twenty seconds to draw it.'],
 'reservoir-dogs-1992':['/games/hide-three.html','The Story: Hide Three','Three details hidden in a story.'],
 'step-brothers-2008':['/games/in-common.html','Six Things in Common','Two minutes to become best friends.'],
 'teenage-mutant-ninja-turtles-1990':['/games/sneak-up.html','Sneak Up','Creep up, freeze when it buzzes.'],
 'terminator-2-judgment-day-1991':['/games/judgment-day.html','Judgment Day','Do not take the 29th.'],
 'the-goonies-1985':['/games/fill-the-chest.html','Fill the Chest','Spot it first, keep the gold.',1],
 'the-shawshank-redemption-1994':['/games/contraband.html','Contraband','Secret values, five minutes to trade.'],
 'the-shining-1980':['/games/out-of-the-maze.html','Out of the Maze','Same maze on every phone.'],
 'the-silence-of-the-lambs-1991':['/games/anagrams.html','Anagrams','Eight shuffled words from the film.'],
 'shrek-2001':['/games/twenty-questions.html','Twenty Questions','Pick a fairy tale character. Twenty to guess it.'],
 'spider-man-2002':['/games/caption-contest.html','Caption Contest','Write the headline. The table picks the front page.'],
 'stand-by-me-1986':['/games/campfire.html','Would You Rather','Eight campfire questions. Guess theirs.'],
 'the-blues-brothers-1980':['/games/the-order.html','The Order','Say the whole order, then add a dish.'],
 'the-devil-wears-prada-2006':['/games/real-paint.html','Real Paint or Made Up','Twelve colours. Earn the nod.'],
 'the-hangover-2009':['/games/twenty-one.html','Twenty-One Against the House','One die, five hands, no real money.'],
 'the-karate-kid-1984':['/games/crane-stance.html','Crane Stance','Answer on one leg.'],
 'the-lord-of-the-rings-the-fellowship-of-the-ring-2001':['/games/who-bears-it.html','Who Bears It','A ring is hidden at the table.'],
 'the-matrix-1999':['/games/who-said-it.html','Who Said It First?','Ten lines, seven names.',1],
 'toy-story-1995':['/games/moving-day.html','Moving Day','Fifteen boxes. One minute to look.'],
 'the-breakfast-club-1985':['/games/sit-in-a-circle.html','Sit in a Circle','Two truths and a lie. Fool nobody, do the dishes.'],
 'the-lion-king-1994':['/games/last-standing.html','Last One Standing','Get one wrong and you sit down.'],
 'the-sandlot-1993':['/games/dice-baseball.html','Dice Baseball','Nine innings. The dice do the pitching.'],
 'the-wizard-of-oz-1939':['/games/kansas-or-oz.html','Kansas or Oz?','Ten moments. Brown and white, or colour?',1],
 'titanic-1997':['/games/french-portrait.html','Draw Me a Portrait','Draw the guest across. The film adds the rest.',1],
 'top-gun-1986':['/games/lock-on.html','Lock On','Lock three targets. Most kills wins.',1],
 'wayne-s-world-1992':['/games/categories.html','Categories','One letter, four categories, two minutes.'],
 'when-harry-met-sally-1989':['/games/ten-foods.html','Ten Foods','Rank ten foods, then guess theirs.'],
 'willy-wonka-the-chocolate-factory-1971':['/games/up-and-down.html','Up and Down','Word ladders. One letter at a time.'],
 'zoolander-2001':['/games/pull-a-face.html','Pull a Face','Pull a look, no words. First to five.'],
 'back-to-the-future-part-ii-1989':['/games/what-year.html','What Year Is It?','Twelve moments. 1955, 1985 or 2015?',1],
 'caddyshack-1980':['/games/gopher-holes.html','Gopher Holes','Three gophers each. Find theirs first.'],
 'scarface-1983':['/games/coat-check.html','Coat Check','Twelve tickets. One minute to learn them.'],
 'predator-1987':['/games/heat-vision.html','Heat Vision','Hot, warm or cold. Find them in the jungle.'],
 'the-castle-1997':['/games/whats-it-worth.html','What\'s It Worth?','Guess the asking price. Spot on scores three.'],
 'tommy-boy-1995':['/games/sell-it.html','Sell It','Thirty seconds to sell the table something odd.'],
 'ghostbusters-ii-1989':['/games/good-vibes.html','Good Vibes Only','Say something nice. The slime is listening.'],
 'austin-powers-international-man-of-mystery-1997':['/games/freeze.html','Freeze!','Musical statues, spy style.'],
 'rush-hour-1998':['/games/la-or-hk.html','LA or Hong Kong?','Twelve places, quick fire. Shout it.'],
 'con-air-1997':['/games/bunny-home.html','Get the Bunny Home','A dice race from the airfield to home.'],
 'the-godfather-part-ii-1974':['/games/then-or-now.html','Then or now?','Two stories, one family. Shout which era each moment is from.'],
 'casino-1995':['/games/over-or-under.html','Over or under','Call each roll of the dice. Lucky seven pays four.'],
 'the-departed-2006':['/games/the-rat.html','Who is the rat?','Everyone knows the place except the rat. Find them.'],
 'taxi-driver-1976':['/games/where-to.html','Where to?','Yes or no questions to find the secret destination before the meter runs out.'],
 'my-cousin-vinny-1992':['/games/guilty-or-not.html','Guilty or not?','Take the stand with a true story or a made up one. The jury decides.'],
 'l-on-the-professional-1994':['/games/sharp-eyes.html','Sharp eyes','One thing changes at the table. Thirty seconds to spot it.'],
 'die-hard-with-a-vengeance-1995':['/games/answer-the-phone.html','Answer the phone','Twelve riddles, ten seconds each. First to shout it scores.'],
 'trading-places-1983':['/games/buy-or-sell.html','Buy or sell?','Ten rounds on the orange juice market. Call it before the bell.'],
 'big-trouble-in-little-china-1986':['/games/storm-duel.html','Thunder, lightning, rain','A three way hand duel. First to three throws wins.'],
 'lethal-weapon-2-1989':['/games/partners.html','Partners','Pair up. Thirty seconds to describe as many words as you can.'],
 'beverly-hills-cop-ii-1987':['/games/talk-your-way-in.html','Talk your way in','Not on the list? Thirty seconds to talk the doorman round.'],
 'bad-boys-1995':['/games/the-swap.html','The swap','Everyone secretly plays someone else at the table. Guess who.'],
 'the-rock-1996':['/games/find-the-pea.html','Find the green pea','Three cups, one pea, eight shuffles. Keep your eyes on it.'],
 'face-off-1997':['/games/hero-or-villain.html','Hero or villain?','Twelve film characters. Shout which side they are on.'],
 'the-naked-gun-from-the-files-of-police-squad-1988':['/games/straight-face.html','Straight face','Perform something silly with a totally serious face.'],
 'police-academy-1984':['/games/sound-check.html','Sound check','Make the noise with your mouth. The table guesses.'],
 'kindergarten-cop-1990':['/games/teacher-says.html','Teacher says','Only do it if the teacher says so. Last one in wins.'],
 'the-terminator-1984':['/games/before-or-after.html','Before or after?','Twelve gadgets. Did each arrive before or after 1984?'],
 'aliens-1986':['/games/motion-tracker.html','Motion tracker','Hide a spoon. The phone pings faster as the hunter gets close.'],
 'robocop-1987':['/games/twenty-seconds.html','Twenty seconds','Name five things before the robot countdown runs out.'],
 'total-recall-1990':['/games/real-or-rekall.html','Real or Rekall?','Tell a memory, real or made up. The table decides which.'],
 'blade-runner-1982':['/games/spot-the-replicant.html','Spot the replicant','Everyone shares a secret word except one. Find the replicant.'],
 'armageddon-1998':['/games/drill-deep.html','Drill deep','Push your luck to 800 feet. Roll a 1 and you hit iron.'],
 'tremors-1990':['/games/feet-up.html','Feet up!','When the phone rumbles, get your feet off the floor. Last one loses.'],
 'honey-i-shrunk-the-kids-1989':['/games/ants-eye-view.html','Ant\'s eye view','Describe everyday things like you are the size of an ant.'],
 'the-empire-strikes-back-1980':['/games/stack-training.html','Stack training','Build a tower in turns under strange training rules.'],
 'return-of-the-jedi-1983':['/games/forest-talk.html','Forest talk','Explain things with made up words only. No real words allowed.'],
 'superman-1978':['/games/spot-the-change.html','Spot the change','Change one thing about how you look. Can the table spot it?'],
 'the-mask-1994':['/games/big-face.html','Big face','Pull the biggest face you can. The table guesses the feeling.'],
 'the-incredibles-2004':['/games/grab-it.html','Grab it!','Grab the salt shaker when the phone says go. Not before.'],
 'aladdin-1992':['/games/carpet-ride.html','Carpet ride','Repeat everything you saw from the magic carpet, then add one.'],
 'beauty-and-the-beast-1991':['/games/what-am-i.html','What am I?','You are a household object. The table asks yes or no questions.'],
 'apollo-13-1995':['/games/mission-fix.html','Mission fix','Fix a silly disaster with three random things. Win hands.'],
 'braveheart-1995':['/games/highland-games.html','Highland games','Four silly table events. One champion of the clans.'],
 'cast-away-2000':['/games/island-time.html','Island time','No clocks. Stop the phone when you think the time is up.'],
 'close-encounters-of-the-third-kind-1977':['/games/five-notes.html','Five notes','Hum five notes of a tune. The table names it.'],
 'cool-runnings-1993':['/games/bobsled-run.html','Bobsled run','The whole table leans together on the calls. Do not crash.'],
 'field-of-dreams-1989':['/games/cornfield-ball.html','Cornfield ball','Baseball on the table. Flick a napkin into the cups.'],
 'edward-scissorhands-1990':['/games/tear-it.html','Tear it','Tear a napkin into a secret shape. No scissors.'],
 'catch-me-if-you-can-2002':['/games/bluff-the-expert.html','Bluff the expert','Talk like an expert in a job you have never done.'],
 'babe-1995':['/games/ask-nicely.html','Ask nicely','The flock only moves for a please'],
 'cars-2006':['/games/engine-noise.html','Engine noise','Make the noise, the table names the vehicle'],
 'chicken-run-2000':['/games/coop-charades.html','Coop charades','Act out the escape with no sound'],
 'city-slickers-1991':['/games/campfire-clues.html','Campfire clues','Describe it without saying the word'],
 'demolition-man-1993':['/games/fine-machine.html','Fine machine','Say the banned word and get fined'],
 'commando-1985':['/games/eleven-seconds.html','Eleven seconds','Name five things before the clock runs out'],
 'fargo-1996':['/games/stay-polite.html','Stay polite','Complain about it, nicely'],
 'fletch-1985':['/games/alias.html','Alias','Stay in character, do not get caught'],
 'cliffhanger-1993':['/games/rope-team.html','Rope team','Word chain, hesitate and you drop off'],
 'big-fish-2003':['/games/fish-story.html','Fish story','True story or tall tale'],
 'the-truman-show-1998':['/games/product-placement.html','Product placement','Slip a secret product into the chat without getting caught'],
 'up-2009':['/games/badge-hunt.html','Badge hunt','Earn silly badges, the table decides'],
 'inception-2010':['/games/keep-it-spinning.html','Keep it spinning','Name five things before the coin falls'],
 'the-mummy-1999':['/games/hide-the-scarab.html','Hide the scarab','Three cups, one coin, fool the table'],
 'the-fugitive-1993':['/games/hot-and-cold.html','Hot and cold','Find the hidden coin with hot and cold only'],
 'wall-e-2008':['/games/beep-talk.html','Beep talk','Beeps and gestures only, no words'],
 'kung-fu-panda-2008':['/games/chopstick-challenge.html','Chopstick challenge','Move peanuts with chopsticks against the clock'],
 'night-at-the-museum-2006':['/games/statues.html','Statues','Move when the guard looks away, freeze when they turn'],
 'mission-impossible-1996':['/games/the-vault.html','The vault','Creep up on the guard without a sound'],
 'iron-man-2008':['/games/the-invention.html','The invention','Explain the invention, the table names it'],
 'hook-1991':['/games/imaginary-feast.html','Imaginary feast','Eat a pretend food and describe it until someone guesses'],
 'the-princess-diaries-2001':['/games/princess-lessons.html','Princess lessons','Poise lessons from the queen. Strikes for anyone who slips'],
 'space-jam-1996':['/games/cartoon-physics.html','Cartoon physics','Act out a cartoon gag with no words'],
 'the-nutty-professor-1996':['/games/family-dinner.html','Family dinner','Play a secret dinner guest until someone guesses who'],
 'three-amigos-1986':['/games/silent-picture.html','Silent picture','Act a scene like an old silent film'],
 'short-circuit-1986':['/games/robot-moves.html','Robot moves','Move like a robot and freeze at power off'],
 'romancing-the-stone-1984':['/games/pulp-novel.html','Pulp novel','Carry on the story and stop on a cliffhanger'],
 'talladega-nights-the-ballad-of-ricky-bobby-2006':['/games/race-caller.html','Race caller','Commentate on something ordinary like the last lap'],
 'nacho-libre-2006':['/games/ring-name.html','Ring name','Give it a wrestling name and a big entrance'],
 'willow-1988':['/games/shape-shift.html','Shape shift','Turn slowly into a secret animal']}
function play(k){if(friend)try{sessionStorage.setItem('espFriend',JSON.stringify({name:friend.name,at:Date.now()}))}catch{}location.assign(GAMES[k][0])}
function games(){close();goView('games')}
/* the Games room itself is games-room.js. It reads the list from here */
function lobby(who=null){
 friend=who;previous=[];film=null
 page(friend?'Play with '+friend.name:'Play with friends')
 button('Film night',pick,false,dlg,'Pick a film for trivia or a table card')
 button('Quiz night',go(()=>RDQuiz.challenge(friend)),true,dlg,'Same ten questions • compare scores')
 button('Match night',go(()=>RDMatch.newDuel(friend)),true,dlg,'Swipe to find a film together')
 button('Name that film',()=>{page('Name that film','Share today’s puzzle. Play in the same kids or standard mode before midnight Brisbane time.');button('Send puzzle',()=>share('Who can guess today’s film first?',location.origin+'/?play=film'),false);button('Play now',go(()=>RDNameFilm.open()));back()})
 button('Mystery night',go(()=>RDMystery.open()),true,dlg,'Choose a menu, then share the sealed invitation')
 button('Film games',games,true,dlg,'Made from the table kits')
}
function back(){button('All games',()=>lobby(friend))}
function pick(){
 page('Pick your film');const input=el('input');input.placeholder='Search film titles';input.setAttribute('aria-label',input.placeholder);let box=el('div')
 function list(){box.replaceChildren();let q=input.value.toLowerCase().trim()
 let films=all().filter(f=>f.id.toLowerCase().includes(q)).sort((a,b)=>Number(!!window.KIT_VER?.[key(b)])-Number(!!window.KIT_VER?.[key(a)]))
 for(const f of films.slice(0,12))button(f.id,()=>menu(f),true,box)
 if(!films.length)el('p','Try another title.','gd',box)}
 input.oninput=list;list();back()
}
function menu(f){previous=[];film=f;page(f.title,'Play on one phone or send the same game to friends.')
 if(GAMES[key(f)])button('Play '+GAMES[key(f)][1],()=>play(key(f)),false,dlg,GAMES[key(f)][2])
 button('Three-question challenge',()=>quiz(f),false)
 button('Invite to trivia',()=>send(f,'quiz'))
 if(window.KIT_VER?.[key(f)])button('Play the table card',()=>card(f))
 back()}
async function quiz(f){
 film=f;page(f.title,'Dealing questions…');const id=turn
 try{const data=await fetch('/data/trivia.json').then(r=>r.json());if(id!==turn)return
 questions=data[f.id];if(!questions?.length)throw Error()
 round=points=0;question()
 }catch{if(id===turn){page('Couldn’t load questions');button('Try again',()=>quiz(f),false);back()}}
}
function question(){
 const q=questions[round];page(film.title,'Question '+(round+1)+' of '+questions.length+'   •   '+points+' correct')
 note(q.q)
 q.a.forEach((a,i)=>button(a,()=>{
  if(i===q.c)points++
  page(i===q.c?'Correct!':'Nearly!','Answer: '+q.a[q.c]);round++
  button(round===questions.length?'See scores':'Next question',round===questions.length?results:question,false)
 }))
}
function results(){
 page(points+' / '+questions.length,film.title)
 for(const [n,s] of previous)note(n+'  ·  '+s+'/3')
 const inp=el('input');inp.placeholder='Nickname (optional)';inp.maxLength=18;inp.setAttribute('aria-label',inp.placeholder)
 const rows=()=>[...previous,[inp.value.trim()||'Player '+(previous.length+1),points]].slice(-8)
 button('Share score & challenge',()=>send(film,'quiz',rows()),false)
 button('Pass the phone',()=>{previous=rows();round=points=0;page('Next player','Same three questions. Hand over the phone.');button('Start',question,false)})
 note('Nickname and score travel in the shared link. Share the latest result to keep up to eight players together.');back()
}
async function card(f){
 page(f.title,'Opening the game card…');let id=turn
 try{
 const kit=await sigLoad(f);if(id!==turn)return
 if(!kit)throw Error()
 let plan=kitPlan(f,kit,{t:kit.pieces.map(x=>x.id)},[],2)
 const item=plan.find(x=>x.p.id==='game')||plan.find(x=>/game|bingo/i.test(x.p.name))
 const pg=item?.make()[0];if(!pg)throw Error()
 const w=+pg.dataset.w,h=+pg.dataset.h
 page(f.title,'Tap to mark or draw on your card. Send a blank copy to each friend.');id=turn
 button('Send card to friends',()=>send(f,'card'),false)
 const pane=el('div',null,'pg'),holder=el('div',null,'holder',pane),layer=el('div',null,'slotpage',holder);layer.append(pg)
 const pen=el('canvas',null,'pen',holder);pen.width=w;pen.height=h;const ctx=pen.getContext('2d')
 let zoom=1,draw=false,ink=true,stack=[]
 function size(){const scale=pane.clientWidth/w*zoom;holder.style.width=w*scale+'px';holder.style.height=h*scale+'px';layer.style.transform='scale('+scale+')'}
 size();const ro=new ResizeObserver(()=>{if(!pane.isConnected)ro.disconnect();else size()});ro.observe(pane)
 const coords=e=>{let r=pen.getBoundingClientRect();return [(e.clientX-r.left)*w/r.width,(e.clientY-r.top)*h/r.height]}
 pen.onpointerdown=e=>{if(!ink||draw)return;stack.push(ctx.getImageData(0,0,w,h));if(stack.length>12)stack.shift();pen.setPointerCapture(e.pointerId);draw=true;let [x,y]=coords(e);ctx.fillStyle=ctx.strokeStyle='#d32135';ctx.lineWidth=7;ctx.lineCap='round';ctx.beginPath();ctx.arc(x,y,7,0,7);ctx.fill();ctx.beginPath();ctx.moveTo(x,y)}
 pen.onpointermove=e=>{if(draw){ctx.lineTo(...coords(e));ctx.stroke()}}
 pen.onpointerup=pen.onpointercancel=()=>draw=false
 const bar=el('div',null,'gflex')
 const z=button('Zoom',()=>{zoom=zoom===1?2:1;z.textContent=zoom===1?'Zoom':'Fit';size()},true,bar)
 const pan=button('Move',()=>{ink=!ink;pan.textContent=ink?'Move':'Draw';pen.style.touchAction=ink?'none':'auto'},true,bar)
 button('Undo',()=>{if(stack.length)ctx.putImageData(stack.pop(),0,0)},true,bar)
 note('Marks stay on this screen. Use Move to scroll the card.');button('Other games',()=>menu(f))
 await sigReady(kit,[pg]);if(id===turn&&[...pg.querySelectorAll('img')].some(im=>im.complete&&!im.naturalWidth))throw Error()
 }catch{if(turn===id){page(f.title,'This card couldn’t open here. You can still play trivia.');button('Play trivia',()=>quiz(f),false);back()}}
}
window.RDPlay={lobby,menu,games:GAMES,find,pick:()=>{friend=null;pick()}}
function attach(){
 const t=document.querySelector('dialog.kit .kit-box h3')
 if(!t||t.parentNode.querySelector('.rdKitPlay'))return
 const f=typeof current!=='undefined'&&current?.title===t.textContent?current:all().find(x=>x.title===t.textContent)
 if(!f)return
 const b=document.createElement('button');b.className='rdKitPlay';b.type='button';b.textContent='Play with friends';b.onclick=()=>{friend=null;menu(f)};t.after(b)
}
new MutationObserver(records=>{if(records.some(r=>[...r.addedNodes].some(n=>n.nodeType===1&&(n.matches("dialog.kit")||n.querySelector("dialog.kit")))))attach()}).observe(document.body,{childList:true,subtree:true});attach()
const params=new URLSearchParams(location.search),code=params.get('table')
if(code&&find(code)){
 const f=find(code)
 try{const rows=JSON.parse(decodeURIComponent(location.hash.slice(8)));if(location.hash.startsWith('#scores=')&&Array.isArray(rows))previous=rows.filter(x=>Array.isArray(x)&&typeof x[0]==='string'&&x[0].length<=18&&Number.isInteger(x[1])&&x[1]>=0&&x[1]<=3).slice(-8)}catch{}
 if(params.get('game')==='card')card(f);else quiz(f)
}
})()

;(()=>{
if(new URLSearchParams(location.search).get('play')!=='night')return
function init(){
 const by=id=>document.getElementById(id)
 const films=['Ghostbusters (1984)','Pulp Fiction (1994)','Back to the Future (1985)','Jaws (1975)','Ratatouille (2007)'].map(id=>FILMS.find(f=>f.id===id)).filter(Boolean)
 const look=[['#99d6b6','Firehouse supper','M17 2L7 14H14L11 23L21 10H14Z'],['#ffb168','Late-night diner','M3 9H21Q20 3 12 3Q4 3 3 9ZM3 13L7 11L12 14L17 11L21 13M3 16H21Q21 21 17 21H7Q3 21 3 16Z'],['#99caff','Soda fountain','M12 2A10 10 0 1 0 12 22A10 10 0 1 0 12 2M12 6V12L17 15'],['#79d6df','Amity Island','M2 18Q7 18 10 15T18 4Q16 11 20 17M2 21Q5 19 8 21T14 21T20 21'],['#ffac9f','Paris kitchen','M6 14C-1 12 3 3 8 6Q12 -1 16 6C21 3 25 12 18 14V21H6ZM6 17H18']]
 const paths=['M3 11L12 3L21 11V21H15V14H9V21H3Z','M12 2A10 10 0 1 0 12 22A10 10 0 1 0 12 2M12 2V22M2 12H22M5 5L19 19M19 5L5 19','M8 6H16Q20 6 21 12L22 17Q22 22 16 16H8Q2 22 2 17L3 12Q4 6 8 6ZM6 11H10M8 9V13M15 12H15.5M18 10H18.5','M2 5H22V10Q18 12 22 14V19H2V14Q6 12 2 10ZM15 6V9M15 12V13M15 16V18','M12 3A4 4 0 1 0 12 11A4 4 0 1 0 12 3M4 21Q4 14 12 14T20 21Z']
 const svg=d=>'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="'+d+'"/></svg>'
 const style=document.createElement('style')
 style.textContent=`
 body.rdPreview{padding-bottom:calc(82px + env(safe-area-inset-bottom))!important}body.rdPreview #spinbar{display:none!important}
 #rpNav,#rpMain{font:16px/1.35 system-ui,sans-serif;position:fixed;left:0;right:0;box-sizing:border-box;color:#fff1d8;background:#21131c;z-index:4000;text-align:left}
 #rpNav{bottom:0;display:flex;justify-content:center;padding:5px 3px max(6px,env(safe-area-inset-bottom));border-top:1px solid #68404a;box-shadow:0 -8px 30px #0d061128;z-index:4001}
 #rpNav button,#rpMain button{appearance:none;cursor:pointer;box-sizing:border-box;font:inherit;background:none;color:inherit;border:0;padding:0;border-radius:0;box-shadow:none;text-transform:none;letter-spacing:normal}
 #rpNav button{width:min(20%,118px);display:grid;gap:3px;justify-items:center;align-content:center;font-weight:600;font-size:clamp(10px,2.75vw,12px);color:#e9cfbf;min-height:57px;border-radius:11px}
 #rpNav svg{width:23px;height:23px}#rpNav button[aria-current]{color:#ffcb7c;background:#4a2830}
 #rpMain{inset:0;overflow:auto;overscroll-behavior:contain;padding:18px 17px calc(106px + env(safe-area-inset-bottom));background:radial-gradient(ellipse at top,#692637 0,transparent 66%),#190f17}
 #rpMain[hidden]{display:none!important}body:has(#rpMain:not([hidden])){overflow:hidden}
 #rpMain .rpInner{max-width:545px;margin:auto}
 #rpMain .rpBar{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #e0b18e66;margin-bottom:22px;padding-bottom:9px}
 #rpMain .rpBrand{font:bold italic 25px Georgia;letter-spacing:-1px;color:#ffdc99}
 #rpMain a{font-size:13px;color:#ffe4be;padding:12px 0}
 #rpMain h1{outline:none;font:bold clamp(32px,8vw,54px)/1.04 Georgia;letter-spacing:-1px;color:#fff0d1;margin:6px 0 17px;text-transform:none}
 #rpMain .rpLabel{font:bold 11px monospace;letter-spacing:2px;text-transform:uppercase;color:#f5c18d;margin-top:20px}
 #rpMain .rpPick{display:flex;position:relative;align-items:center;gap:13px;width:100%;padding:13px 12px;margin:10px 0;background:linear-gradient(105deg,color-mix(in srgb,var(--film) 15%,#241921),#281922);border-radius:10px;border:1px solid #ffffff29;border-left:4px solid var(--film);text-align:left}
 #rpMain .rpPick svg{width:30px;height:30px;color:var(--film);flex:none}
 #rpMain .rpPick strong{font:700 19px/1.15 Georgia;color:#ffefd6;display:block}
 #rpMain small{display:block;font:13px/1.4 system-ui;color:#eacfbf;margin-top:3px}
 #rpMain .rpPick:after{content:'›';font:26px Georgia;margin-left:auto;color:var(--film);padding-left:12px;border-left:1px dashed #fff4}
 #rpMain .rpAction{width:100%;display:block;text-align:left;padding:15px 17px;border-radius:9px;background:#ffffff0d;border:1px solid #ffffff27;font-weight:650;min-height:53px;margin:9px 0}
 #rpMain .rpAction.primary{background:#ffd18a;color:#391c23}
 #rpMain button:active,#rpNav button:active{transform:scale(.98)}
 #rpMain .rpNote{font-size:14px;color:#ffddb4;overflow-wrap:anywhere}
 `
 document.head.append(style)
 const nav=document.createElement('nav'),main=document.createElement('div')
 nav.id='rpNav';nav.setAttribute('aria-label','Movie night');main.id='rpMain';main.hidden=true
 document.body.classList.add('rdPreview');document.body.append(main,nav)
 const safe=f=>f&&(!kidsMode||isKidSafe(f))
 let pick=null,box,openTab=0,busy=false
 try{pick=FILMS.find(f=>f.id===localStorage.getItem('rd-night-pick')&&safe(f))}catch{}
 function remember(f){if(!safe(f))return;pick=f;try{localStorage.setItem('rd-night-pick',f.id)}catch{}}
 function mark(n){openTab=n;[...nav.children].forEach((b,i)=>{if(n===i)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')})}
 function base(tab,label,title){
 main.hidden=false;mark(tab);main.innerHTML='<div class="rpInner"><div class="rpBar"><div class="rpBrand">Reel Dinner</div><a href="/">Classic view</a></div></div>';box=main.firstChild
 add('div',label,'rpLabel');const t=add('h1',title);t.tabIndex=-1;t.focus({preventScroll:true});main.scrollTop=0
 }
 function add(tag,text,cl=''){const e=document.createElement(tag);e.className=cl;e.textContent=text;box.append(e);return e}
 function action(label,fn,first=false){const b=add('button',label,'rpAction'+(first?' primary':''));b.onclick=fn;return b}
 function home(){
 base(0,'Five featured nights','What’s on tonight?')
 if(safe(pick))action('Resume · '+pick.title,night,true)
 films.forEach((f,i)=>{if(!safe(f))return;const [c,d,path]=look[i],b=add('button','','rpPick');b.style.setProperty('--film',c);b.innerHTML=svg(path)+'<span><strong></strong><small></small></span>';b.querySelector('strong').textContent=f.title;b.querySelector('small').textContent=f.year+'  /  '+d;b.onclick=()=>{remember(f);night()}})
 action('Browse Galaxy Video',()=>{main.hidden=true;mark(0);goView('shop')})
 }
 function wheel(){main.hidden=true;mark(1);goView('wheel',true);by('modeSpin').click();by('spin').scrollIntoView({block:'center',behavior:'instant'})}
 async function filmPage(dest){
 if(busy||!safe(pick))return
 const f=pick,b=box;busy=true
 const msg=add('p','Opening '+f.title+'…','rpNote')
 try{
 goView('wheel',true);by('modeSpin').click()
 if(current!==f||!f.menu||document.body.classList.contains('staged')){window.__stage=false;await show(f,true)}
 if(b!==box||main.hidden||current!==f)return
 by('theatre').classList.remove('closed');if(dest==='kit'){msg.remove();openKit();return}
 main.hidden=true;mark(3);setTab(dest)
 requestAnimationFrame(()=>{by(dest==='prep'?'tabPrep':'tabMenu').scrollIntoView({block:'start'})})
 }catch{msg.textContent='Unable to open this film. Try again.'}finally{busy=false}
 }
 function night(){
 if(!safe(pick)){home();return}
 const f=pick
 base(3,'My night  /  '+f.year,f.title)
 action('Play with friends',()=>RDPlay.menu(f),true)
 action('Explore menu',()=>filmPage('menu'))
 action('Cook & shop',()=>filmPage('prep'))
 action('Open table kit',()=>filmPage('kit'))
 action('Invite to film trivia',async()=>{const url=new URL('/',location.href);url.searchParams.set('table',sigKey(f));url.searchParams.set('game','quiz');url.searchParams.set('play','night')
 const text='Join me for '+f.title+' trivia on Reel Dinner.'
 try{if(navigator.share){await navigator.share({text,url:url.href});return}}catch(e){if(e.name==='AbortError')return}
 try{await navigator.clipboard.writeText(text+' '+url.href);add('div','Copied. Paste the invite in your chat.','rpNote')}catch{add('div',url.href,'rpNote')}})
 action('Choose another film',home)
 }
 const actions=[home,wheel,()=>{if(safe(pick))RDPlay.menu(pick);else RDPlay.lobby()},night,()=>by('acctBtn').click()]
 ;['Home','Spin','Play','My Night','Member'].forEach((s,i)=>{const b=document.createElement('button');b.innerHTML=svg(paths[i])+s;b.onclick=actions[i];nav.append(b)})
 const track=()=>{if(main.hidden&&current&&!document.body.classList.contains('staged')&&safe(current))remember(current)}
 new MutationObserver(track).observe(document.body,{attributes:true,attributeFilter:['class']})
 new MutationObserver(()=>setTimeout(track,150)).observe(by('now'),{childList:true})
 const f=FILMS.find(f=>sigKey(f)===new URLSearchParams(location.search).get('table'))
 if(safe(f)){remember(f);night()}else home()
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else setTimeout(init,0)
})()
