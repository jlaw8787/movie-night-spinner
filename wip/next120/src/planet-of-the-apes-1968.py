# Planet of the Apes (1968). Kiosk layout off the beach: a produce stall in the open-air market of Ape City, the day Taylor runs through it.
# Sources opened: Wikipedia "Planet of the Apes (1968 film)" (plot, year 3978, castes, tribunal, Forbidden Zone, filming at Malibu Creek
# and Westward Beach, John Chambers' make-up), Filmsite parts 1 to 3 (the cornfield and fruit tree raid, adobe huts of Ape City,
# the market where apes pelt Taylor with fruit, Zaius on humans raiding the green belts, Taylor writing in the dirt, the doll),
# GradeSaver quotes page, TV Tropes film page, Moviemistakes quotes page (quote checks). Wikiquote's page would not open.
# Quote check: "Take your stinking paws off me, you damned dirty ape!" read on GradeSaver and TV Tropes (Filmsite and Moviemistakes
# have it as "stinkin'"). Zaius' crops line and "Human see, human do" were found on one page only, so they are not printed as quotes.
FILM = {"id": "Planet of the Apes (1968)", "theme": "scifi",
        "T": "Fresh from the green belt, picked before the hunt.",
        "D": "An astronaut crash-lands on a planet where apes rule and humans are hunted, caged and studied.",
        "P": "Shuck the corn when the gorillas ride into the cornfield."}
FORMAT = {"format": "kiosk", "era": "1960s", "tone": "eerie"}
PALETTE = {"dark": "#2b1d12", "accent": "#c8782c"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = ["Take your stinking paws off me, you damned dirty ape!"]
FLAVOUR = {"venue": "Ape City Market Stall", "sign": "Ape City. Fruit and grain from the green belt",
           "note": {"text": "Take your stinking paws off me, you damned dirty ape!", "by": "Taylor", "kind": "quote"},
           "winks": ["Taylor writing in the dirt", "Zira's notebook", "The tribunal and Dr. Honorious", "The talking doll in the cave", "The scarecrows on the ridge"],
           "prop": {"kind": "tag", "title": "Ape City Market", "lines": ["Green belt produce", "Picked at first light"]},
           "number": "3978", "kick": "MARKET STALL", "beach": False, "pay": "",
           "strip": [["Out front", ""], ["Sky", "Dust"], ["Wind", "Off the desert"], ["Hunt", "Back from the fields"], ["Stall shuts", "Sundown"]],
           "forecast": "Dry and dusty, gorillas on horseback by noon"}
HOUSE = {"s": {"n": "Warm salted almonds and dried figs", "note": "Almonds roasted with sea salt and soft dried figs, piled in a wooden bowl on the counter.", "meat": False},
         "d": {"n": "Iced fresh mint tea", "note": "Fresh mint leaves steeped with a little honey, cooled and poured over ice.", "alc": False}}
TRIVIA = [
 {"q": "What year does Taylor read on the ship's clock after the crash?", "a": ["2673", "3978", "3955", "2006"], "c": 1},
 {"q": "Who designed the ape make-up and won an honorary Oscar for it?", "a": ["Rick Baker", "Dick Smith", "Stan Winston", "John Chambers"], "c": 3},
 {"q": "Where was the Statue of Liberty ending shot?", "a": ["Westward Beach near Point Dume", "Venice Beach", "Big Sur", "Lake Powell"], "c": 0},
]
DISHES = [
 {"n": "Charred green belt corn on the cob", "course": "s",
  "line": "Sweet corn charred over coals with herb butter and flaky salt, the crop Zaius says humans raid.",
  "note": "Corn on the cob charred and brushed with herb butter.",
  "prep": 10, "cook": 15, "ahead": "Make the herb butter up to 3 days ahead and keep it in the fridge; char the corn to serve",
  "ing": [(4, "", "corn cobs, husks pulled back or removed", "Produce"), (80, "g", "butter, softened", "Dairy"), (2, "tbsp", "chopped parsley", "Produce"), (1, "tbsp", "chopped chives", "Produce"), (1, "tsp", "thyme leaves", "Produce"), (1, "", "garlic clove, crushed", "Produce"), (1, "tsp", "sea salt flakes", "Pantry"), (1, "", "lime, in wedges", "Produce")],
  "steps": [("Mash the butter with the parsley, chives, thyme and garlic.", 5), ("Cook the corn on a very hot barbecue or chargrill pan, turning, until blackened in patches and tender.", 12), ("Brush the hot corn with the herb butter, scatter with salt flakes and serve with lime.", 5)]},
 {"n": "Adobe oven fig and walnut flatbread", "course": "s",
  "line": "Blistered flatbread with fresh figs, toasted walnuts, soft goat cheese and honey, torn to share.",
  "note": "Flatbread with fresh figs, walnuts, goat cheese and honey.",
  "prep": 20, "cook": 75, "ahead": "Make the dough up to a day ahead and keep it in the fridge; bring to room temperature and bake to serve",
  "ing": [(300, "g", "plain flour", "Pantry"), (1, "tsp", "dried yeast", "Pantry"), (1, "tsp", "sugar", "Pantry"), (200, "ml", "warm water", "Pantry"), (2, "tbsp", "olive oil", "Pantry"), (6, "", "fresh figs, quartered", "Produce"), (60, "g", "walnuts, toasted and broken", "Pantry"), (120, "g", "soft goat's cheese", "Dairy"), (2, "tbsp", "honey", "Pantry"), (1, "tbsp", "thyme leaves", "Produce")],
  "steps": [("Mix the flour, yeast, sugar, a pinch of salt, the warm water and 1 tbsp oil into a soft dough and knead until smooth.", 10), ("Cover and leave to rise until doubled.", 60), ("Stretch the dough into 2 rough ovals on hot oiled trays and bake at 250C until blistered.", 8), ("Scatter with the figs, walnuts and goat's cheese, drizzle with the honey and the rest of the oil, add the thyme and tear to share.", 5)]},
 {"n": "Harvest barley and squash stew", "course": "m",
  "line": "Pearl barley, roast butternut squash, carrots and white beans in thyme broth, from the market pot.",
  "note": "Barley stew with roast squash, carrots and white beans.",
  "prep": 20, "cook": 60, "ahead": "Make up to 2 days ahead and reheat with a splash of water; it thickens as it sits",
  "ing": [(800, "g", "butternut pumpkin, peeled and cubed", "Produce"), (3, "tbsp", "olive oil", "Pantry"), (1, "", "brown onion, diced", "Produce"), (2, "", "carrots, diced", "Produce"), (2, "", "celery sticks, diced", "Produce"), (3, "", "garlic cloves, sliced", "Produce"), (200, "g", "pearl barley, rinsed", "Pantry"), (1.5, "l", "vegetable stock", "Pantry"), (400, "g", "tin cannellini beans, drained", "Pantry"), (4, "", "thyme sprigs", "Produce"), (100, "g", "baby spinach", "Produce"), (1, "", "loaf crusty bread", "Bakery")],
  "steps": [("Toss the pumpkin in 2 tbsp oil and roast at 220C until browned at the edges.", 30), ("Meanwhile soften the onion, carrots, celery and garlic in the rest of the oil.", 10), ("Add the barley, stock and thyme and simmer until the barley is tender.", 40), ("Stir in the beans, roast pumpkin and spinach, warm through and season well.", 5), ("Ladle into bowls and serve with the bread.", 3)]},
 {"n": "Stuffed bell peppers with rice and pine nuts", "course": "m",
  "line": "Red peppers baked full of rice, tomato, currants, pine nuts and dill, cool yogurt over the top.",
  "note": "Baked peppers stuffed with rice, currants and pine nuts, yogurt.",
  "prep": 20, "cook": 55, "ahead": "Stuff the peppers up to a day ahead and keep them covered in the fridge; bake to serve",
  "ing": [(4, "", "large red capsicums", "Produce"), (200, "g", "long-grain rice", "Pantry"), (1, "", "brown onion, finely chopped", "Produce"), (3, "tbsp", "olive oil", "Pantry"), (40, "g", "pine nuts", "Pantry"), (40, "g", "currants", "Pantry"), (400, "g", "tin crushed tomatoes", "Pantry"), (1, "tsp", "ground allspice", "Spices"), (1, "", "bunch dill", "Produce"), (300, "ml", "vegetable stock", "Pantry"), (200, "g", "Greek yoghurt", "Dairy")],
  "steps": [("Soften the onion in the oil, add the pine nuts until golden, then stir in the rice, currants, allspice and half the tomatoes.", 10), ("Add 250ml of the stock, cover and cook gently until the liquid is absorbed, then stir through chopped dill and season.", 15), ("Cut the tops off the capsicums, scoop out the seeds and fill them with the rice.", 5), ("Stand them in a baking dish with the rest of the tomatoes and stock, put the tops back on, cover and bake at 190C until soft.", 40), ("Serve with the yoghurt and more dill.", 3)]},
 {"n": "Banana and date upside-down cake", "course": "w",
  "line": "Caramel bananas and dates baked upside down in a brown sugar sponge, honey cream on the side.",
  "note": "Caramel banana and date upside-down cake with honey cream.",
  "prep": 20, "cook": 60, "ahead": "Bake up to a day ahead and keep it covered; warm slices in a low oven and whip the cream to serve",
  "ing": [(150, "g", "butter, softened, plus 50g for the caramel", "Dairy"), (100, "g", "brown sugar, for the caramel", "Pantry"), (3, "", "ripe bananas, sliced lengthways", "Produce"), (8, "", "medjool dates, pitted and halved", "Produce"), (150, "g", "brown sugar", "Pantry"), (3, "", "eggs", "Dairy"), (225, "g", "self-raising flour", "Pantry"), (1, "tsp", "ground cinnamon", "Spices"), (125, "ml", "milk", "Dairy"), (300, "ml", "thickened cream", "Dairy"), (2, "tbsp", "honey", "Pantry")],
  "steps": [("Melt 50g butter with 100g brown sugar and pour it into a lined 23cm cake tin, then lay the bananas and dates in it, cut side down.", 8), ("Beat the 150g butter with 150g brown sugar until pale, beat in the eggs, then fold in the flour, cinnamon and milk.", 10), ("Spread the batter over the fruit and bake at 180C until a skewer comes out clean.", 45), ("Rest for 10 minutes, then turn out onto a plate.", 10), ("Whip the cream with the honey and serve with warm slices.", 5)]},
 {"n": "Watermelon and mint cooler", "course": "d",
  "line": "Fresh watermelon pressed with lime juice and torn mint, poured over ice from a clay jug at the stall.",
  "note": "Pressed watermelon, lime and mint over ice.",
  "prep": 10, "cook": 0, "ahead": "Blend and strain the watermelon up to a day ahead and keep it cold; add the mint and ice to serve",
  "ing": [(1.5, "kg", "seedless watermelon flesh, cubed", "Produce"), (2, "", "limes, juiced", "Produce"), (1, "", "bunch mint", "Produce"), (1, "tbsp", "honey", "Pantry"), (1, "", "bag of ice", "Frozen")],
  "steps": [("Blend the watermelon with the lime juice and honey and push it through a sieve into a jug.", 6), ("Bruise the mint into the jug, add plenty of ice and pour.", 4)]},
]
