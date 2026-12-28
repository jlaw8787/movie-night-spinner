# Table kits in bulk: how it works (27 Dec 2026)

Josh lifted the hold on 27 Dec and asked for the layout set and five trial kits, beta only. Plan for him: the doc "Reel Dinner: bulk table kits plan", https://claude.ai/artifact/JSNsgi79CccSYPRmVJCdDp

## The maker
- scripts/kits/lib/kit.py: paper, ink, stills, tape, pens, stamps, slips, the black only version, and the fixed parts of the place card, game card and invite pages. A film draws in about 18 seconds.
- scripts/kits/films/<film>.py: one film. Its cast and secret jobs, door(), show() (the showpiece), front() and back() of a place card, card() for the game, invite(), and META for the words on the tick list. Samples in films/samples/.
- lib/setup.sh <repo> (from an empty folder) fetches scans, fonts and the stills the film scripts name. lib/make.sh <repo> <film> <work folder> draws. Then, from the w-<film> folder, PYTHONPATH=. python3 lib/pack.py <repo> <film> puts it on the site and writes kits/<key>.js from lib/kit-template.js. Then node scripts/build-data.cjs.
- Never edit a generated kits/<key>.js by hand. Pulp Fiction, Point Break, Office Space and Transformers are hand made and are not touched by any of this.
- scripts/check-kits.cjs drives every generated kit on a phone sized screen: seven names, colour, low ink, vegetarian with no alcohol, six invites, and the real Save PDF button. MNS_SITE=https://beta.reeldinner.com runs it on beta. SHOTS=<folder> keeps pictures.

## Rules
- Game cards: leave at least 540 wide (page units) for the dish names, so DISH w is 540 or more and nothing else is drawn there (Josh, 28 Dec, after Fight Club, Happy Gilmore and Reservoir Dogs cut names off).
- Keep the alcohol on game cards (Josh, 28 Dec). Don't reorder ORDER to skip drinks.
- Josh passed the trial (27 Dec) but noticed the kits are similar. The likeness is in the bones: place cards with the photo on one side and the name on the other, a colour band across the top of every game card, the same two food lines at the foot. Vary those in the next batch. Never go more alike than the trial five.
- The showpiece is drawn from scratch every time and never shared. Each film's place card front is its own design too.
- Games so far: tick list (Office Space, Transformers), call it before it happens (Lebowski), bingo with six different cards (Jaws), yes or no bets with answers upside down (Dumb and Dumber), mind reading (Ghostbusters), guess the count (Groundhog Day). Don't use the same one twice in a row in a batch, and reword nothing: new moments every time.
- Batch one games (28 Dec): number the moments in order (Back to the Future), who gets home or gets eaten (Jurassic Park), which burglar gets which trap (Home Alone), coins worth 1 to 3 (Goonies), climb a tower (Die Hard), fill in a sick note and read it out (Ferris), a real maze (Shining), vote for people at the table (Grease), two cups and a coin (Princess Bride).
- Batch one place cards: time circuit rows, photo strip on top, round photo, full picture with a torn slip, visitor pass, tilted print, arch, pennant, shield. Food scores: speeds, eggs, pizza slices, coins, signal bars, school grades, hexagons, records, shields.
- Batch two games (28 Dec): who said it first, real lines (Matrix), draw the guest opposite and add things (Titanic), collect six phone parts (E.T.), radar: pick three targets (Top Gun), two truths and a lie (Breakfast Club), get others to say your secret word three times (Beetlejuice), number the crew in order with a fold under answer strip (Alien), label the place setting (Pretty Woman), Kansas or Oz (Wizard of Oz).
- Batch two place cards: capsule photo (Matrix), luggage tag (Titanic), trick or treat bag (E.T.), call sign with leather patch (Top Gun), pink detention slip (Breakfast Club), headstone (Beetlejuice), hypersleep pod window (Alien), brass room key (Pretty Woman), signpost arrow (Oz). Food scores: pills, lifebuoys, glowing fingers, Gs, Saturdays, stripes, power cells, pearls, hearts.
- Batch two invites: greenbar printout, wireless telegram, pizza order, transfer orders, lunch bag, mourning card, signal received, opera ticket, fortune teller card.
- Batch three games (28 Dec): two player dig grid, hide the Ark and snakes (Raiders), drop a coin on the trench target eyes shut (Star Wars), sealed offers for six prizes with 20 favours (Godfather), maths quiz where each card holds the other's answers (Mean Girls), three banned words for your partner (Elf), dots and boxes (Gremlins), count down to day 29 taking one to three (Terminator 2), score all 15 rounds like a judge (Rocky), five word ladders (Willy Wonka).
- Batch three place cards: map card with red travel line (Raiders), passage ticket with stub (Star Wars), wedding envelope with wax seal (Godfather), pink nice book page (Mean Girls), candy stripe nice list (Elf), pet carrier box with bars (Gremlins), red target found scan with corner brackets (Terminator 2), round card one to six (Rocky), golden ticket (Wonka). Food scores: golden idols, lightsabers, oranges, candy canes, syrup bottles, popcorn buckets, sunglasses, gloves, gobstoppers.
- Batch three invites: museum opening, hologram recording, wedding invitation, candy cane gram, snow globe, Christmas card, cassette tape, gym membership card, chocolate bar wrapper.
- Batch four games (28 Dec): guess your partner's sorting hat answers (Harry Potter), a ring hidden at the table, spot the bearer by their tells (Fellowship), eight anagrams with clues, answers upside down (Silence of the Lambs), Mother says, with twelve cabins to shade (Psycho), explain yourself: pick who to stop and argue it, the table votes (Men in Black), first clean shot: lowest number nobody else picked (Independence Day), count round the table, mambo on every three (Dirty Dancing), whatever, as if, totally: a hand game for two (Clueless), the stare down (Kill Bill).
- Batch four place cards: collectable wizard card (Harry Potter), elven leaf brooch with the photo cut in a leaf (Fellowship), case file with a paperclip (Lambs), mounted specimen with a brass plate (Psycho), black sunglasses with the photo in one lens (Men in Black), dog tag (Independence Day), dance card with its pencil (Dirty Dancing), teen magazine cover (Clueless), wooden sushi bar menu slat (Kill Bill). Food scores: snitches, mushrooms, fava beans, stuffed birds, worms, jets, watermelon slices, shopping bags, sushi.
- Batch four invites: owl post parcel tag, firework wrapper, meal tray card, do not disturb door hanger, plain white card on black, Fourth of July barbecue flyer, resort matchbook, school report card, boarding pass.
- Calls on batch five made without Josh: Reservoir Dogs' diner is not named (not confirmed), and Pedro's speech is not quoted.
- Invites so far: lane booking, postcard, black tie, small ad, calendar page, time circuit dial, tour ticket, delivery docket, map scrap, memo, note from a parent, hotel registration, drive-in ticket, sealed letter.
- Look at every still full size and check WHO is in it before naming anyone. Ghostbusters 25 is Ray, not Egon.
- Made-up lines never in quote marks. No official logos drawn (one that is in a still is fine).
- Low ink: kit.py turns blocks into outlines and all ink to black by itself. Lettering on a block uses p.on().

## Stills from the 28 Dec redo (posters and promo art, do not use)
- Back to the Future 0, 1, 39, 41, 50 to 52, 57 to 62, 69, 70, 73, 74, 98, 100, 106, 121, 122, 129, 131 to 147. Die Hard 64 to 74. Ferris 3, 8, 16, 26, 29, 32, 93 to 100. Grease 0, 1, 3, 6, 8, 10 to 13, 15 to 17, 42 to 50. Princess Bride 0, 1, 10, 13, 14, 29, 52, 77 to 83. The Shining 1, 5, 7, 16, 21 to 26, 28, 30, 32, 34, 36, 55, 58.

## Stills from batch two (posters, promo art, behind the scenes: do not use)
- The Matrix 3, 4, 8 to 12, 17, 19, 20, 24, 28, 29, 44 to 47, 104 to 113. Titanic 0, 4, 8, 31, 32, 34, 61, 64 (behind the scenes), 106, 107, 112, 114, 115, 151 to 164. E.T. 0, 3, 4, 6, 7, 10, 11, 14 to 19, 45 to 54, 56 to 78. Top Gun 0 to 2, 5, 6, 9 to 11, 14, 22, 46 to 53, 56 to 62, 85 to 123. The Breakfast Club 0 to 3, 5, 28, 31, 36 (behind the scenes), 41 to 49. Beetlejuice 1, 2, 4, 5, 10, 11, 21, 22, 34 to 36, 38, 40, 85 to 95. Alien 6, 25, 30, 41, 151, 155 to 166. Pretty Woman 0, 1, 4, 8 to 10, 18, 21, 23, 51 to 61. The Wizard of Oz 0 to 5, 7 to 12, 15 to 22, 24, 26 to 28, 33, 34, 36 to 39, 41, 42, 46 to 48, 51 to 59 (many are colourised publicity, not frames).
- Who is who: Top Gun 16 is Goose (left) and Maverick, 73 is Stinger at the desk. Alien 126 is Brett, 153 is Dallas, 134 is Parker. Oz 50 has all four at the gate, the best faces for Scarecrow, Tin Man and Lion. Titanic 46 is Cal, 74 has Ruth on the left.

## Stills from batch three (posters, promo art, behind the scenes: do not use)

- Raiders: 1 to 3, 5, 10 to 12, 14, 22, 27, 37, 38, 64, 66, 75 (Spielberg on set), 85 to 93. Belloq is still 6 right, Sallah still 24 left.
- Star Wars (1977): 0, 2, 3, 5 to 9, 11, 13 to 15, 17, 19 to 23, 25, 28, 31, 39, 40, 46, 47, 49, 66, 67, 73, 101 (on set), 102, 128 (lightsaber publicity), 129, 130 to 146. Han is still 121, crop 0.29 to 0.57.
- The Godfather: 0, 2, 5, 7, 8, 10, 11, 13, 16, 17, 19, 21, 22, 34 (on set), 63 to 81 (graphic portraits), 84, 112 to 140. Tom Hagen 85; Paulie and Mickey not used.
- Mean Girls: 0, 1, 3, 7, 9, 10, 15, 16, 21 to 26, 33, 35, 36, 70, 71, 73, 75, 77, 78, 102 to 118. 18 and 27 look posed, not used. Damian is 31 (hood and sunglasses).
- Elf: 0, 1, 2, 6, 9 to 11, 13, 14, 23 to 26, 30 to 32, 55 to 69. Still 34 is Santa, not Papa Elf.
- Gremlins: 10 to 12, 19, 23, 24, 29, 30, 33 to 36, 38, 40, 41, 45 to 48, 72, 84 to 107; 17, 42 and 81 look like publicity. Rand and Mr Wing are both from still 20.
- Terminator 2: 1 to 8, 11, 12, 14 (posed), 15 to 27, 30, 31, 38, 41, 42, 45, 46, 54 (James Cameron on set), 56, 57, 61 to 69.
- Rocky: 1, 2, 4 to 6, 11, 12, 18, 19, 56 to 66; 57 looks like publicity. Paulie left and Mickey right in still 28. Still 8 is not Paulie, not used.
- Willy Wonka: 2 to 8, 10, 12, 13, 17 and 36 (posed groups), 21, 22, 24, 26 (posed), 52 to 57. Grandparents named only as a group (still 28).

- Batch five games (28 Dec): the shrimp list, name a way to cook shrimp or you are out (Forrest Gump), the cut, take a share of 100 but the greediest gets nothing if it goes over (Goodfellas), a word search race (Fight Club), hide three details in a story, your partner names them (Reservoir Dogs), talk for fifty seconds without stopping or repeating (Speed), flick golf, nine holes round the table (Happy Gilmore), take it literally, answer with a straight face (Airplane!), ligers, name both animals in a real hybrid, then draw your own (Napoleon Dynamite), the tangle, trace which plug lights which bulb (Christmas Vacation).
- Batch five place cards: running race bib (Forrest), cash envelope (Goodfellas), HELLO my name is sticker (Fight Club), paint chip in your colour (Reservoir Dogs), speedometer with the photo in the dial (Speed), hockey jersey (Happy Gilmore), airline sick bag (Airplane!), student ID card (Napoleon), big Christmas bulb with the photo inside (Christmas Vacation). Food scores: shrimp, meatballs, soap bars, coffee cups, steering wheels, golf balls, fish, tater tots, light bulbs.
- Batch five invites: chocolate box lid, reserved table card, business card, diner napkin, bus transfer slip, tee time card, captain's announcement card, homemade flyer with tear-off tabs, Jelly of the Month Club certificate.
- Batch five food scores no longer always sit along the foot: Fight Club has them in a box at the top right, Reservoir Dogs in a box at the right, Speed on a dark panel.

## Stills from batch five (posters, promo art, behind the scenes, gore: do not use)

- Forrest Gump: 0, 1, 4 to 13, 18, 55, 57 to 71. Goodfellas: 1 to 3, 8, 10, 14, 15, 18, 19, 21, 29, 32 to 36, 60 to 78, 38 and 56 (Scorsese on set).
- Fight Club: 3, 12 to 15, 17 and 22 (on set), 20, 24, 26, 29, 34, 39, 49, 80 to 90. Fight and blood frames 9, 16, 33, 53 left out on purpose. Angel Face is still 19 right.
- Reservoir Dogs: 2, 6, 8, 17, 18, 20, 23, 25, 82 to 88 (posters and art). Blood left out on purpose: 9, 12 to 14, 22, 28, 31, 33, 35 to 38, 42, 44, 46, 56, 58, 64, 66, 77, 81. Not certain who 41 is. Mr Pink is 67 left, Joe Cabot 52 standing.
- Speed: 0, 2 to 4, 6, 7, 9 to 11, 14, 16, 32, 37, 59 to 69 (posters and publicity). Harry is 25 middle, Mac 22 left.
- Happy Gilmore: 0, 1, 6, 15, 46 to 54 (posters), 30 (looks like the director on set). Bob Barker is 4 left, Otto 22.
- Airplane!: 1, 3, 4, 9, 30, 40 to 50 (posters and titles). 13, 28 and 33 not used, not certain they are in the film. 35 has adult magazines on the rack.
- Napoleon Dynamite: 0, 1, 2, 4, 8, 74 to 82 (posed and posters), 56 (credits), 77. Not certain 20 is Uncle Rico, so he has no seat.
- Christmas Vacation: 0, 1, 4 to 6, 10, 11, 20, 21 (fan art), 35, 36 (animated titles), 75 to 83. 61 and 73 look posed. Aunt Bethany not used, not certain which still.

## The next 50 (picked 28 Dec 2026, Josh said "Next 50 kits"). Beta only until Josh says deploy.

Picked from the 1,000 for crowd-pleasers, 70s to 2000s, comedy, action and family, with enough real stills. Each line: script name, showpiece, then the planned game, place card, food score and invite. A planned idea can change if a fact in it turns out wrong; the doc is updated after each batch with what was built.

Batch six (wip/kits-batch6)
- coming, Coming to America (1988): McDowell's new staff handbook page. Barbershop debate, pick a side, score with the majority. Crown place card. Crowns. Royal proclamation invite.
- bhc, Beverly Hills Cop (1984): a Beverly Hills police complaint form about Axel Foley. Spot the difference, Detroit and Beverly Hills. Badge wallet place card. Bananas. Parking ticket invite.
- blues, The Blues Brothers (1980): Bob's Country Bunker bar tab. The order: add a dish and repeat the whole order. Licence plate place card. Slices of dry white toast. Church bulletin invite.
- ace, Ace Ventura: Pet Detective (1994): missing dolphin poster for Snowflake. Logic grid: whose pet is whose. Bone shaped pet tag. Paw prints. Landlord's no pets notice invite.
- big, Big (1988): the Zoltar fortune card. Wishes: everyone writes a wish, guess who wrote it. Toy shop price tag. Baby corn. Carnival prize tag invite.
- wayne, Wayne's World (1992): the cable access show running sheet. Categories with one letter. VHS tape spine. Donuts. TV guide listing invite.
- stand, Stand by Me (1986): the boys' supply list and pooled coins. Would you rather, campfire edition. Treehouse sign. Pine trees. Treehouse password slip invite.
- ptaa, Planes, Trains and Automobiles (1987): the car rental agreement. Quick draw, travel words. Motel room door. Shower curtain rings. Car hire key tag invite.
- anchor, Anchorman (2004): the evening news running order. Fill in the blank headlines. Teleprompter screen. Microphones. Weather report card invite.

Batch seven (wip/kits-batch7)
- toystory, Toy Story (1995): Pizza Planet kids' placemat. Moving day: study the toys, fold, list them. Boot sole with the name written on it. Little green aliens. Birthday party invite.
- shrek, Shrek (2001): Lord Farquaad's eviction notice to fairy tale creatures. Twenty questions, fairy tale characters. Onion cut in half. Onions. Scroll invite.
- nemo, Finding Nemo (2003): the Tank Gang's escape plan. Speak whale: guess the stretched out word. Seashell. Sea turtles. Dentist's appointment reminder for 42 Wallaby Way, Sydney.
- monsters, Monsters, Inc. (2001): the scare floor leaderboard. Push your luck dice, fill the scream canister. Closet door. Scream canisters. Sushi restaurant booking invite.
- lionking, The Lion King (1994): Timon and Pumbaa's bug menu. Knockout quiz, last one standing. Rock ledge. Grubs. Birth announcement invite.
- doubtfire, Mrs. Doubtfire (1993): the nanny job ad and her application. Describe it without saying it. Apron. Teacups. Tea party card invite.
- sandlot, The Sandlot (1993): the plan to get the ball back from the Beast. Dice baseball, nine innings. Baseball glove. S'mores. Ticket stub invite.
- jumanji, Jumanji (1995): Brantford missing boy notice for Alan Parrish, 1969. A jungle board game with dice. Game token. Jungle drums. Parrish Shoes pay slip invite.
- ratatouille, Ratatouille (2007): Anton Ego's review. Anyone can cook: build a dish from three random ingredients. Chef's hat. Cheese wedges. Gusteau's reservation card invite.

Batch eight (wip/kits-batch8)
- crusade, Indiana Jones and the Last Crusade (1989): Henry Jones's grail diary page. The stepping stones: spell the word, step only on its letters. Library card. Grails. Zeppelin ticket invite.
- pirates, Pirates of the Caribbean (2003): the Port Royal harbourmaster's mooring notice. Bluff with coins hidden in hands. Compass. Compasses. Message in a bottle invite.
- gladiator, Gladiator (2000): the games programme for the Colosseum. Food bracket, pick the winners. Wax tablet. Laurel wreaths. Entry token invite.
- lethal, Lethal Weapon (1987): Riggs's police psych evaluation. Guess the year. Birthday cake. Police badges. Murtaugh's 50th birthday invite.
- oceans, Ocean's Eleven (2001): the crew's job sheet. Higher or lower. Casino chip. Poker chips. Comp voucher invite.
- wick, John Wick (2014): the Continental's house rules card. Wink murder. Gold coin. Dog bones. Tailor's fitting card invite.
- spidey, Spider-Man (2002): Peter Parker's photo invoice to the Daily Bugle. Caption contest. Press pass. Webs. Photo assignment slip invite.
- batman, Batman (1989): the Smilex warning label. Bad jokes: if anyone smiles you score. Utility belt pouch. Bats. Gotham 200th anniversary parade notice invite.
- fifth, The Fifth Element (1997): the Fhloston Paradise prize letter. Rock, paper, scissors with four elements. Multipass. Stones. Flying noodle boat menu invite.

Batch nine (wip/kits-batch9)
- stepbros, Step Brothers (2008): the Prestige Worldwide business plan. Six things in common in two minutes. Drum kit. Bunk beds. Catalina Wine Mixer invite.
- superbad, Superbad (2007): the party shopping list. Hangman, party words. Locker door. Red cups. Note in a locker invite.
- hangover, The Hangover (2009): the morning after checklist. Twenty-one against the house. Hotel wristband. Tigers. Wedding chapel card invite.
- zoolander, Zoolander (2001): the brochure for the Center for Kids Who Can't Read Good. Pull a face, the table names it. Model's comp card. Orange mocha frappuccinos. Day spa voucher invite.
- sor, School of Rock (2003): the band roles chart on the blackboard. Clap it back, the pattern grows. Gold star. Guitar picks. Field trip permission slip invite.
- dodgeball, Dodgeball (2004): the tournament entry form. The hot seat, dodge three questions. Dodgeball. Wrenches. Tournament ticket invite.
- hotfuzz, Hot Fuzz (2007): Sandford's Village of the Year entry form. Incident report: fill in a crime, the table names the culprit. Police notebook page. Swans. Village fete programme invite.
- shaun, Shaun of the Dead (2004): The Winchester's bar tab. Pub quiz. Beer mat. Cricket bats. Note on the fridge invite.
- mtp, Meet the Parents (2000): the lie detector report. Dream job: guess your partner's in three tries. Cat collar tag. Cats. Wedding RSVP invite.

Batch ten (wip/kits-batch10)
- whms, When Harry Met Sally (1989): the deli order docket. Rank ten foods, compare with your partner. Deli ticket number. Pecan pies. New Year's Eve party invite.
- notting, Notting Hill (1999): the travel bookshop receipt. The last brownie: saddest story wins it. Blue door. Brownies. Press junket schedule invite.
- legally, Legally Blonde (2001): Elle's Harvard application on pink paper. Objection: argue, object, the judge rules. Pink business card. Chihuahuas. Sorority invitation.
- prada, The Devil Wears Prada (2006): Miranda's errands list. Real paint colour name or made up. Coffee cup sleeve. Stilettos. Garment rack tag invite.
- karate, The Karate Kid (1984): Mr Miyagi's chores list. Crane stance: answer questions on one leg. Headband. Bonsai trees. Tournament entry slip invite.
- footloose, Footloose (1984): the town ordinance on dancing. Six steps: link two films through their actors. Tractor. Dancing shoes. Prom ticket invite.
- shawshank, The Shawshank Redemption (1994): Andy's letters asking for library money. Contraband: a trading game. Prison number card. Rock hammers. Prison library card invite.
- croc, Crocodile Dundee (1986): the Walkabout Creek pub tab. Bush fact or bluff. Hat band with crocodile teeth. Crocodiles. Newspaper clipping invite.
- xmasstory, A Christmas Story (1983): Ralphie's theme, marked. Dare ladder. Leg lamp. Leg lamps. Secret decoder message invite.

Batch eleven, five kits (wip/kits-batch11)
- spaceballs, Spaceballs (1987): the canned air label. Guess the combination, five digits. Helmet. Cans of air. Merchandise price tag invite.
- galaxy, Galaxy Quest (1999): the fan convention schedule. Find someone who. Fan club badge. Ray guns. Fan club newsletter invite.
- billted, Bill and Ted's Excellent Adventure (1989): the history report marking sheet. Excellent or bogus: history true or false. Phone booth. Air guitars. Phone booth dial card invite.
- tmnt, Teenage Mutant Ninja Turtles (1990): the pizza order docket for the sewer. Sneak up: grandmother's footsteps. Mask strip. Throwing stars. Pizza box lid invite.
- chef, Chef (2014): the El Jefe food truck menu. Twelve word review, guess the dish. Knife roll. Cuban sandwiches. Food truck order ticket invite.

## Batch six as built (28 Dec, wip/kits-batch6)
- Games: barbershop debate, score with the majority (Coming to America), spot eight differences, Detroit or Beverly Hills (Beverly Hills Cop), the order: repeat it and add a dish (Blues Brothers), logic grid, whose pet is whose (Ace Ventura), wishes, guess who wrote it (Big), categories with one letter (Wayne's World), would you rather, guess your partner too (Stand by Me), quick draw, travel words (Planes, Trains), fill in the blank headlines (Anchorman).
- Place cards: purple card with a crown and an oval jewel photo, open badge wallet, Illinois licence plate, bone shaped pet tag, manila toy shop price tag, VHS tape label, treehouse members only sign, motel room door, teleprompter with a camera monitor. Food scores: crowns, bananas, slices of dry white toast, paw prints, baby corn, donuts, pine trees, shower curtain rings, microphones. Score boxes sit top, foot, mid card and as a lower third, not all along the foot.
- Invites: royal proclamation, parking violation notice, church bulletin, landlord's no pets notice, carnival prize tag, TV listings page, treehouse password slip, car hire key tag, weather report card.
- Real quotes used, checked: "My buns have no seeds." (Coming to America), "You stay classy, San Diego." and "I love lamp." (Anchorman). "Four fried chickens and a Coke" and "dry white toast" start the Blues Brothers order. The Blues Brothers $200 band fee is drawn as numbers only, not quoted.
- Stills not to use. Coming to America: 0 to 3, 9, 11, 12, 15, 16, 25, 26, 28 to 31 (posters, promo), 4, 6, 27 (posed). Not certain who the women in 22 to 24 are. Beverly Hills Cop: 0, 2, 9 to 11, 13, 31 to 36 (posters), 1, 4, 8, 15 (publicity), 22 (blood). Blues Brothers: 3 to 5, 28, 34 to 41 (posters, titles), 0, 12, 15, 16, 9, 26 (posed), 10, 11 (retouched). Ace Ventura: 0, 1, 10, 41 to 51 (posters), 9, 14 (posed). Big: 0, 1, 6, 7, 10, 11, 13, 18, 32 to 39 (posters), 17 (behind the scenes), 28 (title lettering). Wayne's World: 1 to 3, 7, 9, 34, 36, 38, 39 (posters), 0, 19 (posed), 33 (subtitles), 20, 21, 25, 37 (close-up brand logos). Planes, Trains: 0 to 2, 4, 8, 12, 15, 19, 23, 46, 48, 49, 51 to 55 (posters), 3, 11, 13 (publicity). Anchorman: 0, 2, 4, 6, 8, 22, 30 to 36 (posters), 1, 18, 28 (publicity), 7, 13 (weapons). Stand by Me: posters not listed in full; check before use.
- Who is who. Coming to America: Lisa 8 right, Semmi 10 left, Maurice 17 right, Imani 20 left, the King 7, 13, 14, 19. Beverly Hills Cop: Taggart 29 left, Rosewood 21 right, Axel, Jenny and Billy 12 and 30. Blues Brothers: Jake 6 right, Elwood 23 right, Mrs Murphy 24, Sister Mary Stigmata 13 right, Mystery Woman 31, Matt Murphy 33. Ace: Ace 2, Melissa 7, Camp 34 middle, Einhorn 20, Shickadance 33 left. Big: Josh 14, young Josh 20 right, Billy 30, MacMillan 31 left and 15, Zoltar 5. Wayne's World: Wayne 10, Garth 14, Benjamin 13 left, Cassandra 13 right, Glen 26. Stand by Me: Gordie 47 left, Chris 49, Teddy 8, Vern 25, Ace 46. Planes, Trains: taxi racer 20, rental agent 41, trooper 34 right. Anchorman: 12 left to right Fantana, Champ, Ron, Veronica, Brick; Baxter 10; Wes Mantooth 26; not certain who is in 27.

## Batch seven as built (28 Dec, wip/kits-batch7)
- Games: moving day, study fifteen boxes, fold, list them (Toy Story), twenty questions, fairy tale characters (Shrek), speak whale, say it stretched, partner guesses (Finding Nemo), fill the canister, push your luck with one die (Monsters, Inc.), last one standing knockout quiz (Lion King), say it without saying it (Mrs. Doubtfire), dice baseball, nine innings (Sandlot), the jungle run, a 40 square board (Jumanji), anyone can cook, roll three lists, partner scores like Ego (Ratatouille).
- Place cards: boot sole, onion cut in half, scallop shell, closet door in its station, rock ledge with the photo as the sun, apron across the whole card (name on the skirt), baseball glove, carved game token, chef's hat. Food scores: little green aliens, onions, sea turtles, scream canisters, grubs, teacups, s'mores, jungle drums, cheese wedges.
- Invites: birthday party invite, scroll summons to the swamp, dentist's appointment reminder (42 Wallaby Way, Sydney), Harryhausen's sushi reservation, royal birth announcement, scalloped tea party card, admit one night game ticket, Parrish Shoes pay envelope, Gusteau's reservation card.
- Real quotes used: "I'm watching you, Wazowski. Always watching. Always." (Monsters, Inc.), "Everything the light touches is our kingdom." and "Slimy, yet satisfying." (Lion King), "Not everyone can become a great artist, but a great artist can come from anywhere." and "Anyone can cook." (Ratatouille).
- Stills not to use. Toy Story: many later stills look like promo renders; used 66, 24, 70, 6, 72, 12, 17, 34, 13, 54, 29, 42. Shrek: 1, 7, 11, 12, 55 to 57, 65 (key art), 2, 3, 8, 13, 17 to 19, 24, 26, 27, 36, 46 (renders), 9, 21, 44 (line-ups), 23 (framed art), 54, 58 to 71 (posters), 25 (not certain who), 29 (bare chested). Finding Nemo: 34 to 43 (posters), 2, 4, 9, 11, 14, 17 to 19, 25, 27 (key art), 0, 6 (promo paintings), 5, 8, 16 (posed). Monsters, Inc.: 0, 1, 3, 9, 10, 12, 13, 16, 27 to 29, 72, 73, 75 to 77, 79 to 85 (posters), 4, 6, 15, 21, 26 (composites), 32, 70. Lion King: 1 to 7, 10, 12 to 17, 25 to 28, 42, 44 to 58 (posters, painted promo), 0, 43, 32 (not certain). Mrs. Doubtfire: 0, 3, 4, 6 to 8, 11, 35 to 44 (posters), 2, 5, 9, 12 (publicity), 1 (darkened copy), 15 (rude gesture), 31 (shirtless). Sandlot: 0, 1, 5, 12, 13, 16, 18, 22, 24 to 26 (posed), 28 to 56 (posters, art), 21, 23, 27, 33 (promo copies of 2). Jumanji: 0, 1, 3, 4, 11, 13, 17, 22, 25, 32, 43 to 48 (posters), 23 (composite), 9, 12, 24 (publicity). Ratatouille: 0, 3, 4, 8, 9, 14, 20, 21, 25, 30, 36, 38 to 40, 59, 67 (renders), 69 to 83 (posters), 1, 31, 37, 66 (maybe renders).
- Who is who. Shrek: Shrek 37, Donkey 42 left, Fiona 50, Farquaad only tiny in 6, Dragon 5. Nemo: Marlin 24 right, Nemo 30 left, Dory 13, Bruce 20 right, Gill 7, Crush 33. Monsters: Sulley 8, Mike 36, Boo 34 and 38, Randall 25, Celia 51, Fungus 50 right; no still of Roz. Lion King: cub Simba 18 left, cub Nala 18 middle, Zazu 18 right, Mufasa 23, Scar 39 and 21, Timon 37 top right, Pumbaa 34, Rafiki 41 middle. Doubtfire: nanny 13, 14, 29, Daniel 21, Miranda 20 right, Natalie 20 left, Stu 19, Frank 22 right, Jack 22 left, Lydia 28 left, Chris 28 right, Lundy 30 left. Sandlot: Benny 19, 11, 20, Squints 2 lower left, Hercules 9; Ham not certain. Jumanji: adult Alan 6, 29, 33 left, young Alan 20 right, young Sarah 20 left, Sarah 2 and 16 right, Peter 35 left, Carl 33 right, lion 38; Van Pelt not certain. Ratatouille: Remy 51 and 15, Linguini 29 right, Colette 44, Ego 17 middle, Skinner 32 right, Django 46 right.
- Maker notes: p.block(x0,y0,x1,y1,col,r,op) takes opacity as its seventh number, so a stray 0 there hides the block. In the black only version p.draw turns every colour to toner, so guard white fills with if not p.low.

## Batch eight as built (28 Dec, wip/kits-batch8)
- Games: the stepping stones, a letter grid with one path per word (Last Crusade), Aztec gold, hide nought to three coins and guess the total (Pirates), the food bracket (Gladiator), guess the year, three for spot on (Lethal Weapon), higher or lower with a deck, bank your chips (Ocean's Eleven), the wink, wink murder with a deck (John Wick), caption contest (Spider-Man), bad jokes, a smile scores (Batman), four elements, rock paper scissors with a fifth (Fifth Element).
- Place cards: library borrower's card, round brass frame with a compass, beeswax tablet, birthday cake, casino chip, photo bleed with a gold coin over it, Daily Bugle press pass, utility belt pouch, multipass. Food scores: grails, compasses, laurel wreaths, police badges, poker chips, dog bones, webs, bats, element stones.
- Invites: airship passage ticket, message in a bottle, round tessera, 50th birthday with the photo in the digits, comp voucher, garage work order (the tailor is from Chapter 2, so not used), photo assignment slip, City of Gotham parade notice, flying noodle boat menu.
- Real quote used: "Are you not entertained?" (Gladiator). Lethal Weapon is set at Christmas but the film gives no year, so the kit says Christmas week, not 1987.
- Stills not to use. Last Crusade: posters not listed in full; used 15, 19, 27 to 29, 32, 38 to 40, 43, 45, 54, 59. Pirates: posters not listed in full; 21, 34 (posed), 13 (cleavage). Gladiator: 2, 4 to 7, 9, 12, 13, 15 to 18, 21, 23, 24, 33, 35, 37, 40, 42 to 44, 52, 54, 57, 58, 63, 64, 67 to 81 (posters, promo, fan edit), 14, 25 (retouched), 26, 31 (blood). Lethal Weapon: 0, 1, 3 to 6, 10, 13, 21 to 28 (posters), 2, 9, 12, 14, 16, 18, 20 (guns aimed, torture). Ocean's Eleven: 0 to 5, 7, 12, 17, 19, 35, 51, 53 to 66 (posters, line-ups), 6, 14, 26 (posed), 39 (crew), 29 (composite). John Wick: 2, 8, 11, 19, 26, 44 to 46, 51 to 61 (posters), 0, 3, 4, 7, 9, 10, 18, 20, 32 (promo), 5, 6, 13, 29, 31, 47 (weapons), 34, 39, 25 (captive), 38 (shirtless), 21, 22 (composites), 23, 49 (dancers), 35, 40 (funeral). Batman: 1, 4, 5, 13, 16, 21, 24, 37, 42, 44, 97 to 112 (posters, logos), 0, 2, 3, 7, 8, 12, 14, 18, 23, 96 (posed), 82, 84, 87, 88, 90 (blood, bodies), 10, 54 (guns). Fifth Element: 0, 3, 4, 6, 9 to 16, 21, 31, 45 to 52 (posters), 1, 7, 19, 20, 29 (bandage costume), 22, 24, 43 (blood), 41 (outfits), 26, 40 (guns). Spider-Man: posters not listed in full.
- Who is who. Last Crusade: Indy 19 left, Henry 19 right, Sallah 28 left, Marcus 28 right, Elsa 15 right, Grail Knight 27. Pirates: Jack 78, Will 28 left, Elizabeth 28 right, 12, 43, Barbossa 20 left, 35, 37, Gibbs 3 right. Gladiator: Commodus 22, 27, 28, 30, Lucilla 66, Hagen, Juba, Maximus 38 left to right, Marcus Aurelius 53 left; no still of Proximo. Lethal Weapon: Riggs 11, 15, Murtaugh 17 left. Ocean's: Danny 13, Rusty 36, Linus 9 left, Tess 42, Benedict 20 left, Saul 20 right, Reuben 44, Frank 48 left, Malloys 10. John Wick: John 12, 14 to 16, Viggo 28, Iosef 27, Daisy 1 and 33; no usable Winston, Charon or Aurelio. Spider-Man: Peter 60, MJ 19, Norman 85, Harry 75, May 73 right, Ben 73 left. Batman: Batman 38, Joker 68, Vicki 35, Bruce 69, Dent 45 at the podium, Gordon 45 bottom right, Bob 39 right. Fifth Element: Korben 28, Leeloo 42 centre, Cornelius 42 right, Ruby Rhod 34, 35, Zorg 23, 25, Munro 8 middle.
- Maker note: wt= takes one number, e.g. wt=700. A tuple crashes.

## Batch nine as built (28 Dec, wip/kits-batch9)
- Games: six things in common in two minutes (Step Brothers), hangman with a cup tower (Superbad), twenty-one against the house with one die (Hangover), pull a face, twelve looks (Zoolander), clap it back, the pattern grows (School of Rock), the hot seat, dodge three questions (Dodgeball), incident report, the table names the culprit (Hot Fuzz), pub quiz, answers upside down (Shaun), dream job, three guesses (Meet the Parents).
- Place cards: bass drum, steel locker door, coloured hotel wristband, model's comp card, gold star on an exercise book page, red dodgeball, police pocket notebook page, beer mat, cat collar with a round tag. Food scores: bunk beds, red cups, tigers, orange mocha frappuccinos, guitar picks, wrenches, swans, cricket bats, cats.
- Invites: Catalina Wine Mixer, note in a locker, wedding chapel card, day spa voucher, field trip permission slip, admit one ticket to the final, summer fete programme, note on the fridge, reply card.
- Real quotes used: "Did we just become best friends?" (Step Brothers), "What is this? A center for ants?" (Zoolander), "If you can dodge a wrench, you can dodge a ball." (Dodgeball), "How's that for a slice of fried gold?" (Shaun). Not confirmed, so not used as a quote: "We could get a round in" (Shaun door now says Your round, I think.). R rated comedies kept clean: no sexual, drug or roofie jokes, no ID card drawn for Superbad.
- Stills not to use. Step Brothers: 0, 3 to 5, 13, 17, 19, 23, 25, 27 to 32; not certain who is in 2 or 24. Superbad: 0, 2, 3, 7, 14 to 17, 23 to 25 (posters, posed), 5 (the ID), 26 (gun), 12 (shirtless, faces only), 10 (copy of 9). Hangover: 0 to 9, 11, 12, 14, 16, 27 to 36, 17, 18 (very dark). Zoolander: 1 to 3, 6, 11, 14, 36 to 39 (posters), 19 (shirtless advert), 25 (funeral), 34 (gun), 35 (cleavage), 5, 8, 9, 13 (copies of 0). School of Rock: 1, 2, 4, 6, 10, 13, 21, 23 to 31, 20 (shirtless), 3, 18, 19 (copies). Dodgeball: 0, 2, 4, 8, 10 to 13, 19, 20, 14 (bare belly), 15 (Pepsi cup), 17 (Kate face crop only), 16 (crop above the ESPN 8 desk); not certain who 5 is. Hot Fuzz and Shaun: posters not listed in full; Shaun 16 and 46 have blood. Meet the Parents: 0, 1, 5, 7, 10, 17 to 21 (promo on white), 4, 8, 9, 13 (posed).
- Who is who. Step Brothers: Brennan 11, Dale 18, Robert 12 middle, Nancy 7 right. Superbad: Seth 21 middle, Evan 13, Fogell 21 left, Jules 8, Michaels 12 left, Slater 12 right. Hangover: Phil 22 centre and 20, Stu 15 second left, Alan 22 right, Doug 15 second right, Jade 25, Carlos 21 left. Zoolander: Derek 0, 12, 16, Hansel 17, 10, Mugatu 20, Matilda 29, Katinka 31 right, Maury 26, walk-off 7. School of Rock: Dewey 0, 5, 16, Summer 12 front, Mullins 11, Zack 14 left. Dodgeball: Peter 9, White 7, Kate 17 middle, Steve the Pirate 9 right, Cotton 16 left, Pepper 16 right; no still of Patches. Hot Fuzz: Angel 41, Danny 30, Skinner 14, the Andys 45 (check again: Wainwright right, Cartwright left). Shaun: Shaun 12, Ed 10, Liz 49 right, Yvonne 23 centre, David 0 middle, Dianne 0 left. Meet the Parents: Greg 6, Jack 3 and 11, Pam 15 middle, Kevin 12 right.

## Size
About 2.6 MB a film (Jaws 3.1, for the extra bingo cards). Hosting is about 1 GB, the site about 420 MB, so 100 more kits fit. Stop and think again at 100.

## Stills that are not the film (do not use)
Lebowski 1, 2, 4, 9, 14, 21, 28 to 30, 50, 77 to 83. Jaws 0 to 5, 9, 10, 12, 14 to 19, 23, 25, 41, 42, 70, 71. Dumb and Dumber 1 to 3, 11, 23, 24, 27 to 40. Ghostbusters: logos and cut out group shots (0 to 3, 5, 14, 15, 17 to 20, 24, 34, 44, 51 to 57, 60 to 62, 66 to 79 except 73 and 74, 92, 94, 96 to 105). Groundhog Day 0, 3, 4, 10, 30, 32, 36 to 38.

## Stills: Josh's photo rule (28 Dec 2026, replaces the old "no actor's face" note)
- Use real film stills from TMDB, listed in data/film-stills.json. The number in a script is the still's position in that film's list, counting from 0.
- Actors' faces are allowed (Josh, 28 Dec 2026). Show the cast in character where it suits: place cards show that character, and invites and showpieces use the famous scenes.
- Use places, props, cars and creatures where they are the stronger picture.
- Look at every still full size before using it. Be certain who is in it before naming them. If not certain, pick another.
- Only frames from the film. No posters, promo art, fan art, logos on their own, behind the scenes shots or red carpet photos.
- Never alter a face, swap a face or use AI to make one. Crop only.
- Tiny credit at the bottom right of each still: film, year, studio, "Still via TMDB."
- Each film script has a STILLS list near the top: name, still number, and the part of the frame that is used. setup.sh saves only that part. Crops in the script are then a share of that part, not of the whole frame. Older scripts with S(number) still work.
- setup.sh takes film names, so only those stills are fetched: sh setup.sh <repo> bttf jurassic. It needs image.tmdb.org, ambientcg.com and raw.githubusercontent.com.
- A character without a still that is certainly theirs gets an object or a place, or the seat goes to a thing (The Clock, The Maze, The Dance Floor).
- No song lyrics anywhere, musicals included.
- Not what they look like: Princess Bride 57 is Buttercup on a balcony, not Miracle Max's hut. Back to the Future 93 has the Doc on the clock. Grease 5, 9 and 20: not certain who is in the white dress.

## Stills from batch four (posters, promo art, posed or behind the scenes: do not use)

- Fellowship: 0 and 44 (posed hobbits), 83 and 84 (Bag End, painted look), and the list in docs/HANDOFF.md. Boromir and Gimli are both in still 24.
- The Silence of the Lambs: 0, 4, 7, 12, 20, 21, 40, 42 to 46, 52 to 54, 80, 89, 91 to 99 (posters and art), 41, 68 to 72, 79 (publicity). Gore and nudity left out on purpose: 6, 10, 29 to 31, 58, 60, 61.
- Psycho: 4, 8, 9, 12, 13, 112, 132 to 139 (posters), 21, 101, 102 (Hitchcock), 14, 16, 24 to 28, 38 (publicity), 23 (retouched). Shower and death frames left out on purpose.
- Men in Black: 0, 1, 6, 9, 10, 12, 13, 15 to 18, 21 to 25, 27, 28, 66, 69, 71 to 85 (posters and publicity), 7, 14, 56, 63 (posed). Not certain who the man in white is in 58.
- Independence Day: 0 to 5, 7, 8, 13, 22, 53, 54, 58, 63 to 72 (posters and art). 47 is not Julius; Julius is 41.
- Dirty Dancing: 2, 4, 27, 54 to 66 (posters), 0, 63, 64 (promo). 7, 15, 25, 34, 43, 49 left out on purpose. Not certain 30 is Stan.
- Clueless: 1, 2, 11, 30, 41, 42, 44 to 47, 54 to 72 (posters), 10, 14, 35, 64 (posed). 19 and 23 are Christian, not Elton.
- Kill Bill: Vol. 1: 4, 6, 9, 13, 16, 18, 19, 26, 29, 33, 61, 132, 133, 140 to 146 (posters), 24 (art). Gore left out on purpose: 36, 38, 60, 111. Sofie Fatale is still 23 right.
