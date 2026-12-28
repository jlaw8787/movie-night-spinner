/* Builds the page's film data from the source files. Run after changing any of them:
     node scripts/build-data.cjs
   Sources (never loaded by the page):
     data/films.json        every film, with full dish methods and shopping
     movie-menus.js         the 124 finished poster menus
     data/recipes/*.json    exact 4-person recipes for every other film
   Output:
     films.js               the light index the page starts with: titles, years and themes only
     data/film/<slug>.json  one file per film, fetched when the film is opened
     data/dish-names.json   every film's dish names, for the seasonal shelves and the Candy bar, fetched once the page settles
     data/dish-notes.json   dish notes for the Candy bar search, fetched when the Candy bar opens */
const fs = require('fs'), path = require('path'), vm = require('vm'), crypto = require('crypto');
require('./build-formats.cjs');
const root = path.join(__dirname, '..');
const rd = p => fs.readFileSync(path.join(root, p), 'utf8');
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

const films = JSON.parse(rd('data/films.json'));
const ctx = {}; vm.createContext(ctx);
vm.runInContext(rd('movie-menus.js') + ';this.E=MOVIE_MENU_EDITIONS', ctx);
const EDITIONS = ctx.E;

const C = ['S', 'M', 'W', 'K'];
/* menu format library: per-film format, era, tone and identity (logo, poster colours, stills, flavour) */
const rj = n => { try { return JSON.parse(rd(n)); } catch (e) { return {}; } };
const KITF = fs.existsSync(path.join(root, 'data/kit-flavour.json')) ? JSON.parse(fs.readFileSync(path.join(root, 'data/kit-flavour.json'), 'utf8')) : {};
/* house lines: one table item and one drink written for each film's own venue (data/film-house.json) */
const HOUSE = rj('data/film-house.json');
const { snackCue } = require('./snack-cue.cjs');
const LIB = { fmt: rj('data/film-format.json'), fl: rj('data/film-flavour.json'), pal: rj('data/film-palette.json'), logo: rj('data/film-logos.json'), block: rj('data/logo-block.json'), sblock: rj('data/still-block.json'), st: rj('data/film-stills.json'), sfoc: rj('data/still-focus.json'), spick: rj('data/still-pick.json') };
const lite = [], names = {}, notes = {};
fs.mkdirSync(path.join(root, 'data/film'), { recursive: true });
const keep = new Set();
let missing = 0;
for (const f of films) {
  const id = f.title + ' (' + f.year + ')', s = slug(id);
  const o = { title: f.title, year: f.year, theme: f.theme };
  if (f.hw) o.hw = f.hw;
  if (EDITIONS[id]) o.e = 1;
  { const c = snackCue(f, LIB.fl[id]); if (c) o.sn = c; }
  lite.push(o);
  names[id] = C.map(k => (f[k] || []).map(d => d[0]));
  notes[id] = C.map(k => (f[k] || []).map(d => d[1] || ''));
  const out = { T: f.T, D: f.D, P: f.P };
  for (const k of C) out[k] = f[k] || [];
  const a = LIB.fmt[id];
  if (a && a.format) {
    o.lf = a.format;
    out.lib = { fmt: a.format, era: a.era, tone: a.tone, flavour: LIB.fl[id] ? (HOUSE[id] ? Object.assign({}, LIB.fl[id], { house: HOUSE[id] }) : LIB.fl[id]) : null, palette: LIB.pal[id] || null, logo: LIB.block[id] ? null : (LIB.logo[id] || null),
      stills: LIB.spick[id] ? LIB.spick[id].slice(0, 8) : (() => { const sb = LIB.sblock[id] || [], all = (LIB.st[id] || []).filter(x => x[1] >= 1280 && !sb.includes(x[0])), clean = all.filter(x => !x[3]); return (clean.length >= 2 ? clean : all).map(x => x[0]).slice(0, 8); })() };
    { const fo = {}, ar = Object.fromEntries((LIB.st[id] || []).map(x => [x[0], +(x[1] / x[2]).toFixed(3)])); for (const p of out.lib.stills) if (LIB.sfoc[p]) fo[p] = LIB.sfoc[p].concat(ar[p] || 1.778); if (Object.keys(fo).length) out.lib.focus = fo; }
  }
  else {
    /* hand-built menus: the table kit still needs the film's venue, prop, colours and stills */
    const kf = KITF[id], sb = LIB.sblock[id] || [], all = (LIB.st[id] || []).filter(x => x[1] >= 1280 && !sb.includes(x[0])), clean = all.filter(x => !x[3]);
    const stills = LIB.spick[id] ? LIB.spick[id].slice(0, 8) : (clean.length >= 2 ? clean : all).map(x => x[0]).slice(0, 8);
    if (kf || stills.length) out.kit = { flavour: kf || null, palette: LIB.pal[id] || null, stills };
  }
  { const r2p = path.join(root, 'data/recipes2', s + '.json'); if (fs.existsSync(r2p)) out.r2 = JSON.parse(fs.readFileSync(r2p, 'utf8')); }
  { const dp = path.join(root, 'data/diet', s + '.json'); if (fs.existsSync(dp)) out.diet = JSON.parse(fs.readFileSync(dp, 'utf8')); }
  if (EDITIONS[id]) out.edition = EDITIONS[id];
  else {
    const rp = path.join(root, 'data/recipes', s + '.json');
    if (fs.existsSync(rp)) out.recipe = JSON.parse(fs.readFileSync(rp, 'utf8'));
    else missing++;
  }
  /* each film file carries a fingerprint of its content, so phones fetch a changed film fresh and keep unchanged ones */
  const body = JSON.stringify(out);
  o.v = crypto.createHash('sha1').update(body).digest('hex').slice(0, 8);
  fs.writeFileSync(path.join(root, 'data/film', s + '.json'), body);
  keep.add(s + '.json');
}
for (const n of fs.readdirSync(path.join(root, 'data/film'))) if (!keep.has(n)) fs.unlinkSync(path.join(root, 'data/film', n));
/* the wider search index reads the film files just written */
require('./build-search.cjs');
/* Match night decks: only films whose menus passed the fact and vibe audits */
require('./build-match.cjs');
/* Quiz night: stills, dishes and genres for the auto rounds */
require('./build-quiz.cjs');
/* Name that film: the nightly rounds, checked line by line */
require('./build-namefilm.cjs');
/* Mystery night: the sealed menus, checked so nothing gives the film away */
require('./build-mystery.cjs');
const dv = x => crypto.createHash('sha1').update(JSON.stringify(x)).digest('hex').slice(0, 8);
/* signature table kits: kits/<film>-<year>.js, loaded only when that film's kit is opened. Each stamp also covers the kit's pictures, so a changed
   picture reaches phones. The pictures live in the kits repo (docs/KITS-SITE.md): they are read from this repo's assets/kits/ when present,
   else from the kits repo checkout (KITS_REPO, default ../reel-dinner-kits). With neither, the stamp saved in data/kit-stamps.json is kept
   while the kit file is unchanged, and a warning says the pictures were not checked */
function kitVer() {
  const stampsFile = path.join(root, 'data/kit-stamps.json'), old = rj('data/kit-stamps.json'), out = {}, keep = {}, blind = [];
  const kitsRepo = path.resolve(process.env.KITS_REPO || path.join(root, '..', 'reel-dinner-kits'));
  const names = fs.existsSync(path.join(root, 'kits')) ? fs.readdirSync(path.join(root, 'kits')).filter(n => n.endsWith('.js')).sort() : [];
  for (const n of names) {
    const key = n.slice(0, -3), js = fs.readFileSync(path.join(root, 'kits', n)), jsh = crypto.createHash('sha1').update(js).digest('hex').slice(0, 12);
    const dir = [path.join(root, 'assets/kits', key), path.join(kitsRepo, 'assets/kits', key)].find(d => fs.existsSync(d) && fs.readdirSync(d).length);
    let v;
    if (dir) { const h = crypto.createHash('sha1').update(js); for (const a of fs.readdirSync(dir).sort()) h.update(a).update(fs.readFileSync(path.join(dir, a))); v = h.digest('hex').slice(0, 8); }
    else if (old[key] && old[key].js === jsh) { v = old[key].v; blind.push(key); }
    else { v = crypto.createHash('sha1').update(js).update(String(old[key] && old[key].v || '')).digest('hex').slice(0, 8); blind.push(key); }
    out[key] = v; keep[key] = {js: jsh, v};
  }
  fs.writeFileSync(stampsFile, JSON.stringify(keep, null, 1) + '\n');
  if (blind.length) console.log(`kit stamps: no pictures found for ${blind.length} kit(s), so their stamps did not check the pictures. Clone jlaw8787/reel-dinner-kits next to this repo (or set KITS_REPO) and run again: ${blind.slice(0, 5).join(', ')}${blind.length > 5 ? '...' : ''}`);
  return out;
}
fs.writeFileSync(path.join(root, 'films.js'),
  '/* Generated by scripts/build-data.cjs from data/films.json. Do not edit by hand. */\nconst FILMS=' + JSON.stringify(lite) +
  '.map(e=>Object.assign(e,{id:e.title+" ("+e.year+")"}));\n' +
  'window.DATA_V=' + JSON.stringify({names: dv(names), notes: dv(notes), search: crypto.createHash('sha1').update(fs.readFileSync(path.join(root, 'data/search-index.json'))).digest('hex').slice(0, 8), match: crypto.createHash('sha1').update(fs.readFileSync(path.join(root, 'data/match-deck.json'))).digest('hex').slice(0, 8), trivia: fs.existsSync(path.join(root, 'data/trivia.json')) ? crypto.createHash('sha1').update(fs.readFileSync(path.join(root, 'data/trivia.json'))).digest('hex').slice(0, 8) : '', quiz: fs.existsSync(path.join(root, 'data/quiz.json')) ? crypto.createHash('sha1').update(fs.readFileSync(path.join(root, 'data/quiz.json'))).digest('hex').slice(0, 8) : '', namefilm: crypto.createHash('sha1').update(fs.readFileSync(path.join(root, 'data/name-film.json'))).digest('hex').slice(0, 8), mystery: crypto.createHash('sha1').update(fs.readFileSync(path.join(root, 'data/mystery.json'))).digest('hex').slice(0, 8)}) + ';\n' +
  'window.SNACKS=' + JSON.stringify(rj('data/snacks.json').length ? rj('data/snacks.json') : []) + ';\n' +
  'window.SERIES=' + JSON.stringify(rj('data/series.json').length ? rj('data/series.json') : []) + ';\n' +
  'window.LIB_VER=' + JSON.stringify(Object.fromEntries((fs.existsSync(path.join(root, 'menu-formats')) ? fs.readdirSync(path.join(root, 'menu-formats')) : []).filter(n => n.endsWith('.js')).map(n => [n.slice(0, -3), crypto.createHash('sha1').update(fs.readFileSync(path.join(root, 'menu-formats', n))).digest('hex').slice(0, 8)]))) + ';\n' +
  /* signature table kits: see kitVer() above */
  'window.KIT_VER=' + JSON.stringify(kitVer()) + ';\n');
fs.writeFileSync(path.join(root, 'data/dish-names.json'), JSON.stringify(names));
fs.writeFileSync(path.join(root, 'data/dish-notes.json'), JSON.stringify(notes));

/* stamp every local script with a content hash so phones pick up changes straight away */
const hash = p => crypto.createHash('sha1').update(fs.readFileSync(path.join(root, p))).digest('hex').slice(0, 8);
let html = rd('index.html');
html = html.replace(/(src|href)="((?:assets\/fonts\/)?[\w.-]+\.(?:js|css))(\?v=[\w_]+)?"/g, (m, a, f) => fs.existsSync(path.join(root, f)) ? `${a}="${f}?v=${hash(f)}"` : m);
fs.writeFileSync(path.join(root, 'index.html'), html);
let sw = rd('sw.js');
const ver = crypto.createHash('sha1').update(html + rd('app.js') + rd('formats-core.js') + rd('films.js') + rd('offline.html') + rd('manifest.webmanifest')).digest('hex').slice(0, 8);
sw = sw.replace(/const VERSION = '[^']*'/, `const VERSION = 'mns-${ver}'`);
fs.writeFileSync(path.join(root, 'sw.js'), sw);
console.log(`films ${lite.length}, editions ${lite.filter(f => f.e).length}, missing recipes ${missing}`);

/* static film pages, sitemap.xml and robots.txt for Google (menu/<slug>/) */
require('./build-seo.cjs');
require('./build-layout-tracker.cjs');/* 24 Nov: docs/layout-tracker.csv */
require('./build-cine-data.cjs');/* 13 Dec: data/cine.json for the cinematic stage */
