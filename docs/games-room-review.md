# Games room review, 31 Dec 2026 (beta 497bd1b99)

## Josh's comments (3:46pm)
1. It looks like it doesn't fit.
2. It has movie theme stuff but isn't tied to the movie poster.
3. It isn't highlighted that these are movie games.
4. It doesn't feel like you can access the full library.
5. His idea: a rotating carousel of the movies at the top, with "Play movie games" or similar.
6. There have to be better options.
Earlier the same day he also rejected the plain poster grid.

## Six reviewers (Claude agents, not real people). Scores out of 10
| | First timer | Art director | App designer | Game host | Film fan | Sceptic | Average |
|---|---|---|---|---|---|---|---|
| First impression | 5 | 5 | 6 | 6 | 5 | 6 | 5.5 |
| Says movie games in 3 seconds | 3 | 3 | 3 | 3 | 3 | 3 | 3.0 |
| Fits the site | 4 | 4 | 4 | 4 | 4 | 4 | 4.0 |
| Finding a game | 5 | 6 | 5 | 4 | 5 | 5 | 5.0 |
| Feels like a big library | 4 | 4 | 4 | 4 | 4 | 5 | 4.2 |
| Fun and nostalgia | 6 | 5 | 6 | 5 | 4 | 5 | 5.2 |
| Overall | 5 | 5 | 5 | 5 | 4 | 5 | 4.8 |
Five scored before reading Josh's comments. The app designer had seen them.

## All six said
- No film in sight. "Deal me in" says poker and the cards read as paperwork. Main fault.
- 154 is never stated and the games sit behind nine closed bands.
- Flat red and paper don't match the Box office or Candy bar.
- Carousel: right for the top, not for browsing 154. No constant spin (it moves as you go to tap). One turn on arrival, then the thumb drives.
- Poster in front, its game card sliding out from behind. Posters alone is the grid he rejected. Cards alone look like forms.

## Keep
Game cards (as the second picture), one-line pitches, player buttons, the kinds of fun as filters, Surprise me.

## Faults to fix
1. The player buttons check fewest players only. Two player games get dealt to bigger groups: contraband, dice-baseball, dig-at-tanis, gopher-holes, heat-vision, jungle-run, multiply, storm-duel, ten-foods, twenty-questions (read from their rules, check each).
2. Player buttons only change the deal, not the library below.
3. In the Games room the top search bar finds films, not games: "Jaws" leaves for the menu, "Beach bingo" finds nothing.
4. The "or more to play" line is hidden on short phones.
5. About 8.6 seconds for the three cards on a slow connection (1.6 Mbps test).

## Agreed concept to mock up next, "Play the movie"
Dark cinema room with gold glow. "PLAY THE MOVIE", "154 movie games, each made for one film". Big poster ring, about 10 famous films, one turn then stops. The game card slides out from behind the front poster. Game name, film, one line, Play, Surprise me. Below: every game as poster plus card, players and kind of fun as filters that change the lot, one search for games. Slim "Got a code?" row.
Biggest risk (all six): it looks like Box office again, or the rejected grid. The card, the game name and the word Play have to carry it.
Host's extra: filters for before, during or after, quiet or loud, and length. Needs tagging on every game first.

Status (31 Dec 2026): Josh said build it. Built and tested on beta only, commit 2eafce458, 164 games. Not on live, waiting for his deploy word.
Faults 1, 2 and 3 are fixed. Fault 4: the fewest players line under the front film is still hidden on phones under 735px high, but the tiles say "3 or more", "4 or more" or "Just for two", and Surprise me follows the players button. Fault 5: the wall uses small cards (card-s.webp, about 6 KB each), slow connection not timed again.
New game checklist: add its page name to one BANDS line in games-room.js (and ONE, THREE, FOUR or PAIR if needed), add card.webp (480 wide) and card-s.webp (200 wide) to the kits repo.
Going live needs: games-room.js, no noindex, live's own sw.js, tests updated, node scripts/build-data.cjs.
Not done: before, during or after filters. The 60 games added after the first 104 have not been played through. No real iPhone test.
