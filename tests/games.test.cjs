/* Film games: every game on the Games tab has its page, its page parses, nothing hides it from search by mistake, and the header has its tab */
const fs = require('fs'), path = require('path'), vm = require('vm'), crypto = require('crypto'), assert = require('assert');
const rd = p => fs.readFileSync(path.join(__dirname, '..', p), 'utf8');
const fr = rd('friends.js'), ix = rd('index.html'), app = rd('app.js');
const G = vm.runInNewContext('(' + fr.slice(fr.indexOf('const GAMES={') + 12, fr.indexOf('\nfunction play(k)')) + ')');
const keys = Object.keys(G), films = new Set(JSON.parse(rd('data/films.json')).map(f => (f.title + ' (' + f.year + ')').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')));
assert(keys.length >= 173, 'games are missing');
const ver = crypto.createHash('sha1').update(rd('games/table.js')).digest('hex').slice(0, 8), where = rd('games/table.js');
for (const k of keys) {
  const [url, name, line] = G[k]; assert(films.has(k), k + ' is not a film on the site'); assert(name && line, k + ' has no name or line');
  const h = rd(url.slice(1)); assert(!/noindex/.test(h), url + ' carries the beta noindex tag'); assert(h.includes('/games/table.js?v=' + ver), url + ' loads an old table.js');
  assert(where.includes("'" + url + "'"), url + ' cannot be reached with a table code');
  for (const m of h.matchAll(/<script>([\s\S]*?)<\/script>/g)) {
    new vm.Script(m[1], { filename: url });
    assert(!/^(const|let|class) (top|window|location|document)\b/m.test(m[1]), url + ' uses a name the browser keeps for itself, so the page would not start');
  }
}
assert(!/noindex/.test(ix + rd('join.html')), 'the beta noindex tag is on live');
for (const id of ['viewGamesBtn', 'viewGames', 'findFilm']) assert(ix.includes('id="' + id + '"'), id + ' is missing from the page');
assert(/rd-games/.test(app) && /rd-games/.test(rd('games-room.js')) && /games-room\.js\?v=/.test(ix), 'the Games tab has nothing to open');
assert(/<h2>Film games<\/h2>/.test(rd('privacy.html')), 'the privacy page does not cover the games');
console.log('PASS film games: ' + keys.length + ' games, every page there and ready.');
