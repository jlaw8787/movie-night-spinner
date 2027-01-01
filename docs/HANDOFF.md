# Handover: Movie Night Spinner

Read this first in a new chat. Last updated 7 Nov 2026. Start with "7 Nov, audit" at the bottom.

## Where things are

- Repo: jlaw8787/movie-night-spinner
- Launch branch: wip/menu-polish (917768a22)
- Work branch: wip/store-overhaul, everything pushed (7 Nov evening). It sits on top of menu-polish. main has one extra commit (d30fb02ac) that merges in clean.
- Live on Netlify while GitHub is flagged: https://movie-night-spinner.netlify.app (Netlify project "movie-night-spinner", site id b641e7a7-b7d1-44cc-95e1-79f0bc20acf6). Deployed 7 Nov evening from wip/store-overhaul at e158604 (deploy 6aef1529, app.js?v=d0ead51b), all 900 audited and check-print-text passed. Deploy from a trimmed copy: `git archive HEAD | tar -x -C /tmp/deploy`, delete audit, docs, sweep, wip, tests and scripts, copy .netlify in, and run the connector command there (the full folder now gets 500s from Netlify). To redeploy, use the Netlify connector's deploy-site on that project and run the command it gives from the repo folder. Plain static site, no build step. If the upload returns a 500, ask the connector for a fresh command and run it once more (6 Nov: the second try went through).
- GitHub account is still flagged, so Pages is down. When it clears:
  1. Merge wip/menu-polish into main
  2. Run the tests
  3. Push and check Pages
  4. Merge wip/store-overhaul on top

## The to-do

All 15 items in docs/review-2.md are done (3 Nov evening, notes against each item). Review 3 is worked through. Review 4 (8 out of 10, docs/review-4.md) is worked through on 4 Nov, notes against each item. Fifth review: 8.1 out of 10 (docs/review-5.md). Next: work down docs/review-5.md one item at a time, commit and push after each.

Left open from review 2, closed 4 Nov: sequel prices (checked: same-layout sequels already rise with the year; Crocodile Dundee II is a campfire out bush, cheaper than the Walkabout Creek pub on purpose); films with no good still (only Kenny has none and three have one, and posters cover all four, so no fallback needed); the missing assets/band.png (now a gingham strip on the Julie & Julia menu). Shopping lines now always read as one amount: spoons fold into weights or cups, counts round up, counted produce uses standard weights, herbs go by the bunch.

## Things added on 3 Nov (so they are not undone by accident)

- data/film-house.json: two house lines per shared-layout film (table item, drink) with a film note; `fit` lists which ones fit without hiding the film's own notes. Generic Fries, Bottomless coffee, Bread and butter, Tea or coffee are gone on purpose.
- app.js fitLines (shrinks one-line text to fit, never under 65%), foldClear (tiki rows off creases), nbRange (number ranges never split), libVary (per-venue wording of stock notices, never longer than the original line).
- Josh's rule: Easter eggs and the film's own dish notes come first. Only house lines drop when a layout runs out of room, never a dish.
- Phone printed menus: one page per screen with swipe and dots; the full size view opens at fit to width with pinch zoom.
- Fold menus (takeaway, tiki and the hand-built fold PDFs): no text on a crease, checked on all 42.
- Desktop: shorter marquee framed on the letter board; weekly strips, checklist and stubs in the right column.

## Rules Josh has set

- Ripple rule (17 Nov): plan every change against docs/RIPPLE.md before building. Every film needs every piece; scripts/check-ripple.cjs blocks the deploy if one is missing.
- Two brands, never mixed. Cinema (Movie Night Spinner: box office, wheel, marquee, candy bar) is red and gold. Galaxy Video (the store) is purple, gold, teal and pink.
- No em dashes anywhere, in chat, code or files.
- Plain, direct Australian tone. No AI-sounding phrasing.
- Questions as tappable pop-ups, one at a time.
- Short need-to-know replies first.
- Lock a direction once set, no drift. Josh watches token spend.
- Spell it "Weeklys".
- Real brands and TMDB posters are in. Josh likes posters on the menus (turned back on 3 Nov, LIB_POSTER_ON in app.js). Do not remove them.
- Shared menus use period prices, not year-coded ones.
- Phones show the printed menu first, then the text menu.
- Menus: show all dishes, cook 5.
- Candy bar and aisle real photos are deferred until free real photos turn up.
- Printed extras (table kit and so on) parked.

## How to work in the repo

- Vanilla JS single page: index.html (CSS and markup), app.js, films.js (generated), formats.js and formats-core.js (hand-built menus), menu-formats/*.js (30 shared layouts).
- Data sources: data/films.json, data/film-flavour.json (source of venue, sign and so on for shared menus), data/film-format.json. data/film/*.json is generated, never hand edit it.
- After any JS or data change run `node scripts/build-data.cjs`. It regenerates files and stamps ?v= cache hashes in index.html and sw.js.
- Tests: `node --check app.js`, then every tests/*.test.cjs except dialogs.test.cjs. Never write the text "app.js" in an index.html comment (a test checks script order).
- Local server: `python3 -m http.server 4190` from the repo.
- TMDB key lives at /home/claude/.tmdb_key. Pass it as TMDB_KEY env var. Never commit it.
- Commits: `git -c user.name=Josh -c user.email=joshdl_87@hotmail.com commit`.
- Logo sources: scripts/brand (flat vector SVG in HTML, render with render.py). Shop sign: scripts/compose-shopfront-real.py. Member card and sticker: scripts/compose-brand-extras.py.
- Photo credits: assets/hero/PHOTO-CREDITS.md and the site footer.

## Later

- Update the Design canvases with the new real photos and logo.
- Update og:image and URLs when the domain is bought.
- Accounts plan, app store apps, Box Office Bites social series: see Josh's notes.

## Added 4 Nov

- Sound starts off until the speaker is tapped (Josh's call). Stored as mns-sound "1".
- Untested extra dishes shop in their own last group, "For the extras, buy to suit".
- Phone half views of wide menus hide badly cut words and fade the cut edge (pvMask in app.js).
- Wheel redraws when its canvas resizes or the box office view returns.
- Review 5 fixes: diet switches redraw the card; step counts, packs, frying oil and hands-on time scale; layout wording fits the film (flavour beach, ride, sport, coin); film numbers only set the cents on period prices; extras merge into the shopping list; cook time from heat steps (tests/cook-times.test.cjs); bases like risotto and cooked rice shop as raw with a base step; water off the list; phone text menu uses the Prep sheet recipe; Galaxy Video new releases $4 for 3 nights.
- scripts/check-browser.cjs now builds one film per layout plus The Godfather and opens each Prep sheet. Keep it passing.
- 4 Nov afternoon: Print builds the finished PDF and prints that (printPdf in app.js), with 5mm margins and an ink-friendly prep sheet (inkSafe). Lock in asks "Director's cut" or "The full feature" (lockAsk). Table kit prints in its own colours. Kids' mode swaps whole drink names first (shared list at the top of each DRY). Canteen has army mess and prison days. House lines drop when their main noun matches a card dish. Tips for kids and non-drinkers sit under the method, untimed.

## 4 Nov, late afternoon
- Review 7's fix list is done (fixes 6 to 10), noted in docs/review-7.md, and deployed to Netlify (app.js?v=f3f14dd9).
- New shared helper: window.priceSense(menu,P) in app.js keeps card prices in order (mains over starters and sweets, spirits over plain drinks and sweets); used by truck, kiosk, lab, cafe and hotel.
- Shopping lines: PREP_TAIL strips prep words, STAPLE_RE lists salt and pepper with no amount, spoons round to halves, green and ripe fruit share one line.
- fullMenu: a card with one main shows the film's second main before a third starter.
- Table kit review done: docs/review-8.md (6.5 out of 10). All 8 fixes done 4 Nov, noted at the end of review-8.md, and deployed to Netlify (app.js?v=2e2f71ad).
- New kit helpers in app.js: kitFit (names shrink or go to two lines, departures cells fit) and kitReady (mounts kit pages offscreen, retries refused stills, runs kitFit and the dry pass). Kit Print now goes through printPdf like the menus.

## 4 Nov, evening
- Print and Save PDF draw cropped photos (object-fit) as cover or contain backgrounds in the export copy, since html2canvas ignores object-fit. Fixes squashed round frames and tent backs (Cars).
- Galaxy Video holiday calendar strip (On now, Coming up) turned back on in the store at Josh's call. The seasonal shelves themselves run in the app by date (SEASONS in app.js), no GitHub job needed. The only scheduled GitHub job is the monthly where-to-watch refresh, which is not running while GitHub is flagged.
- Movie days added 4 Nov (Josh picked the floating days and filling November, "suitable days only, don't overdo it"): Summer holidays (3 to 25 Jan), April Fools (29 Mar to 1 Apr, spoofs), Movember (all November, moustaches), Friday the 13th (Monday before each one, grown-up horror only, so nothing in kids' mode). Thanksgiving tried and dropped (dish matches pulled Christmas films). Remembrance Day skipped (two films).
- Christmas shelf runs 1 Nov to 26 Dec (Josh: the stores are into it from November).
- Store calendar strip only lists what is close: days marked big (Christmas, New Year's Eve, Easter, Halloween, Mother's Day, Father's Day) show a month out, everything else a week out, and the strip hides when nothing is due.

## Candy bar rebuild (4 Nov, night)
- The Candy bar is now a cinema counter (direction A from the mockup): a lit price board, Tonight's combos for the film on the wheel, the glass case (six picks for the film), Your tray (a docket of tonight's snacks with prices and a total) and the whole counter folded behind one button. The old hero photo is gone; the board does its job.
- Combos are worked out in app.js (snackCombos): one thing to eat, one cold, one sweet, from the theme's snacks (snackGoData plus snackPrefData). Names come from the film: the note author's order, "Film for two" with the venue sign, and a short "The ..." scene from the film's winks or a theme name (SNACK_THEME). Kids' mode, family films and no-alcohol nights skip anything with alcohol in the wording; vegetarian nights only get vegetarian snacks.
- Prices: each snack has a 1996 price in data/snacks.json ("price"), moved to the film's year by snackK. Combos come in about 12 per cent under the separate prices.
- The tray reads the same picks storage (mns-snacks-<film>). A combo shows as one line when all its snacks are in.
- The craving board sits folded under the counter (details#cbFold).

## 4 Nov, night: menu sweep and Candy bar (live, app.js?v=1a9eec96)
- Menu sweep merged: 306 flagged films split across six teams (branches sweep/hand-built-a, hand-built-b, shared-a, shared-b, shared-c, shared-d). Their notes and per-film patches are in sweep/<team>/. Card changes go through scripts/sweep-films.cjs; scripts/sweep-shot.cjs renders a film for checking.
- Cooked dishes live in data/recipes/<slug>.json (or movie-menus.js for editions). A card rename that skips those files prints the old dish beside the new one.
- Candy bar rebuilt as a cinema counter with combos for tonight's film (sweep/candy-bar, merged).
- 4 Nov, 8pm: everything merged and deployed (app.js?v=4e8a1bf3): review 9 code fixes and the menu teams' code items (sweep/code-r9, notes in docs/review-9.md), the cooked-dish follow-up (sweep/followup-data), and the last US spellings in film notes.
- Left open: The Untouchables still prints an evidence log, not a venue menu (layout rework); Get Shorty's Bloody Mary overlaps its "Before the meeting" heading (formats.js); bar tab page 1 too full on Blade and An American Werewolf even with notes off; kiosk leaves space under short menus; the tavern line "Rooms above, stabling round the back" shows on A Christmas Carol and Rise of the Guardians; the dry pass on Christmas-theme films swaps words instead of using the af recipe versions; "beef rounds of steaks" in shopping wording; sweets left on cards as extras now start unticked only where every cooked dish matches by name (hand-built menus keep all recipes ticked).
- Next: an independent review 10.
- Fixed: The Untouchables is now the Lexington Hotel banquet room menu (Bill of Fare, Mr Capone's pick, cold tea by the cup), same five cooked dishes; the case file lives on as Easter eggs (Treasury exhibit stamp, EVIDENCE photo, telegram cue). Table kit moved to the same venue.
- Fixed: Get Shorty's House Rule box and the "Before the meeting" section now sit in one column, so a longer drink line pushes the section down instead of overlapping it (also "creamy centre").
- Fixed: bar tab front sizes the poster or still from the height its dishes and notes need, so Blade and An American Werewolf show every name, price and note on page 1; short fronts keep the full-size poster.
- Fixed: kiosk uses the room. In one-column poster mode the note card floats into the menu area so dishes run down to the cue (cue gets the full width); header and cue are measured, not guessed; type can grow on short menus and spacing opens into what is left; notes that do not show come back one line then two, and with notes off the largest type that shows the most notes wins. Knocked Up shows 6 of 8 notes, Terminator 2 shows 5 of 8 with its cue back.
- Fixed: tavern footer prints "Rooms above, stabling round the back" only when the venue or sign names an inn, tavern, beds or rooms (Prancing Pony, Three Broomsticks, Benbow Inn); A Christmas Carol, Rise of the Guardians and the other kitchens, halls and workshops leave it off.
- Fixed: films that always print dry (kids, fairytale, Christmas, wizard themes) now take a dish's written alcohol-free version (alt.af: name, menu line, film copy from data/diet) on the printed and phone menus before the word pass, and the phone method uses that version's recipe; the plan, prep sheet and shopping keep the cook's own diet settings, and a drink with no af version still gets the word pass (dietMenuOnly, dietKeyF in app.js). The original name no longer comes back as a card extra.
- Fixed: shopping lines read cut names properly (planCont in app.js): round, square and disc join rib, ear and head as part of the food's name unless "of" follows, so "9 thin beef round steaks, about 1.4kg", "round dumpling wrappers", "3 round cob loaves", and one steak reads "1 rib eye steak". Cases added to tests/shop-lines.test.cjs. Kilos still round to one decimal (1.35kg shows as 1.4kg) as on every line.
- Fixed: hand-built menus cook five too. When a film's old recipe names do not match its recipe files, planFive (app.js) takes the printed menu's two starters, main, sweet and drink that have recipes (card order first), topped up to five; the rest start unticked. Ghostbusters, Pulp Fiction, Back to the Future and Ratatouille now tick five; menus that already matched by name are unchanged.
- 5 Nov, 5am: open items 1 to 8 merged (a666914), plus Ghostbusters' cue now serves the meatball subs it cooks. Netlify plan upgraded; deployed 5:35am (app.js?v=b80c7009). Next: review 10.

## 5 Nov, morning: review 10 fixed and live (app.js?v=79a2b9f8, merge 37e94cd)

- Review 10 (docs/review-10.md) scored 7.1. All 9 fix items are done and live on Netlify. Notes are under "Fixed after the review" at the end of review-10.md.
- New guards: tests/merge-guards.test.cjs (Candy bar styles, dietDish map), tests/sweet-starters.test.cjs with scripts/check-sweet-starters.cjs (kept sweet starters each have a reason), tests/prices.test.cjs with scripts/check-prices.cjs (full scan of 795 shared cards, about 5 minutes).
- Left open:
  1. Six poster editions (E.T., Groundhog Day, Mad Max 2, Men in Black II, Pretty in Pink, Under Siege) still cook a sweet as a starter, because editions cook exactly two starters, main, sweet, drink.
  2. Stand by Me's thin three-page diner needs the diner page fill reworked.
  3. Some films lost the film-number cents (Iron Giant's "57") under the new price rule.
  4. Older notes from the menu sweep teams are in sweep/*/NOTES (bar tab notes vanish, takeaway has no drinks panel, kiosk drops notes early, Holiday Inn dry wording, A Christmas Carol venue).
- Next: review 11, a fresh independent scored review, then fix rounds to 9.5.
- App Store work is planned in docs/APP-STORE-PLAN.md. Josh is setting up Apple Developer and Google Play accounts. The next question for him is how posters and stills are handled in the app (5.2.1 rights).
- Background agents sometimes stall on their commit call. Check their transcript time and run the commit yourself if it has not moved for 15 minutes.

## 5 Nov, afternoon: review 11 fixed and live

- Review 11 (docs/review-11.md) scored 8.1. All 8 fix items are done, pushed to wip/store-overhaul and deployed to Netlify (deploy 6aebd040). Notes are under "Fixed after the review" at the end of review-11.md.
- Review 10 leftovers also done: Iron Giant style "Plate No." on diner specials; the six poster editions cook a savoury second starter (Under Siege's cake bites no longer fit on the galley card, the birthday cake stays).
- New checks: tests/dry-plan.test.cjs (dry cards never buy grog, kids word pass), scripts/check-store-taps.cjs (phone sign taps, needs a browser).
- Josh decided (5 Nov): hand-built menus keep their year-coded prices (Moonstruck 19.87, Saturday Night Fever 2.01) as Easter eggs. Reviewers should not mark these off.
- Next: review 12 to confirm 9.5.
- Pushing from a Claude session works again.

## 5 Nov, midday: review 12 scored 8.4 (start here next)
Review 12 (docs/review-12.md, shots review-12-01 to 33) scored 8.4, up from 8.1. Target is 9.5. Work its fix list in order:
1. Save PDF matches the screen on gritty and scrappy films (about 24 films on airline, bistro, hotel, saloon and banquet; Die Hard 2 is worst). Same html2canvas limits as the canteen fix: find the blend, mask or blurred shadow layers and patch them in the app.js export copy loop.
2. Night diners print their backdrop blurred and dark (7 films, including The Birds and Shaft).
3. Kids' mode catches hand-built drink names (The Out-of-Towners' Manhattan, Shanghai Noon's rye highball). Extend KDRY and add cases to tests/dry-plan.test.cjs.
4. Shopping lines read as real words ("banana leave", "dried chilly", "chipotle in adobos", "4 1/3 tbsp mustard"). Fix the singular/plural and fraction rounding in shopLines, add cases to tests/shop-lines.test.cjs.
5. Prep sheet page 1 fits on A4 (The Sound of Music, Idiocracy, Knocked Up lose the showtime cue).
6. Cards keep their own words ("TALKIES SOO", Lady and the Tramp "table.", The Santa Clause dangling comma, "French 75" wrap, Batman Begins logo).
7. No "00" numbers and no film-number prices on shared layouts ("REWARD $00", Finding Nemo 42.00).
8. Small items, plus two US spellings fix 8 missed (see the review).
After the fixes: run all tests, redeploy to Netlify, add a "Fixed after the review" note to review-12.md, then run review 13.

## 5 Nov, late afternoon: review 12 fixed and live (deploy 6aebfea5)

- All 8 review 12 fix items done, pushed to wip/store-overhaul and live on Netlify. Notes under "Fixed after the review" at the end of review-12.md.
- Save PDF now bakes what html2canvas cannot draw (soft inset shadows, vignettes, filtered photos, outer rings, outlines, straight stripes, SVG textures) into pictures in the export copy in renderCanvas. Do not undo this by hiding layers again.
- New checks: scripts/check-pdf-tone.cjs (screen against PDF, `--per N`, MNS_NET=1 and MNS_LIBDIR for local html2canvas), scripts/check-kids-cards.cjs, scripts/check-prep-a4.cjs (`--guests 9`). shop-lines.test.cjs sweeps every film at 2, 4 and 9 guests.
- Logo plates on banquet, candy bar and takeaway share window.__fmtLogo2 (versioned): the old __fmtLogo global was defined by whichever layout loaded first.
- Josh asked (5 Nov) for the locked-in film at the top as a reminder. Built: a slim strip (#feature, renderFeature in app.js) at the very top of every view with poster, title, cook night, showtime, countdown, Menu and Prep sheet. Also suggested, not built yet: any showtime instead of 5pm to 9pm, and a calendar entry with a start-cooking reminder.
- Left open: the long phone Candy bar page, small swipe-view type on hand-built cards.
- Next: review 13, a fresh independent scored review, target 9.5.

## 5 Nov, evening: review 13 scored 8.6, fixed and live (deploy 6aec33c6)

- Review 13 (docs/review-13.md, shots review-13-01 to 29) scored 8.6, up from 8.4. All 7 fix items done, pushed to wip/store-overhaul and live on Netlify. Notes under "Fixed after the review" at the end of review-13.md.
- Save PDF: every blurred inset shadow is baked to a picture; a multiply grain drops only its own layers (home, tavern, lab printed wrong because of this); tagged vignettes are baked, not hidden; conic gradients (checker borders) are drawn as tiles; filtered images keep transparency (logos with a drop shadow printed on a black plate); non-A4 menus fill their bands from the touching edges. check-pdf-tone limits are now 6 levels either way. Do not loosen them.
- Vegetarian Make ahead notes rewritten in data/recipes2 (55 dishes). Run node scripts/build-data.cjs after any recipe edit. New test: tests/veg-ahead.test.cjs.
- formats-core.js is generated from formats.js by build-formats (run by build-data). Edit formats.js, never formats-core.js.
- Phone tabs fit (fmtTabsFit in formats.js). New check: scripts/check-phone-fit.cjs (loads web fonts, needs the network).
- Wait wording: planMin is the length only, planWhen adds ", start the day before".
- Josh chose commas for spaced-hyphen titles: display title changed at load in app.js, ids unchanged.
- Left open: desktop strip repeats the "This week's film" panel; Skyfall's repeated kit note; long phone Candy bar page; small swipe-view type on hand-built cards. Suggested earlier and not built: any showtime instead of 5pm to 9pm, a calendar entry with a start-cooking reminder.
- Next: review 14, a fresh independent scored review, target 9.5.

## 5 Nov, night: review 14 scored 8.6, fixed and live (deploy 6aec5cec)

- Review 14 (docs/review-14.md, shots review-14-01 to 27) scored 8.6, same as review 13: every review 13 fix held, and a new set of faults turned up that the tone check cannot see because it measures brightness, not missing words. All 7 fix items done, pushed to wip/store-overhaul and live on Netlify. Notes under "Fixed after the review" at the end of review-14.md.
- Josh's rule (only house lines drop) is now enforced in code: libUnclip never hides a dish name, and the eight layouts with their own fit pass drop notes one at a time from the bottom, not all at once. Do not go back to hiding every note in a box.
- Save PDF: filled inline-blocks holding text print as tables, clip-text prints as solid text, masked photos are drawn by pdfMaskDraw and faded by pdfMaskApply. The page frame colour reads only the outermost 0.6 per cent of the page.
- Vegetarian on hand-built phone menus: dietPhone runs the film's diet.text list sentence by sentence. A phone line with meat left in it needs a pair added to data/diet/<slug>.json (whole sentence, as the phone shows it), then node scripts/build-data.cjs.
- Kids' mode now covers the Director's cut list (planHTML wraps planHTML0 in kidsDryDom).
- New check: scripts/check-print-text.cjs (about half an hour for all 900). check-kids-cards.cjs reads the planner too.
- Left open: tavern's screen still cuts some notes with "..." where the PDF shows them in full; hidden notes on long campfire and canteen menus; Showtime cues naming the meat dish in Vegetarian mode; desktop strip repeats the "This week's film" panel; Skyfall's repeated kit note; long phone Candy bar page; small swipe-view type on hand-built cards. Suggested earlier and not built: any showtime instead of 5pm to 9pm, a calendar entry with a start-cooking reminder.
- Next: review 15, a fresh independent scored review, target 9.5. Start it in a new chat.

## 6 Nov, early: review 15 scored 8.5, fixed to 9.1 and live (deploy 6aec97b1)

- Review 15 (docs/review-15.md, shots review-15-01 to 26) scored 8.5. Nothing regressed; a census showed the hidden notes left open in review 14 were far wider: 910 lines on 243 of 423 films (every campfire, canteen, tavern and galley film, and 30 of 34 cafe films). Fixes and the after-score (9.1) are under "Fixed after the review" at the end of review-15.md. Pushed to wip/store-overhaul.
- Josh's rule (only house lines drop) now reaches dish notes. Before a note goes, the layout makes room: campfire takes photo height then runs two columns, canteen takes poster width, tavern narrows the poster plate, cafe and galley take poster height. Then window.__fmtShort / __fmtTrim (app.js) shorten a note at a natural break, and only then hide it. No layout clamps a note to "..." any more. Do not go back to clamping notes.
- Save PDF: html2canvas ignores line clamps, so renderCanvas sets any clamp that really cuts text to the words the screen shows. Galley stores the shared sheet size on each box (data-gk) so a sheet printed alone keeps it. Canteen trays keep 20px and kiosk columns 10px spare for html2canvas. edgeColour reads inside the outer 2 per cent, past thin edge rules.
- Vegetarian showtime cues go through dietCue (app.js, and fmtCue in formats.js): the thing served is named by its course. A cue whose moment needs the dish gets a hand-written pair in data/diet/<slug>.json text.veg (Splash, The Fly, Iron Man, Poltergeist, Christmas Vacation, Chinatown). Diet files use the repo's slug (apostrophes become "-": national-lampoon-s-...).
- With the locked-in strip showing, the week panel is a slim "Your movie night" bar (week-slim). Phone Candy bar combos and glass case scroll sideways. Tag place cards have a smaller number; fridge and comic intermissions use the film's tagline.
- scripts/check-print-text.cjs now also fails on a hidden dish note and on a clamp in the Save PDF copy that still cuts text. It currently fails on the 56 notes left (below); every other check passes.
- Left open: 56 hidden notes on 23 films (lab 9, saloon 8, airline 2, tiki 2, The Wog Boy, My Big Fat Greek Wedding). A lab poster trade was tried and reverted: it shortens the column beside the poster. These want shorter notes in the data or a new lab strip and saloon columns. Also open: small swipe-view type on hand-built cards; The Out-of-Towners' bitters in kids' mode. Suggested earlier and not built: any showtime instead of 5pm to 9pm, a calendar entry with a start-cooking reminder.
- Checks take long on this 2-core machine: check-print-text about 55 minutes with other jobs running, prep-a4 20 minutes. Background jobs stop at two hours, so run prep-a4 on its own.
- Next: clear the 56 hidden notes, then review 16, a fresh independent scored review, target 9.5. Start it in a new chat.

## 6 Nov, morning: hidden notes down to 29 on 12 films, live (deploy 6aece027)

- Saloon: a heavy menu takes height from the poster (cutS in saloon.js), all 12 saloon films clear. Lab: a section can move from the column beside the poster (data-side) to the strip under it (data-foot) when that hides fewer notes. About 80 long notes shortened in the data across films.json, dish-notes.json, recipes and diet files.
- check-print-text fails only on 29 hidden notes on 12 films: lab (The Martian, Mad Max 2, Furiosa, Jurassic World Dominion, Men in Black II, Harry Potter and the Deathly Hallows: Part 2), Airplane! and Captain America: Civil War (airline), The Jungle Book (tiki), The Wog Boy (cafe), Hook, Weekend at Bernie's. Airplane! varies between 3 and 8 from run to run with machine load. Every other test and check passes on this build.
- Lab needs a new layout: the strip under the poster is about 150px tall and the column beside it narrow. Shrinking the poster was tried twice and made it worse. Do not try that again.
- Next: a lab layout with more menu room, the airline Airplane! card, then review 16 in a new chat.


## 6 Nov, late morning: no hidden notes on any of the 900, any showtime, Add to calendar (deploy 6aed0160)

- check-print-text passes on all 900: no dish name or note hidden. Every test and check passes (list at the end of review-16.md).
- Lab (menu-formats/lab.js): new strip under the poster. The menu runs from the column beside the poster into the strip dish by dish, not section by section; a split section repeats its head in the strip with "continued". Every split is tried after the fonts load, and the one that hides fewest notes, then shortens fewest, then keeps the biggest type, stays. The strip is 16px deeper (slimmer footer). If a film is still short, the generic stamp and then the "Plate A" tab give way (data-spare). The poster is untouched. Do not shrink it.
- Airline (menu-formats/airline.js): has its own fitter, window.__fmtAir. It used to share window.__fmtBHA with bistro and hotel, so whichever layout loaded first ran for all three; that, and passes that never undid a hidden note, is why Airplane! varied from run to run. Every pass now starts from the built page. On the meal page the still gives up height (16px steps, to 55 per cent) before a meal note is shortened or hidden; the ticket and stripes move with it.
- Tiki (menu-formats/tiki.js): on the back, the island map gives up height (16px steps, up to 150px off the main isle) before a kitchen note goes.
- Cafe (menu-formats/cafe.js): window.__fmtCafeBal2 tries every split of the sections across the two columns once fonts are in (first section always top left) and keeps the one with no clamped dish name, fewest hidden notes, fewest shortened, biggest type. The fitter now clears its name clamp (--dl) on every pass; it used to stick.
- Data trimmed: Mad Max 2 (several notes, and the vegetarian and alcohol-free versions to match), Weekend at Bernie's mai tai (and its alcohol-free version), Civil War's house drink is now "Apfelschorle", Mad Max 2's house cordial note "Pappagallo's fair ration".
- Any showtime: weekTime takes any HH:MM on a quarter hour, 7pm default. SHOWTIMES is all 96; showOpts groups them (Early hours, Morning, Afternoon, Evening, Night). Pickers on the lock-in card (lockAsk, #lockTime: a new plan whose time has already gone tonight moves to next week) and the "Your movie night" bar, which now keeps its pickers once a film is open. Changing the time redraws the strip and the Prep sheet.
- Add to calendar (app.js, "calendar reminder" block after listText, outside the week section on purpose: tests/week.test.cjs still forbids start-cooking wording in the countdown). Buttons #featCal (strip) and #weekCal (bar). calPlan: start cooking = showtime less the longest picked dish (dishTimes active, plus any wait under 10 hours), down to a 5-minute mark; no timed dish means an hour before. A wait of 10 hours or more gets a day-before reminder at 6pm, earlier if the wait needs it, moved to 6pm the evening before if it would land before 8am. calICS: one VEVENT, UTC times, menu link in the notes and URL, two VALARMs relative to the start (start cooking first, because Outlook keeps one). The panel after the download lists the times and gives Google links that add the night and each reminder as separate events (Google drops VALARMs from imported files and its Android app cannot open .ics). The Prep sheet of the locked-in film shows "Showtime" and "start cooking" chips from the same calPlan.
- New test: tests/calendar.test.cjs (Brisbane, New York, UTC, across the US clock change). week.test.cjs covers any showtime.
- Not tested on real devices: the .ics was checked with the Python icalendar parser and in Chrome; opening it in Apple Calendar, Outlook and Google on a phone and a desktop wants a quick try by hand.
- Pushed to wip/store-overhaul. The session's access check said pushes would be refused, but the push went through.
- All tests and checks pass on this build: 18 node tests, dialogs, check-browser, check-store-taps, check-sweet-starters, check-cut-words, check-kids-cards (343), check-prices, check-pdf-tone (sample and --per 2), check-phone-fit (900), check-print-text (900) and check-prep-a4 (900 Prep sheets, 1,708 A4 pages; also on locked-in films at 9 guests, with the showtime chips).
- Review 16 (docs/review-16.md, shots review-16-01 to 28) scored 8.9 by an independent reviewer. Its fix list: Prep sheet misses the showtime chips right after lock-in until a refresh; the "Your movie night" bar falls apart once showtime has passed; the start-cooking reminder counts waits under 10 hours as cooking, so 64 films start before noon at 7pm (Chef 6:25am); long make-aheads read "The day before" and "168 hr" (Psycho); Mad Max 2 still hides its house cordial note with photos loaded (check-print-text blocks photos, so it misses it); A Bug's Life and Walk Hard print differently from the screen; the calendar panel should tell a phone what to tap; small items.
- Next: work down review 16's fix list in a new chat, then review 17. Consider letting check-print-text load photos (with a fix for its stadium title false alarms).

## 6 Nov, afternoon: review 16 fixed and live (deploy 6aed572e)

- All 8 review 16 fix items done, pushed to wip/store-overhaul and live on Netlify. Notes under "Fixed after the review" at the end of review-16.md.
- Start-cooking rule (Josh, 6 Nov: waits under 10 hours should not push the start time): calNight in app.js works out what is left to do on the night after a dish's last long wait (2 hours or more, or a step that says overnight). Only that sets "start cooking". A long-wait dish is a "Make ahead today" reminder (latest time that fits, after 8am) or goes the night before at 6pm (overnight in the recipe, 10 hours or more, or a start before 8am). Days for 48 hours or more, and the right day in words (calAhead). The .ics can now carry three alarms: start cooking first (Outlook keeps one), make ahead today, prep ahead. At 7pm only Old School (8 hr brisket) and Carlito's Way (5 hr pernil) start before 1pm. tests/calendar.test.cjs covers it.
- "Your movie night" bar after showtime: the line sits under the buttons with a "Same film next week" button.
- check-print-text now loads the TMDB photos and waits for them (MNS_PHOTOS=0 to skip), and skips stadium's title in type while the logo shows. Passes on all 900 with photos (about 80 minutes on this machine).
- Lab: the film's logo shrinks to 60 per cent as the last give-way (data-squash), never hidden. The poster is untouched.
- Kiosk columns keep 24px spare for html2canvas. edgeColour skips a striped pair of sides (Walk Hard).
- Calendar panel words by device (calHow): iPhone, Android, computer. Still not tried on real phones: worth a quick test by hand.
- Phone strip is 112px (no kicker, thumbnail poster, buttons on one row; wraps under 360px).
- Kids' mode: sweet vermouth and bitters becomes "cherry syrup and orange"; bitters alone "orange zest"; "lemon, lime and bitters" left alone.
- All tests and checks pass on this build: 17 node tests, dialogs, check-browser, check-store-taps, check-sweet-starters, check-cut-words, check-kids-cards (343), check-prices (795), check-pdf-tone (sample and --per 2), check-phone-fit (900), check-print-text (900, with photos) and check-prep-a4 (900, 1,708 pages).
- Left open: small swipe-view type on hand-built cards; a vegetarian card still prints a dish with no vegetarian version (by design).
- Review 17 (docs/review-17.md, shots review-17-01 to 22) scored 9.0 by an independent reviewer, up from 8.9. Every review 16 fix held. Its fix list: Ghost Dog's section heads print as empty bars; The Big Lebowski's cue and third house rule cut off; prep-ahead times already in the past offered with no warning (Psycho locked in today); Add to calendar after showtime still downloads the past night; Prep sheet "longest" and the calendar's lead disagree; make-ahead and start-cooking alarms 15 to 30 minutes apart; The Heat prints charcoal and canteen trays print square corners; small items.
- Next: work down review 17's fix list, then review 18. Start in a new chat.

## 6 Nov, night: review 17 fixed, layouts stop clashing, review 18

- All 8 review 17 fix items done. Notes under "Fixed after the review" at the end of review-17.md.
- Calendar (app.js): calPlan(show,dishes,now) takes the time the plan is made. A make-ahead that no longer fits is "Too late" with the first week it fits (plan.late, calLate), no alarm, no Google link, and a "Move to <date>" button in the panel; one still in time reads "Start now" (.now on before/early) and gets no alarm; plan.startNow when start cooking has gone. A make-ahead within 45 minutes of start cooking folds into it (plan.first). calLead is the one "longest on the night" sum for the Prep sheet chip and the calendar. After showtime the buttons read "Add next week to calendar" (calLabel, refreshed by tickShowtime) and pressing it moves the night on a week first. showToday: "This morning" / "This afternoon" / "Tonight". prepNight gives the Prep sheet the same dish list as the calendar.
- Josh, 6 Nov: cook 5 on every film. planTrim (app.js) takes five from a menu whose cooked list names six or seven. 0 of 900 tick more than five.
- Josh, 6 Nov: no dashed ticket box on tiki maps. A fourth photo island uses the first still not already on the map, tagged with the prop title (Return of the Jedi: the Star Destroyer over Endor). A film with under 3 stills (Running Scared) keeps a plain cream card and drops the empty right island. More stills for those films need the TMDB key.
- Save PDF (renderCanvas): filled inline-flex boxes print like inline-blocks; a grain blended onto a plain paper is baked on a canvas (pdfBlendBake); a hard inset edge with an offset is baked (canteen trays round); one outer ring on a box in the flow becomes a border with a negative margin; a strike-through over 1.5px prints as a bar.
- Layouts no longer reset each other's type. window.__fmtFit (banquet, candy bar, takeaway) only takes bare [data-fit=""] boxes; M.fitAll (home, invite, precinct) only numeric data-fit inside a lib-home, lib-invite or lib-precinct card. Before, opening one of those films and then a placemat or lab film cut that menu's last lines (Jingle All the Way, The Incredibles, Oppenheimer). fitLines takes its base size again when a layout's own fit changed the type. placemat's fit waits for layout and reruns as pictures arrive.
- check-print-text now also fails on text that runs more than 4px below its .fx-panel or is cut by a box that hides its overflow (allowing for a tight line's empty ascent), and re-measures after 2 seconds so a settling fit pass is not reported. It catches cues, side panels, tickets and footers, not only dish names and notes. Run it over all 900 in one go: the clash faults only show in a long run.
- Also fixed from that sweep: Big Lebowski sheet, Friday's market footer, Phar Lap (stadium course gaps come out of the room left; a lone still fills the map instead of a black poster tile), prom tickets (closing line only when it fits, prop lines step to 14px), banquet boxes may shrink to 14px past their own floor, club venue names take two lines on the poster-first page with the note moved down.
- Left open: the drop shadow under canteen trays is not on paper; Running Scared and Phar Lap have one or two stills only; small swipe-view type on hand-built cards.
- All checks pass on the deployed build (980f2c4): 17 node tests, dialogs, check-browser 16/16, store taps, sweet starters, cut words, kids cards (343), prices (795), PDF tone with photos, phone fit (900), check-print-text (900, with the new cut-text rule), check-prep-a4 (900, 1,734 pages).
- Review 18 (docs/review-18.md, shots review-18-01 to 27) scored 9.2 by an independent reviewer, up from 9.0. Every review 17 fix and the new items held. Its fix list: club "On stage tonight" tag missing on paper (all 34 club films); tiki woven band under the poster prints as a flat dark bar (all 17 tiki films); Money Train caption runs onto the footer; a too-late dish is still ticked, cooked and shopped (Psycho's pickled onions, Rocky IV, Tombstone, Midsommar); small items (Scream, Role Models, Mean Streets paper details, Nightmare 3 badge, "meringues takes longest", capital after "with", US "armor" and "theater", "1h 0m", Tombstone eggs "to chill", two next-week buttons after showtime).
- Next: work down review 18's fix list in a new chat, then review 19.

## 7 Nov, early: review 18 fixed, paper checks that catch what review 18 caught

- All 5 review 18 fix items done. Notes under "Fixed after the review" at the end of review-18.md.
- Save PDF (renderCanvas): text on a masked photo stays over the baked picture (club tag); stripe stops with a bare 0 parse; inset shadows bake on any box size and stripes and small dot tiles (pdfDots, px or % stops) on boxes 120px or less; outlines on boxes in the flow print as a frame inside the box; an inset ring frame sits on its own box (the copy is not in the page when that runs, so its computed position reads empty); tinted radial glows bake.
- descRoom (app.js, end of fitLines): a box that hides its overflow and cuts a letter's tail, a tall accent or a script swash gets just that room, taken back with a negative margin. Nothing else moves. A box hiding a whole line is left alone. Diner heads and kickers and the bistro board also got room in their own files.
- Too late (app.js planLate): a picked make-ahead that cannot be done before the locked-in showtime is off the plan, method and shopping, listed under "Too late to make, buy ready-made", greyed in the planner with a "Move to <date>" button. The pick is kept, so moving the night brings it back. calPlan does not count its time on the night. calDishes (calendar) still sees every pick.
- Wording: "Longest on the night: <dish>, <time>"; calMid lowers a dish's capital after "with" unless the first word is a name (needs dish-names.json loaded, it rebuilds its word list until then); countdown "1 hr 30 min"; armour, theatre; Tombstone eggs to pickle. After showtime the bar hides its calendar button and keeps "Same film next week".
- Money Train (formats.js): photo 118px, caption clear of the footer.
- check-print-text new rules: text missing from the Save PDF copy, text running into other text (display type 24px and up measured at 0.7), blurred inset shadow or straight stripes left for html2canvas, outline left, small radial tile left, export frame on the wrong box. The clip rule now checks a text box's own overflow and measures real ink with canvas measureText (1.5px limit; sideways both advance and ink must spill). Every review 18 paper fault fails on the old build (980f2c4). Run it over all 900 in one go.
- Tools used this session, not in the repo: html2canvas 1.4.1 and jsPDF 2.5.1 saved locally for MNS_LIBDIR; playwright from `npm root -g`.
- All checks pass on the deployed build (deploy 6aee0522, app.js?v=ceb0ad88): 18 node tests (dialogs included), check-browser, store taps, sweet starters, cut words, kids cards (343), prices (795), PDF tone with photos (sample and --per 2), phone fit (900), check-print-text (900 in one run, with the new rules), check-prep-a4 (900, 1,734 pages).
- Left open: the soft drop shadow under canteen trays and under Scream's stamp is not on paper; Running Scared and Phar Lap have one or two stills (need the TMDB key); small swipe-view type on hand-built cards; the .ics still wants a try on real phones.
- Review 19 (docs/review-19.md, shots review-19-01 to 18) scored 9.25 by an independent reviewer, up from 9.2. Every review 18 fix held; descRoom showed no side effects. Its fix list: hotel door hangers and airline ticket notches print solid (the mask rule only redraws cut-out shapes with no text, all 31 hotel films); Coming to America's navy frame prints red; the too-late planner row squeezes to three lines at 390 wide; planner guest buttons and dish rows are 36px, not 44; small items ("Deviled" on nine films, Home Alone 2's apple drink, Beetlejuice's note on the House Rule bar, Rocky IV's vodka mule reminder after a move, The Godfather's "Rigatoni, Sunday gravy" lead line, drop shadows on precinct and motel photos).
- Next: work down review 19's fix list in a new chat, then review 20.

## 7 Nov, morning: review 19 fixed, live (deploy 6aee5226, app.js?v=e5194505)

- All 5 review 19 fix items done, plus 5 more faults the full sweep found. Notes under "Fixed after the review" at the end of review-19.md. Pushed to wip/store-overhaul.
- Save PDF (renderCanvas):
  - Masked boxes holding words (hotel door hanger, airline/bistro/hotel ticket) are baked by pdfMaskBox: pdfMaskAlpha draws the mask's radial and linear layers (size, position, repeat) as an alpha picture, the box's fill and empty texture layers go under it, the words stay in the page. A drop-shadow on a wrapper round just that shape goes into the picture.
  - html2canvas loses every outer box shadow at print scale (canvas shadow offsets are not scaled) and skips drop-shadow filters. pdfLiftBake (runs last, after pdfBlendBake) draws each outer shadow as a picture behind its box, turned with it. Drop-shadow on a plain box or a clip-path shape becomes the same; on lettering, a text shadow. Do not go back to dropping shadows. The shape is drawn in place and cut out (Chrome skips the shadow of a shape drawn off the canvas).
  - A grain mask (url) on lettering is dropped in the copy: the words print plain.
  - A hand-built landscape card whose outer corners are rounded (8px or more) keeps the screen surround in the print copy (Coming to America, Pulp Fiction, Chef print on navy).
- fitLines: a nowrap dish name in a flex row that runs past its edge steps down, never under 65% (Pulp Fiction prices).
- Planner: dish rows wrap (time under the name when it does not fit), too-late tag on its own line on a phone, guest buttons, dish rows and diet toggles 44px.
- Calendar: make-aheads due on different days keep their own reminders (calPlan before and before2: alarms, Google links, panel rows, Prep sheet chips). calLong puts the time in brackets when the dish name has its own comma.
- Kids' word pass: hot, warm or mulled cider is "spiced apple juice", apple or pear cider "sparkling apple/pear juice".
- Data: devilled everywhere. Beetlejuice cheese note one word shorter. Small nudges on Midnight Cowboy (ticket), Three Men and a Baby (sign nail) and Money Train (drink block gap).
- New checks. tests/spelling.test.cjs. check-print-text now also fails on: a mask left on a box with text, an outer shadow or drop-shadow filter left for html2canvas, a rounded hand-built card printing on a surround that is not the screen's, a price past its column, and a later filled box covering part of a line's ink (turned shape, round corners and parent clip allowed for; 3px limit). Every one fails on the old build (e176cf8) and passes now.
- Checks on this build: 20 node tests (dialogs included), check-browser, store taps, sweet starters, cut words, kids cards (343), prices (795), PDF tone with photos (sample and --per 2), phone fit (900), check-print-text (900 in one run, all new rules), check-prep-a4 (900, 1,734 pages).
- Tools used this session, not in the repo: html2canvas 1.4.1 and jsPDF 2.5.1 in /home/claude/libs for MNS_LIBDIR; playwright from `npm root -g`.
- Left open: Running Scared and Phar Lap have one or two stills (need the TMDB key); small swipe-view type on hand-built cards; the .ics still wants a try on real phones.

## 7 Nov, late morning: review 20 (9.2), its regressions fixed, fact and vibe audit started

- Review 20 (docs/review-20.md, shots review-20-01 to 18) scored 9.2: the review 19 fixes held, but the new shadow baking printed spread shadows as black rings and laid some shadow pictures in the wrong place. Fixed (563ccd1): each shadow layer is filled in its own colour, blurred and offset (canvas filter), corners are elliptical per corner (pdfRadii gives [rx, ry]), and a shadow is only laid against a positioned parent (a static parent is made relative, a turned one always). New check-print-text rule: "shadow picture laid against an unpositioned box" (fails on the review 20 build).
- Ratatouille: Colette's crème brûlée added to the Gusteau's card ("Le dessert", left column) and to data/recipes2; it cooks soup, mushroom and cheese, ratatouille, crème brûlée and Ego's spritz (Josh's call). Two starter notes shortened to fit.
- Kids' mode: place names kept (KKEEP: Big Whiskey, "X's Beer Garden"), "alcohol-free lager battered" reads "crisp battered", Bloody Mary becomes Virgin Mary.
- Dumb and Dumber: the hot peppers go in Mental's burger, not Sea Bass's (cue, dish note, method tip, house line).
- pdfStripesBox draws diagonal repeating stripes for Save PDF (Elf, A Christmas Story); check-print-text now flags any repeating stripes left. Not yet looked at on paper.
- Not deployed yet: commits after a134410 need a full check-print-text run (all 900, one go), then deploy and review 21. Still open from review 20: canteen meal voucher paper prints square (Chicken Run, Matilda); Time Bandits' frame rule.
- TMDB key saved at /home/claude/.tmdb_key (this machine only, never commit).

## 7 Nov, audit

Josh asked for a fact audit (is every line true to the film, are quotes real) and a vibe audit (is the menu cool, does it fit the world, use the iconic moments, look right) of all 900 menus. Everything is in docs/AUDIT.md (rules, sources, file format), docs/audit-agent-prompt.md (the brief for each audit agent), scripts/audit-extract.cjs (audit/cards and audit/shots), scripts/audit-queue.cjs (next films, quote-heavy first), scripts/audit-report.cjs (docs/audit-report.md, with the file each wrong line lives in).
- Pilot (5 films) found made-up quotes on Dumb and Dumber, The Godfather (Clemenza) and Get Shorty, and a wrong Goodfellas caption. Rules tightened after it.
- Runs in waves of about 100 films, 5 agents of 20 on Sonnet, results saved per film so any chat can resume: `node scripts/audit-queue.cjs 100`, split into 5, give each agent docs/audit-agent-prompt.md and its slugs. Wave 1 started 7 Nov.
- Fact fixes are corrections and can go in directly. Vibe rework (new dishes, lines or look) is a design change: Josh approves it first.
- Josh's plan limit is unknown to Claude: send a short report after each wave so he can pause.

- 7 Nov midday: check-print-text passed on all 900 at 8d1afdf (with the Ferris and note changes) and that build is live (deploy 6aee857b). Ferris Bueller: bistro layout takes party, meal and time from film-flavour (party 3, lunch, 1:00 pm). Josh: where a layout's habit clashes with the film, the film wins.
- Audit status: 261 films have results (waves 1 to 3). Wave 3 hit the shared search limit; 31 memory-only results were deleted and go back in the queue. Next: `node scripts/audit-queue.cjs 60`, 3 agents of 20, in a new turn each time. Then apply notes (scripts/audit-apply-notes.cjs), fix open wrong lines (report section "Wrong lines"), full check-print-text, deploy.
- Layout issues the audit raised for Josh's call (vibe): Return of the Jedi, Wakanda Forever, Avatar and Enchanted on tiki; Wayne's World on prom; Spider-Verse, Rogue One, School of Rock and Infinity War in canteen; Crouching Tiger on tearoom; Finding Dory and Aquaman on the beach kiosk; Pocahontas has a stranded "Mess Hall Mains" heading; Pinocchio, Dead Man's Chest, Doctor Strange and No Way Home posters sit in black bars.
- 7 Nov afternoon: Josh says GitHub has lifted the flag on his account. Hosting (Netlify, GitHub Pages or both, and merging to main) is to be talked through with him before changing anything.

## 7 Nov, 4:30pm: where the next chat starts

- Live: 6bde9d5 (deploy 6aeec424, app.js?v=b969cb17). check-print-text passed on all 900 at 960d05e apart from Annie's hotel note (2px), fixed in the hotel layout and re-checked on all 31 hotel films.
- After the deploy: audit wave 7 notes applied (not live). Before the next deploy, run the wave 7 fixer (open "Wrong lines" in docs/audit-report.md), then check-print-text on all 900 in one go, then deploy from the trimmed copy.
- Audit: 501 of 900 films have results. Next waves: `node scripts/audit-queue.cjs 60`, 3 Sonnet agents of 20 per turn with docs/audit-agent-prompt.md, then `node scripts/audit-apply-notes.cjs`, a fixer agent on open wrong lines (the fixer brief is the same each time: smallest change, film wins over the layout's habit, rename dishes everywhere, mark done), build-data, tests.
- Layout fixes made from audit finds today: campfire holds a heading with its first dish; hotel front desk note has room at its foot; bistro (party, meal, time), prom (classOf), saloon (currency) take per-film settings from film-flavour; scotch guard in campfire, saloon and tiki; zero-width spaces stripped in dryText.
- Checkers sometimes get it wrong (The Matrix noodles, Miracle on 34th Street's Thanksgiving): fixers check suspect calls against Wikipedia and reverse them.
- Some wave 7 checkers passed signed notes framed as written ("Left on the counter") even when the words are invented. That follows the rule; Josh may want it stricter.
- Waiting on Josh: 250 or so flat menus and the films on the wrong layout (list above), review 21, hosting (Netlify or GitHub Pages).

## 7 Nov, evening: audit finished (all 900)

- Wave 7's 25 wrong lines fixed (Fight Club's car park beer reversed: the checker was wrong). check-print-text passed on all 900 at 31ef90b, deployed (deploy 6aeee555).
- Waves 8 to 14 ran in this chat: 60 films a wave, 3 Sonnet agents of 20 (13 for the last 39), then audit-apply-notes, then one Sonnet fixer per wave with the usual brief. All 900 films now have results.
- Report: 716 wrong lines fixed, 3 open, 990 unsure, 411 flat, average vibe 3.55.
- Open for Josh: Ladies in Black prints decimal prices in 1959 Sydney (tearoom builds prices by era, no per-film currency); Mad Max 2's badge says GYRO CAPTAIN over a still of Max (lab layout); Trading Places' crest reads 18 74 but the Heritage Club is 207 years old (1776). The year is baked into crest-6b76d3.webp; a quick redraw came out broken and was reverted, so it needs a proper art edit.
- Reversed checker calls worth knowing: Taken's pony (stays), True Romance's purple Cadillac (stays), Waitress's "I Hate My Husband pie" (real).
- New optional per-film settings in data/film-flavour.json, each read by one layout and used only where set: precinct `dept` (Mad Max), stadium `score` (Next Goal Wins), diner `caption` (Shaft) and `lastSeenAt` (The Birds), truck `drinksHeading` (Rent). app.js KFIX guards kids mode turning "Martinis' new house" into "Mocktail' new house".
- Unapplied fix_notes on unsure lines (fixer judged the current notes fine): Pelham One Two Three, Working Girl, Sleepless in Seattle, The Adjustment Bureau, The Secret of My Success, After Hours, Die Hard, Ghost Dog. Hand-built menus have no film-flavour entry, so the notes script skips them.
- Layout and look issues the checkers raised (vibe, Josh's call): posters in black bars (Gladiator II, Great Mouse Detective, Rise of the Guardians, Sword in the Stone, Muppet Treasure Island), Rocky V header cut off, Phar Lap and Nativity on the wrong layout, Selena's '97 date stamp on a 1995 still.
- Waiting on Josh: the 411 flat menus and the layout list above, review 21, hosting (Netlify or GitHub Pages).

## 7 Nov, 10pm: the three open wrong lines fixed

- Ladies in Black: tearoom takes a per-film `coin: "lsd"` in film-flavour and prints shillings and pence (2/6, 7/9). Only this film uses it.
- Mad Max 2: the lab badge prints the note's name under Max's still, so the note is now Max's own (kind note: he takes the Dinki Di and drives the tanker out).
- Trading Places: crest redrawn as 17 76 (crest-6cdcfe.webp), reusing the original 1 and 7 glyphs with a matching 6. Checked on cream and on the rendered card.
- Audit report: 0 wrong lines open, 990 unsure, 411 flat.

- Live: 911f5f3 (deploy 6aef17bc). Branch pushed.

## 7 Nov, 10:30pm: Josh's decisions 

1. Hosting: decide later. Keep deploying to Netlify from the trimmed copy; don't merge to main yet.
2. Flat menus (411): rework all, Josh approves. Apply the checkers' "ideas" and "missing" moments in batches (vibe rework is approved, no per-film sign-off needed). Every new line still follows the fact rules: real quotes only in quote marks, no song lyrics, smallest layout-safe length. Re-score after.
3. Wrong layouts: move them, Claude's pick. Return of the Jedi, Wakanda Forever, Avatar, Enchanted (tiki); Wayne's World, Nativity (prom); Spider-Verse, Rogue One, School of Rock, Infinity War (canteen); Crouching Tiger (tearoom); Finding Dory, Aquaman (beach kiosk); Phar Lap (stadium). Pick the best-fitting layout for each.
4. Signed notes: keep the current rule (in-voice notes true to the plot are fine; quotes must be real).
5. Unsure lines: chase all 990. Settle each as ok or wrong with a source, fix the wrong ones.
6. Look bugs to fix alongside (no call needed): posters in black bars (Gladiator II, Great Mouse Detective, Rise of the Guardians, Sword in the Stone, Muppet Treasure Island, Pinocchio, Dead Man's Chest, Doctor Strange, No Way Home), Rocky V header cut off, Pocahontas stranded "Mess Hall Mains" heading, Selena's '97 date stamp on a 1995 still.
7. Review 21: after all the rework is done.
Then full check-print-text (all 900, one go), tests, deploy, status updates to Josh as it goes.

## 8 Nov, 1:30am: decisions 1, 3, 4, 5, 6 done (start here in the next chat)

Done and pushed (not deployed yet; live is still 911f5f3):
- Look bugs (6): tavern posters keep their shape as the plate narrows (no black bars, 9 films); Rocky V sign shortened; home stamps a story year within 5 years (Selena '95); Pocahontas heading already held with its dishes.
- Layout moves (3), Claude's picks: Return of the Jedi and Wakanda Forever to banquet; Rogue One and Infinity War to galley; Avatar to campfire; Enchanted to invite; Wayne's World to diner; Nativity! to canteen; Spider-Verse to newspaper; School of Rock to club; Crouching Tiger to tavern (coin "taels"); Finding Dory to placemat; Aquaman to home; Phar Lap to pub (est. 1870).
- New per-film settings in film-flavour: campfire `labels` (s, m, w, d, t, n, b, call: headings for non-camp worlds); airline `flight` (Con Air "Jailbird"); diner `est` (Wreck-It Ralph 1983); bistro `time` may be words (Batman "parade night"); pub est year comes from a period story year.
- Airplane!: Dr Rumack's note is his real line, "I am serious. And don't call me Shirley." (Josh, 7 Nov 11pm).
- Unsure chase (5): all 990 settled with sources. Report: 0 wrong open, 0 unsure. Briefs: docs/unsure-agent-prompt.md.

Tools added (use them, they save hours):
- scripts/card-ops.cjs: `apply audit/ops/*.json` applies text ops across a film's whole data (films.json, flavour, house, dish names and notes, recipes, recipes2, diet, its formats.js spec and template). Each op is marked done; matches lower-case stored notes. `find "Film (Year)" "text"` shows where a line lives.
- scripts/edition-sync.cjs: copies applied ops into the poster editions in movie-menus.js. Run after card-ops apply; editions hold their own copy of the text and recipes (tests/era-menus checks recipe names match).
- scripts/audit-src.cjs: `plot`, `quotes`, `script`, `grep "Film (Year)" words` from Wikipedia, Wikiquote and springfieldspringfield transcripts through the proxy, no WebSearch needed. Never caches rate-limit pages (fixed 8 Nov; 600 bad cached pages were cleared).
- /tmp is wiped between machines: the apply loop is `node scripts/card-ops.cjs apply audit/ops/*.json && node scripts/edition-sync.cjs && node scripts/audit-apply-notes.cjs && node scripts/build-data.cjs`.

Lesson from the chase: agents cut real visual scenes when a search came back empty (Gremlins stair lift, Palm Springs pizza float, Practical Magic midnight margaritas dance, all put back). An empty search is not evidence.

Josh, 7 Nov 11pm: "I don't want movies to miss iconic lines or scenes." So every film (all 900) gets an iconic check, not only the 411 flat ones.

Next, in order:
1. Iconic check and rework (decision 2 plus the iconic rule): docs/rework-agent-prompt.md. Batches: 410 flat films in lists of 8 (full rework), 490 others in lists of 15 (iconic check only). Make the lists with the snippet in this section's commit or regenerate: flat = vibe.flat true. Agents write audit/rework-ops/<slug>.json; apply with card-ops apply audit/rework-ops/*.json, then edition-sync, build-data, tests.
2. Re-extract cards and shots for changed films (audit-extract FORCE=1) and re-score vibe (a light agent pass reading the new shots).
3. Review 21, then check-print-text on all 900 in one go, all tests, deploy from the trimmed copy (see top of this file).

## 8 Nov, morning: rework running (start here in the next chat)

- Batch lists in audit/rework-lists (F01 to F52 flat, 8 each; I01 to I33 iconic only, 15 each). A film is done when its result file's vibe block has `rework`. Find what's left: films without `vibe.rework`, then run their batches with docs/rework-agent-prompt.md (Sonnet, 8 agents at a time worked fine; agents must never pkill).
- Layout clashes and checks the agents raised: audit/rework-clashes.md. Fix in one code round after the rework (stadium baseball words on non-sport films, tiki on non-island films, galley on Captain Marvel, tavern on Doctor Strange, etc.). Alice in Wonderland's "unbirthday" house line is a song lyric: change it.
- Josh, 8 Nov: Grandma's Boy keeps "My grandma drank all my pot." Questions to Josh as pop-ups, one at a time.
- GitHub pushes work again from Claude sessions (8 Nov).
- Dry run of all ops so far: 0 missed.
- 8 Nov, 10:20am: 537 of 900 done (F01 to F24, I01 to I23). Left: F25 to F52 and I24 to I33 (38 batches). Dry run of all 466 ops files: 1504 ops, 0 missed. Agent prompt used: brief plus "Reply in under 150 words", "never pkill", "don't invent jokes about scenes that don't exist". Append each batch's clash notes to audit/rework-clashes.md, commit and push after each round.

## 8 Nov, 12:30pm: rework, clashes and re-score done (start here in the next chat)

Done and pushed (not deployed; live is still 911f5f3):
- Rework finished: all 900 films (410 full rework, 490 iconic check), 2,691 ops applied from audit/rework-ops, editions synced (edition-sync now reads audit/rework-ops too).
- Clash list: per-film layout word swaps, film-flavour "words" {"Old":"New"} applied by libWords() in app.js (text only, any case, capitals kept), on about 50 films. Free Willy beach:false. Lyric house lines fixed (Alice, Hobbit 1, Rocky Horror). Analyze This is The Waldorf. libStops() stops doubled full stops after quotes.
- Re-score of the 410 reworked menus (docs/rescore-agent-prompt.md): average 3.26 to 3.48, 207 at 3.5 or better, 203 still under. Old scores kept in vibe.before.
- Cards and shots re-extracted for all 900 on 8 Nov.

Josh's calls waiting (ask as pop-ups, one at a time):
1. Layouts that never print dish notes or the cue (truck, chalkboard, lab, some canteen, stadium, banquet faces). Most of the remaining flat scores come from this: the rework is in slots those layouts drop. Options: let those layouts print a short note line, or move the worst films to a layout that does.
2. Night of the Living Dead prints a colour poster on a black and white film.
3. Josh bought the domain "reeldinner" (TLD not confirmed) and thinks Reel Dinner will be the main name. No rename done. Point the domain at Netlify when he confirms.

Left to do, in order:
1. check-print-text on all 900 was running in chunks of 50 (/tmp/run-cpt.sh, log /tmp/cpt2.log; /tmp may be wiped). Chunks 00 to 04 passed apart from After Hours, fixed by reverting "Terminal Bar burger" to "Last Stop burger". Rerun from chunk 05 (films sorted by id, 50 a chunk) or all of it.
2. Review 21 was started and stopped to save usage (Josh, 12:20pm: keep usage back for the deploy). Not written. Run it later.
3. Deploy from the trimmed copy (top of this file).
Small items the re-score noted: Crocodile Dundee II prints snags, barra and pavlova twice (older fault); Hitch Keep This tag cut ("effort is"); Goonies Sloth note cut; Mickey Blue Eyes lot note cut; Silver Linings signature clipped; Top Gun doubled logo; Wall Street, Wish, Clerks III, Despicable Me 2 empty gaps; Great Mouse Detective, Proposal, Sword in the Stone posters as white blocks.

## 8 Nov, 1:25pm: deployed to Netlify

- Live on Netlify from 0741870 (deploy 6aefeab7). main now holds everything (wip/store-overhaul merged, same commit).
- GitHub Pages: account still can't run Actions or Pages builds (no runs start, even by hand, after Actions were set to "Allow all"). Josh to ask GitHub Support. Pages source is set to "GitHub Actions" with .github/workflows/pages.yml (publishes site files only); once Actions work, a push to main publishes.
- .netlify/state.json is not in git: recreate it in /tmp/deploy with the site id before running the connector command.

## 8 Nov, 1:50pm: domain

- reeldinner.com bought at VentraIP (auto-renew was off: remind Josh). Added in Netlify as primary domain, www as alias, external DNS.
- VentraIP DNS Hosting: A reeldinner.com 75.2.60.5, CNAME www movie-night-spinner.netlify.app, parking A records (103.42.108.46) deleted, NS left alone. Waiting on caches (about an hour) and then Netlify's automatic HTTPS. If it hasn't turned green: Netlify Domain management, Verify DNS configuration, Provision certificate.
- No rename to Reel Dinner done in the app yet; that's a brand change for Josh to lock first.

## 8 Nov, 2:10pm: Josh's three calls, rename, note lines

Josh's calls (8 Nov, 2pm): 1. layouts that dropped notes or the cue get them back; 2. Night of the Living Dead prints its photos in black and white; 3. rename to Reel Dinner, his badge logo (red marquee over a plate) used everywhere.
- reeldinner.com: DNS right, HTTPS live (checked 2:08pm), www redirects to the bare domain. Auto-renew at VentraIP was off: remind Josh.
- Rename: title, share tags, manifest, ICS PRODID, sw comment, canonical and og:url now https://reeldinner.com/. Icons, favicon (assets/app/favicon-48.png), share.jpg and assets/app/reel-dinner-logo*.webp all from Josh's badge. Badge sits in the top bar on desktop (.brand-badge, left, mirrors the mute button) and over the hero's top left on phones (.palace-badge, 820px and under).
- Hero sign: MOVIE NIGHT bulbs repainted as REEL DINNER on palace*.webp by scripts/reel-dinner-sign.py (works from the old palace.webp in git history: `git show 5c57e33:assets/hero/palace.webp > /tmp/palace-orig.webp`). Letter box matches the old lettering's perspective (Josh asked for it straightened, 1:58pm). The .blade overlay letters now read REEL DINNER too.
- NOTLD: flavour mono:true; libPhotoPass step 6 greys every photo on the card when flavour.mono is set (the Save PDF copy bakes CSS filters in already). Add mono:true to any other black and white film that should print the same way.
- Note lines: truck got one-line-note tiers before the no-note tiers, and a "Showtime:" cue line along the foot of the board. Lab: cue above the side column (outside data-side, which its fit pass rebuilds), the stamp gives way first. Banquet: cue under the courses on the back. Canteen and stadium already print notes and cue; chalkboard is truck's chalk board era.
- check-print-text: all 900 done (chunks 05 to 17 on 8 Nov afternoon, then every truck, lab and banquet film again after the note-line changes). Fixed on the way: Mickey Blue Eyes "La Trattoria" heading (92px, was 150px and ran under the Lesson one panel), Spider-Man 2 "&amp;middot;" in its header, banquet cue moved to the front under the toasts (the back was too full on Santa Clause 2 and Violent Night), lab cue is data-spare 4 so it gives way before a dish note (Mad Max 2).
- Pulp Fiction (Josh liked a Grok redraw of it, 2:32pm): its five lines are in (Bloody as hell, No bourbon on the $5 star, "The next best thing to a time machine", Ed Sullivan as host, the Holland and Paris fries line) and its Jack Rabbit Slim's sign, cut from Josh's Grok image, is assets/era/slims/slims-sign.webp (spec.sign and spec.motto on the slims format). Josh's view: AI images are fine as a source of copy and art, the menus stay HTML.
- Pushes from this session are refused (the Claude GitHub App has no access to the repo). Commits are local until access is fixed or Josh pushes.

## 8 Nov, 2:55pm: deployed (start here in the next chat)

- Live on reeldinner.com from 35316aa (deploy 6aefff03), HTTPS on, app.js?v=ab343b23.
- Next: Review 21 (not started; skipped this chat to keep usage down). Then the small items under "8 Nov, 12:30pm" (Crocodile Dundee II doubles, Hitch tag, Goonies note and so on).
- GitHub Pages still waiting on GitHub Support. When it works, the workflow publishes on a push to main; point reeldinner.com there only if Josh wants to leave Netlify.

## 8 Nov, 6pm: E.T. (Josh checked it on his iPhone)

- iPhone fix: Safari drew CSS-filtered photos inside the scaled card as a blurry zoomed corner (E.T.'s back still). libPhotoPass step 7: on iPhone and iPad, every filtered .fx-face photo is baked into a plain picture at 2x (pdfFiltered, the Save PDF baker) and the filter comes off. Affects every menu with tinted photos, not just E.T. Not yet tried on a real phone: ask Josh to recheck E.T. page 2.
- E.T. front: flavour stillStrip:true. Badges are now three film stills (stills 4 to 6) with the badge lines as captions, the pillow note sits in the right column, signed with the top line of the E.T. title logo. Josh wants all 56 campfire menus done the same way later, each placed a little differently so they don't all look alike. Kept to E.T. for now to save usage.
- Still open from the E.T. check: 121 of 124 editions print their older plain notes over the reworked film notes (522 notes). Josh hasn't picked the fix yet; "film notes win" was the recommendation.

## 11 Nov, 10:40am: caught up from live, doubled dishes, App Store plan (start here in the next chat)

- GitHub pushes work from Claude sessions again (11 Nov). main and app/ios-wrapper both sit at the commit that is live on reeldinner.com.
- Three commits from 9 to 11 Nov (privacy page, delete my online card, sync fix, request a movie form) never reached GitHub. Their app files were pulled back from the live site. Any change they made to scripts, tests or docs is lost. If a script looks out of step with app.js, that is why.
- Never copy index.html or privacy.html down from the live site again without cleaning them: Netlify strips data-netlify and netlify-honeypot from the form and injects a /.netlify/scripts/hud script tag. The source form tag must read `<form id="reqForm" name="movie-request" method="POST" action="/" data-netlify="true" netlify-honeypot="bot-field">`.
- Commit email: use jlaw8787@users.noreply.github.com (the session blocks commands that carry Josh's own address).
- Old edition notes: done and live. Every edition dish whose name matches a card dish prints the card's note.
- Doubled dishes on shared layouts: done and live (audit/dedupe-ops, 10 films, 14 dishes). Cause: fullMenu() adds every card dish whose name is not in the edition's five, so a card dish with a plainer name printed beside the cooked one. Fix: the card dish took the edition's name and note. Crocodile Dundee II's pavlova went the other way ("I am home pavlova"). edition-sync skips names under 8 characters, which is how "Pavlova" was missed.
- Next job (Josh picked it): the last five, all hand-built menus in formats.js: The Warriors (4 dishes), Ghostbusters (5), The Godfather (4), When Harry Met Sally (1), After Hours (1). Their specs map an edition dish ("k") to a printed name ("n"), so check what each menu prints and what the Prep sheet cooks before renaming anything. Ghostbusters looks worst: the card says slime dip, devilled eggs, meatball sub, s'mores and Ectoplasm slushie while the edition cooks green dip, wings, sesame chicken, a brownie pan and a citrus slush. List them with the snippet idea in audit/dedupe-ops (compare edition menu names against films.json S, M, W, K). Airplane!'s airline peanuts is a real extra dish, leave it.
- After that, Josh's open menu jobs: known glitches (Hitch tag, Goonies note, Mickey Blue Eyes note, Silver Linings signature, Top Gun doubled logo, empty gaps on Wall Street, Wish, Clerks III, Despicable Me 2, white poster blocks on Great Mouse Detective, Proposal, Sword in the Stone), the E.T. stills treatment for the other 55 campfire menus, Review 21.
- Ask Josh to check on his iPhone: Crocodile Dundee II shows snags, barra and pavlova once each, and one test movie request goes through.
- App Store: see docs/APP-STORE-PLAN.md, updated 11 Nov. Josh is holding off paying Apple until the first TestFlight build is close.

## 11 Nov, 11:30am: the last five mismatched menus fixed (start here in the next chat)

- Done with scripts/dedupe-handbuilt.cjs (one-off, safe to run twice), then build-data. Rule: the printed menu and the Prep sheet are the truth. Same food under two names takes the film's own name. A cooked dish the film's list never had is added to the front of its course. Nothing removed. Printed text on all five is unchanged.
- After Hours: edition and spec key "Terminal Bar burger" now "Last Stop burger".
- When Harry Met Sally: edition now holds what the check prints (fried pickles, chef salad, pastrami, apple pie, egg cream). The chef salad sits in the edition's starter slot because editions must be 2 starters, 1 main (poster-menus test); the menu still treats it as a main.
- The Godfather: recipes renamed to "Connie's wedding antipasto" and "Clemenza's cannoli" (edition, recipes2, spec key). Golden arancini and Blood orange Italian soda added to films.json.
- The Warriors: pretzel bites, street-cart corn, ice-cream sandwiches and cherry cola added to films.json.
- Ghostbusters: edition rebuilt as the five the Prep sheet cooks (slime dip, devilled eggs, meatball sub, s'mores, slushie) from recipes2. poster-menus test now expects "7 eggs".
- Left on purpose (Josh, 11 Nov: deploy as is): card dishes those menus never print. Warriors: crinkle fries, clam strips, knishes, steak heroes, toffee apples, chocolate malted. Godfather: orange and fennel salad, calamari, veal scaloppine, Chianti sangria. Harry Met Sally: potato knish. Cutting them is a separate job if Josh asks.
- Live on reeldinner.com from 21a3d30 (deploy 6af3bd3a), pushed to main. Not yet checked on a real phone.
- Next: Josh's open menu jobs listed under "11 Nov, 10:40am".

## 11 Nov: unprinted card dishes cut from three hand-built menus (branch fix21-dishes, not deployed)

- Josh asked for the card dishes left on purpose above to go. Cut from data/films.json, then build-data. Warriors: Coney Island crinkle fries, Boardwalk clam strips, Hot potato knishes, Late-night chopped steak heroes, Fairy floss and toffee apples, Chocolate malted. Godfather: Sicilian orange and fennel salad, Fried calamari, Straw-bottle Chianti sangria with oranges. Harry Met Sally: Potato knish.
- Kept: Louis' veal scaloppine. The Godfather's printed front prints it ("The Veal", Veal scaloppine 1.72, and "the veal" in the family dinner), so it was never an unprinted dish. It is still not on the phone menu, Prep sheet or picker, which read the formats.js groups. Josh to say if he wants it cooked.
- The phone menu, Director's cut picker, Prep sheet and shopping list never showed these dishes (they read formats.js groups and recipes2). What changes is dish-names.json and dish-notes.json, so the Candy bar search and seasonal shelves no longer find these films by the cut dishes.
- No recipes, recipes2, diet or edition entries named the cut dishes. audit/cards for the three films now list the current card dishes. poster-briefs.json and the sweep patches still name them; both are closed records the page never reads.
- Printed PDFs pixel identical before and after; phone menu and Prep sheet text identical.

## 11 Nov, noon: known menu glitches fixed (start here in the next chat)

Live on reeldinner.com from ab66182 (deploy 6af3cc50, app.js?v=8b7eb073), pushed to main (Josh, 11 Nov 11:51am: deploy). Before and after shots went to Josh in chat. Not yet checked on a real phone.
- Hitch: the Keep This tag read as cut off but was printing in full. Line is now "Results not guaranteed. Effort is." (film-flavour).
- The Goonies: Sloth's note printed `Sloth: "Ruth, Ruth`. Cause was in app.js, not the film: __fmtShort cut inside the quote and __fmtTrim kept the cut even though it freed no line. Now __fmtShort never cuts inside a quote, and __fmtTrim puts the full note back when a cut does not make the note shorter on the page. Applies to every layout that uses __fmtTrim.
- Mickey Blue Eyes: the Lot 1 sticker sat on the lot note. Note is 126px wide (was 140), sticker moved 8px right (formats.js template).
- Silver Linings Playbook: the last letter of the signature was clipped. Cafe signatures have 12px of room on the right now (all cafe menus).
- Top Gun: logo printed twice (on the poster and on the panel right under it). New per-film flavour `logoPanel:false` for bartab: the panel under a poster reads "Now showing, year". Only Top Gun has it. The other 32 bartab menus are unchanged.
- Wall Street: empty column beside the poster. New per-film flavour `sideStill` for bistro (a TMDB still path, or true for the third still): a still sits under the logo. Only Wall Street has it. The same column is empty on the other 27 bistro menus; Josh has not said whether to roll it out.
- Wish, Clerks III, Despicable Me 2 (cafe, all cafe menus with a poster): the venue name box no longer holds two lines of height for a one-line name; the side column shares its spare height between its blocks; a board column that ends short spreads the spare between its dishes (--xg, 12px a gap at most, set after the fit and the column balance).
- Posters: The Great Mouse Detective and The Proposal changed in tmdb-posters.js. Every official Proposal poster is on white, so that one is a closer crop, not a coloured one. The Sword in the Stone already printed a full colour poster, nothing changed.
- No TMDB key on this machine. Other posters for a film can be read from www.themoviedb.org/movie/<id>/images/posters through the proxy.
- Tests pass. Checked with sweep-shot on the 12 films.
- All 900 scanned before and after for shortened or hidden notes: 23 films changed, none hides a note. 21 print more of their notes in full (Toy Story, Toy Story 3, Mean Girls, Flubber, Con Air, Zoolander, Total Recall and others). Watchmen and Spy shorten different notes than before.
- Next, in order: the E.T. stills treatment for the other 55 campfire menus (see "8 Nov, 6pm"; The Proposal is one of them), then Review 21. Open question for Josh: put a still in the empty bistro column on the other 27 bistro menus, as on Wall Street?

## 11 Nov, 1:40pm: E.T. still strip on all 56 campfire menus (start here in the next chat)

Live on reeldinner.com from f4f4e23 (deploy 6af3e9bc, Josh, 11 Nov: deploy now), pushed to main. Not yet checked on a real phone.
- Every campfire menu now has E.T.'s front: three film stills with the badge lines as captions, the pillow note beside the poster, signed with the film's logo. E.T. itself prints pixel for pixel the same.
- Four strip styles so they don't all look alike (menu-formats/campfire.js stillStrip()): row (E.T.'s), stagger (taped photos, paper tag captions), film (dark film strip with sprocket holes), album (instant photos, caption written in the white margin). About 14 films each.
- data/film-flavour.json stillStrip is true (E.T.) or {v, s, flip, sig}: v the style, s the three still numbers (never still 1, it prints on the back), flip swaps the pillow note and the Now showing ticket, sig "full" signs with the whole logo and "name" with the handwritten name. Set by scripts/campfire-strips.cjs, which now leaves films already set alone.
- Hand picks: sig "name" for Encino Man, Tropic Thunder, The Parent Trap, Role Models, Jumanji: Welcome to the Jungle, Wet Hot American Summer (their logos print as a black block). sig "full" for Brother Bear, The Empire Strikes Back, Night of the Living Dead, Sleeping Beauty, Honey, I Shrunk the Kids (the top line crop cut them). Peter Pan stills 2, 4, 7 (still 6 is a washed out frame).
- Beneath Hill 60 and Seabiscuit have only 3 stills, so they get a two photo strip. The Lighthorsemen uses stills 0, 2, 3.
- Tests pass, check-print-text passes on all 56, all 56 fronts looked over in shots.
- Eerie tone strip heading ("Stay with the group for", written for the old badge list) replaced per film in film-flavour labels.b (Josh, 11 Nov): The Jungle Book "Learned from the pack", Star Wars: The Last Jedi "Lessons on Ahch-To", Friday the 13th "Last seen at Crystal Lake". Avatar already had its own. Live from 32e9f4f (deploy 6af3eaba).
- Next: Review 21. 

## 11 Nov, 2:40pm: side still and one liner on all 28 bistro menus (start here in the next chat)

Live on reeldinner.com from 7ea6747 (deploy 6af3ef19, Josh, 11 Nov: deploy now). Not yet checked on a real phone.
- Josh, 11 Nov: every bistro menu gets a still in the empty column under the logo (as Wall Street had) plus a short line under it. New per-film flavour sideLine (menu-formats/bistro.js, printed under the still, italic, two lines at most). sideStill now holds a hand-picked TMDB path on all 28: scene or place stills, never still 1 (the menu prints it elsewhere).
- Lines are Claude's, not film quotes, and none repeat the From the house note. Kids mode runs them through dry().
- The Princess and the Frog's still prints black and white because the menu is 1920s; that is the era look, not a fault.
- Tests pass, check-print-text passes on all 28, all 28 looked over in shots.
- Next: Review 21.

## 11 Nov, 4pm: Review 21 written (start here in the next chat)

- docs/review-21.md, scored 9.1 (review 20 was 9.2). Screenshots review-21-01.png to 18. Tested at 7cb7451.
- Review 20's shadow, stripe and kids' items are fixed. Still open from it: canteen voucher, Time Bandits' frame rule, and Ratatouille's stray shadow (now a white bar at the bottom, also on Ghostbusters and When Harry Met Sally).
- New: After Hours' TERMINAL BAR logo wraps behind "BAR AND GRILL" (since 7e8598f3); the request button breaks Galaxy Video's phone tool row and covers two aisle signs (check-store-taps fails, since 919fd90f); campfire captions often don't match their stills; campfire page 1 takes its A4 margin from the strip photos; Ferris and Hitch side lines get the film wrong; Luca and Kingsman side lines repeat a dish note.
- check-browser fails kids' mode on Bugsy's "scotch fillet" (false positive).
- Next: Josh picks from the review 21 fix list.

## 11 Nov, 5:50pm: iPhone photo hotfix live
- Live on reeldinner.com from hotfix-iphone 0a84e903 (7cb7451 plus the iosBakeFilters change only; deploy 6af41d1b, app.js?v=2e8495c0). The rest of today's work is on main, not live.
- iPhone Safari drew cropped stills (Logan's strip and hero) as blurry zoomed corners. Every cropped photo on a card is now baked to its frame on iPhone, the CORS copy is fetched fresh (?cors=1), and if baking fails the filter comes off. Josh checked on his iPhone, 11 Nov 5:49pm: photos sharp now.
- 6:45pm: second hotfix live (deploy 6af42932, from hotfix-iphone). Real cause of the zoomed photos found in WebKit (Playwright webkit, iPhone 15 profile, spin path on Role Models): the shared __fmtLift.trim in airline, cafe, bistro, campfire and motel sampled photos before Safari had decoded them, read the blank sample as black bars and blew the photo up to its middle. Trim now waits for a decoded picture and never crops over half; the iPhone bake waits for the trim and frees its canvases. __fmtLift is now v:3.

## 11 Nov, 7pm: end of the Review 21 chat (start here in the next chat)

Live on reeldinner.com: deploy 6af42932 from branch hotfix-iphone (7cb7451 plus the two iPhone photo fixes only). Josh checked on his iPhone: photos fine now.

### Open fault Josh just saw (fix first)
- E.T. campfire front on iPhone: the signature under "Left on your pillow" prints as a solid black box (the top line of the E.T. title logo). Likely cause, not yet proved: pdfFiltered's no-canvas-filter path (older iPhone Safari) darkens by filling the whole rectangle with black for brightness(<1), so the logo's see-through parts go black. Fix: draw those fills with globalCompositeOperation "source-atop" (same for the saturation wash), then check in Playwright WebKit with the iPhone 15 profile and on Josh's phone. Other films signed with the logo (sig "full") likely have it too.

### On main, reviewed and passed, not live
Review 21 fixes 2, 3, 5, 8 and the Nativity swipe view and drink note; support page and store listing (docs/STORE-LISTING.md); privacy page fixes; docs/ARTWORK-RIGHTS.md (fact-checked); unprinted card dishes cut (Warriors, Godfather, Harry Met Sally); canteen still under a narrowed poster (not yet reviewed); the iPhone photo fixes.
### On main, redone after review, re-review was lost in a session restart
Fix 1 request line on desktop, Ferris line "Lunch, then the Cubs, then the art.", TERMINAL BAR word gap, check-browser reload settle. Re-review these before deploying.

### Branches with finished work waiting for review (not merged)
- fix21-voucher 81270ad5: canteen voucher turns with its card on paper (pdfTurnLike). Author checked 6 canteen and 10 other films.
- fix21-captions cc044511: all 56 campfire captions match their stills. Side effects: about 17 snack combo names change, about 25 old lines dropped.
- fix21-offline 9954bbf5: offline mode (every film, layout and dish list saved after first visit, plain frame for unsaved photos, calm offline notes).

### Branches stopped part way by the restart (WIP commits, not reviewed)
- fix21-posters: 124 original type posters replacing the AI posters that copy title logos, plus removing the McDowell's CinemaBlend frame.
- fix21-fonts: Google Fonts and the cdnjs PDF libraries moved to local files (assets/fonts about 23 MB so far).
- fix21-app: Capacitor app groundwork and app mode with no studio artwork.
- fix21-marquee: front page marquee rebuilt from the original Commons photo (bulbs, slat joins, wording in the rows).
- fix21-checks 275bd561: three unrun checks (phone fit, PDF tone, Prep A4) with harness tweaks; findings not written up.
- The 900-film print sweep produced no findings file before it stopped.

### Machine notes
- Chrome here sends local http through the proxy unless launched with '--proxy-server=https=127.0.0.1:<port>' (no bypass works). Use that flag in every harness.
- Never run more than two browser jobs at once. Twelve parallel helpers overloaded the machine and the session restarted, killing all of them.
- Playwright WebKit with devices['iPhone 15'] reproduces iPhone Safari faults; it found the photo trim bug.
- Deploy: the trimmed copy (git archive, then remove audit docs sweep wip tests scripts .github .netlify, and now android ios package.json package-lock.json capacitor.config.json) via the Netlify MCP deploy command run inside that copy. Get a fresh proxy token each time.

### Josh's wishes queued
1. Instagram Reel: smooth video of a spin landing on Jurassic Park (1993), menu, lock in, marquee showing the film. No sound (he adds music in Instagram). Use the virtual-time frame capture in /home/claude/ig/rec3.cjs approach (Emulation.setVirtualTimePolicy, 30 fps), not Playwright recordVideo, which stutters. Rig the spin with window.spinPool=()=>[FILMS.find(x=>x.id==="Jurassic Park (1993)")].
2. A 3D video of the printed menu lifting off the page, turning 360 degrees and showing its folds.

## 11 Nov, 9pm: Review 22 chat, everything merged on main (start here in the next chat)

Not live yet: live is still deploy 6af42932 (hotfix-iphone). Main holds all of the below. GitHub push was refused from this session (Claude GitHub App not linked to the repo), so check origin/main is up to date before starting; if not, the work only exists if it was pushed later.

### Merged on main, each reviewed by a separate reviewer
- iPhone signature black box (E.T. and every campfire film signed with a logo): pdfFiltered's no-canvas-filter path darkened the whole rectangle. Darkening now draws source-atop, the saturation wash is cut back to the picture's outline. Proved in Playwright WebKit (iPhone 15 profile, no canvas filters there): all 50 logo-signed films bake as lettering only. Harness: /home/claude/harness/sig.cjs (gone with the session; easy to rebuild).
- Round 2 fixes re-reviewed and passed: request line on desktop, Ferris line, TERMINAL BAR, check-browser reload (3 clean runs).
- fix21-voucher: canteen voucher turns with its card on paper; also fixed Man of Steel, A Bronx Tale, Monsters University.
- fix21-captions plus four review rounds: all 56 captions match their stills; the 5 repeats, 4 near-repeats and about 20 repeats carried from main cleared; dropped lines restored to the back where they do not repeat (some do not fit and are dropped by the back's fit); film combo names back (Gallipoli "The race against a horse", Empire "The asteroid field chase", Wet Hot "The white water rafting trip" are new).
- fix21-offline plus follow-ups: storage-full safety, 600 photo cap enforced on start and activate (TMDB photos trimmed first), export libraries warmed so Save PDF works offline on first use, sync goes up when back online. First visit downloads about 5 MB and about 1000 requests in the background.
- fin-posters: 124 original type posters (scripts/make-type-posters.cjs) replace the AI posters; McDowell's CinemaBlend frame replaced by a drawn sign; ARTWORK-RIGHTS.md has a dated note.
- fin-marquee: palace hero rebuilt from the Commons photo; title 90px, colon split preferred.

### Still open
- ARTWORK_ROLLOUT.md lines 8 and 25 still ask for recognisable film typography; contradicts the posters change.
- Two faint marks in palace.webp, darkest right column near the bottom rail (barely visible on desktop).
- Branches not touched this session: fix21-fonts, fix21-app, fix21-checks, the 900-film print sweep.
- Next job (Josh, 11 Nov): dish notes sweep. About 240 notes across the 900 say where a dish is from instead of what is in it, often echoing the dish name (Con Air jerky "Lerner Airfield in the desert", cheeseburger "the stop at the abandoned airfield"). Rewrite the weak ones to describe the food, keep the ones that work, with a separate reviewer.
- Josh's queued wishes (Instagram Reel, 3D menu video) unchanged.
- Tests at ce1978d0: all 19 tests, check-browser (16), check-store-taps, check-print-text on all 900 (six chunks of 150), WebKit iPhone signature check: all pass.

## 12 Nov, 8:45am: Review 23 chat, everything merged on main (start here in the next chat)

Live: deploy 6af4fc29 (main df81c41a), 12 Nov 9am, files checked against the live site. GitHub push is still refused from these sessions (Claude GitHub App not linked), so origin/main on GitHub is behind: push main from a session that can.

### Merged on main, each reviewed by a separate reviewer
- Campfire signatures (Josh's iPhone: E.T. lettering clipped at the bottom): stillStrip.sh is a per-film crop height. E.T. sh 60, Evil Dead II sh 58, IT and The Last Jedi sign with the full logo. scripts/sig-crops.py checks every logo-signed strip film. WebKit iPhone check: all 50 bake as lettering, none opaque.
- Dish notes sweep: 1504 notes that said where a dish was from now describe the food from its recipe, most with a short film nod (Josh's call), 3 kept. Three review rounds. Same wording copied into the 249 matching poster-edition dishes in movie-menus.js. Full log with old and new text: audit/dish-notes-sweep-2026-11-12.json.
- ARTWORK_ROLLOUT.md lines 8 and 25 match the type posters (no recognisable film typography or imitated logos). Still stale, not touched: line 35 "All generated artwork is original film-inspired artwork".
- palace.webp: the two faint marks cleaned (scripts/palace-marks.py, one-off).
- Hero sign (Josh's iPhone, 8:26am): bulb rail carried across the gap between the crest and the right scroll, REEL DINNER letters redrawn as separate bulbs (scripts/palace-sign-fix.py, works on the current palace.webp). The earlier marquee commit e7f0a5bc was marked WIP, not reviewed.

### Tests on main (before the hero sign merge, which only changed the three hero images)
All 19 tests, check-browser (3 clean runs), check-store-taps, check-print-text on all 900 (six chunks of 150; one flake on The Avengers "We deliver" footer when two chunks ran at once, passed 3 of 3 alone and on the chunk rerun), sig-crops, WebKit signature check: all pass.
- Josh, 12 Nov 10:11am: the Instagram Reel (spin landing on Jurassic Park) and the 3D menu video were made in separate chats and are complete. Drop both from the queued wishes.
- GitHub: the Claude GitHub App permissions were accepted 12 Nov 10:10am (all repositories); pushes from these sessions work. GitHub Pages still isn't building (last run 25 Oct); the site is on Netlify, so this only matters if Josh leaves Netlify.

### Next (Josh, 12 Nov): the old branches, in this order
1. fix21-checks (4 commits, harness tweaks for check-phone-fit, check-pdf-tone, check-prep-a4): separate reviewer, merge, then run the three checks on all 900 and report findings.
2. fix21-fonts (WIP, never reviewed, 955 files, about 23 MB of local fonts plus local PDF libraries): report the first-visit download cost and options (for example only the fonts each menu uses) before finishing it.
3. fix21-app (WIP, never reviewed, Capacitor app groundwork and app mode): ask Josh before starting.

## 12 Nov, ten new shared layouts (branch wip/new-formats, not live)

- Josh asked for more menu layouts. Ten new files in menu-formats/: foodcourt (mall tray liner), bowling (score sheet), clubhouse (golf scorecard), reception (wedding table), skilodge (lodge menu and lift ticket), arcade (prize counter, prices in tickets), drivein (carhop tray card), deli (letter board, take a number, stacking chart from the first main's shopping list), dimsum (yum cha tick sheet), hospital (patient meal order card). All 1344x960, one face, four looks by era, poster whole as the hero, real images only.
- Built from /tmp sources by a small assembler (shared helpers from truck.js plus a kit: film(), fit(), course(), prices()). The files in menu-formats/ are self-contained; edit them directly from here on.
- Pilot films moved onto them in data/film-format.json, side branch only, for proofs: Mallrats, Fast Times, Jingle All the Way (foodcourt); Kingpin, Dazed and Confused (bowling); Caddyshack, Happy Gilmore (clubhouse); Four Weddings, The Wedding Singer, Wedding Crashers (reception); Hot Tub Time Machine, Better Off Dead (skilodge); Wreck-It Ralph, Snatch (arcade); Grease, Ghostbusters: Afterlife (drivein); Rumble in the Bronx (deli); Rush Hour, Men in Black 3 (dimsum); Halloween II, A Nightmare on Elm Street 3 (hospital).
- Kingpin, Dazed and Rumble in the Bronx are layout tests only: their flavour venues (Ishmael's Barn, The Emporium, Uncle Bill's Supermarket) do not match bowling or deli. Before going live, each film moved onto a new layout needs its venue and sign checked against the film (fact audit rules).
- Checks: check-print-text passes on all 21 pilots at their own era and with every pilot forced to 1950s, 1970s and modern; all tests pass; check-browser passes. KIT_SIGN in app.js has the ten new ids. fetch-fonts run (all 448 specs local).
- Waiting on Josh: approve the looks, then pick which films move to each layout.
- 12 Nov afternoon, Josh's swap calls via pop-ups: moved Goldfinger to clubhouse (venue Royal St. Marks Golf Club), Better Off Dead to skilodge (K-12 Ski Lodge), Bad Santa to foodcourt (Phoenix Mall Food Court), Top End Wedding to reception (Top End Wedding Reception), Dazed and Confused to arcade (The Emporium). Kept: Grease (diner), Kung Fu Panda 2 (takeaway), Dumb and Dumber (truck), Iron Man 2 (stadium). Better Off Dead, Grease and Rumble in the Bronx were taken back off their pilot layouts first.
- Tracking sheet: "Reel Dinner film layouts" (Claude Sheets artifact https://claude.ai/artifact/CUZSJL6Gy92dKmd2DTNxz4). Films tab: live layout, side branch layout, Recommended and Status dropdowns, venue, notes. Layouts tab counts by COUNTIF. Keep it in step with data/film-format.json.
- Next job (Josh picked it): check all 810 shared-layout films against all 40 layouts for better fits. Only suggest a move when the film's own venue or a key scene fits the new layout; a move that needs a new venue line must stay true to the film. Bring them to Josh as pop-ups, one at a time, with a recommendation on each. Apply approved ones on wip/new-formats, print-check them, and update the sheet.

## 12 Nov, 4pm: layout fit check on all 810 shared films (branch wip/new-formats, not live)

- Checked all 810 for a better layout, only where the film's own venue or a key scene fits. 15 put to Josh by pop-up.
- Moved (Josh approved): The Naked Gun to stadium, Reservoir Dogs to diner, Jurassic World to foodcourt, Father of the Bride to reception (Banks Home Reception), My Big Fat Greek Wedding to reception (Portokalos Wedding Reception), Terminator 2 to hospital (Pescadero State Hospital), Stand by Me to campfire (Camp by the Tracks, Labor Day weekend 1959; strip film 4,5,6), Rain Man to hospital, Kingsman to pub (The Black Prince, bistro side still/line removed), Forgetting Sarah Marshall to tiki (Turtle Bay Resort Bar), Ticket to Paradise to reception (Lily and Gede's Wedding), Toy Story to arcade.
- Kept: Mamma Mia! (bistro), Muriel's Wedding (cafe).
- Toy Story (Josh: make Pizza Planet stand out and tie into the film): new per-film flavour "arcade" in arcade.js: space (starfield, ringed planet beside the venue and on the tokens), counter, redeem, sections[4], tokens, insert, shelf, still {i, title} (a real TMDB film still replaces the high score table; the drawn claw machine was tried first and Josh rejected it). Nothing copies the Pizza Planet logo or draws the aliens. SVGs are CSS background data URLs: html2canvas drops inline <svg> and <img> data URLs in the Save PDF copy.
- Hospital fix for every hospital film: the wristband printed the prop title as the patient ("PATIENT: U.S. MARSHAL", "FBI TRAINEE", "MEAL TICKET"). New flavour "patient": Rachel Solando (Shutter Island, no spoiler), Laura Weaver, Raymond Babbitt, Sarah Connor, Hannibal Lecter, Kristen Parker, Laurie Strode. Sign's trailing full stop no longer doubles before ". Meal order".
- scripts/campfire-strips.cjs reset E.T.'s hand-set strip (sh 60) to true; restored and the script now skips E.T.
- Checks: check-print-text passes on the 12 moved films and all 7 hospital films; all tests pass; fronts looked over in shots.
- Tracking sheet updated for all 12 (side branch, recommended, status, venue) and Wall-E (Own menu, Approved).

### Standing rule (Josh, 12 Nov 3:21pm), locked
Every new or custom menu gets the movie poster and real TMDB stills treatment. No drawn stand-ins for scenes or props (the SVG claw machine on Toy Story was rejected as janky and replaced by a still). Drawn decoration (stars, rules, planet glyph) is fine only as trim, never in place of a picture.

### Next chat: Wall-E custom layout (start here)
- Josh will give a TMDB API key in that chat. Use it to pull Wall-E's full backdrops/stills set (and Toy Story's, to look for a Pizza Planet frame to swap in for still 2).
- Build a one-off layout for Wall-E (currently airline, venue Axiom Food Court) built around the poster and real stills, per the rule above. Then print-check, shots, sheet row, deploy only when Josh says.

## 12 Nov, 4:10pm: Wall-E own menu and Toy Story Pizza Planet still (branch wip/new-formats, not live)

- Toy Story arcade: still 2 is now the Pizza Planet night exterior with the rocket (/dMcle4LNLkFAd8XWamn1eAKn5h2.jpg), set through data/still-pick.json (Toy Story's 8 stills with slot 2 swapped). Label "Parked out front" (was "Falling with style"). Josh asked for the exterior over the claw machine frame (/xUU287dd4KIeFlZAqI2gGIdRS9v.jpg).
- Wall-E has its own menu: fmtAxiom in formats.js (generated formats/axiom.js), spec in FMT_FILMS. Axiom Food Court, one 1344x960 face: the Axiom in deep space as the wall (still 44 of the TMDB set), poster in a white Axiom bezel, his cockroach still, the Axiom Pass card with McCrea's line, the menu panel (Today's finds, Sweet, In a cup, Grown on Earth) with the Hello, Dolly! still beside the showtime cue, and three stills down the right (Eve and Wall-E on the Axiom, the plant in the boot, Define dancing). No prices: meals come with the Axiom Pass. Nothing drawn in place of a picture.
- Wall-E taken out of data/film-format.json (no other own menu is listed there). Veg pair for the cob loaf line added to data/diet/wall-e-2008.json.
- Fonts reuse specs already shipped (Michroma, Nunito 0,400;0,700;0,800;1,400;1,700, Caveat 500), so no new font files. Running fetch-fonts without --check re-downloads and renames about 17 unrelated files because Google now serves different bytes; avoid it unless a new spec is needed.
- Checks: check-print-text passes on Wall-E and Toy Story, all tests pass, both fronts looked over in shots. Not yet checked in WebKit iPhone or on a real phone.
- Next: Josh to look over the Wall-E proof, then deploy only when he says.

## 12 Nov, 4:40pm: Toy Story review 24 fixes (branch wip/new-formats, not live)

- Independent review of Toy Story's arcade menu: 7.5 out of 10. Josh picked fixes 1 to 9 (10, prep sheet missing the knots and grilled cheese, is by design: cook 5).
- Done through card-ops (audit/ops/toy-story-1995-review-24*.json): grilled cheese and garlic knots lines describe the food; house lines (mozzarella sticks, cherry slushie) describe the food; "Space-themed pizza" renamed "Moon crater pepperoni pizza" everywhere; quote under the still is the aliens' "The claw chooses who will go and who will stay."; cue "Serve the pizza when Woody and Buzz hitch a ride on the Pizza Planet truck."; counter label "TO INFINITY AND BEYOND!" (was a second "Out of this world").
- arcade.js: flavour arcade.logoDark keeps the logo on the dark panel (the sampler read Toy Story's logo as dark and put it on light grey). A column holding one course now spreads its dishes down the board (headings stay with their dishes), so a long first course no longer leaves a gap. Checked on all four arcade films.
- Warning: scripts/edition-sync.cjs replays old audit ops and broke After Hours (burger renamed) and Oliver & Company (note repeated three times). Reverted. Only run it when the film has a poster edition, and check the movie-menus.js diff after.
- Checks: check-print-text passes on all four arcade films, all tests pass.

## 12 Nov, 5:10pm: Toy Story re-review (8.5) fixes (branch wip/new-formats, not live)

- Re-grade after the first fixes: 8.5. Josh: do all remaining.
- arcade.js: the column spread from 4:40pm is taken back out (the reviewer read it as stretched; Wreck-It Ralph and Snatch are back to before). New flavour arcade.panel {head, text, by}: a quote card at the foot of the shorter column. New arcade.noLogo drops the marquee logo panel (the poster carries the logo).
- Toy Story: panel "Pull the string", "Reach for the sky!", Woody; noLogo; full claw line "The claw is our master. The claw chooses who will go and who will stay."; house notes lose their full stops to match the other lines; "Moving day grilled cheese and tomato soup" renamed "Moving day toastie and tomato soup"; vegetarian pizza alt renamed too (card-ops replaces whole-string matches first, so "Space-themed pizza (vegetarian)" was missed the first time; check alt names after a rename).
- Checks: check-print-text passes on all four arcade films, all tests pass.
- 5:20pm: Josh asked for a Pizza Planet logo, box, rocket or truck. Not drawn (Pixar's design, and the real-stills rule), so the left column card now holds the real claw machine still (/xUU287dd4KIeFlZAqI2gGIdRS9v.jpg, label THE CLAW) instead of the Woody quote. arcade.panel.img takes a TMDB path, with h and pos; keep text off, the board clips a caption.
- 5:35pm: re-grade 9/10. Last fixes (Josh: all three): arcade.noLogo now prints the film title and year on the right of the marquee; new arcade.quote {text, by} prints a line in the cabinet above the coin slot (Toy Story: "Reach for the sky!" Woody); punch line drops "on sticks", top shelf wink is "The Claw and the aliens". Checks pass on all four arcade films, all tests pass.
## 12 Nov, afternoon: old branches done, fonts live (start here in the next chat)

Live: deploy 6af53819 (main c6c9c600), 12 Nov afternoon. Live files checked against the deploy copy (index.html differs only by Netlify's form and toolbar edits). Live phone check: Kung Fu Panda, Die Hard 2, E.T., Tombstone, Save PDF libraries load, no errors, only outside host is image.tmdb.org. GitHub push works from these sessions; main is pushed.

### Merged on main, each reviewed by a separate reviewer
- fix21-checks (two review rounds): scaled tone runs (MNS_TONE_SCALE other than 2.5) end with exit 2, not a sign-off; bad MNS_SHARD or a mistyped film fails; skipped films are listed and give exit 2; per-film and per-batch timeouts; tone check reopens a crashed page; proxy host parsed with new URL.
- fix21-checks-tdz: start-up wait (appReady) waits 60 s, reloads once, logs page errors. Same old wait still in check-browser, audit-extract, check-prices, check-print-text, check-kids-cards, check-cut-words (not changed yet).
- fix21-fonts (two review rounds): every font local in assets/fonts (scripts/fetch-fonts.cjs, 448 specs, 288 families, 905 files, about 20 MB on Netlify, visitors only download what a menu uses; first visit about 21 KB more than Google, for fonts.js). Save PDF libraries in assets/lib. No Google Fonts or cdnjs calls. CJK families (LXGW WenKai TC, Noto Serif TC) get a face holding only the characters the menus print; fetch-fonts --check fails a CJK family with Latin only. sw.js keeps fonts in mns-static and drops files no longer in assets/fonts/files.json on update. Rerun scripts/sweep-font-queries.cjs then fetch-fonts after adding a menu that picks fonts from data. Not done: LOOK arrays (unused airline and bistro looks) in the sweep's collect(); scripts/brand/*.html and make-type-posters.cjs still use Google (offline tools).

### Findings, all 900 (main a53ff40f, before fonts)
- Phone fit 900/900 pass. Prep A4 900/900 pass (1738 pages at 4 guests).
- PDF tone 885/900. 13 false alarms on hand-built cards (Goodfellas, The Untouchables, Big Night, Ratatouille, Kung Fu Panda, My Cousin Vinny, Ghostbusters, When Harry Met Sally, Big Trouble in Little China, Back to the Future, The Big Lebowski, Home Alone, Friday): the check compares the dark page round the card with white paper round the print. Card only, Home Alone is 0.2 levels; Back to the Future 7.0 (borderline). Fix the check to measure the card only.
- Real: Sixteen Candles and The Wedding Singer (invite) print about 9 levels darker and 12 to 14% flatter than the screen; the pearl paper sheen comes out greyer. Kill Bill Vol. 2 (invite) passes. Fix next.
- On the fonts branch before merge: 19 tests, check-browser, store taps, phone fit 900/900, print text 900/900 (six chunks of 150) all pass.

### fix21-app: assessed, not merged (Josh chose assess first)
App mode (?app=1) shows no film artwork and made zero TMDB requests across 7 films and the shop; website unchanged with it off. Before merging: 3 tests fail (week, poster-menus, shopping: no window or REEL stub in the test harness); REEL used unguarded at calendar, share list, Save image, share link (app.js ~2178, 2237, 3551, 3756); stamps not rebuilt (app-mode.js?v=0); app mode misses assets/hero/latedoor.webp and shopfront*.webp (poster lookalikes); YouTube trailers still play in app mode (Josh to decide); docs/APP-BUILD.md never written; Android needs POST_NOTIFICATIONS and SCHEDULE_EXACT_ALARM; service worker should be skipped in app mode. Then Android debug build (works on Linux), iPhone needs a cloud Mac with Xcode plus Apple Developer (US$99) and Play Console (US$25). Size medium; main risk Apple guideline 4.2.

### Machine notes (new)
- Run long checks from their own worktree (git worktree add --detach /tmp/wt-run <commit>), never the folder you are editing. Switching branches mid-run tested the wrong code this session.
- check-print-text on all 900 in one page gives no progress and risks memory; run six chunks of 150 by name.
- tests/dialogs.test.cjs opens a browser: count it against the two-browser limit.

### Next (suggested)
1. Fix Sixteen Candles and The Wedding Singer print tone, and make the tone check measure the card only.
2. fix21-app fixes listed above, if Josh wants to go ahead.

## 12 Nov, late afternoon: invite tone, card-only tone check, fix21-app merged (start here in the next chat)

Live: deploy 6af5443b (main 77061873), 12 Nov late afternoon, Josh said deploy. Live files match the deploy copy; live phone check (Sixteen Candles, Home Alone, Die Hard 2) no errors, only outside host image.tmdb.org. Each item below had a separate reviewer before merge.

### Merged on main
- fix21-invite-tone (19a690f): the 1980s pearl paper sheen and the gloss glare faded from white to CSS `transparent`, which html2canvas reads as clear black, so the sheen printed grey. Now fades to rgba(255,255,255,0). Sixteen Candles -10.1 to -1.5 levels, The Wedding Singer -0.2; all 28 invite films within about 2 levels. The same white-to-`transparent` pattern is in pub, prom, kiosk, home, campfire, diningcar, truck, newspaper and stadium; they pass the tone check today, left alone. The invite paper vignette (to rgba(70,50,20,a)) could use the same treatment, tiny effect.
- fix21-tone-card (c4edd74): check-pdf-tone measures the card only, cropping both images to inside the card's padding (the 26px surround on landscape .fmt cards: dark page on screen, white paper in print). fx-paper and portrait cards have no padding, so their numbers are unchanged. Still catches a real fault (old Sixteen Candles fails at -10.1). Rerun with MNS_NET=1: the 13 hand-built cards all pass (worst Friday -3.2, Goodfellas +2.0, Back to the Future +0.2), all 28 invites pass.
- fix21-app (313b401e, rebased on main): tests guarded (globalThis.REEL_APP, typeof REEL checks), stamps rebuilt, assets/app/latedoor-app.webp (shelves blurred) swapped in app mode, shopfront*.webp never copied into www/, no service worker in app mode, Android POST_NOTIFICATIONS and SCHEDULE_EXACT_ALARM, docs/APP-BUILD.md. All 19 tests, check-browser, dialogs pass. ?app=1 over 7 films and the shop: 0 TMDB requests, no poster photos; website unchanged.

### fix21-app reviewer's low items (not done)
1. Trailers may not play on iPhone (no referrer from capacitor://localhost, YouTube error 153); test on a device before Josh decides on trailers.
2. Calendar share cancelled on the phone still says "Calendar file saved"; blob URL made and never freed there.
3. Locking in a film asks for notification permission straight away (setWeek calls appRemind(true)); asking from the calendar button would be gentler.
4. After sharing a menu image natively it says "Saved. Check your Photos." even if shared to a chat.
5. SCHEDULE_EXACT_ALARM is off by default on Android 14+, so reminders are inexact there; APP-BUILD.md says "on the minute".
6. Phone reminders cover start cooking and showtime only, not day-before steps.
7. app-mode.js (about 30 KB) blocks first paint on the website; a small inline check that loads it only in app mode would remove that.
8. app-art.js loaded without ?v (only affects ?app=1 in a browser); iPhone Save PDF cancel reports "saved" even if the Documents copy failed.

### Next (suggested)
1. The low items above, then an Android debug build (needs JDK 21 and the Android SDK installed on this machine).

## 12 Nov, evening: fix21-app low items 2 to 8 merged (start here in the next chat)

Live: deploy 6af55461 (main 176899e), 12 Nov 3:50pm, Josh said deploy. Live phone check (home, Home Alone, Die Hard 2): switch present, app-mode.js not loaded, no errors, only outside host image.tmdb.org. Josh has no Android phone, so the APK is untested on a device; test on the first iPhone build. Each branch had a separate reviewer before merge. All 19 tests, check-browser and dialogs pass on merged main.

### Merged on main
- fix22-reminders (ef94249, 93a454f): the calendar share on the phone reports sent, not shared or could not be shared (the website still says "Calendar file saved"), and no blob address is made in the app. Locking in only moves reminders already allowed (saveWeek(true) in setWeek, one schedule per lock-in); until notifications are allowed it suggests Add to calendar, which asks. Phone reminders now cover make-ahead and prep-ahead steps (ids 4103 to 4105, same words as the .ics alarms). Android 12+ with Alarms and reminders off: plugin 8.3.1 opened that Settings screen on every exact schedule; app-mode.js now checks checkExactNotificationSetting first and schedules inexact (isExactNotification false), and the calendar dialog says how to turn it on. APP-BUILD.md corrected.
- fix22-boot (one commit plus 82a0b0f): index.html has a small inline `<script id="reel-boot">` switch; the website loads neither app-mode.js nor app-art.js (window.REEL undefined there, app.js already guards it). App mode (native, ?app=1, www/ build) loads app-art.js and app-mode.js, both ?v stamped. build-app.cjs puts REEL_APP_BUILD before the switch and fails if the switch is missing. Native menu image share says "Menu image shared." iPhone Save PDF cancel reports saved only if the Documents copy was written.

### Left from the reviewers (low, no action)
- When the calendar button moves a passed night to next week, reminders are scheduled twice (same ids, no doubles).
- If checkExactNotificationSetting itself throws, exact is assumed on.

### Still open
1. Trailers in app mode on iPhone (no referrer from capacitor://localhost, YouTube error 153). Josh to decide.
2. Android debug build: see below.

### Android debug build (12 Nov evening)
- Built from main 13260d0 and sent to Josh: com.reeldinner.app, API 24 to 36, 53 MB, debug signed. JDK 21 was already installed. Android SDK at /home/claude/android-sdk (platform 36, build-tools 36). This machine only, not in the repo.
- Gradle's first run failed with 429 from repo.maven.apache.org through the session proxy. Fixed on this machine with ~/.gradle/init.d/mirror.gradle, which points Maven Central at https://maven-central.storage-download.googleapis.com/maven2/. After that: npm install, build-data, build:app, cap sync, assembleDebug all clean (about 3 min the first time, 1 min after).

### Trailers in app mode
- Josh chose: test first, change nothing. Try trailers in the Android APK now, and on the first iPhone test build, then decide.

### Next (Josh, 12 Nov 4:15pm)
Review 24: a fresh independent review of the live site, written up like docs/review-21.md, then fix what it finds. iPhone build, store prep and the small tidy-ups are on hold.

## 12 Nov, 4:45pm: Wall-E and Toy Story live, new layouts still on the side branch (start here in the next chat)

Live: deploy 6af55cb9 from main 05dbb9a (Josh, 12 Nov: deploy Wall-E and Toy Story only). Files checked against reeldinner.com (index.html differs only by Netlify's form rewrite and HUD script). Not yet checked on a real phone.

### What is where
- main (05dbb9a, live): everything from the app chats plus Wall-E's own Axiom Food Court menu, Toy Story on the arcade layout (Pizza Planet), and all ten new layout files. Only Wall-E and Toy Story use the new work; every other film is on its old live layout and venue.
- wip/new-formats (81cdbfc plus this note): main merged in, plus the other 42 films moved onto new layouts. Do not merge it into main as it is: that would put the 42 live unchecked. To ship more films, repeat the deploy cut: branch from wip/new-formats, put film-format.json and film-flavour.json entries back to main's for every film not being shipped, build-data, tests, check-browser, print-check, then fast-forward main (see commit 05dbb9a for the script shape).
- deploy/wall-e-toy-story: the cut that became main. Can be deleted.
- Tracking sheet "Reel Dinner film layouts" (https://claude.ai/artifact/CUZSJL6Gy92dKmd2DTNxz4): Toy Story and Wall-E rows Approved, live layout set. The 42 others read "Moved on side branch".
- Toy Story grades: 7.5, 8.5, 9, then the last three fixes (not re-graded). Wall-E: Josh "pretty good", no formal review.

### The other 42 films on wip/new-formats: not ready, why
1. None approved in the sheet for live.
2. The ten new layouts have only had check-print-text, never an independent review. Toy Story's review found film lines printed where food should be, a logo on a grey box, uneven columns. Expect the same kind of faults on the others.
3. The 21 pilot films were moved for proofs. Their venue and sign were never checked against the film (fact audit rule). Kingpin was flagged a layout test only (venue now "Reno Tournament Lanes").
4. By layout: foodcourt Mallrats, Fast Times, Jingle All the Way, Bad Santa, Jurassic World, Wonder Woman 1984; bowling Kingpin; clubhouse Caddyshack, Happy Gilmore, Goldfinger; reception Four Weddings, The Wedding Singer, Wedding Crashers, Top End Wedding, Father of the Bride, My Big Fat Greek Wedding, Ticket to Paradise, Anyone But You, Doctor Strange in the Multiverse of Madness, My Best Friend's Wedding, Palm Springs, The Farewell; skilodge Hot Tub Time Machine, Better Off Dead; arcade Wreck-It Ralph, Snatch, Dazed and Confused; drivein Ghostbusters: Afterlife; dimsum Rush Hour, Men in Black 3; hospital Halloween II, A Nightmare on Elm Street 3, Terminator 2, Rain Man, Shutter Island, Smile, The Silence of the Lambs. Also moved to old layouts: The Naked Gun (stadium), Reservoir Dogs (diner), Stand by Me (campfire), Kingsman (pub), Forgetting Sarah Marshall (tiki). Deli wall board has no film on it.
5. Suggested order: one independent review per new layout on its best film (like Toy Story), fix, then a venue and sign fact check for each film, mark Approved in the sheet, then a deploy cut.

### Also queued (from the other chat on main)
- Review 24: fresh independent review of the live site (Josh, 12 Nov 4:15pm). Now it will include Wall-E and Toy Story.
- Trailers in app mode: test on the APK and the first iPhone build, then decide.

### Machine notes from this chat
- TMDB key: Josh gave it in chat; it is not in the repo. Put it in /home/claude/.tmdb_key on a new machine if needed (ask Josh).
- Do not run scripts/fetch-fonts.cjs without --check unless a new spec is needed: Google now serves different bytes and it renames about 17 unrelated font files. Reuse specs already shipped.
- Do not run scripts/edition-sync.cjs for a film without a poster edition: it replays old ops and broke After Hours and Oliver & Company (reverted).
- card-ops renames whole-string matches first; check alt names such as "(vegetarian)" after a rename.
- arcade.js now has flavour options logoDark, noLogo (title and year in the marquee), panel {head,text,by} or panel {img,head,h,pos}, quote {text,by}.

## 12 Nov, 6:30pm: review 25, the ten new layouts reviewed and fixed (branch wip/new-formats, not live; start here in the next chat)

- One independent reviewer per layout on one film, then one fixer per layout. Write-up and fix logs: docs/review-25.md. Scores before fixes: clubhouse (Caddyshack) 8, drivein (Ghostbusters: Afterlife) 8, foodcourt (Mallrats) 7.5, bowling (Kingpin) 7.5, reception (The Wedding Singer) 7.5, skilodge (Hot Tub Time Machine) 7.5, hospital (Halloween II) 7.5, deli (Rumble in the Bronx, layout test only) 7.4, arcade (Wreck-It Ralph) 7, dimsum (Rush Hour) 6.5. Not re-graded after fixes.
- Locked rules all ten layouts now follow: notes describe food; every note prints in full at one size (fit budgets note lines before gaps, no reliance on libUnclip); the short column spreads its own spare height, capped, and a real TMDB still fills any gap over about 100px; no logo on a box (a logo the poster beside already carries prints as title and year instead); props print under a label from prop.kind with their lines; fixed headings neutral or from flavour; winks shown (up to five) in a labelled box; prices: dearer dishes top of their course, house lines at the foot, no repeats in a course, dessert under mains (each layout has its own tidy pass after priceSense).
- Film text for the ten films through card-ops: audit/ops/<slug>-review-25.json. Kingpin's pot roast recipe added to data/recipes/kingpin-1996.json by hand. Rush Hour's poster edition synced from its ops only (edition-sync run, then every other edition put back; it would have broken After Hours and Oliver & Company again).
- Rumble in the Bronx was put on deli for the proof only and is back on truck. Its notes were fixed (they show on truck too). Deli still has no film.
- Toy Story (live on main) on this branch: house line prices now 110 and 60 tickets (were 190 and 100) from the price rule; nothing else changed against a before shot.
- Checks: check-print-text passes on all 40 films on the new layouts plus Rumble and Wall-E; all tests pass; check-browser passes.
- New layout options (flavour): reception {guest, table, seat, heading, tables[], noLogo, still, stillCaption}; bowling prop heading from prop.kind; see each file's header comment and docs/review-25.md for the rest.

### Shared code items found (not done, app.js)
1. libMenu cuts every venue note to 100 characters (libTrim) without a warning; any longer note loses its end on every layout. Raise the limit or flag it in check-print-text.
2. window.priceSense: its card-extra rule holds a dearer extra (lobster roll, surf and turf) under a plain cooked main and can repeat prices. The new layouts work round it; old layouts still rely on it.
3. Phone: the "Skip to the wheel" pill shows over the top of the menu card in the phone view (seen on dimsum, arcade, clubhouse).
4. Drive-in phone peek leaves the Showtime line blank (prints fine). Cause not found in drivein.js.
5. scripts/card-ops.cjs: a set op added to an ops file already marked applied is marked done without running (line 63). Take "applied" out of the file, or fix the line.
6. libUnclip may run before the web font loads (the fallback font wraps wider).

### Other films on the new layouts still carrying film lines in notes (next, with the venue and sign fact check)
Bad Santa, Jurassic World (foodcourt); Happy Gilmore, Goldfinger (clubhouse); Four Weddings, Doctor Strange (reception); Better Off Dead (skilodge; quote looks paraphrased, known line is "I want my two dollars!"); Snatch (arcade); Men in Black 3 (dimsum; trolley line signed "Agent J" is invented); Terminator 2, Shutter Island (hospital).

### Waiting on Josh
- Drive-in: done, Josh chose the 1950s look for Ghostbusters: Afterlife (era 1950s in film-format.json). Side effect: prices follow the era, so the card prints 1950s prices (.15 to .60).
- Hospital: done, Josh chose no prices on the patient meal card (no price column or leader, no "Prices subject to change" in the footer). All 7 hospital films print-checked.
- Then: venue and sign fact check and note clean-up for every film on the new layouts, mark Approved in the sheet, then a deploy cut.

## 12 Nov, 9:45pm: review 26 done, deploy cut on main (pushed, not deployed; start here in the next chat)

### What is where
- main (4459196e plus this note, pushed to GitHub, NOT deployed to Netlify): deploy cut. 29 films go live: reception 12 (Four Weddings, Wedding Singer, Wedding Crashers, Top End Wedding, Father of the Bride, Greek Wedding, Ticket to Paradise, Anyone But You, Doctor Strange MoM, My Best Friend's Wedding, Palm Springs, The Farewell), hospital 7 (Halloween II, Elm Street 3, T2, Rain Man, Shutter Island, Smile, Silence of the Lambs), clubhouse 3 (Caddyshack, Happy Gilmore, Goldfinger), bowling (Kingpin), drivein (Ghostbusters: Afterlife), plus Naked Gun (stadium), Reservoir Dogs (diner), Stand by Me (campfire), Kingsman (pub), Forgetting Sarah Marshall (tiki). Rumble in the Bronx fact fixes on truck (venue now Elaine's Supermarket).
- Held back (Josh: approve only layouts at 9.0): the 13 on foodcourt, skilodge, arcade, dimsum (Mallrats, Fast Times, Jingle, Bad Santa, Jurassic World, Wonder Woman 1984, Hot Tub, Better Off Dead, Wreck-It Ralph, Snatch, Dazed, Rush Hour, Men in Black 3). On main they are byte for byte as live (film data, recipes, stills, Rush Hour's edition in movie-menus.js); arcade.js on main is main's, so Toy Story is unchanged.
- wip/new-formats: all review 26 work on every film, including the held 13. Next cut for those: same script as the review 26 cut, minus the hold list.
- Pushed from this session. Deploy main to Netlify only when Josh says.
- Sheet "Reel Dinner film layouts": the 29 rows are Approved; Live layout column left until the deploy.

### Grades (independent, fresh reviewer each round; docs/review-26.md)
Round 1 / 2 / 3 / final: foodcourt 7.0/8.3/8.8/8.6, bowling 7.8/8.6/9.0, clubhouse 6.6/8.4/9.0, reception 7.6/8.5/9.0, skilodge 7.3/8.8/8.8/8.9, arcade 6.0/8.4/8.8/8.6, drivein 7.8/8.7/9.0, dimsum 7.3/8.6/8.7/8.6, hospital 7.6/8.4/8.9/9.0, deli 7.6/8.7/8.6/8.4 (no film on deli). Graders vary by about 0.3; late findings are polish.

### Josh's calls this chat
- Venues: Goldfinger "St. Mark's Golf Club" (film's name), Four Weddings "Angus and Laura's Wedding", Rumble "Elaine's Supermarket".
- Keep "TABLE 69" on Men in Black 3 (dimsum).
- The Prep sheet cooking five is his rule ("show all dishes, cook 5"); reviewers told so.

### Shared code items found (not done, app.js and friends)
1. Phone menu lists dishes in the film's raw order and stock course names; layouts now sort dearest first and some rename courses (Snacks, Hot Plates). Have the layout hand its order and labels back.
2. Prep sheet: the last recipe can sit alone on a mostly empty page.
3. Shopping list: aisle tags from recipe files are ignored for some items (cheese, sauerkraut under Dairy or Pantry); duplicate lines are not merged; salt loses its amount.
4. libNoteKind strips quote marks for any kind but "quote" (reception wanted kind "toast"; it uses a flavour flag instead).
5. Unticked extras with no recipe show "As written, serves 4" on the phone (Shutter Island, Smile, Rain Man, Silence of the Lambs).
6. Still open from review 25: libTrim cuts notes at 100 chars silently; priceSense holds uncooked extras under cooked mains; Skip to the wheel pill over the phone card; card-ops set ops on applied files.

### Polish left on the held layouts (from the last grades)
- foodcourt: "Main Street" and "Isla Nublar" repeat on Jurassic World; OVERHEARD AT TABLE NN heading fixed; dot leader stub on wrapped names.
- arcade: Snatch steak priced under the fry-up (priceSense); bet slip wording; neon arcade vs Turkish's fruit machine shop look.
- dimsum: Men in Black 3 is mostly diner food on a yum cha sheet; cook the shrimp and bok choy instead of the hot dogs; short quote box mostly empty.
- skilodge: gaps between courses look airy; TMDB credit inside the quote box.
- deli: house lines priced dearest in their course; counter note too big on the receipt.

### Machine notes (this chat)
- Chrome here must proxy only https (scripts now pass --proxy-server=https=...), or the local page gets a 405 from the proxy. sweep-shot.cjs now takes PLAYWRIGHT_MODULE, MNS_BROWSER and the proxy too.
- Env for the browser scripts: NODE_PATH=$(npm root -g) MNS_BROWSER=/usr/bin/google-chrome PLAYWRIGHT_MODULE=$(npm root -g)/@playwright/mcp/node_modules/playwright
- audit-extract skips films that already have a card file; use FORCE=1 to redo.
- Stills: data/still-pick.json wins over still-block; the card's still box takes the second pick (the first is used elsewhere), so put the wanted still second.

## 12 Nov, evening: The Big Lebowski own menu (branch fix24-lebowski, not live)

- Josh chose a full one-off rebuild. fmtStarLanes in formats.js (generated formats/starlanes.js), spec in FMT_FILMS. Hollywood Star Lanes, one 1344x960 face like Wall-E: navy sign with the name in Yellowtail and drawn Googie starbursts (trim only), lane-arrow strips, poster, and six real TMDB stills from the stored set in data/film-stills.json (Mark it zero, tai chi on the rug, league night at the bar, the Jesus, the Stranger, half-and-half at Ralphs on the showtime cue). Fonts reuse shipped specs (Yellowtail, Barlow Condensed, Libre Franklin), so no new font files.
- Nine dishes, each name the same on card, recipe and edition: Persian rug flatbread, Jesus Quintana's chorizo taquitos, Over the line gochujang wings, In-N-Out double-double animal style, Shomer shabbos coffee brisket on challah, Nihilist lingonberry Dutch baby, Larry's homework cookies, White Russian, The Stranger's sarsaparilla float. Recipes in data/recipes2 (vegetarian versions for the four meat dishes); the night cooks five (poster edition in movie-menus.js). The old "Drive-thru burger" over a chilli dog recipe is gone.
- Kids and No alcohol: the White Russian becomes the Little Dude vanilla malt (milk, vanilla ice cream, malted milk, nutmeg) on card, cue, phone and recipe, through data/diet text pairs.
- Table kit venue is now Hollywood Star Lanes. The fallback type poster was remade with make-type-posters for this film only. The old lanes renderer is kept but no film uses it.
- No TMDB key on this machine: stills are stored paths only.

## 12 Nov, night: Review 24 done, fixes and The Big Lebowski merged on main (start here in the next chat)

Live: deploy 6af591c0 (main cc6be7a2), 12 Nov night, Josh said deploy. Holds everything below plus the other chat's review 26 deploy cut (29 films), merged in 48d8a7db. Live files match the deploy copy; no Netlify badge script; live phone walk (Big Lebowski, Back to the Future, Kingpin) no errors, only outside host image.tmdb.org. Each branch had a separate reviewer before merge.

### Review 24
docs/review-24.md, 9.0 out of 10, screenshots review-24-01 to 18. All Review 23 fixes held. Josh chose to fix all 8 items.

### Done
- Item 1, Netlify badge: Josh turned off Project configuration, General, Powered by Netlify badge (12 Nov 5:23pm). Live HTML no longer carries the hud script. Not a repo change.
- fix24-print (3d4caf6): Back to the Future white bar (Lou's left column 43px too tall: poster 160x240, clock tower 100px), Goodfellas notepad shadow in a turned column trimmed, diner pages take their margin from their own paper, E.T. signature faint box gone, 1px blended edge trimmed on landscape PDFs, Galaxy Video photo signs 44px taps on the phone. New scripts/check-white-bar.cjs (91 of 91 clean, --rescan needs no browser).
- fix24-words (bf0427f, 8e74f57): kids' swap now reaches shopping lists and Copy text; plain beer and alcohol-free beer, lager, ale read ginger beer (was root beer), alcohol-free sparkling wine reads sparkling apple juice, non-alcoholic gin cucumber juice, margarita "lime crush", Rudy sticky onions; wine names swap to grape juice; check-kids-cards flags them and sommelier. Ratatouille (always alcohol-free) cellar now grape juice in every mode. 36 hand-built dish notes rewritten food first. Luca stew in fish stock. Shopping units: "1 bunch tarragon", "6 slices provolone" (377 lines).
- fix24-lebowski (337bf83, bff92f1): The Big Lebowski's own Hollywood Star Lanes menu (see the section above). Reviewer fixed the Stranger caption.

### Tests on merged main (48d8a7db, from /tmp/wt-final)
All 18 node tests, check-browser, dialogs, check-white-bar 91 of 91, check-kids-cards (343), check-print-text on the 21 review 26 films plus Lebowski, Goodfellas, Back to the Future: all pass. check-store-taps passed on bff92f1.

### Left, low (from the reviewers)
- Kids' shopping wording: The Castle "4 ginger beer of 375 ml", Blade Runner "4 ginger beer (375ml)", Shaun "1 L ginger beer" twice, Mean Streets "Ginger & ginger", Old School "alcohol free ginger beer", Fantastic Beasts "cucumber juice, for the grown-ups".
- About 145 hand-built Copy-text notes (never printed) still say where the dish is in the film; other shared house notes untouched.
- Phone store focus ring now draws round the bigger tap area. Diner PDF page copies not freed (memory on iPhone). Men in Black cover margin 227 vs 250 inside.
- Lebowski: the tai chi caption pairs "This aggression will not stand" with the rug scene (said at the mansion); gap above Sweets about 60px; cue leaves "one." alone; fallback poster still says White Russian in kids' mode. The old lanes renderer is unused.
- Not tested: WebKit is not installed here, so no iPhone Safari run this round.

### Next
The 13 held side-branch films (review 26 section) or the iPhone build, Josh to choose.

## 12 Nov, late night: review 27, the 13 held films cut on top of live main (branch cut/review-27, NOT deployed; start here in the next chat)

### What is where
- Live: still deploy 6af591c0 (main 347fbf48 content), deployed by the Review 24 chat at 8:15pm. Live files checked against main file by file (78 files plus index.html, which differs only by Netlify's form rewrite).
- cut/review-27: main 347fbf48, then a revert of 4459196e (the review 26 hold-back), then the review 27 work merged in. All 13 held films go live on it: foodcourt (Mallrats, Fast Times, Jingle All the Way, Bad Santa, Jurassic World, Wonder Woman 1984), skilodge (Hot Tub Time Machine, Better Off Dead), arcade (Wreck-It Ralph, Snatch, Dazed and Confused), dimsum (Rush Hour, Men in Black 3). Only the 13 films' data plus the four layout files differ from main.
- Toy Story (live, arcade) changes on the cut: prices dearest first, house lines at the foot, the token box shows its prop slip. Josh told.
- wip/new-formats: the review 27 work before the merge. The cut supersedes it.
- Deploy only when Josh says: trimmed copy of cut/review-27 (see the 11 Nov deploy note), Netlify site b641e7a7-b7d1-44cc-95e1-79f0bc20acf6. Then fast-forward main to the cut, check live files, set Live layout for the 13 rows in the sheet.
- Sheet "Reel Dinner film layouts": Live layout set for the 29 review 26 rows (now live). The 13 rows marked Approved, Live layout left until the deploy. Bad Santa and Jingle venues updated.
- GitHub: cut/review-27 and wip/new-formats pushed from this session (pushes work despite the flag). main not touched.

### Grades (fresh reviewer each round, docs/review-27.md)
foodcourt (Jurassic World) 9.0; skilodge (Better Off Dead) 8.6 then 9.1; dimsum (Men in Black 3) 8.2 then 9.1; arcade (Snatch) 8.6, 8.7, 8.8, 9.0 (then the quote credit spaced off the closing quote mark, also on Toy Story).

### Josh's calls this chat
- Venues: Bad Santa "Saguaro Square Food Court" (the film's mall), Jingle All the Way "Mall of America Food Court", sign "Bloomington, Christmas Eve". Men in Black 3 keeps "Wu's Chinese Restaurant" (not the promo site's Wu's Diamond Garden).
- Better Off Dead gag extra "It's got raisins in it" (Mom's line), not cooked, priced lowest in mains.

### Code changes
- foodcourt: Overheard heading from flavour (overheard), default "Overheard"; no dot leader beside a wrapped dish name; still keeps 16:9 (narrows rather than cut to a strip).
- arcade: arcade.unit renames the TIX price tag (Snatch: CR); counter and redeem labels from flavour.
- dimsum: short quotes print at 24px; stamp reads KITCHEN CHECKED unless the venue is a tea house or yum cha; prawn crackers are not a dear dish.
- skilodge: GAPMAX 22, dish gaps take up to 10px; plain course word (Starters, Mains, Sweets, Drinks) at the right of each run heading; image credit on the timber under the foot.

### Left (from the reviewers, low)
- Phone menu order and course names still raw (shared item). Prep sheet time chips confusing with make-ahead dishes. Better Off Dead croques price under the fries (priceSense holds card extras under cooked dishes).
- Snatch: mini pie 170 sits close to the 190 fry-up.

### Deployed 13 Nov, 4:21am (Josh said deploy)
- Deploy 6af60367 from a trimmed copy of cut/review-27 at 7d6d2088. Live files checked against it (63 files and index.html, which differs only by Netlify's form rewrite). main fast-forwarded to the cut. Live layout set in the sheet for the 13 rows.

## 13 Nov, morning: review 27 low items fixed (branch fix/review-27-low, NOT deployed; start here in the next chat)

### What is where
- Live: still deploy 6af60367 (main 82da6863). Nothing deployed this chat.
- fix/review-27-low: main 82da6863 plus the four fixes below. Pushed. Deploy only when Josh says: trimmed copy, check live files against the branch, fast-forward main, then the sheet (no layout changes this round, so no Live layout edits).

### Fixed
1. Phone menu order and course names (shared, every venue layout). app.js libCardOrder reads the rendered card: each course lists in the card's order (dearest first, house lines last) and takes the card's own heading (Snatch: Quick Plays, Main Games, Bonus Round, Refills; Jurassic World: Snacks, Mains, Sweets, Drinks). Heading rule: the nearest short line above the course's first dish; a lower case line under a heading ("to begin", "see Snack Cay") is passed over; edge marks drop; "First Course · To Begin" keeps "First Course". A dish name printed twice (The Dark Knight's order slip) uses the copy with a price after it. No heading found: the old word stays. formats.js fmtPhoneHTML takes spec.courses. Checked on one film per layout (39) by eye, phone fit on all 900.
2. Prep sheet time chips. A dish whose recipe says to make the whole thing ahead ("Make the day before", "Make a day ahead", optionally with a keep note) and that waits 2 hours or more is off the night: calNight gives it no night time and plans it as a night-before job (calendar too). 73 dishes in 71 films. Half-ahead wording ("Bake a day ahead, frost on the day", "Assemble a day ahead, bake fresh") stays on the night. Chips: one "longest on the night" figure; a "make ahead: <dish>" chip (or "make ahead: 2 dishes"); the "plus N waiting" chip is gone because the short wait is already inside the night figure. A long wait that starts before the night's cooking prints "start N earlier, for waiting". Snatch now: longest on the night 1 hr 24 min (the steak), make ahead: Bullet Tooth Tony's banoffee pie. Prep A4 check passed on the 71 films (140 pages).
3. Better Off Dead croques (skilodge.js tidyPrices). The starters squeeze under the raisins gag (2.95) passed the croques under the fries. The course now keeps its end prices but hands them back in the order the dishes stood before the squeeze: croques 2.50, fondue 1.95, fries 1.50, bread 0.95. Hot Tub Time Machine unchanged.
4. Snatch mini pie (arcade.js). A starter is held to 80 percent of the cheapest main: pie 150, starters 150, 140, 110, 100. Side effects checked: Wreck-It Ralph nachos 180 to 170, Dazed beer nuts 220 to 210, Toy Story unchanged.

### Checks (on the branch)
- npm test: all 23 pass. check-print-text on the six arcade and skilodge films: pass. check-prep-a4 on the 71 make-ahead films: pass. check-phone-fit on all 900: pass.

### Left
- Dazed and Confused: beer nuts still the dearest starter (210). Not from this round, worth a look with the data.

### Deployed 13 Nov, 5:50am (Josh said deploy)
- Deploy 6af61886d56361b547d5f97c from a trimmed copy of fix/review-27-low at 45211800. Live files checked against it byte for byte: all 5,340 files (3,745 code and data, 1,595 assets). index.html differs only by Netlify's form rewrite. support.html differs only by Netlify's pretty URL rewrite (its two privacy.html links become /privacy, which loads); the file is unchanged since the last deploy, Josh said treat it as expected. .gitignore and .nojekyll are not served (normal).
- main fast-forwarded to 45211800 and pushed. No layout changes, so no Live layout edits in the sheet.

## 13 Nov, morning: Review 24 leftovers merged on main and deployed (start here in the next chat)

### What is where
- main 23b3c42b (plus this note): deploy 6af61886's main (89c37435) plus the Review 24 low leftovers below. Pushed.
- Deployed 13 Nov (Josh said deploy): deploy 6af62782082585ba5157664b from a trimmed copy of main at 77eee8af. app.js, formats.js, formats-core.js, formats/starlanes.js, sw.js and films.js on live match the copy byte for byte; index.html differs only by Netlify's form rewrite.
- This chat also re-ran the review 27 job on the 13 held films without knowing another chat had already shipped them. Josh chose to drop that work. Local branches only, never pushed: review27, fix27-skidim (skilodge 9.1, dimsum 9.2, MIB3 as a modern 2012 Wu's, Better Off Dead venue "The K-12"), fix27-arcfood (arcade 8.7, foodcourt 8.4). Live keeps the other chat's versions. Reports in this session's /tmp/r27 only.

### Merged (fix27-r24low, separate reviewer: fix first, then merge after re-check)
- Kids' and dry shopping wording (app.js KDRY): shop counts of stubbies keep a container (The Castle "1.5 L ginger beer (4 bottles of 375 ml)"); "alcohol free" before a word swaps like "alcohol-free"; "cucumber juice, for the grown-ups" loses the tail after a swapped drink; "lime shandy" reads "lime squash".
- dryJoin: on a dry list, lines that drying made the same read once with amounts added, in the shopping dialog and Copy text (Shaun "2 L ginger beer"; sums roll up to L and kg). Lines that were already the same item are left alone (Ghost's two honey lines). The folded line ticks and pantry-checks with the visible one. Across 900 films in kids mode only 4 Copy texts change, all drink folds.
- The Big Lebowski: rug caption now "Tai chi on the new rug, before Maude's thugs come for it"; the Star Lanes cue keeps its last word with the one before (no "one." alone).
- Blade Runner and Mean Streets kids' lines from the old list no longer show on main.

### Tests on main 23b3c42b (from /tmp/wt-final27)
All node tests including dialogs, check-kids-cards (343), check-print-text on Lebowski and The Castle: pass. Lebowski Save PDF checked by eye.

### Left
- Print box office ticket prints undried lines in kids' mode (on live before this change too).
- Shared faults the review 27 reviewers in this chat found (also likely on live): browser Ctrl+P (not the Print button) shrinks 1344 wide cards and can cut the bottom row (printPage, transform:scale); Copy text shopping list does not match the Prep sheet; any diet switch drops printed-only dishes that already suit it (app.js around 1791); Christmas films skip the written alcohol-free version when Vegetarian is on (Bad Santa drink has three names).

## 13 Nov, mid morning: the five shared faults fixed (branch cut/shared-faults, NOT deployed; start here in the next chat)

### What is where
- Live: still deploy 6af62782 (main 7d8ae82c). Nothing deployed this chat.
- cut/shared-faults: main 7d8ae82c plus the five fix branches below (each reviewed by a separate reviewer before merging), GitHub main fetched and merged (no new commits), then build-data restamp (app.js ?v and sw.js VERSION only). Pushed with the fix branches.
- Deploy only when Josh says: trimmed copy of cut/shared-faults, check live files, fast-forward main. No layout or sheet changes.

### Fixed (films counted on live code before fixing)
1. fix/print-contain: browser print (Ctrl+P). Chrome counted the scaled card's full-size box (1344 wide, or taller than the 790 page) as overflow and shrank every page, prep pages too, to 66 to 95 percent; tall faces (Die Hard's 672x1344) also lost their bottom. index.html print CSS: contain:strict on #printArea .print-page. 177 films on 26 layouts (all 1344 wide or tall shared and film layouts, plus Ghost Dog's 960 square). Rendered every layout (130) before and after: the 26 now print full size, the rest unchanged or no longer cut. Save PDF still adds its 4 mm margin in the menu's edge colour; browser print runs to white edges.
2. fix/diet-extras: fullMenu keeps the film's printed-only dishes that suit the diet instead of dropping all of them. Off with Vegetarian: Meat or Seafood aisle, or DIET_MEAT (meat, fish, deli meats, plus what the recipes count as not vegetarian: gelatine, jelly, marshmallow, Worcestershire). Off with No alcohol or Kids: Bottle shop aisle, or DIET_BOOZE, unless the text says no alcohol, alcohol-free, non-alcoholic, mocktail or virgin (ginger beer, root beer, prawn cocktail, apple cider and vinegars are fine). No switch: unchanged. Cards change on 755 films (Vegetarian 336, No alcohol and Kids 752). On capped layouts a returned dish can push a house line off, as with no switch on.
3. fix/copy-shop: Copy text lists the Prep sheet's own list (prepShopGroups, used by both). All 900 change (guest scaling, merging, units). In kids' mode Copy text still folds drinks that dry to the same thing (as the dialog does); the Prep sheet swaps the words but does not fold.
4. fix/dry-veg: family and Christmas films (DRY_THEMES) with Vegetarian on take the written alcohol-free version on every menu (dietKeyF gives veg_af, new dietMenuDish). 28 films: 19 change a dish name (Bad Santa's drink is "Willie's vanilla tea and ginger" everywhere), 9 more take the written alcohol-free menu line and method instead of word swaps.
5. fix/ticket-dry: the box office ticket prints the shopping dialog's lines (dried words, folded drinks once, pantry left off). 131 films in kids' mode. Checked on 8 films: ticket matches the dialog on all.

### Checks (cut/shared-faults, from /tmp/wt-final)
- npm test: all pass, including dialogs. check-kids-cards: pass (343). check-print-text on all 900 (run in quarters after two environment restarts): pass.
- Menu sweep, all 900 films in five modes (none, Vegetarian, No alcohol, Kids, both): no change with no switch except Copy text's list; each fix changes only its own surface.

### Left, for Josh
- Dry films with no switch still print a boozy printed-only dish if the film has one (extras test only dietAF()). Changing it to dryNow(f) would change cards with no switch on.
- Prep sheet does not fold dried duplicate drinks (Copy text and the dialog do).
- "cider" and "wings" still keep a few harmless dishes off diet cards (cider doughnuts, Sturdy Wings vegetable chilli).

## 13 Nov, morning: shared code items fixed (branch fix/shared-code-1, NOT deployed; start here in the next chat)

### What is where
- Live: deploy 6af61886 (main 89c37435). Nothing deployed this round.
- fix/shared-code-1: main 89c37435 plus the fixes below. Pushed. Deploy only when Josh says: trimmed copy, check live files against the branch (index.html differs by the form rewrite, support.html by Netlify's pretty URL rewrite), fast-forward main.

### Fixed
1. Notes cut at 100 characters (Josh: rewrite to fit). 5 card notes (Crocodile Dundee, Crocodile Dundee II, Ant-Man, Barbershop, Caddyshack) and 168 vegetarian and alcohol-free notes in data/diet tightened to 100. New tests/note-length.test.cjs fails on any shared layout note over 100 (card, edition, diet). libTrim itself unchanged.
2. Skip to the wheel pill: clipped away until :focus-visible (index.html). It showed in wide element captures with nothing focused; never seen in normal phone use.
3. Drive-in Showtime blank on the phone peek: pvMask (app.js) hid any line under 25% in view. A line of three words or more now only steps aside under 48px in view, so it peeks like the dish lines.
4. priceSense extras (Josh: premium extras rise). Shared layout prices come from list place (arcade.js prices(): BASE*(1+i*.15)), not the film, so extras added last were always dearest before the cap. Now: a plain extra still sits under the cooked mains; a premium extra (steak, seafood, roast, surf and turf, duck, veal; regex PREM in priceSense) only steps under a premium cooked main. No two mains share a price (later one moves to the next ending; a held extra moves down, or between it and the cooked main above). 30 of 809 films change; diff list from the probe: Dumb and Dumber surf and turf, Rain Man sirloin, John Wick rib eye, The Witches roast beef rise; Turner & Hooch, Carrie, Karate Kid, West Side Story repeats split; Better Off Dead rice bake 3.25 (burger 3.50, raisins 2.95). Snatch unchanged (fry-up under the steak). Captain America extra pie 30c over the 25c stew (1940s cents, no room under).
5. Prep sheet lone last page: prepParts balances the last two A4 pages (last page holds about half), shopping list never splits. Lone last item 576 films to 0 (all 900 measured), page counts unchanged. Typical result: page 1 header and shopping list at reading size, page 2 all recipes.
6. Shopping aisles: the code honours aisle tags; the data disagreed. 584 data/recipes2 ingredient lines in 317 films now take the card shop line's aisle (mostly cheese and cold meats to Deli). Salt and pepper stay unmeasured on purpose ("listed so you check"). Near-duplicate merge ("dill pickle" and "slices dill pickle") not done: too fuzzy across 900 films.

### Checks (on the branch)
- npm test: all 24 pass (new note-length). check-print-text on the 30 price films plus Snatch, the 5 note films and Ghostbusters: Afterlife: pass. check-prep-a4 on 60 multi-page films (120 pages): pass. check-phone-fit on 120: pass.
- No layout files changed, so the sheet needs no Live layout edits.

### Left
- Kids' shopping wording (ginger beer lines), Copy-text notes, Dazed beer nuts dearest starter, libNoteKind quote marks, unticked extras "As written, serves 4" on the phone (review 26 items 4 and 5).

## 13 Nov, 9am: hosting move to GitHub Pages prepared (branch host/github-pages, NOT merged, domain still on Netlify)

Josh asked to move reeldinner.com from Netlify back to GitHub Pages. Planned and built on host/github-pages so the other chats aren't disturbed. Nothing here is live until Josh says.

- Publishing: pages.yml now runs only by hand (`gh workflow run pages.yml --ref main -R jlaw8787/movie-night-spinner`, or Actions tab, Publish site, Run workflow). Pushing to main no longer publishes. Tested 13 Nov: a chat can trigger it.
- Request a movie form: no longer a Netlify form. It sends straight to a new Supabase project "Reel Dinner" (zpcgxupmclkxbzikdnfb, Sydney), table public.movie_requests. Anyone can insert; the public key can't read, change or delete. Josh reads requests in the Supabase table editor (no email alert yet). Tested on 390 and 1440: 201, thanks screen, no errors.
- privacy.html: request text and host line updated to Supabase (Sydney) and GitHub Pages.
- Not moved: the online member card still uses edge function mns-sync on the older Supabase project skxiumrqinvpauwkljwn (Korea). Separate job if wanted.

Cutover steps, in order, only when Josh says and no other chat is deploying:
1. Josh checks github.com/jlaw8787 loads in a private window (account not flagged).
2. Export old requests from Netlify Forms.
3. Merge host/github-pages to main (fetch and merge main first), run tests, then run Publish site by hand.
4. Josh verifies reeldinner.com in GitHub account settings (Pages, verified domains), then sets it as the Pages custom domain.
5. DNS at the domain host (nameserver.net.au): reeldinner.com A records 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 (replacing 75.2.60.5); www CNAME jlaw8787.github.io (replacing movie-night-spinner.netlify.app).
6. Enforce HTTPS once GitHub issues the certificate. Check live files against main, phone, form, offline.
7. Keep the Netlify site 1 to 2 weeks as a fallback (switch the two records back), then delete.
After cutover, "deploy" = merge to main, then run Publish site. The trimmed Netlify copy steps above no longer apply. Pages caches pages for up to 10 minutes.

## 13 Nov, evening: domain move paused, small menu fixes (merged to main a18edcac, published to github.io 7:20pm)

### Domain move (paused)
- Not started: VentraIP needs 2FA by email and Outlook was down. No DNS or GitHub settings changed. reeldinner.com still on Netlify (main 7d8ae82c). Resume from step 1 of the 9am cutover list (TXT record _github-pages-challenge-jlaw8787).
- Done ahead of it: Netlify Forms has no real requests to export (two tests from 10 Nov, the rest SEO spam). github.io checked against main 2a77f61d: all 5,417 site files byte for byte, phone at 390 (no sideways scroll, no failed files), request form 201 and thanks screen, offline (1,036 film files cached, The Castle opens offline), /privacy without .html loads. Supabase movie_requests is empty (all test rows deleted).

### Fixed on fix/small-menu-1 (from main 2a77f61d)
1. Phone: a printed extra with no tested recipe now reads "Not on tonight's cook" instead of "As written, serves 4" until it is ticked on the Prep sheet; ticked, it says "As written, serves 4" again. Ticking a dish refreshes the phone view. (formats.js fmtStepsCard, libPhoneView passes extra.) Shutter Island, Smile, Rain Man, Silence of the Lambs.
2. arcade.js: a bar snack (nuts, chips, pretzels, popcorn, crisps; not fish and chips) never out-prices a real starter, and a snack extra never out-prices a snack cooked tonight. The course keeps its prices and hands them out in that order. Dazed: chips 210, pretzels 140, beer nuts 130, Frito pie (house) 120. Wreck-It Ralph: pretzel rods 150 to 130 under the lolly bark, wings (house) 130 to 120. Toy Story and Snatch unchanged.
3. Prep sheet: on a dry list, lines that dry to the same drink fold into one with amounts added (dryJoin), as the shopping dialog and Copy text already did. The folded line ticks the lines folded into it (data-of). Shaun: "2 L ginger beer" once.

### Checks
- npm test: all 24 pass. check-print-text on the four arcade films: pass. check-phone-fit on the five changed films: pass. check-prep-a4 on Shaun and The Castle: pass. Fold and tick tested on Shaun (No alcohol on); Ghost's two honey lines untouched.
- Publish only when Josh says: merge to main, push, gh workflow run pages.yml --ref main. Goes to github.io only until the domain moves.

### 13 Nov, 7:30pm: request form spam filter (Supabase, live for github.io and reeldinner.com once moved)
- Trigger movie_requests_guard on public.movie_requests (SQL in docs/supabase/movie-requests-spam-filter.sql). Drops silently, sender still gets 201: anything with a link, a web address (.com, .net, .au and so on) or SEO and website-report sales talk; the same title and year again within 10 minutes; anything past 20 requests in an hour. Josh agreed a real request with a link in it is lost too.
- Tested through the public API: two copies of the Netlify spam and a repeat dropped, one real test kept, then deleted. Table empty. Security advisor: no issues. No site code changed.

### 13 Nov, 7:35pm: member card moved to Sydney (published to github.io)
- Reel Dinner Supabase (zpcgxupmclkxbzikdnfb, Sydney) now holds schema movies, table members and functions mns_load, mns_save, mns_delete (same code as Korea; only service_role can run them, the public key gets 401). Edge function mns-sync deployed there (verify_jwt off, same code, allows reeldinner.com, www and jlaw8787.github.io).
- No member data moved: Korea held one row, member 999999 with {"a":1}, a setup test. Left in Korea.
- app.js SYNC_URL now the Sydney function. privacy.html says Sydney (dated 13 Nov); STORE-LISTING.md too.
- Tested: save, load, wrong PIN (badpin), delete, load after delete (new), CORS for github.io.
- Korea's mns-sync is still running because reeldinner.com (Netlify, older code) still calls it. After the domain move, a card saved on the Netlify site during the overlap would only be in Korea; copy any new rows across (movies.members) before deleting the Korea function. The Korea project also runs Captain Contract, so never delete the project.

## 14 Nov, 6:50am to 8:15am: reeldinner.com moved to GitHub Pages (live)

reeldinner.com is now served by GitHub Pages from main (7b3a0a4a, the Publish site run of 13 Nov 7:32pm). Netlify no longer serves the domain.

What was changed (each one approved by Josh first):
1. VentraIP DNS (nameserver.net.au): TXT _github-pages-challenge-jlaw8787 = a3f1bea701c0e1a4a7684be335b607 (keep it, it holds the verified domain).
2. github.com/settings/pages: reeldinner.com verified.
3. Repo Settings, Pages: custom domain reeldinner.com. GitHub cached the old address from the first save, so the domain was removed and saved again at 7:20am; DNS check passed just after 8am.
4. VentraIP DNS: A records 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 (75.2.60.5 edited, three added); www CNAME jlaw8787.github.io (was movie-night-spinner.netlify.app). Changed 7:02am. MX (ImprovMX), SPF, DMARC and NS left alone.
5. Enforce HTTPS on. http forwards to https, www forwards to reeldinner.com.

Checks after the move:
- All 5,417 site files on reeldinner.com match main byte for byte.
- Phone at 390: no sideways scroll, no failed files, no console errors.
- Request form on the live site: thanks screen, row landed in movie_requests (source site), test row deleted. Table empty.
- Offline: service worker mns-c8d0c0bf (same as main) at https://reeldinner.com/sw.js, 1,036 film files cached, The Castle served from cache.
- /privacy 200. Sydney mns-sync allows https://reeldinner.com.

No CNAME file in the repo: Pages publishes through Actions, so the custom domain lives in repo settings. Deploy is unchanged: merge to main, then gh workflow run pages.yml --ref main.

Member cards: Korea (skxiumrqinvpauwkljwn) movies.members had no rows besides test card 999999 at 7:10am, so nothing to copy. Korea's mns-sync was not switched off by this chat.

Supabase heads-up (not caused by this move): at 8:10am the Korea project and Recruitment CRM showed as paused. The free plan runs two projects at once and the active two are Reel Dinner and Moneyboard (made 5:29am 14 Nov). Captain Contract's online data won't load until Korea is restored, which means pausing Moneyboard or upgrading. Josh chose to leave it for now. When Korea comes back: check movies.members for any row updated after 13 Nov (skip 999999), copy to Sydney, then ask Josh before switching off Korea's mns-sync. Never delete the Korea project.

Netlify: keep the site as a fallback until about 28 Nov (to go back, put the A record to 75.2.60.5 and www to movie-night-spinner.netlify.app, and remove the custom domain in Pages). Netlify Personal plan (US$9 a month) downgrade to Free scheduled 14 Nov, takes effect 3 Dec 2026 (no more charges after that). The Netlify site keeps running on Free as the fallback until Josh says to delete it.

## 14 Nov, 8:25am to 8:45am: small calls cleared (main 0e96ddd, live)

Josh's calls on the leftover list:
1. Family and Christmas films (DRY_THEMES) stay dry with no switch on: fullMenu's extras test now uses dryNow(f), not dietAF(), so a boozy printed-only extra drops like it does with No alcohol or Kids. 12 films change with no switch: Batman Returns (fish and chips off, whitebait in), Gremlins, Two Towers (pork belly and lamb off, venison sausages in), Bad Santa, Four Christmases, Hunchback (croque bites, its line says "Pour the wine"), Elemental (mirin), Deathly Hallows 1, Desolation of Smaug, It's a Wonderful Life (focaccia, its line says "bread, salt and wine"), Totoro (udon, mirin), Into the Woods.
2. Diet words: "cider" no longer counts when followed by doughnuts or donuts (Hocus Pocus and C.H.U.D. doughnuts); "wings" no longer counts after moth, butterfly, angel, fairy or Sturdy, or before Kong or shapes (Role Models veg chilli back on Vegetarian; Big Trouble fried rice and Silence of the Lambs crisps no longer flagged). Real cider drinks and chicken wings still drop.
3. Dazed beer nuts: already fixed 13 Nov evening (fix/small-menu-1, live). Nothing to do.
4. Phone menu order: already fixed 13 Nov (fix/review-27-low, live). Nothing to do.

Checks: npm test pass. All 900 cards listed (planCard) on main and the branch with no switch, Vegetarian and No alcohol: only the 13 films above change, No alcohol unchanged, no errors. check-print-text on the 13: pass. build-data restamp (app.js ?v, sw.js VERSION).

Deploy only when Josh says: fast-forward main to this branch, then gh workflow run pages.yml --ref main.
Deployed 8:40am on Josh's go: main fast-forwarded to 0e96ddd, Publish site run 43520954532 passed. Live sw.js, index.html and app.js match main byte for byte.

## 14 Nov, 8:50am: next job is the flat menu rework (start here in the next chat)

- Audit report rebuilt from audit/results: 0 wrong and 0 unsure lines open (1,443 fixed). The old report showed 29 and 144 because it was stale.
- Left: 204 flat menus (vibe 3.0 to 3.4, Animal Kingdom lowest at 2.8). Each result file has vibe.missing and vibe.ideas.
- Josh's plan: batches of about 20, flattest first. Apply ideas and missing moments through card-ops (audit/ops/<slug>-flat-1.json), facts checked against the AUDIT.md sources, then a short before-and-after list for Josh to approve. Deploy only on his go (fast-forward main, gh workflow run pages.yml --ref main), then set vibe.done and rescore.
- Supabase: Korea (Captain Contract) and Recruitment CRM still paused, Josh's choice. Korea member copy and mns-sync question still waiting.

## 14 Nov, 8:50am to 9:10am: flat menu rework, batch 1 (main ef91596, live)

Batch 1 is the 20 flattest: the 18 at 3.0 or under (Animal Kingdom to Weird Science) plus 13 Going on 30 and 22 Jump Street. Ops in audit/ops/<slug>-flat-1.json, applied with card-ops. Facts checked against Wikipedia plots and Wikiquote (curl raw pages); Smurf's kiss on the lips confirmed by Screen Daily and an NPR interview with Michôd.

How it was done, for the next batch:
- Re-extract the batch's audit cards first (FORCE=1 audit-extract). The committed cards were older than the data: an earlier pass merged food descriptions into the dish notes, so old printed strings no longer exist.
- Truck, invite and prom layouts don't print dish notes, so the moments go in dish names, props, signs, winks and the canteen timetable (flavour.words remaps Maths, Library, Reports and so on).
- Placemat (Mother's Day) cuts notes over about 48 characters at the first sentence; canteen cuts long notes too. Put the joke first.
- Only rename and re-note. No dish swaps that would change the recipe or shopping (pudding for crumble, milkshake for mochi and so on): those need Josh's call.
- Poster editions (movie-menus.js): do NOT run scripts/edition-sync.cjs as is. It replays every old op, which re-appends ", from Louie's cart" to an Oliver & Company dish on each run and undoes the After Hours revert. Use the same logic scoped to the batch's ops files, skipping any op whose new text contains its old text. Batch 1 editions: Night of the Living Dead, Tango & Cash.
- Look changes made: Animal Kingdom flavour.mono (greyscale photos). Layout and colour ideas (prom layouts on Weird Science and 13 Going on 30, NOTLD poster, Police Academy navy, Knocked Up kiosk, MI2 header) not done, waiting for Josh.

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses and counts as main (renames only). Re-extracted cards confirm every change prints.

Deployed 9:05am on Josh's go: main fast-forwarded to ef91596, Publish site run 43524122923 passed. Live sw.js, index.html, app.js, films.js, movie-menus.js, film-flavour.json and three film files match main byte for byte.

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored (rescore-agent-prompt). The report still counts flat by score, so it shows 204; 184 are left undone.

Next: batch 2, the next 20 by vibe (3.2 and up, starting A Nightmare on Elm Street 3, Ace Ventura: When Nature Calls, Annabelle, Another 48 Hrs.).

## 14 Nov, 9:10am to 9:30am: flat menu rework, batch 2 (main 637065b, live)

Batch 2 is the next 20 at vibe 3.2, alphabetical: A Nightmare on Elm Street 3 to Grandma's Boy. Ops in audit/ops/<slug>-flat-2.json, applied with card-ops, same method as batch 1. Facts checked against Wikipedia plots and Wikiquote (curl raw pages). Lines removed because the sources don't back them: Ace Ventura 2 "like a glove" (from the first film), Annabelle "Somebody pop the champagne", Grandma's Boy "Sophie's" tea tin, Deck the Halls "Fries and chocolate milk". Another 48 Hrs. "A damn shame.." double stop fixed.

Learnt this batch:
- Motel prints the recipe description (data/recipes "d"), cut at the first sentence, not the dish-notes entry. Final Destination 2's ops change the description.
- Truck and canteen fixed lines can be changed per film with flavour.words (truck window line: Black Panther "Wakanda forever.", Django "The D is silent. Cash only."; Deck the Halls "Dinner, sorted"). Canteen timetable uses winks 0 to 3, each 30 characters or fewer and not mostly capitalised words, or it falls back to Reveille and so on.
- Diet words: "Snapper" counts as fish, so Car Wash's peanuts became "Shoeshine stand boiled peanuts". Run the planCard diet check after every rename.
- Enchanted: a longer dessert name pushed the pancakes note off the invite, so the name was shortened to "Curtain dress pink meringues".
- Editions: only Ghost has one. The scoped sync now also tries each op without its trailing full stop, because edition notes have none.

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses and counts as main. Re-extracted cards confirm every change prints.

Deployed 9:28am on Josh's go: main fast-forwarded to 637065b, Publish site run 43527276961 passed. Live sw.js, index.html, app.js, films.js, movie-menus.js, film-flavour.json, films.json, dish-names.json and two recipe files match main byte for byte.

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored. 163 left undone.

Not done, waiting for Josh: look ideas (Ghost darker blue and gold, Ultron red and blue band, Enchanted storybook look).

Found by Josh, 9:18am (fixed below): the takeaway layout (menu-formats/takeaway.js, e.g. Kung Fu Panda 2) doesn't fold. The fold lines are at even thirds (448 and 896px), but the poster runs from 466 to 1006px across the second fold, and the right cover panel starts at 1020px (about 308px wide). The inside face lines up. One layout file fixes every takeaway film.

Next: batch 3, the next 20 by vibe (3.2 and up, starting Halloween (2018), Harry Potter and the Order of the Phoenix, Hellboy, Iron Man 3).

## 14 Nov, 9:30am to 10:05am: takeaway trifold fold fix (main 628d56c, live)

Josh spotted that the takeaway layout (23 films, e.g. Kung Fu Panda 2) wouldn't fold. menu-formats/takeaway.js outside face:
- Poster now sits inside the middle panel (left 466, 412 wide, 612 tall, top 102), cover column inside the right panel (left 914, 412 wide). Folds at 448 and 896 now fall between panels. Photo heroes (no poster) still wrap across panels 2 and 3 by design.
- Bag band above the poster: the film's tagline (films.json T) on a sticker. Below: "Ask the driver about" docket with the fourth wink (the run panel uses winks 0 to 2).
- Kitchen note panel was mostly empty (Josh): note sets at 31px (data-fit shrinks), vertically centred, and under it "Chef's special, No. 20" with the first main, which is No. 20 on the inside. Checked on all 23 that the special matches the inside main.

Checks: npm test pass. check-print-text on the 23 takeaway films: pass. Deployed on Josh's go: main fast-forwarded to 628d56c, Publish site run 43529331174 passed. Live sw.js, index.html, app.js, films.js, formats.js and menu-formats/takeaway.js match main byte for byte.

## 14 Nov, 9:45am to 10:10am: flat menu rework, batch 3 (main 81a8678, live)

Batch 3 is the next 20 at vibe 3.2, alphabetical: Halloween (2018) to Rumble in the Bronx. (Dumb and Dumber also shows 3.2 but is flat false from the 8 Nov rework, so it is not in the queue.) Ops in audit/ops/<slug>-flat-3.json, applied with card-ops, same method as batches 1 and 2. Facts checked against Wikipedia plots and Wikiquote (curl raw pages), plus searches for the IM3 Christmas bunny, Maleficent's "Beastie", the twins' fireworks at the OWLs and the Ewoks' spit.

Corrections made on the way: Lock, Stock "Mind Barry's hatchet" (the hatchet is Harry's, footer wink too); Rain Man sirloin $86,500 to $86,000 (Wikipedia); MI Fallout pastis "Walker's order" and Rocky V "Tommy Gunn eats two" pierogi (no source, replaced).

Learnt this batch:
- card-ops falls back to substring mode when the old text isn't a whole string, and then it also changes longer strings that contain it. Peter Rabbit 2's "Lamb, onion and carrot" (a printed cut) rewrote the start of the recipe description; Hellboy, MIB2, Nativity and Red Heat got doubled tails. All undone with extra ops in the same files. After applying, scan the film's data for strings that contain a new text but are longer than it.
- Lab trims notes to the first sentence when space is short (MIB2 calzones, doughnuts, cookies): joke first. Truck notes are cut too (PR2 hotpot): keep them short.
- Home layout prints "From the <venue>." when a dish has no note (HP chicken). card-ops can't add a note, so that one is left.
- Truck window line remap: flavour.words with the style's line (IM3 "Made in the truck today." to "Built in Harley's garage.", MacGruber "When it's gone, it's gone." to "Backup parked twenty blocks away.").
- Editions: only Men in Black II has one (pizza and doughnut notes synced with the scoped sync).

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses and counts as main (renames only, no diet word drops). Re-extracted cards confirm every change prints.

Deployed 10:05am on Josh's go: main fast-forwarded to 81a8678, Publish site run 43532156005 passed. Live sw.js, index.html, app.js, films.js, movie-menus.js, film-flavour.json, films.json, dish-names.json, dish-notes.json and two recipe files match main byte for byte.

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored. 143 left undone.

Not done, waiting for Josh: look and layout ideas (Lock, Stock saloon lettering, Jedi Endor look, Reservoir Dogs face one panel, Rocky V poster). Rocky V's Christmas lines (eggnog, struffoli, wink) have no source found yet.

Next: batch 4, the next 20 by vibe (3.2 and up, starting Scream 3, Scrooged, Spider-Man: Homecoming, Stakeout).

## 14 Nov, 10:10am to 10:35am: flat menu rework, batch 4 (main d558eea, live)

Batch 4 is the next 20 at vibe 3.2, alphabetical: Scream 3 to Watchmen. Ops in audit/ops/<slug>-flat-4.json, applied with card-ops, same method as batches 1 to 3. Facts checked against Wikipedia plots and Wikiquote (curl raw pages), plus searches for The Lost City leeches and Venom's frozen tater tots; Ned's Lego Death Star from a Geek.com interview cited on Wikipedia, the TDKR stadium game from Wikipedia's filming section.

Learnt this batch:
- Christmas and family films (DRY_THEMES) run the dry pass on flavour.words as well: Scrooged's "Chernobyl vodka" timetable line printed as "Chernobyl lime". It is now "Eliot Loudermilk, fired". Keep booze words out of anything on those films.
- card-ops marks a `set` op as done without running it when the file was already applied (the old-files rule). Scrooged's flavour.words was set directly in data/film-flavour.json. Put `set` ops in the file before the first apply, or set by hand.
- Lab trims notes even inside the first sentence when space is tight (Martian soup: "Water made from rocket fuel. Potato." then "Watney makes water from rocket fuel."). One short line.
- Some trucks print recipe descriptions (Scream 3, Transformers), others print names only (Stakeout, Venom): check the card first.
- Hand-built diet files hold [printed, swap] pairs; card-ops renames the printed side, so update the swap side too if it should keep the joke (Three Men and a Baby, Vegetarian and No alcohol).
- Substring spill undone with extra ops: Transformers brownies (doubled tail), shake and Watchmen old fashioned (old recipe tails).
- Editions: only Stakeout (doughnut renames, scoped sync).

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses and counts as main (renames only, no diet word drops). Re-extracted cards confirm every change prints.

Deployed 10:30am on Josh's go: main fast-forwarded to d558eea, Publish site run 43534585663 passed. Live sw.js, index.html, app.js, films.js, movie-menus.js, formats.js, film-flavour.json, films.json, dish-names.json, dish-notes.json and three recipe files match main byte for byte.

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored. 123 left undone.

Not done, waiting for Josh: look and layout ideas (Scream 3 call sheet price column, Snowy River bush-hut lettering, The Mask yellow and green, Evil Dead rental notice cover, Turner & Hooch police canteen). Scrooged's "Lew Hayward" spelling is left: the cast lists say Hayward, the plot says Heyward.

Next: batch 5, the next 20 by vibe (X-Men, X-Men Origins: Wolverine, then the 3.4s starting A Nightmare on Elm Street, Animal House, Avatar).

## 14 Nov, 10:35am to 11:00am: flat menu rework, batch 5 (main dc04336, live)

Batch 5 is the next 20 by vibe: X-Men and X-Men Origins: Wolverine (3.2), then the 3.4s alphabetical, A Nightmare on Elm Street to Creed II. Ops in audit/ops/<slug>-flat-5.json, applied with card-ops, same method as batches 1 to 4. Facts checked against Wikipedia plots and Wikiquote (curl raw pages). Batman & Robin needs Batman_%26_Robin_(film) in the URL, or it fetches the comics page.

Left out, no source: the X-Men toad line as a quote (not on Wikiquote, used as an unquoted nod), Cinderella's teacup (Wikipedia says Gus is trapped under a bowl, used that), Collateral's coyotes, the BHC2 Board of Health bluff.

Learnt this batch:
- Diet notes files (data/diet/<slug>.json "notes") hold the Vegetarian, No alcohol and both notes per dish. Renaming the base note leaves them on the old food text, so the joke vanishes with a switch on. This batch re-noted the veg and af sides to match (extra ops in the same files). The shared-layout test fails any note over 100 characters, veg side included (Creed II chilli).
- Chicago's veg dish name lives only in data/recipes2 ("Razzle Dazzle deep dish pizza with fennel mushroom crumble"), not as a whole string card-ops matches from the base rename: renamed by its own op.
- A Nightmare on Elm Street's first timetable wink was "The red and green striped sweater", cut to "The red" on the canteen. Now "Tina's sleepover".
- Editions: A Nightmare on Elm Street (cupcakes, coffee) with the scoped sync; Bad Boys croquetas note set by hand, because the edition stores it lower case with no full stop and the scoped sync didn't match it.
- Substring spill: only Bolt's shake ("for a super bark for a super bark"), undone with an extra op.

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses and counts as main. Re-extracted cards confirm every base change prints. Bolt and Cinderella (dry) have no booze words.

Deployed 10:55am on Josh's go: main fast-forwarded to dc04336, Publish site run 43537131855 passed. Live sw.js, index.html, app.js, films.js, movie-menus.js, films.json, dish-names.json, dish-notes.json, film-flavour.json, film-house.json and sample recipe, recipes2, diet and film files match main byte for byte.

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored. 103 left undone.

Not done, waiting for Josh: look and layout ideas (Animal House toga bedsheet look, Avatar glow look, Infinity War purple and gold, Batman & Robin neon blue and green, Wakanda Forever teal and gold, Chicago speakeasy layout, Captain America USO bill, Clerks III empty top right panel, Collateral blurry side photo).

Next: batch 6, the next 20 by vibe (3.4, starting Crocodile Dundee II, Daddy's Home, Despicable Me, Dick Tracy).
## 14 Nov, 10:35am to 11:30am: menu scan fixes (main, NOT deployed; start here in the next chat)

From the 14 Nov menu scan (Sheet "Reel Dinner menu scan, 14 Nov", claude.ai artifact HJphjAMRTcX5yQ8FznGJd7, read with the Claude Docs connector). Each item is its own commit on main. Deploy only on Josh's go (gh workflow run pages.yml --ref main).
1. Inside Man (formats.js fmtNegotiation): the vault and Russell photos are img tags with object-fit cover, so Save PDF prints them. Remember: formats/*.js are generated from formats.js, edit formats.js.
2. Bugsy: boss quote prints real curly quotes (was &amp;ldquo;). Quote already sourced in audit/results.
3. New optional per-film flavour.look in data/film-flavour.json. Read by cafe, truck, canteen, tiki, banquet, campfire, airline and takeaway, each with its own keys (comment at the top of each renderer): it overrides that layout's base colours and type, so films without it are unchanged. Set on Klaus (truck, cream, red, wood), How the Grinch Stole Christmas (banquet, red, green, snow white, Grandstander), Beverly Hills Cop (cafe, pink and teal, light:true), Stripes (canteen, mimeo olive drab, Allerta Stencil, now loaded by canteen), Arrival (campfire, cold grey, hazmat orange), The Fifth Element (airline, orange and white, light card), The Heat (takeaway, navy and orange). Palettes updated in film-palette.json. Helper used: /tmp/rd/setlook.cjs (not in repo). Only use fonts already in assets/fonts (fonts.js specs), or the runtime guesses another cut.
4. Hook (Josh, 14 Nov: "way better, even a personal one"): own hand-built menu, fmtNeverFeast (formats/neverfeast.js), "The Neverland Feast", one 1344x960 face: timber and rope trim, parchment card with the Neverland island still, Hook's kidnap note flag, stills of Tink, Rufio, Hook and Smee, showtime cue. Same seven dishes and recipes. Quotes checked on Wikiquote (Hook (film)): "I want steak, I want eggs, I want a cup of coffee", "Where's the real food?", "Bangarang!", "Think a happy thought", "To live would be an awfully big adventure", "Pan's back". Hook removed from film-format.json and film-flavour.json; kit-flavour has its venue (note "Bangarang!", since the kit prints the note in quote marks).
5. Dead space: lab poster 392x588 (was 456x684); cafe poster panel 40px shorter at every step unless the counter note runs 60 characters or more (80px, or 40 with a long note, cut the signature beside the poster); kiosk poster panel 520 wide with the first still under the poster; foodcourt left column 400 (was 470); bowling pairs two single-dish courses in one row ("Sweets & Drinks", Kingpin); invite cover column now carries the film prop and RSVP under "Now showing" (all invite films), Taken sign "Kim turns seventeen" (no more repeated birthday line).
Checks: npm test pass; check-print-text on the changed films (8 restyled, Hook, Inside Man, Bugsy) pass; check-print-text on all 123 films on lab, cafe, kiosk, foodcourt, bowling and invite: pass (cafe rerun on its 34 after the note rule).
Left from the scan, not done: kiosk menu type is still small on long one-column menus (Vacation); Hook-style own layouts for others would be Josh's call; the other scan rows (dish ideas, quote fixes) are untouched.
Deployed 11:25am on Josh's go: main 59831f2, Publish site run 43539778809 (first attempt failed at deploy-pages, "No artifacts named github-pages", GitHub side; the rerun passed). Live sw.js, index.html, formats/neverfeast.js, formats/negotiation.js, menu-formats/cafe.js and film-flavour.json match main byte for byte.

## 14 Nov, 11:00am to 11:25am: flat menu rework, batch 6 (main d70e42e, live)

Batch 6 is the next 20 by vibe, all 3.4, alphabetical: Crocodile Dundee II to Hitch. Ops in audit/ops/<slug>-flat-6.json, applied with card-ops, same method as batches 1 to 5. Facts checked against Wikipedia plots (curl raw pages), plus searches for Super Silly Fun Land (Universal's page names it as the carnival where Agnes wins the unicorn) and "Just keep swimming" in Finding Dory. Palmer's wedding in Multiverse of Madness is from Wikipedia's cast section.

Left out, no source: Hitch's Ellis Island and Butcher of Cadiz lines, Dick Tracy's "When do we eat?" (left as it was, not added anywhere new), the Pizza Poppa pizza ball scene, Dreamgirls' Jimmy chocolate cake chant.

Learnt this batch:
- Do not run audit-extract with an empty film list: it redoes all 900 cards with FORCE=1. Pass the names as a bash array ("${F[@]}").
- Veg and af dish names live in data/recipes2 "alt" (for example "Theme park corn dogs (vegetarian)", "Curtis Taylor's smothered mushroom steaks", "Las Vegas showroom sparkling cocktail"). The base rename doesn't reach them: renamed with their own ops. List alt names for every renamed dish.
- Dick Tracy's gimlet af note was the same string as the base note, so one op changed both and the af side said gin. Set by hand in data/diet ("Lime juice and lime cordial").
- Lab trims at the first comma or full stop when tight (Despicable Me corn dogs lost the unicorn behind a longer name; now "Win Agnes a fluffy unicorn." first). After the 11:25am layout change (lab poster smaller) the lab prints more of each note.
- Main moved during the batch (menu scan fixes). Rebased onto it, took main's films.js, index.html and sw.js and ran build-data, then reran every check on the new layouts before deploying.
- Editions: Crocodile Dundee II (snags), E.T. (peanut butter cups, root beer floats), Hitch (sliders, piccata) with the scoped sync (/tmp/b6w/edsync.cjs, not in repo: exact, then lower case without full stop, then substring, skipping ops whose new text holds the old).
- No substring spill this batch (every op matched a whole string).

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses, counts and diet tags as main, before and after the rebase. Re-extracted cards confirm every base change prints. Dry films (Daddy's Home, Despicable Me, E.T., Fantastic Beasts, Finding Dory, Prisoner of Azkaban) have no new booze words.

Deployed 11:24am on Josh's go: main fast-forwarded to d70e42e, Publish site run 43540337503 passed. All 69 changed site files (data sources, built files, sw.js, index.html, app.js) match main byte for byte live.

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored. 83 left undone.

Not done, waiting for Josh: look ideas from the results (Dick Tracy comic strip yellow, red and blue; Footloose grain mill header; E.T. hospital tent look; Fantastic Beasts bakery order slip; Finding Dory aquarium visitor board; Gremlins 2 Microwave Marge recipe card prop; poster crops on Doctor Strange, Gladiator II, Prisoner of Azkaban). Dish swaps not done (renames only): Despicable Me dead guy pancakes, Dreamgirls chocolate cake, Fantastic Beasts Queenie's cocoa, Crocodile Dundee II hot dogs.

Next: batch 7, the next 20 by vibe (3.4, starting Hocus Pocus 2, Hot Shots!, House Party, How to Lose a Guy in 10 Days).

## 14 Nov, 11:30am to 2:25pm: flat menu rework, batch 7 (main 20d2924, live)

Batch 7 is the next 20 by vibe, all 3.4, alphabetical: Hocus Pocus 2 to Mulan. Ops in audit/ops/<slug>-flat-7.json, applied with card-ops, same method as batches 1 to 6. Facts checked against Wikipedia plots and Wikiquote (curl raw pages), plus searches for Mary's robot vacuums (Hocus Pocus 2), the Mean Girls lines (Wednesdays pink, fetch, Glen Coco), Sykes' cruller, Emilio the goldfish (Kill Bill 2) and Franny's frog band led by Frankie (Meet the Robinsons). Mean Girls needs Mean_Girls_(2004_film) on Wikiquote, Miracle needs Miracle_on_34th_Street_(1947_film).

Left out, no source: Sykes' "That's my cruller!" as a quote, Kramer's opera and sushi hands (unprinted Gadget chilli note now "Kramer built Scolex the claw"), Jesper's silk sheets (unprinted Klaus duck note now "Duck for the Postmaster General's spoilt son"), Admiral Benson's short pants, Susan's "It's silly, but I believe" (used as "Susan believes now", unquoted), the Mean Girls talent show.

Learnt this batch:
- Home layout (JW Fallen Kingdom) drops notes from the end when space is short, so re-notes there never printed. The stampede went into the dish name instead ("Isla Nublar stampede chilli lime chicken and beans", veg alt too).
- Canteen timetable winks fall back when more than half the words are capitalised: "The Burn Book" and "Spring Fling vote" fall back, "Spring Fling crown count" and "Wear pink on Wednesdays" don't. Batch 7 set winks on How to Lose a Guy, Madagascar and Mean Girls. Mean Girls also gained the footer line "Overheard at lunch: The Burn Book." (winks[4]).
- Prom prints the last wink in its footer, truck prints winks[0], invite's place card prints winks[1]: set flavour.winks to move a moment there (Monsters University, Klaus, Kill Bill 2).
- Song lyrics kept out of new lines (Madagascar's "I like to move it" stays only in the old house note).
- Editions: only I Am Legend (corn chips, peaches) with the scoped sync (/tmp/b7w/edsync.cjs, not in repo). Money Train's edition doesn't hold the hand-built template lines.
- No substring spill (every op matched a whole string); the only longer matches were the intended "(vegetarian)" alt renames.

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses, counts and diet tags as main. Re-extracted cards confirm every change prints. Dry films (Gadget, Klaus, Madagascar, Robinsons, Miracle, Monsters University, Mulan) have no booze words on the card.

Deployed 2:21pm on Josh's go: main fast-forwarded to 20d2924, Publish site run 43556193292 passed. All 62 changed site files match main byte for byte live.

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored. 63 left undone.

Not done, waiting for Josh: look and layout ideas (Hocus Pocus 2 Salem carnival ticket book instead of prom, Hot Shots fighter jet styling, I Am Legend "IMMUNE" badge, Kingpin lane stripes, Meet the Parents family table with place cards, Madagascar zoo feeding schedule, Mulan matchmaker's clipboard, Money Train cue not printed on the hand-built sheet). Dish swaps not done (renames only): Hocus Pocus 2 face mask sorbet, Kingpin biscuits and gravy, Kingpin Ishmael's coffee, Joker Carnival drink, House Party garlic bread shoes.

Next: batch 8, the next 20 by vibe (3.4, starting My Best Friend's Wedding, Noelle, Ocean's Eleven, Office Christmas Party).

## 14 Nov, 2:25pm to 3:00pm: flat menu rework, batch 8 (main cb1b960, live)

Batch 8 is the next 20 by vibe, all 3.4, alphabetical: My Best Friend's Wedding to Shang-Chi. Ops in audit/ops/<slug>-flat-8.json, applied with card-ops, same method as batches 1 to 7. Facts checked against Wikipedia plots and Wikiquote (curl raw pages, following redirects), plus searches for Paddington's red sock (Wikipedia, TV Tropes) and the Bellagio fountains ending in Ocean's Eleven (Wikipedia, IMDb FAQ). Wikiquote has no page for Noelle, Old School, Pet Sematary, Rush Hour or Running Scared, so no new quotes there. Old School needs Old_School_(2003_film) on Wikipedia.

Left out, no source: Titans "Left side, strong side" (not on Wikiquote), Rush Hour's radio, Beach Boys and War gags and the vase (not in the plot), Running Scared's L train chase, Paddington's barbershop, the Office Christmas Party eggnog luge (dry film, kept away from it).

Learnt this batch:
- Motel (Paranormal Activity) drops notes from the end when the menu box overflows, and once a note is hidden it stays hidden on later fit passes. The martini's new note never printed, even shortened. Fixed by moving the planchette line to the Ouija crackers (one line instead of two) and giving the martini a short one ("Stay up for the night footage.").
- Club prints winks[0] in the footer ("No discussing ... at the tables"), with low1 on The/A. Set flavour.winks to move a moment there (Ocean's fake SWAT team, Office Christmas Party drawbridge jump, Rush Hour 2 naked run).
- flavour.words remaps any layout's fixed line (libWords runs on every face): Noelle's tearoom kick "Children's tea served with a wink." is now "Santa photos at the mall. Ask for Nick."
- Canteen timetable: winks over 30 characters fall back (Paddington's "Pink prison uniforms after one red sock" printed "Yard"). Now "Pink uniforms, one red sock" and "Phoenix next door, disguised"; Titans slot 1 is "This is no democracy".
- Pub (Phar Lap) prints winks[0] in the footer: "Bobby won't eat without Tommy".
- Editions: Oliver & Company, Pretty in Pink, Running Scared, Rush Hour, with the scoped sync (/tmp/b8w/edsync.cjs, not in repo: exact, then lower case without full stop, and only reports substring matches for a hand check). None needed a hand fix.
- No substring spill (the only longer match is the intended Rocky IV veg blini alt).

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses, counts and diet tags as main (renames only). Re-extracted cards confirm every change prints. Dry films (Noelle, Office Christmas Party, Oliver & Company, Paddington 2) have no booze words on the card.

Deployed 2:55pm on Josh's go: main fast-forwarded to cb1b960, Publish site run 43558813535 passed. All 71 changed site files (plus sw.js, index.html, app.js) match main byte for byte live.

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored. 43 left undone.

Found, not changed (existing, not this batch): Ocean's Eleven Casino martini No alcohol note says "Gin and verjuice stirred ice cold" (data/diet). Rush Hour 2 wink calls the S.S. Minnow Johnson "Carter's borrowed yacht"; Wikipedia says the party is on Ricky Tan's yacht (wink not printed).

Not done, waiting for Josh: look ideas from the results (Old School colour photo booth, Paddington laundry ticket prop and blank strip, Paranormal camcorder tape label, Pirates parchment galley paper, Pretty in Pink Trax record sleeve, Titans seating chart, Shang-Chi jade and gold paper, Phar Lap shillings and pence). Dish swaps not done (renames only): Office Christmas Party Mary's doughnuts, Pet Sematary cold steak for Church, Rocky IV and Paranormal dessert swaps.

Next: batch 9, the next 20 by vibe (3.4, starting Shanghai Noon, Short Circuit, Silver Linings Playbook, Sleeping Beauty).

## 14 Nov, 3:00pm to 3:15pm: flat menu rework, batch 9 (main acdd1d2, live)

Batch 9 is the next 20 by vibe, all 3.4, alphabetical: Shanghai Noon to The Hunchback of Notre Dame. Ops in audit/ops/<slug>-flat-9.json, applied with card-ops, same method as batches 1 to 8. Facts checked against Wikipedia plots and Wikiquote (curl raw pages): Wyatt Earp and the chopsticks (Shanghai Noon), Trigger, 400 cases in 28 hours and the 18-hour chowder run (Smokey), Watto's credits line and Obi-Wan's bad feeling (Phantom Menace), Carl and the paid week off (Smile), the hongbao and the bull in the corner (The Farewell), "Hasta la vista, baby" and the clothes, boots and motorcycle (T2), "I'm retired, not dead" (Taken).

Left out, no source: Shanghai Noon "Chipichawa" (wink replaced), the Fly museum jar, Hunchback's pigeons. Song titles and lyrics kept out (Greatest Showman, Christmas Chronicles jailhouse song, Topsy Turvy). Smile kept away from the suicide plot.

Learnt this batch:
- House lines drop when their main word matches a card dish (headN in fullMenu). Renaming Phantom Menace's pear platter let the "Sparkling pear and ginger" house drink print (name only, no recipe, no shopping change). Josh told.
- Dry-film diet notes: The Holiday's rarebit had three diet variants (af, veg same as base, veg_af); each needed its own op.
- No editions in this batch. No substring spill (the only longer match is the intended Superbad veg alt).
- Planner check rebuilt as /tmp/b9w/plan.cjs (not in repo): planCard per film under no switch, veg and af, on this tree and a worktree of main, diffed.

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses and diet tags as main (Phantom Menace plus the house drink). Re-extracted cards confirm every base change prints.

Deployed 3:12pm on Josh's go: main fast-forwarded to acdd1d2, Publish site run 43560380457 passed. All changed site files match main byte for byte live.

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored. 23 left undone.

Josh asked (3:10pm) about Taken's "particular set of skills" line: it already prints on the invite front (venue note). Full speeches (Taken, Del Griffith's in Planes, Trains and Automobiles) are not printed in full, only a short line.

Not done, waiting for Josh: look ideas (Silver Linings living room header, Soul Food photo crop, Hunchback poster block, Farewell banquet banner). Dish swaps not done: Smokey clam chowder, Superbad cop car punch, Holiday Arthur's film list supper.

Next: Planes, Trains and Automobiles own hand-built menu (Josh, 3:11pm), then batch 10 (3.4, starting The Incredibles 2, The Italian Job).

## 14 Nov, 3:15pm to 3:35pm: repeat spins, Planes Trains own menu, Ghostbusters rebuild (main 6c67685, live)

All three on Josh's go, one deploy: Publish site run 43561965709 passed, the 12 changed site files match main byte for byte live.

1. Repeat spins (Josh: "I get a lot of the same spins"). spin() picked uniformly from the list with no memory, so short filtered lists repeated fast. New spinPick(L) in app.js: skips films in localStorage "mns-spun" (last 900 landed ids, per device) until 75 per cent of the current pool has had a turn. Tested in the browser: 15 spins from a 20-film pool all different, 200 from 900 all different. Not synced across devices (local only).
2. Planes, Trains and Automobiles: own hand-built menu, fmtBraidwood (formats/braidwood.js), "Braidwood Inn", one 1344x960 face: knotty pine wall, brown and gold motel sign, room-service card with Del's line ("You wanna hurt me? Go right ahead if it makes you feel any better.", Wikiquote; Josh wanted the whole speech, only this 13-word piece prints), Del's business card, "The long way home" itinerary (Wikipedia plot), front desk notice, stills (Braidwood sign, Del with rings, burnt car, truck, the bed), footer "Those aren't pillows!" (Neal). Off the shared motel layout (film-format, film-flavour); kit-flavour has its venue. The edition still holds the cooked menu. Dropped the jerky extra: no veg version, so it would print as beef with Vegetarian on. Hand-built descriptions now show the diet note when a switch is on (it.diet&&it.note).
3. Ghostbusters: fmtWorkOrder rewritten at 1344x960 (fmtFaces, was the old full-bleed wall). Same seven dishes, prices, recipes; planCard same as before in all three diets. Order fields Dana Barrett / her kitchen / Zuul, a field note per dish, safety tip box (Egon "Don't cross the streams.", Peter "Important safety tip. Thanks, Egon."), containment unit reading, stills of Slimer, Stay Puft, Sedgewick lift, cue still of Ecto-1 leaving the firehouse, footer "It's the Stay Puft Marshmallow Man." (Ray). No logo drawn (trademark). Twinkie line left out (not on Wikiquote).

Learnt: hand-built menu files load lazily (fmtLoad). A planCard check must await fmtLoad(f) first, or it falls back to makeMenu and looks like dishes went missing.

Checks: npm test pass; check-print-text pass on Ghostbusters, Planes Trains and Hook.

Next: batch 10 (3.4, starting The Incredibles 2, The Italian Job). 23 flat menus left.

## 14 Nov, 3:35pm to 6:20am 15 Nov: flat menu rework, batch 10 (main 2a3e1de, live)

Batch 10 is the next 20 by vibe, all 3.4, alphabetical: The Incredibles 2 to White Christmas. Ops in audit/ops/<slug>-flat-10.json, applied with card-ops, same method as batches 1 to 9. Facts checked against Wikipedia plots and Wikiquote (curl raw pages). Wikiquote has no page for The Sapphires, Weekend at Bernie's or White Christmas, so no new quotes there. Sword in the Stone needs The_Sword_in_the_Stone_(1963_film) and Oz needs The_Wizard_of_Oz on Wikipedia; Italian Job needs The_Italian_Job_(1969_film) on Wikiquote.

Left out, no source: Bastian's packed lunch in the attic (used "skips class for the attic"), Tombstone "You're a daisy if you do" (Wikiquote only has "You're no daisy"), Andrew's coffee spill in The Proposal, Merlin's blizzard (not in the plot section), Buck's pancake shovel. Annie's "Get Low" chant (song) kept out.

Learnt this batch:
- Canteen cuts long notes at the first sentence (Italian Job hot chocolate prints "Hang on a minute, lads, I've got a great idea." only). Joke first worked.
- Canteen timetable wink 0 "Three little cars: red, white and blue" printed as "Three little cars: red" (cut at the comma). Now "Three Minis in the getaway"; slot 3 was falling back to "Lock-up" (over 30 characters), now "Bridger runs it from prison".
- Diet words again: Billy Idol's "chicken or fish?" in the Wedding Singer brittle note dropped the brittle off the Vegetarian menu. Reworded ("bagged for the Vegas flight where Billy Idol lends a hand"). The planCard diff caught it.
- Truck window line remap on Tremors: flavour.words {"Follow the line.":"Tiptoe to the window."}. Truck prints names only, so the moments went into names (pole vault jerky, veg alt too; Graboid chocolate dirt cups) and winks[0] ("Walter Chang names them graboids").
- Hotel prints winks 1 and 2 in the footer (Incredibles 2 now the Incredibile, White Christmas the 151st).
- Dry films print the af note: Sword in the Stone's pie re-noted on all four variants (base, af, veg, veg_af).
- Editions: only Wall Street (cheesecake, old fashioned) with the scoped sync (/tmp/b10w/edsync.cjs, not in repo: exact, then lower case without full stop, substring only reported).
- No substring spill (every op matched a whole string). Oz's penne note was stored without a full stop; card-ops' fallback handled it.
- Remove the main worktree (git worktree remove) before checking out main to deploy.

Checks: npm test pass. check-print-text on the 20: pass. planCard on the 20 with no switch, Vegetarian and No alcohol: same courses and counts as main (Tremors renames only). Re-extracted cards confirm every base change prints. Dry films (Incredibles 2, Lion King, NeverEnding Story, Sword in the Stone, Wizard of Oz, Uncle Buck, White Christmas) have no booze words on the card (Lion King's ginger beer was already there).

Deployed on Josh's go: main fast-forwarded to 2a3e1de, Publish site run 43636773409 passed. All 68 changed site files (plus sw.js, index.html, app.js) match main byte for byte live (one recipe file lagged on the CDN edge for a minute, then matched).

vibe.done set on the 20 result files (with reworked2 and ops). Not yet rescored. 3 left undone.

Not done, waiting for Josh: look ideas from the results (Italian Job flatter Minis graphic on the empty poster panel, Karate Kid beach party look instead of the dark kiosk, Sword in the Stone poster crop, Proposal plain lodge card, Top Gun doubled logo on the back panel, Wall Street empty gap beside the poster, True Grit hand-painted sign instead of letter magnets). Dish swaps not done: Wizard of Oz poppy seed shortbread, Bernie's sand-castle dessert, Lion King mouse-sized Scar sweet.

Next: batch 11, the last 3 (Willow, Wish, Wolf Creek), then the rescore.

## 15 Nov, 6:20am to 7:00am: flat menu rework, batch 11, the last 3 (main d4688b3, live)

Batch 11 is the last 3 flat menus: Willow (1988), Wish (2023), Wolf Creek (2005). Ops in audit/ops/<slug>-flat-11.json, applied with card-ops, same method as batches 1 to 10. Facts checked against Wikipedia plots (curl raw pages) and Wikiquote for Willow and Wish (Bavmorda's pigs spell, love dust on Madmartigan, Raziel as possum, rook and goat then restored, Madmartigan's blackroot line; Valentino's low voice after the stardust, the study ceiling opened to free the wishes, Magnifico trapped in his staff's mirror; the fuel stop before the crater, Mick making a show of fixing the car at the old mining site, the water that knocks them out). Wikiquote has no Wolf Creek page, so no new quotes there.

Changes:
- Willow (truck, names only): Bavmorda's pig spell crackling pork, Franjean and Rool's berry tartlets, Love dust elderberry cordial (house drink, note "One pinch and Madmartigan loves Sorsha."), winks[0] footer "Raziel: possum, rook, goat, then herself" (Elora's raft moved to winks[1]), truck window line flavour.words {"Hot through the window.":"Blackroot. Puts hair on your chest."}.
- Wish (cafe): crisps note "Stardust got the goat talking. Lower voice than expected", cookies note "Dahlia bakes for the King. These ones are iced stars", winks[1] (the cafe's lost and found line) "One king, in his staff's mirror", cue "Serve dessert when Asha's friends open the study ceiling to free the wishes."
- Wolf Creek (campfire): nuts note (fuel stop before the crater), sandwiches note (while Mick makes a show of fixing the car; veg diet note matched), billy tea note "Billy tea with lemon myrtle and a gum leaf. Skip Mick's water".

Left out: head on a stick (too grim). No editions for these 3. No substring spill. No recipes2 alt renames needed (Willow's pork and tartlets have no alts; no renamed dish on Wish or Wolf Creek).

Checks: npm test pass. check-print-text on the 3: pass. planCard (/tmp/b11s/plan.cjs, not in repo, awaits fmtLoad) on the 3 with no switch, Vegetarian and No alcohol: same courses and counts as main, only the renamed and re-noted lines differ; the Wolf Creek veg sandwich carries the new note. Re-extracted cards confirm every base change prints. Willow and Wish (dry) have no booze words on the card.

Deployed on Josh's go: main fast-forwarded to d4688b3, Publish site run 43639935851 passed. All 14 changed site files plus app.js match main byte for byte live.

vibe.done set on the 3 result files (with reworked2 and ops). The flat menu rework is finished: 0 left undone. Not yet rescored.

Not done, waiting for Josh: look ideas (Wish empty gap beside the poster, Wolf Creek darker crater entry notice look). Dish swap not done: Wolf Creek billy-boiled camp meal for the sandwiches.

Next: the rescore (docs/rescore-agent-prompt.md).

## 15 Nov, 7:00am to 7:45am: rescore after the flat menu rework (main, committed)

Cards and shots re-extracted for all 203 reworked menus (FORCE=1 audit-extract with the names as a bash array; 17 cards had changed since their batch because of later layout changes). Ten agents rescored about 20 each on docs/rescore-agent-prompt.md, with two changes: the current numbers went under "before2" (the 8 Nov "before" left alone) and "rescored" is 2026-11-15.

Result: average 3.38 (was about 3.3), 75 up, 4 down, 161 still under 3.5 (102 at 3.4, 51 at 3.2, 8 at 3.0: Animal Kingdom, Boyz n the Hood, Friendship, Knocked Up, MI2, Mother's Day, Sixteen Candles, The Night Before). Best: Independence Day and Black Panther: Wakanda Forever 3.8.

Main reason they stay flat: the layout drops dish notes, so the renamed moments only show in names (truck, chalkboard/board and some canteen menus: Venom, Django, Smokey, Stakeout, Black Panther, Iron Man 3, Oliver, Superbad, Footloose, Dreamgirls, Can't Buy Me Love, Phantom Menace, Willow, Short Circuit, Tremors; mains with no notes on Ultron, Soul Food, The Holiday, NeverEnding Story, Boyz, Klaus, The Night Before). A layout change that prints notes would lift most of these.

Shot problems the agents flagged (not checked or fixed yet): Creed II stamp cut to "NO EXCUSE"; Dreamgirls VIP header cut to "TALENT NIG..." and empty gaps; Hocus Pocus 2 ticket line cut at the bottom; 13 Going on 30 Orange Julius note runs into the cue rule; Money Train guest check covers the footer; Beerfest logo twice; Reservoir Dogs caption "window booth at The Breakfast Diner" over the warehouse still and "STILL: TMDB" over art; The Fly Veronica badge shows the Brundlefly photo; quote signed with the film logo (Avatar, Tarzan, Wolf Creek, Braveheart, Crocodile Dundee II, The Proposal, Shang-Chi); dark or blank stills (Collateral strip, Captain America SEC 104, Knocked Up, Eternals); empty gaps (Mother's Day right column, White Christmas face 1, Karate Kid, Oz page 2, Wish top right); no cue printed (Final Destination 2, Batman & Robin); lower case notes (Pirates 5 pork belly, Tango & Cash); Animal House cupcake note "The Deltas hide a Lincoln in one" reads oddly; Footloose stray footer line.

Next: Josh's call on a notes-printing fix for the name-only layouts, then the shot problems above.

## 15 Nov, 7:45am to 10:00am: notes-printing fix (main 74eecde, live)

Which layouts dropped dish notes (card text against the data notes): truck 34 of 256 printed, prom 20 of 122, invite 57 of 158, precinct 44 of 88, home dropped mains first. The "board/chalkboard" films (Short Circuit, Car Wash, Inspector Gadget, Rumble in the Bronx) are truck. Canteen already prints notes (first sentence), left alone.

Changes (two commits, both deployed on Josh's go):
- 04b32bc. Truck: short-note tiers (sh) after the full-note tiers and before the name-only ones, fitted without the 8 per cent margin, smallest kept when any dish has a note; a runtime fit on the board (TFIT gif, CSS var --k, not under 87 per cent) shrinks names, prices, notes and gaps when the menu box runs over; notes carry data-fnote so libUnclip cuts them with window.__fmtShortFilm. Prom: clip() cuts a long note at a break instead of leaving it off. Home, invite, precinct (the shared M.fitAll, identical in all three files, keep it that way): dish notes carry data-note; after the floor, notes are shortened from the bottom (first cut that fits, else the shortest that saves a line), then a data-grow box takes height from its [data-give] photo moving [data-shift] lines up (invite menu: data-grow 88, the top still shrinks), then type goes to the note floor (data-nlo, else 90 per cent of data-fit); only then do notes drop. The check now sees those notes (data-note), and caught 6 invite films that had always hidden them.
- 74eecde. Prom: one-line 13px notes under 16 or 15px names before any size without notes (Barbie and the other nine-dish menus were still names only).
- New app.js helper window.__fmtShortFilm(text, fits): keeps the film's part of a note when cutting (a quote, a possessive or capitalised name, or a part ending "!"): food words before the first comma plus the film part ("Crisp buttermilk chicken, for Ren and Chuck's tractor game."), then the film part alone, longest first. A joining word inside a title is not a break ("Let's Hear It for the Boy"). Falls back to __fmtShort, never stopping inside a which/who/that part.

Notes printed now (same count, from the re-extracted cards): truck 239 of 256, prom 105 of 122, home 330 of 345, invite 145 of 158, precinct 70 of 88. Most of the rest are reworded notes the counter misses, not drops.

Checks: check-print-text on all 144 films of the 5 layouts: pass. npm test: pass. planCard (awaits fmtLoad) against a worktree of main for no switch, Vegetarian and No alcohol: identical on all 144 (and on the 18 prom films for the second fix). Worktree removed and origin fetched before each deploy. Publish site runs 43648444989 and 43651337385 passed; every changed site file matches main byte for byte live.

Rescore: cards re-extracted for the 144 (FORCE=1). 57 of the 203 reworked menus print differently; four agents rescored them on docs/rescore-agent-prompt.md, rescored 2026-11-15, before and before2 left as they were (all had before2). The pre-fix numbers for the 57 are in audit/rescore-lists/notes-fix-before.json. Result: the 57 went from 3.31 to 3.43 (30 up, 1 down: Ultron 3.4 to 3.2, its new notes are plain recipe lines), 34 still under 3.5. Best: Tremors and Bad Boys 3.8. The 203 now average 3.41 with 141 under 3.5 (was 3.38 and 161).

Cuts that read wrong (agents' flags, not fixed): NeverEnding Story "Whole bird under herb.", Venom "Eddie climbs into the tank. Grilled tails", Weird Science "Thin pizza with mozzarella, pepperoni." and "So Lisa takes charge.", Annabelle straws "Puff twisted with cheddar.", Iron Man 3 "Breast rolled round onion", Rocky IV "Boiled Russian beef.", Christmas Chronicles dip "At the North Pole.", Ghostbusters Frozen Empire pizza "Phoebe's off the team." (never says pizza), Django white cake loses "We're havin' white cake", Hocus Pocus 2 "Becca's sixteenth, the night the Black Flame.", 13 Going on 30 "Pink sprinkles, next to the dollhouse Matty.", Phantom Menace tart loses the blue half, Willow tartlets "whipped vanilla". Also: Inspector Gadget's spaghetti prints no note, Black Panther jollof note is a lone "Yield!", Hocus Pocus 2 ticket last line clipped, Animal House footer "Form PD 1962. 1978.", Enchanted signature tight under the quote, Sixteen Candles canapé note garbled in the source.

Other layouts that still drop notes on a few films (not touched): motel (Creed II, Final Destination 2), airline (Mission: Impossible 2), hospital (Nightmare on Elm Street 3), pub (Phar Lap), club (Dreamgirls), bartab (Rocky V, Friday the 13th Part 2), kiosk (Turner & Hooch).

Next: Josh's call on the bad cuts above (most are fixable by rewording the note joke first, or a cut rule that won't end on a dangling word), then the other layouts, then the shot problems from the morning rescore.

## 15 Nov, 9:20am to 11:40am: bad cuts and the other layouts' notes (main 8f81263, live)

Cut rules (app.js window.__fmtShort and window.__fmtShortFilm, used by 15 layouts):
- A last sentence with no full stop counts as a sentence, so a sentence drop is tried (Venom printed "Eddie climbs into the tank. Grilled tails").
- No "and" cut inside a pair that names one dish thing: two or more words after "and" ending on a dish word ("onion and bacon dressing", "beef and pork dumplings"; not "espresso and ice cream").
- Tried and taken out again: no comma cut before a short "X and Y" list, and no "and" that closes a list. Both hid notes on Skyfall and The Fifth Element (they lost "Crisp oatcakes topped with crème fraîche." and "Gin, dry vermouth."). The notes they were for are reworded instead.
- No cut inside a short lead sentence of 6 words or fewer, so a quote stays whole ("If he dies, he dies.").
- A part used alone must start on for, where, while, when, like, as, after, before, until, a capital or a quote; never at, so, with ("At the North Pole.", "So Lisa takes charge."). A lone sentence needs 3 words (no lone "Yield!").
- Cuts never end on shaken, frozen, beaten, poured, dipped and similar ("Chilled cranberry juice shaken.").
- prom footer: a year-like card number stands alone ("Form PD 1962.", was "Form PD 1962. 1978.").

Reworded notes, joke first (audit/ops/*-cuts-1.json and -cuts-2.json, diet copies included, editions synced by hand): Ghostbusters Frozen Empire pizza, Weird Science pizza and bourbon smash, Iron Man 3 turkey roll, Django white cake ("We're havin' white cake." first), Black Panther jollof, Inspector Gadget spaghetti, Sixteen Candles canapés, Willow tartlets, Phantom Menace tart, Rocky IV pelmeni, Annabelle straws, NeverEnding Story chicken, Christmas Chronicles dip, Hocus Pocus 2 mac and cheese, 13 Going on 30 cake, Animal House cupcakes, and for pub: Phar Lap, Crocodile Dundee, Hot Fuzz, Shaun of the Dead, Strange Brew, Eurovision.
Note: scripts/edition-sync.cjs also pulls in two older unsynced ops (After Hours "Terminal Bar burger", an Oliver & Company note). Left out on purpose this time; decide before running it again.

Layouts:
- pub: printed no dish notes on any film. Its clip() left off any note whose first sentence was too long; now it cuts with __fmtShortFilm. The fit now steps: poster 590, 550, 510 wide (whole at 2:3) and board 640, 700, 760 tall (only while the pinned quote still fits), then house lines leave, then the kitchen cue, notes down to the type floor with 6px gaps; if nothing holds the notes, the last pass is the old board. 7 of 8 print every note, Strange Brew 4 of 5.
- kiosk: same clip() bug. 173 of 206 notes print (was 89 of 155 on the cards); the rest are plain lists with no clean break, or dishes the layout leaves off.
- club and motel: the runtime fit hid notes (club all at once with --nd) without trying a cut. Now notes are cut at a clean break from the bottom up first (data-cnote in club, data-n in motel, full text kept in data-cfull). Dreamgirls 6 of 6, Creed II, Black Widow, Scream, The Ring all full.
- airline, hospital, bartab: Mission: Impossible 2, Nightmare 3, Rocky V, Friday the 13th Part 2 already print every note (the earlier count missed reworded notes). Wall-E is hand-built.

Checks: npm test pass. planCard (awaits fmtLoad, /tmp/rd/plan.cjs, not in repo) against a worktree of main, no switch, Vegetarian and No alcohol: identical on all 900. check-print-text on all 900 (two halves in parallel; three at once crashed the browser): pass.

Deployed on Josh's go: Publish site run 43663809115 passed (the first run, 43663645879, failed at GitHub's deploy step; re-running it fails on a duplicate artifact, so start a fresh run instead). Changed site files match main byte for byte live.

Josh's queue after this: rebuild the four TMNT menus (independent review this morning: 1990 8, II 7.5, III 6.5, Mutant Mayhem 7; II needs the ooze canister and Japanese-style art from real stills), a finger-flick wheel where swipe strength sets the spin, and wider search (mafia also finds gangster, mob, crime family).

## 15 Nov, 11:40am to 12:20pm: wider film search (main a57b6e0, live)

Before: the finder ("Find a film") and the video store box only matched title and year; the candy bar box matches dish names; the checklist is plain title text. Nothing searched genre, aisle, venue, quote, story or dishes.

New:
- data/search-terms.json: 109 term groups Josh approved (genres, eras, settings, moods, occasions). Each group: say (what people type), strong rules (g TMDB genre, th menu theme, ai aisle, yr years, tone, season holiday shelf, need/not genre limits, with = a story hit in that genre counts as strong) and text (story keywords, a weaker match). Edit this file to tweak, then rebuild.
- scripts/build-search.cjs builds data/search-index.json (455 KB, about 190 KB gzipped): per film genres, tone, story words (plot line, tagline, venue, sign, quote and speaker, winks, prop) and menu words (dish names, house lines). build-data.cjs now runs it and stamps DATA_V.search, so `node scripts/build-data.cjs` keeps it current. tests/search.test.cjs fails if the stamp is stale.
- search.js (loaded before app.js): ranking is title (old filmScore, unchanged) first, then a strong group match, then story keywords, then menu keywords. Plurals and typos (swapped letters count as one: mafai) match. A near-miss or part-word title (Annie Hall for halloween, The Mummy for mum) drops below the real matches. Multi-word queries must meet every part (80s horror). No match: RDSearch.suggest gives tap-to-try words.
- app.js: findFilms/ensureSearch/searchTry helpers after filmScore. The index loads on the first keystroke; title search works on its own until then (and if it can't load). Finder shows up to 8 with the reason under the title ("Mob and gangsters", "In the film: Shirley", "On the menu: pizza"). Video store results split into Titles, the group name (or "On theme"), and "Also mentions it". Both empty states show try chips. Finder placeholder now "Title, genre, mood or food".
- Offline: sw.js FILM_RX keeps search-index.json in the films store; the warm-offline list includes it. The app build copies search.js and the index (checked in www, then removed).

Before and after:
- mafia: 0 before (nothing), 29 after (The Godfather, Analyze This, The Freshman, The Godfather Part II)
- gangster: 0 before (nothing), 29 after (The Godfather, Analyze This, The Freshman, The Godfather Part II)
- cop: 4 before (Beverly Hills Cop, Beverly Hills Cop II), 105 after (Beverly Hills Cop, Beverly Hills Cop II, Kindergarten Cop, Beverly Hills Cop III)
- space: 3 before (Spaceballs, Space Jam), 74 after (Space Jam, Office Space, The Empire Strikes Back, Flash Gordon)
- Christmas: 13 before (Christmas with the Kranks, White Christmas), 68 after (Christmas with the Kranks, White Christmas, A Christmas Story, National Lampoon's Christmas Vacation)
- scary: 0 before (nothing), 92 after (The Conjuring 2, The Exorcist, Insidious, A Nightmare on Elm Street 3: Dream Warriors)
- date night: 0 before (nothing), 143 after (13 Going on 30, The 40-Year-Old Virgin, 50 First Dates, About Time)
- 80s: 0 before (nothing), 145 after (48 Hrs., After Hours, Airplane!, Aliens)
- pizza: 1 before (Mystic Pizza), 80 after (Mystic Pizza, Back to the Future Part II, Bad Boys, Beverly Hills Cop)

Also: gangsters and mafai give the same 29 as mafia; Shirley finds Airplane! first; dude finds Lebowski.

Checks: npm test pass (new tests/search.test.cjs, 24 ms a query). check-browser pass at 390 and 1280. A live run at 390 and 1280: finder and store results, try chips, no sideways scroll, no page errors. check-phone-fit (12 films) pass. check-store-taps pass. The service worker only registers on https, so the offline path was checked by code (same store as dish-names), not live.

Not covered: cast and directors (no cast data). Within a tier, order is strength then A to Z (no popularity data), so date night starts with 13 Going on 30.

Josh's queue after this: deploy on his go, then the four TMNT menu rebuilds and the finger-flick wheel.

Deployed on Josh's go: Publish site run 43667340200 passed. Runs 43666590568, 43666652973 and 43666869659 failed at GitHub's deploy step ("No artifacts named github-pages"; the upload itself worked, GitHub status all green). Waiting 5 minutes and starting a fresh run fixed it. search.js, the index, app.js, index.html, films.js and sw.js match main byte for byte live.

## 15 Nov, Match night review

Independent review of Match night (match.js, scripts/build-match.cjs, the room functions), all 14 findings fixed on fix/match-review and deployed on Josh's go: main fast-forwarded to 693479b, Publish site run 43672673482 passed, match.js, app.js, data/match-deck.json, index.html and sw.js match main byte for byte live.
- Room writes (swipe, undo, pick) go through a queue that keeps order and retries until they land. Coming back to Match it restarts the room check; checks pause while the page is hidden.
- Card backs follow Vegetarian, No alcohol and Kids mode: deck entries carry dx (veg, af, veg_af dish lists) and k.an (alcohol-free drink), built with the same rules as dietDish. Fallback menu drinks are now flagged for alcohol.
- Pass the phone is saved in sessionStorage (rd-match) and survives a reload; a finished night doesn't reopen Match it.
- Rooms take two phones: match_join(code, dev) keeps the joiner's phone id (column joiner, migration match_night_two_players, applied live). The page's phone id is localStorage rd-dev.
- Room link always points at https://reeldinner.com/ (the app's own address can't be shared).
- The 18 one-off layout films have no recipe lines for their teaser dishes, so their vegetarian lists go by dish name.

## 15 Nov, Match night: Just me

Third way to play in Match it (Pass the phone, Just me, Room code). One person swipes; keeps go on the real wheel (decider takes up to 8, spinForce.pair any length) and the marquee reveal. localStorage rd-solo keeps the shortlist (kept, not yet picked, max 60) and every film swiped, so decks don't repeat until a vibe runs short, then it laps. Spin my shortlist on the start screen; the picked film leaves the shortlist. Deployed on Josh's go: main fast-forwarded to 88bc851, Publish site run 43673380451 passed, changed files match main live.

## 15 Nov, 11:40am to 3:30pm: TMNT rebuild, finger-flick wheel, wider search (branch fix/tmnt-rebuild, not live)

TMNT (fresh independent review first: 1990 8.0, II 7.0, III 5.5, Mutant Mayhem 5.5; re-review after the rebuild 9.0, 9.0, 9.2, 8.8, then its fixes done). Josh picked the venues: III Mitsu's village teahouse, Mutant Mayhem Superfly's ship on Staten Island. Facts from Wikipedia plots and Wikiquote (raw pages). TMDB pages (themoviedb.org/movie/<id>/images/backdrops and posters?image_language=ja) list still paths without the API key.
- Dishes: one source, /tmp/tmnt/dishes.py (not in repo) wrote films.json, recipes2, recipes, the 1990 edition and diet notes. No repeats across the four (pinwheels only 1990, guac and kiwi slush only II, chilli crisp only 1990).
- 1990 (lair): ticket now true to the film (122⅛, $13 tab, $10 paid, 2 min late, Mikey's "never pay full price for late pizza" line), Splinter's "I have always liked... Cowabunga" card replaces the invented April quote, Cowabunga Pie, Sensei's Burrata, White Pie, label 4 gone. Kit prop 122 1/8.
- II (fmtOoze rewritten, 1344x960): Lucky 4 as a 1991 Japanese chirashi flyer around the real Japanese release poster (/1eE2MHRQ8ynVzFWCssPESnqwZfy.jpg), red sun, ニンジャピザ with Mikey's ninja pizza line, TGRI last canister, Vanilla Ice "Ninja Rap" club panel (no lyrics: "Go Ninja Go" is the song's hook and can't be printed), Splinter's Ninja Rap newspaper still, Keno's delivery ticket. TCRI key fixed to TGRI. New dishes: antidote doughnuts (the film's donut trick), dandelion salad, City Hall station subs, Keno's delivery pie.
- III (new fmtTeahouse, 1344x1056): The Village Teahouse, noren, wooden menu tags with kanji and mon prices, washi bill of fare, no pizza (notice: ask again in about 400 years), Walker, Yoshi, honour guard stills. Removed from film-format, film-flavour and film-house; kit-flavour added.
- Mutant Mayhem (new fmtShipyard, 1344x1056): Superfly's ship, tonight's spread on a TCRI crate sheet, house rules, gang stills. Same data moves as III.
- Fonts: Noto Sans JP 900, Noto Serif JP 900, Space Grotesk bundled with fetch-fonts (it also refreshed a few other families' files and the CJK subsets).
- Vegetarian and No alcohol: diet text pairs swap printed names and lines for meat dishes on all four (checked: no meat words on the veg cards).

Finger-flick wheel (app.js after the Spin button binding): drag the wheel by hand; let go fast and it spins. Finger speed sets strength (350 px/s starts, 3000 px/s full): 2 to 10 turns, 3.4 to 8.2 seconds, either direction. Bound to .wheel-wrap (the pointer image sits on top; its native drag is blocked). touch-action pan-y, so phones still scroll on vertical swipes and spin on sideways flicks. A flick never triggers the tap-to-skip. Button and keyboard spins unchanged.

Wider search: data/search-words.json (built by build-data from each film's description, tagline, aisle, genres and theme; fetched on the first search, cached offline by sw.js) plus SEARCH_GROUPS in app.js. Mafia, mob, gangster and crime family all find the same 55 films. Video store shows "Search results" (titles) then "Also about ..." (topic); quick find lists title hits first.

Checks: npm test pass. check-print-text on the four: pass. planCard against a worktree of main, no switch, Vegetarian and No alcohol: identical on the other 896; only the four TMNT films differ (new dishes).

Not deployed. Next: Josh's go to merge fix/tmnt-rebuild into main and run Publish site.

Josh's verdict, 15 Nov 12:30pm: the 1990, II and III menu cards score 4 to 5 out of 10 on quality and design. He doesn't like the II card at all, and none of the redo ideas offered (Japanese poster, old Lucky 4 card fixed, pizza box lid, club flyer) were good enough. Mutant Mayhem was not called out. Keep the dish and recipe data, the facts and the venues. Redesign the three cards to a far higher standard (benchmark: the Jurassic Park menu he set as the standard, The Big Lebowski Star Lanes). Show him design mockups before building. The review agent's 9.0 scores did not match his eye, so judge against his benchmark, not the agent.

## 15 Nov, 12:35pm to 1:40pm: TMNT 1990, II, III redesign, mockups approved (branch fix/tmnt-rebuild, not live)

Josh rejected code-drawn mockups (flat, "child like") and AI-painted scene art ("AI slop"; Canva credits used on two test images, not used anywhere). Direction he locked: each card built around one iconic real TMDB frame, full bleed, with an authentic 90s printed piece on top, plus film Easter eggs and fun. He approved all three. Mutant Mayhem unchanged.
- Mockups, PNGs and a render script: wip/tmnt-redesign/ (1990-takeaway, ii-door-hangers, iii-washi-fold; img.json maps {a06hi} style keys to TMDB stills, "hi" = original size). Render: NODE_PATH=$(npm root -g) MNS_BROWSER=/usr/bin/google-chrome node wip/tmnt-redesign/render.cjs 1990-takeaway ii-door-hangers iii-washi-fold
- 1990 (1344x1056): poster frame a06 (/vVDPB2bU5qFpjI6xx9DipgfRfT0.jpg) full bleed, turtles peek over a Corner Grate tri-fold takeaway menu laid across the street. Checkerboard trim, FREE DELIVERY starburst, 30 min stamp, stapled ticket, counter still a37 as a print (caption "Pick-up at the counter", it is the pizza counter, not April's). Easter eggs: Foot Clan not delivered to, Channel 3 press pass (April), lost sai in the subway (Raph), late pizza coupon at 122⅛, hockey masks, "cheese shredded by hand, no relation".
- II (1344x1056): b00 ooze canister frame on black, left; Lucky 4 as two 90s door hangers (front: clover "4" in turtle colours, KENO DELIVERS burst, doughnut coupon not valid for Tokka or Rahzar, City Hall station special, Keno's note; back: full menu, fine print "not responsible for mutations", no super-sized pies for Super Shredder, Prof. Jordan Perry eats free).
- III (1344x1056): c38 red sun riders frame, left; four-panel folding washi bill of fare, vermilion seals and mon chips. Easter eggs: "guests from far away welcome, even green ones", Walker's men not served, muskets left at the gate, do not touch the sceptre, pizza in about 400 years.
- Same dishes, prices, notes and quotes as the current cards. No lyrics.
Next: build the three as formats (replace lair, ooze, teahouse renders), keep diet swaps (Vegetarian, No alcohol), fit notes so check-print-text passes, then npm test and planCard against a worktree of main. Deploy only on Josh's go (includes the flick wheel and wider search already on this branch).

## 15 Nov, 1:10pm to 2:30pm: TMNT 1990, II, III built from the approved mockups (branch fix/tmnt-rebuild, not live)

The three mockups in wip/tmnt-redesign/ are now the real cards. Same renderer names and keys (fmtLair, fmtOoze, fmtTeahouse), so FMT_INDEX is unchanged. Each is one 1344x1056 face (355.6 x 279.4 mm); the 1990 card was two 1344x816 faces. Mutant Mayhem unchanged.
- Spec: each film keeps brand, phoneTitle, tag and groups (the phone menu and planCard read those); everything the card prints is in spec.layout. The old per-card fields (art, jposter, can, club, tags, billHead, stills and the rest) are gone. The 1990 card's house extras (plain cheese, white pie, garlic knots, lemon ice, fountain soda, milk) and prices live in layout rows.
- Layout rows name a dish by {k: dish key}, never by a bare string: the diet swaps rewrite every string in the spec, so "Charcoal chicken skewers with tare" became a key that matched nothing on Vegetarian.
- Dish names print from the unswapped spec (FMT_FILMS) and the page's diet swap runs once over the finished card. Printing the swapped spec doubled the II pair ("Veggie Veggie Pizza Bagels"). Any FMT card that prints spec names after dietSpec has the same risk with a pair whose new wording contains the old.
- Hero frames at w1280, small stills at w780 (TMDB). 1990 hero is a06 = /o791F32WIPXKaX77ULeUG3Xt4Xd.jpg (the entry above said vVDPB2..., that is a01; the mockup HTML used a06). II hero /8VGaEXbTOGeWGW7IvzOf1j2rjet.jpg, III hero /wr1DSGyCUU1yre2NZJPEf4xDa8E.jpg.
- Ported for print: no CSS masks (the door hanger hole is a black disc, the III hero fades with gradients), no drop-shadow filters (box-shadow on the menu, hangers and fold), no writing-mode (茶屋 is two stacked lines), pseudo-elements are real elements, noise layers carry data-pblend.
- Give-way for longer diet wording: II's menu gaps shrink (flex spacers), III's photos shrink (flex 0 1, max height as the mockup). Vegetarian plus No alcohol fits on all three.
- Matched the mockups on two small points: Keno's note prints "Pd. in full. Keno" (no dash), and the City Hall subs note on the card is "Mikey found the old subway station." (the coupon already says "Perfect hideout"). Splinter's quote uses the narrow optical size so it stays on one line.
- Fonts: 1990 Fraunces (SOFT 100), Archivo Narrow, Kalam; II Titan One, Archivo Narrow, Kalam, Fraunces; III Shippori Mincho B1, Cormorant Garamond, Yuji Syuku. fetch-fonts.cjs now counts Shippori Mincho and Yuji families as Japanese (they have no JP in the name, so only Latin was fetched and 茶屋 printed in a system font). Noto Sans JP and Noto Serif JP are no longer used and were dropped; a few other families' files refreshed. Phone colours follow the new cards.

Checks: check-print-text on the three, plain and with Vegetarian plus No alcohol: pass. check-phone-fit on the three: pass. npm test pass. planCard against a worktree of main (7f726f8e), no switch, Vegetarian and No alcohol: identical on the other 896, only the four TMNT films differ (the dish changes from the entry before). build-data restamped index.html and sw.js.

Main moved while this branch was open: 37f6981f put a different wider film search live (search.js, data/search-index.json, data/search-terms.json) and 7f726f8e added Match night. This branch has its own earlier wider search (data/search-words.json, SEARCH_GROUPS in app.js). Merging needs a decision on which search stays before Publish site.

Not deployed. Next: Josh's go, then merge and Publish site.

Josh, 1:37pm: the 1990 counter still was "the most uniconic picture", and he wants enough gags and Easter eggs. Done:
- 1990 print is now the four brothers together in the lair (a11, /afWHvJLROkw2oXKxxHhL7XCvopV.jpg), caption "Our regulars. Four pies a night, all down the same grate."
- New gags. 1990: "Garbage truck pick-ups on Thursdays. Shredder, take note." under the hours box; fine print adds Casey's sports bag (cricket bat too) and "Not liable for skylights". II: DELIVERY ZONES strip on the front hanger (April's flat, Old City Hall station, the club after the rap), shakes "or someone cries for Mama", fine print "Splinter tells one joke per order. He made a funny." III: house rules add the honour guards in New York with Casey Jones.
- Checks after: check-print-text plain and Vegetarian plus No alcohol pass, npm test pass. Dishes unchanged, so planCard is as above.
- Deploy decision (Josh, 2:35pm): keep main's live search; drop this branch's older search (data/search-words.json, SEARCH_GROUPS, topicTerms and topicHit in app.js, the words step in build-data, search-words in sw.js FILM_RX) when merging. Merge conflicts: app.js (spin() needs both window.spinForce from Match night and the flick wheel's opt), index.html (stamps and the search label: keep main's), films.js, build-data.cjs, sw.js, HANDOFF. Rerun build-data after.

## 15 Nov, 1:45pm to 3:30pm: fix/tmnt-rebuild merged into main and published

Josh's go at 1:43pm, keeping main's search. Merge commit on top of 610c3bec: main's search.js and search-index.json stay; data/search-words.json, SEARCH_GROUPS, topicTerms and topicHit dropped. spin(opt) takes the flick's power and direction and still honours window.spinForce (Match night); a forced spin lands on its film. fetch-fonts and build-data rerun on the merged tree.
Checks: npm test pass. check-browser pass. planCard against main 610c3bec, no switch, Vegetarian and No alcohol: only the four TMNT films differ. check-print-text on all 900: one fail, Weird Science (1985) cue overlap ("Wyatt's parents are away." over "Showtime cue"). It fails on main without this merge too and flips between pass and fail run to run, so it is already live and timing-dependent. Fix next.

Deployed on Josh's go: Publish site run 43678048475 passed. The three TMNT format files, app.js, index.html and formats-core.js match main byte for byte live.

## 15 Nov, 2:50pm to 3:40pm: Weird Science print fix (merged into main and published)

Cause: the prom layout sized its menu block (domH) before its web fonts had loaded. The app awaits MENU_FORMATS[fmt].ready before it renders, but prom never set one, so the fit sometimes measured fallback metrics (menu 523px) and the real faces then grew it to 656px in a 604px block, over the showtime cue. Timing, not content.
Fix: menu-formats/prom.js now sets MENU_FORMATS.prom.ready (stylesheet loaded, every face in its href loaded, then fonts.ready), the same pattern as bartab. No design change. build-data rerun: only the films.js LIB_VER stamp, index.html and sw.js versions moved.
Checks: check-print-text on Weird Science 5 runs, 5 pass (3 of 3 failed before). All 18 prom films pass. npm test pass.
Deployed on Josh's go: fast-forward merge to main 88a5057, Publish site run 43678876572 passed. Live prom.js and films.js LIB_VER match main byte for byte.

## 15 Nov, 4:10pm to 5:55pm: print faults from the morning rescore (merged into main and published)

All 30 flagged films re-shot (FORCE=1 audit-extract). Already fine: 13 Going on 30 (today's prom fonts fix), Animal House cupcake note, Footloose footer, Captain America's dark still.
Fixed:
- Creed II stamp read "NO EXCUSE": motel postmark letters sat on the stamp photo and vanished on a dark one. The postmark moves left until its letters clear the photo (right 134), never past 296 from the edge (menu column).
- Dreamgirls VIP pass "DETROIT THEATRE TALENT NIG...": club venue line tightens its letter spacing, then takes two lines, instead of an ellipsis.
- Hocus Pocus 2 ticket cut at "sunrise": prom ticket now measured with domH (real fonts, border-box sizes): closing line goes, then prop lines 14px, then title down to 16px.
- Money Train guest check and caption over the footer (hand-built lasttrain in formats.js): check 118px tall at top 337, tighter rows, stamp moved; photo 96px tall.
- Reservoir Dogs: page 2 caption now film-flavour "caption" ("The warehouse, while they wait for Joe."); page 3 illustrated art swapped for a real still (still-pick).
- The Fly: Veronica's badge photo was the Brundlefly. still-pick puts a Veronica still second (lab's ID photo is stills[1]).
- Dark photos: still-pick swaps the frame's still for Collateral (strip, slot 6), Knocked Up (strip, slot 5) and Eternals (back photo, slot 3).
- Notes starting lower case (Tango & Cash, Pirates 5, Eternals): canteen, bartab and galley capitalise a note's first letter.
- "?." and "!." (Winter Soldier "get out?.", Oliver!., Man of Steel, Bill & Ted, Predator, The Menu, Flash Gordon and others): app.js libStops drops the stop.
Not changed, design calls for Josh: logo shown twice where the poster carries the title (bartab, lab, galley, kiosk); campfire quotes signed with the film logo (the 11 Nov rollout, every campfire film); layouts that never print the showtime cue (stadium, airline, motel, precinct, pub and most of banquet, hotel, lab); empty gaps on short menus (Karate Kid, Oz page 2, Wish, Mother's Day, Collateral back).
Checks: check-print-text on all 177 films of motel, club, prom, canteen, bartab, galley plus the hand-picked films: pass (Money Train needed one more 5px nudge, then 3 of 3 pass). npm test pass. check-browser pass.
Deployed on Josh's go: fast-forward merge to main 213ae95, Publish site run 43686425669 passed. app.js, films.js, formats/lasttrain.js and the six changed layout files match main byte for byte live.
## 15 Nov, 12:20pm to 2:00pm: Match night built, next 100 films started (branch feature/match-night, NOT deployed; start here in the next chat)

Josh's plan doc: "Reel Dinner: next 100 films and Match night plan" (https://claude.ai/artifact/CLgBGTxk9QvUuQRwJ2taMi). All decisions locked there.

Match night (done, tested):
- match.js (loads after app.js, uses its globals). Spin it / Match it tabs above the wheel (#modeSpin, #modeMatch, #matchPanel). body.matching hides the wheel, controls and the sticky spin bar.
- Vibes: Comedy, Horror, Family, Date night, Action, Surprise me. 20 cards. Tap flips poster to teaser (venue, 3 dishes, house drink, film colours). Swipe, buttons, undo, arrow keys.
- Decks: data/match-deck.json from scripts/build-match.cjs (build-data runs it, DATA_V.match stamps it, sw.js keeps it offline). Only films with no open fact lines and vibe 3.5 or better (759 now). Dishes come from audit/cards so the teaser matches what prints. Kids mode deals kid-safe only; offline deals saved menus only.
- Pass the phone: player two gets the same 20 in another order; first shared keep shows the marquee reveal (Open the menu, Keep swiping for a backup).
- No match: both lists, each picks from the other's; the real wheel spins with the two picks on alternate wedges (window.spinForce hook in spin(), app.js). If one person kept nothing, they pick one from the other's list and it wins.
- Room code: Reel Dinner Supabase (zpcgxupmclkxbzikdnfb), functions match_create, match_join, match_swipe, match_unswipe, match_pick, match_state; tables locked (RLS, no policies); rooms wipe after 12 hours (pg_cron hourly plus cleanup on create). Record in supabase/match-night.sql. Polls every 2s. Both phones get the same decider result (hash of code and picks). ?match=CODE links open the join.
- Tests: tests/match.test.cjs. check-browser passes. Josh has not seen it live; deploy only on his go.

Next 100 films (1 of 100 written):
- wip/next100/: plan.json (the 100, with layout, era, tone, theme, venue lead), tmdb.json, BRIEF.md (how to write one; read it first), mk.py (source file to pack), pack.py (put, keeps file layouts, adds house lines and the poster rollout row), src/ and packs/.
- TMDB ids, posters, stills, ratings, trailers, where to watch and genres merged for all 100 (scripts/new_films_tmdb.py takes NEWFILMS_DIR). TMDB key at ~/.tmdb_key and ~/.secrets/tmdb_key, never commit.
- Layouts logged in Josh's sheet "Reel Dinner film layouts" (https://claude.ai/artifact/CUZSJL6Gy92dKmd2DTNxz4), Films rows 902 to 1001.
- Pilot: Good Will Hunting (1997), pub, L Street Tavern, in films.json (901 films), self-audited 4.0. Needs an independent pass with batch 1.
- Next: the other 99 in batches of 10, plan.json order (skip Good Will Hunting). Counts that say 900 change only when all 100 are in.

15 Nov, 1:00pm: Match night deployed on Josh's go (main 7f726f8, Publish site run 43670143188 passed, live files checked). main does NOT have the next-100 work; feature/match-night does.
Round 1 of the menus running as three writer agents (Josh chose agent teams), each in its own worktree: /home/claude/wt-r1a (next100/r1a, films 1 to 10 of plan.json skipping Good Will Hunting), wt-r1b (11 to 20), wt-r1c (21 to 30). When they finish: copy each worktree's wip/next100/src, packs and notes into feature/match-night, re-run pack.py put for all (do not merge their data files), build, check-print-text, audit-extract, then an independent checker writes audit/results. Worktrees are local to this session; if it's gone, re-run the round from plan.json.

## 15 Nov, 3:30pm: round 1 of the next 100 done (branch feature/match-night, NOT deployed; start here in the next chat)

- Josh's call: agent teams for the menus (3 writers of 10 per round, then independent checkers, then a fixer, then a rescore). Agent worktree isolation is blocked in this setup: make worktrees by hand (git worktree add -b next100/r2a /home/claude/wt-r2a feature/match-night) and point each writer at its own; merge with `bash wip/next100/merge-round.sh <worktrees>` (it rebuilds packs from source and puts them here; never merge their data files; copy any data/still-block.json entry by hand).
- 931 films on the branch: the pilot plus plan.json films 1 to 30 (skipping Good Will Hunting). All audited by independent checkers; results in audit/results.
- Fixed and ticked: checker 1's list (12 films, commit e8c3fde). Twins moved to Sun God Lodge, Taos. Those 12 still need a vibe RESCORE by someone who didn't fix them (vibe.reworked set; Twins 3.0, Bruce 3.2, Me Myself & Irene 3.2, Bring It On 3.4, Mary 3.4 were under 3.5).
- NOT fixed yet: checker 2's list in wip/next100/round1-fixes.md (First Blood two lines, Memento cue, Gone in 60 Seconds under 3.5, small items).
- Match night deck now 781 (new films join as they pass).
- Writers' lesson (add to briefs): layouts cut a film line at the first comma, full stop or joining word when tight, so "Jr." and "Sr." get chopped; reword. Some faces print names only, so jokes must live in dish names too.
- Next: fix checker 2's list, rescore the 13 reworked, then round 2 (plan.json films 31 to 60) the same way. Sheet rows 902 to 1001 track venues.

## 15 Nov, 4:15pm: round 2 written and merged, checking under way (branch feature/match-night, NOT deployed)

- Checker 2's round 1 list fixed (f41534e). The 13 reworked round 1 menus rescored twice; 28 of 30 round 1 films plus the pilot are Approved in the sheet. Gone in 60 Seconds, Mary and Twins sat at 3.4 and got a third fix pass (825df1f, vibe "changed3", done false): rescore them with round 2.
- 960 films on the branch: round 2 (plan.json 31 to 60, 29 films) merged in three batches (9875acc, 81f7d55, ab6f0e7).
- BUG FOUND AND FIXED (0acfa69): merge-round.sh used to copy every src file from a worktree, so stale copies overwrote fixes made in the main checkout after the worktree branched. It now copies only files the worktree changed since its merge-base. Still entries: copy with /home/claude/tools/mergestills.py <worktree> (also limited to changed films; not in the repo, recreate if the session is gone: it merges data/still-block.json and still-pick.json entries for the worktree's changed films).
- Checking: batch B (Monster Squad to Gran Torino) checked, 1 wrong line, Monster Squad and Gran Torino at 3.4; fixer running in /home/claude/wt-f2b (branch next100/f2b), it ticks results in the main checkout. Batches A and C checkers running.
- Round 3 (plan.json 61 to 90) writers started in /home/claude/wt-r3a, r3b, r3c and stopped at the 5-hour usage limit; resume them or rerun from plan.json.
- Banquet layout: venue title now has word-spacing .12em (fixes "PrinceJohn's"). Logos blocked: Bruce Almighty, Nutty Professor, Critters.
- Writer briefs: /home/claude/prompts (writer.md, checker.md, fixer.md). Lessons added: never invent venue names, family filter rewrites "Cocktail"/"Stout", themed dishes claim scenes not food, no stub food lines.
- Usage: 7 agents at once hit the 5-hour limit at 3:45pm. Run at most 3 or 4 at a time.

## 15 Nov, 6:30pm: all 100 written (1,000 films on feature/match-night, NOT deployed)

- Rounds 2 and 3 written, checked, fixed and rescored. Match night 846. Round 4 (plan.json 91 to 100, The Bodyguard to Edward Scissorhands) merged at 5db436e; independent checker running; then fixer, rescore, sheet rows 992 to 1001.
- Left under 3.5 (out of Match night by design): There's Something About Mary 3.4 (Josh chose to leave it on the prom layout), She's All That 3.4 (generic prom card after two passes).
- Josh's call: The Flintstones venue is RocDonald's (it is in the film).
- Counts now say 1,000 (index.html meta x3, support.html, docs/STORE-LISTING.md; alcohol 720 of 1,000 and horror 85 recounted by script).
- Optional per-film layout settings added today (other films unchanged): banquet title word-spacing (all banquet films), tiki look.see, kiosk strip/forecast/titleMax, placemat and truck panelStill, hotel caption, flavour.year on banquet/tavern/canteen, diningcar priceEgg, home stamp.
- Merge tools: wip/next100/merge-round.sh copies only src/notes a worktree changed since its merge-base. Layout file changes in a fix worktree are NOT merged by the script: diff menu-formats against the merge-base and copy by hand if main has not changed that file. /home/claude/tools/mergestills.py <wt> copies still-block/still-pick entries the worktree changed (session-local; recreate if gone).
- Layouts print the release year in stamps by default; set the story year per film where it differs (year, stamp or words).
- Sheet "Reel Dinner film layouts" updated to rev 32 (rows 902 to 991 Approved except Mary and She's All That). Live layout column stays blank until deploy.
- Next: finish round 4 (check, fix, rescore, sheet), full tests incl. prices, then wait for Josh's "deploy".

## 15 Nov, 6:45pm: next 100 finished (1,000 films, NOT deployed)

- Round 4 checked: 1 wrong, 2 unsure, all fixed by the lead (Notebook summer 1947, League "Tonight at the park:", Edward stamp AVON CALLING and magnet EDWARD). All 10 pass. Match night 856.
- 98 of the 100 Approved in the sheet (rev 33). Out of Match night: There's Something About Mary 3.4 (Josh: leave it) and She's All That 3.4.
- All tests pass including prices. Waiting on Josh's "deploy". Deploy note: main does NOT have this work; merge feature/match-night into main, then the Publish site run. Live layout column in the sheet gets filled on deploy.

## 15 Nov, 6:55pm: next 100 deployed, 998 live (main 4b2ad1af, Publish site run 43696485013 passed)

- Josh said deploy the rest. feature/match-night merged into main (main had moved: TMNT cards, Just me, print faults; conflicts were generated files plus films/dish-names/dish-notes/still-pick, merged per film three ways, no clashes).
- Held back on main only: There's Something About Mary (1998) and She's All That (1999), removed from the live data (films, keyed data, stills, series, rollout, per-film files). Copy says 998 films (index.html meta x3, support.html). docs/STORE-LISTING.md still says 1,000.
- Both are being rebuilt as own menus from Josh's approved Canva redesigns (Canva designs DAHa-Dj2qqU and DAHa-JbZm8g; PNGs in wip/next100/canva/) in worktree next100/own. When they pass: merge into feature/match-night, then into main, put both films back (merging restores them; check the removal commit doesn't win), set copy back to 1,000, deploy on Josh's go.
- Live checked: index says 998 films, search index 998 films, The Flintstones card data live with RocDonald's. Sheet rev 34: Live layout filled for rows 902 to 1001 except 917 and 991.

## 15 Nov, 7:20pm: all 1,000 live (own menus for There's Something About Mary and She's All That)

- Josh: "Deploy when ready". Own menus (fmtNowShowing, fmtSeniorProm in formats.js, from his Canva redesigns) merged into main; the two held-back films put back; copy back to 1,000. Independent check: no fact issues; Mary 3.6 (in Match night), She's All That 3.4 (live, not in Match night; checker felt the stars and stripes read a bit Fourth of July).

## 15 Nov, 7:25pm: She's All That recolour (branch fix/shes-all-that-colours, not deployed)

- Josh picked "poster colours" for the 3.4 Fourth of July note: fmtSeniorProm now uses the poster's purple (#6b2d86) and orange (#d4560b), gold four-point sparkles (two squashed diamonds; the PDF export ignores clip-path) in place of silver stars. Layout unchanged from his Canva design. Phone palette matches. Tests pass.
- Two wording tweaks: falafel note now 'Laney in the falafel hat' (formats.js spec, data/films.json, data/recipes), Senior Year box now ends 'Taylor could win it in fluorescent lighting' (was the foghorn, already in Drinks).
- Independent re-score: 3.6 (world 4, moments 4, food 3, tone 3, look 4), flat false, now in the Match deck. Old 'back face prices' note no longer applies (one face, no prices on prep).
- Prep sheet missing the meatball subs is by design (cook 5). Prep sheet is still pink and navy: it takes its colours from the film's theme ('teen' in STY), not film-palette.json, so changing it means changing the theme. Not done.
- To do: merge to main and deploy on Josh's go. STORE-LISTING already says 1,000. feature/match-night untouched.

## 15 Nov, 7:32pm: She's All That recolour deployed (main 7969495, Publish site run 43699648457 passed)

- Josh said deploy. fix/shes-all-that-colours fast-forwarded into main. Live check: formats/seniorprom.js serves the purple palette, match-deck.json includes She's All That. Prep sheet still pink and navy ('teen' theme), left as is.

## 15 Nov, 5:10pm to 7:00pm: the four design calls from the print fault entry (branch design/four-calls, not live)

Josh went through the four "design calls for Josh" one at a time from before and after mockups (real renders, wip/design-calls/: mock.cjs renders a face and runs a patch on it, pair.py builds the before and after sheet; call1 to call4 jpgs are what he approved).
- Call 1, logo shown twice: approved. bartab, lab, galley, kiosk: under a poster (which carries the title) the logo plate goes. bartab shows the Top Gun "Now showing, year" bar on every poster card; lab drops the plaque and the side column moves up; galley drops the logo box and "Now showing, year" moves up under the spec table; kiosk poster mode drops the board's logo plate. Flavour logoPanel:true keeps the logo for a poster with no title (none needed: all 113 posters checked by eye). Top Gun's old logoPanel:false is now redundant, harmless.
- Call 2, campfire quotes signed with the logo: approved for every campfire film, E.T. included. The quote is signed in handwriting with note.by (the character who says it); stillStrip sig "full"/"name" and sh no longer matter for the signature.
- Call 3, showtime cue: approved. stadium: "On the big screen" ticker under the scoreboard in the board's lights. airline: "Cabin crew cue:" opens the fine print, which grows by a line (menu box bottom 150, fine print 118 tall). motel: "Note from the desk" at the foot of the message side (column 24px taller). precinct: Showtime row in the case file after On file. pub: a compact "Showtime:" line (NC 2) is tried before the cue gives its room (NC 1); Hot Fuzz and Red Dog still drop it, their boards are full and notes come first. hotel: "Wake-up call" under the front desk note, takes the place of the Dial 0 line (30 of 30 print it). banquet already printed it on all 35 (the 8 Nov count was wrong); lab now prints it on all 32 with the logo plaque gone.
- Call 4, gaps on short menus: approved for kiosk only. The size search tries up to 1.5x (was 1.17) with two-line notes, so a short menu fills its board (Karate Kid). Oz page 2 (banquet) and the Collateral back (dining car) gained only 8 to 13% in the mockup before notes cut, so Josh left them. Wish no longer has a gap; Mother's Day only small gaps in the side column.
Noticed, not changed: hotel, banquet and pub also print the logo twice (poster plus plaque), same pattern as call 1. Paranormal Activity's motel stamp prints blank.
Rebased onto main 9efc9a2 (the next 100 films, then Mary and She's All That, landed mid-session; those two are hand-built and untouched): 30 new films use the changed layouts. Checks: check-print-text on all 295 films of bartab, lab, galley, kiosk, campfire, stadium, airline, motel, precinct, pub, hotel: pass. npm test pass. check-browser pass. Generated files rebuilt with build-data.
Deployed on Josh's go: fast-forward merge to main fb434e4, Publish site run 43700462314 passed. The 11 changed layout files and films.js match main byte for byte live.

## 15 Nov, 7:45pm to 8:30pm: calls 5 and 6, logo twice on hotel, banquet, pub and the blank motel stamp (live)

From the "Noticed, not changed" line above. Before and after mockups from wip/design-calls/mock.cjs (c5-*.js, c6-stamp.js patches; call5 and call6 jpgs are what Josh approved).
- Call 5, logo twice: approved for all three. Flavour logoPanel:true keeps the logo for a poster with no title, same as call 1.
  - hotel: under a poster the logo plaque goes; the front desk note moves up to 1004 (322 tall, was 196) headed "In your suite, year".
  - banquet: under a poster the logo panel goes; "Now showing, year" heads the side column and the toasts start at 24px (fit shrinks them).
  - pub: in poster mode the logo plate goes and the raffle ticket (Bush Tour Pass etc.) moves under the poster in its place, when it fits above the fine print; the pinned note gets the right column to itself and the board's grow-down test no longer reserves the ticket's 170px. All 9 pub films put the ticket under the poster. Hot Fuzz now keeps its showtime line.
- Call 6, motel stamp: Paranormal Activity has one still, already on the front, so the no-photo-twice pass (app.js libPhotoPass step 3) hid the stamp photo. The stamp now carries a [data-nophoto] type stand-in (initials, "Air mail", house colour) and the pass shows it instead of blanking the frame. Any frame can use [data-nophoto] the same way.
Noticed, not changed: motel's front also prints the logo plate over a poster that carries the title (Paranormal Activity), same pattern.
Checks: check-print-text on all 97 films of hotel, banquet, pub, motel: pass. npm test pass. check-browser pass (one earlier run timed out waiting for #viewWheelBtn, two reruns passed). Generated files rebuilt with build-data. Spot check by eye: all 9 pub, 4 hotel, 4 banquet.
Deployed on Josh's go: fast-forward merge to main 6df2578, Publish site run 43702882095 passed. hotel, banquet, pub, motel, app.js and films.js match main byte for byte live.
## 15 Nov, 8:40pm: Google film pages built on feat/seo-film-pages (not deployed)

- Branch feat/seo-film-pages (off main 9efc9a2), pushed. Waiting on Josh's deploy word: fast-forward into main, then `gh workflow run pages.yml --ref main`.
- scripts/build-seo.cjs (runs at the end of build-data.cjs) writes menu/<slug>/index.html for every film, menu/index.html (A to Z, theme and genre chips), menu/theme/<theme>/ (25), menu/genre/<genre>/ (17), sitemap.xml (1,044 URLs) and robots.txt. Pages for films that leave films.json are removed.
- Each film page: title "<Film> (<year>) movie night dinner menu | Reel Dinner", meta description under 160, TMDB poster, the printed menu preview, the r2 cook set as text (note, prep and cook times, make ahead, ingredients and steps for 4 in a details block), serve cue, 8 same-theme films, genre links, JSON-LD (WebPage, Movie, BreadcrumbList, ItemList of Recipe). Button goes to /?film=<id>.
- scripts/render-previews.cjs renders assets/menu-previews/<slug>.jpg from the real app (about 28 min for all 1,000 at WORKERS=5; 64 MB). Run it for new films: `node scripts/render-previews.cjs` does only the missing ones, then build-data. `--wide` redoes spreads and strips. Previews are left out of the phone app build (build-app.cjs).
- index.html footer: "All 1,000 film menus" link to /menu/, hidden in app mode (.reel-app).
- tests/seo-pages.test.cjs checks every page, sitemap entry, index link, canonical, description, button, Recipe data and no em dashes. All tests and check-browser pass.
- Next: deploy on Josh's word, then Google Search Console (Domain property via a DNS TXT record at VentraIP, then submit https://reeldinner.com/sitemap.xml).

## 15 Nov, 9:20pm: film pages merged with main, previews re-rendered (not deployed)

- main had moved on (design calls 1 to 6 live), so feat/seo-film-pages now carries a merge of main 56e0b82 (only HANDOFF clashed, both sections kept). Deploy is still a fast-forward of main to this branch.
- Josh picked "re-render all, then deploy": all 1,000 previews redone with `--all` (24 min at WORKERS=6) so they show the new hotel, banquet, pub, kiosk, campfire, motel and showtime layouts. build-data rerun: 1,044 URLs, 1,000 with a preview. Bruce Almighty is now a three-page strip.
- npm test and check-browser pass. Spot checked Hot Fuzz, Karate Kid, E.T., Paranormal Activity, Bruce Almighty by eye.

## 15 Nov, 8:20pm: call 7, motel logo twice (live)

Josh approved from call7-motel.jpg (mock.cjs with a-hide.js). motel posterFront: the logo plate goes (both the flow plate and the multi layout's plate over the still strip); the name panel moves up and the scene snapshot grows into the room. Flavour logoPanel:true keeps the plate for a poster with no title. All 15 motel posters checked by eye: every one carries its title.
Checks: check-print-text on all 15 motel films: pass. npm test pass. check-browser pass. Generated files rebuilt with build-data.
Deployed on Josh's go: fast-forward merge to main 77eb584, Publish site run 43704302735 passed. motel.js and films.js match main byte for byte live.

## 15 Nov, 8:40pm: GoatCounter visit counter (live)

Josh asked how he'd know if he's getting traffic. GitHub Pages has no visitor stats and the site had no counter. He signed up at GoatCounter (account reeldinner, dashboard reeldinner.goatcounter.com).
- index.html: the reel-boot script's website branch (not the app, not ?app=1) loads gc.zgo.at/count.js with data-goatcounter https://reeldinner.goatcounter.com/count, only when the hostname is reeldinner.com, so local test runs and the app never count.
- privacy.html: the short version no longer says "no analytics"; GoatCounter is listed under Other services (no cookies, no IP kept, app does not use it). Last updated 15 November 2026.
No layout changes, so check-print-text was not needed. npm test pass. check-browser pass.
Deploy on Josh's go: fast-forward merge to main.

## 15 Nov, 9:10pm: Google film pages deployed

- On Josh's deploy word main had moved again (call 7 motel and GoatCounter). Merged main b7de11a into the film pages branch (HANDOFF and sw.js clashed; sw.js regenerated by build-data), re-rendered the 15 motel previews, build-data, npm test and check-browser pass. main fast-forwarded to this merge, then pages.yml run.

## 16 Nov: Phase 1 member accounts (deployed 16 Nov evening on Josh's go)

Plan doc: "Reel Dinner: members, friends and game plan" (Claude Docs). Josh's calls: guest by default, Google and emailed code at launch, Apple with the first iPhone build, Dinner Duel next (Phase 2), inbox plus email for alerts, cook photos friends-only, late fee nudges in, Supabase free plan for now.
- Database (applied live to the Reel Dinner project, migration members_accounts, copy in supabase/members.sql): movies.members gains user_id (unique, cascades on account delete) and pin_hash is nullable. New RPCs for signed-in users only: member_load, member_save (first save keeps the device's number if free, else picks one), member_link (moves an old number + PIN card into the account, removes the PIN), member_delete (deletes the auth user, cascade removes the card). mns_load/save/delete now refuse account cards (status "account"); mns_delete had to change or a null PIN hash would have let anyone delete an account card. Tested in a rolled-back transaction.
- account.js (loads before app.js): tiny Supabase Auth client with no library. Email OTP (/auth/v1/otp then /verify type email), Google (implicit redirect, tokens read from the # on return, address cleaned to #shop), refresh, rpc. Session in localStorage rd-auth.
- app.js: guest pass stamp on the card until signed in (old PIN cards still count as members); "Get your member card" sheet (18+ tick, Google, email code); afterSignIn links an old PIN card, pulls the account card, merges with the device and saves back, so guest picks carry over; sync payload now also carries the Match night "Just me" list (rd-solo); sign out and delete wipe every mns-/rd- key except mns-welcome, mns-sound, rd-dev, then reload as a guest. New PIN cards can no longer be made (the "Put my card online" button is gone); "I have a card number and PIN" stays for old cards. Google is blocked in the app (REEL_NATIVE) until Phase 4.
- privacy.html: Member accounts section, last updated 16 November 2026.
- Checks: npm test pass, check-browser pass, scripts/check-members.cjs (fake Supabase, 16 checks: guest pass, 18+, code, carry-over, reload, sign out wipe, restore, delete, Google return, no page errors) pass.
- Before deploy, Josh must switch on in Supabase: Site URL and redirect URLs (reeldinner.com), email template showing {{ .Token }}, custom SMTP (built-in mail only reaches project team addresses), Google provider (Google Cloud OAuth client, callback https://zpcgxupmclkxbzikdnfb.supabase.co/auth/v1/callback).
- Supabase setup done by Josh (with Grok) 16 Nov: Site URL https://reeldinner.com, redirects reeldinner.com/** and www, Resend SMTP (noreply@reeldinner.com, 3 DNS records added at VentraIP, nothing else touched), 100 emails/hour, Confirm signup and Magic Link templates show {{ .Token }}, Google Cloud project reel-dinner (client 904003779892-i39joreji30203mqn8k1gv0e4ngietfi), consent screen In production but branding not verified (popup shows supabase.co until reeldinner.com is verified in Search Console). Checked live: /auth/v1/settings shows email and google on; authorize redirects to the right Google client.

## 16 Nov, 6:00pm to 7:30pm: Phase 2 friends, Dinner Duel, inbox, email alerts and late fees (branch feature/friends-duel, NOT deployed, database NOT applied)

Plan doc: "Reel Dinner: members, friends and game plan". Built Josh's Phase 2 list plus the My account area he asked for. Staff Picks (send a film with a note) is in the plan doc's Phase 2 but wasn't in Josh's list for this build, so it waits.
- Database: supabase/friends.sql (8 tables in movies, RLS on, no policies, everything through functions that act only for auth.uid()). friends, friend_requests, blocks, duels, duel_swipes, invites (8-letter codes, 14 days, friend links reusable, duel links one person), inbox, alert_prefs. Page functions: friend_invite, invite_peek (the only guest one), invite_accept, friend_request_by_no, friend_respond, friend_remove, friend_block, friends_list, duel_create, duel_state, duel_swipe, duel_unswipe, duel_settle (database picks the tie-break winner so both phones land on the same film), duel_close, duels_list, inbox_list, inbox_unread, inbox_read, alert_prefs_get/set. Email functions (service role only): alerts_due, alerts_mark, alerts_digest_due, alerts_digest_mark, alerts_unsub. movies.late_fee_sweep runs hourly (pg_cron rd-late-fees at :41): one joke late fee per duel after 2 days, none if switched off, plus tidying (close duels idle 30 days, unopened link duels after 14, delete closed duels after 60, read inbox lines after 90). Account delete cascades through all of it.
- Tested: supabase/tests/friends-test.sql, 12 groups (links, by number, match, no match + settle, link duel, late fees, email rules, inbox, block, signed out, delete wipes all). Run on the live project inside a transaction that always ends in an exception, so nothing kept (checked after: no tables, no test users). PASS 16 Nov 6:24pm.
- Page: friends.js (new, loads after match.js): card button in the top bar (top left on phones, top right on desktop) with a red count of unread + your turns, polled every 60s while the tab is open. My account panel, Galaxy Video purple: Duels (Now Showing board), Inbox, Friends (invite link, add by member number, requests, list with Send a duel / Remove / Block), Settings (name friends see = name on the card, 3 alert switches, sign out, delete). Guests get the guest pass and the offer. ?invite=CODE: guest sees "Josh sent you a Dinner Duel" or "wants you on their friends list" and the card offer; the code waits in localStorage rd-invite and is claimed on the rd-signed-in event app.js now fires after sign-in.
- match.js: Dinner Duel is a 4th way to play in Match night (members only; guests get the card offer). Same 20-card deck, swipes queue to the database like room swipes, player two gets a seeded order (same on every reload). Server calls the match; Josh's phone checks every 6s while the duel screen is open. Screens: duelsent (Over to Sam, or Send the link), duelnomatch (both lists, Spin for it on the real wheel). window.RDMatch.newDuel/openDuel/openFilm for friends.js. Undo locks once a duel match is called.
- Emails: supabase/functions/rd-alerts/index.ts (not deployed) via Resend from noreply@reeldinner.com. One email a day each at most, 8am to 9pm Brisbane only, 10 minutes' grace in case they saw it on the site. Kinds: duel sent, match, friend request, late fee. Monday catch-up only when a friend is waiting. Signed one-click unsubscribe link + List-Unsubscribe header. supabase/alerts-cron.sql schedules it every 15 min with pg_net (needs enabling) and a vault secret.
- privacy.html: Friends and Dinner Duel section, emails now via Resend.
- Checks: npm test pass (new tests/friends.test.cjs), check-browser pass, check-members pass, scripts/check-friends.cjs pass (two phones, fake Supabase following friends.sql: invite link, guest sign-up from it, name, duel sent, played from inbox, match on both phones, late fee line, board, no page errors).
- To go live, in order: (1) apply supabase/friends.sql as migration friends_duels; (2) Josh makes a Resend API key (sending access, reeldinner.com) and adds it in Supabase as secret RESEND_API_KEY; (3) Claude makes RD_ALERTS_KEY, sets it as a secret, deploys rd-alerts with verify_jwt off, runs alerts-cron.sql with the same key; (4) merge to main, Publish site. Steps 1 and 4 alone give everything except emails (inbox and late fees work without email).

Deployed 16 Nov 6:50pm on Josh's go, emails left off: (1) supabase/friends.sql applied as migration friends_duels (checked: 8 tables RLS on, 25 functions, rd-late-fees at :41, anon can only call invite_peek, alerts_* service role only, no alerts cron); (4) fast-forward merge to main, Publish site. Steps 2 and 3 (Resend key, RD_ALERTS_KEY, rd-alerts deploy, alerts-cron.sql) NOT done; inbox and late fees work without them. The Settings email switches show but nothing sends until step 3.

Emails switched on 16 Nov 7:00pm on Josh's go: Josh (with Grok) added secrets RESEND_API_KEY (Resend key "Reel Dinner alerts", sending access, reeldinner.com) and RD_ALERTS_KEY. Claude deployed rd-alerts v1 (verify_jwt off) and applied migration rd_alerts_cron (pg_net on, vault secret rd_alerts_key, cron rd-alerts every 15 min). Checked: cron run 7:00pm and a manual run both returned 200 {"sent":0,"failed":0} (keys accepted, nothing due yet). First real send not yet seen; if one fails, check rd-alerts logs for "resend 4xx".

## 16 Nov, 7:10pm to 7:45pm: card button, speaker, My card tab (branch fix/card-speaker-account, NOT deployed)
Josh's calls (picked from options): card button = mini real Galaxy Video card; speaker = top right of the marquee; My account = My card home tab, stats board, tiers and stamps.
- Card button: member-card.webp at 62x39 (56x35 on phones), tilted, gold glow when signed in, greyed for guests, red count on the corner. Desktop right of the tab bar, phones left.
- Speaker: out of the tab bar. Floats top right of the palace marquee, and a second one top right of the Galaxy Video shopfront (palace is hidden in the shop). app.js now wires every .quick-mute.
- My card tab (first tab; panel still opens on Duels or Inbox when something's waiting): the real card (number, since, barcode, signature), tier (Silver 0, Gold 10, Platinum 25, Galaxy Elite 50 rentals) with a progress bar, stats board (rentals, films seen, top shelf, friends, duels on the board, match rate, best streak, late fees), Out on rental list with Open the menu, 11 stamps. Stamps save in member.stamps (synced; applyRemote merges them) so they stick once earned. Duel stats come from duels_list, so they cover the live board (last 30 days). No database change.
- Checks: npm test pass, check-browser pass, check-members pass, check-friends pass (new: My card tier/stats, First match stamp, speaker on marquee and shopfront). check-phone-fit not run to the end (menu sweep, unrelated, needs fonts over the network).

Deployed 16 Nov 7:45pm on Josh's go: fast-forward merge to main 872c34e, Publish site run 43842102803 passed. friends.js, app.js and index.html match main byte for byte live. No database change.

## 16 Nov, 7:50pm to 8:10pm: clean mini card button (branch fix/mini-card, NOT deployed)
Josh's call (from options): a clean mini card made for small size, lined up with the tabs, glow you can see.
- New assets/brand/member-card-mini.webp (288x180, 8 KB): Galaxy Video logo plus the card's three stripes, no fine print. Button 68x42 desktop, 64x40 phones, tilt -3deg, gold ring plus a slow gold glow pulse when signed in (off with reduced motion), press-down on tap.
- Bug fixed: the signed-in class was "member", which also picked up the old store card's .member rule (margin 16px etc.), pushing the button 16px low on Josh's phone. Now "is-member" (friends.js line 45 and CSS).
- Phones and tablets (820px and under) anchor the button from the bottom of the top bar, since the top padding includes the iPhone safe area; centre now matches the tabs at 390, 700 and 1280 wide, with and without a 47px safe area.
- Checks: npm test pass, check-browser pass, check-members pass, check-friends pass.

Deployed 16 Nov 8:10pm on Josh's go: fast-forward to main, Publish site run 43844863938 passed, friends.js, index.html and the mini card image match live.
## 16 Nov, 8pm: Quiz night built on feat/quiz-night (held for Josh's deploy go)

Josh's calls: Daily quiz, Pass the phone and Challenge a friend in the first build; all opt-in (nothing pops up, no emails); question bank 6 to 8 per film (3 written plus auto rounds) with a quarterly batch of new written questions for the most-played films only. Live rooms not built.
- Third tab in the cinema: Spin it, Match it, Quiz it (#modeQuiz, #quizPanel, quiz.js loads after friends.js). Cinema red and gold, reuses the Match night mn-* styles plus qz-* in index.html.
- Daily: same 10 for everyone by Brisbane date, one go a day (leaving part way counts what was answered), streak, share line with green and red squares. Daily No. 1 is 16 Nov 2026 (DAY0 in quiz.js). Kids' mode gets its own kid-safe daily.
- Pass the phone: 2 to 6 players, 3/5/10 rounds, a question each per round, handover screen, scoreboard, winner spins the real wheel.
- Challenge a friend: play 10, link ?quiz=c-SEED-SCORE-SECS-KIDS&by=NAME. No database: the seed deals the same 10 in the same order on any phone. Tie on score goes to the quicker time. "Send it back" sends your score on the same 10.
- Win the film: the old Trivia spin (openTrivia), opened from the hub. The Trivia spin button by the wheel still works.
- Questions: data/trivia.json now covers all 1,000 (300 written for the next 100 films, wip/quiz/new-trivia-*.json). Auto rounds from data/quiz.json (scripts/build-quiz.cjs, run by build-data): picture (up to 5 textless TMDB stills, still-block respected), menu (3 dishes, any dish naming the film skipped), year. Wrong films share a genre, never the same series. Every game: 5 written, 3 picture, 1 menu, 1 year.
- GoatCounter events: quiz/daily, quiz/pass, quiz/chal, quiz/share-daily, quiz/share-challenge, quiz/link.
- Also fixed: on phones the wheel controls showed under Match night (the phone .controls rule is !important); the hide rule is now !important for Match night and Quiz night.
- Checks: npm test pass (new tests/quiz.test.cjs), check-browser pass, scripts/check-quiz.cjs pass (two phones: daily, pass the phone, challenge link plays the same 10 on phone B, tab switching, no page errors).
- Later, if wanted: send a challenge to a member friend's inbox (needs a migration), members' daily streak synced across devices, live rooms.
Review before deploy (16 Nov, 8:30pm), fixed on the same branch:
- Wrong answers could be a near-twin film (TMNT sequels, Kung Fu Panda 2, Meet the Fockers are not in series.json): film rounds now also skip titles sharing the first two words.
- App build shows no TMDB art, so picture rounds would have been blank there: in app mode picture rounds become written questions. Challenge links carry a flag (last number: 1 kids, 2 no pictures, 3 both) so a friend on the website gets the same 10.
- A picture that fails to load (offline, TMDB down) shows a clue (year and a dish) instead of a blank box.
- Daily saved to the day it started on, even past midnight. Kids' daily results now pruned after 400 days like the rest.
- More time to read the right answer after a miss (3.4s), focus moves to Next for keyboard and screen reader users.
- Swapped the From Dusk Till Dawn bar-name question for a cleaner one (the daily goes to everyone).
- Checked: 45 random older questions all correct; 40 random picture-round stills all fair and textless; answer slots spread; no duplicates.
- Known and left: someone could close the browser mid-daily and replay it (daily lives on the phone, no server); stills for adult films can be grim (kids' mode excludes them).

## 16 Nov, 9pm: Quiz challenges between friends + inbox delete (branch feat/quiz-friends, held for Josh's go)
- Members send the 10 they just played to friends on the site: results screen lists friends as chips ("Send to friends on Reel Dinner"), or tap Quiz next to a friend in My account, Friends to play 10 aimed at them ("Send to Sam"). The link option stays for everyone.
- Friend gets a quiz_new inbox line (with the sender's score), the card button count goes up, and the Quiz night hub lists challenges waiting on you. They play the same 10 (seed and flags from the database), their score goes back once (quiz_answer), and the sender gets a quiz_done line ("Sam played your quiz: Sam 9, you 7. They win."). Rematch deals a new 10 at the same friend.
- My account, Duels has a Quiz challenges section (Play, See the result, Rematch, Close).
- Inbox: an x on every line and Clear all (inbox_delete, own inbox only).
- Database: supabase/quiz-challenges.sql (table movies.quiz_challenges RLS on, inbox.quiz_id, kinds quiz_new/quiz_done, quiz_send/list/answer/close, inbox_delete, inbox_list/inbox_unread/alerts_due replaced with quiz added, cron rd-quiz-tidy deletes after 60 days). Limits: 30 sends a day, 5 open to one friend, one send per seed per friend, friends only, blocks respected.
- Emails: quiz_new goes out like duel_new under the same Settings switch. rd-alerts index.ts has the quiz_new line and subject; needs redeploy (verify_jwt off) at go-live.
- Tested: supabase/tests/quiz-test.sql, 7 groups, PASS 16 Nov 8:27pm in a rolled-back transaction (table confirmed not kept). check-friends.cjs now runs the full member quiz loop on two phones plus inbox delete. npm test, check-quiz, check-browser pass. privacy.html updated.
- To go live: (1) apply supabase/quiz-challenges.sql as migration quiz_challenges; (2) deploy rd-alerts; (3) merge to main, Publish site.
- Josh's next ideas (not built): Final Cut for Match night (swipe rounds until one film is left; pass the phone and room code first; Duel later with first "your turn" email each day, later rounds inbox only).

## 16 Nov, 8:40pm to 10pm: Final Cut for Match night (branch feat/final-cut, NOT deployed, database NOT applied)

Josh's calls (picked from options): a Final Cut switch on the Match night start screen (works with Pass the phone, Room code and Dinner Duel, hidden for Just me; off = the normal night); round one with nothing in common goes to the usual Meet in the middle (duels: the usual tie-breaker spin); head to head splits take turns, player one (the duel sender) first. My call: a round that cuts nothing also goes head to head, so it can't loop.
- Rules: both swipe the 20; every film both keep is the shortlist; then rounds of just the shortlist. One left wins (marquee: "Final Cut: the last film standing"). A round that knocks out everything sends that round's films head to head; so does a round that cuts nothing. Head to head is winner stays on, champion = first of the list in deck order. One phone: pick together (one tap). Two phones: secret picks; a split goes to player one, then two, alternating.
- Engine: RDFinalCut.replay(deck, S) at the top of match.js (between FINAL-CUT-ENGINE markers, no page globals). S[player][round][film] = keep; head to head picks at round 100 + step as {film: true}. Every screen is rebuilt from the swipes, so reloads, rooms and duels all agree. Same rules in SQL: movies.fc_replay.
- Page (match.js, "Final Cut" section): step 'fc', fcView picks the screen: round cut ("4 made the cut" with a poster shelf), Pass the phone handover per round, waiting screen on two phones, head to head intro then This or that tiles, win. Undo works inside the round you're on only. M.fcOn is set at deal; M.fc is the switch. Styles .mn-fc, .mn-shelf, .mn-vs, .mn-vt in index.html.
- Rooms: match_create(p_final), match_join returns final, match_swipe/match_unswipe take p_round (default 1, so the live page keeps working), match_state rows carry r. fcRoomSeen rebuilds both players' swipes from the room (ours only when nothing is queued).
- Duels: duels.final, duel_swipes.round (primary key now includes round), duel_swipe/duel_unswipe p_round, duel_create p_final. duel_view for a Final Cut duel returns tsw (their swipes for finished rounds and head to head steps only) and fc {phase, round, step, their_done}. from_done/to_done now mean "nothing to do right now" for Final Cut duels; the board, bell, Monday digest and late fees read them (a new round clears nudged_at so it can earn its own late fee).
- "Your turn": new inbox kind duel_turn, sent to the other person each time a round or head to head pair opens (the one who opened it is on screen). inbox.quiet: only the first duel_turn each Brisbane day can go by email; later ones that day are inbox and card button only (alerts_due skips quiet lines; the 20 hour email cap still applies). friends.js inbox line and board text ("Final Cut, round 2. Your turn."), rd-alerts line and subject.
- Files: supabase/final-cut.sql (migration final_cut), supabase/tests/final-cut-test.sql (7 groups, PASS 16 Nov 9:30pm on the live project inside a transaction that always raises, checked after: nothing kept), scripts/check-final-cut.cjs (browser: pass the phone with undo, shortlist, wiped round, head to head, reload; room on two phones with a cut-nothing round, a split and the same film on both; Final Cut duel on two signed-in phones; switch off still reveals on the first shared keep; no page errors). tests/match.test.cjs has engine tests.
- Checks: npm test pass, check-final-cut pass, check-friends pass, check-browser pass. build-data rerun.
- To go live, in order: (1) apply supabase/final-cut.sql as migration final_cut (safe with the live page: old calls still work); (2) redeploy rd-alerts (verify_jwt off) for the duel_turn email line; (3) merge to main, Publish site.

## 16 Nov, 9:45pm: My card stat pages (branch feat/card-stats, NOT deployed)

Josh asked for each stats tile on My card to open a page (ratings, films seen and so on). No database change.
- friends.js: tiles are buttons (data-stat). statPage(body, key) draws inside the My card tab with "Back to My card" (focus returns to the tile). sub holds the open page; switching tabs clears it.
  - Rentals: count and next tier, Out on rental, Recent rentals (member.log), a bar per aisle.
  - Films seen: every ticked film A to Z with your stars, a Find box from 7 films.
  - Top shelf: rated films grouped 5 stars down to 1.
  - Friends: each friend, streak, matches on the board, Send a duel, Manage friends.
  - Duels on the board: opens the Duels tab.
  - Match rate: finished duels (matched, wheel picked, waiting to spin) with Open the menu.
  - Best streak: friends by streak with bars.
  - Late fees: overdue tapes with days and fee, Return; if none, what's out.
  - Menu buttons close the panel and open the film (openRentalMenu).
- app.js: new member.log, the last 100 rentals {id, at}, written on every rental and merged on sync (applyRemote). Older rentals only had a count, so Recent rentals fills from the next rental on. privacy.html says so.
- CSS: button.acct-stat (with a "More" cue), acct-back, acct-fr rows with poster thumbs, acct-bars, acct-find.
- Checks: scripts/check-card-stats.cjs (seeded member, every page, Back focus, search, Return, Duels tile, Menu opens the film, no page errors) pass. npm test, check-friends, check-browser pass. build-data rerun.
- To go live: merge to main, Publish site. If feat/final-cut lands first, friends.js and index.html merge by hand (different sections).

## 16 Nov, 8:50pm to 10:40pm: sharp film page menu pictures (branch fix/sharp-previews, NOT deployed)

Josh: the menu pictures on the Google film pages were blurry (600 to 800 wide at JPEG 72, soft on phone screens).
- scripts/render-previews.cjs now shoots at deviceScaleFactor 2 and saves 1200 wide (1600 for two-page spreads, 2000 for three-page strips) at quality 80. All 1,000 re-shot (59 min at WORKERS=3 on a 2-core box). Folder 64 MB to 225 MB.
- scripts/build-seo.cjs prints the picture at half its pixel size (width and height attributes halved), so pages lay out as before and phones get 2x pixels. The og:image is the same file, now 1200 wide, which is what Google and social cards like.
- build-data rerun; npm test pass; checked Jaws at 100% by eye (small print readable).
- To go live: merge to main, Publish site. Pushing the branch carries the 225 MB of pictures.

## 17 Nov, 5:15am: Final Cut, sharp previews and card stats deployed together

Josh's go: all three at once.
- Database: supabase/final-cut.sql applied live as migration final_cut. Checked: old two and three argument versions of match_create/swipe/unswipe and duel_create/swipe/unswipe gone; new ones callable by the right roles (match_* anon and signed in, duel_* signed in only); fc_replay, notify_turn, alerts_due and alerts_digest_due not callable from the page.
- rd-alerts redeployed from feat/final-cut (v4, verify_jwt off) with the duel_turn line and subject.
- main: fast-forward to feat/final-cut, then merges of feat/card-stats and fix/sharp-previews (only HANDOFF, sw.js and the index.html script stamps clashed; friends.js merged on its own). build-data rerun for the stamps.
- Checks on the merged code: npm test, check-browser, check-final-cut, check-card-stats, check-friends, check-members, check-quiz all pass.
- Pushed main 9ed23a74, Publish site run 43938462083 passed. match.js, friends.js, app.js, index.html, sw.js and the 1200 wide Jaws preview match live byte for byte.

## 17 Nov, 5:30am to 6:10am: Edit on the locked-in strip (live: main 43895ba6, Publish site run 43942066217 passed, app.js, index.html, sw.js match live)

Josh: "How do I edit the movie time, remove if I watch early etc?" (it was only on the menu screen's Your movie night bar, Friday to Sunday only). He picked "Edit button on the strip".
- app.js: Edit button on the strip (featEdit) opens editNight: Day (the next 14 days, Today and Tomorrow labelled, plus the set date if outside them), Showtime (same 15 minute list), Save, Watched it early (ticks the film and any double feature off, returns the tape from member.out, clears the night, opens the stars sheet), Remove (clears the night, nothing ticked), Cancel.
- Any day of the week now: weekDay takes 0 to 6 (was 5, 6, 0 only), normaliseWeek keeps any saved valid date (it used to push a weeknight date to the next Fri to Sun), and the menu screen's Cook night list shows Monday to Sunday.
- index.html: phones (560 and under) put Edit as a small pill top right of the strip so Menu, Prep sheet and Add to calendar keep their row; title and date line pad 62px so long titles cut before the pill. Desktop: a fourth button. Dialog styles .nightedit.
- scripts/check-night-edit.cjs (390 wide guest: pill clear of title and buttons, 14 days, move to a weeknight and 6:30pm, survives reload, Remove ticks nothing, Watched it early ticks and opens stars, no page errors) pass. npm test, check-card-stats, check-friends, check-final-cut pass; check-browser had 4 timeouts on the first run (the known flake), all pass on the rerun.
- To go live: merge to main, Publish site.

## 17 Nov, 6pm: marquee pink line fix + ripple checklist (branch fix/marquee-line, NOT deployed)

- iPhone Safari drew a pink hairline after crooked last letters on the Now Showing board (e.g. GREASE). Side padding on .mq-t keeps the letters inside the blurred layer; fitMarquee ignores the padding so titles hang the same.
- docs/RIPPLE.md: the checklist for adding a film, changing or removing one, and adding a feature.
- scripts/check-ripple.cjs + tests/ripple.test.cjs: checks all 1000 films have every piece. Runs first in Publish site. 4 known gaps in data/ripple-baseline.json.

## 17 Nov, 6:15pm: the 4 ripple gaps fixed (branch fix/ripple-gaps)

- Title logos for La Bamba and Major League (English-title logos TMDB had filed under pt and fr). The Wog Boy has no logo on TMDB at all, so it is in data/logo-block.json and the menu letters the title.
- Face/Off menu colours from its poster: black and the blue title glow.
- Previews re-rendered for all 4. Ripple baseline now empty.


## 17 Nov, 8pm: Google Search Console done (by Josh with Grok); review 28 started

- Search Console set up outside this repo by Josh with a Grok bot. Do not redo it.
- Review 28: a fresh whole-site review (first since review 20) running from main 10901714. Report goes to docs/review-28.md.

- Review 28 scored 8.4 (docs/review-28.md, screenshots review-28-01 to 24). Josh chose: fix all 16, quick ones first, then a fresh re-score aiming for 9.5. Start in a new chat.

## 18 Nov, early: review 28, all 16 fixed (branch fix/review-28, NOT deployed, held for Josh's go)

Josh: fix all 16, quick ones first, then a fresh re-score aiming for 9.5. Ripple answers for each change are below.
- 1 Card stat pages: the 26 rules from 3c78ab93 lost in merge b613eaaf are back in index.html (account CSS). check-card-stats now fails if they go missing (Back button radius, film rows in a line, thumbs 36px, no bullet dots) and if the tab row clips at 390. Tested both ways.
- 2 Account tabs at 390: smaller type, badges sit on the tab corner instead of inline, row scrolls as a fallback. All five fit with 9+ badges.
- 3 and 10 Film pages (scripts/build-seo.cjs): description "Title (year): a movie night menu from ...", button "Cook this menu", recipe text "for a movie night of Title", theme pages "N films in the X theme". Breadcrumb and the More block now go by the film's first genre (Lebowski: Comedy), not the wheel theme. tests/seo-pages.test.cjs fails on "A The", "the The", "A" before a vowel and "for a The ... movie night", on film and theme pages.
- 7 Quotes: Jumanji: The Next Level and Luca notes are now unquoted notes in Fridge's and Giulia's voice (neither line could be verified). The Jumanji jelly note lost its unverified quote too (films, dish-notes, recipes, diet).
- 11 Tap sizes: How it works, All options and prices 44px tall; candy credit links 44px; card button hit area. Checklist rows were already 44px full-width labels, ticks left at 22px inside them. Aisle signs keep their 64 by 44 invisible hit areas (they sit on the photo).
- 4 Forrest Gump: Bubba Gump Shrimp Co., "The Jenny, Bayou La Batre", galley layout (was a bus stop bench on diningcar). Drink "Fifteen Dr Peppers", a Dr Pepper float: films.json, dish-names, dish-notes, recipes, recipes2. Prop is a Shrimp Boat Log. Chocolates and Run, Forrest, Run winks kept.
- 5 Deadpool & Wolverine: Wade's Apartment Kitchen, "Happy Birthday, Wade", home layout (was the invented Void Cafe on cafe). Rib note shortened to fit the home layout.
- 6 Airplane!: cook five is prawn cocktail, cheddar and onion puffs (replaces the snack tray), "I had the lasagne" (main), cheesecake, martini with "Looks like I picked the wrong week to quit." The steak stays on the full menu. Peanuts gone. Veg notes added for the prawns and lasagne. Editions must stay 2 snacks, 1 main, 1 sweet, 1 drink (tests/poster-menus).
- 8 Fonts: six cuts the newer layouts ask for were never fetched (Unbounded 700, Fraunces 700, Barlow Semi Condensed 500 italic set, Playfair Display 400 set, EB Garamond 400 set, IBM Plex Sans Condensed 400 set). Added to scripts/font-queries.json and fetched; fetch-fonts also picked up newer Google files for some families (all 936 referenced files on disk). New tests/fonts.test.cjs fails on any named spec with no bundled copy; check-print-text fails on any "No local font" warning.
- 9 Match night and Quiz night: body.matching / body.quizzing hide the closed theatre and the Menu of the week card; a match or quiz win opens a menu and the theatre shows again.
- 12 Diningcar back strip: uses the first still with a face point (still-focus) and aims at it; with none, the menu colour with the title logo or the title in type. ctx.focus added to the layout call in app.js. All 11 diningcar previews re-rendered and checked by eye.
- 13 Quiz score row: CSS ticket stubs (gold right, dark red wrong), role img with the score as its label. Emoji stay in the shared text.
- 14 and 15 Galaxy Video walk-in photo turns eager when a pointer or finger reaches the tab, on focus, and when the walk-in opens. Candy bar popcorn turns eager when the candy bar opens.
- 16 When Harry Met Sally (Josh chose the split): the tab is "Harry and Sally's tab" with two section lines, "On the drive, a diner in 1977" (Sally's salad and pie) and "Katz's Delicatessen, years later" (pickles, pastrami, egg cream). Check rows 46px so it still fits.
- Ripple: build-data rerun (stamps), previews re-rendered for every changed film, check-ripple 0 gaps. Layout tracker spreadsheet is not in the repo: Forrest Gump diningcar to galley, Deadpool & Wolverine cafe to home need updating there. No new data saved, no privacy change. scripts/render-previews.cjs now uses HTTPS_PROXY when set (sandbox).
- Checks: all tests pass, check-card-stats, check-friends, check-final-cut, check-quiz, check-members, check-night-edit, check-browser pass. check-print-text on the 22 changed films passes; full 1,000 run noted below.
- check-print-text on all 1,000 (run in 20 batches of 50; one run of all 1,000 crashed the browser on memory): all pass, no font warnings.
- Review 29 (fresh reviewer, no sight of earlier reviews, run on this branch): 8.0 (docs/review-29.md, screenshots review-29-01 to 11). None of the 16 review 28 faults came back; it found a different set: cinema dialogs on a purple backdrop and Trivia spin in navy, Galaxy tapes in the Candy bar, Galaxy price mismatch, aisle sign tap sizes, a tavern seal face, house add-on lines priced above mains, US ratings, two snacks with no photo, genre-based snack pairings, small content slips, slow Save PDF. Waiting on Josh for what next.
- Deployed on Josh's go (18 Nov, 6:55am): main fast-forwarded to fix/review-28 (9fc431b6), Publish site run 44163402961 passed. app.js, index.html, sw.js and formats/check.js match live byte for byte.
- Next (Josh's choice): work through docs/review-29.md, quick ones first, on a new branch, in a new chat.

## 19 Nov: review 29, all 15 fixed (branch fix/review-29, NOT deployed, held for Josh's go)

Josh: quick ones first, then medium, then a fresh re-score. His calls on the way: add the two Candy bar photos (33 of 35 already had free ones), keep the 3 Australian ratings found and show no sticker on the other 24 (lookups too costly), house lines priced under the course and side lines rewritten into dishes.
- 1 Cinema dialogs are red (.counter); Galaxy dialogs (hire slip, returns, tape back, member card, friends notes) carry .counter.galaxy and stay purple. Trivia spin is maroon and gold.
- 2 Candy bar film grid uses posterTileHTML (plain poster, gold frame, year and rating), not Galaxy tapes.
- 3 Wall note: "New releases $4 for 3 nights. Back by 7pm."
- 4 Aisle signs already had 44px pads (sv-hit). Phone hint adds "Or pick an aisle below" (the aisle cards). Dead .sv-jump CSS removed.
- 5 Tavern: flavour.seal picks the seal still (or "none"), set on 13 films; footer drops the year when it equals the bill number.
- 6 House lines: shared pass houseCap (app.js, reads the printed card) plus priceSense, bartab, tavern, campfire and canteen price the house table item and drink under the cheapest dish in their course and every main. 27 side or packet lines rewritten into dishes in data/film-house.json.
- 7 ratings.js is Australian only (Bugsy M, Pelham M, Midnight Cowboy MA15+, 24 blank). new_films_tmdb.py reads AU only. Late Show: horror with MA15+, R18+ or no rating. Test in video-store.test.
- 8 Honey joys (various brennemans, CC BY-SA 2.0) and milkshakes (Lauren Michell Rabaino, CC BY 2.0) photos, credits in snacks.json and docs/image-credits.md.
- 9 Snack pairing cue (scripts/snack-cue.cjs, lite field sn): French, Italian, Asian, Mexican, Indian menus get their own snack pool (172 films).
- 10 Luca Harbour, Amity Harbour, Thelma and Louise catfish, Wallace line credited to Hutch, fairy floss (Killer Klowns keep cotton candy cocoons), Jaws soak in step order (waitFirst). Superman, Walk the Line, Twisters quotes now unquoted notes. Godfather II Havana menu is "El Palacio, The President's party" (Isla Verde was invented). Spelling test now catches cotton candy and harbor.
- 11 Save PDF no longer paints the whole card before painting each page.
- 12 to 15 Tap targets 44px (Match links, Start over, small account buttons, quiz answers summary), account tabs 12.5px, quiz misses show "You said X" then the answer, desktop controls left-aligned, footer links padded inline, counts in 1,000 style.
- Also: motel stamp value on a 5 cent step (1997 printed 1.00), Breakfast at Tiffany's no-alcohol drink text, kids check false positives.
- Checks: all node tests, check-ripple 0 gaps, check-browser, store taps, quiz, members, friends, final cut, card stats, night edit, prices, kids cards (375) pass. check-print-text in batches of 50.
- Review 30 (fresh reviewer, no sight of earlier reviews, on this branch): 8.1 (docs/review-30.md, screenshots review-30-01 to 18). Its item 14 (film page previews out of date) is the preview re-render below.
- Previews: all 1,000 re-rendered (render-previews --all, 48 min at WORKERS=3), then build-data. Branch pushed, held for Josh's deploy go.
- Deployed on Josh's go (19 Nov, 12:30pm): main fast-forwarded to fix/review-29 (0fe4d58), Publish site run 44444569955 passed. app.js, index.html and sw.js match live byte for byte.
- Next (Josh's choice): work through docs/review-30.md, quick ones first, on a new branch, in a new chat.

## 19 Nov, afternoon to evening: review 30, all 20 fixed (branch fix/review-30, NOT deployed, held for Josh's go)

Josh: fix all 20, quick ones first, flag rule clashes, then a fresh re-score aiming for 9.5. His calls (pop-ups): phone wide menus show whole first (item 9, ends the 4 Nov half views); Ghostbusters: Afterlife keeps the 1950s drive-in look with 2021 prices (item 10, his 12 Nov look call stands); account colours by room (item 16, his 16 Nov member card stays in Galaxy Video).
- 1 Bloodstream off Beauty and the Beast. scripts/refresh_providers.py drops horror-only services (Bloodstream, Shudder) from films without Horror in data/film-genres.json; tests/providers.test.cjs.
- 2 Save PDF "Prep sheet only" line says the film's real page count (prepTip in app.js, from prepParts).
- 3 and 15 Film pages: description is the longest whole-sentence version under 155 (never "a..."). Recipe entries were already in the ItemList; each dish now has an anchor id and the ListItem and Recipe carry url and @id to it. tests/seo-pages checks both.
- 4 Account tabs 11.5px, tighter padding: all five fit at 390 (check-card-stats now fails on any clip); fade on the right edge under 370.
- 5 Australian food words on 141 strings: potato gems, peanut butter and jam, prawns, frankfurts, boiled lollipops, jelly. Kept on purpose: Napoleon Dynamite's tater tots, Forrest Gump's shrimp, dried shrimp, Boun's Shrimporium, Kimmy's Jell-O line. tests/spelling.test.cjs guards them (JSON walked so the two films' own words are skipped).
- 6 and 7 Notes lead with the food: Ghostbusters fridge devilled eggs and "Firehouse fried rice and dumplings", Pulp Fiction devilled eggs; Goodfellas "Razor-thin garlic and tomato bruschetta". Lion King's two came off with its rework (13).
- 8 Match night Keep is gold with a star on maroon, Skip cream (match.js ICON.heart is now a star, index.html .mn-b/.mn-stamp).
- 9 cardFaces no longer splits one wide page into half views on phones: the page shows whole, scaled to the screen, tap for full size. Real two and three page menus still swipe. pvMask code left in place, unused for single pages.
- 10 drivein reads flavour.priceEra for prices while ctx.era sets the look. Afterlife priceEra "modern".
- 11, 12, 19 Prices: priceFix in app.js runs on every printed card after it draws (shared layouts after houseCap, hand-built after fmtHTML). It ties each price to its dish (smallest box naming one dish; bare whole numbers are quantities on a card that prints cents) and applies: flavour.priceEra scaling (PF_LEVEL, "1800s" is new, about cents to a dollar), mains above starters and sweets, plain drinks under the cheapest main, cocktails never far under the starters, cheap bites (slice, hot dog, cookie, cupcake, lollipop, peanuts, popcorn) never the dearest in their course or above a steak or seafood main, a cheap main at most half again the dearest starter, seafood starters not well under plain ones, clean endings. One odd ending a card stays: the film-number Easter egg (Josh's rule; TMNT 1.84). current.printMenu holds the list the card printed. scripts/check-price-sense.cjs reads all 1,000 cards on the same rules: 345 films with a problem before, 1 after (fixed). priceEra set on 48 period films (westerns, pirates, Middle-earth, fairy tales, Rome, 1910s London and so on).
- 13 and 20 True to the film: Lion King East African (Hakuna Matata maharagwe, Pride Rock mishkaki, Lioness hunt kuku choma, Pride Lands beef pilau with a chickpea pilau veg version, roast corn house line; films, recipes, recipes2, diet, house). Mulan takeaway to banquet ("Imperial Palace Banquet Hall"), Robinsons airline to home ("Robinson Family Dining Room"), Raya takeaway to dimsum, Hobbit: Desolation of Smaug truck to tavern, Beauty and the Beast (2017) cafe to tavern. Die Hard flathead tacos now Nakatomi teriyaki chicken skewers. Wall-E's loaf prints as "Cooler box pressed cob loaf". 2010s food words out of 31 films released before 2010 (hot honey, burrata, cold brew, smash burgers, chilli crisp, gochujang, Nashville hot): scripted per film across films, recipes, recipes2, diet, house and the TMNT and Lebowski hand-built menus (TMNT: Splinter's mozzarella toast, Cowabunga pepperoni pie, garlic knots in garlic butter; Lebowski: Over the line buffalo wings). Kept: Ocean's Twelve burrata (Italy), Collateral gochujang (Koreatown). tests/era-words.test.cjs and tests/setting-layouts.test.cjs.
- 14 Previews: scripts/preview-stamp.cjs fingerprints each film (built film data, its layout file, the shared price code). render-previews saves data/preview-stamps.json and has --stale; check-ripple fails on a stale preview.
- 16 Account dialog opened outside Galaxy Video gets .cinema: red and gold variables, "Reel Dinner" label and an Admit One ticket in place of the Galaxy card art. Opened from the store it is unchanged. The top bar button shows a gold ticket outside the store and the mini Galaxy card inside it (not in Josh's question; flagged to him).
- 17 Phone hero (.palace) is clamp(300px,43svh,360px) tall: the dark street under the sign is cropped and Spin shows on first load at 390x844.
- 18 Aisle signs (sv-hit 47x49 and up) and store toggles (labels 106x48) were already 44px targets; check-store-taps now also fails on a toggle label under 44.
- Also: reception "Welcome to" sign no longer ends "Welcome to the" (check-cut-words failed on main too).
- Layout tracker sheet (not in the repo) needs: Mulan banquet, Robinsons home, Raya dimsum, Hobbit 2 tavern, Beauty and the Beast 2017 tavern.
- Ripple: docs/RIPPLE.md has priceEra, the setting and era tests, --stale previews and check-price-sense. No data saved, no privacy change.
- Review 31 (fresh reviewer, no sight of earlier reviews or this file, on fix/review-30 at d351ae8): 7.9 (docs/review-31.md, screenshots review-31-01 to 22). Lowest: menu content 6.5 (storybook money and dollars in real UK, Korean and Brazilian settings, modern prices on period cards the priceEra list missed, made-up quotes, thin notes), phone 7.5, film pages 8.0 (cook times counting pickling and chilling, long titles). Two of its items touch this branch's work: item 2 (Godfather family dinner .70 under the pasta) and item 5 (prep sheet page count said two for TMNT's one page). The rest are new finds. Not deployed, waiting on Josh.
- Next (Josh's choice): fix all of docs/review-31.md in a new chat, on a new branch off fix/review-30; review 30 stays held until then.

## 20 Nov, 5:11am onwards: review 31, all 20 fixed (branch fix/review-31 off fix/review-30, NOT deployed, review 30 and 31 go live together on Josh's go)

Josh: fix all 20, quick ones first, items 2 and 5 first (slips from the review 30 work), extend priceFix, priceEra and check-price-sense rather than a new system, flag rule clashes. His call (pop-up): phone menus open on the food page and wide menus split into panels (reverses his review 30 "wide shows whole" call).
- 2 Godfather: the family dinner line names the cannoli, so priceFix tied its 2.50 to the cannoli and priced it as a sweet (.70). A dish now takes the price nearest its own name (depth sort). check-price-sense fails a set dinner under its dearest dish and a combo under 60% of its dishes. Candy bar combo reads "one from each board" (what it prices).
- 5 Save PDF prep count is taken again once document.fonts are ready (a sheet measured before its fonts land ran long).
- 1 Kung Fu Panda: priceFix read the list numbers 6 and 7 as prices. A run 1, 2, 3... is skipped, and [data-np] marks text that is never a price. Note capitalised.
- 3 Film pages use dishTimes from app.js (build-seo loads it): pickling and chilling read "then 3 days to rest or set", cookTime is heat only, long times in hours or days. 18 Titles drop "| Reel Dinner", then "dinner", to fit 60 characters (6 long film names left). Recipe images are still the printed menu: there are no dish photos to give.
- 4 Shopping merges "thin", "sliced", "shaved" and "thick-cut" ahead of the item (planKey).
- 6 headFix: "Cold Drinks" over a warm drink reads "Drinks". Better Off Dead raisin jelly moved to sweets (films, dish-names, recipes2). priceFix: a lobster, steak or roast main is never under a plain main. Superman drink is "Daily Planet iced coffee malted" (card-ops). 
- 7 Banquet: "Covers laid for 4" (flavour.covers sets it; Hobbit 13), fee from the price era and course count.
- 8 and 14 Notes: pub boards try every poster size with full notes before cutting (new 470 and 430 poster sizes), clip4 never prints under four words; kiosk takes a line more rather than a scrap; __fmtShort and __fmtShortFilm prefer four words or more and only fall to three rather than hide a note. 22 dish notes and 12 house notes under four words rewritten. Home layout before fridges: "Pinned by the hearth", "Serves everyone at the table" (icebox and wireless in the 1930s-40s).
- 9 Cinema card (account opened outside Galaxy Video) counts films seen on cinema tiers (Matinee member, Gold Class, Front Row Club, Premiere Club); no rentals, late fees or rental stamps there. MAKE IT tags are gold.
- 10 Home layout magnets and date stamp are aria-hidden and [data-np].
- 11 to 13 and 19 Fit table in data/film-flavour.json, extending priceEra: priceEra on 75 more films, currency (91 films: £, £sd, €, F, L, ₩, ¥, R$, kr, RM), world "storybook" (26), country for pubs. priceFix: PF_BAND holds the card's middle main to its decade band (every shared layout, not only the ones that read priceEra), combos and fees move with it, and pfMoney prints the local money. Tavern: storybook coin, compass and "realm" only for storybook worlds. Pub: counter meals, meat trays and licence only in Australia; England serves food, runs a quiz, "Licensed premises". Saloon reward reads £ for £sd films.
- 15 192 signed notes with no kind are now kind "note" (7 the audit marked ok stay quotes), Dune and The Conjuring quotes now notes. libNoteKind turns "From the host", "A word from" and "Heard at" into "A note from". Stakeout's Jaws line is now "Night shift beer-battered cod and chips". data/quote-list.json lists each film's real quoted lines (seeded from the audited data); check-menu-fit fails a signed quote not on it.
- 16 and 20 Phone: cardFaces opens multi-page cards on the page with the most dishes (pvFirstDish). Wide or big pages (pub faces are 1240 across) split into panels along clear gutters (pvPanels: no word crossed, 2 to 4 panels of 200 to 440px; the sign along the top and fine print step aside in panel view). Jurassic Park 6 panels, Wall-E 3, pubs show the board full width.
- 17 Quiz: on phones question 1 scrolls to the top and the still is at most 40svh; all four answers on screen at 390x844.
- Rule clash flagged and fixed: the 1800s era on more films tripped tests/setting-layouts. Moved: Django and True Grit to saloon, Willow, Emperor's New Groove, Aladdin (1992) to tavern, Kung Fu Panda 2 to dimsum, The Hobbit: An Unexpected Journey to banquet. The layout tracker sheet (not in the repo) needs these 7.
- New checks: scripts/check-menu-fit.cjs (money, era band, storybook coin, thin notes, signed quotes, wrong-country words; 903 cards, 0 problems), scripts/check-phone-panels.cjs (opens on a dish view, nothing under 6px), tests/menu-fit.test.cjs (fit table and four-word notes). RIPPLE.md has the fit table and both checks.
- Ripple: no data saved, no privacy change. Previews re-rendered with --stale (priceFix is in every preview stamp, so all 1,000).
- Late fixes from the full checks: price rules run a second time after rounding (check-price-sense on all 1,000: 9 problems found, fixed); the four-word note floor falls back to three words rather than hide a note, and precinct, home and invite keep the shortest cut tried; Signs, RoboCop and Muppet Movie notes adjusted so nothing hides.
- Checks at the end: all node tests, check-ripple 0 gaps, check-menu-fit 903 cards 0 problems, check-price-sense clean, check-print-text all 1,000 in batches of 50 (home, precinct and invite films re-run after the last change), card stats, friends, quiz, members, final cut, night edit, store taps, browser, kids cards pass. check-phone-fit and check-prep-a4 full runs failed to open browser tabs on this 2 CPU box (not menu faults); run them on a quieter machine before deploy. Previews: all 1,000 re-rendered (--stale), then 103 again after the last changes.
- Review 32 (fresh reviewer, no sight of earlier reviews or this file, on this branch): 7.5 (docs/review-32.md, screenshots review-32-01 to 16). Menu content 6, polish 7. Slips from this work it caught: Goldfinger "£1 11S", saloon "REWARD £1942", American Werewolf £3 pint, £51.25 at Hogwarts, Grease opens on "The Menu, continued", bar tab totals no longer add up after re-pricing (17 of 35). New: shared-layout notes still cut to stubs, bare prices with no money mark on about half, template words in the wrong venue (Boy prom, Next Goal Wins suites), invented quotes in Hot Fuzz and Notting Hill, Ratatouille and Gone with the Wind small on phone.
- Next (waiting on Josh): review 32 in a new chat on a new branch off fix/review-31. Review 30 and 31 stay held, deploy together on his go.

## 20 Nov, 9:39am onwards: review 32, all items fixed (branch fix/review-32 off fix/review-31, NOT deployed, reviews 30, 31 and 32 go live together on Josh's go)

Josh: fix every review 32 item, quick ones first, the review 31 slips first, extend priceFix, PF_BAND, pfMoney and the fit table (no new system), give the shared layouts room for full notes rather than cutting. His call (pop-up): rewrite all 819 shared-layout dish notes that were a film line with no food or under six words.
- Review 31 slips: totals are added up again from the printed prices (sumFix in app.js; layouts mark a total `data-sum` and its prices `data-sum-in`): bar tab "carried over" and "running tab", clubhouse par line. Goldfinger reads "£1 11s 4d" (pfMoney keeps the pence, the total cell is not uppercased). Saloon reward is flavour.reward or a sum for the era, never the bill number or year (Australia £50, Unforgiven $1,000, Lock Stock keeps its debt). Pounds follow the decade (pfGBP) and a plain pint is capped per decade (PF_PINT): An American Werewolf's pint is 45p. Harry Potter prices in Galleons and Sickles (currency "G"). Grease opens on the first page with a real share of the food (pvFirstDish) and its "Ask about pie" line copies the burger's printed price (`data-echo`, kept out of priceFix with data-np).
- Money: every dollar card prints "$" or "¢" (pfMark). New currencies: "coin" with flavour.coin and coinMid (credits, solari, pieces of eight, silver pennies, emeralds, Sickles, klubecks, pfennigs, lei, clams, studs, grubs, shells, bananas, gold coins), "Kč", "roubles", "piastres", "Rs", "฿", "Rp", "S/". 181 films carry their own money. Newspaper cover price and the takeaway "free delivery" line follow the film's money and era.
- Prices: cheap bar bites (crackling, pickled eggs and onions, potato scallops, party pies, sausage rolls, chips, nuts, scones) are capped against the real dishes and at half the bottom of the decade band; a premium starter is never under a plain one (Lost in Translation's wagyu sando); a roast, steak or seafood main is lifted over the film-number price; The Prestige's Victorian tea room charges pence (LSD1800 in tearoom). Red Dog's pub is "Est. 1960", licence not the release year.
- Notes, room not cuts: home, precinct, invite (photo gives way, then the type, before any cut; home and precinct split the cards by dish count), prom (whole notes first, narrower booth strip, 12px floor on the 600-wide sheet), truck (whole-note tiers, the board grows 40px into the order window, ticket keeps the TMDB credit), kiosk (whole notes at 14 then 13 then 12px), placemat, stadium, canteen, pub (13px), airline, campfire, motel, cafe, tearoom (still shorter on long cards), candy bar (13px before a description drops), tiki. Cut notes went from 767 on 259 films to 0 (the airline window gives up height for long trolley notes; a few film-first notes that lost their food when trimmed now lead with the dish). The notes sweep still flags 3 banquet films, but those are the no-alcohol swap printing a different word, not a cut.
- Note text: 819 dish notes in data/films.json rewritten as the dish first, then the film touch (8 to 16 words). The printed card reads notes from data/recipes (971 films) and movie-menus.js (124 editions), so 78 recipe notes and 25 edition notes were synced and 29 recipe stubs rewritten. tests/menu-fit.test.cjs fails any shared-layout note under six words or naming no food, in all three places. Hot Fuzz, Notting Hill and Gladiator now print real quotes (quote-list updated).
- Template words (flavour.words): Boy's Bay Hall dance, Next Goal Wins' village pitch sections, Priscilla's Palace Hotel tagline and Est. 1889, Kung Fu Hustle shouts its order up the stairs, Men in Black II is MIB Headquarters' break room, Four Weddings keeps to Carrie and Hamish's wedding.
- Period food: Mary Poppins cheese straws, Australia lemon butter barra and passionfruit pavlova, Gladiator chickpeas in wine, It Happened One Night young carrots and Walls of Jericho cheese toasts, Storm Boy and Beneath Hill 60 without lemon myrtle and macadamias (recipes2 and data/recipes updated). Young Einstein priceEra 1930s-40s and Klaus no priceEra (tests/setting-layouts).
- Phone: a hand-built menu with no fixed sheet opens on its menu card (`.fx-panel`, Ratatouille); a portrait page can mark a zoom block (`data-pvzoom`, banquet bill of fare); a sign marked `data-pvsign` moves over the panel (pub fascia, Hot Fuzz). "Swipe to turn" only shows with two or more views.
- Small: taels singular, no double stops, Spinal Tap "Bottom slice", Kung Fu Panda 2 and Fifth Element notes, Boy ginger beer note, guest pass says "this device", index.html lang en-AU, wip em dashes gone, precinct title keeps room when the logo will not load.
- Film pages list every printed dish; the ones without a recipe card are tagged "On the printed menu" and stay out of the Recipe JSON-LD.
- House lines (Josh's call, pop-up: rewrite all): 1,304 house starter and drink notes on shared layouts (data/film-house.json) rewritten dish first, then the film touch, and none opens by repeating its dish name (571 did, and the phone check read them as dish names). tests/menu-fit.test.cjs covers house notes: six words or more, names a food, no repeat of the name.
- Money mark: "$" goes on shared layouts only (hand-built menus are drawn for bare prices: Splash, Sleepless in Seattle, Money Train ran into their fine print). Bowling's ball box, the diner's late fit and the candy bar combo price make room for it.
- Phone: `data-pvzoom="self"` marks the element itself as a phone view: hospital form columns (Rain Man), canteen tray (Paddington 2), a tight two-column kiosk board (The Lost Boys), dimsum order sheet (Kung Fu Panda 2), the Senior Prom panel (She's All That). A marked page uses those views ahead of gutter panels. The first view needs three dishes, so the Grinch opens on the bill of fare, not a cover that names two.
- Kids' swap: "cocktail franks" and "cocktail meatballs" no longer print as mocktails on 31 layouts (Toy Story 4).
- Fit margins: stadium whole-note tiers at a 1.02 margin, down to 12px notes (at .95 Hercules and Space Jam ran past the box), kiosk single column keeps 15px dish names.
- Checks (20 Nov, final run 16:53 to 18:45): all tests pass (ripple after the preview re-render); check-menu-fit 0 problems on 903 cards; check-price-sense 0; check-phone-panels 0 of 1000; check-print-text 1000 in 20 batches of 50, 4 flagged and fixed (Fantastic Beasts 2 combo price, Kingpin, Bruce Almighty, Citizen Kane), then the candy bar, diner and bowling films re-run clean; check-phone-fit 1000 pass; check-prep-a4 1000 pass; notes sweep 0 cut on all 39 layouts. Previews re-rendered with --stale.
- Ripple: no data saved, no privacy change, no new feature screens. RIPPLE.md has the new fit table keys, note rules and phone markers. The layout tracker sheet needs nothing new (no layout moves).
- Review 33 (fresh reviewer, no sight of earlier reviews or this file, on this branch): 7.5 (docs/review-33.md, screenshots review-33-01 to 16). Hand-built menus, prep sheet and phone are near 9.5. What holds it back is on the shared layouts: template words (pub Est. year is the release year when priceEra is unset, diners all Est. 1943, Happy Feet kiosk weather, Tangled tea room), recipe and edition notes that still lead with plot (the rule was applied to stubs and house lines, not to every note), price order, era and money slips (Up, Matilda, Home Alone, Kingsman martini, Lock Stock "ten pound"), invented quotes and some facts (Mariel's wedding cake, Fridge's weakness), US words (Anzac "cookies", Mom, gelatin, license), 7px desktop notes and some crowded headers.
- Next (waiting on Josh): review 33 on a new branch off fix/review-32. Reviews 30, 31 and 32 stay held, deploy together on his go.

## 21 Nov, 6:00am onwards: review 33, all items fixed, plus Hall Pass (branch fix/review-33 off fix/review-32, NOT deployed, reviews 30 to 33 go live together on Josh's go)

Josh: fix every review 33 item, quick ones first, check each against the real card, extend priceFix, PF_BAND, pfMoney and the fit table (no new system), flag rule clashes. His calls (pop-ups): keep Tapper's root beer, kids' footers read "Soft drinks only"; signed notes sign off "A note from <name>" (real quotes keep the bare name); desktop menu column widened (about 760px at 1280, wheel column narrower); no Est. year unless the film gives one. Mid-run he asked to swap Kicking & Screaming for Hall Pass (2011) with "Fake chow" on the card, then to step its gags up.
- Checked first: Jumanji's "1969" is the year Alan goes into the game (kept). Screwed, Blade Runner and Thunderbolts are US films, so they keep "cookies".
- Quick: Mariel to Muriel everywhere; Fridge's cake line is now a note about Mouse; The Castle files under Comedy first; Lock Stock note and IOU (£500,000); Mum (dish names and narration, American characters' own lines and "Stifler's mom" kept), gelatine, jelly, licence, grey, Anzac biscuits, biscuits on UK and NZ films only.
- Template words: pub, diner, kiosk "since" and placemat drop the Est. year unless flavour.est (Priscilla 1889, Tapper's 1983); diner pie words only when the pie case holds a pie (pieOr; a film whose word swaps target a pie line keeps it, Uncle Buck "pancake off the griddle"); tea room lines by venue kind (home, party, pub or reading room, store); kiosk weather strips for Happy Feet, Halloween Town, New Asgard; cafe stamps read PAID (flavour.stamp sets a film word); Bridget Jones' buffet is lunch for eight (flavour.party, time, meal).
- Prices (priceFix): PF_SOFT caps plain soft drinks per decade and at the dearest sweet (or bar snack); premium mains held to the middle of the decade band; cocktails never under the cheapest real starter; a vintage or bottled wine is the dearest drink; starters within two fifths of each other; more cheap words (snow cones, slushies, chilli dogs, cheese puffs, biscuits, lamingtons, pork rinds); calamari counts as premium; a final pass on the printed figures. sumFix: data-sum-k makes the takeaway "movie night for two" 1.7 times one of each course (15% off), clubhouse Yds follow the printed price (data-yds, data-ysum). Fit table: Matilda dollars, Raya coins (storybook), priceEra on Up, Cars, Us, The Blues Brothers, Psycho, Semi-Pro, Hall Pass. Home Alone's pizza is a main (mac and cheese back to 3.50). check-price-sense has the new rules.
- Notes: about 1,000 printed notes reordered or rewritten dish first (plot-first, no food named, only the dish name, the same catchphrase twice on a card), 874 lowercase starts capitalised, long ones held under 100 characters. The printed-only dishes read films.json notes, so those were done too. A note's dish is never cut on the card (cut sweep: /tmp tool, see below).
- Wrong place or time: Fast Times cod, Sword in the Stone trout, Red Dog barra and chips without jalapeño, Croc Dundee white bread, Airplane! Black Russian, Semi-Pro White Russian (and priceEra 1970s), Phar Lap tequila and grapefruit, Raiders sign "Nepal to Cairo, one tab".
- Look: .stage columns 1fr / 1.95fr over 1100px; campfire heading spaced; shared phone notes darker (color-mix); noteFromFit steps "A note from" down in size, then "from", inside tight boxes.
- Hall Pass (2011) replaces Kicking & Screaming (2005): pack in wip/newfilms/packs/hall-pass-2011.json (pack.py put), TMDB via scripts/new_films_tmdb.py and wip/newfilms/mergetmdb.py with Josh's key in /home/claude/.tmdb_key (never commit), Romance aisle, trivia, house lines. Applebee's bar tab run as the week, his and hers (Josh's pick): headings Night one Applebee's, His week her week, Day two the golf course, Day three the gym and the bar (bartab now takes flavour.labels); Not the Olive Garden spinach dip, night one food coma riblets, Fake chow (the film's own crude gag, printed on a chicken chow mein), Meanwhile Cape Cod lobster rolls (the wives' better week), Gary's golf course brownies, Leigh's flat white, after-gym lager, Coakley's table tent tip, a 2 for $20 deal coaster, grill red and green (Applebee's own logo and lettering left out, trademark artwork). data/film-redirects.json keeps menu/kicking-screaming-2005/ as a redirect (build-seo writes it). Layout tracker sheet: Hall Pass on bartab, Kicking & Screaming gone.
- Checks (21 Nov, 6:20am to 11am, the box restarted three times so runs were redone): all node tests pass (seo-pages now skips redirect pages), check-ripple 0 gaps; check-menu-fit 0 on 903 (4 tight cards fixed); check-price-sense 0 on 1,000; check-phone-panels 0 of 1,000; check-print-text 1,000 in 20 batches of 50, the first 3 batches and the fixed films re-run clean ("A note from" cuts on Annie, Newsies, Bad Boys, Sixteen Candles, Dirty Dancing, White Men Can't Jump house line); check-phone-fit 1,000 pass; check-prep-a4 1,000 pass; check-cut-words pass; check-kids-cards pass (374). Cut-notes sweep (a /tmp tool: every printed note whose dish is on the card is whole): 3 left, the known banquet no-alcohol swaps that print a different word. All 1,000 previews re-rendered (--stale).
- Ripple: no data saved, no privacy change. New per-film keys: flavour.est (pub, diner, kiosk, placemat), flavour.stamp (cafe), flavour.labels (bartab), flavour.party/time/meal (bistro, already there). New data file data/film-redirects.json. RIPPLE.md "Removing" step 3 is now done by that file.
- Next: fresh independent re-score (review 34) on this branch, then Josh's deploy go for reviews 30 to 33 together.
- Review 34 (fresh reviewer, no sight of earlier reviews or this file, on this branch): 8.0 (docs/review-34.md, screenshots review-34-01 to 16). Hand-built cards about 9.3, shared layouts about 7.5. Lowest: template wording 6.5 (campfire "Chow Line / Mess hall mains / Session of" on Shrek, Wolf Creek, Gallipoli; tea room "Prices include tea for one" at the Snuggly Duckling; Kingsman "Fine country dining"), dish notes 7.0 (same film touch up to 5 times on one card: Con Air, Lilo & Stitch, Croc Dundee; my repeat check only caught 3-word repeats, so it needs a check on repeated names and props across notes, cue, winks and house lines). Also: Australian films share one larder (damper, sausage rolls, pavlova), pub layout drops dishes the phone keeps and strips hyphens, prep sheet times and shopping wording, Hall Pass second main off the default prep sheet, Tombstone phone title, Grease preview note size, 389 film pages "2 cup ice" and "200C".
- Next (waiting on Josh): review 34 in a new chat on a new branch off fix/review-33. Reviews 30 to 33 stay held, deploy together on his go.

## 21 Nov, lighter print (branch lighter-print, held for Josh's deploy go)

Josh's home Canon printed the Lebowski menu too dark from his phone. Added an opt-in "Lighter print: off/on" switch in More options. When on, every A4 page going into Save PDF, Print and Print to fold gets a gamma lift (0.62) first: navy panels and stills come out lighter, white stays white, text stays readable. Screen menus are untouched. Remembered on the device (localStorage mns-lightprint), nothing new saved online, so no privacy change. Sheet pages are lifted as they render so the margin colour matches. Table kit print is left as is. Test: tests/lighter-print.test.cjs. Ripple: works for guest and member, all layouts, app wrapper (no web-only bits). To ship: merge lighter-print into main, then run Publish site.

## 21 Nov, 11:58am onwards: review 34, all items fixed (branch fix/review-34 off fix/review-33, NOT deployed, reviews 30 to 34 go live together on Josh's go)

Josh: fix every review 34 item, quick ones first, check each against the real card, plan against RIPPLE, flag rule clashes. His call (pop-up): the prep sheet keeps "cook 5" but takes every main first (item 8 wanted every dish ticked, which clashes with his "show all dishes, cook 5" rule).
- Flagged first: main had moved to 40ed7fd (another chat's Lighter print switch, held for Josh's go). Merged into this branch so 30 to 34 ship with it. That commit threw on load (lightPrint declared below the line that reads it), so no menu loaded; fixed here, tests/lighter-print checks the order. The box had been reset: no TMDB key (not needed this round).
- Real cards first: scripts/dump-cards.cjs renders every film and saves the printed card text, the print list, the phone menu and the prep sheet (MNS_PHOTOS=0 for a quick text run). scripts/check-touch.py and scripts/check-notes-first.py read a dump.
- 1 One touch per card: 659 cards had a film word on three or more pieces. 322 footer winks that repeated a touch were cut (each card keeps at least 3), then about 450 hand rewrites of notes, house lines, cues and dish names (card-ops files audit/ops/r34-*). Left: 13 cards where a character's name shows three times (allowed). Rule in RIPPLE: a film word twice at most, a name three times, a quote never repeated in a note.
- 2 Venue words: campfire stock words are neutral (Fire's Lit, Off the Fire, Drinks, no Session of) unless flavour.camp is "summer" (Addams Family Values, Wet Hot American Summer, Role Models, The Parent Trap, Friday the 13th) or "army" (Arrival, Tropic Thunder). Tea room back page follows the venue kind: a home prints no prices, "Tea Is Served", "With love"; a party or pub its own lines. Kiosk set in a house, yard or farm drops the KIOSK banner and licence. Pub "Dining room open", lab "Hot meals", precinct "Honour box by the kettle". Moved: Tangled to tavern (Snuggly Duckling, Hook Hand note, storybook coin), Up and Lilo & Stitch to home. Gallipoli is Mena Camp Mess, Cairo 1915 with Australian army labels. Layout tracker sheet (not in the repo) needs Tangled tavern, Up home, Lilo & Stitch home.
- 3 Notes: 46 film-first or foodless notes rewritten dish first (Lego Movie, Spinal Tap, Miracle on 34th Street, Croc Dundee II, Cars 2, Fast and the Furious, Amélie, Roman Holiday, Fantastic Four, Jurassic Park and more), 1,875 lower-case starts capitalised in the data, Fargo walleye and Inside Out 2 chamomile match their names.
- 4 Quotes: Thunderball, Matilda and Gladiator II lines are notes; Strictly Ballroom (Fran, "A life lived in fear is a life half-lived.") and Paddington 2 ("If we're kind and polite, the world will be right.") use real lines; Braveheart "Said to the princess"; Van Arckle; Hide-Away Tom everywhere. quoteMarks in app.js puts a real quote inside quote marks on every layout (11 layouts printed it bare, 132 cards). Goldfinger serves English golf club food (rarebit fingers, Dover sole) and keeps the mint julep; American Graffiti's Toad gets a chocolate malted and priceEra 1960s.
- 5 Australian larder: scripts/dish-swap.py swaps a whole dish everywhere (films, dish names and notes, recipes, recipes2, diet, poster edition). 23 dishes on 15 films: no golden syrup dumplings left, damper 14 to 4, Aussie pavlova to 3, fewer lamingtons and sausage rolls (Gallipoli bully beef fritters, mutton and barley stew, plum and apple jam tarts, sweet mint tea, Stella lager; Wolf Creek servo dim sims and vanilla slice; Storm Boy smoked Coorong mullet and apple turnovers; The Dish Parkes show jam doughnuts; Two Hands Darlinghurst tiramisu; Red Dog curried egg crib and Carnarvon mango; Phar Lap Cup day sponge; Thunderdome flatbread and rock cakes; Lighthorsemen labneh and Jaffa orange cake; Sapphires Murray cod bites; Top End crab sliders; Priscilla Silver City pikelets; Croc Dundee II yabby rolls and macadamia pancakes; Mad Max 2 tinned peach crumble).
- 6 Pub, kiosk and prom keep real hyphens (only number ranges become "to"). houseShown: a house line the card had no room for leaves the phone menu and print list too (Josh's rule: only house lines drop).
- 7 Prices (priceFix and check-price-sense): a broth, soup or stew main never above a roast, game or seafood main; a sandwich main stays within 1.6 times the dearest starter but never under the decade band; a premium main can't tie a plain one; pancakes, pikelets and waffles are cheap bites; venison and game count as premium.
- 8 Prep: header times are built from the steps when every step has its minutes (a bake that ends "then cool" is the bake; fridge, overnight and day-before steps are waiting). planMains: tonight's five takes every main first, dropping a second starter, then the drink (Hall Pass lobster rolls). buyBy: shopping lines read as what you buy (herbs by the bunch, juice as whole fruit, a knob of ginger, a quarter cabbage, ground coffee for espresso shots, a jar of pickles, cream to whip). build-seo and tests/cook-times read the new wait rules.
- 9 Look: on desktop a two or three page menu that would shrink under 0.62 shows a page at a time with the dots (Grease, Gallipoli, Tangled notes were 4.5 to 7px). Tombstone's phone title refits once its font lands. Ratatouille's mains sit before dessert. Muriel's Wedding and other 1990s chalkboard cafes print notes in Patrick Hand at full contrast. Jurassic Park's cue says Visitor Center.
- 10 Film pages: "3 cups", "200°C" (steps, method and make-ahead), and "The menu is set at X, from the world of the film."
- Poster editions: scripts/edition-sync.cjs had failed on audit/ops/r31 since review 31, so text fixes stopped reaching the 124 poster editions. It walks sub-folders now and skips ops a later op undoes; re-run after every card-ops apply. Dragnet printed the same coffee tonic twice plus "cold brew" on a 1987 card: now a coffee tonic and a Badge 714 lemon squash.
- Checks (21 Nov, 13:48 to 18:10, two lanes, the 2-CPU box): all node tests pass; check-ripple 1,000 films 0 gaps; check-menu-fit 3 flags fixed (Night at the Museum note, Quantumania "the realm" wink, Last Boy Scout band), then 0; check-price-sense 2 flags fixed (cheap list aligned with priceFix), then 0; check-phone-panels 0 of 1,000; check-print-text 1,000 in 20 batches of 50, 5 flags fixed and re-run clean (White Men Can't Jump board drops its house beer via fit ["s"], Goblet of Fire wink, Jurassic Park notes); check-phone-fit 1,000 pass; check-prep-a4 1,000 pass. render-previews now takes MNS_BROWSER; all 1,000 previews re-rendered (66 min). Cut-notes sweep (scripts/check-cut-notes.py, photo-on dump): 7, of which 4 are the known kids and no-alcohol swaps printing a different word, Fargo (fixed after the dump) and 2 on Night at the Museum's cafe card (open). Repeat check: 14 cards left, all a name three times.
- Review 35 (fresh reviewer, no sight of earlier reviews or this file): 6.5 (docs/review-35.md, screenshots review-35-01 to 16). A stricter read than review 34. Lowest: prices and era money 5.0 (Red Dog, The Dish, Grease order; price lists on army camps, homes, the Wasteland), dish notes 5.5 (film words repeating across a card by venue and place names, e.g. Frosty Palace, Mick, Beersheba, which the check-touch rule does not count because venue words are exempt; real lines tacked on notes without quote marks), template wording 6.0, desktop 6.0 (single wide pages still print notes at about 7px). It also reports the default five missing printed mains on 111 of 141 shared cards, spoon measures in shopping lists and 59 prep headers with an extra "Prep 5 min": not yet checked against this branch's mains-first and buyBy changes.
- Next (waiting on Josh): review 35 in a new chat on a new branch off fix/review-34. Reviews 30 to 34 stay held, deploy together on his go.

## 21 Nov, 6:48pm onwards: review 35, all items fixed (branch fix/review-35 off fix/review-34, NOT deployed, reviews 30 to 35 go live together on Josh's go)

Josh: fix every review 35 item, quick ones first, check each against the real card (dump-cards), extend check-touch for venue and place names, flag rule clashes, then a fresh re-score aiming for 9.5. His call (pop-up): no-pay venues print film words where the price sat (mess "Issue", homes and camps nothing, the Wasteland trades).
- Checked against the real cards first (full dumps /tmp/cards0 to 2): the default five already cooks every main (review 34's planMains), so item 12 was already fixed. Red Dog's 1970s prices are right: the film is set in 1970s Dampier (flagged, kept). Phar Lap's tequila is at Agua Caliente in Mexico (kept). Knives Out keeps "donut", Blanc's own donut speech.
- 1 Prices (priceFix, PF_*, check-price-sense): PF_HAND (a sandwich, burger, roll or taco is never premium and costs at most four fifths of a plated main: Croc Dundee's steak sandwich, Grease's burger, Psycho's steak sandwich), pfVenueK (canteen, lab, hospital, mess, commissary and soldiers' club price at 0.55 of the band: The Dish, The Sapphires), PF_SWEETCAP (a plain sweet per decade, starters 1.8 times: Wonderful Life's sundae 30c), champagne or wine above every soft drink and the cheapest starter (Roman Holiday), jelly is a cheap bite. pfMark marks bare decimals unless a lone "$" heads the column (Psycho's "1.75"); cents print "¢" on non-Australian dollar cards and "c" on Australian ones (Singin' in the Rain). Motel stamp value is data-np.
- 2 No-pay venues: payWord/payFix in app.js read the venue (homes, kitchens, camps, galleys: nothing; mess, prison, base, army: "Issue"; flavour.pay overrides: true where the venue charges, Some Like It Hot, Almost Famous, It Happened One Night, True Grit, Newsies, Dumbo, Princess Bride, Emperor's New Groove, Jumanji 2; "Issue" for Lighthorsemen, Hill 60, Predator, Under Siege, Con Air; "Free" for They Live's soup kitchen; Mad Max 2, Thunderdome and Furiosa trade, Fury Road "Ration"). Lines about paying (prices subject to change, service included, cash only, cover charge) drop off those cards. Takeaway and truck layouts always keep prices. About 150 cards.
- 3 Venue wording: Priscilla to the pub layout (Palace Hotel), Love Actually to the cafe layout, Wonderful Life now at Gower's Drugstore (its lunch counter). flavour.words for Thunderdome ("Trade only. No cash."), Sapphires (no drink minimum or cover charge), Kenny (depot), Paddington in Peru (room, morning bell), Roman Holiday (Antipasti, Piatti del giorno), Australia and Snowy River (station notices). Love Actually signs "A note from the Prime Minister".
- 4 and 5 Quotes: about 110 real lines tacked onto notes are now in quote marks as their own sentence (Muriel, The Castle, Fury Road, Gladiator, Babe, Wizard of Oz, Lock Stock, Jurassic Park, Home Alone and 90 more) or cut where they were song lyrics or misquotes (Grease, Hairspray, Moana, Bring It On, My Fair Lady). Misquotes fixed: Breakfast at Tiffany's ("I'm like Cat here, a no-name slob."), Wolf Creek, Empire, Animal House, Starship Troopers. Croc II and Red Dog's doubtful signed lines are "A note from" lines. All quoted lines are on data/quote-list.json.
- 6 Repeats: scripts/check-touch.py now also counts venue, place and character names across the whole card (any name printed five times or more with two in the food, or four in the food). Two reducer passes (/tmp tools) renamed venue-led dishes, dropped trailing place clauses and spare winks on about 240 cards, plus hand fixes (Grease, Croc II, Lighthorsemen, The Dish, Water Diviner, American Werewolf, Paddington 2, Legally Blonde, Hot Fuzz, Roman Holiday, Animal Kingdom, Blues Brothers, Dirty Dancing).
- 7 Notes: notes that never named the dish rewritten (Young Einstein, Casablanca, Django, Jurassic Park coffee, Paddington in Peru, Top End Wedding and 8 more). Every note ends with a full stop and a lower-case sentence start is capitalised (films.json, dish-notes, house lines, data/recipes and the 124 poster editions); libMenu and the note-length test do not count the closing full stop against the 100.
- 8 Period food: about 30 cards (Rome and medieval Britain lose New World food, no balsamic in 1947, no panko, goat's cheese filo or pancetta before the 1980s, no native Australian pantry before 1990, Croc II's lemon myrtle gin and Turkish bread, Red Dog's radler, Gallipoli's Anzac biscuits before the landing). tests/era-words.test.cjs now checks films set before 1960 or in the old world too.
- 9 Facts: Four Weddings cue and seat card, Danger Close timeline (flavour.slots in canteen: 0600, 1100, Chow, 1540, 1800), Mary Poppins tuppence, Van Arkle.
- 10 Desktop: a card whose notes would read under 11px at column width shows a page, or a wide page in two halves at its clearest gutter, at a time with the dots (pvDesk, cardSmallPx); a sheet with no gutter but two .fx-panel cards shows those (Lebowski). The zoom stops at about 14px notes or a screen tall, centred. Home layout's two recipe cards share one size (data-fitgroup).
- 11 Units: one word for chips or fries per card (52 films), "°C" in the kiosk weather, film pages print metric as decimals ("1.5 L", "375ml"), Rick's Café Américain, Kingsman's tomato sauce.
- 13 Prep: dishTimes adds no phantom "Prep 5 min" when the steps carry their minutes; an all-heat dish reads "Cook 2 hr 50 min"; long waits show in days. buyBy turns spoon and cup measures into the jar, bottle, packet, carton, tub, block or bag (and a spoon of juice into the fruit), dropping the jar line when the same thing is already on the list by weight.
- 14 and 15 Phone and print list: "Skip to the wheel" shows on keyboard focus only; the phone brand line uses the body face. Miracle on 34th Street and Unforgiven names match the card.
- Rule clash flagged: tests/cook-times said prep is never 0 (review 6); review 35 wants headers equal to the steps. Now an all-heat dish shows "Cook X" with no Prep line, and the test only fails a dish with neither.
- Checks (21 to 22 Nov, 8:26pm to about 12:45am, two lanes on the 2-CPU box): all node tests pass; check-menu-fit 77 flags first run (the checker read "Issue" as a thin note, and new quoted lines were missing from quote-list.json: both fixed, 77 lines added), then 0; check-price-sense 2 (Elm Street bar snacks, a True Romance rule the checker lacked), then 0; check-phone-panels 1 (Young Einstein, a note starting with the dish name), then 0; check-phone-fit 1,000 pass; check-prep-a4 1,000 pass; check-print-text 1,000 in 20 batches of 50: first run flagged Raiders and Les Mis because the checker measured the new desktop half view. Fixed: checks, dumps and render-previews set window.__mnsNoDesk, and the print and Save PDF copies drop the view's moved sign and hidden edge words. Second full run (no desk view) 1,000 clean, plus a re-run of the 37 films changed after their batch: clean. All 1,000 previews re-rendered (--stale, about 85 min, 9 timeouts redone), check-ripple 1,000 films 0 gaps. Cut-notes sweep on a photo-on dump: 8, of which 5 fixed (Cliffhanger, Miracle on 34th Street kids card, Road House, Night at the Museum x2) and 3 the known banquet no-alcohol swaps. Notes also live in data/recipes for printed-only dishes: the quote and full stop passes cover them too.
- Review 36 (fresh reviewer, no sight of earlier reviews or this file): 8.2 (docs/review-36.md, screenshots review-36-01 to 16), up from 6.5. Phone 9.2, film pages 9.0, prep 8.8, prices 6.8, template wording 7.0. Main asks: more no-pay venues the venue rule misses (Great Escape POW mess, ranch cookhouses, Shrek's swamp, Dune's sietch, Hogwarts, Pinocchio's workshop, ship and space crews) and cards that say "free" beside prices (Red One, Superman, Boy, Kenny); era prices on The Menu, Lost in Translation, Sinners, Weapons, Crazy Rich Asians; template lines (galley "Laser issue", club cover charge on Casablanca, Sapphires footer, tearoom run-on "The bell for the picture Serve", diner "$8.25 , with" space, Lighthorsemen empty "When to serve", Phar Lap 6pm closing); quotes it still reads as tacked on even as their own quoted sentence (Castle, Babe, Dirty Dancing, Oppenheimer, Shining); mixed straight and curly quotes; facts (Bridget Jones' buffet is Una Alconbury's, White Christmas liverwurst, Ghostbusters work order total, Yul Brynner); Braveheart neeps and tatties and whisky, Great Escape black bean dip, Citizen Kane pavlova, Elvis Graceland 1955; Mr. and Mr on one card; water lines on shopping lists.
- Next (waiting on Josh): review 36 fixes in a new chat on a new branch off fix/review-35, or deploy 30 to 35 first. Reviews 30 to 35 stay held, deploy together on his go.
## 21 Nov, 12:45pm: reviews 30 to 33 live on Josh's go

- main had been replaced at 10:47am by a single commit with no history (40ed7fdb: the old live site plus the Lighter print switch from another chat, branch lighter-print). Its change is folded into fix/review-33: "Lighter print: off/on" in More options, gamma lift 0.62 on A4 pages for Save PDF, Print and Print to fold, saved on the device (localStorage mns-lightprint), test tests/lighter-print.test.cjs. build-data rerun for the stamps.
- main is now a merge of 40ed7fdb and fix/review-33 with this branch's files, so nothing was force pushed. Publish site run by hand.
- Next (waiting on Josh): review 34 in a new chat on a new branch off main.

## 22 Nov, 4:44am: reviews 34 and 35 live on Josh's go

- main had moved on (reviews 30 to 33 went live 21 Nov 12:45pm from another chat, plus the lightPrint load hotfix 1dd280aa). Merged main into fix/review-35 (same lightPrint fix on both sides, kept ours), restamped with build-data, all tests pass, page loads clean. main fast-forwarded to 3e9b075e, Publish site run 44937189879 passed. app.js, index.html and sw.js match live byte for byte.
- Next (waiting on Josh): review 36 fixes (docs/review-36.md, 8.2) in a new chat on a new branch off main.

## 22 Nov, 5am onwards: review 36, all items fixed (branch fix/review-36 off main 13925e10, NOT deployed, held for Josh's go)

Josh: fix every review 36 item, quick ones first, check each against the real card (dump-cards), plan against RIPPLE. Card-ops in audit/ops/r36, whole-dish swaps as audit/ops/r36/*.spec (dish-swap.py input).
- Checked first on a full text dump: the diner "$8.25 , with" space was the dump joining inline spans (the card reads "$8.25, with"); dump-cards now closes those up. Lighthorsemen's empty "When to serve" was payFix cutting the cue because "charge" (the cavalry charge) counted as a pay word: PAYW now only takes cover, service, tray, corkage and room charges.
- 1 No-pay venues: payWord reads swamp, sietch, workshop, cookhouse, bunkhouse, chuckwagon, lifeboat, locker room, green room, backstage, great hall, common room (nothing) and stalag, POW camp, brig (Issue). Where nobody pays, every price goes whatever money the layout printed (galley "12 cr", gold coins, Galleons, £sd). flavour.pay set on 85 films (space and ship crews, ranch cookhouses, family kitchens, castle and palace feasts, North Pole canteens, locker rooms, Hogwarts, backstage, Kenny, Boy, Red One, Superman 2025; Issue for The Great Escape, Aliens, Galaxy Quest, Face/Off). The newspaper badge "FREE. TAKE ONE." is "LATE EDITION". A dump compare shows no card lost prices without a pay flag.
- 2 Prices: pfVenueK reads the venue level (flavour.priceK overrides): school lunchrooms and hawker centres 0.32, five-star hotels 1.8, Lost in Translation 2.6. A spirit or cocktail costs at least the soft drinks, a drink by the glass never more than the cheapest main (Easter Parade, Goldfinger), red beans and rice never above a plated main (Sinners). The Menu prints no dish prices and "$1,250 a head". Weapons' house drink is an apple juice box. Crazy Rich Asians reads as a hawker stall (words).
- 3 Wording: galley prints "Printed below decks" on a sea card (laser line stays in space); Moana 2 and Red One words. Club: drink minimum and cover charge only at a real nightclub, table service before 1950, kitchen words elsewhere (green room, lair, backstage, soldiers' club). Hotel: "In your room, 1919" from the setting year, no tray charge before 1950. The Dish badge words. Tearoom "The bell for the picture" on its own line. Pub: Australian pubs before the 1950s print "Counter meals 12 to 2. Bar shuts at six". Moved: Notting Hill to home (Max and Bella's dinner party), The Babadook to home, Oliver! to campfire (priceEra 1800s). Layout tracker sheet (not in the repo) needs those three.
- 4 Quotes: 88 famous lines cut from dish notes (kept where the line is about the food: RoboCop, The Mask, Goonies, Little Shop, Captain Marvel, Joker and a few more); Mad Max 2, Top Gun and Titanic unquoted lines gone. Curly quotes in the data (22 files) and curlyQuotes in app.js on every card and phone menu.
- 5 Notes: Chicken Run, Star Wars, Minecraft, Shrek (now a real onion dip), Beneath Hill 60, KPop, Apollo 13; repeats cut on Red Dog, Shaun of the Dead, Titanic. 26 notes left under six words by the quote cut rewritten.
- 6 Period food: Braveheart (barley and kale venison, crowdie with brambles, spiced mead, mustard cream, turnip broth), Phar Lap (white bread, lettuce, whisky and dry ginger), Babe cottage pie, Great Escape lentil dip and potato spirit, Citizen Kane meringue, Elvis (Memphis, not Graceland, in 1955), BTTF III whipped cream, Boy tomato sauce, Danger Close curried sausages and corned beef sandwiches.
- 7 Facts: Una Alconbury's buffet, Bob and Betty's midnight snack, Yul Brynner, Rocky at the Spectrum, The Menu's breadless plate, Lebowski's drive-thru double-double. sumFix runs on hand-built menus (the Ghostbusters work order totals its printed lines and keeps its "$").
- 8 House style: Mr, Mrs, Ms, Dr with no full stop (255, film titles kept), °C, Barbie, Great Escape, Nemo, Coco, Project Hail Mary, Rocky, Storm Boy.
- 9 Desktop: the page view starts under 14px notes (was 11). Canteen grain halved, notes darker and 14px minimum.
- 10 Prep: Home Alone, Gladiator II, Happy Feet (fish pie boils its potatoes, wedge has its lemon). WATER_RE takes just-boiled, chilled, cool and cups of water; buyBy turns hot gravy into gravy powder and drops "dissolved in" clauses.
- Ripple: build-match read audit card snapshots taken before a dish was renamed (Red Dog's deck kept the old chips): it uses the live menu when a snapshot dish is gone. edition-sync run after every apply (17 touched films have poster editions). RIPPLE.md has the review 36 rules.
- Checks (22 Nov, 6:00am to 8:10am, two lanes, the box restarted once mid-run and the runs carried on): all node tests pass; check-ripple 1,000 films 0 gaps; check-menu-fit 2 thin notes (The Proposal, Walk the Line, left short by the quote cut) fixed, then 0 on 903; check-price-sense 0; check-phone-panels 0 of 1,000; check-print-text 1,000 in 20 batches of 50, 2 flags fixed (The Menu prop line, Oliver!'s note on the campfire layout) and re-run clean; check-touch and check-notes-first no worse than review 35's leftovers. All 1,000 previews re-rendered (--stale, about 60 min).
- Next: another chat adds the repeat and food-first checks, scripts/swap-dish.cjs and the Aussie larder swaps (about 27 dishes) on top of this branch. Do not deploy until that is merged in; Josh gives one go for everything.

## 22 Nov, 8:04am onwards: three bits ported from wip/review-34 on top of review 36 (branch port/review-34-bits off fix/review-36 705ad824, NOT deployed)

Josh: port the repeat and food-first checks so they block deploys, scripts/swap-dish.cjs, and the Aussie larder swaps where the old dish is still on the card and the swap is truer to the film. wip/review-34 (0850c4de) stays parked, never merged.
- Checks: scripts/check-food-first.cjs and scripts/check-touch.cjs read the data directly (seconds, no browser), unlike main's dump-based check-notes-first.py and check-touch.py, which stay as they are. tests/one-touch.test.cjs runs both, and pages.yml now runs it before every publish.
- Food-first (Josh's pick): 179 cards, 344 dish and house notes rewritten so they open with the food and keep one short film touch, 100 characters or under. Ops in audit/ops/r36-foodfirst. 11 poster editions changed by exact whole-note swap, because edition-sync skips an op whose new text holds the old. 0 of 1,000 flagged now.
- Repeats (Josh's pick): 645 cards already repeat a film word beyond the rule, saved as audit/touch-baseline.json. check-touch fails only on a repeat that is new or counts higher than its baseline (--strict shows all, --write-baseline only after a round that fixed repeats). No card got worse with the rewrites; 4 got better. The baseline is the fix list for review 37.
- Swaps: 18 of the 27 old dishes were already gone from main. 4 applied (audit/swaps): Crocodile Dundee party pies to New York street cart hot dogs and lamingtons to New York cheesecake (the film's New York half), Phar Lap Cup day party pies to members' lawn lamb and mint sandwiches (period), Priscilla sausage rolls to Coober Pedy dugout lamb pies. 5 skipped as no truer: Mad Max 2 stew with mash, Storm Boy billy tea, Priscilla pavlova, The Dressmaker footy final party pies, The Fall Guy oysters. swap-dish.cjs now keeps each file's JSON layout.
- Rules kept over the rewrites: era-words (no "hot honey" before 2010, Austin Powers), spelling (jam, not jelly, Friday), menu-fit (a house note never opens with its own dish name, 19 reworded), no new alcohol words on kids' films (Shrek 2 house drink note). check-sweet-starters reads lamb as savoury.
- Crocodile Dundee has a poster edition (movie-menus.js) with its own menu and shopping list. swap-dish.cjs does not touch editions, so both swapped dishes and the shopping list were changed there by hand (butter, lemons and caster sugar merged). Swap a dish on a film with an edition the same way.
- Fit fixes: West Side Story's longer punch note squeezed two prom notes thin (shortened). The Untouchables and There's Something About Mary ran past their panel in print (notes shortened back near their old length). 4 canteen cut notes that were already on fix/review-36 (Alien: Romulus x2, The Green Mile, Walk the Line) shortened so the whole note prints.
- Checks (22 Nov, 8:24am to 8:53am, on the 181 changed cards; the other 819 are unchanged from fix/review-36's full run): all 33 node tests pass; check-ripple 1,000 films 0 gaps; check-menu-fit, check-price-sense, check-phone-panels 0 problems; check-print-text in 4 batches of 50, 2 overflows fixed; check-phone-fit and check-prep-a4 in chunks of 25, all pass; cut notes sweep on a photo-on dump 0 after fixes; the 7 cards changed during the run checked again on every check. Previews: 162 re-rendered with --stale. check-touch.py (main's dump check) still notes Albert x4 on Hitch, which was already there; it is on the baseline list.
- Next: Josh gives one go for review 36 plus these ports together. Before the deploy, check main is still 13925e10. Review 37 can take the 645-card repeat list (audit/touch-baseline.json).

## 22 Nov, 9:13am: review 36 plus the review 34 ports live on Josh's go

- Fresh independent re-score before the deploy: docs/review-37.md, 7.2 (186 cards; prices 6.0, notes and template wording 6.5). Most faults were already live; Josh chose to deploy and fix review 37 next. American Beauty's "pass the asparagus" x4 (one from the food-first rewrite) cut before the deploy.
- main was still 13925e10, fast-forwarded to 9ff3374e. Publish site run 44960708993 failed once on GitHub's side (deploy-pages found no artifact), passed on re-run. app.js, index.html and sw.js match live byte for byte.
- Next: review 37 fixes in a new chat on a new branch off main.

## 22 Nov, 9:22am onwards: review 37, all items fixed (branch fix/review-37 off main aa994113, NOT deployed, held for Josh's go)

Josh: fix every review 37 item, quick ones first, check each against the real card (dump-cards), plan against RIPPLE, flag rule clashes, then a fresh re-score aiming for 9.5. Card-ops in audit/ops/r37, whole-dish swaps in audit/swaps/r37 (swap-dish.cjs input).
- Checked first on a full text dump (/tmp/d0): every listed fault was on the live cards. Josh's call (pop-up, clash with this morning's larder swaps): Croc Dundee's Walkabout Creek pub serves pub food with no stereotypes (crumbed calamari rings and apple crumble with custard, in place of New York hot dogs and cheesecake; edition changed too, shopping list rebuilt), Priscilla's pies and jelly lose the Coober Pedy names. Croc's 1986 card also loses lemon myrtle (period).
- 1 and 2 Pay: payWord returns nothing on banquet, invite and prom layouts unless flavour.pay is true (Dogma, John Wick 2, Mars Attacks, Strictly Ballroom kept). Taels, ryo, denarii, drachmas, coppers and doubloons count as money. A total line left with no amount hides (Grandma's Boy's Carried over / Running tab). pay "" on Mouse Hunt, Barbarian, Happy Feet, Bambi, Pocahontas, George of the Jungle (now George's Treehouse). Halloween 2018's rye and ginger is a ginger and lime cooler.
- 3 Ghostbusters: work order fees carry data-sum-in, total data-sum ($41.50).
- 4 to 6 Facts: Forrest Gump cue (Bubba's list in the army), BTTF Lou's breakfast plate and yellow layer cake (no 1985 Joey or Doc at Lou's), Godfather and John Wick 2 cues pour what the card serves, 8 "pass the ..." notes name served food (Finding Dory, Galaxy Quest, Birds, Romancing the Stone, Shanghai Noon, Lost City, Winter Soldier, Noelle).
- 7 and 8 Hotel and motel homes: hotel.js reads a home (home, house, manor, mansion, estate, kitchen, penthouse, palace, apartment, family, dining room; flavour.home overrides): "Dinner is served" or "From the palace kitchen", "At home, year", From the kitchen, Showtime, Movie night / Tonight on the hanger, On the fridge, To drink, no tray charge, prices line or form number. motel.js: a rental, cabin, house or kitchen prints "Help yourself. The kitchen never shuts", Key and "Spare key / Lock up after"; a prop that names its checkout sets the key tag (Scream 10am).
- 9 Stadium: with no flavour.score the board counts dishes per course (Course / Dishes / All), no Home v Guests 0 0 0 0; the fourth section is flavour.side (Rinkside, Field level, Sideline, Mat side, Ringside, Pit lane, Touchline, Front of stage, Arena floor, Main hall), default Front row. 24 films set.
- 10 Repeats: a reducer (/tmp tool) trimmed trailing film clauses and spare winks where the dropped part held no food and the note kept six words and its food lead (383 cards, 501 ops), plus hand fixes (American Beauty, Zombieland, Furiosa, Mr. Deeds, What We Do in the Shadows, Chinatown, Unbreakable, The Rock, Free Willy, Jackie Brown, Inside Out, Always Be My Maybe, No Time to Die, Moulin Rouge, Peter Pan). Strict count 645 to 477 cards; baseline rewritten (--write-baseline).
- 11 and 12 Notes: plot-first notes now lead with food (League of Their Own, Bring It On, TMNT II board, Set It Up, Step Brothers, Harold & Kumar, Ghostbusters). Tacked-on lines cut: Lebowski, Jurassic Park (3), Galaxy Quest, Dark Knight, American Beauty, Zombieland, Scream, Homecoming, Maleficent, Dumb and Dumber, Field of Dreams, Starship Troopers, Evil Dead, Se7en, Project Hail Mary, Dead Poets, Five Heartbeats, Creed, The Fighter, Dark Knight Rises, Batman Forever, Hobbit, The Flash, Fox and the Hound. Kept where the line is about the food (RoboCop, The Mask, The Witch, Goonies, True Romance, Wallace & Gromit, Captain Marvel, Joker, Little Shop).
- 13 Prices: pfVenueK prices a snack stand, candy shop, concession or drive-thru at half (Sandlot 1962, Willy Wonka); priceK American Beauty 0.45, Sweet Home Alabama 0.65. A cocktail costs at least any bar snack (Casino Royale's Vesper); a coffee or tea is never dearer than the cheapest starter (Bad Boys' cafecito). Hash browns, doughnut holes, spiced and boiled nuts, ice pops are cheap bites. League of Their Own takes priceEra 1930s-40s.
- 14 and 15 Alcohol: kids and family cards lose "wine glasses", ", no alcohol", "on the rocks", "Every drink is alcohol-free" (placemat now "Soft drinks only"), the asterisk line with no asterisk, "Overheard at the bar" (tiki: on the island), "Bar snacks" (bartab: Snacks), "Last orders" (kiosk: Kitchen shuts, homes too), "From the Cellar" (banquet: The Cordials when nothing poured is alcoholic), Ratatouille's "La cave" (Les boissons). Silence of the Lambs: sangria swapped to its alcohol-free cooler, house Chianti to iced tea, cue reworded. Bad Boys' precinct mojito is a mint crush (edition too).
- 16 Place: printed names and notes on non-Australian cards say cod, catfish (Sweet Home Alabama), walleye (Fargo), perch, trout (Hobbit, Narnia), sea bass, crawfish (Raising Arizona), chicken, sausages, gas station; recipes keep flathead for an Australian shopper. Spider-Man Far From Home is the Midtown Tech Euro Trip. Pirates' gumbo reads chicken and smoked sausage.
- 17 Period: tests/era-words also checks broccolini, edamame, togarashi, wasabi mayo (1995), za'atar, sumac, nigella (2000), salted caramel (2005), whipped feta, espresso tonic (2012) and sliders (1985) against the year set; 35 films fixed (Karate Kid, Wonka, Wall Street, Roger Rabbit, Lebowski, Fantastic Beasts, League, Dressmaker vanilla cream and more), local food kept (Gallipoli, Water Diviner, Lighthorsemen, Mulan, Mamma Mia, Blade Runner). White Castle sliders stay on Harold & Kumar.
- 18 Template: Notting Hill "From Max and Bella's Dinner Party", Wolverine tagline, tavern signed notes say "A note from" once, club rule line varies per card, US precinct "Coffee can by the pot" (kettle stays on Australian and British cards), tea room drops "Prices include tea for one" when tea is on the menu, Walk Hard words.
- 19 Names: Van Arckle, Huffhines, E.T. learns / raids, one favour.
- 21 Shopping: "spring roll wrappers" (planCont), "1 knob ginger" from a piece in cm, one aisle per item, the same buy in two aisles added up ("4 sheets of puff pastry"), neutral oil is vegetable oil and full-cream milk is milk, a bare line names its pack ("1 bottle tomato sauce", "1 tin sweetened condensed milk").
- 22 Prep: The Castle's kabana and cheese steps, film line out of the method; 554 serve, pour, arrange and garnish steps at 3 to 4 min with prep_min dropped to match; Make ahead label larger.
- 23 Film pages: build-seo reads each hand-built menu's printed name (Pulp Fiction's "Buddy Holly chicken"), no Vegetarian tag on drinks, no "On the printed menu" tag.
- 24 Godfather: the 1940 market photo's blurred patches cloned over (market-1940-24f193.webp), phone tag "Louis' in the Bronx. Try the veal."
- 25 Dish repeats: blinis varied on Strictly Ballroom (trout), Kenny (roast beef and horseradish), BvS (crab), Slug Club (potted prawns), Dark Knight (prawns); za'atar on Eternals, Aladdin 2019, Jumanji 2; White Christmas cheese straws, Stuart Little pigs in blankets. Still a stock list: about 40 blini cards and 45 cheese puff cards (later round).
- Rule clash flagged: Josh's earlier larder swap (Croc Dundee New York dishes) against the venue (Walkabout Creek pub); Josh chose pub food.
- Checks (22 Nov, 10:28am to about 1:30pm, two lanes on the 2-CPU box): all node tests pass; check-print-text 1,000 in 20 batches of 50, 0 flags; check-menu-fit 1 (Shrek 2's palace printed "On the fridge": a palace, storybook or pre-1930 home says "From the kitchen"), then 0; check-price-sense 2 (Saw II doughnut holes: checker's cheap list now matches priceFix; League's franks tied the dearest main, now a hot dog plate), then 0; check-phone-panels 0 of 1,000; check-phone-fit 1,000 pass; check-prep-a4 1,000 pass; changed films re-checked on every check. Cut-notes sweep on a photo-on dump: 5, of which 3 the known banquet no-alcohol swaps and 2 fixed (The Proposal, They Live). check-touch baseline rewritten at 477 cards (from 645). Previews: all 1,000 re-rendered twice (the price code changed mid-run), --stale.
- Review 38 (fresh reviewer, no sight of earlier reviews or this file): 6.3 (docs/review-38.md, screenshots review-38-01 to 16). A stricter read than review 37's 7.2; it reports faults in places other than the ones review 37 fixed. Dish notes 5.0, template wording 5.0, prices 5.5. Main asks: notes ending on a plot fact or a bare line (Friday, Bolt, Snowy River, Meet the Parents) and notes repeating their dish name (She's All That); broken punctuation ("Red's answer:.", "..", 29 notes with no full stop); people paying at more homes and private events (Henry Jones's study, Pongo's flat, Basil's digs, Hook's feast, two proms); prices (You've Got Mail melt 28.75, Quick Change check, too many year-as-price jokes, 49 cards price only some dishes); template words (Finding Nemo's fish tank as a beach kiosk, Storm Boy kiosk licence, Geppetto's coin of the realm); period and place food (Jaws michelada, Lebowski nigella and feta still on the hand-built card, Kings Cross pie floaters); cues differing between card, phone and prep (Goodfellas, Ghostbusters, Untouchables); prep timings and 90 shopping lists with duplicate lines (salt, watermelon, oranges); film pages listing the alcoholic version of a drink (Lord of the Rings, Ratatouille); desktop full-size notes at 7 to 10px; phone skip links floating over content.
- Next (waiting on Josh): deploy review 37 on his go (check main is still aa994113 first), then review 38 fixes in a new chat on a new branch.

## 22 Nov, 2:30pm: review 37 live on Josh's go

- Publish site had failed on GitHub's side (deploy-pages found no artifact a second after the upload finished, the same glitch as 9:13am). Re-ran run 44983253544: passed on attempt 3 at cb3c7c03. No workflow change.

## 22 Nov, 2:30pm onwards: review 38, all items fixed (branch fix/review-38 off main cb3c7c03, NOT deployed, held for Josh's go)

Josh: fix every review 38 item, quick ones first, check each against the real card (dump-cards), same rules as review 37, then a fresh re-score aiming for 9.5. Card-ops in audit/ops/r38 and audit/ops/r38-notes.
- Checked on two full text dumps (/tmp/d0 before, /tmp/d1 after the first pass). Every fault the review quotes was on the live cards.
- 1 and 2 Notes: 1,293 shared-layout notes changed. A tail sentence with no food in it (plot recap, bare quote) or a sentence repeating the dish name was cut where the rest kept six words (784); 489 short or name-first notes were rewritten food first by hand (192 + 297 + 20 + fixes), 31 missing full stops added. tools: the dump read by a notes check (food words from every shopping list), then card-ops by exact note. Names: Raya's Boun's prawn boat bites, Office Christmas Party's Mary, Aladdin's Agrabah x3 cut.
- 3 Broken text: "..", ":." and "so much..." fixed in data, formats.js and the editions (Us, Alien Resurrection, Toy Story 4, Hook, Untouchables, E.T., Bad Boys, Groundhog Day, Night of the Living Dead).
- 4 Pay: PAY_HOME also reads study, flat, digs, safehouse, shack, bell tower, webcam room, bedroom, dorm, loft, lighthouse, houseboat, caravan, trailer, feast, welcome or private dinner, prom, formal, wedding, shower. A hand-built spec can set pay (Hook, Frequency, Analyze This, Mary, She's All That set pay ""). PAYW also strips "Bill No.", "Coin of the realm", "subject to change" and tab lines, the split no longer breaks at "No.", and a card with no price nodes still loses those lines. pay: Big Daddy and Pineapple Express "", Last Starfighter true.
- 5 Prices: You've Got Mail back to its drawn 1998 prices (a 24.00 party platter had pushed the melt to 28.75); Quick Change's check 2 wings 8.50, total 48.50; year-as-price retired on Ghostbusters II (hot dogs 4.50), Splash (lobster 18.50), Tootsie (14.50), Working Girl (24.50 a head), kept on Trading Places and Bugsy; school cafeterias price as school lunchrooms (Homecoming); Ant-Man and the Wasp priceK 0.6; Graffiti's Chubby Chuck note.
- 6 Template words: kiosk reads shack, tank, hut, study, digs, hideout, treehouse, trailer, caravan as a home; Nemo and Storm Boy beach:false with their own strip (tank report, On the Coorong). Bar tab, lab and stadium have home versions (bartab homeV; HOME_WORDS in app.js for lab and stadium; flavour.home false keeps The Martian's Hab and I Am Legend's pantry on ration words). words on Grandma's Boy, Hercules, Breakfast Club, Office Christmas Party, Muriel's Wedding.
- 7 Period: Jaws and Lethal Weapon red eye (not michelada), Lebowski hand-built flatbread text matches the card, 101 Dalmatians poppy seed and pepper crisps, Princess and the Frog caramel bananas, Rosemary's Baby ginger and mint shots, Muriel lime cheeks and passionfruit yoghurt, Two Hands Harry's Tiger meat pies (Sydney, not Adelaide floaters), Brave swede and potato, cake truffles on Saturday Night Fever, Men in Black and Rocky IV, Moana coconut cream, Raiders semolina cake. era-words also checks michelada, bananas foster, turmeric shots, cake pops, nori salt, chilli lime salt, coconut yoghurt. Gallipoli's Egyptian camp food kept (review 37 call).
- 8 Cues: 38 poster editions printed their own cue; each edition cue is now the film's P, so card, phone and prep print one.
- 9 Prep: 29 rice steps 18 min, 2 meat braises 90, 2 cabbage braises 45, 33 overnight steps 480 (the plan puts them the night before), "keep cold until serving" 0.
- 10 Shopping: shopTidy (end of shopLines) adds up the same thing across aisles and units (watermelon and flesh, oranges, lager ml into bottles or cans, ginger in any form into knobs, small and large, counts beside weights), one salt line and one pepper line ("salt, salt flakes and pepper"), and drops serving and prep clauses ("plus extra to serve", "(whip it)", ", crumbled", "to taste", "(for the cornmeal)"). tests/shop-lines: Moana's mint line reads "1 handful mint leaves".
- 11 Film pages: kids, Christmas and wizard pages use the alcohol-free dish (DRY_THEMES), drop alcoholic extras, Ratatouille's spec prints "A good grape fizz", Anchorman's drink is "Glass Case of Emotion". New scripts/check-pages.cjs (and tests/pages-match.test.cjs): every page dish is on its card, 0 now. Not added to pages.yml (Josh: ask before changing the workflow).
- 12 Desktop: the full size view opens where notes read at 13px or more (fit, else fit to width and scroll, else the half view's panels, else zoomed). Fit still fits the screen.
- 13 Phone: the skip link sits at the top of the page (absolute), and the Spin bar hides over the footer credits.
- 14 Words: à la king, à la mode, gruyère, crème brûlée, crème fraîche everywhere (app.js cheese regex reads both); Happy Gilmore and Pocahontas buttermilk scones; Muppet Treasure Island cabin boy's punch; Three Men and a Baby nappies.
- Checks (22 Nov, 3:23pm to 6:45pm, two lanes on the 2-CPU box, session server restarted once at about 6:10pm and the runs carried on): all node tests pass, plus the new tests/pages-match.test.cjs; check-print-text 1,000 in 20 batches of 50, 0 flags, and the first 150 re-run after the late note rewrites, 0; check-phone-fit and check-prep-a4 1,000, 0, and the first 250 re-run, 0; check-phone-panels 0 of 1,000; check-touch 0 new (460 on the baseline, was 477); check-food-first 0; check-ripple 1,000 films 0 gaps. check-menu-fit and check-price-sense ran out of memory on all 1,000 in one page under load: queued again in chunks of 125 (results in /tmp/ck/mf-*.txt and ps-*.txt if the box kept them; re-run in chunks next chat). Cut-notes sweep on the photo-on dump, films 500 to 999: 1, Violent Night (a known banquet no-alcohol swap); films 0 to 499 not swept yet. Previews: all 1,000 re-rendered (--stale), 8 timeouts redone.
- Re-score (fresh reviewer, no sight of review 38, this file or the ops): docs/review-39.md, 6.5 (screenshots review-39-01 to 11). Up from 6.3, a stricter read that went wider. Its main asks for review 40: film pages leave out house lines (1,057 dishes on 622 cards), 879 page notes differ from the card, 26 dry pages still describe alcohol in notes (Last Christmas, Desolation of Smaug); 462 notes still end on a non-food sentence and 413 repeat the dish name (its own script, wider than check-food-first); family homes on the takeaway layout print delivery words (The Big Sick, Big Daddy, Blue Beetle, The Heat, Turning Red), Dogma banquet "$47.50 per cover", National Treasure "Return tray to the hatch", Hocus Pocus 2 "FORMAL, CLASS OF 2022"; 86 cards print no cue (73 hand-built, 10 bar tabs) and Twins' cue is broken ("when Griddled until done"); prices follow the layout not the venue (Toy Story 4, Venom 2), Glass Onion and Godfather Part II parties still priced; era words (chipotle mayo 1981, hot honey 1947, chilli honey and cold-fermented pizza 1993, whipped ricotta 1986); shopping still buys butter twice on 26 lists, eggs plus yolks or whites on 80, keeps "for frying" and "pinch" lines.
- 22 Nov, 6:51pm: deployed on Josh's go. main fast-forwarded cb3c7c03 to fafa8f11, Publish site run 45004718073 passed first time.
- Next: review 39 (docs/review-39.md, 6.5) in a new chat on a new branch off main.

## 22 Nov, 6:58pm onwards: review 39 started, Muppets and phone reading views (branch fix/review-39 off main 5304a264, NOT deployed, held for Josh's go)

Josh: fix review 39, quick ones first. Before starting, Josh asked if the fun was going; it was (scripted cuts of note tails since review 37). New locked rule below.
- Rule (Josh, 22 Nov 6:58pm, locked): keep the fun. A note leads with the food, then a touch tied to the food or how it is served ("Drum solo optional.", "guaranteed frog-free"). Plot recap with no tie to the dish is rewritten into a food gag, not cut by script. Hand-built one-offs keep their voice and are only touched where something is wrong. Name repeats and contradictions still get fixed.
- Muppets, all five (test of the rule, Josh's pick): The Muppets 2011 Muppet Theater snack bar rebuilt (Swedish Chef's flying meatballs, balcony box popcorn, Fozzie's pull-apart cheese cob, Animal's drumstick chicken, Miss Piggy's croque monsieur, Kermit's green peppermint slice, fizzy lime float; steak frites, Mary's plot chicken and diner fries gone; swaps in audit/swaps/muppets with recipes, veg versions and shopping). Muppet Movie notes rewritten as food gags. Treasure Island loses world:storybook so it prices in £sd, not "gp". Take Manhattan: honey buns for the Aussie honey joys, Rizzo's rat crew, salad note says chicken (the recipe's meat), Pete x6 cut, tagline. Christmas Carol turkey note. Ops in audit/ops/muppets. Friday's slider note names beef (check-food-first's word list lost "patty" with the honey joys).
- Found on the way: a kids card's house drink "Dry ginger ale" printed as "Dry ginger sparkling apple juice fruit punch" on The Muppets 2011 (not from KDRY, which leaves ginger ale alone; replaced the drink, cause not found yet; sweep other kids cards with ginger ale in the review 39 pass).
- Phone (Josh's pick, 'auto-zoom to columns'): cardFaces now wraps cardFaces0. On a phone, any view whose small print would draw under 10.5px is cut on the words (columns at clear gutters, then bands at line gaps) into reading views cropped to their text and scaled to the screen; only blocks with a dish line become reading views, the whole page stays one swipe back; tall blocks are cut at a line gap to about a screen. pvFirstDish opens on the first reading view with a dish (counted inside its own box). pvMask measures the scale the card is drawn at right now (a turn may still be sliding). Panel cuts can start right at the text (the ends of a long clear run), so no photo sliver at the edge (Muppet Movie phone, The Muppets desktop half view). Desktop unchanged otherwise.
- Phone result, opening view on all 1,000 (probe at 390): notes 11px or more on 555, 9 to 11px on 252, 7 to 9px on 182, under 7 on 11 (before: most 6 to 9). Still small: one wide column with long one-line notes (campfire 49, galley 24, banquet 19, hand-built 18, prom 16, tea room 14, newspaper 10). check-phone-panels 0 of 1,000. All node tests pass.
- Not done yet: everything else in docs/review-39.md, and the checks review 38 left unfinished (menu-fit and price-sense in chunks of 125, cut-notes on a photo-on dump of 0 to 499).
- 22 Nov, 8:33pm: deployed on Josh's go. main fast-forwarded 5304a264 to cdd6b331, Publish site run 45012726583 passed first time (live app.js?v=ffaee2b5).

## 22 Nov, 8:32pm onwards: review 39 carried on (branch fix/review-39)

- Josh (phone): The Muppets 2011 menu didn't open cleanly or swipe right. Cause: pvReadViews added a reading view that was nearly the whole candy bar panel, so the card opened on dot 4 of 4 with dots 3 and 4 the same menu. Now a single reading view at 85% or more of its panel's width and 80% of its height takes the panel's place. check-phone-panels 0 of films 0 to 249, all node tests pass.
- 22 Nov, 8:50pm: that fix live on Josh's go. main 6f5f3d95 to e54abdd1, Publish site run 45014264689 passed (live app.js?v=df632adf).
- Josh's call: hand-built one-offs with no printed Showtime cue get a cue strip along the foot of the card in that card's own colours and font (card a touch taller).
- 22 Nov evening (Josh's screen recording): The Muppets 2011 still opened on the poster on his iPhone. The opening view was picked once, before the photos loaded, and stuck. Now scalePreview picks it again on every layout until the person turns a page (card._pvUser set in pvGo and the swipe end), and the lib path lays out once before the photos load.
- Josh: Men in Black was 8 swipes. pvReadViews now keeps only the first page as a whole-page view; later pages go straight to their reading views, and a page with fewer than two dish lines (a cover's special) stays whole with no reading view. Men in Black 5 views, Muppets 3; one film per layout (46): at most 6.
- 23 Nov, 5:15am: that fix live on Josh's go as a hotfix off main (main e54abdd1 to ec07f515; the branch's other review 39 work was not included). check-phone-panels 0 of 1,000 on the hotfix, all tests pass. Publish site run 45059450717 failed once on GitHub's side (no artifact), passed on re-run (live app.js?v=1e6002f6). Merged into fix/review-39 with -s ours (same change already there).
- The session restarted overnight and the background check lanes stopped part way. Done before the stop: menu-fit and price-sense 0 to 374 clean.

## 23 Nov, 5:29am onwards: review 39 finished (branch fix/review-39, NOT deployed, held for Josh's go)

Josh: carry on review 39, quick ones first, same rules, checks in chunks, hold the deploy, then a fresh re-score aiming for 9.5. Ops in audit/ops/r39 (prices, era, place) and audit/ops/r39-notes (notes), swaps in audit/swaps/r39. Before dump in /tmp/d0 (gone with the box).
- Done earlier on the branch (22 Nov): cue strip on hand-built cards, takeaway home words, venue words, Twins, Lady and the Tramp, film pages from data/card-print.json.
- 6 Prices: flavour.priceK on the cafes (Toy Story 4 0.6, Venom 2 0.5, Zootopia 0.55), bar tabs (Rocky V 0.6, From Dusk Till Dawn 0.55; Se7en stays), Hop 0.5. Despicable Me 2 left at 18/22 (inside its band, a sit-down place). No prices: Glass Onion pay "", Godfather II spec pay "" (cover block now "for the toast", "With every seat", pesos line gone), Catch Me pay "Included", Analyze This drinks line and sambuca price out of formats.js. Plain house lines swapped: Last Starfighter mini corn dogs, Pikachu sparkling lemonade, Beethoven vanilla malted, Ready Player One iced lemon tea. Mad Max already priced its drinks.
- 7 Era and place: about 60 cards (chipotle mayo, chilli and hot honey, sriracha, panko, cold-fermented, whipped ricotta and goat's cheese, butterfly pea, skillet cookie, street corn, elote, poke, bao, chimichurri, jalapeño poppers, salted caramel) swapped per film with substring card-ops so recipes and shopping change too. Local food kept (Mexico, Hawaii, Hong Kong, space films). tests/era-words checks all of them by the year set and now reads the house lines. Smaug trout, Thor at Jane's flat in Greenwich, Ratcliffe's pie. Dish swaps with recipes: Pocahontas cornmeal ashcakes, Great Escape jam drops, Tango & Cash cherry cola, Krampus pork schnitzel (veg: eggplant), Oz toffee apples, Narnia Tumnus's eggs and soldiers (no second sardines), Beethoven and Nutty Professor lemonades (no butterfly pea).
- 8 Shopping: shopTidy strips "for frying", "pinch", "to grate", "cooled", "for the sauce", "juiced for 90ml", soft butter; a pack line goes beside a measured amount before the merge (oil bottles no longer add up like drinks); condiments get their pack (jar of pickles, bottle of tomato sauce); "salt and cracked black pepper" merges. New shopTidy2: eggs plus the larger of yolks and whites, ice cream by the litre (scoop 60ml), one cheese by the gram (slice 20g), white bread by slice or loaf, the same pack twice. Counted on all 1,000 (shopLines on the film data): for frying 170 to 0, pinch 156 to 10, eggs 78 to 10 (quail and chocolate eggs left), cheese 27 to 2, ice cream 11 to 0, bread 6 to 1. 11 overnight steps set to 480, "(included in cook time)" gone from 10 recipes.
- 2, 3, 9 Notes, under Josh's fun rule (no scripted cuts): about 700 rewritten by hand. 87 tails and bare lines, 229 restatements of the dish name, about 340 more plot tails (house lines mostly), 21 three-sentence notes, contradictions (Black Widow jam, Rosemary's Baby gimlet, Running Scared prawn fritters, Great Escape lentils), Dreamgirls cut-off. About 80 food-tied gags kept as they were. Hand-built: full stops on 97 notes, She's All That food first. check-touch baseline not rewritten (447 known, 0 new); check-food-first 0; note-length 0.
- Film pages: render-previews --all (47 min, 3 workers) filled data/card-print.json for all 1,000. check-pages read only films.json for the "on the card" list, so it called every house line missing (1,072): it now counts the printed list and house lines. build-seo drops "(alcohol-free)" from dry page names (the card never prints it). Nine family cards lost cooking alcohol (Batman Returns beer batter, Gremlins and Into the Woods cider gravy, Four Christmases lager and red wine, Deathly Hallows 1 steak and onion pie, Hunchback, It's a Wonderful Life, Krampus punch). check-pages 0.
- Phone: Things to Do in Denver opened on blank paper. The cue strip grew its square pages to portrait, and cardFaces guessed "portrait pages sit side by side". cardFaces and cueStrip now read stacked or side by side from where the pages sit. check-phone-panels 0 of 1,000 after the fix.
- Checks (23 Nov, 7:05am to 9:08am, two lanes): all node tests pass, ripple 0 gaps; check-print-text 1,000 in 20 batches of 50, 2 flags fixed (Kingsman footer wink order, A Goofy Movie line shortened) and re-checked; check-menu-fit 1,000 in 8 chunks of 125, 1 flag (Catch Me's "Included" read as a note: the checker now reads it as a pay word); check-price-sense 1,000, 0; check-prep-a4 and check-phone-fit 1,000 in chunks of 100, 0; check-phone-panels 0 of 1,000 (re-run after the Denver fix); cut-notes on a photo-on dump of all 1,000: 4, the 3 known banquet swaps plus 10 Things (shortened, re-checked 0). check-touch 0 new (447 on the baseline, not rewritten). Previews --stale after the last fixes.
- Re-score (fresh reviewer, no sight of earlier reviews, this file or the ops): docs/review-40.md, 7.3 (screenshots review-40-01 to 12). Up from 6.5. Prices 8.5, dashes 9.5, phone 8.5, desktop 8.5, film pages 6.5, notes 6.0. Its main asks for review 41: about 490 notes still carry a second sentence or comma clause of plot (its test is stricter than the fun rule: it counts any non-food second sentence); film pages for the 97 hand-built menus show different notes and 147 dishes the card never prints (shared layouts match: 2 of 6,974); 13 kids, Christmas and wizard cards still print alcohol (Red Dog shandy, Treasure Planet stout, Die Hard Old Fashioned, Love Actually mulled wine) and 7 pages; 66 prep sheets say overnight but start the same day (Arthur, Godfather risotto); about 130 shopping lines with method words (zested, separated, "for the pots"), "1 packet sugar" beside caster sugar on 34; sliders on 38 pre-2005 cards, cold brew, edible glitter; Australian words on 13 American cards (potato gems, esky, fairy bread) and 17 recipes buying flathead for a cod or trout note; prom headings at house parties, takeaway words at family homes still on 5.
- Next (waiting on Josh): deploy review 39 on his go (main is ec07f515), then review 40 in a new chat on a new branch.
- 23 Nov, 10:05am: deployed on Josh's go. main fast-forwarded ec07f515 to ecd340b2, Publish site run 45086401291 passed first time (live app.js?v=1da07c71).

## 23 Nov, 10:15am onwards: review 40 (branch fix/review-40 off main ce4400d0, NOT deployed, held for Josh's go)

Josh: quick ones first (alcohol on family cards and pages, overnight prep sheets, shopping words and doubles, Australian words and flathead, era words, prom and takeaway words at homes), then rebuild the 97 hand-built film pages from what the card prints, then the notes pass under the locked fun rule; same rules; hold the deploy; fresh re-score aiming for 9.5. Ops in audit/ops/r40. Before dump /tmp/d0 (gone with the box).
- Josh's calls (pop-ups): Die Hard and Love Actually keep their drinks (adult Christmas films, true to the film) and are left out of this review's alcohol check; they can go in a later review.
- Alcohol: DRY_FILMS in app.js, the 34 films TMDB files under Family off the dry themes (Red Dog, Treasure Planet, School of Rock, Phar Lap, Turner & Hooch, Father of the Bride, Flash Gordon, Snowy River, Hocus Pocus and the rest), print alcohol-free everywhere (dryFilm used by dietMenuOnly, dietKeyF, dietMenuDish, planDish, dryNow, build-seo, check-pages). tests/dry-family.test.cjs keeps the list whole; dry-plan reads dryFilm. "No alcohol" and "no rum" tails rewritten as food lines (Flash Gordon, Hocus Pocus, Jumanji, Incredibles, Spider-Verse); Fantastic Beasts' "splash of gin to the grown-ups' cups" gone.
- Prep: planWhen and the sheet header say "start the day before" for an 8 hour wait and for any dish whose method or shopping says overnight, the day before or the night before (prepSaysOver); Shutter Island's "(not counted in the time)" gone.
- Shopping: shopTidy3 after shopTidy2 strips method clauses (keeps "(1 jar)", "(or 1 small eggplant)", "cooked" lobster) and folds sugar into caster sugar, ice cubes into the bag, juice by the fruit into whole fruit, maraschino and cocktail cherries, the same cream twice. tests/shop-lines updated (one milk line, limes counted whole).
- Era: data/film-set-year.json (79 period films with no priceEra). tests/era-words gets a review 40 block (set year first; dish lists, house lines, hand-built specs and editions). About 110 cards swapped: sliders before 2005 to mini burgers, rolls or little sloppy joes (Harold & Kumar keeps White Castle's), cold brew, edible glitter, brown butter cookies, hot honey, lime crema, fish tacos, ciabatta, tiramisu, chipotle, mezcal, panko, elderflower on American cards, aioli; local food kept (Hawaii poke, Japan matcha, The Good, the Bad and the Ugly's mezcal); Desperado's mezcal margarita is a tequila one.
- Overseas words: 61 cards (potato gems to crispy potato bites, esky to cooler, fairy bread to sprinkle toast, rockmelon to cantaloupe, lollies to candy or sweets, ice blocks to popsicles or ice lollies, kumara, party pies, sanga, chook); Australian-set ones kept (Babadook, Finding Nemo, MI2, Top End Wedding, Anyone But You). Fish: 19 recipes buy "cod or flathead" (trout, catfish, perch) to match the note.
- Venue words: prom layout house-party version (Animal House, Superbad, House Party, Weird Science, Monsters University, Legally Blonde, Barbie, Neighbors); takeaway at a home "Pass it round" and "on the table by the opening credits"; Always Be My Maybe and Dude, Where's My Car pay ""; Escape from New York spec pay ""; Fantastic Beasts lab words for a bakery; A Christmas Story moved to the Parker Kitchen (home, meatloaf fits); airline starters Included; kiosk water cold on British cards (About Time); Desperado priceK 0.55.
- Contradictions and plain items: Bridesmaids cheese curds note and "cheese curds or haloumi", Home Alone milk is the malted and pizza cut in triangles, Superbad pizza note, Dumb and Dumber road snack mix, Animal Kingdom onion dip, Child's Play crispy marshmallow squares, Scary Movie baked brie, Captain America Coney Island franks.
- Notes (fun rule): /tmp detector (second sentence with no word from the dish's own name, method or shopping; comma plot tails; name repeats) found 366 notes on 307 cards; 340 rewritten food first with a touch tied to the food or serving, about 45 good gags kept (Muppets, Hydra "Cut one, get two", Bruce's soup). check-touch 0 new (443 on the baseline, not rewritten).
- Hand-built film pages: render-previews saves data/card-print-hb.json (each phone dish, the card's own name when it prints a different one, the card's words, the phone recipe, printed or not); build-seo builds the 97 hand-built pages from it; check-pages compares names, notes and recipe lines.
- Desktop: tearoom notes a touch larger (13px floor, full ink).
- Found on the way: Kingsman's footer touched the cue after its rib roast note grew a line (note shortened); Red Dog and Turner & Hooch drinks and cooking made alcohol-free at the source (ginger beer, fish stock, sparkling apple juice) so the swap no longer prints "radler" or "steamed in grape juice"; Weird Science notes; Hocus Pocus apple doughnuts (Australian cider is alcoholic); School of Rock and Flash Gordon notes; takeaway homes hide the order number ranges.
- Checks (23 Nov, 11:46am to 1:36pm, two lanes then three): all node tests pass, plus tests/dry-family; check-print-text 1,000 in 20 batches of 50, 1 flag (Kingsman, fixed and re-checked); check-menu-fit 1,000 in 8 chunks, 0; check-price-sense 1,000, 0; check-phone-panels 1,000, 0; check-phone-fit and check-prep-a4 1,000 in chunks of 100, 0; check-pages 0 (hand-built pages now compared too); ripple 0 gaps; check-touch 0 new (443 on the baseline, not rewritten); cut-notes on a photo-on dump of all 1,000: 6, all alcohol-free swaps printing their own words. Previews: 456 rerendered plus --stale passes.
- Re-score (fresh reviewer, no sight of earlier reviews, this file or the ops; Die Hard and Love Actually out of scope for alcohol): docs/review-41.md, 7.9 (screenshots review-41-01 to 09). Up from 7.3. Film pages 6.5, notes 7.0, Australian English 7.5, period 8.5, prep and shopping 8.5, desktop 9.0. Its main asks for review 42: shared-layout pages still list 133 dishes the card does not print and 20 dry pages carry alcohol in recipes (Violent Night stout, Fantastic Beasts gin, Miracle 1947 red wine); about 190 notes still end on plot and 86 restate the dish name, 13 notes cut mid-sentence; Australian words on about 330 overseas cards by its count (prawns in Forrest Gump, Maths and Sport on US canteens, Napoleon Dynamite's tater tots, which the spelling test keeps on purpose); recipe plurals and doubled words ("star anises", "iced coffee coffee"), about 120 shopping lines with thawed, split, cleaned; phone tab names that don't say the course; lab words on Fantastic Beasts, I Am Legend, Despicable Me, Inside Out, Saw; Jingle All the Way "Dementor not invited"; data/film-set-year.json needs more period films (Brave, Three Amigos!, Pinocchio, Hercules).
- Next (waiting on Josh): deploy review 40 on his go (check main is still ce4400d0 first), then review 41 in a new chat on a new branch.
- 23 Nov, 2:00pm: deployed on Josh's go. main fast-forwarded ce4400d0 to 1af947f2, Publish site run 45109134280 passed first time.

## 23 Nov, 2:12pm onwards: review 41 (branch fix/review-41 off main 4c6f2014, NOT deployed, held for Josh's go)

Josh: quick ones first (alcohol on dry film pages, page-only dishes, recipe plurals and doubled words, shopping method words, phone tab names, lab words, Jingle, Good Burger and Wish doubles, Bruce Almighty steep, more set years), then Australian words on overseas cards, then the notes pass under the locked fun rule; same rules (no new repeats beyond audit/touch-baseline.json); hold the deploy. Ops in audit/ops/r41 (quick ones, era, lab words), audit/ops/r41-aus (US words), audit/ops/r41-notes (notes). Before dump /tmp/d0 (gone with the box).
- Film pages: build-seo keeps a shared-layout page to the dishes in data/card-print.json (133 page-only dishes off 130 pages, Turner & Hooch's fish and chips) and runs the app's own dryText (loaded from app.js) over every line of a dry page, recipes and method included (Violent Night ginger beer, Fantastic Beasts cucumber juice, Miracle 1947 grape juice). Count lines use the app's planPlural and planOne. check-pages now fails on a page dish the card does not print and on any alcohol word on a dry page.
- Recipes: planPlural and the step scaler leave star anise, passionfruit, trout, bratwurst, chorizo, zucchini (and salmon, tuna, shrimp, squid and the like) as they are; the head noun before "to" or "for" takes the plural ("8 whole strawberries to top"); bowl counts as a container; the You need list keeps "80°C". Doubled words fixed at the source (caramel sauce, chilli powder, iced coffee, soft rolls, feta dip, aromatic bitters).
- Shopping: SHOP_METHOD also drops thawed, defrosted, split, cleaned, debearded, warmed, pulp, tips off, softened, melted, beaten, picked, torn, scraped, soaked, cubed, mashed, chilled and "in ribbons" style clauses.
- Prep: Bruce Almighty's 12 hour steep timed 720 (now a day-before job), Screwed's 4 hour brine 240.
- Phone: tabs say Starters, Mains, Sweets, Drinks unless the card's own course name already says the course (14 characters or less); the themed name stays as the heading over the dishes (formats.js fmtPhoneHTML). check-phone-fit 1,000, 0.
- Venue words: flavour.words for the lab layout at Kowalski's bakery (Fantastic Beasts), Neville's pantry (I Am Legend), Gru's lab, Riley's Headquarters, Saw's cell. Canteen: an American school prints Homeroom, Math, Gym and Dessert (usSchool in canteen.js: no currency of its own, not aussie, no other country); `school: false` on Atlantis; Wicked gets lecture slots. Jingle's "Dementor not invited" is Turbo Man's real villain, swapped for "Booster rides up front" anyway so nobody reads it as Harry Potter. Good Burger house starter now onion rings, Wish's now warm olives, Hercules house drink iced mountain tea.
- Era: data/film-set-year.json 79 to 122 films (Titanic, The Prestige, Three Amigos, Gone with the Wind, Pirates, Godfather I and II, Chinatown, Singin' in the Rain, Sound of Music, Mary Poppins, Gallipoli and more). tests/era-words also checks smashed patties, margaritas, cosmopolitans, Greek frappé, spaghetti and meatballs, edamame, watermelon with feta. Fixed: griddled patties on 8 diners, Dirty Dancing watermelon without feta, Rocky Horror Cape Codder, Three Amigos tequila lime coolers, Pinocchio polpette with crusty bread, Brave neeps and barley (no potato), Mulan soybeans, ginger and plum sauce (no chilli), Do the Right Thing and The Mummy Returns keep watermelon and feta (local).
- Overseas words (Josh's list): 201 American cards print shrimp, bell pepper, tenderloin or filet mignon, arugula, bread bowl or round loaf, roommate, parking lot, corner store, trunk, chocolate-dipped cones, blue crab, sweater, sirloin in names, notes, house lines, flavour and veg notes; recipes and shopping keep the Australian word for the shopper. tests/spelling.test.cjs lets an American card print shrimp (the American rule and its Australian and NZ exceptions live there). Kept as Australian English: fairy floss, coriander, spring onion, icing sugar; Napoleon Dynamite keeps "Tater Tots" (review 30 rule).
- Notes (fun rule, by hand): 121 notes that restated the dish name, about 190 plot tails, the cut notes (they opened with the dish's own words and the card trimmed them to "with ..."), and the reviewer's named examples (The Fugitive, Close Encounters, Megamind, Maleficent, Ladies in Black, Uncle Buck, Young Frankenstein, Encino Man, Cast Away, Clerks III, John Wick, Edward Scissorhands). Food gags kept (Muppets, Hydra, Raising Arizona, Juno, Infinity War). check-touch 0 new (440 on the baseline, not rewritten). Lighthorsemen and The Thing reworded after the touch count moved.
- Found on the way: the arcade layout cut Ready Player One's curry note when its house note got shorter (house note kept at its old length); a poster edition's cue must match the film's P or the card misprints (The Thing kept its cue); Pretty Woman's room service slip needed a four-word steak name (filet mignon).
- Checks (23 Nov, 3:09pm to 5:05pm, two lanes): all node tests pass, ripple 0 gaps; check-print-text 1,000 in 20 batches of 50, 4 flags (The Thing, Kingsman, Wall-E, Ready Player One) fixed and rechecked with every card changed after its batch; check-menu-fit 1,000 in 8 chunks, 1 (Pretty Woman, fixed and rechecked); check-price-sense 1,000, 0; check-phone-panels 1,000, 0; check-phone-fit and check-prep-a4 1,000 in chunks of 100, 0; check-pages 0; cut-notes on a photo-on dump of all 1,000: 13, of which 3 known alcohol-free banquet swaps, 1 Dark Knight and 9 on 13 Going on 30 and Night at the Museum from longer notes, all fixed and rechecked 0. Previews: 473 plus 7 rerendered.
- Not done (outside Josh's list): price outliers (Muppets Take Manhattan egg cream, Lethal Weapon 3, The Grinch, Clerks III, Cloudy, Bad Santa's bare numbers), The Godfather arancini risotto lines, Inside Man and Big card versus phone names, Tango & Cash's Manhattan, Hocus Pocus 2 photo booth, Napoleon's "Main tray" above Starters.
- Next (waiting on Josh): deploy review 41 on his go (check main is still 4c6f2014 first), then a fresh re-score.
- 23 Nov, 5:25pm: deployed on Josh's go. main fast-forwarded 4c6f2014 to ee81d86e, Publish site run 45130856737 passed first time (live app.js?v=e3d60a2d).
- 23 Nov, 9:55pm: Coming to America McDowell's tray liner (sunburst mark, no arches) and Soul Glo coupon deployed on Josh's go. main fast-forwarded a52710aa to 111f6752, Publish site run 45169110113 passed, live files match.

## 23 Nov, 5:30pm onwards: review 42 (branch fix/review-42 off main a52710aa, NOT deployed, held for Josh's go)

Josh: fresh independent re-score of what's live aiming for 9.5, then work through it quick ones first, same rules, hold the deploy. Mid-way (6:34pm) Josh: "I want the right wording and theming. If it's UK, American, Australian, Chinese, whatever. It just has to fit the film." Ops in audit/ops/r42 (quick ones, period, clashes, fit), audit/ops/r42-us (American words), audit/ops/r42-uk (British and overseas words), audit/ops/r42-notes (notes). Before dump /tmp/d0 (gone with the box).
- Re-score: docs/review-42.md, 7.7 (screenshots review-42-01 to 12), a reviewer that never saw this file, the ops or earlier reviews, scoring a photo-on dump of main a52710aa. Lower than 7.9 because it looked at new things (phone step times, the printed prep sheet, banquet words), not because anything slipped. Film pages 8.5 (up from 6.5).
- Printed prep sheet: prepClean already writes the step number, so the A4 counter that printed "1. 1." is gone; course tag and times spaced.
- Pay strip: where nobody pays, payFix no longer wipes a dish name or note that says cash or paid (PF_DISH in app.js). Cliffhanger printed no name for "Treasury cash apple strudel"; any other card with such a word is fixed with it.
- Phone and film page recipes: stepTimed in app.js adds the step's time to any heat, cook, chill or rest step that does not already say one ("Roast at 220°C with the potatoes in the tray, 45 min."); build-seo loads the same function. dishIngList lists what goes into a made-ahead base (Godfather arancini: arborio, stock, parmesan, butter; the base's buy list takes the ingredient as its second argument, Big Night, Home Alone 2 and Big Trouble broke without it). Pasta boiled twice fixed on Home Alone 2, Spider-Man Far From Home, Legally Blonde, How to Lose a Guy, Batman Forever.
- Template words: banquet prints The Remove, Entremets, The Cordials and Bill of Fare only with flavour courses "formal" (Titanic, Kate & Leopold, My Fair Lady, Beauty and the Beast, Gone with the Wind, The Mask of Zorro); the rest print To Begin, The Feast, Sweets, To Drink under Tonight's Feast. Speed and Collateral: own timetable words, pay "" (Collateral stops, "Last stop"), colon times on Speed and Romancing the Stone (menu-fit read "5.30" as a bare price). Police Academy school false. Takeaway layout says Takeout menu and Takeout and delivery on an American card. Something About Mary: food line first, then the gag, no dot leaders where nobody pays.
- Money: Austin's Pad and Cair Paravel pay ""; Temple of Doom coin "Shanghai dollars" with priceEra 1930s-40s; Kung Fu Hustle coin "coppers". Crazy Rich Asians country SG.
- Period: Pocahontas turkey and sage stew and a cranberry creek-water cooler (no chicken, paprika, lime or soda), Oliver! English mustard and honey (no brown sauce or golden syrup), Captain America 1943 "London pub bread, cheese and pickles", Singin' in the Rain and Shutter Island popovers. "Big popsicle" back to "big ice cube" (Shining, Roger Rabbit), "ice block moulds with sticks".
- Words that fit the setting: 280 American cards (shrimp, breaded, ground beef, whole milk, romaine, beets, top round, mom, graham cracker crust, parking lot, cooler, elevator, golden raisins, arugula, bell pepper, fries, diapers, takeout, seasoned salt, fish sticks, franks, heavy cream, butternut squash, and name and note flips fixed). Elvis and The Matrix taken off the spelling test's not-American list (set in America). 18 British, storybook and other overseas cards (courgette, aubergine, mangetout, sweet or red pepper, melon). Recipes and shopping keep the Australian word. Temple of Doom, Kung Fu Hustle and Crazy Rich Asians keep prawns. check-food-first and check-notes-first know breaded, takeout, shrimp, aubergine and the rest.
- Notes: 164 ", no alcohol" tails gone; 13 name and note clashes fixed (Cliffhanger and Kindergarten Cop sirloin with the recipes buying sirloin, Nope tri-tip with the recipe buying tri-tip, Dalmatians black sesame crisps, X-Men pepper steak, Pretty in Pink avocado, Oliver! bread sauce, The Rock, Good, Bad and Ugly ragù, Three Men and a Baby bourbon); about 250 notes that only restated the dish name rewritten food first with a touch where it fits (Good Burger, Demolition Man, Weapons, Mean Girls, Fifth Element, First Blood, Flintstones, Pikachu and the rest). Rain Man's hospital drinks alcohol-free (apple juice, maple lemon smash with tea). Hook's method lost "Bangarang".
- Desktop: arcade venue and sign carry data-pvsign and the title line data-pvhide, so the panel view no longer cuts the header (Wreck-It Ralph, Toy Story); a page centred in a wider column is clipped to itself (Collateral).
- Hand-built film pages: render-previews joins two card lines with a full stop (My Cousin Vinny); it now logs a failed capture instead of dropping it silently.
- Not done: the 12 "As written" hand-built recipes with no ingredient list (7 cards), sausage rolls and meat pies on 8 American cards (renaming them changes the dish), the 60 cards with a rare film word on three dish lines beyond the touch baseline.
- Found on the way: the final dump still had Australian words in hand-built specs and longer card lines on 21 American cards (crumbed on the Analyze This, Donnie Brasco, Scarface and Mickey Blue Eyes one-offs, topside on Arthur, Naked Gun, Fargo, Predator, Independence Day, North by Northwest, prawn cocktail on Godfather II, King of New York and Beetlejuice, which is shrimp in the film, Three Men and a Baby's nappies, A Star Is Born's parking lot peas); all swapped. Kingsman's footer touched the cue on live as well (two notes shortened), Hot Fuzz's after its rarebit note grew.
- Checks (23 Nov, 7:36pm to 10:20pm, two lanes): all node tests pass; ripple 0 gaps; check-print-text 1,000 in 20 batches of 50, 2 flags (Hot Fuzz, Kingsman) fixed and rechecked; check-menu-fit 903, 1 (Speed's "5.30 PM"), fixed and rechecked; check-price-sense 1,000, 0; check-phone-panels 1,000, 0; check-phone-fit and check-prep-a4 1,000 in batches of 50, 0; check-pages 0; check-touch 0 new; cut-notes on a fresh photo-on dump of all 1,000: 3, the known alcohol-free banquet swaps. Every card changed after its batch rechecked on print text, menu fit, phone fit, prep A4 and panels. Previews: all 1,000 rerendered plus --stale passes.
- Next (waiting on Josh): deploy review 42 on his go (check main is still a52710aa first), then a fresh re-score.
- 23 Nov, 10:00pm: deployed on Josh's go. main had moved to 0d78f31b (Coming to America liner, already live), merged into the branch (films.json and movie-menus.js by entry, generated files rebuilt, its preview re-rendered; Coming to America's phone panel check reads 3.4px on main as well, not from this review). main fast-forwarded 0d78f31b to d46da3f2, Publish site run 45169861917 passed first time, live app.js?v=b334a3ae matches.

## 23 Nov, 9:53pm onwards: review 43 (branch fix/review-43 off main ed786311, NOT deployed, held for Josh's go)

Josh: fresh independent re-score of what's live aiming for 9.5, written to docs/review-43.md, then work through it on fix/review-43, quick ones first, same rules (words fit where the film is set), hold the deploy. Ops in audit/ops/r43. Dump of live: /tmp/r43/dump.json (gone with the box).
- Review 42 went live at 9:57pm from the other chat (main ed786311) just as this one started; nothing published from here.
- Re-score: docs/review-43.md, 7.8 (screenshots review-43-01 to 09), a reviewer that never saw this file, the ops or earlier reviews, scoring a photo-on dump of main ed786311. Desktop 9.0, period 8.5, film pages 8.5, notes 8.0, true to film 8.0, phone 8.0, prices 7.5, template words 7.0, setting words 7.0, prep and shopping 7.0.
- Josh's call (pop-up): keep "show all dishes, cook 5". The review's item 1 (1,080 printed extras with no amounts or shopping) is by design, not a fault. Reviewers should not mark it down. The phone line on an extra now reads "On the menu, not in tonight's five. Tick it on the Prep sheet to cook it too."
- Phone recipes: stepTimed no longer skips a step with a doneness cue ("bake until golden and a skewer comes out clean, 22 min."); each phone recipe opens with a "Prep x, cook y, z waiting" line from dishTimes (fp-time). build-seo loads the same stepTimed.
- Ski lodge notes end on a full stop again (not after ! or ?).
- libWords: a layout's stock word swap (HOME_WORDS) matches only the whole word in its own case or capitals, so Watchmen's "Comedian's badge cookies" no longer prints "Name cookies". Per-film flavour.words still match anywhere.
- Plain and pun names renamed through card-ops (Kate & Leopold, Predator, Rocketeer, Wedding Crashers, Exorcist, Batman & Robin, Stand by Me, Ferris, Ghost, Santa Clause, Almost Famous, Once Upon a Time in Mexico note).
- Pack units: a recipe item with u "jar", "bottle", "tin" and q 1 now carries the pack in the item name (Mutant Mayhem printed "1 dill pickles").
- Money and pay: coin prices round like a price list (5s from 50, 50s from 500, 500s from 5,000). Storybook "crowns" replaced by film money: cacao beans (Emperor's New Groove), silver pennies (Fellowship, Maleficent, Brave, Smaug, Dragon), pieces of eight (Dead Man's Chest), sous (Beauty and the Beast 2017), drubloons (Treasure Planet). Mamma Mia! Here We Go Again drachmas (coinMid 150), El Mariachi old pesos (15,000), Desperado pesos (25), Dial of Destiny lire. Pay: Green Mile, Deadpool 2, Atlantis "Issue"; Remember the Titans, Lock Stock, Django, Rise of the Guardians "". Almost Famous priceEra 1970s; Casino Royale priceK 2, Ferris priceK 1.8.
- Period: flaky salt to sea salt on 17 pre-2000 cards, smashed to griddled patties (Dragnet, Coneheads, The Mask, Dogma, Independence Day, Grease), MIB snowballs, Rocky IV chocolate coconut balls, Time Bandits feta platter, Thunderdome roast pork rolls, Toy Story broad beans. Carolina pulled pork kept (Bull Durham, Air, Revenge of the Nerds, A League of Their Own).
- Venue words: workplace canteens print "Shift starts, Break, Lunch, Reports, Clock out" (Knock-off off US cards); Ant-Man, Amazing Spider-Man, Spy and Total Recall labs read as paying cafes (flavour.words); Room of Requirement words; takeaway fortune slip only on a Chinese takeaway (venue or sign) or flavour.fortune true (Kung Fu Hustle), else "Note in the bag" with no lucky numbers; pub "Desserts" outside Britain; Frozen castle kitchen; Treasure Planet moorings and "Drubloons only"; Dogma counter words; newspaper flavour.cover (Conjuring 2 "8P", country GB).
- Not done yet (next chat): item 6 out-of-place dishes (Minions coronation chicken, Yorkshires and cheese straws in Orlando; Wonder Woman's London pasties and Cullen skink on Themyscira; Arrival kangaroo; Rocketman Marie Rose and knickerbocker glory; Dial of Destiny pretzels; Pirates chilli crab and hush puppies), item 3 setting words on about 200 American cards (spring onion, icing sugar, rump, spuds, golden syrup, thickshake, cos, fairy floss, toffee apples, cordial, tinned, Marylands, chicken salt, salt beef, silverside, sausage rolls) plus name and note flips (Uncle Buck, I Know What You Did Last Summer, Almost Famous chips) and the few American words on British cards, item 11 recipe and shopping words for the Australian cook (fries to chips in recipes and shopping, frosting to icing, cookies to biscuits in shopping, skillet to frying pan), item 7 notes (about 44 name repeats, plot tails and quote-first notes named in the review, vague dodges like "Hollowed rounds"), item 10 hand-built film pages built line for line from the printed card and one name for dry renames; then the full check run and a fresh re-score.
- Checks so far: all node tests pass; all 1,000 previews re-rendered (--stale), ripple 0 gaps. The long checks (print-text, menu-fit, price-sense, phone, prep A4, panels, pages, touch) still to run after the remaining items.

## 24 Nov, 12:46am onwards: review 43 finished (branch fix/review-43, NOT deployed, held for Josh's go)

Josh: carry on review 43 from the "Not done yet" line in order (items 6, 3, 11, 7, 10), same rules (words fit where the film is set, cook 5 stays, no new touch repeats past the baseline), then every check in chunks, previews --stale, this entry and a fresh independent re-score aiming for 9.5. Hold the deploy. Ops in audit/ops/r43b (dish swaps), audit/ops/r43b-us (American and British words), audit/ops/r43b-notes (notes, lengths, test fixes). Dumps in /tmp/r43b (gone with the box).
- Item 6, out-of-place dishes (dish-swap.py, full method, shopping, veg version where cooked): Minions' Orlando card gets Kevin's cheddar and pecan cheese ball, Orlando buttermilk fried chicken dinner, Herb Overkill's glazed meatloaf (no coronation chicken, Yorkshires or cheese straws); Wonder Woman's Themyscira gets Amazon spinach and leek filo pie and Antiope's kakavia fish soup, the Belgian stew prints frites; Arrival's Montana house starter is elk sausage and cheddar bites; Rocketman's Troubadour shrimp cocktail takes horseradish cocktail sauce and saltines (recipe too) and the sundae is a Dodger Stadium strawberry sundae; Dial of Destiny serves Helena's panelle in sesame rolls; World's End's 1700s galley serves an Empress tamarind fish curry; Dead Man's Chest's house starter is saltfish fritters.
- Item 3, words that fit the setting: about 940 swaps on 392 American cards (names, notes, house lines, flavour, veg and no-alcohol notes and the printed recipe notes): scallions, powdered sugar, sirloin, potatoes, corn syrup (molasses for gingerbread, maple or cane syrup where it suits), malt or milkshake, romaine, cotton candy, candy apples, syrup or Rose's lime or elderflower liqueur for cordial, canned, leg quarters, seasoned salt, corned beef, baking soda, cocktail sauce for Marie Rose, Jell-O (gelatin for the fresh fruit ones), mashed potatoes, fries for chips, potato chips for crisps, cookies, graham crackers, vanilla wafers or water crackers for biscuits, biscuits for scones, lemon-lime soda where lemonade meant the fizzy mixer, pigs in a blanket, pot pies, popovers, a pan for a baking tin, oatmeal, tartar sauce, ketchup where tomato sauce meant ketchup. Name and note flips fixed (Uncle Buck gravy fries, I Know What You Did Last Summer's whiting basket, Almost Famous). The hand-built faces in formats.js too (Donnie Brasco marinara, Saturday Night Fever, C.H.U.D., Splash, Quick Change, Mickey Blue Eyes ladyfingers, Trading Places romaine). Left alone on purpose: scenes set outside America (Thor in London, New Asgard and Sakaar, Cruella, Cars 2's London stop, Arthur Christmas, Austin's Pad in Swinging London, Alfred's scones), Maryland crab cakes, fish and chips, chips and dip, the Jelly of the Month Club line. British and storybook cards: biscuits, icing, treacle (Azkaban, Wallace & Gromit, Emperor's New Groove, Peter Pan). New test tests/us-words.test.cjs; tests/spelling.test.cjs lets cotton candy and Jell-O print on American cards only.
- Item 11: recipes and shopping say chips (not fries), icing (not frosting), biscuits in shopping, frying pan (not skillet), across films.json, data/recipes, data/recipes2 and the poster editions.
- Item 7, notes under the keep-the-fun rule: 216 notes rewritten by hand (180 that only restated the dish name, mostly house lines, and 36 vague dodges: "Whole bird", "Fillets", "Corn rounds", "Hollowed rounds", "cured fish" now name the food), the review's named ones (Up, Uncle Buck, Babadook, Paranormal Activity, Addams Family Values, Inspector Gadget, Minions, Ghost, Tremors, The 'Burbs), 239 veg and no-alcohol notes that opened with a plot line (the plot line goes, 13 with no food at all written fresh). Gags kept. 56 notes the swaps pushed over 100 characters shortened.
- Item 10, film pages: render-previews now reads the hand-built card line for line (the card's own line under the dish name, the next line only when it is the dish's film line, a price glued to the name or a numbering line in between is skipped, a dry rename takes the card's name). Page drift against the printed card on a fresh dump: 1 of 520 printed hand-built dishes (Anchorman's "ButterSCOTCH pudding" capitals), down from 48. One dry name everywhere: the takeaway, candy bar and banquet layouts no longer turn a plain punch into "fruit punch" (Grinch, The Muppets); Fantasia and The Parent Trap's dry spritzes are named "soda" so card, phone and page agree.
- Checks (24 Nov, 1:00am to about 5:30am, 2 cores, two then three lanes): all node tests pass; ripple 0 gaps; check-pages 0; check-print-text 1,000 in 20 batches of 50, 2 flags (Newsies house line grew and reflowed the newspaper, shortened; Kingsman's footer, unchanged data, passed on recheck); check-menu-fit 1,000 in 8 chunks, 0; check-price-sense 1,000, 1 (Minions' new main read as a cheap bite because of "biscuits", renamed dinner); check-phone-panels 1,000, 0; check-phone-fit and check-prep-a4 1,000 in batches of 50, 0; the three rechecked on all six, 0. check-touch on a photo-on dump of all 1,000: 172 cards on the baseline list (174 before), one-touch test 0 new. cut-notes: 3, the known alcohol-free banquet swaps. Previews: 97 hand-built and 588 stale rerendered, --stale clean.
- Re-score: docs/review-44.md, 8.8 (up from 7.8), a reviewer that never saw this file, the ops or earlier reviews, scoring a photo-on dump of this branch. Phone 9.2, setting words 9.0, desktop 9.0, period 8.9, notes 8.8, prep 8.8, film pages 8.8, prices 8.7, true to film 8.4, template words 8.0. Its top five: dishes from elsewhere in the film on a venue's card, template words that don't suit the room, public venues with no prices and offices that charge, hand-built phone menus and pages dropping printed extras, page quantities differing from the app on 64 recipes.
- Next (waiting on Josh): deploy review 43 on his go (check main is still ed786311 first), then work review 44.
- 24 Nov, 4:45am: deployed on Josh's go. main was still ed786311; fast-forwarded to e352f1a9, Publish site run 45240966256 passed (an earlier run fired on the old main by mistake and was cancelled), live app.js?v=381c86bf matches.

## 24 Nov, 5:38am: Coming to America swaps (branch fix/coming-to-america off main 173fac17, NOT deployed, held for Josh's go)

Josh asked for two swaps on the McDowell's card, done under the ripple rule. Ops: audit/ops/cta/swap.json (dish-swap.py).
- On the side: "Beef patties from the corner store" out (not in the film), "My-T-Sharp boxing rings" in at $0.95: beer-battered onion rings with house sauce, note "As argued over at the barbershop next door. Joe Louis or Marciano?", the "Next door: My-T-Sharp Barbershop" line kept under it. Full recipe and shopping; No alcohol gives a soda water batter (recipes2 alt.af and diet note); vegetarian as is (the old bean-patty veg swap removed from data/diet).
- Something sweet: "Apple turnovers" and the Sexual Chocolate note out, "Apple pye" in at $0.60, note "This one is our version." Full recipe and shopping. Royal sweet box combo reads "Apple pye and rose petal crisps".
- Both old dishes had full recipes, so both new ones do (films.json, data/recipes, data/recipes2, dish-names, dish-notes, the formats.js card spec and combo, the poster edition in movie-menus.js, poster-briefs.json, poster-recipes.json). Quiz questions never named either dish. Match night, Quiz night and the film page (title and description meta too) rebuilt by build-data; preview re-rendered.
- Audit: audit/results logs the cut (patties not in the film), the barbershop boxing argument as the rings' source, the pye swap and a changes line; the Marciano argument is off the vibe "missing" list; audit/cards snapshot re-extracted.
- Checks: all node tests pass, ripple 0 gaps, price-sense, print-text, phone-fit, prep A4 and pages clean for the film. check-phone-panels reports "dish names drawn at 3.4px" for this film on main too, so it was there before the swap.
- Royal sweet box combo now $1.09 (Josh, 5:49am), under the $1.15 the pye and crisps cost apart.
- 24 Nov, 9:35am: deployed on Josh's go. main was still 173fac17; fast-forwarded to cb81223f, Publish site run 45289855407 passed, the live film page shows My-T-Sharp boxing rings and Apple pye. fix/review-44 still sits on 173fac17 and needs rebasing onto this main before it goes live.

## 24 Nov, 5:13am onwards: review 44 (branch fix/review-44 off main 173fac17, NOT deployed, held for Josh's go)

Josh: work through docs/review-44.md (8.8), quick ones first, same rules (words fit where the film is set, cook 5 stays, no new touch repeats past the baseline), every check in chunks, previews --stale, this entry and a fresh independent re-score aiming for 9.5. Hold the deploy. Ops in audit/ops/r44 (period, pay, place, venue swaps, fixes), audit/ops/r44-us2 (American words), audit/ops/r44-notes (notes). Dumps in /tmp/r44 (gone with the box). Coming to America swaps went on their own branch mid-session (fix/coming-to-america, entry above in that branch), so this branch will need them merged or rebased at deploy time.
- Template words (item 2): kiosk banner follows the venue off a beach (SNACK BAR, STALL, STORE, CORNER STORE, KIOSK, "SNACKS ON" for a place that is no business; flavour `kick` overrides) and the venue name always prints in place of "Now showing, year". Lab plate tab reads "Plate A, samples for four"; banquet side column "Served tonight"; "Form BF" gone. Campfire cards set indoors (closet, cellar, house; flavour `fire` overrides) print table and wall words, "Look out for:" and a film-start cue. Stadium cards in a locker room, box or clubhouse drop the hawkers. Motel "Ask the desk about" goes, the wink prints plain. American bars say Dessert, not Afters. libUS in app.js turns stock "Sweets", "Afters" and "Takeaway" headings into Desserts, Dessert and Takeout on American cards (US_NOT mirrors NOTUS). A heading that already says "A note from the host" keeps the bare name under it.
- Prices (item 3): dollar cards print "$" on whole-number prices (priceFix, Venom, The Terminal, Toretto's, Twisters and the other truck and food court cards read as unpriced). `pay: ""` on 16 offices, labs, squad rooms and break rooms (Usual Suspects, Dirty Work, Saw II, The Fly, MIB II, Other Guys, Ant-Man and the Wasp, 21 Jump Street, Hellboy, Ant-Man, 40-Year-Old Virgin, Rudy, RoboCop, Beverly Hills Cop II, Billy Madison, Flubber). Mad Max 2 prices every dish in trade goods. Die Hard 2's Dulles snack bar charges (`pay: true`).
- One-off extras (item 4): 62 hand-built specs carry `extras` (270 printed dishes taken from the cards, Godfather's veal scaloppine and bar list among them). fmtExtras in formats.js puts them on the phone menu with "On the menu, not in tonight's five" (vegetarian and no alcohol leave out the ones they rule out), and the film page lists them through card-print-hb. Three Men and a Baby's toast is "Shrimp Toast" as the card prints it, so the page lists all five.
- Film pages (item 5): new scripts/page-recipes.cjs asks the app for every recipe's ingredient lines and saves data/page-recipes.json; build-seo lists those (dry films through dryText), so pages say "3 tbsp" where they said "8 tsp". Accented titles get folded page addresses (amelie-2001, leon-the-professional-1994, les-miserables-2012, pokemon-detective-pikachu-2019) with the old ones in data/film-redirects.json; check-pages, check-ripple and the seo test read the new slugs. "The menu is set at" prints only when the card prints the venue (data/card-venue.json, saved by render-previews). A house line the layout had no room for stays off the page (Me, Myself & Irene's beer).
- Words (item 6): 67 swaps on 53 American cards (icing to frosting or glaze, royal icing kept; rashers to bacon; choc chip to chocolate chip; tyre to tire); recipe steps say biscuits, cling wrap, cream and milk. tests/us-words.test.cjs reads the new words.
- Prep sheet (item 7): hands-on counts stove work (fry, sear, stir, about the first 15 minutes of each step, 5 for a simmer); prep longer than its own hands-on steps moves the rest to waiting; an hour or more of brining, rising or curing is waiting (Bad Santa's turkey); a drink chilled overnight no longer says "start the day before" (Home Alone).
- Notes (item 8): 91 notes that repeated the dish name's character rewritten food first; Flashdance, Critters, Cast Away, I Love You, Man, American Beauty and Final Destination 2 lead with the food. The phone's dry pass no longer reaches across a heading into the note under it, so "Soda water..." keeps its first word (Mulan, Logan, Arrival, I Love You, Man).
- Places (item 1, named films): Skyfall's lodge serves haggis bonbons and black pudding on tattie scones (no Macau or Shanghai); Wonder Woman's Themyscira serves lemon and oregano island potatoes, Hippolyta's lamb kleftiko and honeyed white wine (no Belgian frites, stew or ale); Oliver!, Goldfinger, Lion and Taken renamed to their venue; Bill & Ted moves to San Dimas Mall. Not done: the wider sweep of the reviewer's "about 40% of generated cards" (Bohemian Rhapsody's Parsi family dishes at Wembley among them).
- Period (item 10): Goldfinger, Enter the Dragon, Three Men and a Baby, Big Trouble, Return of the Jedi, Weekend at Bernie's, Moana (no sweet chilli), Greatest Showman (no cream cheese frosting), The Witch (rye fingers, clay dish), Fright Night, Fletch, Die Hard (no arugula), pretzel bites to soft pretzels or knots on 9 films. tests/era-words.test.cjs checks all four. Desktop pages a landscape one-off when any print would fall under 9px (cardMinPx).
- Not done: item 9 (template slots counted in the touch limits); one-touch baseline unchanged (no new repeats).
- Re-score: docs/review-45.md, 7.4 (down from 8.8), a reviewer that never saw this file, the ops or earlier reviews, scoring a photo-on dump of this branch (2548ef27). Desktop 8.5, phone 8.5, prep 8.5, film pages 8.0, prices 7.5, period 7.5, setting words 7.0, true to film 6.5, notes 6.5, template words 6.5. A stricter reviewer than review 44's, but two of its faults come from this branch: the lab plate tab now prints "Plate A, samples for four" on all 33 lab cards (family kitchens too), and some note rewrites missed the copy the card prints from data/recipes (American Beauty still prints "Lester quits and becomes a fry cook."). Its top items: drinks and dishes that don't belong at the venue (Alcatraz mess Rob Roy, Cook County Jail gin fizz, Love Actually's airport cafe coq au vin), 364 notes with a bare plot sentence and 71 at 100 to 101 characters, stock layout lines on the wrong venues.
- Next (waiting on Josh): decide whether review 44 goes live as is; work review 45.

## 24 Nov, 9:42am onwards: review 45 (branch fix/review-45 off main a067f244, carries review 44, NOT deployed, held for Josh's go)

Josh: rebase fix/review-44 onto main (Coming to America live at a067f244), rebuild, fix the two faults review 44 caused, then work through docs/review-45.md (7.4) on fix/review-45, quick ones first, same rules (words fit where the film is set, cook 5 stays, no new touch repeats beyond the baseline), every check in chunks, previews --stale, this entry and a fresh independent re-score aiming for 9.5. Hold the deploy. Ops in audit/ops/r45. Dumps in /tmp/r45 (gone with the box).
- Rebase: fix/review-44 rebased onto a067f244. films.json, dish-names, dish-notes and movie-menus.js merged entry by entry (Coming to America from main, the rest from review 44), formats.js line by line, generated files rebuilt, Coming to America's preview re-rendered, tests pass. The force push of the rebased fix/review-44 was refused here, so the remote fix/review-44 still sits on 173fac17; fix/review-45 carries the rebased review 44 commits and this work. Deploy fix/review-45, not fix/review-44.
- Review 44's faults: the lab layout reads its venue (kind lab, mess, home or shop; flavour `labKind` overrides). Only a real lab prints "Plate A, samples for four"; a home prints Tonight's sheet, Dinner's on the table, Guest, All rooms, a kitchen sheet footer (Hereditary, Watchmen, National Treasure); the Kowalski bakery prints counter words. Saw's sheet reads as a game (then moved house, below). 46 notes review 44 rewrote in films.json but not in the printed copy in data/recipes: 9 still printed a plot line or no food (American Beauty, Analyze This, Elf, The Departed, Premium Rush, Gone in 60 Seconds, Starship Troopers, Commando, Men in Black II) and are rewritten; the rest already read food first.
- Venues (items 1 and 2): The Rock moves to the hotel layout at the Fairmont suite (room service, priceK 1.5), Chicago to the club layout at the Onyx Club (jail lines off the notes), Jumanji to the home layout at the Parrish House, Love Actually to the home layout at Karen and Harry's House (cue: the Joni Mitchell CD), Ghost to Sam and Molly's Tribeca loft, Saw to the Gordon house. The layout tracker now lives in the repo as docs/layout-tracker.csv (Josh, 24 Nov: he had lost the old spreadsheet), rebuilt by build-data with film, layout, shared or hand-built, era, tone, venue, money, alcohol-free and film page for all 1,000. Dish swaps with full recipes (dish-swap.py): Ghost Protocol's train carriage serves herring on black bread, chicken Kiev, syrniki and samovar tea (no Mumbai or Dubai plates); Enchanted's ball serves roast salmon (no pancakes and bacon); Fantastic Beasts' bakery bakes a mushroom and sauerkraut kulebiak (no pot roast); Under Siege's galley pours bug juice punch (the Navy has been dry since 1914); Starship Troopers' cauliflower is a cauliflower cheese. Renamed to the venue: X-Men First Class (no Oxford pub, Argentina or Hellfire Club), Beverly Hills Cop (no Detroit or gallery), Bridesmaids, Rocketman, The Santa Clause, Love Actually's wings and coq au vin.
- Dry venues: 26 cards set in prisons, messes, galleys, hospital and workplace canteens, a school cafeteria and a lab in orbit go on DRY_FILMS in app.js beside the family films and print their written alcohol-free drinks (Tango & Cash, Face/Off, Red Heat, Police Academy, Con Air, Hot Shots!, Independence Day, Armageddon, The Matrix, Iron Man, Shutter Island, Smile, American Pie, Deadpool 2, The Suicide Squad, Jurassic World Dominion, Anchorman 2, 22 Jump Street, Stripes, Alien: Resurrection, Friday the 13th, First Blood, Project Hail Mary, Beverly Hills Cop II, Predator, Under Siege). Kept on purpose: Shawshank's rooftop beer, MacReady's Scotch at Outpost 31, Oppenheimer's martinis, pirate and airline galleys, Gunfire at the Heathrow base.
- Template words (item 6): the takeaway layout at a home prints no order numbers and no set dinner deal (The Heat, The Big Sick, A Christmas Story, Blue Beetle); a single pay word ("Issue") prints once as a column label; Jurassic World Rebirth's dock and About Time's beach house take their own strips (no surf report); a campfire card with a Now showing ticket prints "Movie night" over its logo (Close Encounters); Uncle Buck's hubcap line prints once; Chinatown's footer no longer gives the ending away.
- Notes (items 3 and 4): 175 notes rewritten: plot sentences cut or turned into a short food-tied touch, notes that opened on the film now open on the food, the long notes trimmed under 100 characters. Food-tied gags kept (Greed is good, and so is the butter). Every vegetarian and no-alcohol note ends with a full stop (2,003 diet notes). Names now match notes: Home Alone's chocolate malt shake, The Rock's brownie squares, Red Dog's ginger fizz, Bad Santa's vanilla tea, Sloppy joes capitalised on Little Giants and Hellboy.
- Prices (item 7): Beerfest prints euros (country DE); Office Christmas Party, FedNet, the Jurassic research dock and Hitch's office print no prices; Beverly Palms priceK 2; Iron Man's cafeteria drink is now its dry version. Arcade cards print tickets, not "$7TIX" (review 44's whole-number dollar rule reached them: Toy Story, Dazed and Confused).
- Words (item 8): American cards print yogurt, halloumi, silver dragées, marinara and ketchup (names, notes, house lines, diet notes, printed recipe notes and the hand-built faces: Wall-E, Tootsie, Ghostbusters II, The Big Lebowski, Raging Bull, Prizzi's Honor, Mean Streets, Back to the Future, Die Hard, A Goofy Movie, The Untouchables); recipes and shopping keep the Australian word. Recipe steps say "ice the biscuits". tests/us-words.test.cjs checks yoghurt, haloumi, cachous and napoli.
- Name pile-ups (item 9): The Heat, Fletch, Uncle Buck, She's All That, Walk Hard, Chinatown and Close Encounters cut back to three uses of a name or touch.
- Period (item 10): Toy Story pea and broad bean salad, Kenny Southern style chicken and a red eye, The Untouchables' rye old fashioned (no Repeal Day in 1930), Close Encounters' devilled ham crackers.
- Times (item 11): a step that brings food up to room temperature waits "to come to room temperature" (Hot Fuzz cheddar), film pages write times as the phone does ("Prep 20 min, cook 1 hr 28 min, 12 min waiting"), and a hand-built page prints the menu's venue line when the card prints its name.
- Found on the way: the poster edition for Tango & Cash still printed a Manhattan the data had already swapped (synced to the cherry cola); edition-sync run after every op batch. A dry pass bug turned "griddled rye" into "griddled ginger" (First Blood): the rye swap now skips griddled and grilled rye.
- Checks (24 Nov, 10:20am to 1:20pm, 2 cores, two lanes): all node tests pass; ripple 0 gaps; check-pages 0; check-menu-fit 1,000 in 4 chunks, 3 flags (two arcade cards and a short dry note) fixed and rechecked; check-price-sense 1,000, 0; check-phone-panels 1,000, 1 (Coming to America's 3.4px, on main too); check-print-text 1,000 in 20 batches of 50, 2 flags (The Untouchables' old fashioned note, Kingsman's footer) fixed and rechecked; check-phone-fit and check-prep-a4 1,000 in batches of 50, 0. Every film changed after its batch rechecked on print text, phone fit, prep A4, menu fit and panels, 0. Photo-on dump of all 1,000: check-touch 0 new (baseline 432), food-first 0, cut-notes 9 shortened and rechecked. Previews: all 1,000 re-rendered, --stale clean.
- Re-score: docs/review-46.md, 8.6 (up from 7.4), a reviewer that never saw this file, the ops or earlier reviews, scoring a photo-on dump of this branch. Prices 9.0, setting words 9.0, prep 9.0, film pages 9.0, true to film 8.5, notes 8.5, period 8.5, phone 8.5, desktop 8.0, template words 7.5. Its text bugs fixed straight after (First Blood griddled ginger, Stripes Irish-style hot chocolate now coffee with cream, Jingle All the Way "crisp crispy", The Matrix's second Cypher steak, Lady and the Tramp's blood orange soda, The Goonies' exclamation). Its top items still open: stock lines on the wrong venue (John Wick 4's hotel "We deliver", Little Shop's florist "Booth service", Hot Shots! airline seats in a mess), prisons and messes with restaurant food (Shawshank fish tacos, Tango & Cash rib eye, Great Escape moonshine), mixed venues (Big Jeff's at Tech Noir, Azkaban's Three Broomsticks with no Butterbeer), notes that skip the food (Klaus, Kung Fu Panda), and Australian words on American cards (damper, silverbeet, choc, leg ham, peanut butter and jam).
- Next (waiting on Josh): deploy fix/review-45 on his go (check main is still a067f244 first; fix/review-44 is superseded), then work review 46.
- 24 Nov, 2:05pm: deployed on Josh's go. main was still a067f244; fast-forwarded to 75f715e2 (fix/review-45, carrying review 44), Publish site run 45323671317 passed, live app.js?v=77cac04e matches and The Rock's film page shows the Fairmont suite. fix/review-44 is superseded.

## 24 Nov, 2:40pm onwards: review 46 (branch fix/review-46 off main 8004b95a, NOT deployed, held for Josh's go)

Josh: work through docs/review-46.md (8.6) on fix/review-46, quick ones first, same rules (words fit where the film is set, cook 5 stays, no new touch repeats beyond the baseline, edition-sync after every op batch), every check in chunks, previews --stale, this entry and a fresh independent re-score aiming for 9.5. Hold the deploy. Ops in audit/ops/r46. Dumps in /tmp/r46 (gone with the box). Review 46's text bugs (item 4) were already fixed on review 45.
- Quick ones: A Christmas Story's cue moves to the Chinese restaurant after the Bumpus hounds; Red Dog's poster says its sign, not "Now showing, 2011" (a pub with priceEra), and its chips are plain pub chips with gravy and cheese; Dial of Destiny's limoncello spritz is iced limoncello; the Plaza's lobster mac and cheese is Lobster Newburg on toast points (alcohol-free, lemon in place of sherry, as Home Alone 2 is dry) and the cocoa is 4.50; The Greatest Showman's red velvet is a raspberry jelly roll.
- Template words (item 1): the takeaway layout has a counter mode for a bar, stall, market, hawker centre, canteen, shop, factory, joint or alley (flavour `dine` overrides; a drive-thru says Drive-thru and Window): Eat in, Order at the Counter, Talk at the counter, Note on the counter, Counter menu, no delivery, phone, driver or bag lines (Gremlins, Crazy Rich Asians, Kung Fu Hustle, Blade Runner, Elemental, The Avengers, American Beauty, Ollie's Oyster Bar). Everything Everywhere and Blade Runner 2049 take home words. The diner layout reads a home kitchen or farm and a shop (`dinerKind` overrides): kitchen table, lounge room, no booths or refills (Man of Steel, The Flash, Uncle Buck, Little Shop's florist). The newspaper layout reads a home, an office or newsroom and a dinner (`paperKind` overrides): no lunch counter words (The Conjuring 2, Captain America 2, Chinatown, Citizen Kane). The tea room reads a loft as a home (Ghost) and a theatre as other; the lab layout reads a telescope, break room, library, lounge or headquarters as a work place (The Dish: ON BREAK, staff words) and a shop prints shop words. John Wick 4 moves to the hotel layout at The Osaka Continental (priceK 2, tagline "The Continental. Dinner is served.", dishes renamed off Berlin and Paris); Hot Shots! moves to the club layout as the Navy Base Officers' Club and comes off DRY_FILMS. The lone "Issue" column label from review 45 is unchanged.
- Prisons and messes (item 2), full recipes through dish-swap: Shawshank serves split pea soup and Friday fish chowder (no Zihuatanejo tacos or guacamole); Tango & Cash chili and crackers, corn dogs and Tango's Salisbury steak, dill pickles as the house starter; The Suicide Squad red beans and rice and Belle Reve jambalaya, popcorn shrimp and iced sweet tea; Edge of Tomorrow corned beef hash, chicken and leek pie and army brew with condensed milk (no rum); The Great Escape Red Cross parcel cocoa (no moonshine, cue follows); Police Academy chicken noodle soup and a blue lemonade (no Blue Oyster oysters or blue lagoon); Stripes' house drink is cola from the PX; Face/Off sloppy joes, Deadpool 2 Salisbury steak, They Live sweet iced tea, Addams Family Values sloppy joes (no lobster). Apollo 13 moves to the home layout at the Lovells' moon landing party (Houston, July 1969) with a heat shield baked Alaska and percolator coffee.
- One venue per card (item 3): The Terminator's Big Jeff's and Tiki Motel names go; The Big Sick's comedy club, hospital and Chicago pizza go (lamb karahi with naan); Azkaban's Three Broomsticks pours butterbeer (full recipe) with cherry syrup and soda, the stew and toasties renamed to Hogsmeade; Dial of Destiny's Tangier dishes renamed to Syracuse and the mint tea is a blood orange soda.
- Notes (item 5): Kung Fu Panda's seven notes lead with the food; Klaus, It Follows, First Blood, Hook, Running Scared, The Breakfast Club, That Thing You Do! rewritten in every copy; 20 more notes that named no food rewritten (Catch Me If You Can, Grand Budapest, Flashdance and others); 60 plot tails cut (the gags tied to the food kept, such as "By Grabthar's hammer", "Jaq and Gus took the crusts").
- Words (item 6): 72 swaps on 64 American cards (center, mold, chocolate for choc, ham for leg ham, peanut butter and jelly, lemonade for lemon squash and barley water, Swiss chard, cornbread for damper, gelatin, counter for bench) plus Hook, Lebowski, TMNT III, Get Shorty, Chef and The Adjustment Bureau's hand-built faces; 7 British cards print aubergine, courgette and minced lamb. tests/us-words.test.cjs reads the new words; tests/spelling.test.cjs lets peanut butter and jelly print on American cards only; three snack starters that now say chocolate are kept in scripts/check-sweet-starters.cjs.
- Names (item 9): Attack of the Clones, Casablanca, The Princess and the Frog and Big Daddy cut back to three uses of the owner's name.
- Desktop (item 10): a desktop page view never cuts through a photo or poster (pvPanels counts pictures as covered on desktop), so Zoolander's poster keeps its frame. Not done: lifting the smallest note type to 13px and bringing the menu above the poster on the first screen.
- Checks (24 Nov, 3:50pm to 6pm, 2 cores): all node tests pass; ripple 0 gaps; check-pages 0; check-print-text 1,000 in 20 batches of 50, 2 flags (Kingsman's footer, unchanged data, passed on recheck; Fantastic Beasts' new shop words too long, shortened and rechecked); check-menu-fit 1,000 in 4 chunks, 0; check-price-sense 1,000, 0; check-phone-fit, check-prep-a4 and check-phone-panels on the 171 changed films, 0. Photo-on dump of all 1,000: cut-notes 4 (the 3 known alcohol-free banquet swaps and Klaus's new house note, shortened), one-touch test 0 new. page-recipes rerun for the 171 changed films. Previews: 281 stale rerendered, --stale clean.
- Re-score: docs/review-47.md, 6.9 (down from 8.6), a reviewer that never saw this file, the ops or earlier reviews, scoring a photo-on dump of this branch plus the live pages. Phone 8.5, film pages 9.0, notes 8.0, prep 8.0, true to film 7.0, period 6.5, setting words 6.5, prices 6.0, template words 5.5, desktop 5.0. A much stricter reviewer, and it opened the full size view on one film per layout, which no earlier review did. Its top items: the desktop full size view kept the column's panel clip with no page buttons on about 200 cards (on main too, so live now); cards that tour the film's scenes (Last Crusade, Raiders, Crystal Skull, Walk the Line, the Harry Potter cards, John Wick 4's currywurst); prices and trade lines at places that sell no food (florist, garages, comic shop, video store, gym, family kitchens on the lab and kiosk layouts, "Kitchen shuts" at homes); restaurant food in prisons and hospitals (The Italian Job, Face/Off, Suicide Squad, Silence of the Lambs); Australian words and Celsius on American cards; bar tab prices.
- Fixed straight after: the desktop full size view clears the column's clip and panel mask and pages the card with the same views and buttons ("Left side"/"Right side" only for two parts) (Gremlins, Zoolander, Hot Shots! checked); American cards print °F on the kiosk strip and "buy the room a round" on the bar tab (libUS); wombok, short black, eye fillet and "shout" off American cards (Batman Begins, Freaky Friday, Turning Red, Scarface, A Bronx Tale, Prometheus, Wolf of Wall Street, Newsies, Me Myself & Irene, Brewster's Millions; tests/us-words.test.cjs reads them); the diner's home words say "on the TV" and "Dinner at six", not lounge room or trade hours; Face/Off's canapés and Suicide Squad's bocconcini skewers swapped for grilled cheese with tomato soup and franks and beans. Josh, 24 Nov 6pm: the McDowell's card (live) had the rings note running into "From the counter" and Apple pye's note touching the crisps; the rings and pye lines are shorter now so each sits in its own space (Coming to America print text and phone fit rechecked). All tests pass, ripple 0, the changed films rechecked on print text, phone fit, prep A4, menu fit and price sense, previews --stale clean.
- Left for review 48 (not started): the scene tours (Indiana Jones, Harry Potter, Fantastic Beasts, Ocean's, Walk the Line), non-food venues that print prices and trade lines (florist, garages, comic shop, video store, gym, homes on the lab and kiosk layouts), The Italian Job and Silence of the Lambs (both defensible from the films, Josh's call), bar tab prices, an anachronism pass on feta, sourdough, blini and lime mayo before 1960, desktop note type at 13px and the menu above the poster.
- Next (waiting on Josh): deploy fix/review-46 on his go (check main is still 8004b95a first). The full size view fix and the McDowell's fix are worth having live even if the rest waits.
- 24 Nov, 6:40pm: deployed on Josh's go. main was still 8004b95a; fast-forwarded to 85557e2e, Publish site run 45356594861 passed on its second try (the first failed on GitHub's side fetching artifact metadata), live app.js?v=a2e6dbd5 matches and Coming to America's film page shows the shorter rings note.

## 24 Nov, 6:53pm onwards: review 47 worked (branch fix/review-48 off main 1963c347, NOT deployed, held for Josh's go)

Josh: work through docs/review-47.md (6.9) on fix/review-48, quick ones first, same rules (words fit where the film is set, cook 5 stays, no new touch repeats beyond the baseline, edition-sync after every op batch, docs/layout-tracker.csv rebuilds itself). Already fixed on review 46 and not redone: the desktop full size view, °F and "shout", wombok, short black, eye fillet, Face/Off canapés, Suicide Squad skewers, the McDowell's spacing. The Italian Job and The Silence of the Lambs left alone (Josh's call). Ops in audit/ops/r48 (tours, swap-tours, period, words, notes, prices, touch). Dumps in /tmp/r48 (gone with the box). New tools: scripts/r48-ops.py (rename a dish or set a printed note in every copy a film keeps, poster editions too) and scripts/r48-us-spell.cjs (American words on American cards: curb, mom, cart, cilantro, line for queue).
- One venue per card (item 2): Last Crusade stays in Henry's study (Venice, castle, zeppelin, Hatay and Petra names off the dishes); Raiders at the Raven (Not-bad dates, chickpea fritters, semolina cake, dal bhat with tomato achar in place of Sallah's koshari, sign "Marion's bar, Patan, Nepal"); Crystal Skull's Hangar 51 canteen serves devilled eggs and meatloaf with mashed potatoes (no ceviche or lomo saltado), Nazca and Marshall College names gone; Walk the Line at Folsom serves chili con carne with cornbread (no Memphis ribs), sliced turkey and biscuits with gravy, no Dyess or Hendersonville; John Wick 4's bar currywurst is now yakitori skewers. Harry Potter: Philosopher's Stone (no trolley, no Christmas at the welcome feast), Chamber (Molly's violet cream puffs, Errol's jelly, Burrow toffee), Azkaban (no Honeydukes or One-Eyed Witch, the tea leaf biscuits note is food now), Goblet (sausage baps), Order of the Phoenix (no Hog's Head or Great Hall, Tonks's pink cupcakes in place of Umbridge's), Half-Blood Prince (no train or shop names), Deathly Hallows 1 moves to the Forest of Dean camp (the tent the labels already used; cue at the tent), Deathly Hallows 2 (food comes up the tunnel from Aberforth). Fantastic Beasts: Blind Pig off the bakery's gin fizz, Crimes of Grindelwald's French Ministry and staff room names off, Secrets of Dumbledore's Berlin and Hog's Head dishes now delegation dishes at the election. Ocean's Twelve stays at Lake Como (no Amsterdam or Rome names). Spider-Man: Far From Home's "Euro Trip" card is the Venice hotel terrace on night one (no Prague, Netherlands or Tower Bridge, euro in Venice).
- Places that sell no food (item 3): payWord prints no prices where the venue is a florist, garage, comic or video store, gym, pawn shop, toy shop, hardware store, barbershop, car wash, auto parts, gallery, studio, newsroom, office, chuck wagon or campaign truck, whatever the layout (PAY_NOFOOD, unless the name says cafe, bar, kitchen, deli and so on); "Order at the window" goes with the prices. Scream 3's craft services truck is free. The diner layout reads a florist (Little Shop: Flowers for all occasions, Supper at the workbench, no hours, booths or counter service) and drops "Form No." at a home or florist; the hotel layout's tag says the home words, not "Hang on your door", at a home; the kiosk at a home says "Dinner at", not "Kitchen shuts"; the bistro at a home says "Places set, dinner for two", no table number (Get Out, Meet the Parents, Meet the Fockers, The Aristocats). An emptied price between two commas no longer prints ",," (Man of Steel, The Flash).
- Prices (item 6): the bar tab layout prices bar food at 0.6 of the decade band unless the bar is a hotel, club, casino, resort or lounge one (Onward's mains now $9.95 to $11.50); a cocktail costs at least two fifths of the cheapest main and half the dearest sweet, and kir, sidecar, Manhattan, old fashioned, Blue Hawaii, highball, cognac, brandy and the rest count as cocktails (Batman's Kir royale $2.50, not $1.00); Ocean's Eleven's Bellagio priceK 1.4.
- Period food (item 7): Peter Pan's toasts are crushed peas with Wensleydale; It Happened One Night's carrots come with herb cream cheese (the raw carrot scene) and the mocha is coffee with cocoa; Roger Rabbit's carrots get a cream cheese dip and the 1947 French onion dip is an onion cheese spread; Holiday Inn's and Oppenheimer's sourdough is white toast; Road to Perdition's is a rye loaf; Rear Window's bocconcini is mozzarella; Three Amigos and Coco's corn has cotija, Field of Dreams' Iowa corn has butter; Pirates 5's 1750 conch fritters lose the mayo. Kept on purpose: Middle-earth, the Mummy films, Casablanca, Wonder Woman's Themyscira, Big Night, Luca, Totoro, Bugsy's 1945 blini, BTTF III's sourdough biscuits (a western staple), Dial of Destiny's Sicilian granita with brioche.
- Words (item 5): spelling stays Australian on every card (tests/spelling.test.cjs, review 19), so favourite, colour, honour, theatre and armour print as before; only the words change on American cards: curb, mom, cart (From the cart, dessert cart), cilantro, the line not the queue, coconut candy (Grease), Shrek's chicken legs (no marylands), Edge of Tomorrow's sticky toffee pudding (Heathrow), Dumbo's marshmallow bars, The Flash's "mom" and "the store". A spelling pass was tried and undone the same day because it broke the house spelling rule.
- Notes and drift (items 8 and 9): Face/Off's peach sparkler, Charlie's gum dinner and The Goonies' fish and chips lead with the food; Bridget Jones's not-blue soup moved to starters; Zoolander's cucumber bites cook 0 min; "a apple gravy" and "into a icing" fixed.
- Shopping (item 10): a plain onion is a brown onion, so "1 brown onion" and "2 onions" add up (The Departed now 3 brown onions); "slightly softened" goes off the list.
- Desktop (review 46 item 10, review 47 item 1 follow-up): a shared film link opens at the menu tabs on desktop, like a spin, so the first screen shows dishes; a desktop page whose notes still print under 13px at column width is read in column views (pvReadViews with a 13px floor on desktop), as the phone does (Caddyshack, Fast Times).
- Checks (24 Nov, 7:50pm to 10:45pm, 2 cores, two lanes): all node tests pass; ripple 0 gaps; check-pages 0; check-price-sense 1,000, 0; check-menu-fit 1,000, 8 flags that were the check reading "7.15 pm" and "5.30 PM" as prices on cards that now print none (the check skips times now), rechecked 0; check-print-text 1,000 in 20 batches of 50, 1 flag (Kingsman's footer, unchanged, passed on recheck); check-phone-fit, check-prep-a4 and check-phone-panels on the 63 changed films, 0. Photo-off dumps of all 1,000 before and after: check-touch 0 new (baseline 426 known), notes-first unchanged. A shrimp-as-premium price rule was tried and taken out (it put Men in Black 3's shrimp crackers at $9). page-recipes rerun for the 63 changed films. Previews: all 1,000 re-rendered (the app change makes every preview stale), --stale clean.
- Not done: the reviewer's other note and drift counts (83 card-to-phone note differences, 92 shrimp-on-card, prawns-in-recipe, which is the house rule), shopping merges beyond onions, The Italian Job and Silence of the Lambs (Josh's call), and spelling on American cards (Josh's call: the house spelling rule says Australian everywhere).
- Next (waiting on Josh): the re-score below, then deploy fix/review-48 on his go (check main is still 1963c347 first).
- Re-score: docs/review-48.md, 6.8 (review 47 was 6.9). The reviewer never saw this file, the ops or earlier reviews, and it opened the full size view on one film per layout at 1280. Scores: film pages 9.0, notes 8.5, prices 8.5 (up from 6.0), setting words 8.5 (up from 6.5), phone 8.5, prep 8.5, period 8.0 (up from 6.5), desktop 6.5 (up from 5.0), template words 6.0, true to the film 5.5 (down from 7.0). The overall is held down by one-venue judged across the whole library: about three in four cards still name dishes from other scenes (True Romance's comic shop, Temple of Doom's Shanghai club serving Pankot food, Man of Steel, The Incredible Hulk, Return of the King, Home Alone's Little Nero's), and it reads the dishes as a florist or video store cooking. Its other items: 303 cards stamp the release year into form and bill lines ("Form CF-1968. 2005."); "Open every day" and lab, bar tab, truck and "Carte no." lines on homes; the full size view misses parts of the hospital, dim sum and candy bar layouts at 1280; prices on the Polar Express, North's Workshop and the Lake Como villa; Granny Smith pie in 1885.
- Next (waiting on Josh): deploy fix/review-48 as is, or not; then review 48. A library-wide one-venue sweep is the big one (about 750 cards) and needs his call on how (agent teams, like the 4 Nov menu sweep).
- 25 Nov, 5:45am: deployed on Josh's go. main was still 1963c347; fast-forwarded to f63a3161 (fix/review-48), Publish site run 45473288109 passed, live app.js?v=16a98b23 matches.
- Josh's calls for review 48 (25 Nov): (1) the release year printed in prices, form and bill lines ("Form CF-1968. 2005.") is his Easter egg on purpose: keep it, do not fix review 48 item 3's first bullet; (2) one-venue sweep cancelled (25 Nov, 6:00am, reverses his 5:45am call for agent teams): a card captures the whole film's world and theme for fun and immersion, so dishes from other scenes and places in the film are welcome; reviewers must not score down for a dish being from another scene or location, and any such finding is excluded from the score and the to-do list; (3) spelling stays Australian site-wide (favourite, colour, theatre), only the words change on American cards; (4) shop venues that don't cook (Scream's video store, Little Shop's florist and the like) keep their shop as a fun setting, with the food treated as brought in: do not move them to a home, and tell the next reviewer this is by design.

## 25 Nov, 6:01am onwards: review 48 worked (branch fix/review-49 off main 9f4e8399, NOT deployed, held for Josh's go)

Josh: work through docs/review-48.md (6.8) on fix/review-49, quick ones first, same rules (words fit where the film is set, Australian spelling site-wide, cook 5 stays, no new touch repeats beyond the baseline, edition-sync after every op batch, docs/layout-tracker.csv rebuilds itself). By design and skipped (Josh, 25 Nov): the release year in prices, form and bill lines (his Easter egg); shop venues that don't cook (Scream's video store, Little Shop's florist); dishes from other scenes and places in the film (a card captures the whole film's world). The Italian Job and The Silence of the Lambs left alone. Ops in audit/ops/r49 (period-words-notes, house-drinks, house-drinks-2, house-snacks). Dumps in /tmp/r49 (gone with the box).
- Stock lines on homes (item 3): the diner at a home drops "Open every day" and "Open all night" from its sign and "Made fresh every morning" reads "Made from scratch at home" (Man of Steel, The Flash). The lab layout has two more kinds: a real lab (lab, laboratory, telepod, lair) prints "Lab sheet" and "Keep food off the bench. Samples subject to supply." (Young Frankenstein, Dr Evil's lair, Flubber, The Fly, Gru; Despicable Me and The Fly word swaps moved onto the new lines), and a castle room (Room of Requirement, great hall, common room) prints hall words ("Tonight's spread", SUPPER'S ON, "Supper sheet"); the tray hatch and rations stay on messes. The bar tab layout reads a man cave as a home (I Love You, Man: no "Tab No."). The truck layout at a home (house, home, kitchen, houseboat, flat, apartment) reads Dinner Tonight, "Seconds while they last", Your plate and Overheard at the table (Oliver & Company's houseboat, Dude, Where's My Car?, Always Be My Maybe, MacGruber). The bistro at a home or wherever nobody pays prints "Place card", not "Carte no." (Get Out, Bridget Jones, Meet the Parents, Meet the Fockers, Pongo's flat, The Aristocats, Wall Street, The Little Mermaid, Ocean's Twelve). The dining car says "Write your order on the card" off American cards (From Russia with Love, Train to Busan); a film's own word swap for that line still wins.
- Prices where nobody pays (item 5): The Polar Express (pay "", "Hot chocolate comes round with the waiters"), Ocean's Twelve's Lake Como villa (pay ""), and Rise of the Guardians' North's Workshop: its "3.65 crowns" slipped past the no-pay pass, which now catches a coin price with cents ("3.65 crowns", "2.50 cr").
- Desktop full size view (item 4): pvCover in app.js checks every view against the card's text; a page with text outside every view gets a whole-page overview ahead of its views (marked cover, so the column still opens on the dishes, and the full size view fits it to the screen). Hospital (Rain Man, Shutter Island: header, poster, scenes, nurse's note and cue now on page 1 of 3), dim sum (whole sheet, then the order sheet whole: a [data-pvzoom] block is never cut into slivers on desktop, so Kung Fu Panda 2 opens on the whole order sheet), candy bar (Roger Rabbit's middle column on page 1 of 4). The Big Lebowski also gains its whole-page overview as page 1. Each full size page opens at its own reading size, and Left side / Right side only labels two halves of one page.
- Period (item 6): Back to the Future III's pie is tart apples, no Granny Smith; Tony's (Lady and the Tramp, hand-built) serves bruschetta, not garlic bread, and candied peel in the cannoli, not chocolate chips; Men in Black 3's "Black suit coffee cocktail" (no espresso martini in 1969); Little Shop's "Fountain cola with vanilla syrup"; The Dish's "Cheese and Vegemite pinwheel scones".
- Words (item 7): shallot (My Best Friend's Wedding), cilantro and chili (The Incredible Hulk), fries (After Hours), white fish in Fleur's bouillabaisse. The Notebook's card already says blue crab; the recipe's "blue swimmer crab" is the house rule (recipes stay Australian).
- Notes and dishes (item 8): Raiders' Not-bad dates are almonds and bacon in note, method, shopping and recipe (goat's cheese failed the era test); A Quiet Place's custard is "Poached pears with soft custard"; The Rock's arancini and Blade Runner 2049's garlic describe the food; Deathly Hallows 2's dry stew is "Lamb and root vegetable stew" (the dry pass had printed "Lamb and coffee stew"); Home Alone's Fuller's cola keeps cold in the fridge (0 min, no more "start 3 hr 20 min earlier"). 30 plain poured house drinks are made drinks now (shandies, floats, flavoured milks, diner coffee with cream, chicory coffee on E Block). Kept on purpose because they are the scene: Marion's rye contest, Rose's milk with a straw, the Medieval Times Pepsi, the Dark Knight Champagne, the Merovingian's Bordeaux, the Slaughtered Lamb bitter, Good Will Hunting's shot and a beer, Hut 104's tea, Declan's pint.
- Phone headings (item 9): a hand-built spec whose sign is an image path or a plain string printed its second letter ("s", "r"); the phone heading and the venue line read the brand unless the sign is a list (Pulp Fiction, Kung Fu Panda).
- Repeat snacks (item 10): five stock house snacks swapped (Flash Gordon, Superman II, Beethoven, Lethal Weapon 3, Detective Pikachu). Kept: pretzels, popcorn and devilled eggs at stadiums, fairs, cinemas, bars and the films that make a gag of them (Killer Klowns' popcorn, Runaway Bride's eggs, Arachnophobia's checked bowl). Not done: a library-wide thinning of starters (about 200 cards, recipes and all); needs Josh's call.
- Checks (25 Nov, 7:45am to 11:45am, 2 cores, previews, price sense and the reviewer sharing them): all node tests pass; ripple 0 gaps; check-pages 0; check-price-sense 1,000 in chunks of 125, 0 (a single run crashed its tab under load); check-menu-fit 1,000 in chunks of 250, 0; check-print-text 1,000 in 20 batches of 50, 1 flag (Kingsman's footer under load, unchanged since review 48, passed on recheck); check-phone-fit, check-prep-a4 and check-phone-panels on the 118 changed films, 0. Photo-off dumps of all 1,000 before and after: 0 errors, 0 dashes, 111 cards changed, check-touch 0 new beyond the baseline, notes-first unchanged (31). Full size view checked at 1280 on Rain Man, Shutter Island, Kung Fu Panda 2, Rush Hour, Roger Rabbit, Scream, The Big Lebowski and Grease: every text line shows on some page. page-recipes rerun for the 7 films with recipe changes. Previews: all 1,000 re-rendered (the no-pay price regex is in the stamped price code; 11 timed out under load and were redone), --stale clean.
- Re-score: docs/review-49.md, 9.2 (review 48 was 6.8). The reviewer never saw this file, the ops or earlier reviews, was told the three by-design calls, and opened the full size view on one film per layout at 1280: all 40 show every part of the card (only the food court's still caption missed). Scores: film pages 9.6, true to the film 9.5 (up from 5.5), prices 9.5, setting words 9.4, prep 9.4, period 9.2, notes 9.1, desktop 9.0 (up from 6.5), phone 9.0, template wording 8.7 (up from 6.0). What holds it back: dry cards whose printed drink keeps the old wording while the phone has the alcohol-free one (Return of the King, The Two Towers, Battle of the Five Armies, Miracle on 34th Street, Friday the 13th, Violent Night, Muppet Treasure Island, Project Hail Mary); a few names that don't match their notes (Rocky III's cannoli and clams, Goldfinger's ham sandwiches and prawn toasts); "Small Plates" on period club cards; stray stock lines (Meet the Parents' "Late service", Paranormal Activity's "Note from the desk", Bates Motel's coffee shop, campfire "Table no." at homes); single slips (Wall Street espresso tonic, Anchorman carne asada fries, Three Amigos street corn, Short Circuit food truck, Annie's "At home, 1982", Storm Boy's phone font).
- Next (waiting on Josh): deploy fix/review-49 on his go (check main is still 9f4e8399 first), then review 49 if he wants the push to 9.5.
- Live: 25 Nov 1:40pm on Josh's go. main fast-forwarded 9f4e8399 to 19094d4d, pages.yml run 45541126628 passed (app.js?v=d6aa36c9). Live page not fetched from here (no approval for the web fetch); Josh to spot check on his phone. This note is on main after the deploy, docs only.

## 25 Nov, 1:45pm onwards: review 49 worked (branch fix/review-50 off main 6741658b, NOT deployed, held for Josh's go)

Josh: work through docs/review-49.md (9.2) on fix/review-50, quick ones first, same rules (words fit where the film is set, Australian spelling site-wide, cook 5 stays, no new touch repeats beyond the baseline, edition-sync after every op batch, docs/layout-tracker.csv rebuilds itself). By design and skipped (Josh, 25 Nov): the release year in prices and form lines (his Easter egg); shop venues like Scream's video store or Little Shop's florist; dishes from other scenes or places in the film. The Italian Job and The Silence of the Lambs left alone. Ops in audit/ops/r50 (swaps, notes, notes-2, words, table-no, meet-parents, period, house). Dumps in /tmp/r50 (gone with the box).
- Dry drinks (item 1): the printed cards already ran the dry pass; the reviewer read dump-cards' raw print list, which did not. dump-cards now runs dryText over the list on a dry card, so the list reads what prints. Real faults fixed: KDRY turns "pale ale" (and English, Irish, craft, wheat ales, beers and lagers) into plain "ginger beer", not "Pale ginger beer" (Return of the King, whose af note also says ginger beer now); Friday the 13th's shandy is "Counsellors' cabin ginger lemonade" (the dry pass had named it "lemon squash" on an American card); The Two Towers' dry stew is "slow-stewed with thyme"; Violent Night's chaser is "Cold dark ginger beer"; The Wolf of Wall Street's house "non-alcoholic beer" is a yacht deck vodka lemonade.
- Names and notes (item 2): Rocky III's Venice beach fried clams are real clam strips in a cornmeal crust and the Thunderlips cannoli are real ricotta cannoli (dish-swap, full recipes, veg alt on the clams); Goldfinger's house ham sandwiches are ham and English mustard on white, the prawn toasts lose the smoked salmon; Free Willy's chowder names the clams; Heat's coffee and pie names the coffee; Dumb and Dumber's taquitos describe the taquitos; Three Amigos' tacos have tortillas; Nightmare Before Christmas' twists say cheddar; Friday the 13th's cobbler is a biscuit topping again (an American-words op had made it "buttermilk graham cracker crust").
- Club heading (item 3): the club layout's starter heading follows the period: Hors d'Oeuvres for a priceEra before 1930 or the 1930s-40s look (Casablanca, Dick Tracy, Moulin Rouge, Temple of Doom, Harlem Nights, Chicago, Sinners), To Start from the 50s to the 90s, Small Plates for 2000s and modern. Ace Ventura 2's tiki word swap says To Share.
- Stock lines (item 4): bistro at a home heads "Dinner at home" (no "Late service, quiet tables") and a sign that names the hour sets the place card's time (Meet the Parents: Dinner for five, 7:00 pm, party 5 in the flavour); motel at a home drops POST CARD, the cue is "Note on the fridge" and drinks head "Drinks" (Paranormal Activity, Barbarian); a motel parlour (or flavour cafe false) says "Supper in the parlour, behind the office" (Psycho); 13 campfire cards lose the "Table no." word swap (Card no., Wolf Creek "Site no.", Robin Hood and Deathly Hallows 1 "Camp no."); the hotel layout charges no tray charge at a bar, lounge or lobby (Inception, Lost in Translation); the bar tab layout never says shout or buy the room a round on a kids or dry card (Onward).
- Period (item 5): Wall Street's Bluestar iced coffee is black coffee shaken with syrup and cream; Anchorman's carne asada plate (hand-built spec too); Three Amigos' grilled corn; Short Circuit's short-order double burger and lunch truck egg rolls (the venue is Stephanie's Lunch Truck); Annie's hotel flavour has year 1933, so it prints "At home, 1933".
- Phone font (item 6): a Modak display face (1970s kiosks: Storm Boy, Jaws 2) prints phone dish names in the body face; section headings keep Modak.
- Not done (not on Josh's list): Animal House's feta and pita, Lady and the Tramp's rosemary soda, A Christmas Story's loaded potato bites, item 7 desktop gaps, item 8 shopping doubles, item 9 plain bought drinks, item 10 empty "How to make it". A name-against-note sweep of all notes was run (/home/claude/tools/namenote.py, gone with the box): 153 hits, nearly all notes that rightly skip the dish name; the real ones are fixed above.
- Checks (25 Nov, 2:05pm to 3:55pm, 2 cores, one thing at a time): all node tests pass; ripple 0 gaps; check-pages 0; check-price-sense 1,000 in chunks of 125, 0; check-menu-fit 1,000 in chunks of 250, 0; check-print-text 1,000 in 20 batches of 50, 0; check-phone-fit, check-prep-a4 and check-phone-panels on the 75 changed films, 0. Photo-off dumps of all 1,000 before and after: 0 errors, 0 dashes (Beetlejuice's spaced-out "B I O - E X O R C I S T" sign is the art), 75 cards changed, check-touch the same 176 films and lines before and after (0 new), notes-first 0. The diner title line and the prom "A note from" line flip between runs on a few cards (fit timing, unchanged code). page-recipes rerun for the 12 films with recipe or name changes. Previews: 181 stale re-rendered, --stale clean.
- Re-score: docs/review-50.md, 8.7 (review 49 was 9.2). A new reviewer that never saw this file, the ops or earlier reviews, was told the three by-design calls, and opened the full size view on one film per layout at 1280. It read harder in new places rather than finding regressions: every review 49 item it rechecked is fixed. Scores: film pages 9.6, phone 9.2, true to the film 8.9, desktop 8.9, prices 8.8, notes 8.7, period 8.6, prep 8.6, setting words 8.4, template wording 7.8. What holds it back (all there before this branch): about 275 footer label lines whose moment doesn't fit the label ("Lost and found: Elijah's brittle bones."); stock lines on homes (Paranormal Activity's "Last stop before", "Blue Plates"; Thor: The Dark World's toasts and a doubled sentence; "Dinner for two" on family dinners; Easter Parade on the candy bar layout); alcohol on Shawshank, T2, The Fugitive and X-Men; Australian words on American cards (spider floats, self-saucing, takeaway, jam drops, pavlova on 16 cards); ten period slips (The Fly's iced latte, Dazed's michelada); six name and note mismatches; about 40 Prep sheets with a doubled shopping line; a few odd price pairs; Back to the Future's 7px "Guest check".
- Next (waiting on Josh): deploy fix/review-50 on his go (check main is still 6741658b first), then review 50 if he wants it.
- Live: 25 Nov 5:25pm on Josh's go. main fast-forwarded 6741658b to 43d306e4, Publish site run 45567711801 passed on its second try (the first failed on GitHub's side fetching artifact metadata), app.js?v=94acbca9. Live page not fetched from here; Josh to spot check on his phone. This note is on main after the deploy, docs only.

## 25 Nov, 5:33pm onwards: review 50 worked (branch fix/review-51 off main b5d10d86, NOT deployed, held for Josh's go)

Josh: work through docs/review-50.md (8.7) on fix/review-51, quick ones first, same rules (words fit where the film is set, Australian spelling site-wide, cook 5 stays, no new touch repeats beyond the baseline, edition-sync after every op batch, docs/layout-tracker.csv rebuilds itself). By design and skipped: the release year in prices and form lines (his Easter egg); shop venues like Scream's video store or Little Shop's florist; dishes from other scenes or places in the film. The Italian Job and The Silence of the Lambs left alone. Ops in audit/ops/r51 (swaps-dry, swaps-drinks, swaps-rocky-horror, quick, words-homes, hand/*, touch, thor, fix-spot, food-first and others). Dumps in /tmp/r51 (gone with the box).
- Dry drinks (item 3): Shawshank, T2's Pescadero, The Fugitive's Cook County and X-Men's school kitchen are on DRY_FILMS, and Jerry Maguire's SMI lunchroom (a workplace canteen) too. Their drinks are written dry with full recipes (dish-swap): Rooftop ginger beer with lime (cue "Pour the ginger beer", Red's note keeps the roof, no beer), T-1000 frozen lime slushie and an ice-cold lime Jarritos, Green River lime soda for the parade (Chicago's St Patrick's Day soda; the pâté's brandy is apple juice; the Scotch wink is now Gerard's storm drain standoff), Logan's maple root beer on the rocks. Promised drinks: Rick's champagne cocktail is the drink and mint tea the house drink (cue follows); Crocodile Dundee pours a Walkabout Creek cold pot (cue "Pour a cold pot", and its $3.75 rum pair is gone); Anchorman no longer promises liquor ("Tonight we eat like kings", "Hot butterscotch. Ron's pick.").
- Names and notes (item 6): Scream's pizza note names the pepperoni; The Holdovers' "cherries jubilee" (no "flaming" on a dry card); ID4's dry lemonade leads with the lemonade and berries; The Ring's chowder says fresh clams; Unforgiven's beet juice and vinegar; Dead Poets' comma (and its veg note leads with food); Pulp Fiction "Fried tenders and fries, to your car."; Three Men and a Baby "Sirloin, onions, Swiss, horseradish mayo on sourdough."
- Period (item 5): The Fly's brown sugar iced coffee; Rocky III's tomato garlic toast and soft tacos; Dazed's Wooderson's red beer (beer and tomato juice, no michelada); Rocky Horror's Cape Codder is a real one (vodka, cranberry, lime, full recipe); Beauty and the Beast's chicken and almond sandwiches (tarragon, no curry); Tony's garlic toast (Lady and the Tramp, card and template); Killer Klowns' chicken bites; Dick Tracy's browned meringue; Moulin Rouge's salted sirloin; 10 Things' salmon patties on a toasted bun with lettuce (no panko, brioche or arugula).
- Homes (item 2): the motel layout at a home prints its own kick ("Something is not right at" on tense cards), Dinner and Drinks headings, and "Pie and Sweets" only when a pie is on (Paranormal Activity, Barbarian); the diner at a home reads Dinner, Sweets and Drinks for Blue Plates, The Pie Case and The Fountain (Man of Steel, The Flash); Thor: The Dark World's flat has its own kick (flavour.look), its sign no longer repeats the tagline, and toasts are gone; the bistro place card counts the real party (Meet the Fockers 6, Get Out 5, The Aristocats 4, The Little Mermaid 3); Easter Parade moved to the club layout as the Fifth Avenue Supper Room, New York, Easter 1912.
- Footer labels (item 1, about 275 cards): window.winkSaid and window.winkPerson in app.js read each film moment. "Overheard" labels carry only a line someone says; a scene prints under a label that fits a scene: On screen tonight (cafe, takeaway, bistro, truck), On the TV tonight (diner, motel), On the TV in your room (hotel), In-flight movie (airline), Bar talk (pub, tiki), Tiki talk (kids tiki), Lunch talk (canteen), Table talk (bar tab at a home), Talk at the next table (tea room), Talk by the fire (tavern), Talk at table (banquet foot). The banquet's "Order of toasts" reads "Tales at table" when it carries film moments. The club never says "Ask the band about"; a scene is "No discussing ... at the tables" or "The house still talks about ...". The invite seats you near a person only ("Your seat, saved" otherwise) and a guest list holds people, else "Watch for".
- Words (item 4): spider floats are floats on seven American cards (Thor: Ragnarok's L&P spider stays, a Kiwi joke); Misery's hot fudge pudding cake; Anchorman's pudding cake; fluffy dumplings (Psycho, Lethal Weapon 3); Psycho's cider vinegar onions; fish sticks (Rain Man, A Goofy Movie); pumpkin pie spice words (Halloween, Addams Family Values); jam thumbprints (The Conjuring, The Great Escape); Strange Brew's fries and cheese curds; Hot Shots! last fries; My Cousin Vinny's biscuit; Mother's Day's shortcake biscuits; Dragnet's vanilla napoleon; libUS and Die Hard with a Vengeance's template print "Takeout orders"; an icebox only in an American house (Mary Poppins Returns' London house: "Pinned to the larder door"); pavlova is meringue on 12 cards outside Australia and NZ (Bugsy's hand-built card too).
- Shopping (item 7): shopTidy4 in app.js folds same-buy doubles: olive oil and extra virgin, mayonnaise and whole egg, small and baby potatoes, light soy and soy, frozen and plain pastry, a pack beside a spoonful, sized packs and measures added up (passata, coconut milk, German lager cans), eggs by the gram and by the count, candy canes, a drop and a teaspoon of colouring, a bare nutmeg beside a jar. Fresh and tinned, dried and fresh, light and dark stay apart. 78 doubles on 70 sheets down to 51 on 49, all different buys.
- Food first: taking Goose Island off The Fugitive's list took "island" out of the food words, which showed three notes that led with a place: Jaws' Narragansett, The Spy Who Loved Me's Sardinian pork and Me, Myself & Irene's wieners now lead with the food.
- Prices (item 8): a shake, malt, float or smoothie never costs less than a plain soft drink on the card (Rocky III's shake now 90¢); Home Alone's malt shake 1.95; Batman Forever's tenderloin note no longer reads as a sandwich; Jerry Maguire's margarita is the dry lime crush.
- Small type (item 9): Back to the Future's Guest check and Showtime cue at 13px (about 9px in the column view, checked on screen); the arcade's TIX unit never under 10px.
- Not done (not on Josh's list): E.T.'s closet campfire, Goldfinger's Front Nine, Shawshank canteen blur, the Rocketeer diner full size page 3, Lebowski and others untouched. A few labels like "Also on the list: Box Five" read as a person by shape.
- Late fixes after the re-score read: "On the TV tonight" on diner and motel feet printed on 1930s cards before TV (It Happened One Night, Holiday Inn, The Rocketeer), so the diner says "Counter talk" (Table talk at a home) and the motel "Desk talk" (Table talk at a home); Good Burger's float is "Grape Nose Boy float" (the longer name ran into the cue). 53 previews re-rendered, the 52 diner and motel cards rechecked on print text and phone fit, 0.
- Checks (25 Nov, 6:30pm to 10:40pm, 2 cores, the reviewer sharing them): all node tests pass; ripple 0 gaps; check-pages 0; check-menu-fit 1,000 in chunks of 250, 0; check-price-sense 1,000 in chunks of 125, 0; check-print-text 1,000 in 20 batches of 50, 2 flags (Kingsman's footer under load, passed on recheck as before; Good Burger, real, fixed and rechecked); check-phone-fit, check-prep-a4 and check-phone-panels on the 390 changed films, 0. Photo-off dumps of all 1,000 before and after: 0 errors, 0 dashes, 387 cards changed, one-touch test 0 new beyond the baseline (four new repeats from this branch's own lines fixed: T2 liquid metal, Dazed's Texas, Shawshank's tarring crew, The Fugitive's one-armed man), food-first 0. Previews: all 1,000 re-rendered (app change), then the stale ones after each fix, --stale clean.
- Re-score: docs/review-51.md, 8.2 (review 50 was 8.7). A new reviewer that never saw this file, the ops or earlier reviews, was told the three by-design calls, and opened the full size view on one film per layout at 1280 (all 40 work; only a Bad Santa still caption lands on no page). Scores: prices 9.0, phone 9.0, Prep and shopping 9.0 (no doubled lines in 30,820), true to the film 8.5, desktop 8.5, film pages 8.5, notes 8.0, period 8.0, template wording 7.0, setting words 7.0. It read harder in new places: club, loyalty card, "Last call:", "When the bell rings:" and stadium stock lines on homes, shops and old venues; "crispy potato bites" and some Australian words on American cards, and 27 hand-built phone menus that reword the card (prawns, spring onion, crumbed); honey chilli and brioche too early; alcohol at more workplace and prison canteens (Air, Days of Future Past, Tommy Boy, The Other Guys, Fallout, Escape from New York). Scored down wrongly, against the house rules: it counted yogurt, center, mold and chili on American cards as spelling slips, but those are the American words tests/us-words.test.cjs asks for (reviews 45 and 46). Its TV-before-TV item is fixed above.
- Live: 25 Nov 10:45pm on Josh's go. main fast-forwarded b5d10d86 to 40e7fc75 (fix/review-51, everything on the branch), Publish site run 45616364048 passed on its second try (the first failed on GitHub's side fetching artifact metadata, as last time), app.js?v=64a80680. Live page not fetched from here; Josh to spot check on his phone. Next: review 51 in a new chat, branch off main.


## 25 Nov, 10:50pm onwards: review 51 worked (branch fix/review-52 off main 190eb006, NOT deployed, held for Josh's go)

Josh: work through docs/review-51.md (8.2) on fix/review-52, quick ones first, same rules (words fit where the film is set, Australian spelling site-wide, cook 5 stays, no new touch repeats beyond the baseline, edition-sync after every op batch, docs/layout-tracker.csv rebuilds itself). By design and skipped: the yogurt, center, mold and chili item (the American words tests/us-words.test.cjs asks for); the release year in prices and form lines (his Easter egg); shop venues like Scream's video store or Little Shop's florist; dishes from other scenes or places in the film. The Italian Job and The Silence of the Lambs left alone. Ops in audit/ops/r52 (card-ops files in quick/, dry/, honey/, period/, prices/; dish-swap specs swaps-quick, swaps-dry, swaps-clueless; card-words specs tots, crisp, us-notes, us-notes2, air, lego). Dumps in /tmp/r52 (gone with the box).
- New tool: scripts/card-words.py swaps words in what a card prints (names, notes, house lines, flavour, veg and no-alcohol notes) and never in the method or shopping, so an American card can say tater tots while its recipe buys potato gems. card-ops files are one film per file ({"id","ops"}); a list of films in one file does not apply.
- Notes and film slips (item 6): Hot Fuzz serves the blue Cornetto (vanilla, chocolate and nuts, full recipe); Lego's $37 is Emmet's coffee (dish, recipe and cue); Klaus' herring is back "on crisp rye" (the dry-card rye swap in app.js now leaves "crisp rye" alone); The Green Mile cobbler has a buttermilk biscuit top; Mary Poppins Returns' note says crumpets; Thor: The Dark World's Frigga line is a signed note, not a quote; 22 Jump Street and Barbarian notes are food; 25 notes with "crisp" or "golden" twice (or the name's word again) rewritten (Office Space, Top Gun: Maverick, The Hangover, Return of the Jedi and others).
- Dry (item 4): Air, X-Men: Days of Future Past, Tommy Boy, The Other Guys, Mission: Impossible Fallout and Escape from New York are on DRY_FILMS with written drinks and full recipes: Every pair sold Coke float, Mystique blue lime cooler, fresh-squeezed lemonade, Gator's cherry limeade, White Widow's lemon fizz, Brain's jam jar lemonade (Jar Lemonade on the card); Air's cue pours the floats, Fallout's house drink is a short black. Escape's old no-alcohol swap in data/diet was removed (it was turning the new lemonade into green tea).
- American words (item 2): tater tots print on 14 American cards (Juno, The Mighty Ducks, Fargo, Mean Girls, Close Encounters, Jingle All the Way, Can't Buy Me Love, Shazam!, Venom, Venom 2, Weapons, Inside Out, Meet the Robinsons, Dogma); tests/spelling.test.cjs lets tater tots print on American cards like shrimp. 14 hand-built phone menus now use the drawn card's words (Donnie Brasco's Miami Garlic Shrimp, Casino's and You've Got Mail's scallions, breaded on Analyze This, Scarface and Mickey Blue Eyes, shrimp on Working Girl, Midnight Cowboy, Beetlejuice and Brewster's Millions, A Goofy Movie's graham crackers, Working Girl's romaine, Manhattan, Secret of My Success, Ghost Dog). Elm Street's coffee is from the percolator (its poster edition too), The Out-of-Towners pours a pitcher of heavy cream, As Good as It Gets has thick-cut bacon, The Graduate's steak Diane is tenderloin, Stakeout's cod comes with fries.
- Period (item 3): the hotel prints "Talk in the lobby" before 1950 (Some Like It Hot, The Water Diviner); the stadium prints "On the big screen" only from the 1980s at a real stand (locker room talk, talk at camp, talk in the hall otherwise, "Showtime cue" on the cue panel), and Rocky and Bloodsport say bell, not whistle. Honey chilli is off 14 pre-2010 cards (honey roasted peanuts at the ballparks, Buffalo wings for Rocky Balboa, Cajun butter for Brewster's, chilli oil for TMNT and others); brioche is off Con Air, Elm Street, Shutter Island, Reservoir Dogs and Beverly Hills Cop's recipe; Once Upon a Time in America serves bagels and schmear; Clueless has California rolls; The Sixth Sense strawberries are drizzled with white chocolate; Pretty in Pink tints with raspberry jelly crystals. tests/era-words.test.cjs now checks honey chilli, sushi and poke bowls and freeze-dried fruit before 2010, bagel crisps before 1990, bagel chips before 1980, brioche buns or rolls on American cards before 2008 (kept: Apollo 13's NASA freeze-dried strawberries, the 1989 Gotham gala's brioche toasts, poke in Hawaii). Easter Parade is in data/film-set-year.json (1912).
- Labels (item 1): club "Members only" only at a real club (Casablanca prints "Watch the door"); a record shop, lair, home, office or opera house gets its own kitchen line; a scene is "still talked about", never "No discussing ... at the tables". The cafe loyalty card is "Ten dinners at this table and you're family." at a home and a counter card at a shop. Bar tab, tavern and takeaway cues print "On cue:" (no more "Last call:", "When the bell rings:" or "Kitchen tip:"); the saloon's gritty heading is "Supper bell". Tiki says "Bar talk" only at a bar ("Word around here" otherwise). The diner at a home prints THE FAMILY, DINNER'S ON WHEN and HOME COOKING (Man of Steel, The Flash); the banquet at a flat prints "Tonight's courses" and "Places set for 4" (Thor: The Dark World); the tea room at a home never closes (Ghost). Grandma's Boy already prints home words on its bar tab, left as is.
- Film pages (item 7): a hand-built spec now carries "venue" (it wins over any older flavour venue), the place its card prints (Chez Bippy, Lou's Cafe, the Rainbow Room and 25 more), and build-seo prints "The menu comes from" from it, so all 1,000 pages name their venue; Mickey Blue Eyes says La Trattoria and Friday says Normandie & Western Market, as their cards do. Page titles are one format, "Film (Year) movie night menu" (tests/seo-pages.test.cjs).
- Desktop (item 8): Lou's flyer and guest check print at 15px (the left column is 236 wide and the poster a little smaller so it still sits inside the wall), the arcade TIX unit is max(13px,.62em), the hand-built cue strip label is 13px; nothing under 10px left on Back to the Future, Toy Story or Anchorman at 1280; Goldfinger's price ring sits inside its column.
- Prices (item 9): priceK sets the five westerns apart (Tombstone 1.15, Shanghai Noon 1.05, Unforgiven .92, True Grit .85, The Good, the Bad and the Ugly .75), Easter Parade .55 (roast lamb 45¢), Rocky .6.
- Checks (25 Nov 11:40pm to 26 Nov 3am, 2 cores, the reviewer sharing them): all node tests pass; ripple 0 gaps; check-pages 0; check-menu-fit 1,000 in chunks of 250, 0; check-price-sense 1,000 in chunks of 125, 0 (its "no prices" counts match main); check-print-text 1,000 in 20 batches of 50, 1 flag (Kingsman's footer under load, passed on recheck as before); check-phone-fit, check-prep-a4 and check-phone-panels on the 287 changed films, 0. Photo-off dumps of all 1,000 before and after: 0 errors, 0 dashes, 287 cards changed, one-touch and food-first 0 new beyond the baseline. Previews: 429 then 38 re-rendered, --stale clean.
- Re-score: docs/review-52.md, 7.9 (review 51 was 8.2). A new reviewer that never saw this file, the ops, RIPPLE or earlier reviews, was told the by-design calls and opened the full size view on one film per layout. Scores: Prep and shopping 9.0, true to the film 8.5, period 8.5 (up from 8.0), phone 8.5, film pages 8.5, notes 8.0, prices 8.0, template wording 7.0, setting words 6.5, desktop 6.5. Why it fell: (1) it scored down "chilli" on 259 American cards. That is against Josh's rule (Australian spelling site-wide, so chilli stays), and my brief listed "chili" among the by-design American words, which confused it. (2) It went deeper on the full size view than review 51: pub, cafe, deli and bowling mastheads and footers straddle the Left side / Right side split (Hot Fuzz "THE CROWN, S"), and hospital, prom, food court, dim sum and kiosk show some text only on an overview page at 5.6 to 9.9px. Those layouts were not touched on this branch. (3) New finds: alcohol at more canteens (How to Lose a Guy, 10 Things, RoboCop, Gallipoli), template voice at a dozen venues (Captain Marvel galley, Dirty Work precinct, Pretty in Pink still prints VIP), dish names promising what notes do not (The Martian, Avatar 2, IT), 10 hand-built phone prices that differ from the card (Serpico), docket and cobs on American cards, Thor's note signed by Frigga at Jane's flat. Its venue-line item (Friday, Pelham, Tootsie) was fixed after the read. Next: review 52 in a new chat; tell the next reviewer chilli is by design.
- 26 Nov, 4:45am: deployed on Josh's go. main fast-forwarded 190eb006 to 18c4bd6d (no other changes on main), Publish site run 45678193009 passed, live Friday page checked (new title format, Normandie & Western Market). Review 52 goes to a new chat.

## 26 Nov, 5:37am onwards: review 52 worked (branch fix/review-53 off main 2259b9ed, NOT deployed, held for Josh's go)

Josh: work through docs/review-52.md (7.9) on fix/review-53, quick ones first, same rules. By design and skipped: chilli on American cards (Australian spelling site-wide; yogurt, center, mold are the American words by design); the release year in prices and form lines; shop venues; dishes from other scenes or places in the film. The Italian Job and The Silence of the Lambs left alone (Silence is now on the tests/us-words.test.cjs skip list for its broad beans). Keep the movie theming, styling and Easter eggs.
Josh, mid-run (6:49am): "Are we losing direction? On a phone I want to click the menu and swipe through. Keep it simple." Call: finish this round's checks, skip the re-score, then do a phone-first fun pass (about 20 films: tap the menu, swipe, is it fun, does it feel like the film, is it easy) instead of chasing a 9.5 score. No reviewer was run on this branch.
Ops in audit/ops/r53 (quick/, period/; dish-swap specs swaps-quick, swaps-dry, swaps-period; card-words spec us-words). Dumps in /tmp/r53 (gone with the box).
- Voices and slips (items 7, 11): Jane's flat note is signed by Darcy (Jane would repeat her name past the touch limit); Love Actually's note is from Karen (biscuits from Number 10, hands off until the first lobster is home from the nativity); Encino Man prints "Wheeze the juice" once; Grilled grilled cheese and plum sauce sauce gone; The Martian, Avatar 2, Hulk pizza (pepperoni), My Fair Lady (violets), Shutter Island (cocoa), the lemon chickens now deliver what the name says; IT bakes real red cupcakes; Home Alone 2's drawn Lobster Newburg line matches the dish; Hulk's Rio card says chilli.
- Dry (item 5): How to Lose a Guy (peppercorn tenderloin, ginger lime crush, cranberry lime cooler), 10 Things (penne rosa), RoboCop (cherry cola), Gallipoli (Cairo street lemonade), X2 (stock stew, apple and mint soda), Singin' in the Rain (pan gravy) on DRY_FILMS with written recipes.
- Prices (item 9): BTTF II's Cafe 80s prices for 2015 (priceEra modern), priceK on 50 First Dates .65, Napoleon Dynamite .2, Bad Santa .55, Road House 1.6; the tea room charges more for a glass with alcohol in it than for the sandwiches (Ladies in Black's punch 3/11).
- Period (item 10): Grease and American Graffiti chilli fries with no cheese, Walk Hard's shoestring fries and gravy, Chicago's crust, plain soft pretzels at The Warriors' snack stand, no big ice cube before 2000, The Witch's currants and no star anise.
- American words (item 2): corn on the cob, cinnamon rolls, fava beans, rutabaga, a red not shiraz, bread bowls, counter, elevator, ketchup on 33 cards; cafe scrappy note "on the back of a receipt". tests/us-words.test.cjs checks cobs, docket, cinnamon scrolls, broad beans, shiraz, swede, kitchen bench.
- Venue voice (item 6): `words` for Ghost (dinner in the loft), Captain Marvel (Maria's kitchen stamps), Dirty Work (job board, hit list), Alien 3 (work detail, foundry shift), Pretty in Pink (staff only, soda fridge), La La Land ("Pure jazz. No samba. No tapas.", ten sets and the next one's on Seb), Weekend at Bernie's (deck platters, "Raise the cocktail flag"), Rocky (press row, one ringside); the home layout prints "From 17 Cherry Tree Lane."; the dining car prints a long title's subtitle whole ("Ghost Protocol, 2011").
- Hand-built phones (item 8): hbCardPrices in app.js puts the card's printed price into a phone note at runtime; 23 phone `d` lines now read the card's words; Julie & Julia keeps its drawn prices (`drawn:1`, kir at cost, $3.65, bruschetta now $5.25); Serpico's guest check reads 1.25, .10, total 1.35 like its menu; Home Alone 2's minibar is 9.75 on both.
- Desktop full size (items 3, 4): a menu shown in panels or reading views gets a last page "Whole menu, close up" when panels cut text or the smallest printed line is under 12.5px; it opens with that line at about 13px (up to 3.5x), pan to read. New check scripts/check-fullsize.cjs.
- Phone views (item 13): a reading view's edges move off any text line (Anchorman); new check scripts/check-view-cuts.cjs.
- Film pages (item 12): descriptions lower-case a later dish name unless it is a name; a printed-only dish lists the method's own amounts ("500g plain flour", not 520g or "1 packet"); Die Hard's phone says watercress. The eight venue lines were already right from review 51.
- New tool: scripts/reshop.py patches a recipes file's merged shopping list after dish-swap (card-ops already rewrites the shopping text).
- Late fixes during checks: Serpico back on the price check (guest check 1.25, .10, total 1.35 to match its menu); Home Alone 2 off `drawn` (minibar 9.75 on card and phone, the 19.92 sundae year egg stays); Julie & Julia's bruschetta $5.25; Grease's fries renamed "Paper boat chilli fries", Bernie's map "The beach house, roughly" and Thor's note from Darcy, to keep the touch counts at the baseline; IT and Encino Man notes lead with food; The Warriors' phone name is "Soft pretzels" like the card. A bug in my first phone view edge fix could loop forever and freeze the page (The Departed, Oliver & Company, Toy Story); the loops are bounded now and all 1,000 films were rechecked.
- Checks (26 Nov, 2 cores; Chrome's tab opening was flaky in batches, so phone checks ran in chunks of 5 to 20, one film at a time where a tab failed, with the proxy unset): all node tests pass; ripple 0 gaps; check-pages 0; check-menu-fit 1,000 in chunks of 250, 0; check-price-sense 1,000 in chunks of 125, 0 after the Serpico, Julie & Julia and Home Alone 2 fixes; check-print-text 1,000 in 20 batches of 50, 1 flag (Kingsman's footer under load, passed on recheck as before); check-phone-panels on all 1,000, 1 flag: Coming to America draws its dish names at 3.4px on a phone, the same on main (left for the phone pass); check-prep-a4 and check-phone-fit on the 158 changed films, 0; check-view-cuts on the changed films, 1: Three Men and a Baby's last reading view cuts "Shaken Vanilla Milk 1.87", the same on main (a fix that grew views made them screen-tall, so it was taken out); check-fullsize on the changed films, 0 after the zoom nudge. Photo-off dumps of all 1,000 before and after: 0 errors, 0 dashes, 158 cards changed, one-touch and food-first 0 new beyond the baseline. Previews: 209, then the late films, re-rendered; --stale clean.
- No re-score (Josh's call). Next: a phone-first pass on about 20 films (tap the menu, swipe through; is it fun, does it feel like the film, is it easy), starting with Coming to America and Three Men and a Baby. Deploy held for Josh's go.
- 26 Nov, 11:15am: deployed on Josh's go. main fast-forwarded 2259b9ed to 508c11f9; Publish site run 45733104021 failed twice on GitHub's side (upload fine, deploy step found no artifact), passed on the third try with GitHub all green; live app.js?v=81813151 and The Warriors page checked.

## 26 Nov, 11:15am onwards: phone-first fun pass (branch fix/phone-fun off main 4ee8f9d3, NOT deployed, held for Josh's go)

Josh: no more scored reviews for now. Most people use the site on a phone, so keep it simple: tap a film, tap the menu, swipe through. At 390 wide go through about 20 films (Coming to America and Three Men and a Baby first, then his favourites, one-offs, shared layouts, kids and Australian films) and answer: is it fun, does it feel like the film, is it easy to use. Fix only what gets in the way of tap and swipe or makes a menu flat. Keep every theme, style and Easter egg. Same rules (words fit the setting, Australian spelling, cook 5, edition-sync after op batches). The Italian Job and The Silence of the Lambs left alone.
Walked at 390x844 (Playwright, 2x): Coming to America, Three Men and a Baby, The Big Lebowski, Back to the Future, Dumb and Dumber, Jurassic Park, Wall-E, Anchorman, Ferris Bueller, Goldfinger, Hot Fuzz, Grease, Rain Man, Home Alone, Toy Story, Shrek, The Muppets (2011), Crocodile Dundee, The Castle, Muriel's Wedding, Mad Max Beyond Thunderdome, plus Moonstruck, Dog Day Afternoon, Denver, The Departed and Splash while chasing a site-wide fault. Code only (app.js, one formats.js marker); no card-ops, so no edition-sync needed.
- Fonts (Three Men and a Baby's cut line): cardFaces cached its views on the first measure, often before the menu's fonts loaded when a film was reached from another one (wheel, search), so the views were cut on fallback type (5 slivers, the last cutting "Shaken Vanilla Milk"). The cache key now carries pvFontGen, bumped on every font load and once more 600ms later; scalePreview re-measures (the opening view moves only if nobody has swiped).
- Old hand-built cards with no sheet size (Coming to America, Back to the Future): no swipe views at all (whole card at about 3px). pvReadViews reads the drawn size when none is set. Lou's draws dish names in pieces ("BREAKFAST" / "PLATE"), so for a card with no views a block's joined text counts its names, and blocks group by column: Lou's is now board, then grill column, then soda column. McDowell's marks its three columns itself ([data-pvview], new hook in cardFaces0): whole tray liner, then three column swipes; combos, coupon and cue stay on the whole view and the full size view (its combo strip does not line up with the columns).
- Pictures (Hot Fuzz and Crocodile Dundee's pub poster, The Muppets poster, Jurassic Park's island map were cut in half across two swipes): pvPanels' rule that a cut never crosses a photo or poster (review 46, desktop only) now runs on phones too. A reading view's top or bottom edge also clears a picture, keeping it whole when the view grows only a little (Toy Story's The Claw stays), and only where the new edge is clear of text.
- Prices and extra dishes: NM holds only the five cooked dishes, so blocks of printed extras were invisible to the reading views. A block with two or more priced lines (PRICE_RX, not on a tilted prop) now counts as dishes. A table whose dish column has no prices of its own (Anchorman's rundown: segment, talent, cost) joins the column beside it; if that row block is too wide to read bigger than the page, the page shows whole instead of a dish-column swipe that dropped A1, every price, the Talent jokes and the D4 "Ice cold milk / KILL" gag. Cropped panels (.fx-panel views: Big Night, The Untouchables) keep the old rules.
- Hot Fuzz's specials board lost its showtime cue and "two guns" line (a later panel replaced by a reading view of the dishes only): a later panel read as one view nearly its own width now shows as the panel itself. Muriel's counter list showed twice (poster panel, then its own swipe): when reading views fill the bottom of the opening panel, the panel's swipe stops above them.
- Stray words: a reading view lists the next column's words that stray into its side, and pvMask hides them while it shows (Dumb and Dumber's grill "Drinks" heading).
- Three answers per film (fun / feels like the film / easy): Lebowski, Wall-E, Jurassic Park, Goldfinger, Home Alone, Rain Man, Grease, Shrek, The Castle, Mad Max, Toy Story yes, yes, yes as they were. Coming to America, Back to the Future, Three Men and a Baby, Anchorman, Hot Fuzz, Crocodile Dundee, The Muppets, Muriel's Wedding, Dumb and Dumber yes, yes, now yes after the fixes above.
- Not fixed, needs a card change (flag for Josh): Moonstruck's mains, Splash's raw bar and Ferris's main page (shared bistro layout, notes about 7px) are full-width lists with the price far right; at phone width they cannot read bigger without losing prices, so they read through tap-to-zoom. The Untouchables' opening view is a tie in pvFirstDish that flips between two views from run to run (main too).
- Checks (26 Nov afternoon): all node tests pass; ripple 0 gaps (Coming to America's preview re-rendered); check-phone-panels over 1,000: only The Untouchables' tie; check-view-cuts over 1,000 then the flagged 43 rechecked: 3 (Goodfellas, Ratatouille, The Addams Family), the same 3 on main in this box; a new probe for prices and dish names on no swipe view went from 39 films to 29, the rest being diner "Today's special" notes repeating a menu dish, McDowell's combo line, whole-page views and the three full-width lists above.
- 26 Nov, 5:05pm: deployed on Josh's go. main fast-forwarded 4ee8f9d3 to 9c0c7dc4; Publish site failed four times on GitHub's side (deploy step found no artifact, or "try again later", status page all green), passed on the fifth (run 45772641150) after a 3 minute wait; live sw.js VERSION mns-dccdbe79 checked.

## 26 Nov, 5:10pm onwards: phone list swipes (branch fix/phone-lists off main 2269f9f6, NOT pushed, NOT deployed, held for Josh's go)

Josh: fix the three full-width lists too small on a phone (Moonstruck's mains, Splash's raw bar, Ferris Bueller's main page on the shared bistro layout, every bistro film checked). Tap the menu, swipe through, names, notes and prices readable without zooming. Keep every theme, style and Easter egg; the printed menu stays the same on desktop and paper. Same rules. The Italian Job and The Silence of the Lambs left alone.
This session could not push (push access refused), so the branch lives only in the chat's box; a patch file went to Josh. Code only (app.js, one print rule in index.html, build stamps); no card-ops, so no edition-sync needed.
- Why they were small: the lists run name to price across the whole page, so pvReadViews found no column to cut. Moonstruck's and Splash's page-one lists were dropped from the swipes entirely by the Anchorman wide-row rule (only on the overview at about 6px); the bistro's main page swiped whole at about 7px.
- Fix (phone only): a full-width list (three quarters of the page or more) whose smallest line would draw under 10.5px gets a swipe of its own: a copy of the list in the card's own type, colours and paper, set at a width where its smallest line draws at about 12px. Prices stay on one line; long lists split into even swipes at the widest gap, never ending a swipe on a heading or between a dish and its note. Parts placed apart (the bistro's list and its footer line with the "Carte no." egg) stack top to bottom; a part with no prices that cannot reflow (the bistro's still with its laid-over ticket and caption) comes across as drawn, scaled to the width. Tables, grids and lists with laid-over text are never reflowed.
- How: listViews/flowAnc inside pvReadViews. The copies are .pv-list children of the card, off the sheet, data-np and aria-hidden; the card's overflow clip is lifted only while copies exist (pvListsOff puts it back; cardLen() keeps the cache keys stable). Desktop never builds them; fillPrint and renderCanvas strip them, and @media print hides .pv-list.
- Rollout (Josh's call, 26 Nov evening: "roll out site-wide"): on for every film but The Italian Job and The Silence of the Lambs (PV_LIST_OFF next to PRICE_RX). A copy is used only when it reads clean, else the list keeps its old view: the copy carries each line's drawn type and colour (and a page's gradient paper: Godfather III, Rush Hour 2, Joker); paper grain and wear overlays and empty laid-on boxes are left out; it needs two dishes or prices, no line cut at the edge, no dish name squeezed past three lines (Caddyshack's scorecard), pictures under half of it and carried-over picture blocks under 30% of its height (photo strips on Strictly Ballroom, Monsters University, Speed fall back), no lines over each other (Lethal Weapon 2, Anchorman's rundown keep their old views), dish and price lines with contrast 3 or more on a flat paper, notes never clamped with "...". A picture block is only a caption-sized one (120 characters or fewer); a tall block with few words and no food stays on the overview. Every swipe carries a dish or price.
- Result: 328 films across 32 layouts get list swipes (all 26 bistro films, Moonstruck, Splash and 300 more); about 150 others failed a check and keep exactly their main view. List text median 12px; smallest Kingsman 9.6, Shaun of the Dead 9.7 (both up from 6 to 8). Eyeballed one or two films per layout (70) and a random 50 of the final set.
- Checks (final code): all node tests pass; ripple 0 gaps; check-phone-panels and check-view-cuts on all 328, 0 and 0; check-fullsize on all 328, 0; desktop at 1280 on a random 40 against main, all identical. Phone views of all 1,000 dumped on main twice and on the branch: only list films change, the rest is the timing noise main shows against itself.
- Next: push and deploy on Josh's go. If he wants more of the ~150 fallbacks covered, each fails one named check above, so they can be fixed layout by layout.
- 26 Nov, 8:15pm: patch applied on a fresh fix/phone-lists off main 2269f9f6 (same commit hashes, 1d75ea14 and 1c7f457a), all node tests pass, ripple 0 gaps, build-data changes nothing; branch pushed to GitHub. Deploy held for Josh's go.
- 26 Nov, 8:25pm: deployed on Josh's go. main fast-forwarded 2269f9f6 to efd369b5; Publish site run 45799521995 passed first try; live sw.js VERSION mns-162e5d07 and app.js?v=27edeb3d checked.

## 27 Nov, 5:30am onwards: phone list swipe fallbacks (branch fix/phone-lists-2 off main 2d97fd56, NOT deployed, held for Josh's go)

Josh: do the films that fell back from the list swipes (the ~150 that failed a copy check), layout by layout. Same rules.
- Found with a new probe, scripts/check-phone-lists.cjs (patches logging into app.js at serve time; TMDB images load like a phone). Before: 165 films refused, by faint (76: club, candy bar, canteen, banquet), no block to copy (52: prom, newspaper, club, one-offs), overlap (19: galley, kiosk), cut, squeezed, pictures.
- Fixes, all in listViews/flowAnc in app.js, phone only (desktop, print and Save PDF untouched as before):
  - Paper: when the list's own box has no colour, the copy takes the paper layer under the text (club, candy bar, canteen, banquet stock are their own layers), nearest layer first, a flat colour before a gradient (the banquet's gold frame), a gradient carried and judged by its average (candy bar wall). A board laid on the page under the list wins over the page colour (Elf's white board in its red frame, Good Will Hunting's chalkboard). A gradient only counts as paper when mostly solid; see-through vignettes and grids are painted for looks but never treated as paper (that vignette was why Good Will Hunting and the pub chalkboards passed while unreadable on main).
  - Contrast is judged against what sits right behind each line, flat or gradient (Red Heat's light boxes on a grey wall, Willy Wonka's lightboxes). Overlap is judged on the letters, not the taller line box (Scream's sign over its town line).
  - Blocks: a picture block set aside can leave one part, which is gone into (Carrie, Megamind); a part that cannot reflow whole is taken apart up to three levels (Newsies, Godfather II, Mean Streets, Big); a photo or poster block with no dish or price, a tall narrow strip of stills, and text laid on a photo stay on the overview (From Russia with Love). Paper textures do not count as pictures (Blade's and Two Hands' round tags stay).
  - Layout in the copy: floated notes unfloat (a tall one, Leo's sticky note, moves to the end of its part); a side by side row that crushes a line to three or more lines stacks, never a dish row (Lethal Weapon 2's title beside its sign tab); dish columns side by side stack, dividers cleared (the newspaper); text columns read as one; a fixed-height box grows to fit unless it holds a laid-over note (Old School, Carrie's cue).
  - A line next to invisible on the copy's paper (it read only over a photo or band that did not come across) is dropped, at most two; more means the paper is wrong and the copy is refused (Miller's Crossing page one keeps its old view).
- Result at 390x844, both versions with images loading: main 327 films with list swipes, 168 refused; branch 482 with list swipes, 12 refused (Donnie Brasco, The Departed, Trading Places, Crocodile Dundee, Rush Hour, Beetlejuice, Practical Magic, Caddyshack and Happy Gilmore scorecards, Men in Black 3, Starship Troopers, American Graffiti), each keeping exactly its main view. No film with a list swipe on main lost it (Kingsman showed once, timing noise on main too).
- Eyeballed: every fixed layout type one or more times (about 40 copies), a 25-film contact sheet of newly fixed films, and old against new copies on 39 films that already worked: same or better (paper now matches the card on the invite and banquet cards, Prizzi's Honor gets both pages). Known cosmetic: Alien's copy is on black without its faint grid.
- Checks (final code): all node tests pass; ripple 0 gaps; check-view-cuts and check-phone-panels on all 482 list films, 0 and 0; check-fullsize on a random 60, 0.
- Next: deploy on Josh's go. The 12 left each fail one named check; fix individually if wanted.
- 27 Nov, 8:20am: deployed on Josh's go. main fast-forwarded 2d97fd56 to 7ae46cff; Publish site run 45903760624 failed once on GitHub's side (deploy step found no artifact), passed on re-run; live sw.js VERSION mns-d3ad1e6d and app.js?v=e97ab02a checked.

## 27 Nov, 9:52am onwards: the 12 phone list fallbacks one by one (branch fix/phone-lists-3 off main 70994feb, NOT deployed, held for Josh's go)

Josh: the 12 films still on their old phone view (Donnie Brasco, The Departed, Trading Places, Crocodile Dundee, Rush Hour, Beetlejuice, Practical Magic, Caddyshack, Happy Gilmore, Men in Black 3, Starship Troopers, American Graffiti), one at a time, desktop and print untouched. Same rules.
Code only, all in listViews in app.js (phone only; desktop never builds the copies, print strips them). No card-ops, so no edition-sync needed.
- Donnie Brasco (pictures): a carried-over part counts as a picture only when it holds a photo or still; the shoe check ticket and house rule box are text props drawn as is.
- Trading Places (faint): an accent price at contrast 2.5 to 3 (the orange prices on cream) passes when the dish names on the same paper read at 3 or more, so a wrong paper is still caught. Both pages now swipe.
- The Departed (faint): the cue strip sits outside the green page, so the box over all parts had no colour and the copy went white; with no paper found, the page under the part holding the list gives it. Side effect on 11 films that already worked (Godfather II, Mean Streets, Prizzi's Honor, Bugsy, The Freshman, Raging Bull, Pelham, King of New York, Big, Tootsie, Fried Green Tomatoes): the copy's margin is now the card's paper colour instead of a white fallback.
- Crocodile Dundee (cut): a short line (40 characters or fewer, not on a tilted note) wider than the copy steps its type down until it fits, never under 45% (the WALKABOUT CREEK HOTEL sign). Still flips with font timing: when fonts settle the list reads at 10.5px and needs no copy.
- American Graffiti (cut): a column set by a flex width wider than the copy shrinks with it (the 692px list column). The carhop slip beside the speaker quote stacks: two columns of several lines each, with no price in the row, is a column row, not a dish row (the bay number 62 is not a price); dividers cleared only on rows stacked by that rule.
- Caddyshack and Happy Gilmore (squeezed): when a dish would wrap past three lines, fixed table columns (Hole, Yds, Par) shrink to their widest cell, header included, the same on every row so the scorecard stays lined up; long words in those cells hyphenate ("cheese-burger"). Four short lines pass when the dish cell is 5.5 type sizes wide or more. Yds kept (Easter egg).
- Rush Hour and Men in Black 3 (cut, dim sum order sheet): when a copy would fail, a dish cell with its note in the next cell gets the note tucked under the dish in the same cell, on every row (as the scorecard does), then the fixed columns shrink as above. Header reads DISH over FROM THE KITCHEN.
- Starship Troopers (overlap): a short line clipped by a squeezed flex row keeps its full width when its letters run over a neighbour's (FedNet masthead), and the row stacks if it then runs over.
- Beetlejuice (overlap, timing): letters of one heading set one by one (TO BEGIN) may touch; single-letter pieces under one short parent are not an overlap.
- Practical Magic (thin): no fix needed. The only full-width block is the fridge note (no dish or price), and it already has its own phone view at about 23px.
- Found on the way, A Bronx Tale (faint, flips with timing): when a copy would be refused for three or more washed-out lines, a part whose text sat on a band laid under it takes that band's colour (Chez Bippy's sign on its green board).
- Miller's Crossing page one now gets a copy too (dark paper, matches the card).
- Result (full sweep of all 1,000 at 390x844, main then branch run one after the other): main 481 films with list swipes, branch 493; no film lost its list swipe. Refused on the branch: Practical Magic only (and Beetlejuice in that sweep, fixed after). Every copy that changed on a film that already worked was diffed by markup and eyeballed: card fit noise, the paper margin above, or none; the regressions found on the way (A Bug's Life sticky note and cue bar, Anchorman's C1 row, Captain Marvel's stamp) were fixed by tightening the rules and rechecked identical to main.
- Debug tools used (not committed): a copy of check-phone-lists that records which line trips each check and screenshots refused and accepted copies.
- Checks (final code): all node tests pass; ripple 0 gaps; build-data stamped; check-view-cuts on all 493 list films, 0; check-phone-panels on all 493, Shaun of the Dead and Red Dog flagged "opens on a view with no dish", both flip run to run and Red Dog flags the same on main (pre-existing, not from this branch); check-fullsize on the 12 plus a random 40, only Good Will Hunting's "L STREET TAVERN" sign, the same on main (pre-existing, desktop view this branch does not touch); check-phone-lists on the 12: all list swipes but Practical Magic (by design) and Crocodile Dundee when fonts settle first (needs none then).
- Open, pre-existing (flag for Josh): Red Dog sometimes opens its phone menu on the pub sign panel with no dish; Good Will Hunting's pub sign never reads whole at 12px in the desktop full size view.
- Next: deploy on Josh's go.
- 27 Nov, 12:09pm: deployed on Josh's go. main fast-forwarded 70994feb to 9ebcb4cf; Publish site run 45926435817 passed first try; live sw.js VERSION mns-fa56c9d6 and app.js?v=795c7ac9 checked.

## 27 Nov, 1:30pm onwards: the two open faults (branch fix/open-faults off main d808cfdb, NOT deployed, held for Josh's go)

Josh: fix the two open faults from the 12 fallbacks entry, one at a time. Same rules. Code: app.js (cardLen, pvMask, cardFaces, cardSmallPx) and two check scripts. No card-ops, so no edition-sync needed.
- Red Dog (phone opened on the pub sign half, run to run): a real bug, and Shaun of the Dead had it too. pvMask's edge mask (pv-off classes, the pub sign moved over the food panel) changed the card's markup, and cardLen was in every views cache key, so each call after a page was shown missed the cache and measured the card with that page's mask on. With the sign moved over the food panel the list copy was refused, the next call accepted it, so the views flipped call to call and the transform was set from the other set (the pub sign half). Fix: cardLen leaves the mask's own length out (pvRawLen minus card._pvmD, set by pvMask); pvMaskLift takes the mask off exactly (no empty class or style left); cardFaces and cardSmallPx measure with the mask lifted (pvUnmasked) and put it back. Red Dog and Shaun now open on the Specials every time; on the card as drawn their food panel reads at 10.5px or more, so neither needs a list copy (Shaun lost its list swipe, by design of the rule).
- Good Will Hunting (L STREET TAVERN never whole at 12px in the desktop full size view): no menu fault. The sign reads whole at about 89px on "Whole menu, close up". check-fullsize measured the text box, and Saira Extra Condensed's ascent pokes 7px past the top of a line-height:1 box at the card's top edge. The check now cuts a line's box to its own element top to bottom, and starts from the first page (it opened on Right side and never checked Left side).
- check-phone-lists' patch line for pvReadViews now matches main and this branch.
- Checks (final code): all node tests pass; ripple 0 gaps; build-data stamped; check-phone-panels on all 1,000: only The Untouchables' tie (as on main); check-view-cuts on all 1,000: Goodfellas and Ratatouille (as on main; The Addams Family gone); check-phone-lists on all 1,000, main then branch: main 492 films with list swipes, branch 491, the one being Shaun above, no film gained or lost otherwise (Elf's 5 or 7 views flips with timing on main too); desktop at 1280 on a random 40 plus 4 against main: identical bar float noise and Eurovision's first-load panels (flips with timing on main too).
- check-fullsize on all 1,000 (first full run): 5 flags, the same on main with the old and new check, not touched: "Showtime cue" heading at 11.6px on Elf, Die Hard with a Vengeance, C.H.U.D. and A Goofy Movie; Screwed's "Screwed" never whole.
- Open, pre-existing (flag for Josh): those 5 full size flags; Eurovision sometimes opens whole on desktop when reached first after another film (main too).
- Next: deploy on Josh's go.
- 27 Nov, 2:57pm: deployed on Josh's go. main fast-forwarded d808cfdb to d6f14378; Publish site run 45942853077 passed first try; live sw.js VERSION mns-7ded8b13 and app.js?v=62c1bf1b checked.

## 27 Nov, 3pm onwards: the 5 full size flags (branch fix/fullsize-5 off main a3ec8d85, NOT deployed, held for Josh's go)

Josh: fix the 5 check-fullsize flags from the open faults run. Same rules. Code: app.js (openMenuZoom, fitLines0), menu-formats/takeaway.js; preview stamps. No card-ops, so no edition-sync needed.
- Elf, Die Hard with a Vengeance, C.H.U.D., A Goofy Movie (cue strip label "Showtime cue" 13px, 11.6px at the opening zoom of 0.893): tried the label at 14px first, but it wrapped the strip to two lines on The Pope of Greenwich Village and The Freshman and grew 12 printed pages by 1px, so it was taken out. Instead a desktop card shown whole whose smallest line reads under 12px at the opening zoom gets two full size pages, "Whole menu" (opens at the same zoom as before; marked cover when the old opening was fit to the screen) and "Whole menu, close up". Print untouched.
- Screwed (takeaway cover title ran off the card's right edge): a real fault, but only when the film's logo does not load (the typed title is the logo's fallback; the live cover and the menu preview show the logo, previews re-rendered byte-identical). The title's size was guessed from its letter count and Syne 800 runs wider than the guess. The title is now [data-fitw] and fitLines0 steps it down (never under 65%) until its longest word fits its box. Of the 20 takeaway films only the 6 that spilled change, by 3 to 15%: Screwed 47 to 40px, The Avengers, Quantumania, Turning Red, Elemental, Everything Everywhere All at Once.
- Checks: all node tests pass; ripple 0 gaps after render-previews --stale (20 takeaway films, stamps only); on the 20 takeaway films check-phone-panels 0, check-view-cuts 0, check-print-text pass, check-menu-fit 0, check-phone-fit pass; cue strips on all 76 hand-built cards with one identical to main (strip.cjs debug probe, not committed).
- check-fullsize on all 1,000: 0 films (was 5).
- Next: deploy on Josh's go.
- 27 Nov, 5:40pm: deployed on Josh's go. main fast-forwarded a3ec8d85 to be3ccf24; Publish site run 45959712432 passed first try; live sw.js VERSION mns-02db7257 and app.js?v=f5717d4e checked.

## 28 Nov, 4:20am onwards: the leftover phone faults (branch fix/phone-3 off main f107b84d, NOT deployed, held for Josh's go)

Josh: deploy fix/fullsize-5 on his go, then the leftover phone faults (The Untouchables, Goodfellas, Ratatouille). fix/fullsize-5 was already live (27 Nov 5:40pm entry), so nothing to deploy. Code: app.js only (pvReadViews, pvFirstDish). No card-ops, so no edition-sync needed.
- One root cause for all three: a card with no sheet size (no style width on the page, no data-w on the card) turned screen positions into card positions with its on-screen width (pvFirstDish: eb.width) or the view's width (pvReadViews: v.w). The on-screen width changes with whichever view is showing, so close-ups landed in the wrong place and the opening view depended on what was on screen. Both now fall back to the element's own offsetWidth (layout width, not touched by the transform).
  - The Untouchables: its Bill of Fare close-up landed on the empty top of the House Notices page, and pvFirstDish's tie came from the same sums. Now opens on the Bill of Fare every time (3 of 3 runs); the Bill of Fare reads as a list swipe.
  - Goodfellas: one clean view of the whole notepad (main showed a blown-up empty strip as view 2). Ratatouille: whole menu, then real column views (main's view 2 was mostly blank).
- New rule (Ratatouille, then site-wide): on a page with list swipes, a close-up goes when every line of it (dishes, cue, quote, all) shows in a list swipe's window. First version counted dishes only and dropped Elf's Bake Case and the Lion King's cue; second counted the whole list copy, not the swipe windows. Both caught on screenshots and fixed before any push. 67 films drop a repeated view (The Hobbit, Arrival, Crouching Tiger, Elf 5 to 3, Lion King 5 to 3 and so on).
- A cropped menu card (.fx-panel views) keeps its whole view before its reading views, so The Untouchables' Bill of Fare heading, Treasury stamp and footer still show (whole Bill of Fare one swipe back from the list). Only 11 films use cropped panels; only The Untouchables changes from this.
- Desktop: same views; Home Alone, Pulp Fiction, Kung Fu Panda, Friday and Chef open on their first food page (pvFirstDish now measures right), the rest 1 to 2px.
- Checks (final code bar the last cropped-panel line, which was rechecked on all 11 cropped films): all node tests pass; ripple 0 gaps; build-data stamped; check-phone-panels on all 1,000: 0 (main: The Untouchables); check-view-cuts on all 1,000: 0 (main: Goodfellas, Ratatouille); check-phone-lists main 491 films with list swipes, branch 495 (gained The Untouchables, Big Night, When Harry Met Sally, Ratatouille), none lost; check-fullsize on all 1,000: 0. Phone view dump of all 1,000 main, main again and branch: 94 films change beyond the 29 that flip on main itself; a visible-text pass on every changed film (text from the card that is never fully on screen in any view) found no line hidden on the branch that main shows, after the fixes above.
- Debug tools used (not committed): view dump, visible-text pass and contact sheet scripts in the session box.
- Open, pre-existing (flag for Josh): A Bug's Life sometimes leaves its showtime cue and Princess Dot note off every phone view (main the same). Ratatouille keeps one header close-up that repeats the soup (its header lines are not in a list swipe, so the strict rule keeps it).
- Next: deploy on Josh's go.
- 28 Nov, 8:16am: deployed on Josh's go. main fast-forwarded f107b84d to 88d351c6; Publish site run 46075380313 passed first try; expected live sw.js VERSION mns-8a4f6044 and app.js?v=8f1fd535 (live check not run: the web fetch needed Josh's approval, unanswered).

## 28 Nov, 8:42am onwards: A Bug's Life's missing cue and note on phone (branch fix/bugs-life-cue off main 1f25b80f, NOT deployed, held for Josh's go)

Josh: confirm the live build, then A Bug's Life's missing cue and note on phone. Live check done: reeldinner.com serves sw.js mns-8a4f6044 and app.js?v=8f1fd535. Code: app.js only (pvReadViews). No card-ops, so no edition-sync needed.
- Cause: the kiosk's second panel has no overview (review 39: only the first page or panel stays whole). Its dishes run full width, so it should read as a list swipe, and that copy carries the showtime cue, Princess Dot's sticky note and the Circus Tent tag. But the region cut is touchy (a 17px layout difference from font and fit timing, or the film shown before), and sometimes it cut the panel into four small close-ups instead. Those close-ups carry no cue or note, so they were in no view.
- Fix (lvAlt in pvReadViews): on a later page with no overview, when blocks with no dish would be left out and the page's dishes run three quarters of its width or more, the page's list swipe is also built. It replaces the close-ups only when it shows more of the left-out text than the page's final views do (after main's whole-panel rule, Hot Fuzz) AND it carries at least half of it. The unused copy is removed. A Bug's Life: list swipe 4 of 4 runs, direct load and after another film (before, about half).
- Two tighter rounds before the push, both caught by a 1,000-film before/after dump: v1 (any left-out block) took Ghostbusters: Afterlife, Klaus, The Parent Trap, Twisters and others off main's whole-panel view and hid their cues; v2 compared against close-ups only. Final rule gives the result below.
- Result (phone 390x844, all 1,000, main vs branch): list swipes 495 to 504 (gained Avatar: The Way of Water, Dick Tracy, Good Burger, Happy Feet, Harlem Nights, Jurassic World Rebirth, Planes Trains and Automobiles, Sinners, The Nightmare Before Christmas; none lost; A Bug's Life lists on main in that run order, timing noise). Lines in no view across all 1,000 (rough debug count): 4,266 to 4,232. Six of the nine only gain lines (cues, notes, house lines). Nightmare Before Christmas, Avatar 2 and Good Burger now show their showtime cue but no longer catch the kiosk footer strip's "Spotted" line by chance.
- Checks on final code: node tests pass; ripple 0 gaps; build-data stamped (app.js?v=f43cc779, sw mns-5337ae8e); check-phone-panels 0; check-view-cuts 0; check-fullsize 0 of 1,000; check-phone-lists as above.
- Open, pre-existing (flag for Josh): the kiosk footer strip ("Dinner at / Forecast / Spotted", "Kitchen shuts" and so on) spans both panels and sits in no phone view on most of the 30 kiosk films (A Bug's Life, Finding Nemo's Bruce line, The Sandlot, Nightmare Before Christmas), on main too. Fix idea: give the strip a view of its own, or carry it into the second panel's list copy. Ratatouille's repeated header close-up is still open.
- Debug tools used (not committed): view dump, visible-text pass and contact sheet scripts in the session box.
- Next: deploy on Josh's go.
- 28 Nov, 10:55am: deployed on Josh's go. main fast-forwarded 1f25b80f to 4b86572f; Publish site run 46090481171 passed first try; live check done: sw.js mns-5337ae8e and app.js?v=f43cc779 on reeldinner.com.

## 28 Nov, 12:30pm onwards: the kiosk footer strip on phone (branch fix/kiosk-strip off main b8e884dd, NOT deployed, held for Josh's go)

Josh: the kiosk footer strip (Dinner at / Forecast / Spotted) on phone, all 30 kiosk films. Same rules. Code: app.js only (new pvStripView, called from cardFaces after pvReadViews); build stamps app.js?v=7939962d, sw mns-0aa64582. No card-ops and no layout file change, so no edition-sync and no preview re-render.
- Cause: the strip runs the full width of the page under both panels, so pvPanels' panels and the list copies never hold it whole. On main the first four cells read at 11px on panel 1 at best, and the last three (Dinner at or Kitchen shuts, Forecast or Conditions, Spotted) were in no view on all 30 (The Sandlot and Thor: none of the strip in any view).
- Fix (phone only): a band across the foot of a wide page (absolute, flex row, 95% of the page wide or more, 16% of its height or less, four cells or more) whose cells are not all in a view at 10.5px or more gets one swipe of its own at the end: a .pv-list copy of the band in its own paper, type and colours, the head cell on its own row, short cells two to a row, long ones (Forecast, Spotted) full width, at a width where its smallest line draws at about 12px. Last view, so the menu still opens on the food (pvFirstDish). Desktop never builds it; print and Save PDF strip .pv-list as before. The Italian Job and The Silence of the Lambs left out (PV_LIST_OFF).
- Result (390x844, all 1,000, main vs branch): exactly the 30 kiosk films gain a "strip" view, no other film; every strip cell on all 30 now shows whole at 12 to 14px (debug probe, every cell checked). Other view differences (Cloudy with a Chance of Meatballs, Attack of the Clones, The Mummy Returns, Say Anything's list numbering) flip the same way on main run to run. Eyeballed 9 films (A Bug's Life, Nemo, Sandlot, Young Einstein, Lethal Weapon 2, Storm Boy, Thor, Lost Boys, Jaws 2): each reads as a small report card in the film's strip colours.
- Checks: node tests pass; ripple 0 gaps; build-data stamped; check-phone-panels 0; check-view-cuts 0; check-fullsize 0 of 1,000.
- Found on the way, not touched (flag for Josh): Thor: Love and Thunder's strip prints "Temp 9 C" (data/film-flavour.json strip; should be 9°C). A data fix re-renders its menu preview.
- Still open: Ratatouille's repeated header close-up; Eurovision sometimes opens whole on desktop.
- Debug tools used (not committed): strip probe, view scan and screenshot scripts in the session box.
- Next: deploy on Josh's go.
- 28 Nov, 1:46pm: deployed on Josh's go. main fast-forwarded b8e884dd to a7bd6782; Publish site run 46104411996 passed first try; expected live sw.js VERSION mns-0aa64582 and app.js?v=7939962d (live check not run: the web fetch needed Josh's approval, unanswered).
- 28 Nov, 1:50pm: live check done. reeldinner.com serves sw mns-0aa64582 and app.js?v=7939962d.

## 28 Nov, 1:50pm onwards: Thor's strip temperature (branch fix/thor-temp off main 22c0fcf6, NOT deployed, held for Josh's go)

- "9 C" in Thor: Love and Thunder's strip is now "9°C" (data/film-flavour.json).
- Ripple: with the degree sign in place, libUS (review 47) read Thor as an American card (no country set) and printed 48°F. New Asgard is in Norway ("off the fjord"), so Josh's rule (wording fits where the film is set) wants Celsius: Thor's flavour now has "country": "NO". That turns off usCard for this film only. Knock-on: tests/spelling.test.cjs then caught "shrimp" in the fish soup note, now "prawns" (data/films.json and data/dish-notes.json). Prices still print in $ (no currency set), same as before. No other card line changed (card-print diff is the soup note only).
- Order that works: build-data, render-previews --stale, build-data again (the film page reads card-print.json, which render-previews writes).
- Build stamps: sw mns-987c359d, app.js?v=7939962d (app.js untouched).
- Checks: node tests pass; ripple 0 gaps; check-phone-panels 0 (all 1,000); check-view-cuts 0 and check-fullsize 0 on Thor (the only film changed); Thor preview re-rendered and eyeballed (strip reads 9°C).
- Next: deploy on Josh's go.
- Still open: Ratatouille's repeated header close-up; Eurovision sometimes opens whole on desktop.
- 28 Nov, 2:10pm: deployed on Josh's go. main fast-forwarded 22c0fcf6 to 46641eb2; Publish site run 46106155855 passed; live check done: sw mns-987c359d, Thor's film page prints prawns.

## 28 Nov, 2:15pm onwards: Ratatouille's repeated close-up (branch fix/ratatouille-closeup off main 5665dc15, NOT deployed, held for Josh's go)

- Cause: the close-up after the whole menu held Gusteau's heading (Restaurant · Paris, Gusteau's, Cook with heart) plus the soup. The heading lines are in no list swipe, so the 27 Nov rule kept the close-up and the soup read twice. On the whole-menu view the two small heading lines draw at about 8 to 9px, so dropping the close-up would lose them.
- Fix (app.js, pvReadViews drop pass, phone only): when the only lines of a close-up that no list swipe shows are a heading block of three lines or more above everything a swipe does show, and the page reads in two list swipes or more, the close-up stops just under the heading. The trim is applied last (q._trim), after every other pass. Ratatouille now: whole menu, Gusteau's heading, starters and dessert, mains and drink.
- Ripple (all 1,000 at 390x844, main vs branch, the 13 that differed rescanned twice a side): only Ratatouille changes. Tried and backed out: a looser rule also trimmed True Lies to a lone "Menu" (no view) and re-laid Turner & Hooch's single list into broken price views, hence the three-line and two-swipe limits. Say Anything would trim cleanly but is left as is under the narrow rule.
- Build stamps: sw mns-b2ce8580, app.js?v=9d02cd80. No data change, no preview re-render.
- Checks: node tests pass; ripple 0 gaps; check-view-cuts, check-fullsize and check-phone-panels 0 on Ratatouille; eyeballed all four Ratatouille phone views.
- Still open: Eurovision sometimes opens whole on desktop.
- Next: deploy on Josh's go.
- 28 Nov, 3:30pm: deployed on Josh's go. main fast-forwarded 5665dc15 to 1a5a173d; Publish site run 46111169163 passed; live check done: sw mns-b2ce8580, app.js?v=9d02cd80.

## 28 Nov, 3:25pm onwards: Eurovision opening whole on desktop (branch fix/eurovision-desk off main 5113b2cb, NOT deployed, held for Josh's go)

- Josh picked the narrow rule (fix the cause, sweep all 1,000).
- Cause: the pub page's photo ends at about 588px and the text column starts at about 608px. pvPanels pads text by 8px and rounds to 4px steps, so the 20px gap came out at 4 to 8px, right on the 8px gutter line. Some loads found a gutter (cut at 556, 598 or 610 depending on how far the page had drawn), most found none, and pvPanels keeps its first answer, so the column showed the whole card with notes at about 9px. Fresh contexts at 1280: main opened in halves 1 time in 10.
- Fix (app.js, pvPanels, desktop only): a photo with 16px or more of clear page between its edge and the nearest text beside it is a gutter, cut in the middle of the gap, unless a line of text runs across the photo's edge or the cut. Phone untouched by design (pvDesk is off on a phone).
- Tried and backed out: also keying pvPanels on pvFontGen (measure again once fonts settle). Not needed for Eurovision (20 of 20 without it) and it moved the cut by 2px on about 14 films.
- Result: Eurovision opens in two halves on the dishes, 18 of 18 then 20 of 20 loads (via Home Alone and direct). Cut at 598 on a fresh load.
- Ripple (all 1,000 at 1280x800, main vs branch, the 31 that differed rescanned twice a side): changed on purpose by the rule, Brewster's Millions (main: 6 views, the Bill of Fare read view cut Spike's Chilli Dogs at the foot; branch: four clean halves, eyeballed) and Screwed (page 1 cut moves from 900 to 461, so the photo goes with the right half, everything still reads, eyeballed). Everything else differs by 2px cut flips that main shows on its own run to run.
- Build stamps: sw mns-35da8b4f, app.js?v=6be29d08. No data change.
- Checks: node tests pass; ripple 0 gaps; check-view-cuts, check-phone-panels and check-fullsize 0 on Eurovision, Brewster's Millions and Screwed, main and branch.
- Open, pre-existing (flag for Josh): Eurovision's last drink note ("...a toast to Husavik.") runs into "FROM THE KITCHEN" on the chalkboard, the same on main.
- Push: the first push request was refused; on retry Josh approved access and fix/eurovision-desk (0632faf7) was pushed.
- Next: deploy on Josh's go.
- 28 Nov, 4:20pm: deployed on Josh's go. main fast-forwarded 5113b2cb to 0632faf7; Publish site run 46115899915 failed once on GitHub's side (deploy step found no artifact), passed on re-run; live check done: sw mns-35da8b4f on reeldinner.com.
- Still open: Eurovision's last drink note overlaps "FROM THE KITCHEN" (pre-existing).

## 28 Nov, 4:25pm onwards: Eurovision's drink note and Kingsman's Showtime line (branch fix/eurovision-drink off main 18b599ec, NOT deployed, held for Josh's go)

- Eurovision (Josh: fix the overlap): on a fresh load the last drink note ("...a toast to Husavik.") ran into "From the kitchen". Cause: menu-formats/pub.js adds its Google Fonts sheet but set no .ready, so the app's await ran before the sheet's @font-face rules existed (document.fonts.ready and fonts.check say yes for a face that is not declared yet) and the board measured the fallback face: list 551px in a 518px box. A repeat visit (sheet cached) drew it right. Tried and backed out first: an app-side practice draw and fonts.load in app.js (no effect, the faces were not declared yet).
- Fix (pub.js only): PUB_READY resolves when the sheet has loaded and every face (900, 800, 700, 500, italic 500, italic 800) has loaded, 4 second cap, set as MENU_FORMATS.pub.ready, the pattern diner, home, prom and others already use. Every pub film's first load now matches its settled draw (Eurovision 33px over to 12, the normal spacing). Good Will Hunting's first load now prints its house starter and drink (Hot salted pretzels, Irish whiskey with a lager back), as a repeat visit already did; its film page follows.
- Kingsman (Josh: fix it on this branch): drawn with the real fonts its menu needs the cue's room, so pub dropped the Showtime line and the app's cue strip took the chalk ink (the card's most used colour) and read white on the cream wall, over the fine print (check-print-text failed on main). Fix (pub.js): a cue the board gives up prints in the foot band, its own line above the fine print, same dark ink, "SHOWTIME:" in caps; cueStrip then finds it and adds nothing. Card back to 1527px.
- Ripple: pub only (10 films). Previews re-rendered for all 10; only Kingsman's and Good Will Hunting's (house lines) show a real change, the rest are re-encode noise. Desktop views at 1280: 10 of 10 same as main. check-phone-lists twice: same as main.
- Build stamps: sw mns-3ccca2fc, app.js?v=6be29d08 (app.js unchanged), pub "pub":"0884c251".
- Checks: node tests pass; ripple 0 gaps; check-view-cuts, check-phone-panels, check-fullsize, check-menu-fit 0 on the 10, main and branch; check-print-text PASS on the 10 (main fails on Kingsman).
- Open: kiosk.js also fits by measuring and sets no .ready (30 kiosk films); not looked at.
- Next: deploy on Josh's go.
- 29 Nov, 5am: deployed on Josh's go. main fast-forwarded 18b599ec to 744a2baf; Publish site run 46178565837 failed twice on GitHub's side (deploy step found no artifact, a re-run reuses the run), a fresh run 46178837078 passed; live check done: sw mns-3ccca2fc on reeldinner.com.
- Still open: kiosk fresh-load font gap (unchecked).

## 29 Nov, 5:10am onwards: kiosk first-visit fonts (branch fix/kiosk-fonts off main 0dc9f618, NOT deployed, held for Josh's go)

- Josh: check kiosk for the pub font gap. Scan (fresh context, first draw vs a re-draw once fonts settle, 30 kiosk films): 13 differed on main (type sizes; The Lost Boys printed different notes). Same cause as pub: kiosk.js adds its font sheet with no .ready.
- Fix (kiosk.js only): KIOSK_READY, the sheet plus every face (900 to 400, italic 500 and 800), 4 second cap, set as MENU_FORMATS.kiosk.ready. Scan after: 30 of 30 identical.
- Look change (flag for Josh): the real-font draw, which repeat visitors already get, sets smaller type on several boards than the first-visit (fallback) draw and the old previews did; The Lost Boys and The Karate Kid most, The Lost Boys leaves board space empty. 12 kiosk previews re-rendered, all changed in the board only.
- Also: Kingsman's film page now carries its preview's real height (764; the last deploy left 791).
- Build stamps: sw mns-65964f98, "kiosk":"07ad2c26". app.js unchanged.
- Checks: node tests pass; ripple 0 gaps; check-view-cuts, check-phone-panels, check-fullsize, check-menu-fit 0 and check-print-text PASS on the 30, main and branch.
- Josh's call: keep review 32 (whole notes before bigger type) and review 16 (24px PDF spare); the smaller type is those rules with real fonts.
- 29 Nov: deployed on Josh's go. main fast-forwarded 0dc9f618 to 9eabc4ea; Publish site run 46224372297 passed first try; live check done: sw mns-65964f98 on reeldinner.com.
- Still open: nothing from today.

## 30 Nov: Instagram link (branch feat/insta-link off main 573b2523, NOT deployed, held for Josh's go)

- Josh: add the Instagram link; account @reeldinner (https://www.instagram.com/reeldinner/).
- index.html: "@reeldinner" with a plain line camera glyph (currentColor) at the end of the Privacy / Help / film menus row. Desktop one line; on phones (640px and under) it drops to its own centred line with no stray dot.
- scripts/build-seo.cjs: "Instagram @reeldinner" in every film page footer (all 1,000 plus the index pages rebuilt).
- Build stamp: sw mns-f112b427 (rebased onto main 11083f68, the monthly where-to-watch refresh).
- Checks: node tests pass; ripple 0 gaps; check-pages 0. Footer eyeballed on phone and desktop. No menu or card change.
- Deployed on Josh's go (3 Dec). main had moved to 11083f68 (movie-night-bot's monthly where-to-watch refresh), so the change was rebased onto it and pushed as feat/insta-link-2 (9bdaeb9d); a force push to feat/insta-link was refused, so that old branch still holds the pre-rebase copy (76e8b1a1) and can be deleted. Publish site run 46988354568 failed on GitHub's side (no artifact); fresh run 46988608543 passed. Live check done: sw mns-f112b427 on reeldinner.com.

## 3 Dec: @reeldinner on saved menus (branch feat/insta-print off main c462fda8, NOT deployed, held for Josh's go)

- Josh: put @reeldinner on the printed menus so shared photos point back. He chose "outside the menu": no layout touched, so no fit or ripple risk across the 1,000.
- app.js only: "@reeldinner · reeldinner.com" (TAG_TEXT). Save PDF prints it at 6.5pt in the paper margin under every page (menu, both faces, prep sheet) when the gap is 3mm or more (always 5mm or more on A4), ink darker or lighter than that page's own margin colour (tagInk). Save image (and the phone Save to Photos overlay) gets a slim strip along the bottom in the image's own bottom paper colour (tagCanvas). Story card adds "@reeldinner" under the site line.
- Not touched: every layout, review 32 (whole notes before bigger type), review 16 (24px PDF spare), lighter print (the tag is vector text, so ink lift never fades it).
- Build stamp: sw mns-69d6f942.
- Checks: node tests pass; ripple 0 gaps. Browser run (desktop): Home Alone (shared landscape), The Big Lebowski (hand-built), Hall Pass (two pages, dark paper) saved as PDF and image, story card drawn; tag in place on all, no page errors.
- Also: old branch feat/insta-link (76e8b1a1) still on GitHub. The session proxy refuses branch deletes, so Josh deletes it in GitHub (Branches page, bin icon).
- Deployed on Josh's go (3 Dec). main fast-forwarded c462fda8 to 03f1eebc; Publish site run 46998069886 passed first try; live check done: sw mns-69d6f942 on reeldinner.com.
- Still open: nothing from today.

## 3 Dec, 4:15pm: Share to story points at Instagram (branch feat/story-share off main 03b5519e, NOT deployed, held for Josh's go)

- Josh chose an Instagram Stories share. A website cannot open Instagram Stories directly (Instagram only allows that from a registered app), so the phone share sheet is the way in: two taps, Share, then Instagram.
- app.js only: showOverlay takes a story flag. The story preview reads "Your story is ready. Tap Share, pick Instagram, then Story. Tag @reeldinner." with a "Share to Instagram" button; status "Story image shared."; the fallback line says to save to Photos and add it in Instagram. Menu saves keep "Save to Photos". Desktop still downloads the story image.
- Later, with the iPhone app: a true one-tap Stories share needs a Facebook App ID and the native bridge.
- Build stamp: sw mns-23eb83f8.
- Checks: node tests pass; ripple 0 gaps. Phone-sized browser run (iPhone 13): story preview shows the new words and button, Share hands over the story file, the menu image preview still says Save to Photos, no page errors.
- Deployed on Josh's go (3 Dec). main fast-forwarded 03b5519e to ab941ad3; Publish site run 47056576446 passed first try; live check done: sw mns-23eb83f8 on reeldinner.com.
- Still open: nothing from today. Old branch feat/insta-link (76e8b1a1) still to delete in GitHub.

## 3 Dec, evening: Share as a post, a 4:5 Instagram feed card (branch feat/feed-post off main f1643e0a, NOT deployed, held for Josh's go)

- Josh chose a feed post image next to the story card, for Box Office Bites posts.
- index.html: "Share as a post" button after "Share to story" in the more menu.
- app.js: feedCanvas, 1080x1350 in the story card's cinema look (Box Office Bites header, bulbs, poster left, title, year and venue right, one dish a course two by two, an odd last course centred, "Spin yours at" site · @reeldinner along the bottom). Long titles wrap to four lines before shrinking (Narnia fits whole). Phone preview reads "Your post is ready. Tap Share, pick Instagram, then Post. Tag @reeldinner." via showOverlay(...,"post"); desktop downloads <film>-post.jpg.
- Build stamp: sw mns-66483de9.
- Checks: node tests pass; ripple 0 gaps. Drawn for The Big Lebowski, Home Alone (three courses), Narnia (longest title), Jaws; phone-sized run: post preview words, Share hands over the file, menu save still says Save to Photos, no page errors.
- Deployed on Josh's go (3 Dec). main fast-forwarded f1643e0a to 63865c8b; Publish site run 47073236091 passed first try; live check done: sw mns-66483de9 on reeldinner.com.
- Still open: nothing from today. Old branch feat/insta-link (76e8b1a1) still to delete in GitHub.

## 3 Dec, night: quiz score card (branch feat/quiz-card off main 1ac7ae43, NOT deployed, held for Josh's go)

- Josh chose a quiz score card as the next build (over a Match night result card, still an idea for later).
- One card, 1080x1350 (4:5), so it works as a feed post, a story and in a text. Same cinema red and gold as the post card: "Reel Dinner Quiz night" header, a brass marquee board with bulbs, "<NAME> GOT" when the phone has a name, the score big, the ticket stub row (gold right, dark red wrong, notched like the on-screen stubs), a verdict line, then "Play at reeldinner.com · @reeldinner".
- No posters or film names on the card on purpose: the daily is the same 10 for everyone, so the card never gives away today's films.
- Three versions: Daily (or Kids' daily) No. X with the streak when over 1, "Think you can beat it?"; a challenge you set ("Think you can beat me?", time on the clock); answering a mate's challenge ("I beat Sam." / "Sam wins this one." / "Dead heat.", score v score).
- Card verdicts carry no "you" (Projectionist level, Proper film buff, Solid night at the movies, Due for a rewatch, Popcorn first, study later) since someone else reads it. The on-screen lines are unchanged.
- quiz.js: scoreCanvas, cardInfo, shareCard, cardLine; "Score card" button on Daily and Challenge results and on the hub once today's daily is done. Pass the phone untouched.
- app.js: showOverlay(...,"quiz",{text}) hands off to quizOverlay: "Your score card is ready. Tap Share, then send it to a mate or pick Instagram. Tag @reeldinner." The share carries the text with the link (daily link, or the challenge link so a mate can tap straight in); the app wrapper passes it too. Desktop downloads reel-dinner-daily-<no>.jpg / reel-dinner-quiz-challenge.jpg. GoatCounter event quiz/share-card.
- Build stamp: sw mns-01b4c7a9.
- Checks: node tests pass; ripple 0 gaps; check-quiz pass. Browser run: phone played the daily, a challenge, and a second phone answered the challenge link; all three cards drawn and shared with the right text; desktop download; no page errors.
- Deployed on Josh's go (3 Dec). main fast-forwarded 1ac7ae43 to 27207956; Publish site run 47081472109 passed first try; live check done: sw mns-01b4c7a9 on reeldinner.com.
- Still open: nothing from today. Old branch feat/insta-link (76e8b1a1) still to delete in GitHub.
- To check on Josh's iPhone after deploy: that Instagram still shows in the share sheet when the link text rides along with the image (if not, the fix is to drop the text for that tap).

## 3 Dec, late: Match night card (branch feat/match-card off main 4d1f63a7, NOT deployed, held for Josh's go)

- Josh chose the Match night result card next.
- "Share our match" button on the marquee reveal and on the Tonight's feature screen after it. Only on nights with two people (Pass the phone, Room code, Dinner Duel), never Just me.
- match.js: matchCanvas and shareMatch. 1080x1350, same cinema red and gold as the post and quiz cards: "Reel Dinner Match night", the deck (Date night deck, Family deck, Dinner Duel or Final Cut) and how many films were swiped, bulbs, the poster in a brass frame on the left, "It's a match" (or "The wheel picked" after a no-match spin), title, year, "Dinner at" the venue on the right; under it "We both kept it." ("Sam and I both kept it." in a Duel, "Final Cut: the last film standing.", "No match, so the wheel settled it."), then On the menu: two dishes and the house drink from the Match teaser (three dishes when there is no drink, Vegetarian and No alcohol respected), "Swipe yours at reeldinner.com · @reeldinner". No poster: the title drawn in its place.
- The share text links straight to that film's menu page (reeldinner.com/menu/<slug>-<year>/; all 1,000 checked to exist). Desktop downloads <film>-<year>-match.jpg. GoatCounter event match/share-card.
- app.js: the quiz preview became cardOverlay (showOverlay(...,"card",{words})), so both cards share one share-sheet path; the quiz passes its own words, so it reads exactly as before.
- Build stamp: sw mns-ddf369d1.
- Checks: node tests pass; ripple 0 gaps; check-quiz pass; check-final-cut pass. Browser run: Pass the phone nights on phone (Date night landed The Graduate, Family landed Home Alone 2) and desktop (Horror), card drawn, shared with the right text, desktop download; quiz score card rerun; no page errors.
- Deployed on Josh's go (4 Dec). main fast-forwarded 4d1f63a7 to a08b6890; Publish site run 47182029694 passed first try; live check done: sw mns-ddf369d1 on reeldinner.com.
- Still open: nothing. Old branch feat/insta-link (76e8b1a1) still to delete in GitHub. Josh to try a score card and a match card share from his iPhone (check Instagram shows in the share sheet with the link text riding along).

## 4 Dec: Pass the phone score card (branch feat/pass-card off main 8f4d1c53, NOT deployed, held for Josh's go)

- Josh chose a Pass the phone winner card next.
- "Score card" button on the Pass the phone final scores, next to Play again.
- quiz.js: cardInfo's Pass the phone branch feeds the same scoreCanvas. Card: "Pass the phone · N rounds", "<NAME> WINS WITH" (or "<A> AND <B> TIE ON"), the top score big, the scoreboard (name and score for every player, best first) where the stubs go, on two lines when it runs long (6 players fit), "Quiz night champion." / "Tied at the top.", "2 to 6 players, one phone", "Who's the film buff in your house?". Share text: who won, the board, and the Quiz night link. scoreCanvas now takes `top` (the line above the score) in place of `name`; the daily and challenge cards still read "<NAME> GOT".
- Build stamp: sw mns-573cfbcb.
- Checks: node tests pass; ripple 0 gaps; check-quiz pass. Browser run on phone: a 3-player 5-round win and a 6-player 3-round tie, cards drawn and shared with the right text; daily and challenge cards rerun; no page errors.
- Deployed on Josh's go (4 Dec). main fast-forwarded 8f4d1c53 to e5c3066b; Publish site run 47186388929 passed first try; live check done: sw mns-573cfbcb on reeldinner.com.
- Still open: nothing. Old branch feat/insta-link (76e8b1a1) still to delete in GitHub. Josh to try the score, match and pass cards' share on his iPhone (Instagram in the share sheet with the link text).

## 4 Dec, morning: Cooked it card (branch feat/cooked-card off main 97c0d48c, NOT deployed, held for Josh's go)

- Josh skipped the iPhone share test for now and chose a Cooked it card as the next build (over a year recap card and a candy bar combo card).
- index.html: "I cooked it" button in More options, after "Share as a post".
- app.js: cookedDishes, cookedCanvas, a hidden image picker (#cookedPick, accept image/*, so the phone offers camera or library). 1080x1350 (4:5), same cinema red and gold as the post card: "Box Office Bites", "We cooked the menu", bulbs, the photo cropped from its centre in a brass frame, the film's poster tilted over the bottom right corner like a ticket, title, year and venue, "On the table" with the dishes ticked in Plan the night (mains first, the card's own names, whole names only, two lines at most; no recipes loaded means one dish a course off tonight's menu), "Cook yours at" site · @reeldinner. The photo takes whatever height the words leave (380 to 640).
- Share goes through cardOverlay: "Your cooked it card is ready. Tap Share, then send it or pick Instagram. Tag @reeldinner." Share text: "We cooked the menu for <Title> (<Year>) from Reel Dinner. Cook yours:" plus the film's menu page link. Desktop downloads <film>-<year>-cooked.jpg. GoatCounter event menu/cooked-card.
- Ripple: cinema only (red and gold); guest and member the same, kids mode fine; Vegetarian and No alcohol come through planDishes; saves nothing, the photo stays in the page (no upload, no storage, so privacy.html unchanged); no email; works in the app wrapper (file picker and REEL.share); stamps rebuilt; no per-film data needed.
- tests/cooked-card.test.cjs added (button placement, 4:5, picker, menu link, card overlay, no upload or storage, no em dashes).
- Build stamp: sw mns-5ae09c6f.
- Checks: node tests pass; ripple 0 gaps; check-quiz pass. Browser run on an iPhone 13 size with a test plate photo: The Big Lebowski, Home Alone, Narnia (two-line title), Pulp Fiction; cards drawn, shared with the right text and file; desktop download; no page errors.
- Deployed on Josh's go (4 Dec). main fast-forwarded 97c0d48c to 953d2c14; Publish site run 47206379135 passed first try; live check done: sw mns-5ae09c6f on reeldinner.com.
- Still open: Josh's iPhone share test (Instagram in the share sheet with the link text; now covers this card too). Old branch feat/insta-link (76e8b1a1) still to delete in GitHub.

## 7 Dec: speed on phones, weekly run (branch auto/2026-12-07-phone-speed off main 9403b831, NOT deployed, held for Josh's go)

- Roadmap item 4 (wip/ROADMAP.md). Measured a first visit on a mid phone (slow 4G: 150ms, 1.6 Mbps; CPU 4x slower; 390x844): front screen at 0.2s, wheel drawn 4.3s, Spin works 6.0s, about 1.6 MB. Download size is the hold-up: app.js is 287 KB zipped and shares the line with about 400 KB of pictures.
- index.html and app.js: the curtain drape (assets/hero/curtain.webp, 83 KB) waits until the app runs (rd-late class on <html>), before any curtain can close. Spin works 0.35s sooner (5.97s to 5.6s), wheel drawn 0.3s sooner. Settled pages are pixel identical on phone and desktop.
- Ripple: cinema only, no colours touched; guest and member, kids mode, diet toggles unaffected; saves nothing; works the same in the app wrapper; stamps rebuilt; no per-film data.
- Build stamp: rebuilt by build-data.
- Checks: node --check, ripple 0 gaps, every test, check-browser all pass.
- Still open: Josh's call on a publish step that shrinks app.js (the next big speed win).

## 22 Dec: fresh audit and update (branch update/22-dec off main a0b632ae, NOT deployed, held for Josh's go)

- Audit of the live site: 37 test files pass, ripple 0 gaps, no page errors or sideways scroll on phone or desktop, live matches main. The gap is traffic, not the build: 51 counted visits from 22 Nov to 22 Dec, 4 accounts, no film requests.
- Bundled the five weekly background builds waiting for a yes: problem reports, install like an app with an offline page, phone speed, accessibility, checks on every push. All cherry-picked onto main.
- Front stage and Menu of the week follow the store calendar (bigSeason in app.js, big days only, from 14 days out): four of the eight front films come off that shelf, kicker reads "Christmas pick".
- The 1,000 film pages had no visitor counting, so Google landings never showed. build-seo.cjs now adds GoatCounter. Counted taps: wheel/spin, menu/open, menu/save, menu/print, menu/lock-in, member-signin (goatEvent was called but never existed). The beta is no longer counted. privacy.html says taps are counted.
- A film link (Google, Instagram, a mate) opens the film with no welcome card on top; the card waits for the first plain visit.
- Home title now says what the site is. Christmas theme page is titled "Christmas movie dinner menus".
- new-films.yml timer removed: it ran around the clock on a finished job.
- tests/season-front.test.cjs added. All 39 test files, ripple, check-browser, check-quiz and check-members pass.

- Deployed on Josh's go (22 Dec): main a0b632ae to 75488ebb.
- Film of the week (22 Dec, branch feat/week-pick): WEEK_PICK in app.js, keyed by the Monday, sets Menu of the week and the first front stage film. Josh picked National Lampoon's Christmas Vacation for 21 to 27 Dec.
- Film of the week (branch feat/week-pick-jan, deployed on Josh's go 26 Dec): Pulp Fiction, 28 Dec to 3 Jan. Josh wants one film set at a time, not a queue.
- Fixed: on a first visit Ghostbusters (the film dressed behind the curtain) could load first and take the front spot as "Your feature". lineup() in cinema.js now skips it while body.staged.

## 26 Dec: Name that film (branch feat/name-that-film off main ba8cc280, on beta only, NOT deployed, held for Josh's go)

- Takes over from Trivia spin. namefilm.js is the whole game; rounds are written by hand in data/name-film-src.txt and checked into data/name-film.json by scripts/build-namefilm.cjs (runs inside build-data).
- One film a night, the same for everyone, turning over at midnight Brisbane from 26 Dec 2026 (DAY0). The order is the order of the lines: only add new rounds at the bottom. 50 rounds, 20 of them kid safe, so it repeats after 50 nights.
- Clues: dish, blurry picture, quote, then cast with four tickets. 100 points, 25 less a clue. Three wrong takes is Fin. and a booby prize dish.
- Pictures are blurred on a canvas (CSS filters draw wrong in Safari).
- Ripple: 1 box office button, strip and Quiz night card. 2 guest and member the same, kids mode deals only kid safe films and tickets. 3 menus open in the normal viewer, so toggles still work. 4 checked in Chrome and Safari's engine, five sizes from 360x640 to 1440x900; not yet on Josh's own phone. 5 saves on the device only (rd-namefilm), privacy.html updated. 6 no email. 7 data is kept offline; the app build has no menu pictures, so that picture steps aside. 8 stamps rebuilt. 9 plain words. 10 not needed for every film, 50 written rounds. 11 GoatCounter counts namefilm/ taps. 12 tests/namefilm.test.cjs.
- Phone run by Claude (26 Dec, Josh asked for it in place of his own test): the whole game on the test site in Safari's engine at 360x640, 375x667, 390x664 and 430x740, plus Chrome at two sizes, with a stand-in keyboard and share sheet. Not a real iPhone.
  - Fixed: tapping a film in the list did nothing in Safari's engine (namefilm.js stopped pointerdown; now mousedown, which still keeps the keyboard up).
  - Fixed: a first-time visitor opening a shared score got the welcome card on top of the game. It now waits for a plain visit after any film, play, quiz, match or invite link (app.js).
  - Both are covered in tests/namefilm.test.cjs.
- Deployed on Josh's go (26 Dec). main fast-forwarded ba8cc280 to 7a7e43a8; Publish site run 51850738960 passed first try; sw mns-e5929655 on reeldinner.com.
- Still open: the keyboard's Done key guesses the top film in the list, so "the" then Done costs a take. Claude suggested counting Done only on a clear match; not built. Next up: Mystery night, from the mock ups.

## 26 Dec: Mystery night rebuilt (branch feat/mystery-night off main 7a7e43a8, on beta only, NOT deployed, held for Josh's go)

- Built from the locked mock ups ("Reel Dinner game mock ups"). mystery.js is the whole game; the old openMystery and its styles are gone from app.js and index.html.
- The 50 Name that film films (Josh's pick over all 1,000). Sealed menus are written by hand in data/mystery-src.txt and checked into data/mystery.json by scripts/build-mystery.cjs (runs inside build-data). The checker reads every menu line, cooking step and ingredient, in every diet version, for the title, the blacked out word and names. In-jokes in recipe steps are swapped only for the sealed copy (! + * lines); the real recipes are untouched.
- Two ways in: Surprise us all (cook is blind) and I'm hosting (host picks). Names on place cards, up to 8, late guests can be added on the night.
- Cook's copy: shopping (scaled to the table, ticks kept, sends as text) and every method under its sealed name.
- Clues: close-up, then wider plus the quote, then the whole scene plus a last line. 3, 2, 1 points; each peek (three at most) takes one off later guesses, never under 1.
- Guest link: ?mystery=XXXX, four letters, never the film's name, carries the host's diet settings. It counts on the order of films in mystery-src.txt: only add at the bottom.
- Name that film: Done on the keyboard now counts only a clear match (whole title, or the only film left in the list).
- Ripple: 1 box office button, cinema red and gold. 2 guest and member the same; kids mode deals 19 kid safe films. 3 vegetarian and no alcohol change menu, shopping, methods and link; films with no fitting main sit out (Clueless and Airplane! vegetarian, Airplane! and Gladiator no alcohol). 4 checked in Safari's engine at four phone sizes, Chrome phone and desktop; not a real iPhone. 5 saves on the device only (rd-mystery, rd-mystery-seen), privacy.html updated. 6 no email. 7 data kept offline; the clue picture needs a connection and says so. 8 stamps rebuilt. 9 plain words. 10 not needed for every film. 11 GoatCounter counts mystery/ taps, never a film. 12 tests/mystery.test.cjs.

## 27 Dec, signature table kits (branch wip/pulp-kit, beta only)

- Pulp Fiction has a hand-built kit: kits/pulp-fiction-1994.js, pictures in assets/kits/pulp-fiction-1994/. Built from the design "Pulp Fiction table kit", page "Relit props". Never build from its "Backup, before" page.
- The kit file loads only when that film's kit is opened. build-data writes window.KIT_VER (a hash of the kit file and its pictures); the pictures carry ?v= so a changed picture reaches phones.
- openKit is one tick list for every film. A signature kit brings pieces, groups, quick list, low ink, tips and invite. Every other film gets door sign, place cards and intermission card, all ticked to start. Their PDF is pixel identical to before (checked on 5 films).
- The bar's page count and the PDF come from the same list (kitPlan). Ticks are kept per film in localStorage mns-kit-ticks; refused storage falls back to the starting ticks with no message.
- Lobby stills: three from TMDB, The Wolf from FILMGRAB (TMDB has none of that scene), bundled as still-wolf.webp. Each real still has the tiny credit. A still that fails swaps to the design's prop close-up and drops its credit (data-fb, handled in the global image error listener).
- The PDF copy hides inline SVG (iPhone canvas rule), so drawn art on kit pages must be pictures (li-*.webp for the low-ink briefcase).
- To add the next film (Office Space, then Point Break): one file in kits/, its pictures in assets/kits/<film>-<year>/, then run build-data.

## 27 Dec, Office Space signature table kit (branch wip/office-kit, beta only until Josh says deploy)

- kits/office-space-1999.js, pictures in assets/kits/office-space-1999/. 14 pieces, 17 pages for six named guests: door sign, printer front and side, red stapler, place cards, open when envelopes, Jump to Conclusions mat, TPS report game cards, flags, wraps and floppy coasters, 15 pieces of flair, lobby stills, awards and time cards, door hangers, desk moves, run sheet. Plus the phone invite.
- The props are 3D renders (Blender, one lamp top left), not flat drawings. Their scripts are in scripts/kits/office-space/: tex.py and tex2.py draw the printed art, bl.py is the shared materials and shapes, scenes.py renders, pack.py and thumbs.py make the web pictures. bl.py is meant to be reused for the next films.
- Stationery needs an office face, so this kit adds Arimo, plus Press Start 2P for the printer display. Everything else is the locked set.
- kit.invite.bulbs:false in a kit leaves out the Pulp Fiction bulb row over the invite.
- Any picture bigger than its box on a kit page needs max-width:none, or the site's own img rule shrinks it (set once in the kit's img helper).
- Food flags: the app only passes the dishes being cooked, so they close up and spare notes print an office joke.
- Checks: all 41 tests, check-ripple and check-browser pass. Home Alone, Lebowski, Jaws, Grease, Back to the Future and Pulp Fiction kit PDFs are pixel identical to main.
- Not test printed yet.

## 27 Dec, Point Break signature table kit (branch wip/point-break-kit off wip/office-kit, beta only until Josh says deploy)

- kits/point-break-1991.js, pictures in assets/kits/point-break-1991/. 14 pieces, 18 pages for six named guests: door sign, four surfboards (decks and undersides), a working paper parachute with a drop zone, place cards, evidence bags, the Ex-Presidents' dinner suit, surf report game cards, flags with wraps and board wax coasters, 15 campaign buttons, lobby stills, plaque with awards and skydive passes, door hangers, the take (eight ninety second dares), run sheet. Plus the phone invite.
- Only the locked fonts are used. No extras.
- The first version had a rubber mask of a made-up president. Josh rejected it (27 Dec): it looked bad. It was replaced by the Ex-Presidents' dinner suit, a shirtfront to wear at the table (tux.webp, li-tux.webp, tuxedo() in scenes.py). Do not model faces or masks as props in any kit: this render method makes them creepy. The film's own masks show in the lobby stills, and the real presidents are names on buttons only.
- The "wax" is our own Board wax, not a real brand. No FBI badge or seal is drawn.
- Drink wrap: the drink's name is live text over a blank wrap, so the no alcohol swap follows. Snapper and ahi have no vegetarian version, so they drop off on a vegetarian night.
- Scripts in scripts/kits/point-break/: tex.py (printed art), scenes.py (props), low.py (line art), pack.py, thumbs.py. They reuse bl.py from office-space. Order: serve the repo on :4199, tex.py, low.py, scenes.py, pack.py, thumbs.py shots, scenes.py whole, thumbs.py pics, build-data. Work folder is KITWORK, default /home/claude/pbk/ (needs tex, out, pg, and fonts as .ttf made from assets/fonts/files). New shapes to reuse: board, bow, ripcord, sub, puck, lantern, fire, planks, sand, wood, tuxedo.
- Checks: all 41 tests, check-ripple and check-browser pass. Home Alone, Lebowski, Jaws, Grease, Office Space and Pulp Fiction kit PDFs are pixel identical to before. Low ink door sign about 9% ink, boards about 8%, and the dinner suit has a line art version too.
- Not test printed yet. The parachute has not been dropped for real.

## 27 Dec, Point Break kit rejected, new direction on trial

- Josh rejected the whole 3D rendered look (boards, dinner suit, buttons, plaques): too shiny, looks AI made. Do not build more kits that way. Office Space was made the same way and is held.
- On trial: one page only, camera stills, in scripts/kits/point-break/real/sheet.py. Real TMDB stills treated as 1991 bank tape, on scanned card with scanned masking tape and paper (ambientCG 2K JPG sets, CC0: Paper001, Paper006, Tape005, Scratches003, Fingerprints006). Nothing is modelled. Only make things that are flat paper in real life.
- setup.sh in that folder fetches the stills, textures and fonts. Finished pages to look at are in samples/.
- Josh approved the camera stills page and locked the new kit (27 Dec): the whole kit is the case file on the Ex-Presidents. Show him one piece at a time. Nothing goes on beta until he says so.
- Pieces: folder cover, camera stills (approved), place cards (place.py, approved), order docket food flags (dockets.py, approved), beer mat coasters and evidence label bottle wraps, undercover report game card (report.py, shown, waiting on him), brown evidence envelopes, dares on bank withdrawal slips, skydive waiver with the paper parachute, door sign as a photocopied surf comp flyer (flyer.py, approved; it also makes a black only version for real coloured paper, which is the low ink option), a next window please sign for the toilet door, typed run sheet, phone invite as a camera still.
- Dropped: surfboards, dinner suit, glossy buttons, plaques.
- Place cards: there is no usable still of Roach, so the sixth card is An Ex-President (still 76). Guest names must become live text when it goes in the kit.
- Dockets: dish names must become live text too, so diet swaps and unticked dishes follow. A spare docket gets a joke (Nothing for Agent Harp). Stains stay soft and faint: hard edged blobs look fake.
- Undercover report: suspects left to right are Nixon, Carter, Reagan, Johnson. Scene order is the pool, the rescue, the raid, lunch, the skydive, no parachute. Both answers belong on the run sheet. Three in a row hands out one of the dares. The two dishes to score must become live text.
- Evidence envelopes (envelopes.py, approved 27 Dec): four small envelopes, two nets to a landscape A4, made up size 118 x 86 mm, plus a page of four fold over photos (100 x 68 mm) with the job on the back. A masks, B lunch, C the sky, D no parachute. Brown is a real scan (ambientCG Paper002, CC0) dyed kraft. env-black is one black plate for real brown paper, the low ink option. Stills 51, 70, 9, 78. env-preview is for showing him only, not a kit page. Run sheet needs to name the envelopes A to D. The undercover report was left blank when he moved chats, so it is still not marked approved.
- Ninety second dares (slips.py, approved 27 Dec): eight bank withdrawal slips, 100 x 70 mm, one portrait A4, with a hold-up note on each. No bank name. Two have a soft pink dye pack stain. slips-black is one black plate for coloured paper. None of the dares repeat an envelope job. Imports envelopes.py.
- Skydive waiver and parachute (skydive.py, approved 27 Dec): two waivers to a landscape A4 (one per guest), and one eight sided parachute (196 mm) printed as an air chart of a made up coast. The waiver is the landing target: sign the middle, put it on the floor, land on it. The jumper is Bodhi cut out of still 27; the waiver photo is still 16. Both have a black only version. Run sheet: needs scissors, a hole punch, cotton, tape and lollies, and the chutes made up before guests arrive. Not drop tested.
- Beer mats and bottle wraps (drinks.py, approved 27 Dec): six 90 mm mats to a portrait A4 (stills 77, 76, 46 and 27 as two colour halftone, plus two scribbled backs), and three 280 x 56 mm evidence label wraps to a landscape A4 (the menu drink, a no alcohol one, a blank). The drink on the first wrap must become live text so the no alcohol swap follows. Imports flyer.py for tone().
- Folder cover (folder.py, approved 27 Dec): one portrait A4 cut to a manila file shape with a tab. Still 65 taped on the front. The bottom half is a sign out sheet: four rows filled in, six blank for guests. Imports envelopes.py and skydive.py. The black only version has no sauce stain, so its pencil note is different.
- 27 Dec: Josh passed the folder cover, beer mats, bottle wraps and undercover report. Any older line above that says one of them is waiting on him is out of date.
- Toilet door sign (window.py, approved 27 Dec): a teller's window card, one portrait A4 folded over a string so it has two sides. Red is NEXT WINDOW PLEASE (someone is in, still 85), green is NOW SERVING YOU (free). window-preview is for showing him only, not a kit page. Run sheet needs string.
- Run sheet (runsheet.py, approved 27 Dec): one typed A4 for the host. Early jobs and shopping list, set up list, envelope cues A to D in film order, game card answers in the same order as the card. Still 71. Its food and drink lines (FOOD) must become live text, and lines for unticked pieces should drop out. Do not use still 29 or 84: could not confirm they are from the film.
- Phone invite (invite.py, approved 27 Dec): 1080 x 1920, screen only, so no A4 page and no black only version. One for each of the six characters, a tape still of the character the guest is playing. The date and time are stamped on the tape. Day, time, guest name, host name and the Pappas or Harp note are live text drawn on a canvas over invite-bg-0 to 5 (invite.py makes these). VT323, Courier Prime, Covered By Your Grace, Reenie Beanie and Nothing You Could Do are the fonts. Long host and guest names shrink to fit.
- Order of the scripts: sheet, place, flyer, envelopes, then slips, skydive and drinks (the last three import envelopes.py). Each writes a colour page and a black only page. The PDFs sent to Josh are those pages saved at 300 dpi.
- Nothing left to make. All 13 pieces approved 27 Dec, so it can go on beta. Next: rebuild kits/point-break-1991.js around these pages and put it on beta, replacing the 3D version.

## 27 Dec, Point Break case file kit built into the site (branch wip/point-break-kit, beta only until Josh says deploy)

- kits/point-break-1991.js is rewritten: 12 ticks on the list (beer mats and bottle wraps share one, waiver and parachute share one) plus the phone invite. The 3D version and its pictures are gone from the branch and from beta.
- The approved pages are pictures in assets/kits/point-break-1991/ at 200 dpi, packed by web.py with the live words left off. A name ending in -k is the black only version, which is what Low ink prints. thumbs.py makes the tick list pictures and the photo at the top, laid out from the pages.
- Live words are drawn letter by letter in the browser (the pens section of the kit file) at the same positions the scripts use, 300 to the inch, then dropped in as pictures by fit(). Checked side by side with the approved samples. Change a position in the script and the kit file together.
- Order now: the real/ scripts, then web.py <repo>, thumbs.py <repo>, build-data.
- web.py also makes four black only pages that had not been shown to Josh: camera stills, place cards, dockets, envelope photos. Same art, paper dropped out to white.
- Guest numbers drive the page count: a name card, waiver and parachute each, a game card each, beer mats in sixes. An empty seat on the place card page prints white. More than six guests go round the cast again.
- Run sheet: rows for unticked pieces and dishes drop out and the rest closes up. Vegetarian and no alcohol names follow on dockets, wrap, game card and run sheet. If the snapper is being cooked it has its own docket (note: whole crew, one fish), which Josh has not seen.
- Invite: "Saturday, 7pm" is stamped as SAT 9 JAN, 7.00PM when the night is locked in for that date. No guest name prints "You".
- app.js: sigFonts now waits for the font stylesheet before asking for the fonts. Without it the first drawing came out in Times.
- Fonts added: VT323 and Waiting for the Sunrise, put into fonts.js by hand. Do NOT run fetch-fonts.cjs without a look at the result: Google has changed several other families since, and a full run swaps them on every menu.
- Checks: 41 tests, check-ripple and check-browser pass. Home Alone, Lebowski, Jaws, Grease, Office Space and Pulp Fiction kit pages are unchanged.
- Not test printed. The parachute has not been dropped.

## 27 Dec, evening: Point Break release branch (release/point-break-kit, deployed on Josh's go)

- wip/point-break-kit sits on top of wip/office-kit, so deploying it would put the held Office Space kit live. release/point-break-kit is the same work with kits/office-space-1999.js and its pictures taken out. Deploy this one. On live, Office Space keeps the plain door sign, place cards and intermission card.
- The Office Space kit is still on wip/office-kit and wip/point-break-kit, and on beta.
- Tested by driving beta as an iPhone 13 sized Chrome: full kit for six names saved as a PDF in colour, Low ink, and vegetarian plus no alcohol. 25 A4 pages each, no page errors, no missing files. All six phone invites draw.
- Not test printed. The parachute has not been dropped.
- Deployed on Josh's go (27 Dec, 7:15pm). main fast-forwarded 8b490078 to 9e5a6f7b; Publish site run 52086665328 passed; live check done: sw mns-1d8b91b9 on reeldinner.com, Point Break saves 25 pages, Pulp Fiction 17, Office Space keeps its plain 3.

## 27 Dec, night: Office Space paper kit started (branch wip/office-paper-kit off main 9e5a6f7b, nothing on beta)

- Idea: the consultants' review file on everyone at the office. All flat paperwork, real stills, no 3D. Replaces the held 3D kit.
- Page 1, the staff review, is drawn: scripts/kits/office-space/real/review.py, finished pages in samples/ there (colour and black only). WAITING ON JOSH. Do not build the rest until he passes it. Show him one piece at a time.
- Hands: one Bob in blue biro (Reenie Beanie), the other in thin black pen (Nothing You Could Do), Milton in grey pencil (Waiting for the Sunrise). Printed text is Courier Prime broken into dots by matrix(). VT323 was tried and its M reads as N.
- Stills: 4, 6, 10, 12, 16, 17, 20 and 21 are promo art or drawings, not the film. Do not use them.
- docs/KITS-IN-BULK.md is the draft plan for doing kits in bulk.

- 27 Dec, later: Josh PASSED page 1 with four small fixes (all done: note off the tear line, LET GO stamp clear of Lumbergh, credit readable over the mug, the Tom note under Tom). The line above saying it is waiting on him is out of date.
- Place cards (cards.py, shown, WAITING ON JOSH): staff cards on six colours of copy paper. The guest replaces the crossed out character. Stills 8, 2, 26, 5, 3, 23. Guest names must become live text in the kit. Black only version done.
- Stills 38 to 43 are promo art too. Do not use them.
- Josh asked (27 Dec) for lighter kits: about half the pieces, still cool, and films upgraded one by one when they become film of the week. The exact six pieces are proposed to him, not yet agreed. Do not start the bulk kit maker in KITS-IN-BULK.md until he has answered.
- AGREED (27 Dec, 7:47pm): the lighter kit is five pieces per film: phone invite, door sign, place cards, one game card, one showpiece only that film could have. Food flags are dropped. One film at a time, when it is film of the week; other films keep the kit they have. Bulk kit maker stays on hold. Pulp Fiction and Point Break stay as they are on live.
- Office Space: staff review PASSED, place cards PASSED. Door sign (door.py, still 1, shown, WAITING ON JOSH): a photocopied notice about the front door handle that gives people a shock. Then the game card, then the phone invite, then build kits/office-space-1999.js and put it on beta. Film of the week from 4 Jan 2027. Leave the held 3D kit out.
- 27 Dec, later still: door sign PASSED. Josh said keep going till done, so the game card (tps.py) and phone invite (invite.py) were made and the kit was built and put on beta without him seeing those two first. Those two are WAITING ON JOSH.
- kits/office-space-1999.js: four ticks (door, review, place, game) plus the invite, all ticked to start. Live writing: guest names, the two dishes on the game card (first two being cooked, after diet swaps), everything on the invite. Pens copied from the Point Break kit. 2.8 MB. web.py packs the pages; mk order is setup, review, cards, door, tps, invite, web.py <repo>, build-data.
- Game card: a TPS report each. Twelve moments, vote someone at the table PROMOTE (picks the next film), KEEP, LET GO (washes up), score two dishes. No answer sheet needed, so no run sheet.
- Tested in an iPhone 13 sized Chrome: seven names, colour, low ink, vegetarian with no alcohol. 8 A4 pages, no errors, no missing files, seven invites draw. All tests, check-ripple and check-browser pass. Not test printed.
- TO DEPLOY on Josh's word: main is 9e5a6f7b and this branch sits straight on top. Main's WEEK_PICK in app.js stops at 28 Dec; beta's has Office Space for 2027-01-04 (and Point Break for 2027-01-11). Office Space needs adding to WEEK_PICK in app.js before the week of 4 January, one film at a time. Rerun build-data after.
- DEPLOYED on Josh's go (27 Dec, 8pm). main fast-forwarded 9e5a6f7b to 3396fbeb; Publish site run 52091891161 passed; live check done: sw mns-f5aae644 on reeldinner.com, Office Space saves 8 pages for seven names in colour and low ink, no errors, no missing files. The game card and invite went live on that go, so nothing in this kit is waiting on him.
- Office Space is film of the week from 4 January 2027 (WEEK_PICK in app.js). Nothing is set after that. tests/season-front.test.cjs checks the picks by date, so update it whenever a week is added. Beta's app.js still lists Point Break for 11 January; live does not.

## 27 Dec, late: Transformers paper kit started (branch wip/transformers-kit off wip/office-paper-kit, on beta and LIVE)

- Film of the week for 11 January 2027: Josh had the wheel spun rather than pick Point Break. First spin Avatar (he said spin again), second spin Transformers (2007), LOCKED by Josh. In WEEK_PICK on this branch only, with the date test updated. Point Break keeps its live kit and waits for a later week.
- Idea: the paperwork for a second hand car that is hiding something. Five pieces: showpiece (bill of sale), door sign, place cards, game card, phone invite.
- Bill of sale PASSED by Josh. He then said stop asking and do the whole kit, so the other four pieces and the kit file were made without him seeing them first. He also asked for the right fonts and branding, to make it go hard.
- Look: film title and robot names in Tektur Black, Sector 7 in Black Ops One stencil, car yard in Alfa Slab One and Oswald. Racing stripes and each robot's own paint colours. No official logo, wordmark or faction badge. The stripes on the bill were added after he passed it.
- Pieces: sale.py (bill of sale), cards.py (six window cards: Bumblebee, Optimus Prime, Ratchet, Bonecrusher, Megatron, the AllSpark), door.py (keep off the lawn, Prime's red and blue), game.py (Sector 7 roadworthy inspection, two to a page), invite.py (car yard docket). setup.sh <repo> makes a work folder, then run those, then web.py <repo>, then build-data.
- kits/transformers-2007.js: four ticks plus the invite. Live writing: guest names, the two dishes on the game card, everything on the invite except the robot's name, which is printed on the background. 3.2 MB of pictures.
- Low ink door sign is black letters on white, no solid blocks.
- Tested in a phone sized Chrome: seven names, colour, low ink, vegetarian with no alcohol. 8 A4 pages each, no errors, no missing files, seven invites draw. All tests, check-ripple and check-browser pass. Not test printed.
- TO DEPLOY on Josh's word: this branch sits on wip/office-paper-kit, which is main 3396fbeb plus notes. Fast-forward main to it. WEEK_PICK is already in.
- Hands: the car yard in blue biro (Reenie Beanie), Sam in pencil (Waiting for the Sunrise).
- Film facts used: yard name Bolivia's Finest Quality Used Cars and Petting Zoo, $5,000 asked and $4,000 paid, custom faded paint, nobody at the yard had seen the car before, its door dented the car beside it, every other window on the lot blew out.
- Stills: 63 the car, 22 Bumblebee, 54 the Autobots. Kept to stills with no actor's face. Also usable that way: 10, 11, 12, 17, 21, 43, 48, 49, 50, 55, 58, 61, 70. Not the film (promo art or drawings), do not use: 0, 5 to 9, 13 to 15, 18 to 20, 23, 24, 27 to 29, 31 to 33, 35 to 37, 39 to 42, 44, 46, 47, 62, 64 to 67, 71 to 82.
- On beta (reel-dinner-beta a752da1), same phone test run against beta.reeldinner.com and passed. Beta film of the week for 11 January is Transformers now, not Point Break.
- DEPLOYED on Josh's go (27 Dec, about 8:45pm). main fast-forwarded 3396fbeb to f8a5f7c9; Publish site run 52096292502 passed first try; sw mns-9853707b on reeldinner.com. Live check: see the phone test, Transformers saves 8 pages for seven names in colour, low ink and vegetarian. Film of the week from 11 January 2027. Nothing is set after that.

## 27 Dec, late night: bulk kit maker and five trial kits (branch wip/kits-trial off wip/transformers-kit, on beta, NOT on live)

- Read docs/KITS-IN-BULK.md first: it says how the maker works and the rules.
- The Big Lebowski (missing rug notice), Jaws (beach notice), Dumb and Dumber (briefcase of IOUs), Ghostbusters (hotel invoice), Groundhog Day (calendar of 2nds). Five pieces each, 8 A4 pages for seven guests.
- PASSED by Josh (27 Dec, 9:18pm): they are similar, but changed enough. That is the line to stay on the right side of. 45 more in batches of nine, a new chat for each batch, beta first. Not yet told to deploy the five. Suggested first batch: Back to the Future, Jurassic Park, Home Alone, The Goonies, Die Hard, Ferris Bueller's Day Off, The Shining, Grease, The Princess Bride.
- 41 tests and check-ripple pass. check-kits passes on beta (reel-dinner-beta 1e3a0c1). Beta's noindex and empty sw.js left as they were. Live is still main f8a5f7c9.
- TO DEPLOY on Josh's word: this branch sits straight on main plus notes. Fast-forward main to it, then Publish site. WEEK_PICK is not changed: nothing after 11 January. Suggested: Point Break 18 January, Groundhog Day 1 February.
- Not test printed. No paper kit has been.

## 27 Dec, late night: batch one, nine kits (branch wip/kits-batch1 off wip/kits-trial, on beta, NOT on live)

- Back to the Future (front page), Jurassic Park (clawed visitor map), Home Alone (crayon dinner plan), The Goonies (map to the fridge), Die Hard (vault blueprint), Ferris Bueller (attendance printout), The Shining (typed page), Grease (yearbook page), The Princess Bride (storybook page). Five pieces each, 8 A4 pages for seven guests, about 2.5 MB each.
- WAITING ON JOSH. Not deployed. Built with no actor's face in any still: see the end of docs/KITS-IN-BULK.md. He was told at the start of the batch.
- 41 tests and check-ripple pass. check-kits passes on all nine.
- TO DEPLOY on Josh's word: this branch sits straight on main f8a5f7c9 plus the five trial kits and notes, so deploying it puts all fourteen live, and Point Break as film of the week for 18 January. Josh picked that on 28 December; it is in WEEK_PICK here and on beta, not on live. Nothing is set after it. Suggested: Groundhog Day 1 February, and 25 January is open.
- Not test printed. No paper kit has been.
- 36 films to go in the plan, in batches of nine, a new chat for each.

## 28 Dec: real stills with faces on the batch one kits (branch wip/kits-photos off wip/kits-batch1, on beta, NOT on live)

- Josh's photo rule replaces "no actor's face": real TMDB frames, cast in character, crop only, tiny credit. Faces allowed (Josh, 28 Dec). See docs/KITS-IN-BULK.md.
- Back to the Future passed by Josh. Jurassic Park, Home Alone, The Goonies, Die Hard, Ferris, The Shining, Grease and The Princess Bride redone the same way. Only STILLS, cast photos, crops and invite photos changed. Layouts, jokes and games as before.
- Grease's yearbook page names its stills inside show(); it now uses danny, sandy, kenickie and soda.
- 40 of 41 tests and check-ripple pass. tests/dialogs.test.cjs and check-kits.cjs need a Playwright browser, which the 28 Dec cloud setup could not download. Run both in the next session that has one, on local and on beta.
- The work setup also needs these sites allowed: image.tmdb.org, ambientcg.com, acg-download.struffelproductions.com, raw.githubusercontent.com.
- Not test printed. No paper kit has been.

## 28 Dec: batch two, nine kits (branch wip/kits-batch2 off wip/kits-photos, on beta, NOT on live)

- The Matrix (phone bill), Titanic (last dinner menu, water stained), E.T. (crayon missing notice), Top Gun (flight conduct report), The Breakfast Club (detention essay), Beetlejuice (afterlife ticket and intake form), Alien (crew meal roster), Pretty Woman (hotel bill), The Wizard of Oz (yellow brick road brochure). Five pieces each, about 1.7 to 2.4 MB a kit.
- Built with Josh's photo rule: real frames, cast in character, crop only, tiny credit. Games, cards, scores and invites listed in docs/KITS-IN-BULK.md.
- 40 of 41 tests and check-ripple pass. tests/dialogs.test.cjs and check-kits.cjs still need a Playwright browser; this cloud setup turns browser downloads off (PLAYWRIGHT_DOWNLOAD_HOST is a dead address). Checked by eye, colour and black only, and on beta in a cloud browser.
- Batch one deploy is Josh's, from another chat. Nothing here touches main.
- Not test printed. No paper kit has been.

## 28 Dec, evening: live status and fixes

- LIVE now: the five trial kits, batch one and batch two (Josh deployed; main 2cc3f4c5, which carries the Titanic game card with two photos beside the drawing box). None test printed. No paper kit has been.
- Main is merged into wip/kits-batch3. Rule from Josh: run node scripts/build-data.cjs after ANY picture change, even when kits/<key>.js did not change, so the version stamps move.
- Pretty Woman fix (DROPPED later on 28 Dec: Josh keeps the alcohol, the card stays on strawberries and champagne): its game card picked "Strawberries and champagne", which still shows with No alcohol on. ORDER now starts with chocolate-dipped strawberries. On beta (bcb932e, with fresh stamps), on wip/kits-batch3, and alone on wip/pretty-woman-fix off main 2cc3f4c5 (one commit, stamps rebuilt) ready for Josh to deploy.
- Titanic's game card uses Josh's own frame of Rose in the suite (scripts/kits/films/extra/titanic-suite.jpg, not in the TMDB set, credit without TMDB). titanic.py copies it into full/ when it is missing.

## 28 Dec: batch three, nine kits (branch wip/kits-batch3, main merged in). Now live, see below.

- Raiders of the Lost Ark (museum loan form), Star Wars 1977 (used droid receipt), The Godfather (wedding seating plan), Mean Girls (cafeteria map), Elf (letter to Santa, marked), Gremlins (pet care sheet), Terminator 2 (repair estimate), Rocky (fight night bill for the Spectrum), Willy Wonka (contract with shrinking print). About 2.0 to 2.5 MB a kit.
- Built while Josh was out, with no check-ins, as he asked. Calls made on my own are listed in the batch three update and in docs/KITS-IN-BULK.md.
- 40 of 41 tests and check-ripple pass. dialogs.test and check-kits still need a Playwright browser. Checked by eye, colour and black, and on beta in a cloud browser.
- Not test printed. No paper kit has been.

## 28 Dec: batch four started (branch wip/kits-batch4 off wip/kits-batch3, NOT on beta yet)

- Done: Harry Potter and the Philosopher's Stone (shopping list, platform door, wizard cards, sorting hat game, owl post invite). Committed, not copied to beta yet.
- Next: The Fellowship of the Ring, The Silence of the Lambs, Psycho (1960), Men in Black (1997), Independence Day (1996), Dirty Dancing (1987), Clueless (1995), Kill Bill: Vol. 1 (2003). Then beta, docs, update; then batch five on wip/kits-batch5.
- Fellowship stills already sorted: frames 0, 10, 24, 27, 36, 39, 44, 51, 52, 55, 58, 60, 61, 71, 73, 77, 82, 83, 86 are real frames. Do not use 1, 2, 6, 7, 13, 14, 20, 21, 25, 26, 29, 31, 32, 41, 45 to 50, 53, 65, 67, 68, 74, 75, 79 to 81, 87 to 96 (posters, art, map, logos).

## 28 Dec: batch four, nine kits (branch wip/kits-batch4). Now live, see below.

- Harry Potter and the Philosopher's Stone (shopping list), The Fellowship of the Ring (birthday party notice), The Silence of the Lambs (rules for visitors), Psycho (motel register), Men in Black (tabloid front page), Independence Day (evacuation notice), Dirty Dancing (resort activities board), Clueless (outfit planner), Kill Bill: Vol. 1 (the list with two names crossed off, and tonight's dinner list). About 1.6 to 2.6 MB a kit.
- Built while Josh was out, no check-ins, as he asked. Games, place cards, scores, invites and stills to avoid are in docs/KITS-IN-BULK.md.
- Code ec79d958 or later on wip/kits-batch4. Beta reel-dinner-beta 64c516a (noindex kept on line 5, sw.js left empty).
- 40 of 41 tests and check-ripple pass. dialogs.test and check-kits still need a Playwright browser, which this cloud setup cannot download. Checked by eye, colour and black only.
- Not test printed. No paper kit has been.
- Next: batch five on wip/kits-batch5 off wip/kits-batch4: Forrest Gump, Goodfellas, Fight Club, Reservoir Dogs, Speed, Happy Gilmore, Airplane!, Napoleon Dynamite, Christmas Vacation.

## 28 Dec: batch five started (branch wip/kits-batch5 off wip/kits-batch4, NOT on beta yet)

- Done and packed: Forrest Gump (bus timetable with a whole life story down the side, bus stop door, running bibs, the shrimp list game, chocolate box invite) and Goodfellas (prison dinner recipe card, kitchen entrance door, cash envelopes, the cut: take a share of 100 but go over and the greediest gets nothing, reserved table invite). Food scores: shrimp, meatballs.
- Next: Fight Club (furniture catalogue page), Reservoir Dogs (breakfast bill, tip in dispute), Speed (bus fare notice), Happy Gilmore (golf scorecard), Airplane! (in-flight meal card), Napoleon Dynamite (class election poster), Christmas Vacation (lights plan and power bill). Then beta, both docs, contact sheet kit-checks/batch-five-nine-kits.jpg.
- Watch out: TMDB's small previews (w300, w780) can be framed differently from the original file. Goodfellas still 51 (Karen) sits at 0.33 to 0.62 across in the full file, not where the preview shows. Always check crops on the drawn page.
- Forrest Gump stills to avoid: 0, 1, 4 to 13, 18, 55, 57 to 71 (posters and art). Goodfellas: 1 to 3, 8, 10, 14, 15, 18, 19, 21, 29, 32 to 36, 60 to 78 (posters and posed line-ups), 38 and 56 (Scorsese on set).

## 28 Dec: batch five, nine kits (branch wip/kits-batch5). All 50 bulk kits built. Now live, see below.

- Forrest Gump (bus timetable), Goodfellas (prison dinner recipe card), Fight Club (furniture catalogue page), Reservoir Dogs (breakfast bill, tip in dispute), Speed (bus fare notice), Happy Gilmore (Happy's scorecard), Airplane! (in-flight meal card), Napoleon Dynamite (Vote for Pedro poster), Christmas Vacation (lights plan and power bill). About 1.8 to 2.3 MB a kit.
- Built while Josh was out, no check-ins, as he asked. Games, place cards, scores, invites and stills to avoid are in docs/KITS-IN-BULK.md.
- Beta reel-dinner-beta 065dc0b (noindex kept on line 5, sw.js left empty). Code on wip/kits-batch5.
- Status of everything: trial five, batch one and batch two are LIVE (main 2cc3f4c5). Batches three, four and five are on beta only. The four hand-made kits are live.
- 40 of 41 tests and check-ripple pass. dialogs.test and check-kits still need a Playwright browser, which this cloud setup cannot download. Checked by eye, colour and black only.
- Not test printed. No paper kit has been. Print one before any deploy.
- Next: Josh's look at batches three to five on beta, a test print, then deploy when he says so.

## 28 Dec, late: all 50 bulk kits are LIVE

- Josh deployed. Main is 05f0e304. The trial five and batches one to five are all live, 50 bulk kits plus the four hand-made ones. None has been test printed. No paper kit has been.
- Start any new work from main, not from wip/kits-batch5 or any other wip branch.
- Keep the alcohol on game cards (Josh, 28 Dec). Pretty Woman keeps "Strawberries and champagne". wip/pretty-woman-fix is not to be used.
- Fight Club, Happy Gilmore and Reservoir Dogs had dish names cut off on the game card. Fixed on main in the kit files and film scripts, and copied to beta (reel-dinner-beta 6b1f5d0).
- Rule for new game cards: leave at least 540 wide (page units, 300 to the inch) for the dish names. DISH w of 540 or more, with nothing drawn in that space.
- The batch five sample pictures (scripts/kits/films/samples/*) are on wip/kits-batch5 (6bf02c03) only, not on main.

## 28 Dec: the next 50 bulk kits, batch six (branch wip/kits-batch6 off main 05f0e304 plus wip/notes-live, on beta, NOT on live)

- Josh said "Next 50 kits". The 50 films, showpieces and planned games, cards, scores and invites are in docs/KITS-IN-BULK.md under "The next 50". Batches six to ten are nine kits, batch eleven is five.
- Batch six: Coming to America (McDowell's handbook page), Beverly Hills Cop (police complaint form), The Blues Brothers (Bob's Country Bunker bar tab), Ace Ventura (missing dolphin poster), Big (Zoltar fortune card), Wayne's World (show running sheet), Stand by Me (the trip list and $2.37), Planes, Trains and Automobiles (car rental agreement), Anchorman (news running order). About 1.8 to 2.4 MB a kit.
- Built by helper sessions from /home/claude/tools/BRIEF.md style rules, each film checked by eye in colour and black only. Contact sheet: kit-checks/batch-six-nine-kits.jpg in the project folder.
- setup.sh gained Bangers, Rye and Bungee.
- 40 of 41 tests and check-ripple pass. dialogs.test and check-kits still need a Playwright browser, which this cloud setup cannot download.
- Not test printed. No paper kit has been.

## 28 Dec: batch seven (branch wip/kits-batch7 off wip/kits-batch6, on beta, NOT on live)

- Toy Story (Pizza Planet placemat), Shrek (Farquaad's eviction notice), Finding Nemo (the Tank Gang's escape plan), Monsters, Inc. (scare totals board), The Lion King (Timon and Pumbaa's bug menu), Mrs. Doubtfire (housekeeper ad and her application), The Sandlot (the plan to get the ball back), Jumanji (1969 missing notice), Ratatouille (Ego's review). About 1.8 to 2.3 MB a kit.
- setup.sh gained Sniglet, Caveat Brush, MedievalSharp, Almendra, Lilita One, Nunito and Patrick Hand.
- 40 of 41 tests and check-ripple pass; dialogs.test and check-kits still need a browser. Checked by eye, colour and black only. Contact sheet kit-checks/batch-seven-nine-kits.jpg.
- Not test printed. No paper kit has been.

## 28 Dec: batch eight (branch wip/kits-batch8 off wip/kits-batch7, on beta, NOT on live)

- Last Crusade (grail diary page), Pirates of the Caribbean (harbourmaster's mooring notice), Gladiator (games programme), Lethal Weapon (Riggs's psych evaluation), Ocean's Eleven (the crew's job sheet), John Wick (the Continental's house rules), Spider-Man (Peter's photo invoice to the Bugle), Batman (Smylex drum label), The Fifth Element (Fhloston Paradise prize letter). About 1.9 to 2.3 MB a kit.
- setup.sh gained Cinzel. 40 of 41 tests and check-ripple pass; dialogs.test and check-kits still need a browser. Checked by eye. Contact sheet kit-checks/batch-eight-nine-kits.jpg.
- Not test printed. No paper kit has been.

## 28 Dec: batch nine (branch wip/kits-batch9 off wip/kits-batch8, on beta, NOT on live)

- Step Brothers (Prestige Worldwide business plan), Superbad (the party list), The Hangover (morning after checklist), Zoolander (Center for Kids brochure), School of Rock (band roles blackboard), Dodgeball (tournament entry form), Hot Fuzz (Village of the Year entry form), Shaun of the Dead (Ed's bar tab at the Winchester), Meet the Parents (polygraph record). About 1.7 to 2.5 MB a kit. Kept family clean.
- 40 of 41 tests and check-ripple pass; dialogs.test and check-kits still need a browser. Checked by eye. Contact sheet kit-checks/batch-nine-nine-kits.jpg.
- Not test printed. No paper kit has been.

## 28 Dec: batch ten (branch wip/kits-batch10 off wip/kits-batch9, on beta, NOT on live)

- When Harry Met Sally (guest check), Notting Hill (travel bookshop receipt), Legally Blonde (law school application), The Devil Wears Prada (Miranda's errands list), The Karate Kid (chores list), Footloose (Bomont ordinance on dancing), The Shawshank Redemption (Andy's letters for library money), Crocodile Dundee (Walkabout Creek slate), A Christmas Story (Ralphie's theme, C+). About 1.7 to 2.3 MB a kit.
- Helpers were cut off mid batch by a usage limit; the seven built kits were then reviewed page by page and fixed before packing again.
- 40 of 41 tests and check-ripple pass; dialogs.test and check-kits still need a browser. Contact sheet kit-checks/batch-ten-nine-kits.jpg.
- Not test printed. No paper kit has been.

## 28 Dec: batch eleven, five kits (branch wip/kits-batch11 off wip/kits-batch10, on beta, NOT on live). The next 50 are done.

- Spaceballs (Perri-Air can), Galaxy Quest (fan convention programme), Bill and Ted's Excellent Adventure (oral report marking sheet), Teenage Mutant Ninja Turtles (pizza docket for the sewer), Chef (El Jefe truck menu). About 1.7 to 2.1 MB a kit.
- All 50 of the next 50 are on beta only: batches six to eleven, branches wip/kits-batch6 to wip/kits-batch11, each on top of the one before. wip/kits-batch11 holds them all on top of main 05f0e304. 104 bulk and hand-made kits once deployed.
- TO DEPLOY on Josh's word: fast-forward main to wip/kits-batch11 (it sits straight on main), run build-data, then publish. Josh also chose to move the kits to their own site at kits.reeldinner.com because Pages caps a site at 1 GB (site about 650 MB with these); that is a separate task.
- 40 of 41 tests and check-ripple pass; dialogs.test and check-kits still need a browser this cloud setup cannot download. Every kit checked by eye, colour and black only. Run check-kits on beta from a setup with a browser before deploy.
- Not test printed. No paper kit has been. Print one before any deploy.
## 28 Dec: kits move to kits.reeldinner.com (branch wip/kits-site off main 05f0e304, NOT on beta, NOT live)

- Read docs/KITS-SITE.md. Kit pictures move to the repo jlaw8787/reel-dinner-kits (GitHub Pages at kits.reeldinner.com, its own 1 GB). Kit files stay here.
- On this branch: the KIT_SITE setting at the top of app.js, all 54 kit files and the bulk kit template pointed at window.KIT_BASE (node scripts/kits-site.cjs stamp), the sw.js route, build-data stamps that also read the kits repo checkout (data/kit-stamps.json), tests/kits-site.test.cjs.
- reel-dinner-kits holds the 54 live kits' pictures (128 MB), CNAME, robots.txt. It is private until Josh makes it public and turns Pages on. DNS (CNAME kits to jlaw8787.github.io) is his.
- Waits for the next 50 kits to finish: then merge main in, stamp, sync, test on beta, deploy on Josh's word. Pictures stay in main until the kits site has served for a while.
- 28 Dec, evening: Josh turned kits.reeldinner.com on (repo public, Pages, DNS, HTTPS). Check page kits.reeldinner.com/check/ loads every picture once with no retries: 1,130 of 1,130 first try, then 2,080 of 2,080 after the next 50 kits' pictures were added (228 MB). Beta switched (reel-dinner-beta c9172bb, from wip/kits-site-beta = wip/kits-batch11 + the kits site change). Phone sized test on beta: Jaws, Pulp Fiction, Spaceballs saved PDFs in colour and low ink, invites saved. Pictures stay in this repo and on beta. Main untouched. Deploy: wip/kits-site-beta puts the 50 new kits live too; wip/kits-site is the 54 live kits only.
- DEPLOYED on Josh's go (28 Dec, about 6:45pm Brisbane): all 104 kits plus the kits site switch. main fast-forwarded 05f0e304 to af9e4d42 (wip/kits-site-beta); Publish site run 52257564120 passed; sw mns-3a40a874 on reeldinner.com with the kits.reeldinner.com route. Live check, phone sized: When Harry Met Sally (one of the new 50) saved PDFs in colour and low ink, invite saved. Josh skipped the test print (no paper or ink yet). Kit pictures still in this repo as the backup: step 7 of docs/KITS-SITE.md (take them out) waits for Josh's word.

## 28 Dec, evening: old marquee flash (branch fix/marquee-flash off main af9e4d42, on beta, NOT live)

- Josh saw the old palace marquee show for a moment now and then. Cause: the palace header was in the page and only hidden by body.cine-on, which cinema.js adds after every other deferred script has run, and the palace photo was preloaded at high priority. So on each load the old marquee painted first.
- Fix: a tiny inline script in head puts cine-boot on html before the first paint; html.cine-boot .palace is hidden; #cineHold (dark stage, same size as .cine) holds the place and cinema.js removes it when the landing goes in. If #cine never arrives, cine-boot comes off on window load and the palace shows as before. Palace preload removed, palace img loading=lazy.
- Tests and check-ripple pass. Beta reel-dinner-beta 36c2a7f (noindex kept on line 5, sw.js left empty). Landing checked on beta at desktop and phone width.
- TO DEPLOY on Josh's word: fast-forward main to fix/marquee-flash, publish.
- DEPLOYED on Josh's go (28 Dec, about 6:55pm Brisbane): main fast-forwarded 8b11dcad to 8960df34 (fix/marquee-flash); Publish site run 52260203370 passed; live sw mns-a8573de0 and cinema.js?v=ec3bdfe7 checked on reeldinner.com, landing checked at desktop and phone width. Kits site route and all 104 kits unchanged.

## 28 Dec, night: Christmas films off the wheel until October (branch fix/xmas-off-wheel off main d52a0659, on beta, NOT live)

- Josh: hide the Christmas films on the wheel for now and keep them hidden until October. Christmas films are the 42 in the xmas theme (the same list as the Galaxy Video Christmas shelf). Die Hard, Love Actually and Trading Places sit in other themes and stay on.
- xmasOffWheel and wheelFilm sit just above setList in app.js: off from 27 Dec to 30 Sep, on from 1 Oct to 26 Dec, by the date on the phone. Off the wheel means: not in the Everything programme (its count reads 958), the Christmas in the City programme leaves the dropdown, and the Now showing line-up in cinema.js skips them (Holiday Inn no longer comes up as a New Year's Eve pick there).
- Still reachable all year on purpose: search, film pages, menus, kits, Lock in, Galaxy Video shelves (Christmas in July in the store in July, Christmas from 1 Nov). Match night decks and the Match and Quiz teasers are unchanged.
- Ripple: 3. feature. Shows on Box office only. Guest and member the same, kids mode the same. No data saved, no privacy change. build-data run. tests/xmas-wheel.test.cjs added; tests/watched-state.test.cjs now counts wheel films.
- Tests and check-ripple pass. Beta reel-dinner-beta bb15b63 (noindex kept on line 5, sw.js left empty): Everything (958 films), no Christmas programme, line-up with no Christmas posters.
- TO DEPLOY on Josh's word: fast-forward main to fix/xmas-off-wheel, publish.
- DEPLOYED on Josh's go (28 Dec, about 9:10pm Brisbane): main fast-forwarded d52a0659 to d1d5536c (fix/xmas-off-wheel); Publish site run 52281641602 passed. Live check on reeldinner.com: Everything (958 films), no Christmas programme, no Christmas posters in Now showing.

## 31 Dec 2026: backup kit pictures off reeldinner.com (branch wip/kits-backup-removal, not live)
- kits.reeldinner.com/check/: 2,080 of 2,080 loaded first try and matched (228 MB, 55s).
- assets/kits/ out of git and in .gitignore (local copies stay on disk for kit builds). build-data with no local pictures: no file changed, so KIT_VER stamps hold. All tests but dialogs pass, ripple 0 gaps.
- Published site goes from about 609 MB to about 381 MB. Goes live only on Josh's deploy word: fast-forward main, run Publish site, then check a kit on live.

## 31 Dec 2026: header and film games launch (branch deploy/games off main 40af297a, NOT live)
- Josh: the new header launches together with the games. Taken from beta ca8df1f: header with tabs and search, Games tab with 104 film games, table codes (join.html), Galaxy Video tapes first, no welcome pop-up.
- Left on beta: noindex, the empty sw.js, robots.txt, CNAME, marquee.html, the five newest kits (no games for them yet), the extra ESP link in the Ghostbusters kit.
- Added for live: Film games section in privacy.html, visit counting on the game pages (games/table.js), qrcode kept offline in sw.js, tests/games.test.cjs. Three tests that wanted the welcome card now check it stays off.
- Fixed here and on beta (b40a446): Bad Jokes opened to a dead page, Mother Says threw an error on a late tap.
- Tested at phone size: all 104 on one phone, all 104 with four phones on the real table service.
- Database: table_ functions and tables were already on (supabase/table-games.sql).
- Ripple: guest and member the same, saves only an open table for 12 hours, iPhone app build does not carry games/ yet (scripts/build-app.cjs).
- TO DEPLOY on Josh's word: 1. copy the four changed Big Lebowski pictures (game, game-k, s-game, whole-kit) from beta assets/kits to jlaw8787/reel-dinner-kits. 2. fast-forward main to deploy/games. 3. run Publish site. 4. check live. Roll back: main 40af297a.
- DEPLOYED on Josh's go (31 Dec, about 3pm Brisbane): main 40af297a to 74edc434, Publish site run 52904974590 passed, kits repo d6ceda4 (Big Lebowski score sheet). Live check: every file matches, all 104 games open, five games played with four phones, no noindex. Next: beta fdb2d75 holds 40 more kits and games (batches 12 to 15), not tested for live.

## 31 Dec 2026, evening: games play-test (beta 9cd03300, NOT live)
- Read docs/games-playtest.md. 70 newer games played on one and four phones, faults fixed on beta. It has the rules every new game must follow.
- Live unchanged (74edc434 site files). TO DEPLOY on Josh's word: as in docs/games-room-review.md, plus games/table.js, table.css, every games page, esp.html and join.html from beta, with noindex stripped and live's sw.js kept.

## 31 Dec 2026, late: all 174 games fixed and replayed (beta a87bf773, NOT live)
- Read docs/games-playtest.md. Live still has the faults listed there, including 11 games that get stuck on separate phones.
- games/table.js changed, so its ?v= changed in every game page, esp.html and join.html. TO DEPLOY: as in the entry above.

## 31 Dec 2026, night: fixes only for the 104 live games (branch deploy/games-fixes)
- Josh picked option A: only the fixes for the 104 live games, taken from beta a87bf773 (every games page, esp.html, join.html, games/table.js, games/table.css). Nothing else changes.
- Left on beta: Games room, 70 newer games, Galaxy Video, noindex.
- Kept from live: the visit counter in games/table.js (beta's copy does not have it) and the list of 104 table code addresses. Do not copy beta's table.js over live as is.
- Roll back: main 95a55fef (site files as 74edc434), then Publish site.
- Extra fault found while testing this branch: who-bears-it froze when the last player still to name somebody left. Fixed here and on beta (dealt, wait and skip added). The at-risk games were then replayed on four phones with five different runs, all clean.
- DEPLOYED on Josh's go (31 Dec, night): main 95a55fef to 2047d5fe, Publish site run 52946121894 passed. Every games file on reeldinner.com matches, no noindex, four games played there with four phones, all clean. Beta fa70e7af has the same Who Bears It fix.

## 31 Dec 2026, night: Games room, 70 newer games and the new Galaxy Video are LIVE (main bbf81e4e to eea852bc)
- DEPLOYED on Josh's go (about 9:20pm Brisbane). Publish site run 52955358004 passed. All 182 site files on reeldinner.com match, no noindex, live sw mns-50e0d063, app.js?v=affe6040.
- Checked on live: all 174 games open, Games room shows 174 with no broken pictures, 27 Galaxy Video checks pass, three newer games played by three phones on the real table service. No real iPhone test.
- Before launch six reviewers (Claude agents, not real people) scored Galaxy Video 7.3 overall. Fixed on beta 425c75c and included: Roll the film lands on the menu, kids mode double bill, guest count kept with a double bill (week.guests), Back from a counter tape (histHold), one tap one tape, just for fun line, slip buttons stay on screen, search holds still and filters have a Show tapes button, credit bottom right, purple Request a movie, Black and white on 14 films, tab taps clear an old shop search.
- openRentalMenu now goes through openFilm. A page change straight out of a pop-up reuses its history entry (goView). Do not put setView plus toMenu back: the browser jumps to its old scroll spot.
- Left on beta on purpose: 70 newer table kits (kits/*.js and their KIT_VER stamps), marquee.html, the ESP link in the Ghostbusters kit, noindex, empty sw.js.
- Kept from live: the visit counter in games/table.js. So table.js and its ?v= differ from beta.
- Not done from the review: films in odd aisles, Christmas films with no aisle out of season, more Aussie films and local titles in search, the counter layout on computers, titles on tapes when posters fail, streaming line in Watch both, Spin again keeping the mood.
- The play-test bot says "http 404 card.webp" on live: false alarm, it blocks kits.reeldinner.com itself.
- Roll back: main bbf81e4e, then Publish site.

## 1 Jan 2027: 45 more table kits are LIVE (main 44f93ff5 to 5e17b5bf)
- DEPLOYED on Josh's go (about 9:40am Brisbane). Publish site run 53056672989 passed. Every kit file and all 945 pictures match, no noindex, live sw mns-869ba3b3, films.js?v=fe9e0777. 149 kits live.
- All 45 passed check-kits on this branch, five were run again on reeldinner.com. No test print, no real iPhone test.
- Still on beta only: 17 old layout kits, the ten with a menu for a showpiece, and the best eight. Kit sources and notes: branch wip/kits-next100, end of docs/KITS-IN-BULK.md.
- Then main a930ab9b, Publish site run 53057426226 passed: the stitched M on the Braveheart cloth read as an N. Live sw mns-8cb4a9b9. Fixed on beta (802ae87) and the kits repo (4fced91) too.
- Roll back: main 44f93ff5, then Publish site.

## 1 Jan 2027: 9 more table kits are LIVE (main 73836fce to cb291a51)
- DEPLOYED on Josh's go (about noon Brisbane). Publish site run 53073009368 passed. The sixth nine: City Slickers, Commando, Demolition Man, Face/Off, Fletch, The Godfather Part II, The Incredibles, Iron Man, Kindergarten Cop. Every kit file and all 189 pictures match, no noindex, live sw mns-d2974b56, films.js?v=d71e7b17. 158 kits live.
- All nine passed check-kits on this build, three were run again on reeldinner.com. No test print, no real iPhone test.
- Still on beta only (26): eight old layout kits, the ten with a menu for a showpiece, and the best eight.
- Roll back: main 73836fce, then Publish site.

## 1 Jan 2027: the last 8 old layout kits are LIVE (main ee348b8e to 36f21148)
- DEPLOYED on Josh's go (12:40pm Brisbane). Publish site run 53077515362 passed. Kung Fu Panda, Leon, Lethal Weapon 2, The Mask, Police Academy, The Rock, Rush Hour, WALL-E. films.js, all 8 kit files and all 168 pictures match, no noindex, live sw mns-30678b9a, films.js?v=9f937656. 166 kits live.
- All eight passed check-kits on this build, four were run again on reeldinner.com. 43 site tests passed (dialogs test not run). No test print, no real iPhone test.
- Still on beta only (18): the ten with a menu for a showpiece, and the best eight.
- Roll back: main ee348b8e, then Publish site.

## 1 Jan 2027: 10 more table kits are LIVE (main d49c6a18 to de670923)
- DEPLOYED on Josh's go (1 Jan, afternoon Brisbane). Publish site run 53084091861 passed. Hook, The Princess Diaries, Space Jam, The Nutty Professor, Three Amigos!, Short Circuit, Romancing the Stone, Talladega Nights, Nacho Libre, Willow. films.js, all 10 kit files and all 210 pictures match, no noindex, live sw mns-211791d3, films.js?v=69d5f9b5. 176 kits live.
- All ten passed check-kits on this build, four were run again on reeldinner.com. 43 site tests passed (dialogs test not run). No test print, no real iPhone test.
- To check a live build on a local port, link assets/kits to the kits repo, or every kit fails with 404 pictures.
- Still on beta only (8): the best eight.
- Roll back: main d49c6a18, then Publish site.
