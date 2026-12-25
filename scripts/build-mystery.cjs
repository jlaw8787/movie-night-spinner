/* Builds data/mystery.json for Mystery night (mystery.js), from data/mystery-src.txt.
   Everything a guest or a blind cook reads is checked here: every dish must have a real recipe, a vegetarian and a no alcohol line wherever
   the recipe has one, and no menu line, clue line, cooking step or ingredient may carry the film's title words, the blacked out word or a
   character's name. Fails loudly, so a menu that gives the film away never ships. */
const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '..');
const rd = p => fs.readFileSync(path.join(ROOT, p), 'utf8'), rj = p => JSON.parse(rd(p));
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const BOOZE = /\b(lager|beer|ale|wine|mead|rum|gin|vodka|bourbon|brandy|tequila|sake|champagne|scotch|vermouth|liqueur|ros[eé])\b/i;
const FOOD = new Set('with from the and club black men long good story dark world world\'s day king fight finding toy part top story'.split(' '));
/* real words in recipes that start with a capital mid sentence */
const CAPS = /^(I|C|Dr|Pepper|Greek|Dijon|Worcestershire|Lebanese|Swiss|Granny|Smith|American|American-style|Dutch|Italian|French|Australian|Chinese|Scotch|Parmesan)$/;
const NF = new Map(rj('data/name-film.json').map(r => [r.id, r])), out = [], bad = [];
let cur = null;
const say = m => bad.push(`${cur && cur.id}: ${m}`);
const lines = rd('data/mystery-src.txt').split('\n').map(l => l.trimEnd()).filter(l => l && l[0] !== '#');
const done = () => {
  if (!cur) return; const ks = cur.d.map(x => x.k);
  if (!ks.includes('m') || !ks.includes('w') || !ks.includes('s') || !ks.includes('d')) say('needs snacks, a main, a dessert and a drink');
  if (cur.d.length > 6) say('more than six dishes');
  const own = cur.id.replace(/ \(\d{4}\)$/, '').toLowerCase().split(/[^a-z']+/).filter(w => w.length > 2 && !FOOD.has(w));
  const names = new Set([...own, ...cur._hid]), hit = (t, w) => { for (const n of names) if (new RegExp(`\\b${n}(?:'?s)?\\b`, 'i').test(t)) say(`${w} gives it away (${n}): ${t}`) };
  hit(cur.t, 'clue line'); for (const x of cur.d) for (const t of [x.p, x.l, ...(x.v || []), ...(x.a || [])]) hit(t, 'menu');
  /* what the cook reads: every version of every dish, after the swaps */
  for (const x of cur.d) {
    const r = cur._r[x.n], used = new Set();
    for (const v of [r, ...Object.values(r.alt || {})]) {
      for (const s of v.steps || []) { let t = s.text; (cur.f || []).forEach((q, i) => { if (q[0] === x.n && t.startsWith(q[1])) { t = q[2]; used.add(i) } }); (cur.j || []).forEach(q => { if (q[0] === x.n && t.includes(q[1])) { t = t.replace(q[1], q[2]).trim(); used.add('j' + q[1]) } }); hit(t, 'step'); for (const m of t.matchAll(/(?<=[a-z,;] )([A-Z][A-Za-z-]+)/g)) if (!CAPS.test(m[1])) say(`step names something (${m[1]}): ${t}`) }
      for (const s of v.ingredients || []) { let t = s.item; (cur.i || []).forEach(q => { if (q[0] === x.n && t.includes(q[1])) { t = t.replace(q[1], q[2]); used.add('i' + q[1]) } }); hit(t, 'ingredient') }
    }
    (cur.f || []).forEach((q, i) => { if (q[0] === x.n && !used.has(i)) say(`step swap never used: ${q[1]}`) });
    (cur.j || []).forEach(q => { if (q[0] === x.n && !used.has('j' + q[1])) say(`words never found in a step: ${q[1]}`) });
    (cur.i || []).forEach(q => { if (q[0] === x.n && !used.has('i' + q[1])) say(`ingredient swap never used: ${q[1]}`) });
  }
  delete cur._r; delete cur._hid; out.push(cur);
};
for (const l of lines) {
  if (/—|–/.test(l)) say('long dash: ' + l);
  const c = l.slice(1).split('|').map(x => x.trim());
  if (l[0] === '=') {
    done(); const [id, z, m, t, r] = c, nf = NF.get(id); cur = { id, z: z.split(',').map(Number), m: m.split(',').map(Number), t, r, d: [], _hid: [] };
    if (!nf) { say('has no round in name-film-src.txt'); cur._r = []; continue }
    Object.assign(cur, { s: nf.s, x: nf.f, q: nf.q, g: nf.g }); if (![...cur.z, ...cur.m].every(n => n >= 0 && n <= 100)) say('close-ups need two numbers each');
    if (!t || !r || t.length > 72 || r.length > 92) say('clue or reveal line missing or too long');
    let p = slug(id) + '.json'; if (!fs.existsSync(path.join(ROOT, 'data/recipes2', p))) p = slug(id.normalize('NFD').replace(/[\u0300-\u036f]/g, '')) + '.json'; cur._r = rj('data/recipes2/' + p).dishes; continue;
  }
  if (l[0] === '!') { (cur.f = cur.f || []).push([+c[0] - 1, c[1], c[2]]); continue }
  if (l[0] === '+') { (cur.i = cur.i || []).push([+c[0] - 1, c[1], c[2]]); continue }
  if (l[0] === '*') { const r = l.slice(1).split('|'); (cur.j = cur.j || []).push([+r[0] - 1, r[1].replace(/^ | $/g, ''), (r[2] || '').trim()]); continue }
  const f = l.split('|').map(x => x.trim()), n = +f[0] - 1, r = cur._r[n]; if (!r) { say('no dish ' + f[0]); continue }
  const x = { n, k: r.course, h: f[1][0].toUpperCase(), w: Math.max(4, Math.min(9, f[1].length)), p: f[2], l: f[3] }; cur._hid.push(f[1].toLowerCase());
  for (const e of f.slice(4)) { const m = /^([va]): (.+?) ~ (.+)$/.exec(e); if (m) x[m[1]] = [m[2], m[3]]; else if (e) say('cannot read: ' + e) }
  if (r.veg === false) { x.meat = 1; const has = r.alt && (r.alt.veg || r.alt.veg_af); if (has && !x.v) say('no vegetarian line: ' + r.n); if (!has && x.v) say('vegetarian line but no recipe: ' + r.n) }
  const wet = r.af === false || (r.ingredients || []).some(i => i.aisle === 'Bottle shop');
  /* cooked in wine with no alcohol free version: the dish sits out a no alcohol night (1 as written, 2 the vegetarian one too) */
  const soak = v => v && (v.af === false || (v.ingredients || []).some(i => i.aisle === 'Bottle shop')), alt = r.alt || {};
  if (wet && !alt.af) x.o = 1; if (soak(alt.veg) && !alt.veg_af) x.o = (x.o || 0) + 2;
  if (wet) { x.wet = 1; if (r.course === 'd' && !x.a) say('no alcohol free line: ' + r.n); if (!x.a && [x.p, x.l, ...(x.v || [])].some(t => BOOZE.test(t))) say('names alcohol with no alcohol free line: ' + r.n); if (x.a && !(r.alt && (r.alt.af || r.alt.veg_af))) say('alcohol free line but no recipe: ' + r.n) }
  if (x.a && x.a.some(t => BOOZE.test(t.replace(/alcohol-free (lager|beer|wine)|ginger beer/gi, '')) && !/^cold lager$/.test(t))) say('alcohol in the alcohol free line: ' + x.a.join(', '));
  for (const [p, d] of [[x.p, x.l], x.v, x.a].filter(Boolean)) if (!p || !d || p.length > 42 || d.length > 54 || !/[.]$/.test(d)) say(`dish line missing, too long or no full stop: ${p} / ${d}`);
  cur.d.push(x);
}
done();
if (new Set(out.map(o => o.id)).size !== out.length) bad.push('a film is in twice');
if (bad.length) { console.error('mystery.json NOT built:\n' + [...new Set(bad)].join('\n')); process.exit(1) }
fs.writeFileSync(path.join(ROOT, 'data/mystery.json'), JSON.stringify(out));
console.log(`mystery.json: ${out.length} sealed menus`);
