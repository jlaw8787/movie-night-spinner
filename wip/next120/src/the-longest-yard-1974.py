# The Longest Yard (1974). Canteen layout, Citrus State Prison mess hall, Florida, on game day. Dry card: nobody pays, nobody drinks.
# Sources opened: Wikipedia (The_Longest_Yard_(1974_film): plot, Citrus State Prison, Mean Machine, 36 to 35, Georgia State Prison at Reidsville,
# Golden Globe), AFI Catalog (synopsis, "the box", filming 20 Sep to Dec 1973 at Reidsville), TCM article (segregated prison, stadium built for the
# shoot, 45 minute game), filmyap.substack.com (swamp reclamation crew), TV Tropes (Florida setting), moviemistakes.com quotes (one source only,
# so no line is quoted on the card).
FILM = {"id": "The Longest Yard (1974)", "theme": "cop",
        "T": "Fourth and long, and the whole yard watching.",
        "D": "A disgraced pro quarterback sent to a Florida prison builds an inmate team to face the warden's semi-pro squad.",
        "P": "Cut the cake as the last play crosses the goal line."}
FORMAT = {"format": "canteen", "era": "1970s", "tone": "gritty"}
PALETTE = {"dark": "#1a1712", "accent": "#c7651f"}
SERIES = []
SET_YEAR = None
DRY = True
QUOTES = []
FLAVOUR = {"venue": "Citrus State Prison Mess Hall", "sign": "Citrus State Prison, Florida",
           "note": {"text": "Game films, real uniforms, a pillow that isn't flat. You want it, I can get it in here.", "by": "Caretaker", "kind": "note"},
           "winks": ["Head count on the tier", "Football practice after work", "Watching the guards' game film", "Lights out in the cell block", "Pop's punch, worth 30 years"],
           "prop": {"kind": "pass", "title": "Game Day Pass", "lines": ["Mean Machine vs. guards", "One game, no rematch"]},
           "number": "36"}
HOUSE = {"s": {"n": "Buttered white bread", "note": "Two slices of soft white sandwich bread and margarine on every tray.", "meat": False},
         "d": {"n": "Black coffee from the urn", "note": "Hot black coffee with sugar, poured from the big steel urn.", "alc": False}}
TRIVIA = [
 {"q": "What do the inmates call their football team?", "a": ["The Wrecking Crew", "The Lifers", "The Mean Machine", "The Chain Gang"], "c": 2},
 {"q": "Which real prison was the film shot at?", "a": ["Georgia State Prison, Reidsville", "San Quentin", "Folsom State Prison", "Alcatraz"], "c": 0},
 {"q": "What is the final score of the game?", "a": ["Guards 35, Mean Machine 13", "Mean Machine 36, guards 35", "Mean Machine 21, guards 20", "Guards 15, Mean Machine 13"], "c": 1},
]
DISHES = [
 {"n": "Hush puppies with honey butter", "course": "s",
  "line": "Cornmeal and scallion fritters fried golden, with honey butter, for the Mean Machine's linemen.",
  "note": "Cornmeal and scallion fritters fried golden and crisp, served hot with whipped honey butter.",
  "prep": 20, "cook": 25, "ahead": "Whip the honey butter up to 3 days ahead and chill; mix the batter and fry to serve",
  "ing": [(200, "g", "fine polenta", "Pantry"), (150, "g", "self-raising flour", "Pantry"), (1, "tsp", "bicarbonate of soda", "Pantry"), (1, "tbsp", "caster sugar", "Pantry"), (4, "", "spring onions, finely sliced", "Produce"), (1, "", "egg", "Dairy"), (250, "ml", "buttermilk", "Dairy"), (1.5, "l", "vegetable oil, for deep-frying", "Pantry"), (80, "g", "butter, softened", "Dairy"), (2, "tbsp", "honey", "Pantry")],
  "steps": [("Whisk the polenta, flour, bicarb, sugar and 1 tsp salt in a bowl.", 3), ("Beat the egg into the buttermilk, stir it into the dry mix with the spring onions to a thick batter, and rest it for 10 minutes.", 12), ("Beat the butter with the honey and a pinch of salt until pale and fluffy.", 3), ("Heat the oil in a deep pan to 180C.", 10), ("Drop in heaped teaspoons of batter in batches and fry, turning, until deep golden, about 3 minutes a batch, then drain on paper towel.", 15), ("Pile into a basket and serve hot with the honey butter.", 3)]},
 {"n": "Swamp cabbage stew with bacon", "course": "s",
  "line": "Hearts of palm, smoky bacon, tomato and onion simmered thick, for the swamp reclamation crew.",
  "note": "Hearts of palm stewed with smoky bacon, onion, green bell pepper and tomato, Florida cracker style.",
  "prep": 15, "cook": 35, "ahead": "Make the stew up to 2 days ahead and chill; reheat gently to serve",
  "ing": [(200, "g", "smoky bacon, diced", "Deli"), (1, "", "brown onion, diced", "Produce"), (1, "", "green capsicum, diced", "Produce"), (2, "", "garlic cloves, crushed", "Produce"), (2, "", "x 400g tins hearts of palm, drained and sliced", "Pantry"), (1, "", "x 400g tin diced tomatoes", "Pantry"), (500, "ml", "chicken stock", "Pantry"), (1, "tsp", "hot sauce", "Pantry"), (1, "", "packet small salted crackers", "Pantry")],
  "steps": [("Fry the bacon in a heavy pot until the fat runs and it starts to crisp.", 8), ("Add the onion, capsicum and garlic and cook until soft.", 7), ("Add the hearts of palm, tomatoes and stock and simmer, stirring now and then, until thick.", 25), ("Season with salt, pepper and the hot sauce.", 2), ("Ladle into bowls and serve with the crackers.", 3)],
  "alt": {"veg": {"n": "Swamp cabbage stew with smoked paprika (vegetarian)", "note": "Hearts of palm stewed with onion, green bell pepper, tomato and smoked paprika, crackers on the side.",
                  "prep": 15, "cook": 30, "ahead": "Make the paprika stew up to 2 days ahead; reheat gently and season again to serve",
                  "ing": [(2, "tbsp", "olive oil", "Pantry"), (1, "", "brown onion, diced", "Produce"), (1, "", "green capsicum, diced", "Produce"), (2, "", "garlic cloves, crushed", "Produce"), (2, "tsp", "smoked paprika", "Spices"), (2, "", "x 400g tins hearts of palm, drained and sliced", "Pantry"), (1, "", "x 400g tin diced tomatoes", "Pantry"), (500, "ml", "vegetable stock", "Pantry"), (1, "tsp", "hot sauce", "Pantry"), (1, "", "packet small salted crackers", "Pantry")],
                  "steps": [("Soften the onion, capsicum and garlic in the oil in a heavy pot.", 10), ("Stir in the paprika for a minute, then add the hearts of palm, tomatoes and stock.", 3), ("Simmer, stirring now and then, until thick.", 25), ("Season with salt, pepper and hot sauce and serve with the crackers.", 3)]}}},
 {"n": "Game day chili mac", "course": "m",
  "line": "Ground beef and bean chili over elbow macaroni with melted cheddar, ladled thick before kickoff.",
  "note": "Ground beef and kidney bean chili ladled over elbow macaroni and topped with melted cheddar.",
  "prep": 15, "cook": 45, "ahead": "Make the chili up to 3 days ahead and chill; reheat, boil the macaroni and add the cheese to serve",
  "ing": [(600, "g", "beef mince", "Meat"), (1, "tbsp", "vegetable oil", "Pantry"), (1, "", "brown onion, diced", "Produce"), (2, "", "garlic cloves, crushed", "Produce"), (2, "tbsp", "chilli powder (mild American style)", "Spices"), (2, "tsp", "ground cumin", "Spices"), (1, "", "x 400g tin crushed tomatoes", "Pantry"), (1, "", "x 400g tin kidney beans, drained", "Pantry"), (250, "ml", "beef stock", "Pantry"), (350, "g", "elbow macaroni", "Pantry"), (150, "g", "tasty cheese, grated", "Dairy")],
  "steps": [("Soften the onion and garlic in the oil, then brown the mince, breaking it up.", 12), ("Stir in the chilli powder and cumin for a minute, then add the tomatoes, beans and stock.", 3), ("Simmer, stirring now and then, until thick.", 30), ("Meanwhile boil the macaroni in salted water until just tender and drain.", 10), ("Spoon the macaroni onto trays, ladle over the chili and scatter the cheese so it melts.", 3)],
  "alt": {"veg": {"n": "Game day bean chili mac (vegetarian)", "note": "Three-bean and corn chili ladled over elbow macaroni and topped with melted cheddar.",
                  "prep": 15, "cook": 35, "ahead": "Make the bean chili up to 3 days ahead; reheat, boil the macaroni and add the cheese to serve",
                  "ing": [(1, "tbsp", "vegetable oil", "Pantry"), (1, "", "brown onion, diced", "Produce"), (2, "", "garlic cloves, crushed", "Produce"), (2, "tbsp", "chilli powder (mild American style)", "Spices"), (2, "tsp", "ground cumin", "Spices"), (1, "", "x 400g tin crushed tomatoes", "Pantry"), (2, "", "x 400g tins mixed beans, drained", "Pantry"), (1, "", "x 420g tin corn kernels, drained", "Pantry"), (250, "ml", "vegetable stock", "Pantry"), (350, "g", "elbow macaroni", "Pantry"), (150, "g", "tasty cheese, grated", "Dairy")],
                  "steps": [("Soften the onion and garlic in the oil.", 8), ("Stir in the chilli powder and cumin, then add the tomatoes, beans, corn and stock.", 4), ("Simmer, stirring now and then, until thick.", 25), ("Boil the macaroni until just tender and drain.", 10), ("Ladle the chili over the macaroni and scatter the cheese.", 3)]}}},
 {"n": "Friday catfish fry with grits", "course": "m",
  "line": "Cornmeal-crusted catfish with buttered grits, slaw and hot sauce, a tray big enough for Samson.",
  "note": "Catfish in a seasoned cornmeal crust, fried crisp, with buttered grits, coleslaw and hot sauce.",
  "prep": 20, "cook": 30, "ahead": "Make the slaw up to a day ahead and chill; cook the grits and fry the fish to serve",
  "ing": [(700, "g", "basa (catfish) fillets", "Seafood"), (150, "g", "fine polenta, for the crust", "Pantry"), (50, "g", "plain flour", "Pantry"), (1, "tsp", "sweet paprika", "Spices"), (250, "ml", "buttermilk", "Dairy"), (250, "ml", "vegetable oil, for shallow-frying", "Pantry"), (160, "g", "coarse polenta, for the grits", "Pantry"), (1, "l", "milk", "Dairy"), (50, "g", "butter", "Dairy"), (0.25, "", "white cabbage, finely shredded", "Produce"), (1, "", "carrot, grated", "Produce"), (80, "ml", "whole-egg mayonnaise", "Pantry"), (1, "tbsp", "cider vinegar", "Pantry"), (1, "", "bottle hot sauce", "Pantry"), (1, "", "lemon, in wedges", "Produce")],
  "steps": [("Toss the cabbage and carrot with the mayonnaise, vinegar, salt and pepper for the slaw.", 5), ("Bring the milk to a simmer, whisk in the coarse polenta and cook, stirring often, until thick, then beat in the butter.", 20), ("Mix the fine polenta, flour, paprika and 1 tsp salt. Dip the fish in buttermilk, then press into the cornmeal mix.", 8), ("Shallow-fry the fish in hot oil for 3 to 4 minutes a side until golden and cooked through, then drain.", 12), ("Serve the fish on the grits with slaw, lemon and hot sauce on the side.", 3)],
  "alt": {"veg": {"n": "Friday fried green tomatoes with grits (vegetarian)", "note": "Cornmeal-crusted green tomato slices fried crisp, with buttered grits, coleslaw and hot sauce.",
                  "prep": 20, "cook": 30, "ahead": "Make the slaw up to a day ahead and chill; cook the grits and fry the tomatoes to serve",
                  "ing": [(4, "", "large firm green tomatoes, sliced 1cm thick", "Produce"), (150, "g", "fine polenta, for the crust", "Pantry"), (50, "g", "plain flour", "Pantry"), (1, "tsp", "sweet paprika", "Spices"), (250, "ml", "buttermilk", "Dairy"), (250, "ml", "vegetable oil, for shallow-frying", "Pantry"), (160, "g", "coarse polenta, for the grits", "Pantry"), (1, "l", "milk", "Dairy"), (50, "g", "butter", "Dairy"), (0.25, "", "white cabbage, finely shredded", "Produce"), (1, "", "carrot, grated", "Produce"), (80, "ml", "whole-egg mayonnaise", "Pantry"), (1, "tbsp", "cider vinegar", "Pantry"), (1, "", "bottle hot sauce", "Pantry")],
                  "steps": [("Toss the cabbage and carrot with the mayonnaise, vinegar, salt and pepper.", 5), ("Simmer the milk, whisk in the coarse polenta and cook, stirring, until thick, then beat in the butter.", 20), ("Dip the tomato slices in buttermilk, then press into the polenta, flour, paprika and salt mix.", 8), ("Shallow-fry the tomatoes for 2 to 3 minutes a side until golden, then drain.", 12), ("Serve on the grits with slaw and hot sauce.", 3)]}}},
 {"n": "Florida orange sheet cake", "course": "w",
  "line": "Orange butter cake under a sharp orange glaze, cut into 36 squares, one for every point of the win.",
  "note": "Orange zest butter cake baked in a sheet pan, soaked with orange syrup and set under an orange glaze.",
  "prep": 50, "cook": 30, "ahead": "Bake and glaze the cake up to 2 days ahead and keep it covered at room temperature",
  "ing": [(250, "g", "butter, softened", "Dairy"), (330, "g", "caster sugar", "Pantry"), (4, "", "eggs", "Dairy"), (4, "", "oranges, zested and juiced", "Produce"), (300, "g", "self-raising flour", "Pantry"), (125, "ml", "milk", "Dairy"), (250, "g", "icing sugar", "Pantry")],
  "steps": [("Beat the butter and 250g caster sugar until pale, then beat in the eggs one at a time with the zest of 3 oranges.", 10), ("Fold in the flour and milk with 60ml orange juice, spread into a lined 30 x 20cm tin and bake at 180C until golden and springy.", 30), ("Warm 80ml orange juice with the rest of the caster sugar until it dissolves and spoon it over the hot cake.", 5), ("Leave the cake to cool in the tin.", 30), ("Mix the icing sugar with the last zest and enough juice to make a thick glaze, spread it over and cut into 36 squares.", 5)]},
 {"n": "Citrus State orangeade", "course": "d",
  "line": "Fresh-squeezed orange and lemon with sugar and cold water over ice, poured into tin cups.",
  "note": "Freshly squeezed orange and lemon juice stirred with sugar syrup and cold water, over ice.",
  "prep": 15, "cook": 0, "ahead": "Squeeze the juice and make the syrup up to a day ahead and chill; mix with cold water over ice to serve",
  "ing": [(6, "", "oranges", "Produce"), (2, "", "lemons", "Produce"), (80, "g", "caster sugar", "Pantry"), (750, "ml", "cold water", "Pantry"), (1, "", "bag of ice", "Frozen")],
  "steps": [("Dissolve the sugar in 125ml hot water and let it cool.", 5), ("Squeeze the oranges and lemons and strain the juice.", 7), ("Stir the juice, syrup and cold water in a jug and pour over ice in 4 cups.", 3)]},
]
