# Games play-test, 31 Dec 2026 (beta 9cd03300, NOT live). Second round further down

Played start to finish by a bot at phone size: the 60 games after the first 104, plus the ten batch 18 games. One phone (4, 5 and 7 players, 320 and 390 wide) and four joined phones, with a reload, clashing taps, Play again and a player walking out. 70 of 70 clean on one phone, all 70 clean on four phones. 18 of them played again on beta.reeldinner.com with the real table service. No real iPhone and no real people yet.

## Fixed (all on beta)
- A player leaving on their turn froze the table. Now: "Josh has left. Go on without Josh." Same after 20 seconds of a quiet phone. Late arrivals are told they are in from the next game and dealt in on Play again.
- Every table's first game dealt the same cards. Each table now starts on its own number.
- The shuffle lost its low bits. With four players the replicant was always the first player, Real or Rekall was always real, Coat Check's right answer was always the bottom button, Mission Fix only gave a sock.
- Straight Face paid the person who laughed. What Am I did not pay when nobody guessed. The rat saw the place before guessing.
- Show the answer stayed open into the next question on a second phone (Before or After, LA or Hong Kong, Hero or Villain, Then or Now).
- Carpet Ride, Rope Team, Stack Training skipped a player after someone went out.
- Buy or Sell and Island Time lost a tap when two phones tapped together.
- Heat Vision and Gopher Holes never started if a third phone joined.
- Everybody gets the same number of turns with five or more players.
- Coat Check start screen said undefined. Names are always shown as text.

## Rules for every new game (games/table.js does the work)
- In RDTable({...}) put dealt:true and wait:T=>the seat whose turn it is. Add skip if passing a turn is more than the next number up. duel:true,max:2 for a game for exactly two.
- Shuffle with RDTable.mix(x) or T.deal(n, i, k). Never x*1103515245+12345.
- Turns: T.even(players, 6, 10). Not Math.min(10, ...).
- Anything ticked or opened on one phone (T.loc) needs clear:T=>the round number.
- T.set(fn, false, true) when each phone sets its own thing at the same moment.
- Read the how-to and the scoring side by side.

## All 174 replayed, 31 Dec 2026 night (beta a87bf773, NOT live)
One phone (4 players) and four joined phones, with a reload, clashing taps, Play again and a player walking out. The 21 fixed games also with 2, 3 and 5 phones. No game froze at the end of it. The bot always flags three that are fine: beach-bingo and esp have no last screen, whose-pet is a logic puzzle it cannot always solve.

Fixed on beta, all of these are faults on LIVE now:
- The 20 that froze when a player left on their turn. Dig at Tanis with a third phone. Names showing as code in fill-the-canister, jungle-run, hot-seat, combination, sorting-hat, dig-at-tanis.
- Stuck on separate phones, fine on one phone passed round: bad-jokes, dare-ladder, excellent-or-bogus, fact-or-bluff, hide-three, incident-report, sit-in-a-circle, take-it-literally, twelve-words, and with three or more phones battle-of-wits and ten-foods. The table only turns over when every phone has handed something in, and the ones with nothing to do never did. games/table.js now hands in a blank for them.
- Also froze when a player left: dream-job, say-it, the-order, trust-your-feelings, french-portrait, ligers, six-steps, and any game in rounds with needs.
- count-the-beat never wrote down who won a round, so it could not be won, and Dance again did nothing. aztec-gold ran out of numbers to call with four players and few coins. fifty-seconds broke on a reload.

More rules
- A game in rounds where only some players act: needs is enough, table.js does the blanks. If a later screen reads what a leaver never sent, add dead:(T,r)=>T.lost(seat,r) so the round is skipped.
- duel:true with watch:true shows the board to anybody watching. show:true is something else (moves are open to all).

## Run it again
scripts/playtest/srv.cjs (local copy of the table service, needs Postgres on /tmp/pgsock) and bot.cjs: node bot.cjs one|many list.txt outdir players. REAL=1 PX=1 ORIGIN=https://beta.reeldinner.com plays the real site.
The bot types, draws and knows the answers to the skill games. MAX=1500 sets the most taps, SEED changes the run.

## Fixes-only build for live, 31 Dec 2026 night
- The 104 live games on four phones: clean, bar the three the bot always flags. who-bears-it still froze when the last player to name somebody left, so it now has dealt, wait and skip. One bot run can miss a fault like this: use SEED to change who leaves and when, and run games with turns several times.
- combination, the-tangle and out-of-the-maze need MAX=1500.
