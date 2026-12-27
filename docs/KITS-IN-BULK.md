# Table kits in bulk: how it works (27 Dec 2026)

Josh lifted the hold on 27 Dec and asked for the layout set and five trial kits, beta only. Plan for him: the doc "Reel Dinner: bulk table kits plan", https://claude.ai/artifact/JSNsgi79CccSYPRmVJCdDp

## The maker
- scripts/kits/lib/kit.py: paper, ink, stills, tape, pens, stamps, slips, the black only version, and the fixed parts of the place card, game card and invite pages. A film draws in about 18 seconds.
- scripts/kits/films/<film>.py: one film. Its cast and secret jobs, door(), show() (the showpiece), front() and back() of a place card, card() for the game, invite(), and META for the words on the tick list. Samples in films/samples/.
- lib/setup.sh <repo> (from an empty folder) fetches scans, fonts and the stills the film scripts name. lib/make.sh <repo> <film> <work folder> draws. Then, from the w-<film> folder, PYTHONPATH=. python3 lib/pack.py <repo> <film> puts it on the site and writes kits/<key>.js from lib/kit-template.js. Then node scripts/build-data.cjs.
- Never edit a generated kits/<key>.js by hand. Pulp Fiction, Point Break, Office Space and Transformers are hand made and are not touched by any of this.
- scripts/check-kits.cjs drives every generated kit on a phone sized screen: seven names, colour, low ink, vegetarian with no alcohol, six invites, and the real Save PDF button. MNS_SITE=https://beta.reeldinner.com runs it on beta. SHOTS=<folder> keeps pictures.

## Rules
- Josh passed the trial (27 Dec) but noticed the kits are similar. The likeness is in the bones: place cards with the photo on one side and the name on the other, a colour band across the top of every game card, the same two food lines at the foot. Vary those in the next batch. Never go more alike than the trial five.
- The showpiece is drawn from scratch every time and never shared. Each film's place card front is its own design too.
- Games so far: tick list (Office Space, Transformers), call it before it happens (Lebowski), bingo with six different cards (Jaws), yes or no bets with answers upside down (Dumb and Dumber), mind reading (Ghostbusters), guess the count (Groundhog Day). Don't use the same one twice in a row in a batch, and reword nothing: new moments every time.
- Batch one games (28 Dec): number the moments in order (Back to the Future), who gets home or gets eaten (Jurassic Park), which burglar gets which trap (Home Alone), coins worth 1 to 3 (Goonies), climb a tower (Die Hard), fill in a sick note and read it out (Ferris), a real maze (Shining), vote for people at the table (Grease), two cups and a coin (Princess Bride).
- Batch one place cards: time circuit rows, photo strip on top, round photo, full picture with a torn slip, visitor pass, tilted print, arch, pennant, shield. Food scores: speeds, eggs, pizza slices, coins, signal bars, school grades, hexagons, records, shields.
- Batch two games (28 Dec): who said it first, real lines (Matrix), draw the guest opposite and add things (Titanic), collect six phone parts (E.T.), radar: pick three targets (Top Gun), two truths and a lie (Breakfast Club), get others to say your secret word three times (Beetlejuice), number the crew in order with a fold under answer strip (Alien), label the place setting (Pretty Woman), Kansas or Oz (Wizard of Oz).
- Batch two place cards: capsule photo (Matrix), luggage tag (Titanic), trick or treat bag (E.T.), call sign with leather patch (Top Gun), pink detention slip (Breakfast Club), headstone (Beetlejuice), hypersleep pod window (Alien), brass room key (Pretty Woman), signpost arrow (Oz). Food scores: pills, lifebuoys, glowing fingers, Gs, Saturdays, stripes, power cells, pearls, hearts.
- Batch two invites: greenbar printout, wireless telegram, pizza order, transfer orders, lunch bag, mourning card, signal received, opera ticket, fortune teller card.
- Invites so far: lane booking, postcard, black tie, small ad, calendar page, time circuit dial, tour ticket, delivery docket, map scrap, memo, note from a parent, hotel registration, drive-in ticket, sealed letter.
- Look at every still full size and check WHO is in it before naming anyone. Ghostbusters 25 is Ray, not Egon.
- Made-up lines never in quote marks. No official logos drawn (one that is in a still is fine).
- Low ink: kit.py turns blocks into outlines and all ink to black by itself. Lettering on a block uses p.on().

## Stills from the 28 Dec redo (posters and promo art, do not use)
- Back to the Future 0, 1, 39, 41, 50 to 52, 57 to 62, 69, 70, 73, 74, 98, 100, 106, 121, 122, 129, 131 to 147. Die Hard 64 to 74. Ferris 3, 8, 16, 26, 29, 32, 93 to 100. Grease 0, 1, 3, 6, 8, 10 to 13, 15 to 17, 42 to 50. Princess Bride 0, 1, 10, 13, 14, 29, 52, 77 to 83. The Shining 1, 5, 7, 16, 21 to 26, 28, 30, 32, 34, 36, 55, 58.

## Stills from batch two (posters, promo art, behind the scenes: do not use)
- The Matrix 3, 4, 8 to 12, 17, 19, 20, 24, 28, 29, 44 to 47, 104 to 113. Titanic 0, 4, 8, 31, 32, 34, 61, 64 (behind the scenes), 106, 107, 112, 114, 115, 151 to 164. E.T. 0, 3, 4, 6, 7, 10, 11, 14 to 19, 45 to 54, 56 to 78. Top Gun 0 to 2, 5, 6, 9 to 11, 14, 22, 46 to 53, 56 to 62, 85 to 123. The Breakfast Club 0 to 3, 5, 28, 31, 36 (behind the scenes), 41 to 49. Beetlejuice 1, 2, 4, 5, 10, 11, 21, 22, 34 to 36, 38, 40, 85 to 95. Alien 6, 25, 30, 41, 151, 155 to 166. Pretty Woman 0, 1, 4, 8 to 10, 18, 21, 23, 51 to 61. The Wizard of Oz 0 to 5, 7 to 12, 15 to 22, 24, 26 to 28, 33, 34, 36 to 39, 41, 42, 46 to 48, 51 to 59 (many are colourised publicity, not frames).
- Who is who: Top Gun 16 is Goose (left) and Maverick, 73 is Stinger at the desk. Alien 126 is Brett, 153 is Dallas, 134 is Parker. Oz 50 has all four at the gate, the best faces for Scarecrow, Tin Man and Lion. Titanic 46 is Cal, 74 has Ruth on the left.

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
