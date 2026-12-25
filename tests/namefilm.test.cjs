// Name that film (namefilm.js, data/name-film.json from scripts/build-namefilm.cjs, written rounds in data/name-film-src.txt)
const fs = require('fs'), path = require('path'), assert = require('assert'), root = path.join(__dirname, '..');
const rd = p => fs.readFileSync(path.join(root, p), 'utf8');
const films = new Map(JSON.parse(rd('data/films.json')).map(f => [f.title + ' (' + f.year + ')', f]));
const raw = JSON.parse(rd('data/name-film.json')), D = Array.isArray(raw) ? raw : raw.rounds, js = rd('namefilm.js'), html = rd('index.html');
const low = s => String(s).toLowerCase(), STOP = new Set(['the', 'and', 'vol', 'one', 'day', 'big', 'club']);
assert.ok(D.length >= 50, 'fewer than 50 rounds'); assert.strictEqual(new Set(D.map(r => r.id)).size, D.length, 'a film is in twice');
for (const r of D) {
  assert.ok(films.has(r.id), 'no such film: ' + r.id);
  const t = r.id.replace(/ \(\d{4}\)$/, ''), words = low(t).split(/[^a-z0-9]+/).filter(w => w.length > 2 && !STOP.has(w));
  const clue = low([r.d, r.l].join(' ')).split(/[^a-z0-9]+/);
  for (const w of words) assert.ok(!clue.includes(w), `${r.id}: the docket gives it away (${w})`);
  assert.ok(!low(r.q).includes(low(t)), r.id + ': the quote says the title');
  assert.ok(fs.existsSync(path.join(root, 'assets/menu-previews')), 'no menu pictures');
}
for (const f of ['namefilm.js', 'data/name-film-src.txt']) assert.ok(!rd(f).includes(String.fromCharCode(8212)), 'em dash in ' + f);
assert.ok(/namefilm\.js\?v=/.test(html) && html.includes('id="nfStrip"'), 'game not on the page');
assert.ok(!/openTrivia/.test(rd('app.js')), 'Trivia spin is back'); assert.ok(/name-film/.test(rd('sw.js')), 'not kept offline');
assert.ok(js.includes('Date.UTC(2026,11,26)') || /Date\.UTC\(2026, ?11, ?26\)/.test(js), 'day one moved: every night would change film');
assert.ok(rd('privacy.html').includes('Name that film'), 'privacy page does not mention the scores');
/* 26 Dec phone run: stopping pointerdown made Safari swallow a tap on a match, and the welcome card sat on top of a shared score */
assert.ok(!/addEventListener\('pointerdown'[^\n]*preventDefault/.test(js), 'a tap on a match would do nothing in Safari');
assert.ok(/mns-welcome"\)&&!\/\[\?&\]\(film\|play\|quiz\|match\|invite\|mystery\)=/.test(rd('app.js')), 'the welcome card covers a shared link');
console.log(`PASS name that film: ${D.length} rounds, no giveaways on a docket or in a quote, offline and privacy wired.`);
