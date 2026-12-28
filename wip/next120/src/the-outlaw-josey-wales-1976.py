# The Outlaw Josey Wales (1976). Saloon layout, Kelly's saloon in Santo Rio, Texas, the evening Grandma Sarah's party rides into town.
# Sources: Wikipedia via wikiwand (The_Outlaw_Josey_Wales: plot, 1865, the $5,000 bounty, Santo Rio, Travis and Chato, the Turner ranch,
# Ten Bears, the final scene in the town saloon, Kaufman fired and Eastwood directing, locations), onceuponatimeinawestern.com
# (Kelly owns the Santo Rio saloon, Rose the saloon girl, Ten Spot, Percy Long's snake oil), moviequotes.com (Grandma Sarah and Kelly
# on the silver running out), moviemistakes.com quotes, tvtropes.org (words of iron, the ferry rope, Kansas Redlegs), sideshow.com.
# Quote "All I have is a piece of hard rock candy. But it's not for eatin'. It's just for lookin' through." read word for word on
# moviemistakes.com and moviequotes.com. Nothing opened says what is eaten in the saloon, so the dishes are the Texas frontier food of 1865.
FILM = {"id": "The Outlaw Josey Wales (1976)", "theme": "western",
        "T": "Supper for strays, a long way from Missouri.",
        "D": "After the Civil War, a Missouri farmer turned outlaw rides for Texas with a price on his head, and picks up strays along the way.",
        "P": "Serve the mains when the lamps are lit in Santo Rio."}
FORMAT = {"format": "saloon", "era": "1970s", "tone": "gritty"}
PALETTE = {"dark": "#2a1e14", "accent": "#8e3b22"}
SERIES = []
SET_YEAR = 1865
DRY = False
QUOTES = ["All I have is a piece of hard rock candy. But it's not for eatin'. It's just for lookin' through."]
FLAVOUR = {"venue": "Kelly's Saloon", "sign": "Santo Rio, Texas",
           "note": {"text": "All I have is a piece of hard rock candy. But it's not for eatin'. It's just for lookin' through.", "by": "Lone Watie", "kind": "quote"},
           "winks": ["Ten Bears and the words of iron", "The ferry rope, cut by one shot", "Grandma Sarah, late of Kansas", "Kelly, after the silver ran out"],
           "prop": {"kind": "slip", "title": "House Rules", "lines": ["No Redlegs served", "Hats off at supper"]},
           "number": "65", "reward": "$5,000", "priceEra": "1800s"}
HOUSE = {"s": {"n": "Rock candy from the jar", "note": "Clear sugar crystals grown on string in a jar, sweet to suck and clear enough to hold to the light.", "meat": False},
         "d": {"n": "Boiled coffee", "note": "Black coffee boiled strong in the pot on the stove, with brown sugar on the side.", "alc": False}}
TRIVIA = [{"q": "How much is the bounty on Josey Wales?", "a": ["$5,000", "$500", "$1,000", "$10,000"], "c": 0},
          {"q": "Who took over directing the film after Philip Kaufman was fired?", "a": ["Clint Eastwood", "Don Siegel", "Sergio Leone", "John Sturges"], "c": 0},
          {"q": "Which Comanche chief does Josey make peace with?", "a": ["Ten Bears", "Lone Watie", "Chato", "Red Cloud"], "c": 0}]
DISHES = [
 {"n": "Buttermilk biscuits with sorghum butter", "course": "s",
  "line": "Tall buttermilk biscuits baked hot in a skillet, split and spread with sorghum-whipped butter.",
  "note": "Skillet buttermilk biscuits with whipped butter and sorghum syrup.",
  "prep": 15, "cook": 20, "ahead": "Rub the butter into the flour up to a day ahead and chill; add the buttermilk and bake to serve",
  "ing": [(300, "g", "plain flour", "Pantry"), (1, "tbsp", "baking powder", "Pantry"), (0.5, "tsp", "bicarbonate of soda", "Pantry"), (1, "tsp", "salt", "Pantry"), (90, "g", "cold butter, diced", "Dairy"), (250, "ml", "buttermilk", "Dairy"), (100, "g", "butter, softened", "Dairy"), (3, "tbsp", "sorghum syrup or golden syrup", "Pantry")],
  "steps": [("Rub the cold butter into the flour, baking powder, bicarb and salt until it looks like coarse crumbs.", 5), ("Stir in the buttermilk to a soft dough, pat out 3cm thick and cut into 8 rounds.", 5), ("Pack the biscuits into a buttered cast-iron frying pan and bake at 220°C until risen and golden.", 16), ("Beat the softened butter with the syrup and a pinch of salt.", 3), ("Serve the biscuits hot, split, with the syrup butter.", 3)]},
 {"n": "Ham hock and pinto bean soup", "course": "s",
  "line": "Pinto beans simmered all afternoon with smoked ham hock, onion and bay, ladled into tin bowls.",
  "note": "Thick soup of pinto beans slow-cooked with smoked ham hock, onion, garlic and bay.",
  "prep": 15, "cook": 630, "ahead": "Soak the beans overnight; the soup keeps 3 days in the fridge and thickens as it sits",
  "ing": [(400, "g", "dried pinto beans", "Pantry"), (1, "", "smoked ham hock, about 800g", "Meat"), (1, "", "brown onion, diced", "Produce"), (3, "", "garlic cloves, crushed", "Produce"), (2, "", "bay leaves", "Spices"), (1, "tsp", "dried oregano", "Spices"), (2, "l", "water", "Pantry")],
  "steps": [("Cover the beans with plenty of cold water and soak overnight.", 480), ("Drain the beans and put them in a big pot with the ham hock, onion, garlic, bay, oregano and the water.", 8), ("Simmer gently, partly covered, until the beans are soft and the meat falls off the bone.", 140), ("Lift out the hock, shred the meat and stir it back in, mashing some beans to thicken, and season.", 10), ("Ladle into bowls.", 3)],
  "alt": {"veg": {"n": "Smoky pinto bean soup (vegetarian)", "note": "Thick soup of pinto beans slow-cooked with onion, garlic, bay and smoked paprika.", "prep": 15, "cook": 580, "ahead": "Soak the beans overnight; cook the soup up to 3 days ahead",
                  "ing": [(400, "g", "dried pinto beans", "Pantry"), (1, "", "brown onion, diced", "Produce"), (3, "", "garlic cloves, crushed", "Produce"), (2, "", "bay leaves", "Spices"), (2, "tsp", "smoked paprika", "Spices"), (1, "tsp", "dried oregano", "Spices"), (2, "tbsp", "olive oil", "Pantry"), (1.75, "l", "vegetable stock", "Pantry")],
                  "steps": [("Cover the beans with cold water and soak overnight.", 480), ("Soften the onion and garlic in the oil with the paprika.", 8), ("Add the drained beans, bay, oregano and stock and simmer until the beans are soft.", 95), ("Mash some of the beans to thicken, season and serve.", 10)]}}},
 {"n": "Bowl of Texas red", "course": "m",
  "line": "Beef chuck slow-simmered in dried red chiles, cumin and garlic, no beans, with onion and crackers.",
  "note": "Beef chuck chili of dried red chiles, cumin and garlic, with raw onion and crackers.",
  "prep": 25, "cook": 185, "ahead": "Cook the chili up to 3 days ahead; it is better reheated",
  "ing": [(1.2, "kg", "beef chuck steak, in 2cm cubes", "Meat"), (6, "", "dried ancho or guajillo chillies, seeds out", "Spices"), (2, "", "brown onions, 1 diced, 1 chopped to serve", "Produce"), (5, "", "garlic cloves, crushed", "Produce"), (1, "tbsp", "ground cumin", "Spices"), (2, "tsp", "dried oregano", "Spices"), (2, "tbsp", "fine polenta (cornmeal)", "Pantry"), (3, "tbsp", "lard or vegetable oil", "Pantry"), (750, "ml", "beef stock", "Pantry"), (1, "", "packet water crackers", "Pantry")],
  "steps": [("Toast the chillies in a dry frying pan a few seconds a side, soak in 375ml boiling water for 15 minutes, then blend smooth with the water.", 20), ("Brown the beef in batches in the fat.", 15), ("Soften the diced onion and garlic in the same pot, then add the cumin and oregano for a minute.", 8), ("Add the beef, chilli paste and stock, cover and simmer very gently until the beef is tender.", 150), ("Stir in the polenta to thicken and simmer 10 minutes more, then season.", 12), ("Serve in bowls with chopped onion and crackers.", 3)],
  "alt": {"veg": {"n": "Bowl of Texas red with mushrooms (vegetarian)", "note": "Field mushroom and black bean chili in dried red chiles, cumin and garlic, with onion and crackers.", "prep": 25, "cook": 60, "ahead": "Cook the chili up to 3 days ahead and reheat",
                  "ing": [(750, "g", "field mushrooms, chopped", "Produce"), (1, "", "x 400g tin black beans, drained", "Pantry"), (6, "", "dried ancho or guajillo chillies, seeds out", "Spices"), (2, "", "brown onions, 1 diced, 1 chopped to serve", "Produce"), (5, "", "garlic cloves, crushed", "Produce"), (1, "tbsp", "ground cumin", "Spices"), (2, "tsp", "dried oregano", "Spices"), (2, "tbsp", "fine polenta (cornmeal)", "Pantry"), (3, "tbsp", "vegetable oil", "Pantry"), (500, "ml", "vegetable stock", "Pantry"), (1, "", "packet water crackers", "Pantry")],
                  "steps": [("Toast, soak and blend the chillies with 375ml boiling water.", 20), ("Brown the mushrooms hard in the oil in batches.", 12), ("Soften the diced onion and garlic, add the spices, then the mushrooms, beans, chilli paste and stock and simmer.", 35), ("Stir in the polenta, simmer 10 minutes and serve with onion and crackers.", 15)]}}},
 {"n": "Chicken and drop dumplings", "course": "m",
  "line": "Chicken stewed with carrot, celery and thyme under soft buttermilk dumplings, Kansas farm cooking.",
  "note": "Stewed chicken with carrot, celery and thyme in gravy, topped with steamed buttermilk dumplings.",
  "prep": 25, "cook": 75, "ahead": "Stew the chicken up to a day ahead; bring back to a simmer and drop in the dumplings to serve",
  "ing": [(1.2, "kg", "chicken thighs and drumsticks, bone in", "Meat"), (40, "g", "butter", "Dairy"), (1, "", "brown onion, diced", "Produce"), (2, "", "carrots, sliced", "Produce"), (2, "", "celery sticks, sliced", "Produce"), (40, "g", "plain flour", "Pantry"), (1.25, "l", "chicken stock", "Pantry"), (1, "tsp", "dried thyme", "Spices"), (200, "g", "self-raising flour", "Pantry"), (200, "ml", "buttermilk", "Dairy"), (2, "tbsp", "chopped parsley", "Produce")],
  "steps": [("Brown the seasoned chicken in the butter and set aside.", 12), ("Soften the onion, carrots and celery in the pan, stir in the plain flour, then the stock and thyme.", 10), ("Return the chicken and simmer covered until tender, then lift out, pull the meat off the bones and return it.", 45), ("Mix the self-raising flour, a pinch of salt, the buttermilk and parsley to a soft dough.", 4), ("Drop spoonfuls onto the simmering stew, cover tightly and cook until the dumplings are puffed and dry inside.", 15), ("Serve in deep bowls.", 3)],
  "alt": {"veg": {"n": "Vegetable stew and drop dumplings (vegetarian)", "note": "Carrot, celery, potato and white beans stewed with thyme, topped with buttermilk dumplings.", "prep": 20, "cook": 45, "ahead": "Make the stew up to a day ahead; drop in the dumplings to serve",
                  "ing": [(40, "g", "butter", "Dairy"), (1, "", "brown onion, diced", "Produce"), (2, "", "carrots, sliced", "Produce"), (2, "", "celery sticks, sliced", "Produce"), (400, "g", "waxy potatoes, diced", "Produce"), (1, "", "x 400g tin cannellini beans, drained", "Pantry"), (40, "g", "plain flour", "Pantry"), (1.25, "l", "vegetable stock", "Pantry"), (1, "tsp", "dried thyme", "Spices"), (200, "g", "self-raising flour", "Pantry"), (200, "ml", "buttermilk", "Dairy"), (2, "tbsp", "chopped parsley", "Produce")],
                  "steps": [("Soften the onion, carrots and celery in the butter, stir in the plain flour, then the stock and thyme.", 12), ("Add the potatoes and beans and simmer until tender.", 25), ("Mix the self-raising flour, salt, buttermilk and parsley, drop spoonfuls on top, cover and cook until puffed.", 18), ("Serve in deep bowls.", 3)]}}},
 {"n": "Dried peach cobbler", "course": "w",
  "line": "Dried peaches stewed with brown sugar and cinnamon under a golden buttermilk crust, cream to pour.",
  "note": "Stewed dried peaches with brown sugar and cinnamon under a buttermilk cobbler crust, with cream.",
  "prep": 20, "cook": 70, "ahead": "Stew the peaches up to 2 days ahead; top and bake to serve",
  "ing": [(400, "g", "dried peaches", "Pantry"), (750, "ml", "water", "Pantry"), (120, "g", "brown sugar", "Pantry"), (1, "tsp", "ground cinnamon", "Spices"), (200, "g", "self-raising flour", "Pantry"), (60, "g", "caster sugar", "Pantry"), (80, "g", "cold butter, diced", "Dairy"), (150, "ml", "buttermilk", "Dairy"), (300, "ml", "pure cream", "Dairy")],
  "steps": [("Simmer the peaches in the water until plump and soft, then stir in the brown sugar and cinnamon and pour into a baking dish.", 30), ("Rub the butter into the flour and caster sugar, then stir in the buttermilk to a soft dough.", 6), ("Drop spoonfuls of dough over the hot peaches and bake at 190°C until golden and bubbling.", 35), ("Rest 10 minutes and serve warm with cold cream.", 15)]},
 {"n": "Whiskey hot toddy", "course": "d",
  "line": "Rye whiskey, honey and lemon topped up with hot water and a clove-studded lemon, for a cold night.",
  "note": "Rye whiskey with honey, lemon juice and hot water, clove-studded lemon slice.",
  "prep": 10, "cook": 0, "ahead": "Stud the lemon slices with cloves up to a day ahead; mix to serve",
  "ing": [(240, "ml", "rye whiskey", "Bottle shop"), (4, "tbsp", "honey", "Pantry"), (2, "", "lemons, 1 juiced, 1 sliced", "Produce"), (12, "", "whole cloves", "Spices"), (1, "l", "boiling water", "Pantry")],
  "steps": [("Push 3 cloves into each of 4 lemon slices.", 4), ("Divide the whiskey, honey and lemon juice between 4 heatproof glasses, top with boiling water, stir and float a lemon slice in each.", 5)],
  "alt": {"af": {"n": "Honey lemon toddy (alcohol-free)", "note": "Strong black tea with honey, lemon juice and a clove-studded lemon slice, served steaming.", "prep": 10, "cook": 0, "ahead": "Stud the lemon slices with cloves up to a day ahead; brew to serve",
                 "ing": [(4, "", "black tea bags", "Drinks"), (4, "tbsp", "honey", "Pantry"), (2, "", "lemons, 1 juiced, 1 sliced", "Produce"), (12, "", "whole cloves", "Spices"), (1, "l", "boiling water", "Pantry")],
                 "steps": [("Push 3 cloves into each of 4 lemon slices.", 4), ("Brew the tea strong in the boiling water, then pour over the honey and lemon juice in 4 glasses with a lemon slice in each.", 6)]}}},
]
