# Road to a professional app (owner: Josh)

The weekly background run works this list top down: ONE item per run, built on its own branch, never pushed live.
Status: TODO, BUILT (on branch, waiting for the owner), LIVE, ASK FIRST (needs the owner's call, the run skips it and lists it in the report), PARKED.
When an item goes live, the owner (or the session that pushed it) marks it LIVE with the commit.

## Rules for every run
- Read wip/HANDOVER.md first. Its owner rules apply (no em or en dashes, plain Australian English, no brands, no employer branding, lock the style).
- Nothing goes live. Never push to main, never merge. Push only the run's own branch: auto/YYYY-MM-DD-<short-name>, cut from main (owner's call, 23 Nov; wip/menu-polish is a stale copy).
- Before building, run every check on main and note anything already failing.
- After building, run every check again: node tests/*.test.cjs, wip/genre/lib/frontcheck.py, reviewfix.py, snackcheck.py, swcheck.py, seriessweep.py, and funcsweep.py when films, menus or the planner are touched. The item is only BUILT when all pass.
- Take before and after screenshots (phone 390x844 and desktop 1440x900) of anything visible.
- Keep it lean: at most 6 agents at once, one item per run, no rewrites of things that work.
- The report to the owner: what was built, the branch, check results, screenshots, anything that needs his call. Short, plain, no AI phrasing.

## The list (top is next)
1. LIVE (632fd084)  Walkthrough fixes 1, 2, 3, 6, 7 from wip/JOURNEY-FINDINGS.md. The rest of that file is folded into items 8, 9 and the ASK FIRST list.
2. BUILT (auto/2026-11-23-checks-on-push, cut from the old wip/menu-polish copy, so it needs redoing on main before it can go live)  Checks on every push: a GitHub Actions workflow that runs node tests/*.test.cjs on pushes to any branch (no deploy, no secrets). Fails loudly if a test breaks. Built as .github/workflows/checks.yml: node --check on every script, then every test (dialog test on the runner's Chrome), a red cross and a pass/fail list in the run summary if one breaks.
3. BUILT (auto/2026-11-30-accessibility)  Accessibility: WCAG 2.1 AA pass. Colour contrast, focus order and visible focus, labels on every control, dialogs trap focus, reduced motion respected, tap targets 44px on phone. Fix what fails. Scan on main (30 Nov): focus shows on all 442 tab stops, dialogs trap focus, labels and reduced motion already right, checkbox rows 44px tall. Fixed the four faults left: Find a film box is now a proper combobox (screen readers hear the highlighted film), shopping list aisles are labelled groups, the menu preview stops being a button on the Prep tab, Galaxy Video aisle chips back to cream signs (purple on the dark board read at 2:1), holiday "Until" line at full strength.
4. BUILT (auto/2026-12-07-phone-speed)  Speed on phones: measure first load on a mid phone profile (throttled), cut what is slow (image sizes, unused CSS and JS on first paint, font loading). Report before and after numbers. Measured 7 Dec on main (slow 4G, 150ms, 1.6 Mbps, CPU 4x slower, first visit, 390x844, median of 8 to 13 runs): front screen paints at 0.2s, wheel fully drawn 4.2s, Spin works 5.9s, about 1.6 MB. The page is held up by download size, not the phone: the main script is 287 KB zipped and shares the line with about 400 KB of pictures. Cut: the curtain drape picture (83 KB) now waits until the app has loaded (the curtains sit open off screen until then), so it no longer competes with the first screen. After: wheel fully drawn 3.97s (was 4.27), Spin works 5.6s (was 5.97). Fully loaded pages are pixel for pixel the same (phone and desktop). Checked and left alone: fonts are already one download each (a doubled font seen early on was the test tool turning the browser cache off); images are sized right for a 3x phone screen; fetch priority hints made no measurable change. Next big win needs Josh's call: shrinking the main script with a publish step (see the 7 Dec report).
5. BUILT (auto/2026-12-14-install-app)  Install like an app: manifest and icons checked, a proper offline page, a gentle "add to home screen" hint after a second visit, splash colours match. Manifest: id, en-AU, and separate round and full-bleed icons (the 512 badge already sits inside the safe zone, so it works as the masked Android icon; new assets/app/icon-512-round.png for everything else). Splash colours already matched the page (#0d0508 behind, #5a0f1f bar), left as is. Offline page: offline.html in the cinema colours, shown when a page was never saved (film menu pages, privacy, support) instead of the browser error; the home page still opens the saved app. Hint: from the second visit, at the box office only, after the welcome card and never over a pop-up. Chrome and Edge get an Add it button, iPhone Safari gets "Tap Share, then Add to Home Screen". Not now or Got it hides it for good on that device; never shows inside the phone app or once installed. Privacy page lists the two new things saved on the device.
6. TODO  Problem reports: a "Something not right?" link in Settings that copies a short report (page, film, device, last error) for the owner. No tracking, nothing sent without the user pressing it.
7. TODO  About and privacy page: what is saved on the device, what the member card syncs, the TMDB and JustWatch credits, how to clear everything.
8. TODO  Private review diary: after Mark as watched, stars and a short note for the film and for the menu; a "Your diary" view with history; synced on the member card. Private only.
9. TODO  Snacks on marathons and double features: their shopping lists carry the snack counter picks.
10. LIVE (c48dab3f) Suggested snacks per film: two "goes well with" picks from the snack counter on each film's menu view.
11. PARKED  Name and brand the store (sign, member card, rental slip). Owner picks the name. Oct 29: none of Reel Hungry Video, Overnighter Video, Rewind Video, Late Fee Video, Dinner & a Tape, Rewind & Dine, Credits & Crumbs, Reel Feast Video landed. Next time ask the feel first (local corner shop, big 90s chain, food pun). Stays "Video store" for now.
12. ASK FIRST  Sharing reviews with friends by link.
13. ASK FIRST  New films each month: a pipeline to add new releases with menus.
14. PARKED  Cost per head.
15. PARKED  Food safety pass on make-ahead hold times (owner: not needed).

## Focus group, Oct 29 (simulated, 41 personas weighted to 1,000; raw results in wip/focus-group/)
Headline: first impression 8.0, would use again 5.6, NPS -65, 58% reached their goal. The food is the gap, not the fun.
Biggest issues, waiting on the owner to order them into the list above:
- BUG: printed menu card, PDF and image ignore Vegetarian and No alcohol (only the prep sheet swaps). Confirmed.
- Diet and allergy settings beyond Vegetarian and No alcohol (halal, no pork, no beef, gluten, dairy, egg, nut, vegan), with allergen flags on dishes and snacks.
- Numbers: guests into double feature and marathon, steps scale, plurals and units, per-dish ingredient list, waiting vs cooking time.
- No preloaded film, Back stays in app, tabs land at the top. Printing (real Print, true A4, progress). Run sheet. Lazy night. Cost. Search. Missing films.
