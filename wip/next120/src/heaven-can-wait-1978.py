# Heaven Can Wait (1978). Hotel layout read as a home: the Farnsworth mansion kitchen, where the butlers learn Joe's training shake.
# Sources opened: Wikipedia "Heaven Can Wait (1978 film)" (plot, Rams, Super Bowl against the Steelers, Filoli as the Farnsworth mansion,
# Here Comes Mr. Jordan, awards), TV Tropes (liver and whey shake with alfalfa and bean curd, the butlers taught the recipe, the two cups
# of cocoa), IMDb quotes page (imdb.de: Max and the brown stuff, Everett and the cocoa and marshmallow, Sisk and the sailor suits, "a
# bunch of butlers"), moviemistakes.com quotes, filmyap.substack.com review (whipped liver with whey, dozens of servants, alto sax,
# $67 million for the team), TCM article.
# No quote is printed: the note is Everett's, written in his voice from the IMDb lines.
FILM = {"id": "Heaven Can Wait (1978)", "theme": "romcom",
        "T": "Back in the game, in somebody else's body.",
        "D": "A Rams quarterback taken to heaven too early comes back in a murdered millionaire's body, set on playing in the Super Bowl.",
        "P": "Pour the shakes when the butlers learn Joe's recipe."}
FORMAT = {"format": "hotel", "era": "1970s", "tone": "playful"}
PALETTE = {"dark": "#14243a", "accent": "#d4a531"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = []
FLAVOUR = {"venue": "Farnsworth Mansion Kitchen", "sign": "The Farnsworth Estate, staff kitchen",
           "note": {"text": "Mr. Farnsworth takes his cocoa at night with a marshmallow. Sisk sets a second cup for whoever he is talking to.", "by": "Everett", "kind": "note"},
           "winks": ["Joe's alto saxophone", "Football with a bunch of butlers", "Mr. Jordan, seen only by Joe", "A closet of sailor suits", "The Rams, bought for 67 million"],
           "prop": {"kind": "card", "title": "Training Shake", "lines": ["Whipped liver and whey", "Add sprouts. Blend hard."]},
           "number": "", "home": True, "pay": ""}
HOUSE = {"s": {"n": "Celery and carrot sticks", "note": "Crisp celery, carrot and radish on crushed ice with a cottage cheese and chive dip.", "meat": False},
         "d": {"n": "Hot cocoa with a marshmallow", "note": "Whole milk cocoa with a big marshmallow on top, served last thing at night.", "alc": False}}
TRIVIA = [
 {"q": "Which team does Joe Pendleton play quarterback for?", "a": ["Pittsburgh Steelers", "Los Angeles Rams", "Oakland Raiders", "Dallas Cowboys"], "c": 1},
 {"q": "Which 1941 film was the first screen version of the story?", "a": ["It's a Wonderful Life", "The Bishop's Wife", "A Guy Named Joe", "Here Comes Mr. Jordan"], "c": 3},
 {"q": "Which estate stood in for the Farnsworth mansion?", "a": ["Hearst Castle", "Greystone Mansion", "Filoli", "Biltmore"], "c": 2},
]
DISHES = [
 {"n": "Crab Louis", "course": "s",
  "line": "Lump crab on iceberg with egg, tomato, asparagus and a creamy Louis dressing, California style.",
  "note": "Crabmeat on iceberg with hard-boiled egg, tomato, asparagus and a chili sauce and mayonnaise dressing.",
  "prep": 20, "cook": 15, "ahead": "Boil the eggs and mix the dressing up to a day ahead and chill; build the plates to serve",
  "ing": [(400, "g", "cooked crabmeat, picked", "Seafood"), (4, "", "eggs", "Dairy"), (1, "", "bunch asparagus, trimmed", "Produce"), (0.5, "", "iceberg lettuce, cut in wedges", "Produce"), (2, "", "tomatoes, in wedges", "Produce"), (150, "ml", "whole-egg mayonnaise", "Pantry"), (3, "tbsp", "American-style chilli sauce or tomato sauce", "Pantry"), (2, "", "spring onions, finely sliced", "Produce"), (1, "", "lemon", "Produce")],
  "steps": [("Boil the eggs for 10 minutes, cool in iced water, peel and quarter.", 12), ("Blanch the asparagus for 2 minutes and refresh in iced water.", 4), ("Mix the mayonnaise, chilli sauce, spring onions, a squeeze of lemon, salt and pepper.", 4), ("Lay lettuce on 4 plates, pile the crab on top and set the egg, tomato and asparagus around it.", 10), ("Spoon over the dressing and serve with lemon.", 3)],
  "alt": {"veg": {"n": "Avocado Louis (vegetarian)", "note": "Avocado and hearts of palm on iceberg with hard-boiled egg, tomato, asparagus and Louis dressing.",
                  "prep": 20, "cook": 15, "ahead": "Boil the eggs and mix the dressing up to a day ahead; slice the avocado just before serving",
                  "ing": [(2, "", "ripe avocados", "Produce"), (1, "", "x 400g tin hearts of palm, drained and sliced", "Pantry"), (4, "", "eggs", "Dairy"), (1, "", "bunch asparagus, trimmed", "Produce"), (0.5, "", "iceberg lettuce, cut in wedges", "Produce"), (2, "", "tomatoes, in wedges", "Produce"), (150, "ml", "whole-egg mayonnaise", "Pantry"), (3, "tbsp", "American-style chilli sauce or tomato sauce", "Pantry"), (1, "", "lemon", "Produce")],
                  "steps": [("Boil the eggs for 10 minutes, cool, peel and quarter.", 12), ("Blanch the asparagus and refresh in iced water.", 4), ("Mix the mayonnaise, chilli sauce, lemon, salt and pepper.", 4), ("Lay lettuce on 4 plates with sliced avocado, hearts of palm, egg, tomato and asparagus, and spoon over the dressing.", 12)]}}},
 {"n": "Sesame bean curd and alfalfa salad", "course": "s",
  "line": "Fried tofu, crisp sprouts, cucumber and scallions in a sesame soy dressing, pure 1970s health food.",
  "note": "Pan-fried firm bean curd over alfalfa sprouts, cucumber and scallions with a sesame, soy and rice vinegar dressing.",
  "prep": 10, "cook": 13, "ahead": "Press the bean curd and mix the dressing up to a day ahead and chill; fry and dress to serve",
  "ing": [(450, "g", "firm tofu, pressed and cubed", "Produce"), (2, "tbsp", "cornflour", "Pantry"), (2, "tbsp", "vegetable oil", "Pantry"), (2, "", "punnets alfalfa sprouts", "Produce"), (1, "", "Lebanese cucumber, sliced", "Produce"), (3, "", "spring onions, sliced", "Produce"), (3, "tbsp", "soy sauce", "Pantry"), (1, "tbsp", "rice vinegar", "Pantry"), (2, "tsp", "sesame oil", "Pantry"), (1, "tsp", "honey", "Pantry"), (1, "tbsp", "sesame seeds, toasted", "Pantry")],
  "steps": [("Toss the tofu in cornflour and fry in the oil, turning, until golden on all sides.", 12), ("Whisk the soy, vinegar, sesame oil and honey.", 3), ("Pile the sprouts, cucumber and spring onions on a platter, top with the tofu and spoon over the dressing.", 5), ("Scatter with sesame seeds.", 3)]},
 {"n": "Broiled sirloin and baked potato", "course": "m",
  "line": "Sirloin cooked to order, sour cream and chives on the potato, green salad, for Max's new trainee.",
  "note": "Sirloin steak broiled to order, with a baked potato, sour cream and chives, and a tossed green salad.",
  "prep": 15, "cook": 70, "ahead": "Bake the potatoes up to a day ahead and reheat in a hot oven; grill the steaks to serve",
  "ing": [(4, "", "sirloin steaks (about 250g each), at room temperature", "Meat"), (4, "", "large potatoes", "Produce"), (2, "tbsp", "olive oil", "Pantry"), (150, "g", "sour cream", "Dairy"), (1, "", "bunch chives, snipped", "Produce"), (40, "g", "butter", "Dairy"), (1, "", "butter lettuce", "Produce"), (1, "tbsp", "red wine vinegar", "Pantry"), (1, "tsp", "Dijon mustard", "Pantry")],
  "steps": [("Rub the potatoes with a little oil and salt and bake at 200C until soft inside.", 60), ("Whisk the vinegar, mustard and the rest of the oil and toss with the lettuce.", 4), ("Season the steaks and cook them under a very hot grill or in a smoking pan, 3 to 4 minutes a side for medium rare.", 8), ("Rest the steaks for 5 minutes.", 5), ("Split the potatoes, add butter, sour cream and chives and serve with the steak and salad.", 4)],
  "alt": {"veg": {"n": "Broiled portobello with a baked potato (vegetarian)", "note": "Garlic and thyme portobello mushrooms broiled with butter, baked potato, sour cream and green salad.",
                  "prep": 15, "cook": 65, "ahead": "Bake the potatoes up to a day ahead and reheat in a hot oven; grill the mushrooms to serve",
                  "ing": [(8, "", "large portobello mushrooms", "Produce"), (2, "", "garlic cloves, crushed", "Produce"), (4, "", "sprigs thyme", "Produce"), (60, "g", "butter, softened", "Dairy"), (4, "", "large potatoes", "Produce"), (2, "tbsp", "olive oil", "Pantry"), (150, "g", "sour cream", "Dairy"), (1, "", "bunch chives, snipped", "Produce"), (1, "", "butter lettuce", "Produce"), (1, "tbsp", "red wine vinegar", "Pantry")],
                  "steps": [("Rub the potatoes with oil and salt and bake at 200C until soft inside.", 60), ("Mash the butter with the garlic and thyme, spread it over the mushrooms and grill until tender.", 10), ("Dress the lettuce with the vinegar and the rest of the oil.", 3), ("Split the potatoes, add sour cream and chives and serve with the mushrooms and salad.", 4)]}}},
 {"n": "Roast Cornish hens with wild rice", "course": "m",
  "line": "Cornish game hens roasted with thyme butter over wild rice and mushroom stuffing, with pan gravy.",
  "note": "Whole small chickens roasted with thyme butter on a wild rice, mushroom and celery stuffing, with pan gravy.",
  "prep": 30, "cook": 80, "ahead": "Cook the wild rice stuffing up to a day ahead and chill; roast the hens to serve",
  "ing": [(4, "", "spatchcocks (about 500g each)", "Meat"), (60, "g", "butter, softened", "Dairy"), (4, "", "sprigs thyme", "Produce"), (200, "g", "wild rice blend", "Pantry"), (750, "ml", "chicken stock", "Pantry"), (200, "g", "button mushrooms, sliced", "Produce"), (2, "", "celery stalks, diced", "Produce"), (1, "", "brown onion, diced", "Produce"), (1, "tbsp", "plain flour", "Pantry")],
  "steps": [("Simmer the wild rice in 500ml of the stock until tender, about 40 minutes, then drain.", 40), ("Soften the onion, celery and mushrooms in a little of the butter and stir through the rice.", 10), ("Mix the rest of the butter with thyme leaves and rub it over and under the skin of the birds.", 8), ("Spread the rice in a roasting dish, sit the birds on top and roast at 200C until golden and cooked through.", 45), ("Lift out the birds, stir the flour into the pan juices with the rest of the stock and bubble into gravy.", 5)],
  "alt": {"veg": {"n": "Wild rice stuffed acorn squash (vegetarian)", "note": "Roast squash halves filled with wild rice, mushrooms, celery, thyme and pecans, with gravy.",
                  "prep": 25, "cook": 75, "ahead": "Cook the wild rice filling up to a day ahead and chill; roast the squash and fill to serve",
                  "ing": [(2, "", "small butternut pumpkins, halved and seeded", "Produce"), (60, "g", "butter", "Dairy"), (4, "", "sprigs thyme", "Produce"), (200, "g", "wild rice blend", "Pantry"), (750, "ml", "vegetable stock", "Pantry"), (200, "g", "button mushrooms, sliced", "Produce"), (2, "", "celery stalks, diced", "Produce"), (1, "", "brown onion, diced", "Produce"), (50, "g", "pecans, chopped", "Pantry"), (1, "tbsp", "plain flour", "Pantry")],
                  "steps": [("Roast the pumpkin halves, cut side down, at 200C until tender.", 45), ("Meanwhile simmer the wild rice in 500ml of the stock until tender, then drain.", 40), ("Soften the onion, celery and mushrooms in half the butter with the thyme and stir through the rice with the pecans.", 10), ("Fill the pumpkins and bake until hot.", 15), ("Cook the flour in the rest of the butter and whisk in the rest of the stock for a gravy.", 5)]}}},
 {"n": "Carrot cake with cream cheese frosting", "course": "w",
  "line": "Spiced carrot, walnut and raisin cake under thick cream cheese frosting, the sweet even Max allows.",
  "note": "Moist spiced carrot cake with walnuts and raisins, covered in a tangy cream cheese and vanilla frosting.",
  "prep": 30, "cook": 105, "ahead": "Bake and frost the cake up to 2 days ahead and keep it in the fridge",
  "ing": [(300, "g", "carrots, finely grated", "Produce"), (250, "g", "self-raising flour", "Pantry"), (2, "tsp", "ground cinnamon", "Spices"), (0.5, "tsp", "ground nutmeg", "Spices"), (220, "g", "brown sugar", "Pantry"), (3, "", "eggs", "Dairy"), (200, "ml", "vegetable oil", "Pantry"), (80, "g", "walnuts, chopped", "Pantry"), (80, "g", "raisins", "Pantry"), (250, "g", "cream cheese, softened", "Dairy"), (60, "g", "butter, softened", "Dairy"), (200, "g", "icing sugar", "Pantry"), (1, "tsp", "vanilla extract", "Pantry")],
  "steps": [("Whisk the eggs, sugar and oil, then stir in the flour, spices, carrot, walnuts and raisins.", 10), ("Spread into a lined 22cm round tin and bake at 170C until a skewer comes out clean.", 50), ("Cool the cake completely.", 50), ("Beat the cream cheese, butter, icing sugar and vanilla until smooth and spread it thickly over the cake.", 8)]},
 {"n": "Pendleton protein shake", "course": "d",
  "line": "Banana, whey, wheat germ, honey and cold milk blended thick, the house recipe minus the liver.",
  "note": "Banana, plain yogurt, whey protein, wheat germ and honey blended with ice cold milk until thick.",
  "prep": 10, "cook": 0, "ahead": "Slice and freeze the bananas up to a week ahead; blend the shakes to serve",
  "ing": [(3, "", "ripe bananas, sliced and frozen", "Produce"), (750, "ml", "cold milk", "Dairy"), (200, "g", "natural yoghurt", "Dairy"), (4, "tbsp", "vanilla whey protein powder", "Pantry"), (4, "tbsp", "wheat germ", "Pantry"), (3, "tbsp", "honey", "Pantry"), (1, "", "pinch ground cinnamon", "Spices")],
  "steps": [("Put the frozen banana, milk, yoghurt, whey powder, wheat germ and honey in a blender.", 3), ("Blend on high until thick and smooth.", 2), ("Pour into 4 tall glasses and dust with cinnamon.", 3)]},
]
