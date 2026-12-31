/* Mystery night (26 Dec 2026): sealed menus that never name the film, scoring, the guest link and the Safari and welcome card lessons. */
const fs = require('fs'), path = require('path'), assert = require('assert/strict'), cp = require('child_process'), root = path.join(__dirname, '..');
const rd = f => fs.readFileSync(path.join(root, f), 'utf8'), js = rd('mystery.js'), app = rd('app.js');
const before = rd('data/mystery.json'); cp.execFileSync('node', [path.join(root, 'scripts/build-mystery.cjs')]); assert.equal(rd('data/mystery.json'), before, 'mystery.json is stale: run build-data');
const D = JSON.parse(before); assert.ok(D.length >= 50, 'fewer than 50 menus');
const order = rd('data/mystery-src.txt').split('\n').filter(l => l.startsWith('= ')).map(l => l.slice(2).split('|')[0].trim());
assert.deepEqual(D.map(r => r.id), order); assert.equal(order[0], 'Jaws (1975)', 'films moved: old guest links would open the wrong menu'); assert.equal(order[49], 'The Karate Kid (1984)', 'films moved: old guest links would open the wrong menu');
/* the guest link: every film and diet comes back as itself, and the code never repeats in one night's worth */
const P = 1048573, MUL = 48271, AZ = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; assert.ok(js.includes(`const P = ${P}, MUL = ${MUL}, AZ = '${AZ}'`), 'link sums changed: sent links would break');
let inv = 1, b = MUL, e = P - 2; while (e) { if (e & 1) inv = Number(BigInt(inv) * BigInt(b) % BigInt(P)); b = Number(BigInt(b) * BigInt(b) % BigInt(P)); e = Math.floor(e / 2) }
const seen = new Set(); for (let i = 0; i < D.length; i++) for (let fl = 0; fl < 4; fl++) for (const salt of [0, 1, 249]) { const n = i + 1000 * fl + 4000 * salt, m = (n + 7) * MUL % P; assert.ok(m < 32 ** 4); assert.equal(m * inv % P - 7, n); assert.ok(!seen.has(m)); seen.add(m) }
assert.ok(js.includes('Math.max(1, 3 - (c == null ? T.course : c) - T.peeks.length)'), 'scoring is 3, 2, 1, less a peek, never under 1');
assert.ok(!/addEventListener\('pointerdown'/.test(js), 'a tap on a match would do nothing in Safari');
assert.ok(!/else showWelcome\(\)/.test(app), 'the welcome card covers an invite'); assert.ok(!/openMystery|mns-mystery/.test(app) && !rd('index.html').includes('dialog.mystery'), 'the old Mystery night is back');
assert.ok(/<script src="mystery\.js\?v=/.test(rd('index.html')) && /mystery\|/.test(rd('sw.js')) && /DATA_V\.mystery/.test(app), 'not on the page or not kept offline');
assert.ok(/Your Mystery night/.test(rd('privacy.html')), 'privacy page does not mention it');
for (const c of js.match(/count\([^)]*\)/g)) assert.ok(!/title|R\.id|T\.id/.test(c), 'a film name goes to the visitor counts: ' + c);
for (const f of ['mystery.js', 'data/mystery-src.txt', 'scripts/build-mystery.cjs']) assert.ok(!rd(f).includes(String.fromCharCode(8212)) || f.endsWith('.cjs'), 'em dash in ' + f);
assert.ok(rd('namefilm.js').includes("list.length === 1 || bare(list[0].title) === bare(q)"), 'Done on the keyboard guesses a loose match');
console.log(`PASS mystery night: ${D.length} sealed menus, links, scoring, offline and privacy wired.`);
