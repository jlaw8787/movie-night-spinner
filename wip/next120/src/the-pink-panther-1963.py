# The Pink Panther (1963). Ski lodge layout, the Miramonti Majestic Grand Hotel at Cortina d'Ampezzo, one apres-ski night.
# Sources: Wikipedia (The_Pink_Panther_(1963_film): plot, Cortina filming Jan 1963, Rome villa party), movie-locations.com
# Pink-Panther-1963 (Miramonti Majestic Grand Hotel, where Sir Charles, George and the Clouseaus stay; the white glove),
# filmsite.org pinkpanther (globe, bathtub, zebra, gorillas, closing line), TV Tropes Film/ThePinkPanther1963 (Fran Jeffries
# sings at the ski lodge, Dala drunk on champagne, gorilla suits, closing line), Pink Panther fandom wiki, moviequotes.com,
# framerated.co.uk. Casunziei: Wikipedia (Casunziei, Cortina's beet ravioli with butter, poppy seeds and parmesan).
# Quote checked word for word on filmsite.org and TV Tropes.
FILM = {"id": "The Pink Panther (1963)", "theme": "uptown",
        "T": "Après-ski at Cortina. Keep an eye on the jewels.",
        "D": "A clumsy French inspector chases a gentleman jewel thief to an Alpine ski resort, never noticing who his own wife is helping.",
        "P": "Serve the mains when the singer takes the floor at the ski lodge."}
FORMAT = {"format": "skilodge", "era": "1960s", "tone": "glossy"}
PALETTE = {"dark": "#2a1830", "accent": "#d96a9c"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = ["Well, you know, it wasn't easy."]
FLAVOUR = {"venue": "Miramonti Majestic", "sign": "Grand Hotel, Cortina d'Ampezzo",
           "note": {"text": "Well, you know, it wasn't easy.", "by": "Inspector Clouseau", "kind": "quote"},
           "winks": ["The globe that floors Clouseau", "Two gorillas at one empty safe", "A white glove at every job", "George hiding in Simone's bath"],
           "prop": {"kind": "ticket", "title": "Dolomites Ski Week", "lines": ["Italian Alps, winter", "All lifts, all week"]},
           "number": "1963", "currency": "L", "country": "IT", "priceK": 1.6}
HOUSE = {"s": {"n": "Speck and grissini", "note": "Thin slices of smoked speck wound around crisp grissini, out on the bar after the last run.", "meat": True},
         "d": {"n": "Vin brulé by the fire", "note": "Hot red wine with orange peel, cloves and cinnamon, ladled out in the lodge after dark.", "alc": True}}
TRIVIA = [{"q": "What does the Phantom leave behind at the scene of each theft?", "a": ["A white glove", "A pink rose", "A calling card", "A single pearl"], "c": 0},
          {"q": "What is the name of Inspector Clouseau's wife?", "a": ["Simone", "Dala", "Monique", "Sylvie"], "c": 0},
          {"q": "Which Italian ski resort did the film shoot at in January 1963?", "a": ["Cortina d'Ampezzo", "St. Moritz", "Chamonix", "Kitzbühel"], "c": 0}]
DISHES = [
 {"n": "Casunziei all'ampezzana", "course": "s",
  "line": "Beetroot ravioli in half-moons with melted butter, poppy seeds and parmesan, the Cortina way.",
  "note": "Half-moon ravioli filled with beetroot, potato and ricotta, with butter, poppy seeds and parmesan.",
  "prep": 85, "cook": 30, "ahead": "Fill and shape the ravioli up to a day ahead and keep them on a floured tray in the fridge; cook to serve",
  "ing": [(300, "g", "00 flour", "Pantry"), (3, "", "eggs", "Dairy"), (400, "g", "cooked beetroot, drained", "Produce"), (1, "", "floury potato, about 200g", "Produce"), (100, "g", "fresh ricotta", "Dairy"), (100, "g", "parmesan, finely grated", "Dairy"), (0.25, "tsp", "ground nutmeg", "Spices"), (100, "g", "butter", "Dairy"), (1, "tbsp", "poppy seeds", "Spices")],
  "steps": [("Mix the flour and eggs into a dough and knead until smooth.", 10), ("Wrap the dough and leave it to rest at room temperature.", 30), ("Boil the potato in its skin until tender, then peel it.", 20), ("Blitz the beetroot, potato, ricotta, 30g of the parmesan and the nutmeg to a thick puree and season.", 5), ("Roll the dough out thin and cut it into 7cm rounds.", 20), ("Put a teaspoon of filling on each round, fold into half-moons and press the edges to seal.", 20), ("Cook in boiling salted water for 3 to 4 minutes until they float.", 5), ("Melt the butter until foaming.", 3), ("Toss the ravioli in the butter and serve with the poppy seeds and the rest of the parmesan.", 3)]},
 {"n": "Speck canederli in broth", "course": "s",
  "line": "Bread dumplings studded with smoked speck and chives, poached in clear beef broth, Tyrolean ski food.",
  "note": "Speck and chive bread dumplings in clear beef broth.",
  "prep": 35, "cook": 20, "ahead": "Shape the dumplings up to a day ahead and keep them covered in the fridge; poach in the broth to serve",
  "ing": [(200, "g", "stale white bread, cut in small cubes", "Bakery"), (100, "g", "speck, finely diced", "Deli"), (1, "", "brown onion, finely chopped", "Produce"), (20, "g", "butter", "Dairy"), (2, "", "eggs", "Dairy"), (200, "ml", "milk", "Dairy"), (2, "tbsp", "flat-leaf parsley, chopped", "Produce"), (1, "", "bunch chives, snipped", "Produce"), (50, "g", "plain flour", "Pantry"), (1.5, "l", "beef stock", "Pantry")],
  "steps": [("Fry the onion and speck in the butter until soft and golden.", 6), ("Whisk the eggs and milk, pour over the bread with the speck, onion, parsley and half the chives, and leave to soak.", 20), ("Mix in the flour and roll into 8 firm balls with wet hands.", 10), ("Bring the stock to a gentle simmer and poach the dumplings until they float and are cooked through.", 15), ("Serve 2 in each bowl of broth with the rest of the chives.", 3)],
  "alt": {"veg": {"n": "Spinach canederli in broth (vegetarian)", "note": "Bread dumplings of spinach and cheese poached in clear vegetable broth with chives.", "prep": 35, "cook": 20, "ahead": "Shape the spinach dumplings up to a day ahead; poach in the broth to serve",
                  "ing": [(200, "g", "stale white bread, cut in small cubes", "Bakery"), (250, "g", "baby spinach", "Produce"), (1, "", "brown onion, finely chopped", "Produce"), (20, "g", "butter", "Dairy"), (2, "", "eggs", "Dairy"), (200, "ml", "milk", "Dairy"), (80, "g", "parmesan, grated", "Dairy"), (1, "", "bunch chives, snipped", "Produce"), (50, "g", "plain flour", "Pantry"), (1.5, "l", "vegetable stock", "Pantry")],
                  "steps": [("Soften the onion in the butter, add the spinach until wilted, then squeeze dry and chop.", 8), ("Whisk the eggs and milk, pour over the bread with the spinach, onion and parmesan, and leave to soak.", 20), ("Mix in the flour and roll into 8 firm balls.", 10), ("Poach in the simmering stock until they float.", 15), ("Serve in the broth with the chives.", 3)]}}},
 {"n": "Venison stew with soft polenta", "course": "m",
  "line": "Slow-braised venison with juniper and rosemary on soft parmesan polenta, a gentleman thief's dinner.",
  "note": "Slow-braised venison with juniper, rosemary and tomato over soft parmesan polenta.",
  "prep": 25, "cook": 160, "ahead": "Braise the venison up to 2 days ahead and reheat gently; make the polenta to serve",
  "ing": [(1, "kg", "venison shoulder or beef chuck, diced", "Meat"), (2, "tbsp", "plain flour", "Pantry"), (3, "tbsp", "olive oil", "Pantry"), (1, "", "brown onion, diced", "Produce"), (1, "", "carrot, diced", "Produce"), (1, "", "celery stick, diced", "Produce"), (2, "", "garlic cloves, sliced", "Produce"), (6, "", "juniper berries, crushed", "Spices"), (2, "", "bay leaves", "Spices"), (1, "", "rosemary sprig", "Produce"), (2, "tbsp", "tomato paste", "Pantry"), (1, "tbsp", "red wine vinegar", "Pantry"), (750, "ml", "beef stock", "Pantry"), (250, "g", "polenta", "Pantry"), (50, "g", "butter", "Dairy"), (60, "g", "parmesan, grated", "Dairy")],
  "steps": [("Toss the venison in the flour and brown it in the oil in batches.", 15), ("Soften the onion, carrot and celery in the same pot.", 10), ("Stir in the garlic, juniper and tomato paste for a minute.", 3), ("Add the vinegar, stock, bay and rosemary, cover and simmer gently until the meat is very tender.", 120), ("Bring 1.25 litres of salted water to the boil and whisk in the polenta, then stir often over low heat until thick and soft.", 40), ("Beat the butter and parmesan into the polenta and serve the stew on top.", 3)],
  "alt": {"veg": {"n": "Porcini and chestnut stew with soft polenta (vegetarian)", "note": "Field mushrooms, porcini and chestnuts braised with juniper over soft parmesan polenta.", "prep": 20, "cook": 75, "ahead": "Make the mushroom stew up to 2 days ahead and reheat; make the polenta to serve",
                  "ing": [(20, "g", "dried porcini mushrooms", "Pantry"), (750, "g", "field mushrooms, thickly sliced", "Produce"), (200, "g", "cooked peeled chestnuts", "Pantry"), (3, "tbsp", "olive oil", "Pantry"), (1, "", "brown onion, diced", "Produce"), (1, "", "carrot, diced", "Produce"), (2, "", "garlic cloves, sliced", "Produce"), (6, "", "juniper berries, crushed", "Spices"), (1, "", "rosemary sprig", "Produce"), (2, "tbsp", "tomato paste", "Pantry"), (500, "ml", "vegetable stock", "Pantry"), (250, "g", "polenta", "Pantry"), (50, "g", "butter", "Dairy"), (60, "g", "parmesan, grated", "Dairy")],
                  "steps": [("Soak the porcini in 250ml hot water, then chop them and keep the liquid.", 10), ("Brown the field mushrooms in the oil in batches.", 10), ("Soften the onion and carrot, then add the garlic, juniper and tomato paste.", 8), ("Add the porcini and their liquid, the stock, rosemary and chestnuts and simmer until thick.", 30), ("Cook the polenta in 1.25 litres of salted water, stirring often, then beat in the butter and parmesan and serve the stew on top.", 40)]}}},
 {"n": "Apple strudel with vanilla cream", "course": "w",
  "line": "Thin pastry rolled round cinnamon apples, sultanas and pine nuts, served warm with vanilla cream.",
  "note": "Flaky pastry rolled around cinnamon apples, sultanas and pine nuts, with whipped vanilla cream.",
  "prep": 30, "cook": 45, "ahead": "Mix the apple filling and toast the crumbs up to a day ahead; roll and bake to serve",
  "ing": [(8, "", "sheets filo pastry", "Frozen"), (100, "g", "butter, melted, plus 30g for the crumbs", "Dairy"), (40, "g", "dry breadcrumbs", "Pantry"), (5, "", "Granny Smith apples, peeled and thinly sliced", "Produce"), (80, "g", "caster sugar", "Pantry"), (1, "tsp", "ground cinnamon", "Spices"), (1, "", "lemon, zested and juiced", "Produce"), (60, "g", "sultanas", "Pantry"), (40, "g", "pine nuts", "Pantry"), (300, "ml", "thickened cream", "Dairy"), (1, "tsp", "vanilla extract", "Pantry"), (1, "tbsp", "icing sugar", "Pantry")],
  "steps": [("Toast the breadcrumbs in 30g of butter until golden.", 5), ("Toss the apples with the sugar, cinnamon, lemon, sultanas and pine nuts.", 10), ("Layer the filo sheets on a tea towel, brushing each with melted butter.", 10), ("Scatter the crumbs along one long edge, pile the apples on top and roll up tightly, then brush with butter.", 5), ("Bake at 190°C until crisp and deep golden.", 35), ("Rest the strudel before slicing.", 10), ("Whip the cream with the vanilla, dust the strudel with icing sugar and serve warm with the cream.", 4)]},
 {"n": "White peach Bellini", "course": "d",
  "line": "Cold prosecco over white peach puree, blushing pink as the Princess's diamond.",
  "note": "Chilled prosecco poured over white peach puree.",
  "prep": 10, "cook": 0, "ahead": "Blend the peach puree up to a day ahead and keep it cold; pour to order",
  "ing": [(1, "", "x 410g tin white peaches in juice, drained", "Pantry"), (1, "tsp", "lemon juice", "Produce"), (1, "", "x 750ml bottle prosecco, chilled", "Bottle shop")],
  "steps": [("Blend the peaches with the lemon juice until smooth, then push through a sieve and chill.", 7), ("Spoon 2 tablespoons of puree into each flute and top slowly with prosecco, stirring once.", 3)],
  "alt": {"af": {"n": "White peach Bellini (alcohol-free)", "note": "Chilled sparkling white grape juice over white peach puree, stirred once.", "prep": 10, "cook": 0, "ahead": "Blend the peach puree up to a day ahead and keep it cold",
                 "ing": [(1, "", "x 410g tin white peaches in juice, drained", "Pantry"), (1, "tsp", "lemon juice", "Produce"), (750, "ml", "sparkling white grape juice, chilled", "Drinks")],
                 "steps": [("Blend the peaches with the lemon juice until smooth, sieve and chill.", 7), ("Spoon the puree into flutes and top with the sparkling grape juice.", 3)]}}},
]
