# Midnight Run (1988). Diner layout: the breakfast counter in Globe, Arizona, where Jack Walsh and the Duke are too broke for breakfast.
# The counter scene was shot at Joe's Broad Street Grill in Globe (fast-rewind.com locations page; movie-locations.com).
# Sources opened: Wikipedia (Midnight_Run: plot, $450,000 bail, $100,000 fee, Dorfler cancels the credit card, Amarillo, Sedona, LA ending),
# AFI Catalog (synopsis: the coffee shop dream, Mardukas's advice to avoid meat and quit smoking, the broken watch from Gail, McCarran
# Airport exchange), movie-locations.com (diner where they can't afford breakfast, Globe; Red's saloon), fast-rewind.com (the "chorizo and
# eggs" diner scene in Globe), Rolling Stone 30th anniversary piece (riffs on chorizo and eggs, Lyonnaise potatoes, cream soda and fried
# chicken), Straight Dope thread (Grodin telling De Niro how to make potatoes Lyonnaise), TV Tropes (the watch gag, the coffee shop),
# moviemistakes.com quotes. Wikiquote failed to load, so no line is quoted on the card.
FILM = {"id": "Midnight Run (1988)", "theme": "cop",
        "T": "Five days, no cash, one accountant.",
        "D": "A bounty hunter has five days to haul a mob accountant from New York to Los Angeles, with the FBI, the mob and a rival on his tail.",
        "P": "Serve the chorizo and eggs when Jack and the Duke reach the Arizona diner."}
FORMAT = {"format": "diner", "era": "1980s", "tone": "scrappy"}
PALETTE = {"dark": "#16191f", "accent": "#d0772c"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = []
FLAVOUR = {"venue": "Joe's Broad Street Grill", "sign": "Globe, Arizona. Breakfast at the counter.",
           "note": {"text": "A coffee shop, Jack? Tricky investment. Sit down, order the potatoes, and I'll tell you how they ought to be made.", "by": "Jonathan Mardukas", "kind": "note"},
           "winks": ["The broken watch from Gail", "Marvin Dorfler on the Amtrak", "Agent Mosely's missing badge", "Moscone's Friday midnight deadline", "A helicopter over Salt River Canyon"],
           "prop": {"kind": "receipt", "title": "Money on hand", "lines": ["Credit card: cancelled", "Fee due: $100,000"]},
           "number": "450",
           "words": {"Pie so good it ought to be a crime": "Pie so good it ought to be a felony",
                     "Booth service": "Counter service"}}
HOUSE = {"s": {"n": "Buttered toast with grape jelly", "note": "Thick white toast with salted butter and grape jelly, stacked on a plate for two.", "meat": False},
         "d": {"n": "Black coffee, refilled", "note": "Hot black diner coffee in a thick mug, poured again and again at the counter.", "alc": False}}
TRIVIA = [
 {"q": "How much bail did Eddie Moscone post for the Duke?", "a": ["$45,000", "$150,000", "$450,000", "$1 million"], "c": 2},
 {"q": "What does Jack want to open with his $100,000 fee?", "a": ["A bar", "A coffee shop", "A gym", "A bail bond office"], "c": 1},
 {"q": "In which city's airport is the final trade with Serrano set up?", "a": ["Phoenix", "Chicago", "Los Angeles", "Las Vegas"], "c": 3},
]
DISHES = [
 {"n": "Lyonnaise potatoes", "course": "s",
  "line": "Sliced potatoes pan-fried in butter with slow-cooked onions and parsley, made the way the Duke says.",
  "note": "Boiled potato slices fried crisp in butter with slowly browned onions, finished with parsley and vinegar.",
  "prep": 15, "cook": 40, "ahead": "Boil and slice the potatoes and brown the onions up to a day ahead and chill; fry together to serve",
  "ing": [(1, "kg", "waxy potatoes", "Produce"), (2, "", "brown onions, thinly sliced", "Produce"), (80, "g", "butter", "Dairy"), (2, "tbsp", "vegetable oil", "Pantry"), (1, "tsp", "white wine vinegar", "Pantry"), (1, "", "small bunch flat-leaf parsley, chopped", "Produce")],
  "steps": [("Boil the whole potatoes in salted water until just tender, then cool and slice 5mm thick.", 25), ("Cook the onions slowly in half the butter until soft and deep golden.", 20), ("Fry the potato slices in the oil and remaining butter in a wide pan until crisp on both sides.", 15), ("Fold in the onions, splash in the vinegar, season and scatter with parsley.", 3)]},
 {"n": "Green chile cheese crisp", "course": "s",
  "line": "A flour tortilla baked crisp under melted cheddar and roasted green chiles, cut in wedges for two.",
  "note": "An Arizona cheese crisp: a flour tortilla baked crisp with melted cheddar and Monterey Jack and roasted green chiles.",
  "prep": 10, "cook": 15, "ahead": "Grate the cheese and chop the chiles up to a day ahead and chill; bake to serve",
  "ing": [(2, "", "large flour tortillas", "Bakery"), (20, "g", "butter, melted", "Dairy"), (150, "g", "cheddar, grated", "Dairy"), (100, "g", "Monterey Jack cheese, grated", "Dairy"), (1, "", "x 200g tin diced green chillies, drained", "Pantry"), (1, "", "jar tomato salsa", "Pantry")],
  "steps": [("Brush the tortillas with butter and bake on trays at 200C until just crisp, about 5 minutes.", 6), ("Scatter with both cheeses and the green chillies.", 4), ("Bake again until the cheese melts and bubbles at the edges.", 8), ("Cut in wedges and serve with salsa.", 3)]},
 {"n": "Chorizo and eggs with tortillas", "course": "m",
  "line": "Pork chorizo scrambled with eggs, refried beans and warm tortillas, a breakfast nobody can pay for.",
  "note": "Mexican pork chorizo cooked down and scrambled with eggs, served with refried beans and warm flour tortillas.",
  "prep": 10, "cook": 20, "ahead": "Heat the refried beans up to a day ahead and chill; cook the chorizo and eggs to serve",
  "ing": [(400, "g", "fresh Mexican-style pork chorizo, skins removed", "Meat"), (8, "", "eggs", "Dairy"), (1, "", "brown onion, diced", "Produce"), (1, "", "x 435g tin refried beans", "Pantry"), (8, "", "small flour tortillas", "Bakery"), (80, "g", "cheddar, grated", "Dairy"), (1, "", "small bunch coriander", "Produce"), (1, "", "jar tomato salsa", "Pantry")],
  "steps": [("Fry the chorizo and onion in a frying pan, breaking it up, until the fat runs red and it crisps.", 10), ("Warm the refried beans in a small pan, stirring.", 5), ("Beat the eggs with salt, pour over the chorizo and stir gently until just set.", 5), ("Warm the tortillas in a dry pan.", 4), ("Plate the eggs with the beans topped with cheese, the tortillas, coriander and salsa.", 3)],
  "alt": {"veg": {"n": "Black bean and potato eggs with tortillas (vegetarian)", "note": "Eggs scrambled with spiced potato and black beans, with refried beans and warm flour tortillas.",
                  "prep": 10, "cook": 20, "ahead": "Dice and parboil the potato up to a day ahead and chill; fry and scramble to serve",
                  "ing": [(2, "", "potatoes, diced small", "Produce"), (1, "", "x 400g tin black beans, drained", "Pantry"), (2, "tsp", "smoked paprika", "Spices"), (1, "tsp", "ground cumin", "Spices"), (2, "tbsp", "vegetable oil", "Pantry"), (8, "", "eggs", "Dairy"), (1, "", "brown onion, diced", "Produce"), (1, "", "x 435g tin refried beans", "Pantry"), (8, "", "small flour tortillas", "Bakery"), (80, "g", "cheddar, grated", "Dairy"), (1, "", "jar tomato salsa", "Pantry")],
                  "steps": [("Fry the potato and onion in the oil until golden, then stir in the paprika, cumin and black beans.", 12), ("Warm the refried beans.", 4), ("Pour in the beaten eggs and stir gently until just set.", 5), ("Warm the tortillas and plate everything with cheese and salsa.", 4)]}}},
 {"n": "Fried chicken with biscuits and gravy", "course": "m",
  "line": "Buttermilk fried chicken with flaky biscuits and pepper gravy, a meal no health lecture can stop.",
  "note": "Buttermilk-soaked chicken pieces fried crisp, with buttermilk biscuits and black pepper cream gravy.",
  "prep": 140, "cook": 45, "ahead": "Soak the chicken in buttermilk overnight; bake the biscuits on the day and fry the chicken to serve",
  "ing": [(1.2, "kg", "chicken drumsticks and thighs, skin on", "Meat"), (600, "ml", "buttermilk", "Dairy"), (450, "g", "plain flour", "Pantry"), (2, "tsp", "sweet paprika", "Spices"), (1, "tsp", "garlic powder", "Spices"), (1.5, "l", "vegetable oil, for frying", "Pantry"), (1, "tbsp", "baking powder", "Pantry"), (90, "g", "cold butter, diced", "Dairy"), (375, "ml", "milk", "Dairy"), (1, "tbsp", "coarse black pepper", "Spices")],
  "steps": [("Soak the chicken in 400ml buttermilk with 2 tsp salt in the fridge for at least 2 hours.", 120), ("Rub the butter into 250g flour, the baking powder and a pinch of salt, stir in the rest of the buttermilk, pat out 2cm thick and cut 8 biscuits.", 10), ("Bake the biscuits at 220C until risen and golden.", 15), ("Season 150g flour with the paprika, garlic powder, salt and pepper and dredge the chicken in it.", 8), ("Fry the chicken in oil at 160C in batches until deep golden and cooked through, about 14 minutes a batch.", 28), ("Whisk 2 tbsp of the frying oil with 50g flour, add the milk and simmer to a thick gravy with the black pepper.", 6), ("Serve the chicken with split biscuits and the gravy.", 3)],
  "alt": {"veg": {"n": "Fried cauliflower with biscuits and gravy (vegetarian)", "note": "Buttermilk-dipped cauliflower fried crisp, with buttermilk biscuits and black pepper cream gravy.",
                  "prep": 30, "cook": 40, "ahead": "Cut the cauliflower and mix the seasoned flour a day ahead; bake the biscuits and fry to serve",
                  "ing": [(1, "", "large cauliflower, in big florets", "Produce"), (600, "ml", "buttermilk", "Dairy"), (450, "g", "plain flour", "Pantry"), (2, "tsp", "sweet paprika", "Spices"), (1, "tsp", "garlic powder", "Spices"), (1.5, "l", "vegetable oil, for frying", "Pantry"), (1, "tbsp", "baking powder", "Pantry"), (90, "g", "cold butter, diced", "Dairy"), (375, "ml", "milk", "Dairy"), (1, "tbsp", "coarse black pepper", "Spices")],
                  "steps": [("Make the biscuits: rub the butter into 250g flour, the baking powder and salt, stir in 200ml buttermilk, cut 8 and bake at 220C.", 25), ("Dip the cauliflower in the rest of the buttermilk, then in 150g flour seasoned with paprika, garlic powder, salt and pepper.", 10), ("Fry in oil at 170C in batches until golden and tender.", 24), ("Whisk 2 tbsp oil with 50g flour, add the milk and simmer to a thick pepper gravy.", 8), ("Serve with the biscuits and gravy.", 3)]}}},
 {"n": "Coffee shop apple pie", "course": "w",
  "line": "Cinnamon apples under a lattice crust with whipped cream, the pie Jack's coffee shop would sell.",
  "note": "Granny Smith apples with cinnamon and brown sugar baked in a flaky lattice crust, warm with whipped cream.",
  "prep": 75, "cook": 50, "ahead": "Bake the pie up to a day ahead and keep it covered; warm it through and whip the cream to serve",
  "ing": [(2, "", "sheets frozen shortcrust pastry, thawed", "Frozen"), (6, "", "Granny Smith apples, peeled and sliced", "Produce"), (100, "g", "brown sugar", "Pantry"), (2, "tsp", "ground cinnamon", "Spices"), (2, "tbsp", "cornflour", "Pantry"), (1, "", "lemon, juiced", "Produce"), (30, "g", "butter, diced", "Dairy"), (1, "", "egg", "Dairy"), (300, "ml", "thickened cream", "Dairy")],
  "steps": [("Line a 23cm pie dish with one pastry sheet and chill it.", 10), ("Toss the apples with the sugar, cinnamon, cornflour and lemon juice and pile into the case, dotting with butter.", 10), ("Cut the second sheet into strips and weave a lattice over the top, then brush with beaten egg.", 12), ("Bake at 190C until golden and bubbling, about 50 minutes.", 50), ("Cool for 40 minutes so the filling sets.", 40), ("Whip the cream and serve the pie warm in wedges.", 4)]},
 {"n": "Cream soda float", "course": "d",
  "line": "Cold cream soda poured over vanilla ice cream in a tall glass, a cheap treat at the counter.",
  "note": "Vanilla cream soda poured over a scoop of vanilla ice cream in a tall glass, with a long spoon.",
  "prep": 5, "cook": 0, "ahead": "Chill the cream soda and glasses a day ahead; scoop and pour to serve",
  "ing": [(1.25, "l", "vanilla cream soda, chilled", "Drinks"), (500, "ml", "vanilla ice cream", "Frozen")],
  "steps": [("Put a big scoop of ice cream into each of 4 tall chilled glasses.", 2), ("Pour the cream soda slowly over the ice cream and serve with straws and long spoons.", 3)]},
]
