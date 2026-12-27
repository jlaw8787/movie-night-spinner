/* 22 Dec 2026: the front stage and Menu of the week follow the store calendar near a big day,
   film pages are counted, the beta is not, and a film link never opens under the welcome card. */
const fs = require('fs'), path = require('path'), assert = require('assert');
const R = p => fs.readFileSync(path.join(__dirname, '..', p), 'utf8');
const app = R('app.js'), cine = R('cinema.js'), idx = R('index.html');
const W = {}; const FILMS = new Function('window', R('films.js') + ';return FILMS')(W);
const from = app.indexOf('const dAt='), to = app.indexOf('const daysTo=');
assert(from > 0 && to > from, 'calendar block found');
const pre = 'const kidsMode=false,isLate=()=>false,halloweenRows=l=>[["Halloween",l.filter(f=>f.theme==="horror")]];';
const bigSeason = new Function('FILMS', pre + app.slice(from, to) + ';return bigSeason')(FILMS);
const at = (y, m, d) => { const s = bigSeason(new Date(y, m - 1, d)); return s && s.id; };
assert.equal(at(2026, 12, 22), 'xmas'); assert.equal(at(2026, 12, 25), 'xmas');
assert.equal(at(2026, 12, 29), 'newyear'); assert.equal(at(2027, 1, 1), 'newyear');
assert.equal(at(2026, 12, 1), null); assert.equal(at(2027, 2, 20), null);
assert.equal(at(2027, 10, 25), 'halloween'); assert.equal(at(2027, 3, 26), 'easter');
assert(bigSeason(new Date(2026, 11, 22)).ids.size >= 20, 'enough Christmas films');
assert(cine.includes('seasonNow()') && app.includes('const S=bigSeason()'), 'both places use it');
const page = R('menu/die-hard-1988/index.html');
assert(page.includes('reeldinner.goatcounter.com/count'), 'film pages are counted');
for (const h of [page, idx]) { const m = h.match(/if\(\/(\^\(www\\\.\)\?reeldinner\\\.com\$)\/\.test\(location\.hostname\)\)/); assert(m, 'host check');
  const rx = new RegExp(m[1]); assert(rx.test('reeldinner.com') && rx.test('www.reeldinner.com') && !rx.test('beta.reeldinner.com')); }
assert(/mns-welcome"\)&&!\/\[\?&\]\(film\|/.test(app), 'no welcome card over a film link');
assert(/function goatEvent\(/.test(app), 'goatEvent exists');
const wp = new Function('FILMS', 'const kidsMode=false,isKidSafe=()=>true;' + app.slice(app.indexOf('const WEEK_PICK='), app.indexOf('const MOTW_KIND=')) + ';return {weekPick,WEEK_PICK}')(FILMS);
for (const [k, id] of Object.entries(wp.WEEK_PICK)) { assert.equal(new Date(k + 'T12:00').getDay(), 1, k + ' is a Monday'); assert(FILMS.some(f => f.id === id), id + ' is on the wheel'); }
assert.equal(wp.weekPick(new Date(2026, 11, 27)).title, "National Lampoon's Christmas Vacation"); assert.equal(wp.weekPick(new Date(2026, 11, 28)).title, "Pulp Fiction"); assert.equal(wp.weekPick(new Date(2027, 0, 3)).title, "Pulp Fiction"); assert.equal(wp.weekPick(new Date(2027, 0, 4)).title, "Office Space"); assert.equal(wp.weekPick(new Date(2027, 0, 10)).title, "Office Space"); assert.equal(wp.weekPick(new Date(2027, 0, 11)).title, "Transformers"); assert.equal(wp.weekPick(new Date(2027, 0, 17)).title, "Transformers"); assert.equal(wp.weekPick(new Date(2027, 0, 18)).title, "Point Break"); assert.equal(wp.weekPick(new Date(2027, 0, 24)).title, "Point Break"); assert.equal(wp.weekPick(new Date(2027, 0, 25)), null);
assert(/contains\("staged"\)&&current;if\(cur/.test(cine), "the film behind the curtain never leads the front stage");
console.log('season front: ok');
