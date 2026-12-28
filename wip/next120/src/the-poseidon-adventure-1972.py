# The Poseidon Adventure (1972). Reception layout used for the New Year's Eve dinner in the SS Poseidon's dining room, the night the wave hits.
# Sources opened: Wikipedia "The Poseidon Adventure (1972 film)" (plot, cast, New York to Athens, dining room, Christmas tree ladder, Queen Mary,
# awards), IMDb synopsis (s.media-imdb.com: Rogos invited to the captain's table, Rosens going to Israel to meet their grandson, Martin a
# health-conscious haberdasher, Nonnie and her band rehearsing for New Year's, Robin and the engine room), whatsafterthemovie summary,
# filmsite.org, TV Tropes, Tropedia, Wikiquote, moviemistakes.com quotes page 2.
# Quote check: "Resolve to fight for yourselves, and for others, for those you love." read word for word on Wikiquote and on moviemistakes
# (Scott's New Year sermon).
FILM = {"id": "The Poseidon Adventure (1972)", "theme": "adventure",
        "T": "Last voyage, last night of the year.",
        "D": "On New Year's Eve a tidal wave rolls an old liner over, and a preacher leads a few survivors up toward the hull.",
        "P": "Pour the champagne cocktails as the New Year comes in on board."}
FORMAT = {"format": "reception", "era": "1970s", "tone": "grand"}
PALETTE = {"dark": "#0e1a2b", "accent": "#c9a227"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = ["Resolve to fight for yourselves, and for others, for those you love."]
FLAVOUR = {"venue": "SS Poseidon Dining Room", "sign": "New Year's Eve, New York to Athens",
           "note": {"text": "Resolve to fight for yourselves, and for others, for those you love.", "by": "Reverend Frank Scott", "kind": "quote"},
           "winks": ["Robin and the propeller shaft", "Belle, a swimming champion once", "The Christmas tree ladder", "Nonnie and the band at midnight", "Linarcos wants full speed"],
           "prop": {"kind": "ticket", "title": "Passage Ticket", "lines": ["SS Poseidon, last voyage", "New York to Athens"]},
           "number": "1",
           "reception": {"guest": "Mr and Mrs Rogo", "table": "The Captain's Table", "seat": "Second honeymoon, by invitation", "heading": "New Year's Eve Dinner",
                         "tables": ["The Captain's Table", "Mr and Mrs Rosen", "Mr Martin, party of one", "Susan and Robin Shelby", "Reverend Scott"]}}
HOUSE = {"s": {"n": "Parker House rolls", "note": "Soft folded dinner rolls brushed with butter, warm in a silver basket with butter curls.", "meat": False},
         "d": {"n": "Ouzo and iced water", "note": "Anise spirit poured over ice and turned cloudy with cold water, a Greek nightcap.", "alc": True}}
TRIVIA = [
 {"q": "Which real ocean liner was used for some of the filming?", "a": ["RMS Queen Mary", "SS United States", "Queen Elizabeth 2", "SS Normandie"], "c": 0},
 {"q": "What do the survivors climb to get out of the upturned dining room?", "a": ["A rope ladder", "A stack of tables", "A Christmas tree", "A grand piano"], "c": 2},
 {"q": "Who won the Golden Globe for Best Supporting Actress for the film?", "a": ["Stella Stevens", "Shelley Winters", "Carol Lynley", "Pamela Sue Martin"], "c": 1},
]
DISHES = [
 {"n": "Shrimp cocktail on crushed ice", "course": "s",
  "line": "Poached jumbo shrimp on shredded lettuce with horseradish cocktail sauce, in chilled glasses.",
  "note": "Poached shrimp on shredded iceberg lettuce with a tomato and horseradish cocktail sauce and lemon wedges.",
  "prep": 20, "cook": 30, "ahead": "Poach the prawns and mix the sauce up to a day ahead and keep them cold; build the glasses to serve",
  "ing": [(800, "g", "raw king prawns, peeled with tails on", "Seafood"), (1, "", "lemon, halved, plus 1 in wedges", "Produce"), (2, "", "bay leaves", "Spices"), (125, "ml", "tomato sauce", "Pantry"), (2, "tbsp", "creamed horseradish", "Pantry"), (1, "tsp", "Worcestershire sauce", "Pantry"), (4, "", "drops hot sauce", "Pantry"), (0.25, "", "iceberg lettuce, finely shredded", "Produce"), (1, "", "bag of ice", "Frozen")],
  "steps": [("Bring a pot of salted water to the boil with the lemon halves and bay leaves.", 8), ("Drop in the prawns, take off the heat and leave until pink and just firm, then lift into iced water.", 5), ("Drain and dry the prawns and chill them.", 30), ("Stir the tomato sauce, horseradish, Worcestershire, hot sauce and a squeeze of lemon together.", 3), ("Fill 4 glasses with lettuce over crushed ice, hang the prawns on the rims and spoon sauce in the middle, lemon wedges on the side.", 4)],
  "alt": {"veg": {"n": "Avocado cocktail on crushed ice (vegetarian)", "note": "Diced avocado and hearts of palm on shredded lettuce with a tomato and horseradish cocktail sauce.",
                  "prep": 15, "cook": 0, "ahead": "Mix the sauce up to 2 days ahead and chill; dice the avocado just before serving",
                  "ing": [(2, "", "ripe avocados", "Produce"), (1, "", "x 400g tin hearts of palm, drained and sliced", "Pantry"), (1, "", "lemon, plus 1 in wedges", "Produce"), (125, "ml", "tomato sauce", "Pantry"), (2, "tbsp", "creamed horseradish", "Pantry"), (4, "", "drops hot sauce", "Pantry"), (0.25, "", "iceberg lettuce, finely shredded", "Produce")],
                  "steps": [("Stir the tomato sauce, horseradish, hot sauce and a squeeze of lemon together.", 3), ("Dice the avocado and toss it with the hearts of palm and a little lemon juice.", 6), ("Fill 4 glasses with lettuce, pile in the avocado mix and spoon over the sauce, lemon wedges on the side.", 4)]}}},
 {"n": "Spinach and feta spanakopita", "course": "s",
  "line": "Crisp filo triangles of spinach, feta, dill and scallions, a Greek welcome for the crossing.",
  "note": "Filo pastry triangles filled with spinach, feta, dill and scallions, baked crisp and golden.",
  "prep": 35, "cook": 25, "ahead": "Fold the triangles up to a day ahead and chill on a tray, or freeze; bake to serve",
  "ing": [(500, "g", "frozen chopped spinach, thawed and squeezed dry", "Frozen"), (200, "g", "feta, crumbled", "Dairy"), (4, "", "spring onions, finely sliced", "Produce"), (0.5, "", "bunch dill, chopped", "Produce"), (1, "", "egg", "Dairy"), (0.25, "tsp", "ground nutmeg", "Spices"), (12, "", "sheets filo pastry", "Frozen"), (100, "g", "butter, melted", "Dairy")],
  "steps": [("Mix the spinach, feta, spring onions, dill, egg, nutmeg and plenty of pepper.", 8), ("Cut the filo into long strips, brush each with butter and fold in a spoonful of filling, flag-style, into triangles.", 25), ("Brush the tops with butter and bake at 190C until crisp and golden.", 25), ("Pile onto a platter and serve warm.", 3)]},
 {"n": "Roast prime rib with Yorkshire pudding", "course": "m",
  "line": "Rib of beef roasted pink and carved at the table, Yorkshire pudding and horseradish cream.",
  "note": "Standing rib roast of beef cooked pink, with Yorkshire puddings, pan juices and whipped horseradish cream.",
  "prep": 25, "cook": 135, "ahead": "Make the batter and the horseradish cream up to a day ahead and chill; roast the beef on the night",
  "ing": [(2, "kg", "beef standing rib roast (3 bones), at room temperature", "Meat"), (2, "tbsp", "olive oil", "Pantry"), (2, "tsp", "flaky salt", "Pantry"), (3, "", "eggs", "Dairy"), (150, "g", "plain flour", "Pantry"), (250, "ml", "milk", "Dairy"), (4, "tbsp", "beef dripping or vegetable oil", "Pantry"), (250, "ml", "beef stock", "Pantry"), (150, "ml", "thickened cream", "Dairy"), (2, "tbsp", "creamed horseradish", "Pantry")],
  "steps": [("Whisk the eggs, flour, milk and a pinch of salt to a smooth batter and rest it.", 5), ("Rub the beef with oil, salt and pepper and roast at 220C for 20 minutes, then at 170C until rare to medium rare in the middle.", 90), ("Rest the beef under foil and turn the oven up to 220C.", 10), ("Heat a spoon of dripping in each hole of a 12-hole muffin tin, pour in the batter and bake until puffed and deep golden.", 22), ("Boil the stock in the roasting pan, scraping up the brown bits, to make the juices.", 5), ("Whip the cream to soft peaks and fold in the horseradish.", 4), ("Carve the beef between the bones and serve with the puddings, juices and horseradish cream.", 5)],
  "alt": {"veg": {"n": "Roast portobello mushrooms with Yorkshire pudding (vegetarian)", "note": "Garlic and thyme roast portobello mushrooms with Yorkshire puddings, gravy and horseradish cream.",
                  "prep": 20, "cook": 40, "ahead": "Make the batter and the horseradish cream up to a day ahead and chill; roast the mushrooms on the night",
                  "ing": [(8, "", "large portobello mushrooms", "Produce"), (3, "tbsp", "olive oil", "Pantry"), (2, "", "garlic cloves, crushed", "Produce"), (4, "", "sprigs thyme", "Produce"), (3, "", "eggs", "Dairy"), (150, "g", "plain flour", "Pantry"), (250, "ml", "milk", "Dairy"), (4, "tbsp", "vegetable oil", "Pantry"), (250, "ml", "vegetable stock", "Pantry"), (1, "tbsp", "cornflour", "Pantry"), (150, "ml", "thickened cream", "Dairy"), (2, "tbsp", "creamed horseradish", "Pantry")],
                  "steps": [("Whisk the eggs, flour, milk and a pinch of salt to a smooth batter.", 5), ("Toss the mushrooms with the oil, garlic, thyme, salt and pepper and roast at 220C until tender.", 20), ("Heat a spoon of oil in each hole of a 12-hole muffin tin, pour in the batter and bake until puffed and golden.", 22), ("Simmer the stock with the mushroom pan juices and thicken with the cornflour mixed in a little water.", 5), ("Whip the cream with the horseradish and serve everything together.", 4)]}}},
 {"n": "Baked red snapper plaki", "course": "m",
  "line": "Red snapper baked Greek style under tomato, onion, garlic and parsley, with lemon and bread.",
  "note": "Snapper fillets baked Greek style under tomato, onion, garlic, parsley and olive oil, with lemon.",
  "prep": 20, "cook": 40, "ahead": "Make the tomato and onion sauce up to 2 days ahead and chill; lay the fish on top and bake to serve",
  "ing": [(4, "", "snapper fillets (about 180g each), skin on", "Seafood"), (80, "ml", "olive oil", "Pantry"), (2, "", "brown onions, thinly sliced", "Produce"), (3, "", "garlic cloves, sliced", "Produce"), (1, "", "x 400g tin diced tomatoes", "Pantry"), (1, "tsp", "dried oregano", "Spices"), (0.5, "", "bunch flat-leaf parsley, chopped", "Produce"), (1, "", "lemon, in wedges", "Produce"), (1, "", "crusty loaf", "Bakery")],
  "steps": [("Cook the onions and garlic gently in the oil until soft and sweet.", 15), ("Add the tomatoes, oregano, half the parsley and seasoning and simmer until thick.", 15), ("Spread half the sauce in a baking dish, lay the fish on top skin down, spoon over the rest and bake at 190C until the fish flakes.", 22), ("Scatter with the rest of the parsley and serve with lemon and bread.", 4)],
  "alt": {"veg": {"n": "Baked eggplant plaki (vegetarian)", "note": "Thick eggplant slices baked Greek style under tomato, onion, garlic and parsley, with feta.",
                  "prep": 20, "cook": 50, "ahead": "Make the tomato and onion sauce up to 2 days ahead; roast the eggplant and bake together to serve",
                  "ing": [(2, "", "large eggplants, sliced 2cm thick", "Produce"), (100, "ml", "olive oil", "Pantry"), (2, "", "brown onions, thinly sliced", "Produce"), (3, "", "garlic cloves, sliced", "Produce"), (1, "", "x 400g tin diced tomatoes", "Pantry"), (1, "tsp", "dried oregano", "Spices"), (0.5, "", "bunch flat-leaf parsley, chopped", "Produce"), (100, "g", "feta, crumbled", "Dairy"), (1, "", "crusty loaf", "Bakery")],
                  "steps": [("Brush the eggplant with half the oil, season and roast at 200C until soft and golden.", 25), ("Cook the onions and garlic in the rest of the oil until soft, then add the tomatoes, oregano and half the parsley and simmer until thick.", 25), ("Layer the eggplant and sauce in a dish, crumble over the feta and bake until bubbling.", 15), ("Scatter with parsley and serve with bread.", 4)]}}},
 {"n": "Baked Alaska", "course": "w",
  "line": "Sponge cake with strawberry and vanilla ice cream in browned meringue, a liner's gala dessert.",
  "note": "Sponge cake topped with strawberry and vanilla ice cream, sealed in meringue and browned in a hot oven.",
  "prep": 30, "cook": 250, "ahead": "Build the cake and ice cream dome up to 2 days ahead and keep it frozen; cover in meringue and brown to serve",
  "ing": [(1, "", "round sponge cake (about 20cm), bought or homemade", "Bakery"), (1, "l", "vanilla ice cream, softened", "Frozen"), (500, "ml", "strawberry ice cream, softened", "Frozen"), (4, "", "egg whites", "Dairy"), (220, "g", "caster sugar", "Pantry"), (0.5, "tsp", "cream of tartar", "Pantry"), (250, "g", "strawberries", "Produce")],
  "steps": [("Line a bowl slightly smaller than the cake with plastic wrap and pack in the strawberry then the vanilla ice cream.", 10), ("Freeze until rock hard.", 240), ("Whisk the egg whites and cream of tartar to soft peaks, then whisk in the sugar a spoon at a time until thick and glossy.", 10), ("Turn the ice cream dome out onto the cake on a tray and cover the lot thickly in meringue, sealing it to the tray.", 5), ("Bake at 230C until the peaks are browned, then serve at once with the strawberries.", 5)]},
 {"n": "Midnight champagne cocktail", "course": "d",
  "line": "Brandy and a bitters-soaked sugar cube topped with champagne and lemon, for the stroke of twelve.",
  "note": "A sugar cube soaked in Angostura bitters, a dash of brandy, topped with champagne and a lemon twist.",
  "prep": 5, "cook": 0, "ahead": "Chill the champagne and glasses well ahead; build each cocktail at the last minute",
  "ing": [(4, "", "sugar cubes", "Pantry"), (1, "", "bottle Angostura bitters", "Bottle shop"), (80, "ml", "brandy", "Bottle shop"), (1, "", "bottle chilled champagne or sparkling wine", "Bottle shop"), (1, "", "lemon, for twists", "Produce")],
  "steps": [("Drop a sugar cube into each chilled flute and soak it with a few dashes of bitters.", 2), ("Add a dash of brandy to each glass.", 1), ("Top slowly with champagne and finish with a twist of lemon peel.", 3)],
  "alt": {"af": {"n": "Midnight sparkling grape cocktail (no alcohol)", "note": "A sugar cube and lemon juice topped with cold sparkling white grape juice and a lemon twist.",
                 "prep": 5, "cook": 0, "ahead": "Chill the sparkling grape juice and glasses well ahead; pour each one at the last minute",
                 "ing": [(4, "", "sugar cubes", "Pantry"), (1, "", "lemon, juiced, plus peel for twists", "Produce"), (1, "", "bottle chilled sparkling white grape juice", "Drinks")],
                 "steps": [("Drop a sugar cube into each chilled flute with a few drops of lemon juice.", 2), ("Top slowly with sparkling grape juice.", 1), ("Finish with a twist of lemon peel.", 3)]}}},
]
