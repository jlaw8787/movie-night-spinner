# Guess Who's Coming to Dinner (1967). Invite layout, the Drayton house dinner, San Francisco.
# Sources opened: Wikipedia (Guess_Who's_Coming_to_Dinner: plot, cast, Oscars, Tracy's last film), IMDb plot summary (house over the Bay,
# Prentices fly up from Los Angeles, Monsignor Ryan at dinner), eslnotes.com study guide (lines: "just the turtle soup and tournedos",
# "Fresh Oregon Boysenberry sherbet", "May I have some sherry please?", "Scotch", golf on the 7th green, John asked to tend bar),
# cookingwiththemovies.blogspot.com (dinner planned: turtle soup, beef tournedos, home-baked pie; drive-in boysenberry sherbet and coffee;
# Matt's last line), filmsite.org (Matt's last line), moviemistakes.com quotes (drive-in carhop list), movie-locations.com (Mel's Drive-In,
# Mission Street; gallery on Sutter Street).
FILM = {"id": "Guess Who's Coming to Dinner (1967)", "theme": "uptown",
        "T": "Ten days in Hawaii. One dinner in San Francisco.",
        "D": "A San Francisco couple's daughter comes home engaged to a doctor she met in Hawaii, and both families have until dinner to decide.",
        "P": "Ladle the soup when the Prentices arrive from Los Angeles."}
FORMAT = {"format": "invite", "era": "1960s", "tone": "glossy"}
PALETTE = {"dark": "#1c1a22", "accent": "#a33b4b"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = ["Well, Tillie, when the hell are we gonna get some dinner?"]
FLAVOUR = {"venue": "The Drayton House", "sign": "Dinner at the Draytons', San Francisco",
           "note": {"text": "Well, Tillie, when the hell are we gonna get some dinner?", "by": "Matt Drayton", "kind": "quote"},
           "winks": ["Ten days in Hawaii, then engaged", "Geneva and the World Health Organization", "Nine shots on the 7th green", "The drive-in stop on Mission Street"],
           "prop": {"kind": "card", "title": "Dr. John Prentice", "lines": ["World Health Organization", "Geneva, three months"]},
           "number": ""}
HOUSE = {"s": {"n": "Cheese straws", "note": "Crisp sharp cheddar pastry twists in a silver dish, set out with the drinks.", "meat": False},
         "d": {"n": "Cream sherry", "note": "Small glasses of sweet sherry, poured for whoever asks first.", "alc": True}}
TRIVIA = [
 {"q": "Which of the film's stars won the Oscar for Best Actress?", "a": ["Beah Richards", "Katharine Hepburn", "Katharine Houghton", "Isabel Sanford"], "c": 1},
 {"q": "Where did Joey Drayton and John Prentice meet?", "a": ["Geneva", "Los Angeles", "Hawaii", "San Francisco"], "c": 2},
 {"q": "Which organisation does Dr. John Prentice work for?", "a": ["The World Health Organization", "The Red Cross", "The Peace Corps", "UNICEF"], "c": 0},
]
SOUP_ING = [(800, "g", "beef shin, bone in", "Meat"), (40, "g", "butter", "Dairy"), (1, "", "brown onion, diced", "Produce"), (2, "", "carrots, diced", "Produce"), (2, "", "celery sticks, diced", "Produce"), (2, "tbsp", "plain flour", "Pantry"), (1, "", "x 400g tin diced tomatoes", "Pantry"), (1.5, "l", "beef stock", "Pantry"), (2, "", "bay leaves", "Spices"), (0.25, "tsp", "ground cloves", "Spices"), (0.25, "tsp", "ground allspice", "Spices"), (1, "tbsp", "Worcestershire sauce", "Pantry"), (1, "", "lemon", "Produce"), (2, "", "eggs", "Dairy"), (2, "tbsp", "flat-leaf parsley, chopped", "Produce")]
SOUP_VEG = [(500, "g", "mixed mushrooms, chopped", "Produce"), (20, "g", "dried porcini mushrooms", "Pantry"), (40, "g", "butter", "Dairy"), (1, "", "brown onion, diced", "Produce"), (2, "", "carrots, diced", "Produce"), (2, "", "celery sticks, diced", "Produce"), (2, "tbsp", "plain flour", "Pantry"), (1, "", "x 400g tin diced tomatoes", "Pantry"), (1.5, "l", "vegetable stock", "Pantry"), (2, "", "bay leaves", "Spices"), (0.25, "tsp", "ground cloves", "Spices"), (0.25, "tsp", "ground allspice", "Spices"), (1, "tbsp", "soy sauce", "Pantry"), (1, "", "lemon", "Produce"), (2, "", "eggs", "Dairy"), (2, "tbsp", "flat-leaf parsley, chopped", "Produce")]
SOUP_STEPS = [("Brown the beef shin all over in the butter in a heavy pot, then lift it out.", 10),
              ("Soften the onion, carrot and celery in the same pot, then stir in the flour for a minute.", 10),
              ("Add the tomatoes, stock, bay leaves, cloves, allspice and Worcestershire, return the beef and simmer gently, partly covered, until the meat falls off the bone.", 120),
              ("Meanwhile hard-boil the eggs for 10 minutes, cool them in cold water, peel and chop.", 12),
              ("Lift out the beef, shred the meat finely, throw out the bone and stir the meat back into the soup.", 8)]
SOUP_VEG_STEPS = [("Soak the porcini in 250ml boiling water, then chop them and keep the liquid.", 10),
                  ("Brown the fresh mushrooms in the butter in a heavy pot until dark and dry.", 10),
                  ("Add the onion, carrot and celery and soften, then stir in the flour for a minute.", 10),
                  ("Add the porcini and their liquid, the tomatoes, stock, bay leaves, cloves, allspice and soy sauce and simmer, partly covered, until thick and dark. Hard-boil, peel and chop the eggs while it cooks.", 30)]
DISHES = [
 {"n": "Mock turtle soup with sherry", "course": "s",
  "line": "Slow beef and tomato broth with chopped egg and dry sherry, the soup planned for the night.",
  "note": "Beef shin and tomato broth spiced with clove, finished with dry sherry, lemon and chopped egg.",
  "prep": 20, "cook": 150, "ahead": "Make the soup up to 2 days ahead without the sherry or egg; reheat, then add the sherry and egg to serve",
  "ing": SOUP_ING + [(80, "ml", "dry sherry", "Bottle shop")],
  "steps": SOUP_STEPS + [("Stir in the sherry and a good squeeze of lemon, season and simmer for 5 minutes.", 5), ("Ladle into warm bowls and top with the chopped egg and parsley.", 3)],
  "alt": {
   "veg": {"n": "Mock turtle soup with mushrooms (vegetarian)", "note": "Dark porcini and tomato broth spiced with clove, with chopped egg, lemon and dry sherry.",
           "prep": 20, "cook": 50, "ahead": "Make the mushroom broth up to 2 days ahead; reheat, then add the sherry and egg to serve",
           "ing": SOUP_VEG + [(80, "ml", "dry sherry", "Bottle shop")],
           "steps": SOUP_VEG_STEPS + [("Stir in the sherry and a squeeze of lemon, season and simmer for 5 minutes.", 5), ("Ladle into warm bowls and top with the egg and parsley.", 3)]},
   "af": {"n": "Mock turtle soup (alcohol-free)", "note": "Slow beef and tomato broth with chopped egg, lemon and a dash of malt vinegar for bite.",
          "prep": 20, "cook": 150, "ahead": "Make the soup up to 2 days ahead without the egg; reheat and add the egg to serve",
          "ing": SOUP_ING + [(1, "tbsp", "malt vinegar", "Pantry")],
          "steps": SOUP_STEPS + [("Stir in the malt vinegar and a good squeeze of lemon, season and simmer for 5 minutes.", 5), ("Ladle into warm bowls and top with the chopped egg and parsley.", 3)]},
   "veg_af": {"n": "Mock turtle soup with mushrooms (vegetarian, alcohol-free)", "note": "Dark porcini and tomato broth spiced with clove, with chopped egg, lemon and malt vinegar.",
              "prep": 20, "cook": 50, "ahead": "Make the mushroom broth up to 2 days ahead without the egg; reheat and add the egg to serve",
              "ing": SOUP_VEG + [(1, "tbsp", "malt vinegar", "Pantry")],
              "steps": SOUP_VEG_STEPS + [("Stir in the malt vinegar and a squeeze of lemon, season and simmer for 5 minutes.", 5), ("Ladle into warm bowls and top with the egg and parsley.", 3)]}}},
 {"n": "Dungeness crab Louis cocktail", "course": "s",
  "line": "Sweet crab on shredded iceberg with egg, tomato and pink Louis dressing, with the Bay below.",
  "note": "Crab on shredded iceberg with egg, tomato and a pink dressing of mayonnaise and chili sauce.",
  "prep": 20, "cook": 10, "ahead": "Boil the eggs and mix the dressing up to a day ahead and chill; build the glasses to serve",
  "ing": [(400, "g", "cooked crab meat", "Seafood"), (0.5, "", "iceberg lettuce, finely shredded", "Produce"), (2, "", "eggs", "Dairy"), (2, "", "ripe tomatoes, cut in wedges", "Produce"), (125, "ml", "whole-egg mayonnaise", "Pantry"), (60, "ml", "tomato sauce", "Pantry"), (1, "tsp", "horseradish cream", "Pantry"), (1, "tsp", "Worcestershire sauce", "Pantry"), (2, "", "spring onions, finely sliced", "Produce"), (1, "", "lemon, half juiced and half in wedges", "Produce")],
  "steps": [("Boil the eggs for 10 minutes, cool them in cold water and peel.", 10), ("Mix the mayonnaise, tomato sauce, horseradish, Worcestershire, spring onion and a squeeze of lemon for the Louis dressing.", 5), ("Pick through the crab for shell and fold it with a spoonful of the dressing.", 5), ("Shred the lettuce into 4 coupe glasses, pile on the crab, add egg and tomato wedges and spoon over more dressing.", 6), ("Serve cold with lemon wedges.", 3)],
  "alt": {"veg": {"n": "Avocado and egg Louis cocktail (vegetarian)", "note": "Avocado, egg and tomato on shredded iceberg with a pink dressing of mayonnaise and chili sauce.",
                  "prep": 20, "cook": 10, "ahead": "Boil the eggs and mix the dressing up to a day ahead; cut the avocado just before you build the glasses",
                  "ing": [(2, "", "ripe avocados", "Produce"), (0.5, "", "iceberg lettuce, finely shredded", "Produce"), (4, "", "eggs", "Dairy"), (2, "", "ripe tomatoes, cut in wedges", "Produce"), (125, "ml", "whole-egg mayonnaise", "Pantry"), (60, "ml", "tomato sauce", "Pantry"), (1, "tsp", "horseradish cream", "Pantry"), (2, "", "spring onions, finely sliced", "Produce"), (1, "", "lemon, half juiced and half in wedges", "Produce")],
                  "steps": [("Boil the eggs for 10 minutes, cool them in cold water and peel.", 10), ("Mix the mayonnaise, tomato sauce, horseradish, spring onion and a squeeze of lemon for the dressing.", 5), ("Dice the avocado and toss it with a little lemon juice.", 5), ("Shred the lettuce into 4 coupe glasses, add avocado, egg and tomato and spoon over the dressing.", 6), ("Serve cold with lemon wedges.", 3)]}}},
 {"n": "Beef tournedos with béarnaise", "course": "m",
  "line": "Seared beef tenderloin rounds with tarragon béarnaise, buttered green beans and new potatoes.",
  "note": "Beef tenderloin steaks seared in butter, with tarragon béarnaise, green beans and new potatoes.",
  "prep": 20, "cook": 40, "ahead": "Make the béarnaise up to an hour ahead and keep it warm over a pan of warm water; sear the steaks to serve",
  "ing": [(4, "", "beef eye fillet steaks, about 180g each and 4cm thick", "Meat"), (230, "g", "butter", "Dairy"), (1, "tbsp", "olive oil", "Pantry"), (600, "g", "small new potatoes", "Produce"), (300, "g", "green beans, trimmed", "Produce"), (60, "ml", "white wine vinegar", "Pantry"), (1, "", "eschalot, finely chopped", "Produce"), (1, "", "bunch tarragon", "Produce"), (3, "", "egg yolks", "Dairy"), (1, "", "lemon", "Produce")],
  "steps": [("Boil the potatoes in salted water until tender, then drain and toss with 30g butter.", 20), ("Simmer the vinegar with the eschalot and a few tarragon stalks until only 2 tablespoons are left, then strain.", 5), ("Melt 150g butter. Whisk the yolks with the vinegar in a bowl over barely simmering water until thick, then whisk in the melted butter slowly, add chopped tarragon, a squeeze of lemon and salt.", 10), ("Blanch the beans for 3 minutes, drain and toss with 20g butter.", 4), ("Season the steaks, sear them in the oil and remaining butter for 3 to 4 minutes a side for medium rare.", 8), ("Rest the steaks for 5 minutes.", 5), ("Plate each steak with potatoes and beans and spoon over the béarnaise.", 4)],
  "alt": {"veg": {"n": "Mushroom tournedos with béarnaise (vegetarian)", "note": "Seared portobello rounds on buttered toast, with tarragon béarnaise, green beans and new potatoes.",
                  "prep": 20, "cook": 40, "ahead": "Boil the potatoes up to a day ahead and warm them in butter; sear the mushrooms and whisk the béarnaise to serve",
                  "ing": [(4, "", "large portobello mushrooms", "Produce"), (4, "", "thick slices white bread", "Bakery"), (230, "g", "butter", "Dairy"), (1, "tbsp", "olive oil", "Pantry"), (1, "", "garlic clove, crushed", "Produce"), (600, "g", "small new potatoes", "Produce"), (300, "g", "green beans, trimmed", "Produce"), (60, "ml", "white wine vinegar", "Pantry"), (1, "", "eschalot, finely chopped", "Produce"), (1, "", "bunch tarragon", "Produce"), (3, "", "egg yolks", "Dairy"), (1, "", "lemon", "Produce")],
                  "steps": [("Boil the potatoes in salted water until tender, then drain and toss with 30g butter.", 20), ("Reduce the vinegar with the eschalot and tarragon stalks to 2 tablespoons and strain.", 5), ("Whisk the yolks with the vinegar over barely simmering water until thick, then whisk in 150g melted butter, chopped tarragon, lemon and salt.", 10), ("Sear the mushrooms in the oil, garlic and 20g butter until tender, about 4 minutes a side.", 8), ("Toast the bread, cut it into rounds and butter it, and blanch and butter the beans.", 6), ("Set a mushroom on each toast with potatoes and beans and spoon over the béarnaise.", 4)]}}},
 {"n": "Home-baked boysenberry pie", "course": "w",
  "line": "Boysenberries under a lattice crust with vanilla ice cream, after Matt's sherbet at the drive-in.",
  "note": "Boysenberry pie in a buttery lattice crust, baked golden and served warm with vanilla ice cream.",
  "prep": 105, "cook": 55, "ahead": "Bake the pie up to a day ahead and keep it covered at room temperature; warm it in a low oven to serve",
  "ing": [(375, "g", "plain flour", "Pantry"), (250, "g", "cold butter, diced", "Dairy"), (180, "g", "caster sugar", "Pantry"), (100, "ml", "iced water", "Pantry"), (750, "g", "frozen boysenberries", "Frozen"), (3, "tbsp", "cornflour", "Pantry"), (1, "", "lemon, zested and juiced", "Produce"), (1, "", "egg, beaten", "Dairy"), (1, "l", "vanilla ice cream", "Frozen")],
  "steps": [("Rub the butter into the flour and 2 tbsp of the sugar, then stir in the iced water until the pastry just comes together.", 15), ("Wrap the pastry in two discs and chill for 30 minutes.", 30), ("Toss the boysenberries with the rest of the sugar, the cornflour and the lemon zest and juice.", 5), ("Roll out the larger disc, line a 23cm pie dish and pour in the berries.", 10), ("Cut the second disc into strips, weave a lattice over the top, crimp the edge and brush with egg.", 12), ("Bake at 200C for 20 minutes, then at 180C until golden and bubbling.", 55), ("Leave the pie to cool for 30 minutes so the filling sets.", 30), ("Cut into wedges and serve warm with a scoop of ice cream.", 3)]},
 {"n": "Scotch and soda highballs", "course": "d",
  "line": "Blended Scotch over ice with cold soda and a twist of lemon, poured by John behind the bar.",
  "note": "Blended Scotch whisky over ice, topped with chilled soda water and a twist of lemon peel.",
  "prep": 5, "cook": 0, "ahead": "Chill the soda and the glasses well; pour to order",
  "ing": [(240, "ml", "blended Scotch whisky", "Bottle shop"), (1, "l", "soda water, chilled", "Drinks"), (1, "", "lemon", "Produce"), (1, "", "bag of ice", "Frozen")],
  "steps": [("Fill 4 tall glasses with ice and pour 60ml Scotch into each.", 2), ("Top with cold soda, twist a strip of lemon peel over each glass and drop it in.", 3)],
  "alt": {"af": {"n": "Smoky tea and soda highballs (alcohol-free)", "note": "Chilled lapsang souchong tea with honey over ice, topped with cold soda and a twist of lemon.",
                 "prep": 10, "cook": 0, "ahead": "Brew and chill the smoky tea up to 2 days ahead; top with soda to order",
                 "ing": [(2, "", "lapsang souchong tea bags", "Pantry"), (2, "tsp", "honey", "Pantry"), (1, "l", "soda water, chilled", "Drinks"), (1, "", "lemon", "Produce"), (1, "", "bag of ice", "Frozen")],
                 "steps": [("Steep the tea bags in 250ml boiling water for 5 minutes, stir in the honey and chill.", 5), ("Pour the tea over ice in 4 tall glasses, top with soda and add a twist of lemon peel.", 3)]}}},
]
