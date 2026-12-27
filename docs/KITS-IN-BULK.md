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
- Invites so far: lane booking, postcard, black tie, small ad, calendar page.
- Look at every still full size and check WHO is in it before naming anyone. Ghostbusters 25 is Ray, not Egon.
- Made-up lines never in quote marks. No official logos drawn (one that is in a still is fine).
- Low ink: kit.py turns blocks into outlines and all ink to black by itself. Lettering on a block uses p.on().

## Size
About 2.6 MB a film (Jaws 3.1, for the extra bingo cards). Hosting is about 1 GB, the site about 420 MB, so 100 more kits fit. Stop and think again at 100.

## Stills that are not the film (do not use)
Lebowski 1, 2, 4, 9, 14, 21, 28 to 30, 50, 77 to 83. Jaws 0 to 5, 9, 10, 12, 14 to 19, 23, 25, 41, 42, 70, 71. Dumb and Dumber 1 to 3, 11, 23, 24, 27 to 40. Ghostbusters: logos and cut out group shots (0 to 3, 5, 14, 15, 17 to 20, 24, 34, 44, 51 to 57, 60 to 62, 66 to 79 except 73 and 74, 92, 94, 96 to 105). Groundhog Day 0, 3, 4, 10, 30, 32, 36 to 38.
