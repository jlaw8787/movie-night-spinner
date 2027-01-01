# Galaxy Video: aisles and search (1 Jan 2027)

- Aisles come from scripts/build-aisles.py: TMDB genre first, then SHELF, the hand list of where a customer would walk to. A new film in the wrong aisle goes in SHELF. Series stay together (tests/video-store.test.cjs).
- Around the world is now Aussie and Kiwi. Holiday is now Christmas. fixAisles in app.js moves old rental counts to the new names.
- Christmas has an aisle at the back all year. It steps aside while a Christmas shelf is on out the front (July, and 1 November to 26 December).
- Local titles are FILM_AKA in app.js (Flying High! finds Airplane!). Exact words only, no near misses.
- Search groups in data/search-terms.json can name films (f) and leave films out (no): aussie, made in australia, kiwi. Run build-data after a change.
- Counter on computers: .gx-desk and .gx-counter-dlg in index.html, 900px and up. 900 to 1180 stacks the card details under the card.
- New Aussie films need a menu, kit and game each. None were added here.
