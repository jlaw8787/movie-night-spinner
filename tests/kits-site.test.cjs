/* 28 Dec 2026: table kit pictures come from their own site, kits.reeldinner.com (docs/KITS-SITE.md).
   Every kit file builds its picture addresses from window.KIT_BASE, the invite background is asked for with permission headers
   (or the phone invite could not be saved once it comes from another site), app.js holds the one setting, and the worker saves the pictures. */
const fs = require('fs'), path = require('path'), assert = require('assert');
const R = p => fs.readFileSync(path.join(__dirname, '..', p), 'utf8');
const SITE = 'https://kits.reeldinner.com/';

const app = R('app.js');
assert(/var KIT_SITE="https:\/\/kits\.reeldinner\.com\/";/.test(app), 'app.js holds the kits site setting');
assert(app.indexOf('window.KIT_BASE=') < app.indexOf('document.addEventListener("error"'), 'KIT_BASE is set before the picture error listener');
assert(app.includes('t.src=src0.slice(ks.length)'), 'a kit picture the kits site cannot give tries this site once');

const files = fs.readdirSync(path.join(__dirname, '..', 'kits')).filter(n => n.endsWith('.js'));
assert(files.length > 0, 'kit files found');
for (const f of files.concat(['../scripts/kits/lib/kit-template.js'])) {
  const s = R(path.join('kits', f));
  assert(s.includes('A=(window.KIT_BASE||"")+"assets/kits/"+KEY+"/"'), `${f}: pictures start at KIT_BASE (node scripts/kits-site.cjs stamp)`);
  assert(!/\b(\w+)=new Image\(\);(?!\1\.crossOrigin)/.test(s), `${f}: invite picture asked for with permission headers (node scripts/kits-site.cjs stamp)`);
}
/* each kit, run with the kits site set, points its photo there; with no setting, at this site */
for (const f of files) {
  const key = f.slice(0, -3), src = R(path.join('kits', f));
  for (const base of [SITE, '']) {
    const w = {KIT_BASE: base, KIT_VER: {[key]: 'abc12345'}};
    new Function('window', 'document', 'self', src)(w, {createElement: () => ({getContext: () => ({})})}, w);
    const kit = (w.SIGKITS || {})[key];
    assert(kit, `${key}: registers itself`);
    assert.equal(kit.photo, `${base}assets/kits/${key}/whole-kit.webp?v=abc12345`, `${key}: photo address`);
  }
}
const sw = R('sw.js');
assert(sw.includes("url.host === 'kits.reeldinner.com' && url.searchParams.has('v')"), 'the worker saves stamped kit pictures from the kits site');
console.log(`kits site: ${files.length} kit files point at KIT_BASE`);
