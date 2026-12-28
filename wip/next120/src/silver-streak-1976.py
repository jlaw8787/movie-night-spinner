# Silver Streak (1976). Dining car layout, the Silver Streak dining car, first night out of Los Angeles bound for Chicago.
# Sources: Wikipedia (Silver_Streak_(film): plot, the AMRoad Silver Streak, Los Angeles to Chicago, Canadian Pacific's The Canadian
# standing in, Pryor as Grover Muldoon), AFI Catalog (detailed synopsis: dining car dinner with Hilly, champagne and two more bottles,
# Bob Sweet the vitamin salesman, club car, Staveley New Mexico, Kansas City, Chicago Union Station), moviepooper.com synopsis,
# eslnotes.com study guide (steward's cocktails, apple pie a la mode, toast and marmalade), tvtropes.org and allthetropes.org,
# moviemistakes.com quotes. No line was found word for word on two sources, so the card's note is unquoted, in George's voice.
FILM = {"id": "Silver Streak (1976)", "theme": "uptown",
        "T": "Dinner at full speed, Los Angeles to Chicago.",
        "D": "A book editor on the train from Los Angeles to Chicago sees a body fall past his window, and nobody on board believes him.",
        "P": "Pour the champagne as the train pulls out of Los Angeles."}
FORMAT = {"format": "diningcar", "era": "1970s", "tone": "playful"}
PALETTE = {"dark": "#1b2a3a", "accent": "#b5462b"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = []
FLAVOUR = {"venue": "Silver Streak Dining Car", "sign": "AMRoad, Los Angeles to Chicago",
           "note": {"text": "I got on this train to be bored for two days. So far it has not gone to plan.", "by": "George Caldwell", "kind": "note"},
           "winks": ["The Rembrandt letters in Schreiner's book", "George off the train, again", "Grover Muldoon in Kansas City", "The runaway into Chicago"],
           "prop": {"kind": "ticket", "title": "AMRoad Silver Streak", "lines": ["Los Angeles to Chicago", "Dining car, first night"]},
           "number": "1976",
           "words": {"Cafe Car": "Dining Car"}}
HOUSE = {"s": {"n": "Warm dinner rolls", "note": "Soft white dinner rolls served warm with cold pats of butter and the menus.", "meat": False},
         "d": {"n": "Club car highball", "note": "Rye whiskey and ginger ale over ice in a tall glass, sent back from the club car.", "alc": True}}
TRIVIA = [{"q": "What does Bob Sweet say he sells?", "a": ["Vitamins", "Insurance", "Encyclopedias", "Vacuum cleaners"], "c": 0},
          {"q": "Which real train was dressed up as the Silver Streak?", "a": ["Canadian Pacific's The Canadian", "Santa Fe's Super Chief", "The 20th Century Limited", "The California Zephyr"], "c": 0},
          {"q": "Who plays the car thief Grover Muldoon?", "a": ["Richard Pryor", "Eddie Murphy", "Bill Cosby", "Redd Foxx"], "c": 0}]
DISHES = [
 {"n": "Chilled shrimp cocktail", "course": "s",
  "line": "Cold poached shrimp on iceberg with horseradish cocktail sauce, first night out of Los Angeles.",
  "note": "Poached shrimp on iceberg lettuce with horseradish cocktail sauce and lemon wedges.",
  "prep": 20, "cook": 35, "ahead": "Poach the prawns and make the sauce up to a day ahead; keep cold and build the glasses to serve",
  "ing": [(600, "g", "raw king prawns, peeled and deveined, tails on", "Seafood"), (1, "", "lemon, half juiced, half in wedges", "Produce"), (1, "", "bay leaf", "Spices"), (125, "ml", "tomato sauce", "Pantry"), (2, "tbsp", "horseradish cream", "Pantry"), (1, "tsp", "Worcestershire sauce", "Pantry"), (4, "", "drops Tabasco", "Pantry"), (0.25, "", "iceberg lettuce, finely shredded", "Produce")],
  "steps": [("Bring a pot of salted water to the boil with the bay leaf and the squeezed lemon half.", 8), ("Drop in the prawns, take off the heat and leave until just pink, then lift into iced water.", 4), ("Drain and chill the prawns well.", 30), ("Stir the tomato sauce, horseradish, Worcestershire, Tabasco and lemon juice together.", 3), ("Pile lettuce into 4 coupe glasses, hang the prawns round the rims with the sauce in the middle and a lemon wedge.", 6)],
  "alt": {"veg": {"n": "Chilled avocado cocktail (vegetarian)", "note": "Diced avocado and hearts of palm on iceberg lettuce with horseradish cocktail sauce.", "prep": 15, "cook": 0, "ahead": "Make the sauce up to 2 days ahead; cut the avocado just before serving",
                  "ing": [(2, "", "ripe avocados, diced", "Produce"), (1, "", "x 400g tin hearts of palm, drained and sliced", "Pantry"), (1, "", "lemon, half juiced, half in wedges", "Produce"), (125, "ml", "tomato sauce", "Pantry"), (2, "tbsp", "horseradish cream", "Pantry"), (4, "", "drops Tabasco", "Pantry"), (0.25, "", "iceberg lettuce, finely shredded", "Produce")],
                  "steps": [("Stir the tomato sauce, horseradish, Tabasco and half the lemon juice together.", 3), ("Toss the avocado and hearts of palm with the rest of the lemon juice and a pinch of salt.", 5), ("Pile lettuce into 4 coupe glasses, top with the avocado mix and sauce, and add a lemon wedge.", 6)]}}},
 {"n": "Green chile corn chowder", "course": "s",
  "line": "Sweet corn, potato and roasted green chiles simmered in cream, for the run across New Mexico.",
  "note": "Creamy chowder of sweet corn, potato and roasted green chiles with scallions.",
  "prep": 20, "cook": 40, "ahead": "Make the chowder up to 2 days ahead and reheat gently without boiling",
  "ing": [(4, "", "long green chillies (Anaheim or poblano style)", "Produce"), (40, "g", "butter", "Dairy"), (1, "", "brown onion, diced", "Produce"), (2, "", "garlic cloves, crushed", "Produce"), (400, "g", "waxy potatoes, diced", "Produce"), (4, "", "corn cobs, kernels cut off", "Produce"), (1, "l", "vegetable stock", "Pantry"), (250, "ml", "thickened cream", "Dairy"), (1, "tsp", "ground cumin", "Spices"), (3, "", "spring onions, sliced", "Produce")],
  "steps": [("Char the chillies over a gas flame or under the grill until black, then cover in a bowl for 10 minutes, peel, seed and chop.", 15), ("Soften the onion and garlic in the butter.", 8), ("Add the potatoes, corn, cumin and stock and simmer until the potatoes are tender.", 25), ("Blend a third of the soup and stir it back in with the cream and chillies, and season.", 5), ("Heat through and serve topped with spring onions.", 7)]},
 {"n": "Kansas City strip steak", "course": "m",
  "line": "Seared strip steak with butter mushrooms and a baked potato with sour cream and chives.",
  "note": "Seared strip steak with butter mushrooms and a baked potato with sour cream and chives.",
  "prep": 15, "cook": 85, "ahead": "Bake the potatoes up to an hour ahead and keep warm; take the steaks out of the fridge an hour before",
  "ing": [(4, "", "thick sirloin (New York strip) steaks, about 280g each", "Meat"), (4, "", "large floury potatoes", "Produce"), (250, "g", "button mushrooms, sliced", "Produce"), (60, "g", "butter", "Dairy"), (2, "", "garlic cloves, crushed", "Produce"), (200, "g", "sour cream", "Dairy"), (1, "", "bunch chives, snipped", "Produce"), (1, "tbsp", "vegetable oil", "Pantry")],
  "steps": [("Prick the potatoes, rub with oil and salt and bake at 200°C until the skins are crisp and the middles soft.", 60), ("Fry the mushrooms in half the butter with the garlic until golden.", 8), ("Season the steaks and sear in a very hot frying pan, 3 to 4 minutes a side for medium rare, adding the rest of the butter at the end to baste.", 9), ("Rest the steaks on a warm plate.", 5), ("Split the potatoes, fill with sour cream and chives, and serve with the steaks and mushrooms.", 4)],
  "alt": {"veg": {"n": "Portobello steak with baked potato (vegetarian)", "note": "Thick portobello mushrooms seared in garlic butter with a baked potato, sour cream and chives.", "prep": 15, "cook": 75, "ahead": "Bake the potatoes up to an hour ahead and keep warm; sear the mushrooms to serve",
                  "ing": [(4, "", "large portobello mushrooms", "Produce"), (4, "", "large floury potatoes", "Produce"), (60, "g", "butter", "Dairy"), (2, "", "garlic cloves, crushed", "Produce"), (1, "tsp", "dried thyme", "Spices"), (200, "g", "sour cream", "Dairy"), (1, "", "bunch chives, snipped", "Produce"), (1, "tbsp", "vegetable oil", "Pantry")],
                  "steps": [("Bake the oiled, salted potatoes at 200°C until crisp outside and soft inside.", 60), ("Melt the butter with the garlic and thyme and brush it over the mushrooms.", 3), ("Sear the mushrooms in a hot frying pan, gill side up first, until tender and browned.", 10), ("Split the potatoes, fill with sour cream and chives, and serve with the mushrooms and pan butter.", 4)]}}},
 {"n": "Mountain trout amandine", "course": "m",
  "line": "Whole rainbow trout pan-fried in brown butter with toasted almonds, green beans and lemon.",
  "note": "Pan-fried rainbow trout with brown butter, toasted almonds, green beans and lemon.",
  "prep": 15, "cook": 25, "ahead": "Trim the beans and toast the almonds up to a day ahead; fry the trout to serve",
  "ing": [(4, "", "small whole rainbow trout, cleaned", "Seafood"), (60, "g", "plain flour", "Pantry"), (100, "g", "butter", "Dairy"), (2, "tbsp", "vegetable oil", "Pantry"), (60, "g", "flaked almonds", "Pantry"), (1, "", "lemon, juiced, plus wedges", "Produce"), (400, "g", "green beans, trimmed", "Produce"), (2, "tbsp", "chopped parsley", "Produce")],
  "steps": [("Boil the beans for 4 minutes, drain and toss with a knob of the butter.", 6), ("Pat the trout dry, season inside and out, and dust with flour.", 4), ("Fry the trout in the oil and a little butter, two at a time, 4 to 5 minutes a side until golden and cooked through, and keep warm.", 18), ("Melt the rest of the butter in the pan with the almonds until nutty brown, then add the lemon juice and parsley.", 4), ("Spoon the almond butter over the trout and serve with the beans and lemon wedges.", 3)],
  "alt": {"veg": {"n": "Eggplant amandine (vegetarian)", "note": "Thick eggplant slices fried golden with brown butter, toasted almonds, green beans and lemon.", "prep": 20, "cook": 25, "ahead": "Salt and dry the eggplant up to 2 hours ahead; fry to serve",
                  "ing": [(2, "", "medium eggplants, in 2cm slices", "Produce"), (60, "g", "plain flour", "Pantry"), (2, "", "eggs, beaten", "Dairy"), (100, "g", "butter", "Dairy"), (4, "tbsp", "vegetable oil", "Pantry"), (60, "g", "flaked almonds", "Pantry"), (1, "", "lemon, juiced, plus wedges", "Produce"), (400, "g", "green beans, trimmed", "Produce"), (2, "tbsp", "chopped parsley", "Produce")],
                  "steps": [("Salt the eggplant slices, leave 15 minutes, then pat dry.", 15), ("Boil the beans for 4 minutes and drain.", 6), ("Dip the eggplant in flour then egg and fry in the oil until golden and soft.", 15), ("Brown the butter with the almonds, add lemon juice and parsley, and spoon over the eggplant with the beans.", 6)]}}},
 {"n": "Apple pie a la mode", "course": "w",
  "line": "Deep-dish apple pie with cinnamon and brown sugar, warm under a scoop of vanilla ice cream.",
  "note": "Warm double-crust apple pie with cinnamon and a scoop of vanilla ice cream.",
  "prep": 40, "cook": 100, "ahead": "Bake the pie up to a day ahead and keep it at room temperature; warm it to serve",
  "ing": [(1, "kg", "Granny Smith apples, peeled and sliced", "Produce"), (100, "g", "brown sugar", "Pantry"), (1, "tsp", "ground cinnamon", "Spices"), (2, "tbsp", "cornflour", "Pantry"), (1, "", "lemon, juiced", "Produce"), (300, "g", "plain flour", "Pantry"), (200, "g", "cold butter, diced", "Dairy"), (100, "ml", "iced water", "Pantry"), (1, "", "egg, beaten", "Dairy"), (1, "l", "vanilla ice cream", "Frozen")],
  "steps": [("Rub the butter into the flour with a pinch of salt, bring together with the iced water, wrap and chill.", 40), ("Toss the apples with the sugar, cinnamon, cornflour and lemon juice.", 5), ("Line a deep 23cm pie dish with two thirds of the pastry, fill with the apples and cover with the rest, crimping the edge.", 15), ("Brush with egg, cut vents and bake at 200°C until golden and bubbling.", 55), ("Cool 20 minutes and serve warm in wedges with a scoop of ice cream.", 25)]},
 {"n": "Champagne cocktail", "course": "d",
  "line": "Brut champagne over a bitters-soaked sugar cube with lemon peel, two more bottles on order.",
  "note": "Brut champagne poured over a sugar cube soaked in Angostura bitters, with a lemon twist.",
  "prep": 5, "cook": 0, "ahead": "Chill the champagne and glasses for at least 3 hours; pour to serve",
  "ing": [(1, "", "bottle brut champagne or sparkling wine, chilled", "Bottle shop"), (4, "", "sugar cubes", "Pantry"), (1, "", "bottle Angostura bitters", "Pantry"), (1, "", "lemon", "Produce")],
  "steps": [("Drop a sugar cube into each chilled flute and shake 3 dashes of bitters onto it.", 2), ("Fill slowly with champagne and finish with a twist of lemon peel.", 3)],
  "alt": {"af": {"n": "Champagne cocktail (alcohol-free)", "note": "Sparkling white grape juice over a sugar cube with fresh lemon juice and a lemon twist.", "prep": 5, "cook": 0, "ahead": "Chill the sparkling juice and glasses for at least 3 hours; pour to serve",
                 "ing": [(750, "ml", "sparkling white grape juice, chilled", "Drinks"), (4, "", "sugar cubes", "Pantry"), (1, "", "lemon", "Produce")],
                 "steps": [("Drop a sugar cube into each chilled flute with a squeeze of lemon juice.", 2), ("Fill slowly with the sparkling grape juice and finish with a twist of lemon peel.", 3)]}}},
]
