# Charade (1963). Dining car layout, read as a floating restaurant: dinner on a bateau-mouche on the Seine, Paris.
# Sources: Wikipedia via Wikiwand (Charade_(1963_film): plot, Megeve, Les Halles, stamps, filming), IMDb plot summary (dinner at
# "one of the floating restaurants on the Seine", ski lunch), movie-tourist.blogspot.com Charade locations (bateau-mouche between
# Pont d'Arcole and Pont Notre-Dame), TV Tropes Film/Charade (Reggie eats in most scenes), themotionpictures.net "favorite things
# about Charade" (ice cream spilled on Peter, the game with the oranges), moviequotes.com Charade quotes, PBS American Masters
# "Quotable Cary". Quote checked on moviequotes.com and themotionpictures.net.
FILM = {"id": "Charade (1963)", "theme": "romcom",
        "T": "Dinner on the Seine. Trust nobody at the table.",
        "D": "A young widow in Paris is chased by her late husband's wartime partners for a fortune she never knew she had, helped by a charming stranger with too many names.",
        "P": "Serve the mains when Reggie and Peter sit down to dinner on the Seine."}
FORMAT = {"format": "diningcar", "era": "1960s", "tone": "glossy"}
PALETTE = {"dark": "#1d2230", "accent": "#c0763a"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = ["It is infuriating that your unhappiness does not turn to fat!"]
FLAVOUR = {"venue": "Bateau-Mouche on the Seine", "sign": "Dinner afloat, past Notre-Dame",
           "note": {"text": "It is infuriating that your unhappiness does not turn to fat!", "by": "Sylvie Gaudet", "kind": "quote"},
           "winks": ["The orange game at the nightclub", "The stamps on Charles's last letter", "Punch and Judy on the Champs-Élysées", "The trapdoor at the Comédie-Française"],
           "prop": {"kind": "ticket", "title": "Bateau-Mouche", "lines": ["Dinner on the river", "Table for two"]},
           "number": "250", "currency": "F", "country": "FR", "priceK": 1.2,
           "words": {"Fine dining at full speed.": "Fine dining on the river.",
                     "Out the window, first class all the way.": "Out the window, Notre-Dame by night.",
                     "Heard in the club car": "Heard on deck",
                     "Dining Car, car": "Dinner Cruise, table",
                     "Dinner Timetable": "Dinner on the River",
                     "Dining Car": "Dinner Cruise",
                     "Present to the steward": "Show the maître d'",
                     "The Steward": "The Maître d'"}}
HOUSE = {"s": {"n": "Radishes, cold butter and sea salt", "note": "Crisp radishes with cold salted butter and warm baguette, set on every table before the boat leaves.", "meat": False},
         "d": {"n": "Café crème to finish", "note": "Strong black coffee with hot milk, poured as the boat turns back for the quay.", "alc": False}}
TRIVIA = [{"q": "What does Reggie Lampert do for a living?", "a": ["Simultaneous interpreter", "Stamp dealer", "Ski instructor", "Embassy secretary"], "c": 0},
          {"q": "Where do Reggie and Peter Joshua first meet?", "a": ["A ski resort in Megève", "The American Embassy", "A nightclub in Paris", "The Comédie-Française"], "c": 0},
          {"q": "What were the stamps on Charles's envelope worth?", "a": ["$250,000", "$25,000", "$1 million", "$2,500"], "c": 0}]
DISHES = [
 {"n": "Les Halles onion soup gratinée", "course": "s",
  "line": "Slow-browned onions in beef broth under baguette and melted gruyère, as the night market ate it.",
  "note": "Deep brown onion soup in beef broth with gruyère toast on top.",
  "prep": 15, "cook": 70, "ahead": "Make the soup up to 2 days ahead and keep it in the fridge; reheat, top and grill to serve",
  "ing": [(1, "kg", "brown onions, thinly sliced", "Produce"), (60, "g", "butter", "Dairy"), (1, "tbsp", "plain flour", "Pantry"), (1.5, "l", "beef stock", "Pantry"), (3, "", "thyme sprigs", "Produce"), (1, "", "bay leaf", "Spices"), (1, "tbsp", "red wine vinegar", "Pantry"), (8, "", "slices baguette", "Bakery"), (200, "g", "gruyère, grated", "Dairy")],
  "steps": [("Slice the onions thinly.", 10), ("Melt the butter in a heavy pot and cook the onions over low heat, stirring often, until deep brown and sticky.", 45), ("Stir in the flour for a minute or two.", 2), ("Add the stock, thyme and bay leaf and simmer for 15 minutes.", 15), ("Stir in the vinegar and season with salt and pepper.", 2), ("Toast the baguette slices until crisp.", 5), ("Ladle the soup into ovenproof bowls, float the toast on top, cover with gruyère and grill until bubbling and brown.", 6)],
  "alt": {"veg": {"n": "Les Halles onion soup gratinée (vegetarian)", "note": "Deep brown onions in a dark mushroom broth under toast and melted gruyère.", "prep": 15, "cook": 70, "ahead": "Make the mushroom broth soup up to 2 days ahead; reheat, top and grill to serve",
                  "ing": [(1, "kg", "brown onions, thinly sliced", "Produce"), (60, "g", "butter", "Dairy"), (1, "tbsp", "plain flour", "Pantry"), (1.5, "l", "vegetable stock", "Pantry"), (10, "g", "dried porcini mushrooms", "Pantry"), (1, "tbsp", "soy sauce", "Pantry"), (3, "", "thyme sprigs", "Produce"), (1, "tbsp", "red wine vinegar", "Pantry"), (8, "", "slices baguette", "Bakery"), (200, "g", "gruyère, grated", "Dairy")],
                  "steps": [("Slice the onions and soak the porcini in a cup of the hot stock.", 10), ("Cook the onions slowly in the butter, stirring often, until deep brown.", 45), ("Stir in the flour, then add the stock, chopped porcini with their liquid, soy sauce and thyme and simmer for 15 minutes.", 17), ("Add the vinegar and season.", 2), ("Toast the baguette, float it on the soup in ovenproof bowls, cover with gruyère and grill until bubbling.", 11)]}}},
 {"n": "Coquilles Saint-Jacques", "course": "s",
  "line": "Scallops and mushrooms baked in the shell with cream, lemon and gruyère, for a big eater like Reggie.",
  "note": "Scallops and mushrooms in a lemony cream sauce, baked in shells under gruyère crumbs.",
  "prep": 20, "cook": 20, "ahead": "Make the mushroom sauce up to a day ahead and keep it cold; add the scallops, fill the shells and bake to serve",
  "ing": [(12, "", "scallops, roe off", "Seafood"), (200, "g", "button mushrooms, finely sliced", "Produce"), (1, "", "French shallot, finely chopped", "Produce"), (40, "g", "butter", "Dairy"), (2, "tbsp", "plain flour", "Pantry"), (250, "ml", "milk", "Dairy"), (125, "ml", "thickened cream", "Dairy"), (1, "", "lemon, zested and juiced", "Produce"), (60, "g", "gruyère, grated", "Dairy"), (30, "g", "fresh breadcrumbs", "Bakery"), (4, "", "scallop shells or small gratin dishes", "Pantry")],
  "steps": [("Pat the scallops dry and slice each one into 2 discs.", 5), ("Melt the butter and cook the shallot and mushrooms until soft and their juice has gone.", 6), ("Stir in the flour, then whisk in the milk and cream and simmer until thick.", 6), ("Add the lemon zest and juice and season.", 2), ("Fold the raw scallops through the hot sauce off the heat.", 3), ("Spoon into the shells, scatter over the gruyère and breadcrumbs.", 5), ("Bake at 220°C until golden and bubbling.", 10)],
  "alt": {"veg": {"n": "Coquilles of mushroom and leek (vegetarian)", "note": "Mushrooms and leeks baked in shells in lemony cream under gruyère crumbs.", "prep": 20, "cook": 20, "ahead": "Make the leek and mushroom filling up to a day ahead; fill the shells and bake to serve",
                  "ing": [(1, "", "leek, white part, thinly sliced", "Produce"), (300, "g", "button mushrooms, quartered", "Produce"), (1, "", "French shallot, finely chopped", "Produce"), (40, "g", "butter", "Dairy"), (2, "tbsp", "plain flour", "Pantry"), (250, "ml", "milk", "Dairy"), (125, "ml", "thickened cream", "Dairy"), (1, "", "lemon, zested and juiced", "Produce"), (60, "g", "gruyère, grated", "Dairy"), (30, "g", "fresh breadcrumbs", "Bakery")],
                  "steps": [("Cook the leek, shallot and mushrooms in the butter until soft and golden.", 12), ("Stir in the flour, then whisk in the milk and cream and simmer until thick.", 6), ("Add the lemon and season.", 2), ("Spoon into shells or small dishes, top with gruyère and crumbs.", 5), ("Bake at 220°C until golden and bubbling.", 10)]}}},
 {"n": "Sole meunière", "course": "m",
  "line": "Floured sole fried in nutty brown butter with lemon, capers and parsley, and little boiled potatoes.",
  "note": "Pan-fried sole in brown butter with lemon, capers and parsley, small buttered potatoes.",
  "prep": 10, "cook": 30, "ahead": "Boil the potatoes up to a day ahead and warm them in butter; fry the fish to serve",
  "ing": [(8, "", "sole or flounder fillets", "Seafood"), (50, "g", "plain flour", "Pantry"), (2, "tbsp", "olive oil", "Pantry"), (120, "g", "butter", "Dairy"), (2, "", "lemons", "Produce"), (2, "tbsp", "small capers, rinsed", "Pantry"), (0.5, "cup", "flat-leaf parsley, chopped", "Produce"), (600, "g", "small potatoes", "Produce")],
  "steps": [("Boil the potatoes in salted water until tender, drain and toss with a knob of the butter.", 20), ("Season the fish and dust it lightly with flour.", 3), ("Fry the fillets in the oil and a little butter, 2 to 3 minutes a side, in batches, and keep warm.", 10), ("Wipe the pan, add the rest of the butter and cook until it smells nutty and turns brown.", 3), ("Take off the heat and add the juice of 1 lemon, the capers and parsley.", 2), ("Spoon the butter over the fish and serve with lemon wedges and the potatoes.", 3)],
  "alt": {"veg": {"n": "Cauliflower meunière (vegetarian)", "note": "Golden cauliflower steaks in brown butter with lemon, capers and parsley, small potatoes.", "prep": 10, "cook": 35, "ahead": "Boil the potatoes up to a day ahead; roast the cauliflower to serve",
                  "ing": [(1, "", "large cauliflower, cut into 4 thick steaks", "Produce"), (2, "tbsp", "olive oil", "Pantry"), (120, "g", "butter", "Dairy"), (2, "", "lemons", "Produce"), (2, "tbsp", "small capers, rinsed", "Pantry"), (0.5, "cup", "flat-leaf parsley, chopped", "Produce"), (600, "g", "small potatoes", "Produce")],
                  "steps": [("Boil the potatoes in salted water until tender and toss with a knob of the butter.", 20), ("Brown the cauliflower steaks in the oil, then roast at 220°C until tender.", 20), ("Brown the rest of the butter, then add lemon juice, capers and parsley.", 4), ("Spoon over the cauliflower and serve with the potatoes.", 3)]}}},
 {"n": "Steak au poivre with frites", "course": "m",
  "line": "Pepper-crusted sirloin in green peppercorn cream with thin golden frites, for a man with four names.",
  "note": "Peppered sirloin, green peppercorn cream sauce and double-fried frites.",
  "prep": 20, "cook": 45, "ahead": "Cut the potatoes and give them their first fry up to a day ahead; cook the steaks and second fry to serve",
  "ing": [(4, "", "sirloin (porterhouse) steaks, about 250g each", "Meat"), (2, "tbsp", "black peppercorns, coarsely crushed", "Spices"), (1, "tbsp", "olive oil", "Pantry"), (40, "g", "butter", "Dairy"), (1, "", "French shallot, finely chopped", "Produce"), (250, "ml", "beef stock", "Pantry"), (150, "ml", "thickened cream", "Dairy"), (2, "tbsp", "green peppercorns in brine, drained", "Pantry"), (1, "tsp", "Dijon mustard", "Pantry"), (1, "kg", "floury potatoes", "Produce"), (2, "l", "vegetable oil, for frying", "Pantry")],
  "steps": [("Cut the potatoes into thin chips, rinse in cold water and dry well.", 15), ("Fry in batches at 160°C until soft but pale, then drain.", 10), ("Press the crushed pepper into both sides of the steaks and salt them.", 5), ("Sear the steaks in the oil and half the butter, 3 to 4 minutes a side for medium-rare, then rest.", 10), ("Soften the shallot in the pan, add the stock and boil until reduced by half.", 8), ("Stir in the cream, green peppercorns, mustard and the rest of the butter and simmer until it coats a spoon.", 4), ("Fry the chips again at 190°C until crisp and golden, and salt them.", 6), ("Serve the steaks with the sauce poured over and the frites alongside.", 3)],
  "alt": {"veg": {"n": "Mushroom au poivre with frites (vegetarian)", "note": "Pepper-crusted portobellos in green peppercorn cream with double-fried frites.", "prep": 20, "cook": 45, "ahead": "Give the chips their first fry up to a day ahead; cook the mushrooms and second fry to serve",
                  "ing": [(8, "", "large portobello mushrooms", "Produce"), (2, "tbsp", "black peppercorns, coarsely crushed", "Spices"), (2, "tbsp", "olive oil", "Pantry"), (40, "g", "butter", "Dairy"), (1, "", "French shallot, finely chopped", "Produce"), (250, "ml", "vegetable stock", "Pantry"), (150, "ml", "thickened cream", "Dairy"), (2, "tbsp", "green peppercorns in brine, drained", "Pantry"), (1, "tsp", "Dijon mustard", "Pantry"), (1, "kg", "floury potatoes", "Produce"), (2, "l", "vegetable oil, for frying", "Pantry")],
                  "steps": [("Cut, rinse and dry the chips.", 15), ("Fry in batches at 160°C until soft but pale, then drain.", 10), ("Press the pepper into the mushroom caps and roast them with the oil at 220°C until juicy.", 15), ("Soften the shallot in the butter, add the stock and reduce by half, then stir in the cream, green peppercorns and mustard.", 12), ("Fry the chips again at 190°C until crisp and serve with the mushrooms and sauce.", 9)]}}},
 {"n": "Profiteroles with hot chocolate sauce", "course": "w",
  "line": "Choux puffs filled with vanilla ice cream under hot dark chocolate, kept well clear of Peter's suit.",
  "note": "Little choux buns filled with vanilla ice cream and hot chocolate sauce.",
  "prep": 35, "cook": 45, "ahead": "Bake the choux buns up to 2 days ahead and keep them airtight; crisp in the oven, fill and sauce to serve",
  "ing": [(75, "g", "butter", "Dairy"), (185, "ml", "water", "Pantry"), (1, "tsp", "caster sugar", "Pantry"), (110, "g", "plain flour", "Pantry"), (3, "", "eggs", "Dairy"), (1, "l", "vanilla ice cream", "Frozen"), (150, "g", "dark chocolate, chopped", "Pantry"), (150, "ml", "thickened cream", "Dairy"), (1, "tbsp", "golden syrup", "Pantry")],
  "steps": [("Bring the water, butter, sugar and a pinch of salt to the boil.", 3), ("Tip in the flour all at once and beat over the heat until the dough leaves the sides of the pan.", 3), ("Cool for a few minutes, then beat in the eggs one at a time until glossy.", 7), ("Pipe or spoon 20 small mounds onto lined trays.", 6), ("Bake at 200°C until puffed and deep golden, then pierce each one to let the steam out.", 25), ("Leave the buns to cool completely.", 20), ("Heat the cream and golden syrup, pour over the chocolate and stir until smooth.", 5), ("Split the buns and fill each with a small scoop of ice cream.", 6), ("Pile into bowls and pour over the hot sauce at the table.", 3)]},
 {"n": "Kir royal", "course": "d",
  "line": "Blackcurrant cassis topped with cold champagne, raised as the boat glides under the bridges.",
  "note": "Crème de cassis under chilled champagne.",
  "prep": 5, "cook": 0, "ahead": "Chill the champagne and flutes well; pour to order",
  "ing": [(80, "ml", "crème de cassis", "Bottle shop"), (1, "", "x 750ml bottle champagne, chilled", "Bottle shop")],
  "steps": [("Pour 20ml of cassis into each of 4 chilled flutes.", 2), ("Top slowly with the champagne and serve straight away.", 3)],
  "alt": {"af": {"n": "Kir royal (alcohol-free)", "note": "Blackcurrant syrup under chilled sparkling white grape juice, in tall flutes.", "prep": 5, "cook": 0, "ahead": "Chill the sparkling grape juice and flutes; pour to order",
                 "ing": [(80, "ml", "blackcurrant cordial", "Drinks"), (750, "ml", "sparkling white grape juice, chilled", "Drinks")],
                 "steps": [("Pour 20ml of blackcurrant cordial into each of 4 chilled flutes.", 2), ("Top slowly with the sparkling grape juice.", 3)]}}},
]
