# Next 120 films: how to write one menu (28 Dec 2026)

Josh asked for "the full ripple for each" of the 120 films in his plan ("Reel Dinner: next 100 films plan", now 120). The list, with
group, title, year, Galaxy aisle and a plan note, is `wip/next120/list.txt` (group|title|year|aisle|note). TMDB data for all 120 is
already fetched (`wip/next120/tmdb.json`: overview, runtime, genres, cert, stills). Nothing here is ever deployed by you.

You write the menu source for the films you are given, in your own git worktree, check them, and reply. Do not commit, push,
or touch any branch. Do not edit app.js, layouts or scripts. Do not call any mcp__hearthbot__ tool.

## The standard (Josh's rules, all locked)
- A real menu from ONE real venue in the film's world on ONE night (a place the film shows or plainly names). Jurassic Park
  menu standard, aiming at 9.5 out of 10. Every dish is complete, cookable at home for 4, exciting, and tied to the film's
  places, scenes, characters, era and setting. Chef-owner voice. Never a pun on a plain item, never a stub.
- True to the film. Research before you write: WebSearch, then WebFetch the Wikipedia article (plot, setting, production)
  and a quotes page (Wikiquote, IMDb quotes, a script site). curl to Wikipedia is blocked here; use WebFetch. Never write a
  fact from memory alone. For 2025 and 2026 releases, use only what an opened page says, and keep the P cue to the first act.
- Quotes: a real line goes in quote marks only when you have read it word for word on TWO separate sources. List every quoted
  line in `QUOTES`. Otherwise write an unquoted note in the character's voice (flavour note `"kind": "note"`). No song lyrics,
  not even a line or a title phrase that is a lyric.
- Family fit: nothing crude or adult on a family card. A film TMDB files under Family (see tmdb.json genres), a kids,
  fairytale, Christmas-family or wizard film, and any card set where nobody drinks (prison, mess, galley, school or workplace
  canteen, a lab in orbit) is dry: `DRY = True`, and every drink is written alcohol-free in the data (not left to a filter).
  Grown-up films keep their alcohol (wine, cocktails, beer) with alcohol-free swaps.
- Real brands and real venue names are fine in text. No em dashes or en dashes anywhere. Plain, direct copy, no AI phrasing.
- Recipes and shopping lists are Australian for the shopper (metric, Celsius, capsicum, coriander, prawns, chips, biscuits,
  icing, frying pan). What the CARD prints (dish names, card notes, house lines, flavour, diet notes) uses the words of where
  the film is set: American cards say shrimp, fries, cookies, ground beef, scallions, cilantro, zucchini, eggplant, bell pepper,
  dessert, takeout, ketchup, yogurt, center; British cards say courgette, aubergine, crisps, sweets, double cream. The tests
  (tests/us-words.test.cjs, tests/spelling.test.cjs) hold the lists; read them.
- Food of the setting's time (tests/era-words.test.cjs): no sliders before 2005, no aioli in America before 1985, no chipotle
  before 1990, no panko before 1995, and many more. A film set well before its release gets `SET_YEAR`.

## Read first (skim, then go back when you need it)
1. docs/RIPPLE.md section 1, item 6 in full (reviews 30 to 53): every rule on notes, prices, pay words, venue words, era,
   country, currency, dry cards. These rules are what the tests and Josh's reviewers check.
2. wip/next100/BRIEF.md "What the pilot taught" (stock lines, words remaps, prop line lengths, veg ahead).
3. The source shape: wip/next100/src/good-will-hunting-1997.py. BUT the current finished data is the truth of today's house
   style, because every film was reworked through reviews 30 to 53. See a finished film with
   `python3 wip/next100/pack.py get "Good Will Hunting (1997)"`, and get 2 films already on the layout you pick
   (find them in data/film-format.json) to copy their flavour keys and note voice.
4. The layout file menu-formats/<layout>.js: read which flavour keys it reads (`words`, `labels`, `pay`, `priceEra`,
   `priceK`, `currency`, `country`, `home`, `dine`, `kick`, `camp`, `year`, `stamp` and so on) and its stock lines, and
   remap every stock line that does not fit your venue with `words`.

## Layout
Pick the shared layout that the venue really is (42 in menu-formats/). It has to be able to exist in the film's world
(tests/setting-layouts.test.cjs). Prefer under-used ones when they truly fit: bowling, skilodge, deli, clubhouse, drivein,
dimsum, arcade, foodcourt, hospital, pub, diningcar, airline, reception, saloon, precinct, tiki, motel, newspaper, prom,
tearoom. The most used (home, campfire, canteen, banquet, club, truck, diner) only when nothing else fits. FORMAT is
{format, era, tone}: era one of 1930s-40s 1950s 1960s 1970s 1980s 1990s 2000s modern; tone one of gritty glossy warm eerie
playful grand tender tense scrappy. Theme (FILM["theme"]) is one of the 25 in checkpack.py.

## The source file: wip/next120/src/<slug>.py
slug = the id lower-cased, every run of other characters turned into "-" ("Mr. & Mrs. Smith (2005)" is mr-mrs-smith-2005).
Same shape as the Good Will Hunting source, with these differences:
- `line` is the note the CARD prints for the dish: food first (what is in it, six words or more, names some food), then at
  most one short touch tying it to the film. Never opens with the dish's own name words, no plot recap, one full stop at the
  end, at most 100 characters before that full stop. A real line in a note goes in quote marks as its own sentence.
- `note` is the recipe card note: the plain menu description of what is in the dish.
- An alt's `note` is its diet note: same rule as `line`, describing the swap's real food. Each alt has its own `ahead`.
- `HOUSE`: one table item and one drink, notes six words or more naming food, never opening with the dish name.
- `TRIVIA`: 3 questions, [{"q": ..., "a": [4 options], "c": index of the right one}], each fact checked on an opened page.
- `QUOTES`: every real line printed in quote marks anywhere (flavour note, notes, winks, props). [] if none.
- `SET_YEAR`: the story year if well before the release year (and add `priceEra` in FLAVOUR), else None.
- `DRY`: True or False, per the family fit rule above.
- `SERIES`: the id of an existing series in data/series.json, or [{"new": "Series name"}], or [].
- Dishes: 2 or 3 starters (s), 1 or 2 mains (m), 1 sweet (w), 1 drink (d). Step minutes add up to prep plus cook; waits
  (chill, soak, marinate, rest, overnight 480) carry their real minutes. Every dish with meat, fish, gelatine or animal stock
  has alt veg; every dish with alcohol has alt af; both means veg_af too. A dry film's dishes carry no alcohol at all.
- Write a header comment with your sources (page names).

## Check, in your worktree only
```
python3 wip/next120/mk.py wip/next120/src/<slug>.py
python3 wip/newfilms/checkpack.py wip/next120/packs/<slug>.json      # fix every ERROR
python3 wip/next120/put.py wip/next120/packs/<slug>.json             # into the data of YOUR worktree only
python3 scripts/build-aisles.py && node scripts/build-data.cjs
L=/tmp/logs-$(basename $PWD); mkdir -p $L; for t in tests/*.test.cjs; do case $t in *dialogs*) continue;; esac; node $t >$L/$(basename $t).log 2>&1 || echo FAIL $t; done
```
Fix every test failure your films cause. Two known gaps are expected for new films and are not yours to fix: "printed menu
preview picture" and "menu preview out of date" (the previews are rendered later by a browser run). There is no browser in
this box, so the print checks run later; write lines short enough for the layout (props about 24 characters).

Then write wip/next120/notes/<slug>.md: venue and why, layout, sources opened, every fact you were unsure of.

## Reply
One line per film: film, layout and venue, anything unsure. Nothing else.

## Lessons from batch 1
- put.py already drops the stale Kicking & Screaming rollout row and filters horror-only streaming services off non-horror
  films. Do not hand edit menu-artwork-rollout.json or providers.js.
- The seven Musicals are already in scripts/build-aisles.py. If a film's built aisle differs from list.txt, say so in your reply;
  do not edit the script.
- Expected failures for new films: ripple ("printed menu preview picture") and pages-match ("no printed list in
  data/card-print.json"). Everything else must pass.
- When no page says what the characters eat at the venue, say so in the notes file, keep every dish true to the place and time,
  and claim no scene for a dish that the film does not show.
