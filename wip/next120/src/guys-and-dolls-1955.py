# Guys and Dolls (1955). Deli layout, Mindy's on Broadway, the night Nathan tries to bet Sky on the cheesecake.
# Sources opened: Wikipedia "Guys and Dolls (film)" (plot: the Havana bet made at Mindy's, the 14-year engagement, the sewer game, cast),
# Filmsite "Guys and Dolls" (the Mindy's scene: Sky's steak, Nathan's $1,000 cheesecake or strudel bet, Sky declines),
# Wikiquote "Guys and Dolls" (Mindy's exchange, cider in the ear), Moviemistakes quotes page (Mindy's cheesecake lines, cider line),
# TCM "Trivia: Guys and Dolls (1955)", Wikipedia "Lindy's" (Runyon's model for Mindy's, its cheesecake).
# Quote check: "Daddy, I got cider in my ear." read on Wikiquote and Moviemistakes. No song lyrics or song titles anywhere.
FILM = {"id": "Guys and Dolls (1955)", "theme": "deli",
        "T": "Never bet a man on the cheesecake.",
        "D": "A Broadway gambler bets a high roller he can't take a mission sergeant to dinner in Havana.",
        "P": "Cut the cheesecake when Nathan offers Sky a bet on it at Mindy's."}
FORMAT = {"format": "deli", "era": "1950s", "tone": "playful"}
PALETTE = {"dark": "#14213d", "accent": "#e63946"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = ["Daddy, I got cider in my ear."]
FLAVOUR = {"venue": "Mindy's", "sign": "Mindy's, Broadway, New York",
           "note": {"text": "Daddy, I got cider in my ear.", "by": "Sky Masterson", "kind": "quote"},
           "winks": ["The $1,000 bet on Havana", "The Save-a-Soul Mission band", "Fourteen years engaged to Adelaide", "The crap game down in the sewer", "Sky's roll for a room full of sinners"],
           "prop": {"kind": "ticket", "title": "Nathan's marker", "lines": ["Cheesecake or strudel?", "No bet, says Sky"]},
           "number": "14", "words": {}}
HOUSE = {"s": {"n": "Apple strudel slices", "note": "Sliced apple, raisins and cinnamon rolled in paper-thin pastry, the other side of the bet.", "meat": False},
         "d": {"n": "Bottomless black coffee", "note": "Hot black coffee in heavy white cups, poured until the sun comes up over Broadway.", "alc": False}}
TRIVIA = [
 {"q": "Damon Runyon based Mindy's on which real Broadway restaurant?", "a": ["Sardi's", "Katz's", "Lindy's", "Delmonico's"], "c": 2},
 {"q": "How many years have Nathan and Adelaide been engaged?", "a": ["14", "7", "10", "21"], "c": 0},
 {"q": "Who plays Nathan Detroit?", "a": ["Marlon Brando", "Frank Sinatra", "Gene Kelly", "Stubby Kaye"], "c": 1},
]
DISHES = [
 {"n": "Matzo ball soup", "course": "s",
  "line": "Golden chicken broth with fluffy matzo balls, carrot and dill, for the late crowd off Broadway.",
  "note": "Chicken broth with matzo balls, carrot and dill.",
  "prep": 20, "cook": 140, "ahead": "Make the broth and the matzo mix up to 2 days ahead; roll and simmer the balls on the day",
  "ing": [(1.2, "kg", "chicken pieces, thighs and wings", "Meat"), (2, "", "carrots, 1 whole and 1 sliced", "Produce"), (2, "", "celery sticks", "Produce"), (1, "", "brown onion, halved", "Produce"), (1, "", "bunch dill", "Produce"), (2, "", "bay leaves", "Spices"), (125, "g", "matzo meal", "Pantry"), (4, "", "eggs", "Dairy"), (60, "ml", "vegetable oil or melted chicken fat", "Pantry"), (60, "ml", "soda water", "Drinks")],
  "steps": [("Cover the chicken, whole carrot, celery, onion, bay leaves and dill stalks with 2.5 L cold water and simmer gently, skimming, for the broth.", 90), ("Beat the eggs, oil, soda water and a good pinch of salt into the matzo meal and chill to firm up.", 30), ("Strain the broth, season it well, and shred some of the chicken back in with the sliced carrot.", 5), ("Roll the matzo mix into walnut-sized balls with wet hands and simmer them in salted water, covered, until puffed.", 30), ("Ladle the broth over the matzo balls and scatter with chopped dill.", 5)],
  "alt": {"veg": {"n": "Matzo ball soup (vegetarian)", "note": "Golden vegetable broth with matzo balls, carrot and dill.", "prep": 20, "cook": 95, "ahead": "Make the vegetable broth and the matzo mix up to 2 days ahead; simmer the balls on the day",
                  "ing": [(3, "", "carrots, 2 whole and 1 sliced", "Produce"), (3, "", "celery sticks", "Produce"), (2, "", "brown onions, halved", "Produce"), (1, "", "parsnip", "Produce"), (1, "", "bunch dill", "Produce"), (2, "", "bay leaves", "Spices"), (1, "tsp", "ground turmeric", "Spices"), (125, "g", "matzo meal", "Pantry"), (4, "", "eggs", "Dairy"), (60, "ml", "vegetable oil", "Pantry"), (60, "ml", "soda water", "Drinks")],
                  "steps": [("Simmer the whole carrots, celery, onions, parsnip, bay leaves, turmeric and dill stalks in 2 L water for a golden broth.", 45), ("Beat the eggs, oil, soda water and salt into the matzo meal and chill to firm up.", 30), ("Strain and season the broth and add the sliced carrot.", 5), ("Roll the mix into balls and simmer, covered, in salted water until puffed.", 30), ("Ladle the broth over the balls with chopped dill.", 5)]}}},
 {"n": "Potato knishes with brown mustard", "course": "s",
  "line": "Flaky baked pastry packed with peppered potato and slow-fried onion, deli brown mustard on the side.",
  "note": "Baked pastry filled with potato and fried onion, brown mustard.",
  "prep": 40, "cook": 75, "ahead": "Make the filling up to 2 days ahead, or bake the knishes a day ahead and warm them in the oven",
  "ing": [(300, "g", "plain flour", "Pantry"), (1, "tsp", "baking powder", "Pantry"), (3, "", "eggs, 1 for glazing", "Dairy"), (80, "ml", "vegetable oil", "Pantry"), (1, "tsp", "white vinegar", "Pantry"), (800, "g", "floury potatoes, peeled", "Produce"), (2, "", "brown onions, finely chopped", "Produce"), (40, "g", "butter", "Dairy"), (1, "tsp", "cracked black pepper", "Spices"), (4, "tbsp", "brown deli mustard", "Pantry")],
  "steps": [("Mix the flour, baking powder, 2 eggs, oil, vinegar, a pinch of salt and about 80ml warm water into a soft dough, then rest it covered.", 30), ("Boil the potatoes until tender, drain well and mash.", 20), ("Fry the onions slowly in the butter until deep golden and stir them into the potato with plenty of pepper and salt.", 15), ("Roll the dough thin, lay a log of filling along it, roll up, twist into 8 pieces and press each into a round with the filling showing on top.", 15), ("Brush with beaten egg and bake at 190C until golden.", 30), ("Serve warm with the brown mustard.", 5)]},
 {"n": "Hot pastrami on rye", "course": "m",
  "line": "Peppered smoked beef piled on seeded rye, brown mustard and a sour pickle, the gamblers' order.",
  "note": "Steamed pastrami on seeded rye with mustard and a pickle.",
  "prep": 10, "cook": 15, "ahead": "Buy the pastrami sliced on the day; steam and stack to order",
  "ing": [(700, "g", "beef pastrami, thinly sliced", "Deli"), (8, "", "slices seeded rye bread", "Bakery"), (4, "tbsp", "brown deli mustard", "Pantry"), (4, "", "large sour dill pickles", "Pantry"), (250, "g", "coleslaw", "Produce")],
  "steps": [("Steam the pastrami in a covered steamer or colander over simmering water until hot and soft.", 10), ("Lightly warm the rye bread.", 3), ("Spread the bread with mustard, pile on the pastrami and close the sandwiches.", 7), ("Cut in half and serve with a pickle and coleslaw.", 5)],
  "alt": {"veg": {"n": "Smoked mushroom on rye (vegetarian)", "note": "Peppered smoky mushrooms and Swiss cheese on seeded rye, mustard and a pickle.", "prep": 10, "cook": 20, "ahead": "Slice the mushrooms up to a day ahead; cook and stack to order",
                  "ing": [(600, "g", "king brown mushrooms, thinly sliced", "Produce"), (2, "tbsp", "olive oil", "Pantry"), (2, "tsp", "smoked paprika", "Spices"), (1, "tsp", "ground coriander", "Spices"), (2, "tsp", "cracked black pepper", "Spices"), (1, "tbsp", "soy sauce", "Pantry"), (8, "", "slices Swiss cheese", "Dairy"), (8, "", "slices seeded rye bread", "Bakery"), (4, "tbsp", "brown deli mustard", "Pantry"), (4, "", "large sour dill pickles", "Pantry")],
                  "steps": [("Fry the mushrooms in the oil in a hot frying pan with the paprika, coriander and pepper until browned.", 12), ("Splash in the soy and lay the cheese over to melt.", 3), ("Spread the rye with mustard and stack in the mushrooms and cheese.", 10), ("Cut and serve with a pickle.", 5)]}}},
 {"n": "Sirloin steak and eggs with hash browns", "course": "m",
  "line": "Rare-seared sirloin with two fried eggs and crisp hash browns, the steak Sky orders at Mindy's.",
  "note": "Rare sirloin, fried eggs and hash browns.",
  "prep": 10, "cook": 25, "ahead": "Grate and squeeze the potatoes up to a few hours ahead and keep them in the fridge; cook to order",
  "ing": [(4, "", "sirloin steaks, about 250g each", "Meat"), (8, "", "eggs", "Dairy"), (800, "g", "floury potatoes, peeled and coarsely grated", "Produce"), (1, "", "small brown onion, grated", "Produce"), (60, "g", "butter", "Dairy"), (3, "tbsp", "vegetable oil", "Pantry"), (2, "tbsp", "chopped parsley", "Produce")],
  "steps": [("Squeeze the grated potato and onion dry in a clean tea towel and season well.", 5), ("Press the potato into a hot oiled frying pan in 4 flat cakes and cook until deep golden on both sides.", 15), ("Season the steaks and sear them in a very hot pan for about 3 minutes a side for rare, then rest.", 8), ("Fry the eggs in the butter until the whites are set.", 4), ("Plate the steaks with the eggs and hash browns and scatter with parsley.", 3)],
  "alt": {"veg": {"n": "Mushroom steak and eggs with hash browns (vegetarian)", "note": "Seared field mushrooms, fried eggs and crisp hash browns.", "prep": 10, "cook": 25, "ahead": "Grate and squeeze the potatoes up to a few hours ahead and keep them in the fridge; cook to order",
                  "ing": [(8, "", "large field mushrooms", "Produce"), (2, "", "garlic cloves, crushed", "Produce"), (8, "", "eggs", "Dairy"), (800, "g", "floury potatoes, peeled and coarsely grated", "Produce"), (1, "", "small brown onion, grated", "Produce"), (60, "g", "butter", "Dairy"), (3, "tbsp", "vegetable oil", "Pantry"), (2, "tbsp", "chopped parsley", "Produce")],
                  "steps": [("Squeeze the potato and onion dry and season.", 5), ("Fry the potato in 4 flat cakes until deep golden.", 15), ("Sear the mushrooms with the garlic and some of the butter until tender.", 8), ("Fry the eggs in the rest of the butter.", 4), ("Plate with parsley.", 3)]}}},
 {"n": "Mindy's cheesecake", "course": "w",
  "line": "Dense cream cheese filling with lemon and vanilla on a graham cracker crust, half of Nathan's bet.",
  "note": "New York cream cheese cheesecake on a graham cracker crust.",
  "prep": 25, "cook": 615, "ahead": "Bake the day before; it needs a night in the fridge to set",
  "ing": [(200, "g", "digestive or wheatmeal biscuits", "Pantry"), (80, "g", "butter, melted", "Dairy"), (1, "kg", "cream cheese, at room temperature", "Dairy"), (250, "g", "caster sugar", "Pantry"), (2, "tbsp", "plain flour", "Pantry"), (4, "", "eggs", "Dairy"), (150, "g", "sour cream", "Dairy"), (1, "", "lemon, zested", "Produce"), (2, "tsp", "vanilla extract", "Pantry")],
  "steps": [("Crush the biscuits, mix with the butter and press into a lined 23cm springform tin, then bake at 170C.", 15), ("Beat the cream cheese, sugar and flour until smooth, then beat in the eggs one at a time with the sour cream, lemon zest and vanilla.", 10), ("Pour over the base and bake at 160C until set at the edges with a slight wobble in the middle.", 70), ("Turn off the oven and leave it inside with the door ajar to cool slowly.", 60), ("Chill overnight before cutting.", 480), ("Cut into wedges with a hot knife.", 5)]},
 {"n": "New York egg cream", "course": "d",
  "line": "Chocolate syrup and cold milk whipped with fizzing seltzer to a foamy white head, no egg, no cream.",
  "note": "Chocolate syrup, cold milk and seltzer, stirred to a foam.",
  "prep": 5, "cook": 0, "ahead": "Chill the milk, glasses and soda water well; mix to order",
  "ing": [(8, "tbsp", "chocolate syrup", "Pantry"), (500, "ml", "full cream milk, very cold", "Dairy"), (1, "l", "soda water, very cold", "Drinks")],
  "steps": [("Spoon 2 tbsp chocolate syrup into each tall chilled glass and pour in the cold milk.", 2), ("Pour in the soda water fast over the back of a spoon, stirring hard so a thick white foam rises to the top.", 3)]},
]
