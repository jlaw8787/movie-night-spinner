#!/usr/bin/env node
/* The table kit pictures live on their own site, kits.reeldinner.com, from the repo jlaw8787/reel-dinner-kits (docs/KITS-SITE.md).
   This repo keeps the kit files (kits/<key>.js) and the tick list code. The kits repo keeps assets/kits/<key>/, at the same paths.

   node scripts/kits-site.cjs stamp          points every kits/<key>.js (and the bulk kit template) at window.KIT_BASE. Safe to run again.
   node scripts/kits-site.cjs sync [DIR]     copies this repo's assets/kits/ into the kits repo checkout (default ../reel-dinner-kits),
                                              kit by kit: new and changed pictures in, pictures a kit no longer has out. Commit and push there after.
   node scripts/kits-site.cjs pull [DIR]     the other way: fills this repo's assets/kits/ from the kits repo checkout, for building and local tests.
   node scripts/kits-site.cjs check [DIR]    every kit file is stamped, every kit has its pictures in the kits repo checkout, and the kits site
                                              is under its size limit. Exits 1 on a gap. */
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');
const [cmd, dirArg] = process.argv.slice(2);
const KITS = path.resolve(dirArg || process.env.KITS_REPO || path.join(ROOT, '..', 'reel-dinner-kits'));
const LIMIT = 1024 * 1024 * 1024, WARN = 0.8;
const kitFiles = () => fs.existsSync(path.join(ROOT, 'kits')) ? fs.readdirSync(path.join(ROOT, 'kits')).filter(n => n.endsWith('.js')).sort() : [];
const ls = d => fs.existsSync(d) ? fs.readdirSync(d).filter(n => !n.startsWith('.')).sort() : [];
const dirSize = d => ls(d).reduce((n, f) => { const p = path.join(d, f), s = fs.statSync(p); return n + (s.isDirectory() ? dirSize(p) : s.size); }, 0);
const mb = n => (n / 1048576).toFixed(0) + ' MB';

/* the two changes a kit file needs: its picture folder starts at KIT_BASE, and the invite background is asked for with permission
   headers, or the phone invite canvas could not be saved or shared once the picture comes from another site */
const OLD_A = 'A="assets/kits/"+KEY+"/"', NEW_A = 'A=(window.KIT_BASE||"")+"assets/kits/"+KEY+"/"';
function stampText(s) {
  s = s.split(OLD_A).join(NEW_A);
  s = s.replace(/\b(\w+)=new Image\(\);(?!\1\.crossOrigin)/g, '$1=new Image();$1.crossOrigin="anonymous";');
  return s;
}
const stamped = s => s.includes(NEW_A) && !s.includes(OLD_A) && !/\b(\w+)=new Image\(\);(?!\1\.crossOrigin)/.test(s);

if (cmd === 'stamp') {
  let n = 0;
  const files = kitFiles().map(f => path.join(ROOT, 'kits', f)).concat([path.join(ROOT, 'scripts/kits/lib/kit-template.js')]);
  for (const p of files) {
    if (!fs.existsSync(p)) continue;
    const s = fs.readFileSync(p, 'utf8'), t = stampText(s);
    if (!t.includes(NEW_A)) { console.log('NOT STAMPED (no picture folder line found, fix by hand): ' + path.relative(ROOT, p)); process.exitCode = 1; continue; }
    if (t !== s) { fs.writeFileSync(p, t); n++; }
  }
  console.log(`stamped ${n} file(s), ${files.length} looked at`);
} else if (cmd === 'sync' || cmd === 'pull') {
  const from = cmd === 'sync' ? path.join(ROOT, 'assets/kits') : path.join(KITS, 'assets/kits');
  const to = cmd === 'sync' ? path.join(KITS, 'assets/kits') : path.join(ROOT, 'assets/kits');
  if (!fs.existsSync(cmd === 'sync' ? KITS : from)) { console.log('No kits repo checkout at ' + KITS + '. Clone jlaw8787/reel-dinner-kits there, or pass its folder.'); process.exit(1); }
  let added = 0, changed = 0, gone = 0;
  for (const key of ls(from)) {
    const a = path.join(from, key), b = path.join(to, key);
    if (!fs.statSync(a).isDirectory()) continue;
    fs.mkdirSync(b, {recursive: true});
    const want = new Set(ls(a));
    for (const f of want) {
      const src = path.join(a, f), dst = path.join(b, f);
      if (!fs.existsSync(dst)) { fs.copyFileSync(src, dst); added++; }
      else if (!fs.readFileSync(src).equals(fs.readFileSync(dst))) { fs.copyFileSync(src, dst); changed++; }
    }
    /* a kit's own folder is mirrored exactly; kits that are only on the other side are left alone */
    for (const f of ls(b)) if (!want.has(f)) { fs.rmSync(path.join(b, f), {recursive: true, force: true}); gone++; }
  }
  console.log(`${cmd}: ${added} new, ${changed} changed, ${gone} removed. Kit pictures there now ${mb(dirSize(to))}`);
} else if (cmd === 'check') {
  const gaps = [];
  for (const f of kitFiles()) {
    const key = f.slice(0, -3), s = fs.readFileSync(path.join(ROOT, 'kits', f), 'utf8');
    if (!stamped(s)) gaps.push(`${key}: kit file not pointed at the kits site (node scripts/kits-site.cjs stamp)`);
    if (fs.existsSync(KITS)) {
      const there = path.join(KITS, 'assets/kits', key), here = path.join(ROOT, 'assets/kits', key);
      if (!ls(there).length) gaps.push(`${key}: no pictures in the kits repo (node scripts/kits-site.cjs sync)`);
      else if (ls(here).length) for (const p of ls(here)) if (!fs.existsSync(path.join(there, p)) || !fs.readFileSync(path.join(here, p)).equals(fs.readFileSync(path.join(there, p)))) { gaps.push(`${key}: ${p} differs from the kits repo (node scripts/kits-site.cjs sync)`); break; }
    }
  }
  if (fs.existsSync(KITS)) {
    const size = dirSize(KITS); /* dot folders such as .git are left out */
    console.log(`kits site: ${kitFiles().length} kits, ${mb(size)} of the 1 GB limit (${Math.round(size / LIMIT * 100)}%)`);
    if (size > LIMIT) gaps.push('kits site is over 1 GB: GitHub Pages will refuse it. See docs/KITS-SITE.md, "When the kits site fills up"');
    else if (size > LIMIT * WARN) console.log('WARNING: the kits site is past 80% of its 1 GB. See docs/KITS-SITE.md, "When the kits site fills up"');
  } else console.log('No kits repo checkout at ' + KITS + ', so only the kit files were checked');
  gaps.forEach(g => console.log('  ' + g));
  console.log(gaps.length ? `${gaps.length} gap(s)` : 'kits site check: all good');
  process.exit(gaps.length ? 1 : 0);
} else {
  console.log(fs.readFileSync(__filename, 'utf8').split('*/')[0]);
}
