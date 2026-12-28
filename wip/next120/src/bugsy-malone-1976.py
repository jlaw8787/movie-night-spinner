# Bugsy Malone (1976). Club layout, Fat Sam's Grand Slam speakeasy, New York, 1929, on the night of the big splurge fight.
# Sources: Wikipedia (Bugsy_Malone: plot, the Grand Slam, Dan seizing Sam's sarsaparilla racket, splurge guns and custard pies,
# Fat Sam boss of the Lower East Side, Fizzy the caretaker and tap dancer, Knuckles, Paul Williams songs, Pinewood),
# AFI Catalog (1929 New York, a bookstore whose false wall opens onto the art moderne speakeasy, pedal-powered cars, a 1929
# street set at Pinewood), tvtropes.org (Pop Becker's Bookstore front, custard pies), moviemistakes.com quotes and trivia (over
# 1000 custard pies, adult singers), IMDb Blousey Brown character quotes. TMDB files it under Family: dry card, kids cast.
# Quote "Brown? Sounds like a loaf of bread." read word for word on moviemistakes.com and IMDb.
FILM = {"id": "Bugsy Malone (1976)", "theme": "kids",
        "T": "Supper at the Grand Slam. Leave your splurge gun at the door.",
        "D": "In 1929 New York, a broke boxing scout falls for a singer at Fat Sam's speakeasy while a rival gang takes over the town with splurge guns.",
        "P": "Bring out the custard pies when Dandy Dan's gang walks in."}
FORMAT = {"format": "club", "era": "1930s-40s", "tone": "playful"}
PALETTE = {"dark": "#24151f", "accent": "#c9952f"}
SERIES = []
SET_YEAR = 1929
DRY = True
QUOTES = ["Brown? Sounds like a loaf of bread."]
FLAVOUR = {"venue": "Fat Sam's Grand Slam", "sign": "Behind Pop Becker's Bookstore, New York",
           "note": {"text": "Brown? Sounds like a loaf of bread.", "by": "Bugsy Malone", "kind": "quote"},
           "winks": ["Dandy Dan's splurge guns", "Knuckles cracking his knuckles", "Fizzy and his tap shoes", "The pedal-powered getaway cars"],
           "prop": {"kind": "card", "title": "Pop Becker's Books", "lines": ["Ask at the counter"]},
           "number": "1929", "priceEra": "1930s-40s",
           "words": {"Psst, from the stage": "Psst, from the next table"}}
HOUSE = {"s": {"n": "Salted soft pretzels", "note": "Warm twisted soft pretzels with coarse salt and a pot of yellow mustard.", "meat": False},
         "d": {"n": "Chocolate egg cream", "note": "Cold milk, chocolate syrup and seltzer stirred up foamy, a Lower East Side soda fountain classic.", "alc": False}}
TRIVIA = [{"q": "What do Dandy Dan's splurge guns fire in the story?", "a": ["Whipped cream", "Jelly beans", "Ink", "Pea soup"], "c": 0},
          {"q": "What shop hides the door to Fat Sam's speakeasy?", "a": ["A bookstore", "A barbershop", "A laundry", "A bakery"], "c": 0},
          {"q": "Who wrote the songs for Bugsy Malone?", "a": ["Paul Williams", "Stephen Sondheim", "Andrew Lloyd Webber", "Burt Bacharach"], "c": 0}]
DISHES = [
 {"n": "Steamed brown bread with whipped butter", "course": "s",
  "line": "Molasses and raisin brown bread steamed in a can, sliced warm with whipped butter, for Blousey.",
  "note": "Steamed molasses brown bread with raisins, sliced warm with whipped butter.",
  "prep": 20, "cook": 120, "ahead": "Steam the bread up to 2 days ahead, wrap and keep at room temperature; warm the slices in the oven",
  "ing": [(130, "g", "wholemeal flour", "Pantry"), (130, "g", "fine polenta (cornmeal)", "Pantry"), (130, "g", "rye flour", "Pantry"), (1.5, "tsp", "bicarbonate of soda", "Pantry"), (1, "tsp", "salt", "Pantry"), (480, "ml", "buttermilk", "Dairy"), (175, "ml", "treacle or molasses", "Pantry"), (100, "g", "raisins", "Pantry"), (125, "g", "salted butter, softened", "Dairy")],
  "steps": [("Whisk the flours, polenta, bicarb and salt, then stir in the buttermilk, treacle and raisins.", 8), ("Pour into 2 greased, clean 800g tins, cover tightly with greased foil and stand them in a deep pot with water halfway up.", 7), ("Cover the pot and simmer gently, topping up the water, until a skewer comes out clean.", 120), ("Beat the butter until pale and fluffy.", 3), ("Turn the bread out and slice it warm with the whipped butter.", 3)]},
 {"n": "Manhattan clam chowder", "course": "s",
  "line": "Clams, potato, celery and carrot in red tomato broth with thyme and crackers, a Lower East Side bowl.",
  "note": "Red tomato clam chowder with potato, celery, carrot and thyme, with saltine crackers.",
  "prep": 15, "cook": 30, "ahead": "Make the chowder base up to a day ahead; add the clams when you reheat it",
  "ing": [(1, "kg", "fresh clams (vongole), purged", "Seafood"), (2, "", "x 290g tins baby clams, drained, juice kept", "Seafood"), (2, "tbsp", "olive oil", "Pantry"), (1, "", "brown onion, diced", "Produce"), (2, "", "celery sticks, diced", "Produce"), (1, "", "carrot, diced", "Produce"), (400, "g", "waxy potatoes, diced", "Produce"), (1, "", "x 400g tin crushed tomatoes", "Pantry"), (750, "ml", "fish stock", "Pantry"), (1, "tsp", "dried thyme", "Spices"), (1, "", "packet water crackers", "Pantry")],
  "steps": [("Steam the fresh clams open in a covered pot with a splash of water, then lift out, pick most from the shells and strain the juice.", 10), ("Soften the onion, celery and carrot in the oil.", 8), ("Add the potatoes, tomatoes, stock, thyme and all the clam juice and simmer until the potatoes are tender.", 20), ("Stir in all the clams and warm through, and season with pepper.", 4), ("Serve in bowls with crackers on the side.", 3)],
  "alt": {"veg": {"n": "Manhattan vegetable chowder (vegetarian)", "note": "Red tomato chowder of potato, celery, carrot, corn and thyme, with crackers to crumble in.", "prep": 10, "cook": 25, "ahead": "Make the whole chowder up to 2 days ahead and reheat",
                  "ing": [(2, "tbsp", "olive oil", "Pantry"), (1, "", "brown onion, diced", "Produce"), (2, "", "celery sticks, diced", "Produce"), (1, "", "carrot, diced", "Produce"), (400, "g", "waxy potatoes, diced", "Produce"), (2, "", "corn cobs, kernels cut off", "Produce"), (1, "", "x 400g tin crushed tomatoes", "Pantry"), (1, "l", "vegetable stock", "Pantry"), (1, "tsp", "dried thyme", "Spices"), (1, "", "packet water crackers", "Pantry")],
                  "steps": [("Soften the onion, celery and carrot in the oil.", 8), ("Add the potatoes, corn, tomatoes, stock and thyme and simmer until the potatoes are tender.", 25), ("Season and serve with crackers.", 3)]}}},
 {"n": "Spaghetti and meatballs", "course": "m",
  "line": "Beef and pork meatballs in slow tomato sauce over spaghetti with parmesan, Little Italy style.",
  "note": "Beef and pork meatballs in slow-cooked tomato sauce over spaghetti with parmesan.",
  "prep": 30, "cook": 75, "ahead": "Make the meatballs and sauce up to 2 days ahead and reheat; cook the spaghetti to serve",
  "ing": [(400, "g", "beef mince", "Meat"), (250, "g", "pork mince", "Meat"), (60, "g", "fresh breadcrumbs", "Bakery"), (60, "ml", "milk", "Dairy"), (1, "", "egg", "Dairy"), (60, "g", "parmesan, finely grated, plus extra to serve", "Dairy"), (3, "", "garlic cloves, crushed", "Produce"), (1, "", "brown onion, finely diced", "Produce"), (2, "", "x 400g tins crushed tomatoes", "Pantry"), (1, "tsp", "dried oregano", "Spices"), (3, "tbsp", "olive oil", "Pantry"), (500, "g", "spaghetti", "Pantry"), (1, "", "small bunch basil", "Produce")],
  "steps": [("Soak the breadcrumbs in the milk, then mix with both minces, the egg, parmesan, a third of the garlic and salt, and roll into 20 balls.", 15), ("Brown the meatballs in batches in half the oil and set aside.", 12), ("Soften the onion and the rest of the garlic in the rest of the oil, add the tomatoes and oregano and simmer 15 minutes.", 18), ("Drop in the meatballs and simmer gently, covered, until cooked through and the sauce is thick.", 35), ("Cook the spaghetti in salted water until al dente and drain.", 12), ("Serve the meatballs and sauce over the spaghetti with torn basil and more parmesan.", 3)],
  "alt": {"veg": {"n": "Spaghetti and ricotta balls (vegetarian)", "note": "Baked ricotta and parmesan balls in slow-cooked tomato sauce over spaghetti with basil.", "prep": 20, "cook": 38, "ahead": "Roll the ricotta balls up to a day ahead and chill; bake and simmer to serve",
                  "ing": [(500, "g", "firm ricotta", "Dairy"), (80, "g", "parmesan, finely grated, plus extra to serve", "Dairy"), (80, "g", "fresh breadcrumbs", "Bakery"), (1, "", "egg", "Dairy"), (3, "", "garlic cloves, crushed", "Produce"), (1, "", "brown onion, finely diced", "Produce"), (2, "", "x 400g tins crushed tomatoes", "Pantry"), (1, "tsp", "dried oregano", "Spices"), (3, "tbsp", "olive oil", "Pantry"), (500, "g", "spaghetti", "Pantry"), (1, "", "small bunch basil", "Produce")],
                  "steps": [("Mix the ricotta, parmesan, breadcrumbs, egg, a third of the garlic and salt, roll into 20 balls and bake on an oiled tray at 200°C until golden.", 25), ("Meanwhile simmer the onion, the rest of the garlic, tomatoes and oregano in the oil for 15 minutes.", 18), ("Slip the ricotta balls into the sauce for 5 minutes and cook the spaghetti.", 12), ("Serve over the spaghetti with basil and more parmesan.", 3)]}}},
 {"n": "Chicken a la King in pastry shells", "course": "m",
  "line": "Chicken, mushrooms, peas and red bell pepper in cream sauce, spooned into flaky puff pastry shells.",
  "note": "Creamy chicken, mushroom and red bell pepper sauce in crisp puff pastry shells, with peas.",
  "prep": 20, "cook": 40, "ahead": "Make the creamy chicken up to a day ahead and reheat gently; bake the pastry shells to serve",
  "ing": [(600, "g", "chicken thigh fillets", "Meat"), (750, "ml", "chicken stock", "Pantry"), (2, "", "sheets frozen puff pastry, thawed", "Frozen"), (1, "", "egg, beaten", "Dairy"), (60, "g", "butter", "Dairy"), (200, "g", "button mushrooms, sliced", "Produce"), (1, "", "red capsicum, diced", "Produce"), (40, "g", "plain flour", "Pantry"), (250, "ml", "thickened cream", "Dairy"), (150, "g", "frozen peas", "Frozen"), (2, "tbsp", "chopped parsley", "Produce")],
  "steps": [("Poach the chicken in the stock until cooked, then lift out, cool a little and dice; keep the stock.", 20), ("Cut each pastry sheet into 4 rounds, score a smaller circle inside each, brush with egg and bake at 200°C until puffed and golden, then lift out the lids.", 18), ("Melt the butter and fry the mushrooms and capsicum until soft, then stir in the flour for a minute.", 8), ("Whisk in 500ml of the stock and the cream and simmer until thick, then add the chicken and peas and heat through.", 8), ("Spoon into the pastry shells, top with the lids and parsley and serve.", 4)],
  "alt": {"veg": {"n": "Mushroom a la King in pastry shells (vegetarian)", "note": "Creamy mushroom, red bell pepper and pea sauce in crisp puff pastry shells with parsley.", "prep": 15, "cook": 25, "ahead": "Make the creamy mushrooms up to a day ahead and reheat; bake the pastry shells to serve",
                  "ing": [(600, "g", "mixed mushrooms, thickly sliced", "Produce"), (2, "", "sheets frozen puff pastry, thawed", "Frozen"), (1, "", "egg, beaten", "Dairy"), (60, "g", "butter", "Dairy"), (1, "", "red capsicum, diced", "Produce"), (40, "g", "plain flour", "Pantry"), (500, "ml", "vegetable stock", "Pantry"), (250, "ml", "thickened cream", "Dairy"), (150, "g", "frozen peas", "Frozen"), (2, "tbsp", "chopped parsley", "Produce")],
                  "steps": [("Cut, score, egg-wash and bake the pastry rounds at 200°C until golden, then lift out the lids.", 18), ("Fry the mushrooms and capsicum in the butter until browned, then stir in the flour.", 10), ("Whisk in the stock and cream and simmer until thick, then add the peas.", 8), ("Spoon into the shells and top with lids and parsley.", 4)]}}},
 {"n": "Vanilla custard cream pie", "course": "w",
  "line": "Vanilla custard in a graham cracker crust under heaps of whipped cream, for eating, not throwing.",
  "note": "Vanilla custard in a graham cracker crust, piled high with whipped cream.",
  "prep": 30, "cook": 255, "ahead": "Make the pie up to a day ahead and keep it in the fridge; pile on the cream to serve",
  "ing": [(250, "g", "plain sweet biscuits (Marie or digestives), crushed", "Pantry"), (100, "g", "butter, melted", "Dairy"), (600, "ml", "full-cream milk", "Dairy"), (4, "", "egg yolks", "Dairy"), (120, "g", "caster sugar", "Pantry"), (40, "g", "cornflour", "Pantry"), (2, "tsp", "vanilla extract", "Pantry"), (30, "g", "butter, extra", "Dairy"), (300, "ml", "thickened cream", "Dairy"), (2, "tbsp", "icing sugar", "Pantry")],
  "steps": [("Mix the biscuit crumbs and melted butter, press into a 23cm pie dish and bake at 180°C for 10 minutes, then cool.", 25), ("Whisk the yolks, sugar and cornflour, then whisk in the hot milk.", 6), ("Return to the pan and stir over medium heat until it boils and turns very thick, then stir in the vanilla and extra butter.", 8), ("Pour into the crust, press baking paper on the surface and chill until set.", 240), ("Whip the cream with the icing sugar and pile it high on the pie to serve.", 6)]},
 {"n": "Sarsaparilla float", "course": "d",
  "line": "Cold sarsaparilla poured over vanilla ice cream until the foam climbs the glass, Fat Sam's racket.",
  "note": "Sarsaparilla soda poured over scoops of vanilla ice cream in tall glasses.",
  "prep": 5, "cook": 0, "ahead": "Chill the sarsaparilla and the glasses for at least an hour; build to serve",
  "ing": [(1.5, "l", "sarsaparilla soft drink, chilled", "Drinks"), (1, "l", "vanilla ice cream", "Frozen")],
  "steps": [("Put two scoops of ice cream in each tall glass.", 2), ("Pour the sarsaparilla slowly down the side and serve with a long spoon and a straw.", 3)]},
]
