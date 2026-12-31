# Games play-test, 31 Dec 2026 (beta 9cd03300, NOT live)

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

## Still open
- 20 of the first 104 freeze the same way when a player leaves on their turn. That is on LIVE now: anyone-can-cook, clap-it-back, crane-stance, dice-baseball, fill-the-canister, higher-lower, judgment-day, jungle-run, last-standing, mathletes, mother-says, multiply, objection, party-hangman, pull-a-face, quick-draw, sneak-up, speak-whale, twenty-one, twenty-questions. Each needs dealt and wait.
- dig-at-tanis (live) never starts if a third phone joins. Needs duel:true.
- fill-the-canister (live) shows a name as code if it has < in it.

## Run it again
scripts/playtest/srv.cjs (local copy of the table service, needs Postgres on /tmp/pgsock) and bot.cjs: node bot.cjs one|many list.txt outdir players. REAL=1 PX=1 ORIGIN=https://beta.reeldinner.com plays the real site.
