# Westworld (1973). Saloon layout, the Westworld saloon at Delos, the night Peter and John ride in and the Gunslinger walks up to the bar.
# Sources: Wikipedia (Westworld_(film): Delos at $1,000 a day, Western, Medieval and Roman World, the Gunslinger shot in the saloon,
# guns that cannot shoot organic beings, the robot rattlesnake, the slogan, Brynner, the MGM backlot, Jurassic Park link),
# scrapsfromtheloft.com transcript (the saloon order: whiskey, the vodka martini, "He's new in town", "What'll it be?", the drink whose
# label "doesn't say", hotel meal times, two bits for a bath), onceuponatimeinawestern.com (the bar order word for word),
# filmsite.org westworld.html (the vodka martini, the slogan), tvtropes.org. The slogan "Boy, have we got a vacation for you." is read on
# Wikipedia and filmsite.org. Nothing opened says what the saloon serves to eat, so the dishes are the Old West saloon food of the 1880s.
FILM = {"id": "Westworld (1973)", "theme": "scifi",
        "T": "A thousand dollars a day. Supper and whiskey included.",
        "D": "Two friends pay a thousand dollars a day to play cowboy in a robot-run Old West resort, until the robots stop following the rules.",
        "P": "Serve the mains when the Gunslinger walks up to the bar."}
FORMAT = {"format": "saloon", "era": "1970s", "tone": "eerie"}
PALETTE = {"dark": "#1e1a17", "accent": "#b0472a"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = ["Boy, have we got a vacation for you."]
FLAVOUR = {"venue": "The Westworld Saloon", "sign": "Delos. A thousand dollars a day.",
           "note": {"text": "Boy, have we got a vacation for you.", "by": "Delos", "kind": "quote"},
           "winks": ["The Gunslinger's quick draw", "The rattlesnake that bites John", "Medieval World's Black Knight", "Guns that cannot shoot a guest", "The hovercraft in from Delos"],
           "prop": {"kind": "ticket", "title": "Delos Hovercraft", "lines": ["Westworld, one guest", "Arrival, day one"]},
           "number": "73", "reward": "$1,000", "priceEra": "1800s"}
HOUSE = {"s": {"n": "Rye crackers and sharp cheddar", "note": "Sharp aged cheddar and crisp rye crackers set out along the bar with a jar of pickles.", "meat": False},
         "d": {"n": "Whiskey with no label", "note": "Rough rye poured from a bottle with no label on it, the house pour for anyone new in town.", "alc": True}}
TRIVIA = [{"q": "How much does a day at Delos cost?", "a": ["$1,000", "$100", "$500", "$10,000"], "c": 0},
          {"q": "Who plays the Gunslinger?", "a": ["Yul Brynner", "Lee Van Cleef", "Jack Palance", "Telly Savalas"], "c": 0},
          {"q": "Which later Michael Crichton story also has a high-tech park run amok?", "a": ["Jurassic Park", "The Andromeda Strain", "Sphere", "Congo"], "c": 0}]
DISHES = [
 {"n": "Corn fritters with maple butter", "course": "s",
  "line": "Sweet corn fritters fried crisp in cast iron, with soft maple butter melting over the top.",
  "note": "Crisp sweet corn fritters with whipped maple butter.",
  "prep": 15, "cook": 20, "ahead": "Whip the maple butter up to 3 days ahead; fry the fritters to serve",
  "ing": [(3, "", "corn cobs, kernels cut off", "Produce"), (100, "g", "plain flour", "Pantry"), (1, "tsp", "baking powder", "Pantry"), (2, "", "eggs", "Dairy"), (125, "ml", "milk", "Dairy"), (3, "", "spring onions, sliced", "Produce"), (125, "ml", "vegetable oil, for frying", "Pantry"), (100, "g", "butter, softened", "Dairy"), (3, "tbsp", "maple syrup", "Pantry")],
  "steps": [("Beat the butter with the maple syrup and a pinch of salt.", 3), ("Whisk the flour, baking powder, eggs and milk to a thick batter, then fold in the corn, spring onions and salt.", 5), ("Fry heaped spoonfuls in hot oil in a cast-iron frying pan, 2 to 3 minutes a side, until golden, and drain.", 20), ("Serve hot with the maple butter.", 3)]},
 {"n": "Smoked sausage with sauerkraut", "course": "s",
  "line": "Smoked pork sausages split and seared, on warm sauerkraut with grainy mustard and rye bread.",
  "note": "Seared smoked sausages on warm sauerkraut with grainy mustard and rye bread.",
  "prep": 8, "cook": 16, "ahead": "Warm the sauerkraut up to an hour ahead and keep it covered; sear the sausages to serve",
  "ing": [(4, "", "smoked pork sausages (kransky style)", "Meat"), (500, "g", "sauerkraut, drained", "Deli"), (1, "", "small brown onion, sliced", "Produce"), (20, "g", "butter", "Dairy"), (1, "tsp", "caraway seeds", "Spices"), (3, "tbsp", "wholegrain mustard", "Pantry"), (4, "", "slices dark rye bread", "Bakery")],
  "steps": [("Soften the onion in the butter, add the sauerkraut and caraway and warm through gently.", 12), ("Split the sausages lengthways and sear cut side down in a hot frying pan until browned and hot through.", 8), ("Pile the sauerkraut on a board with the sausages, mustard and rye bread.", 4)],
  "alt": {"veg": {"n": "Seared mushrooms with sauerkraut (vegetarian)", "note": "Thick-sliced mushrooms seared in butter on warm sauerkraut with grainy mustard and rye bread.", "prep": 8, "cook": 16, "ahead": "Warm the sauerkraut up to an hour ahead; sear the mushrooms to serve",
                  "ing": [(500, "g", "king brown or field mushrooms, thickly sliced", "Produce"), (500, "g", "sauerkraut, drained", "Deli"), (1, "", "small brown onion, sliced", "Produce"), (40, "g", "butter", "Dairy"), (1, "tsp", "caraway seeds", "Spices"), (1, "tsp", "smoked paprika", "Spices"), (3, "tbsp", "wholegrain mustard", "Pantry"), (4, "", "slices dark rye bread", "Bakery")],
                  "steps": [("Soften the onion in half the butter, add the sauerkraut and caraway and warm through.", 12), ("Sear the mushrooms in the rest of the butter with the paprika until browned.", 8), ("Serve on a board with the mustard and rye bread.", 4)]}}},
 {"n": "Hangtown fry", "course": "m",
  "line": "Fried oysters and crisp bacon folded into soft scrambled eggs, a gold rush plate of the Old West.",
  "note": "Crumbed fried oysters and bacon in a soft egg scramble with chives and buttered toast.",
  "prep": 15, "cook": 15, "ahead": "Crumb the oysters up to 2 hours ahead and keep them cold; cook everything to serve",
  "ing": [(24, "", "fresh shucked oysters", "Seafood"), (200, "g", "streaky bacon", "Meat"), (60, "g", "plain flour", "Pantry"), (10, "", "eggs", "Dairy"), (80, "g", "dry breadcrumbs", "Pantry"), (60, "g", "butter", "Dairy"), (1, "", "small bunch chives, snipped", "Produce"), (4, "", "thick slices white bread", "Bakery")],
  "steps": [("Fry the bacon until crisp, break into pieces and keep the fat in the pan.", 8), ("Dust the oysters in flour, dip in 2 of the eggs, beaten, then roll in the breadcrumbs.", 8), ("Fry the oysters in the bacon fat and a little butter until golden, about a minute a side.", 5), ("Beat the remaining eggs with salt and pepper, pour into the pan with the rest of the butter and stir gently until just set, then fold in the oysters and bacon.", 5), ("Serve with chives and buttered toast.", 4)],
  "alt": {"veg": {"n": "Hangtown fry with mushrooms (vegetarian)", "note": "Crumbed fried mushrooms and smoked cheddar folded into a soft egg scramble with chives and toast.", "prep": 14, "cook": 14, "ahead": "Crumb the mushrooms up to 2 hours ahead; cook everything to serve",
                  "ing": [(300, "g", "button mushrooms, halved", "Produce"), (100, "g", "smoked cheddar, diced", "Dairy"), (60, "g", "plain flour", "Pantry"), (10, "", "eggs", "Dairy"), (80, "g", "dry breadcrumbs", "Pantry"), (100, "g", "butter", "Dairy"), (2, "tbsp", "vegetable oil", "Pantry"), (1, "", "small bunch chives, snipped", "Produce"), (4, "", "thick slices white bread", "Bakery")],
                  "steps": [("Dust the mushrooms in flour, dip in 2 of the eggs, beaten, and roll in breadcrumbs.", 10), ("Fry in the oil and half the butter until golden.", 8), ("Scramble the rest of the eggs softly in the rest of the butter, folding in the mushrooms and cheese.", 6), ("Serve with chives and buttered toast.", 4)]}}},
 {"n": "Pan-fried pork chops with fried apples", "course": "m",
  "line": "Thick bone-in pork chops fried in cast iron with sage, apples cooked soft in the pan and pan gravy.",
  "note": "Bone-in pork chops fried with sage, with pan-fried apples and gravy.",
  "prep": 10, "cook": 25, "ahead": "Take the chops out of the fridge 30 minutes ahead; slice the apples just before cooking",
  "ing": [(4, "", "thick bone-in pork loin chops", "Meat"), (2, "", "red apples, cored and cut in wedges", "Produce"), (60, "g", "butter", "Dairy"), (1, "tbsp", "brown sugar", "Pantry"), (8, "", "sage leaves", "Produce"), (1, "tbsp", "plain flour", "Pantry"), (300, "ml", "chicken stock", "Pantry"), (1, "tbsp", "vegetable oil", "Pantry")],
  "steps": [("Season the chops and fry in the oil in a hot cast-iron frying pan, 5 to 6 minutes a side, adding the sage near the end, then rest them.", 15), ("Fry the apples in half the butter with the brown sugar until golden and soft.", 10), ("Melt the rest of the butter in the chop pan, stir in the flour, then whisk in the stock and simmer to a gravy.", 6), ("Serve the chops with the apples and gravy.", 4)],
  "alt": {"veg": {"n": "Fried cabbage steaks with fried apples (vegetarian)", "note": "Thick cabbage steaks fried with sage and butter, with pan-fried apples and onion gravy.", "prep": 15, "cook": 30, "ahead": "Cut the cabbage up to a day ahead and keep it wrapped; slice the apples just before cooking",
                  "ing": [(1, "", "small green cabbage, cut in 4 thick slices", "Produce"), (2, "", "red apples, cored and cut in wedges", "Produce"), (80, "g", "butter", "Dairy"), (1, "tbsp", "brown sugar", "Pantry"), (8, "", "sage leaves", "Produce"), (1, "", "brown onion, sliced", "Produce"), (1, "tbsp", "plain flour", "Pantry"), (300, "ml", "vegetable stock", "Pantry"), (2, "tbsp", "vegetable oil", "Pantry")],
                  "steps": [("Fry the cabbage steaks in the oil and half the butter with the sage until charred and tender.", 18), ("Fry the apples with the brown sugar in a little butter until soft.", 10), ("Soften the onion in the rest of the butter, stir in the flour and whisk in the stock to a gravy.", 10), ("Serve the cabbage with the apples and gravy.", 4)]}}},
 {"n": "Bread pudding with whiskey sauce", "course": "w",
  "line": "Day-old bread baked in vanilla custard with raisins and nutmeg, under a warm whiskey butter sauce.",
  "note": "Baked bread and raisin custard pudding with nutmeg and warm whiskey butter sauce.",
  "prep": 20, "cook": 65, "ahead": "Soak the bread in the custard up to a night ahead; bake and make the sauce to serve",
  "ing": [(300, "g", "day-old white bread, torn", "Bakery"), (500, "ml", "milk", "Dairy"), (150, "ml", "thickened cream", "Dairy"), (3, "", "eggs", "Dairy"), (100, "g", "brown sugar", "Pantry"), (1, "tsp", "vanilla extract", "Pantry"), (0.5, "tsp", "ground nutmeg", "Spices"), (80, "g", "raisins", "Pantry"), (100, "g", "butter", "Dairy"), (100, "g", "caster sugar", "Pantry"), (60, "ml", "bourbon or rye whiskey", "Bottle shop")],
  "steps": [("Whisk the milk, cream, eggs, brown sugar, vanilla and nutmeg, pour over the bread and raisins in a buttered dish and soak.", 25), ("Bake at 180°C until puffed and just set.", 45), ("Melt the butter with the caster sugar until dissolved, then stir in the whiskey and simmer a minute.", 5), ("Serve the pudding warm with the sauce poured over.", 5)],
  "alt": {"af": {"n": "Bread pudding with butterscotch sauce (alcohol-free)", "note": "Baked bread and raisin custard pudding with nutmeg and a warm butterscotch sauce.", "prep": 20, "cook": 65, "ahead": "Soak the bread in the custard up to a night ahead; make the butterscotch up to 3 days ahead",
                 "ing": [(300, "g", "day-old white bread, torn", "Bakery"), (500, "ml", "milk", "Dairy"), (250, "ml", "thickened cream, 100ml for the sauce", "Dairy"), (3, "", "eggs", "Dairy"), (180, "g", "brown sugar", "Pantry"), (1, "tsp", "vanilla extract", "Pantry"), (0.5, "tsp", "ground nutmeg", "Spices"), (80, "g", "raisins", "Pantry"), (80, "g", "butter", "Dairy")],
                 "steps": [("Whisk the milk, 150ml cream, eggs, 100g brown sugar, vanilla and nutmeg, pour over the bread and raisins and soak.", 25), ("Bake at 180°C until puffed and just set.", 45), ("Melt the butter with the rest of the sugar, then stir in the last 100ml cream and simmer until glossy.", 6), ("Serve warm with the sauce.", 5)]}}},
 {"n": "Vodka martini on the rocks", "course": "d",
  "line": "Ice-cold vodka and very dry vermouth over ice with a twist of lemon, the order Peter never got.",
  "note": "Vodka with a splash of dry vermouth over ice, with a lemon twist.",
  "prep": 5, "cook": 0, "ahead": "Chill the vodka and the glasses for at least 3 hours; stir to order",
  "ing": [(240, "ml", "vodka, chilled", "Bottle shop"), (20, "ml", "dry vermouth", "Bottle shop"), (1, "", "lemon", "Produce"), (1, "", "bag of ice", "Frozen")],
  "steps": [("Stir the vodka and vermouth with ice until very cold.", 2), ("Strain over fresh ice in 4 short glasses and twist a strip of lemon peel over each.", 3)],
  "alt": {"af": {"n": "Lemon tonic on the rocks (alcohol-free)", "note": "Cold tonic water with fresh lemon juice and cucumber over ice, with a lemon twist.", "prep": 5, "cook": 0, "ahead": "Chill the tonic and glasses for at least an hour; build to order",
                 "ing": [(750, "ml", "tonic water, chilled", "Drinks"), (1, "", "lemon, half juiced", "Produce"), (0.5, "", "Lebanese cucumber, in ribbons", "Produce"), (1, "", "bag of ice", "Frozen")],
                 "steps": [("Fill 4 short glasses with ice and cucumber ribbons and add the lemon juice.", 2), ("Top with tonic and twist a strip of lemon peel over each.", 3)]}}},
]
