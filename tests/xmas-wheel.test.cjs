/* Josh, 28 Dec: Christmas films are off the wheel from 27 Dec to 30 Sep, and back on from 1 Oct to 26 Dec */
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const src = fs.readFileSync(path.join(__dirname, '..', 'app.js'), 'utf8');
const a = src.indexOf('function xmasOffWheel('), b = src.indexOf('function setList(){');
assert(a > 0 && b > a, 'xmasOffWheel and wheelFilm sit just above setList');
const { xmasOffWheel, wheelFilm } = new Function(src.slice(a, b) + 'return {xmasOffWheel, wheelFilm};')();
const d = (m, day) => new Date(2027, m - 1, day);
for (const [m, day, off] of [[12, 26, false], [12, 27, true], [12, 31, true], [1, 1, true], [7, 15, true], [9, 30, true], [10, 1, false], [11, 15, false], [12, 25, false]]) {
  assert.strictEqual(xmasOffWheel(d(m, day)), off, `${day}/${m} should be ${off ? 'off' : 'on'}`);
}
assert.strictEqual(wheelFilm({ theme: 'xmas' }, d(2, 1)), false);
assert.strictEqual(wheelFilm({ theme: 'xmas' }, d(10, 1)), true);
assert.strictEqual(wheelFilm({ theme: 'cop' }, d(2, 1)), true);
const cine = fs.readFileSync(path.join(__dirname, '..', 'cinema.js'), 'utf8');
assert(/wheelFilm\(f\)/.test(cine), 'the Now showing line-up skips films that are off the wheel');
console.log('xmas-wheel ok');
