/* About and privacy page (roadmap item 7): the page covers what is saved, what the card syncs, the credits and how
   to clear it all, the app links to it, and Reset everything really clears every key the page lists. */
const fs = require('fs'), path = require('path'), assert = require('assert');
const root = path.join(__dirname, '..');
const rd = f => fs.readFileSync(path.join(root, f), 'utf8');
const page = rd('privacy.html'), help = rd('support.html'), index = rd('index.html'), app = rd('app.js');

for (const id of ['device', 'account', 'credits', 'clear']) assert.ok(page.includes(`id="${id}"`), `privacy page has no #${id} section`);
assert.ok(page.includes('This product uses the TMDB API but is not endorsed or certified by TMDB.'), 'TMDB notice missing');
assert.ok(page.includes('assets/tmdb/tmdb-logo.svg'), 'TMDB logo missing');
assert.ok(/JustWatch/.test(page), 'JustWatch credit missing');
assert.ok(/Reset everything/.test(page) && /Delete my account/.test(page) && /Sign out/.test(page), 'clearing steps missing');
for (const f of ['privacy.html', 'support.html']) assert.ok(!/[\u2013\u2014]/.test(rd(f)), `${f} has an em or en dash`);
assert.ok(!/Put my card online|Use my card from another device/.test(help), 'help page still describes the old PIN sign-in');

/* the app links to the page from Settings and the footer */
assert.ok(/id="settings"[\s\S]*href="\/privacy\.html"[\s\S]*<\/dialog>/.test(index), 'Settings does not link to About and privacy');
assert.ok(/class="credit"[^\n]*href="\/privacy\.html"/.test(index), 'footer does not link to About and privacy');

/* Reset everything: run the app's own key filter over every key the scripts save */
const keep = app.match(/const RESET_KEEP=new Set\((\[[^\]]*\])\)/);
assert.ok(keep, 'RESET_KEEP not found');
const KEEP = new Set(JSON.parse(keep[1]));
assert.ok(/filter\(k=>\/\^\(mns-\|rd-\)\/\.test\(k\)&&!RESET_KEEP\.has\(k\)\)/.test(app), 'Reset everything no longer clears mns- and rd- keys');
const scripts = fs.readdirSync(root).filter(f => f.endsWith('.js')).map(rd).join('\n');
const keys = new Set([...scripts.matchAll(/localStorage\.setItem\(\s*["'`]((?:mns|rd)-[\w-]*)/g)].map(m => m[1]));
assert.ok(keys.has('rd-quiz') && keys.has('rd-namefilm') && keys.has('rd-mystery'), 'key scan found too little');
const left = [...keys].filter(k => !(/^(mns-|rd-)/.test(k) && !KEEP.has(k)) && !['mns-welcome', 'rd-auth'].includes(k));
assert.deepStrictEqual(left, [], 'Reset everything leaves these behind: ' + left.join(', '));
assert.deepStrictEqual([...KEEP].sort(), ['mns-welcome', 'rd-auth'], 'Reset everything keeps more than the welcome card and the sign-in');

console.log(`about and privacy: page sections, credits, links, reset covers ${keys.size} saved keys`);
