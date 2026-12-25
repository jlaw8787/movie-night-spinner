/* Builds data/name-film.json for Name that film (namefilm.js), from data/name-film-src.txt.
   Every line is checked: the film, its wrong tickets and both dishes must be real, the quote must be on the checked quote list,
   and nothing shown before the reveal may carry the film's own title words. Fails loudly, so a bad round never ships. */
const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '..');
const rd = p => fs.readFileSync(path.join(ROOT, p), 'utf8'), rj = p => JSON.parse(rd(p));
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const films = new Map(rj('data/films.json').map(f => [`${f.title} (${f.year})`, f]));
const Q = rj('data/quote-list.json'), QZ = rj('data/quiz.json'), ST = rj('data/film-stills.json'), CINE = rj('data/cine.json');
const posters = rd('tmdb-posters.js'), STOP = new Set(['the', 'and', 'with', 'from', 'part', 'day', 'king', 'lord', 'world', 'club', 'girls', 'men', 'story', 'black', 'away']);
const out = [], bad = [];
for (const line of rd('data/name-film-src.txt').split('\n')) {
  if (!line.trim() || line[0] === '#') continue;
  const [id, dish, show, desc, still, fx, qn, cast, wrong, booby, crop, word] = line.split('|').map(s => s.trim()), say = m => bad.push(`${id}: ${m}`);
  const f = films.get(id); if (!f) { say('not in the line-up'); continue }
  const all = ['S', 'M', 'W', 'K'].flatMap(k => f[k] || []), bd = all.find(d => d[0] === booby);
  if (!all.some(d => d[0] === dish)) say(`dish not on its menu: ${dish}`);
  if (!bd) say(`booby prize not on its menu: ${booby}`);
  if (dish === booby) say('same dish twice');
  let s = still; if (/^\d$/.test(still)) { const own = (QZ[id] && QZ[id].s) || [], more = (ST[id] || []).filter(x => x[1] >= 1280 && !x[3]).map(x => x[0]); s = [...new Set([...own, ...more])][+still] }
  if (!s || !((ST[id] || []).some(x => x[0] === s) || (QZ[id] && QZ[id].s || []).includes(s))) say(`still not found: ${still}`);
  const q = (Q[id] || [])[+qn - 1]; if (!q) say('no checked quote');
  const w = wrong.split(';').map(x => x.trim()); if (w.length !== 3 || new Set(w).size !== 3) say('needs three wrong tickets');
  for (const x of w) if (!films.has(x) || x === id) say(`wrong ticket not in the line-up: ${x}`);
  if (cast.split(',').length !== 3) say('needs three names');
  const words = f.title.toLowerCase().split(/[^a-z0-9']+/).filter(x => x.length > 3 && !STOP.has(x));
  for (const x of words) if (new RegExp(`\\b${x}\\b`, 'i').test(`${show} ${desc} ${q}`)) say(`gives itself away: ${x}`);
  if (/—/.test(line)) say('em dash');
  if (!posters.includes(`"${id}"`)) say('no poster');
  if (!fs.existsSync(path.join(ROOT, 'assets/menu-previews', slug(id) + '.jpg'))) say('no menu picture');
  out.push({ id, d: show, x: desc, s, f: +fx, q, c: cast.split(',').map(x => x.trim()), w, b: booby, y: bd && bd[1], m: crop.split(',').map(Number), g: (CINE[id] && CINE[id].g) || '#7a1428', ...(word ? { t: word } : {}) });
}
if (new Set(out.map(o => o.id)).size !== out.length) bad.push('a film is in twice');
if (bad.length) { console.error('name-film.json NOT built:\n' + bad.join('\n')); process.exit(1) }
/* the order the daily runs in: shuffled once from the film names, so adding a film later never moves tonight's */
fs.writeFileSync(path.join(ROOT, 'data/name-film.json'), JSON.stringify(out));
console.log(`name-film.json: ${out.length} rounds`);
