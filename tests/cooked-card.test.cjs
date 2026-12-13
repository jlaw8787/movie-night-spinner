// Cooked it card (4 Dec): the button sits in More options next to Share as a post, the photo comes from the phone's own picker,
// the card is 4:5 in the cinema look, the share text links the film's menu page, and the photo is never sent anywhere.
const fs = require('fs'), path = require('path'), assert = require('assert');
const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const app = fs.readFileSync(path.join(root, 'app.js'), 'utf8');

const more = html.slice(html.indexOf('<div class="more-menu">'), html.indexOf('</div>', html.indexOf('<div class="more-menu">')));
assert(/>Tonight<\/p>[^]*id="cookedBtn"[^>]*>I cooked it<[^]*>In the kitchen</.test(more), 'I cooked it button sits in the Tonight group of More options');

const start = app.indexOf('function cookedDishes('), end = app.indexOf('/* trifolds:', start);
assert(start > 0 && end > start, 'cooked it code found');
const code = app.slice(start, end);
assert(/W=1080,H=1350/.test(code), 'card is 1080x1350 like the post card');
assert(/BOX OFFICE BITES/.test(code) && /#e7c069/.test(code), 'cinema red and gold look');
assert(/\.accept="image\/\*"/.test(code), 'photo picker takes images (camera or library)');
assert(/menu\/\$\{slug\(f\.title\)\}-\$\{f\.year\}\//.test(code), 'share text links the film menu page');
assert(/"card",\{text/.test(code), 'uses the shared card overlay');
assert(!/fetch\(|XMLHttpRequest|supabase|localStorage/i.test(code), 'the photo is never uploaded or stored');
assert(!/—/.test(code) && !/—/.test(more), 'no em dashes');
console.log('cooked-card: ok');
