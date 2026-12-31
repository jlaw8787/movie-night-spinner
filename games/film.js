/* Reel Dinner film games: small parts shared by the games that run while the film is on.
   A screen for each game still lives in its own page. Move 1 is what you locked in, move 2 is what you have tapped, move 3 is a vote. */
(function () {
  'use strict';
  const L9 = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]];
  const F = window.RDFilm = {
    L9, row: on => L9.filter(l => l.every(i => on.includes(i))), best: on => Math.max(...L9.map(l => l.filter(i => on.includes(i)).length)),
    names: (T, a) => T.esc(T.list(a.map(s => T.name(s)))),
    /* "You pick" but "Dan picks" */
    does: (T, a, many, one) => F.names(T, a) + ' ' + (a.length > 1 || T.name(a[0]) === 'You' ? many : one),
    /* everybody who has done something, still here or not */
    seats: (T, ...r) => T.seats.filter(x => !x.x || r.some(k => T.got(k, x.s) !== undefined)).map(x => x.s),
    top: (a, f, low) => { const v = a.map(f), m = low ? Math.min(...v) : Math.max(...v); return a.filter((_, i) => v[i] === m) },
    me: T => T.mode === 'one' ? 1 : T.me,
    /* the button at the foot of a film screen. Two taps, so nobody ends it from the couch by sitting on it */
    credits: (T, t) => T.loc.sure ? `<div class="sure" role="group" aria-label="Finish up"><p>${t || 'Finish up for the whole table?'}</p><button type="button" class="main" data-do="wrap">Yes, credits are rolling</button><button type="button" class="u" data-do="sure">Not yet</button></div>` : `<button type="button" class="u" data-do="sure">The credits are rolling</button>`,
    on: {
      sure(T) { T.loc.sure = !T.loc.sure; T.paint() },
      wrap(T) { T.loc.sure = false; T.set(st => { if (st.end) return false; st.end = 1 }) },
      again(T) { T.again(st => { for (const k in st) if (k !== 'g') delete st[k] }) },
      num(T, i) { const o = T.loc.o || (T.loc.o = []); i = +i; const at = o.indexOf(i); if (at < 0) o.push(i); else o.splice(at, 1); T.tell(at < 0 ? 'Number ' + o.length : 'Cleared'); T.paint() }
    },
    /* tap the scenes in order. Tap one again to take its number back */
    order: (T, items) => { const o = T.loc.o || []; return `<ol class="ord">${items.map((t, i) => { const n = o.indexOf(i) + 1; return `<li><button type="button" data-do="num:${i}" aria-pressed="${!!n}" aria-label="${T.esc(t)}${n ? ', number ' + n : ', no number yet'}"><i aria-hidden="true">${n || ''}</i><span>${t}</span></button></li>` }).join('')}</ol>` },
    foot: (T, again) => `<div class="fill"></div><button type="button" class="main" data-do="again">${T.fresh ? 'The table has started again. Get in' : again}</button><button type="button" class="u" data-do="exit">Back to movie night</button>`
  };
})();
