# Nine to Five (1980). Bar tab layout: Charlie's Bar in Los Angeles, the night Violet, Judy and Doralee drown their sorrows after work.
# Sources opened: Wikipedia (9_to_5_(film): plot, Consolidated Companies, Los Angeles setting, the rat poison mistaken for sweetener,
# the revenge fantasies, the forged memo and office changes, Brazil, Dolly Parton's film debut), TV Tropes (the women go to "Charlie's"
# for a drink; Violet and Judy order cocktails, Doralee drinks beer; the yellow sweetener box; Margaret's "Atta girl!"),
# ricksrealreel.blogspot.com review ("Charlie's Bar", then Doralee's house), clip.cafe transcript (Bob Enright's promotion, the chair,
# "I'm gonna get drunk", "Attagirl."), Yahoo "11 things Dolly Parton taught us" (Doralee's lines, drinks at the bar).
# No line is quoted on the card: Margaret's line is spelled two ways across the pages, so the flavour note is an unquoted note.
FILM = {"id": "Nine to Five (1980)", "theme": "diner",
        "T": "Three women, one boss, one very wrong box.",
        "D": "Three office workers fed up with their sexist boss mix up the sweetener and the rat poison, then run the office better without him.",
        "P": "Pour the first round when the three of them walk into Charlie's."}
FORMAT = {"format": "bartab", "era": "1980s", "tone": "playful"}
PALETTE = {"dark": "#1c1420", "accent": "#e0508f"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = []
FLAVOUR = {"venue": "Charlie's", "sign": "Charlie's Bar, Los Angeles. After five.",
           "note": {"text": "Twelve years I've trained the men they promote. Tonight somebody else can pour, and somebody else can pay.", "by": "Violet Newstead", "kind": "note"},
           "winks": ["Maria Delgado, fired for talking pay", "Roz in the ladies' room stall", "Hart's chair, still not fixed", "Bob Enright's promotion", "Mr Tinsworthy's job in Brazil"],
           "prop": {"kind": "card", "title": "Consolidated Companies", "lines": ["Flexible hours, day care", "Signed: F. Hart"]},
           "number": "12"}
HOUSE = {"s": {"n": "Salted cocktail peanuts", "note": "A bowl of warm roasted peanuts tossed with salt, refilled with every round.", "meat": False},
         "d": {"n": "Draft beer by the pitcher", "note": "Ice-cold draft lager poured by the pitcher, Doralee's order at the bar.", "alc": True}}
TRIVIA = [
 {"q": "What is the name of the company Violet, Judy and Doralee work for?", "a": ["Consolidated Companies", "United Holdings", "Hart Industries", "Tinsworthy and Co"], "c": 0},
 {"q": "Where does Mr Tinsworthy send Franklin Hart at the end?", "a": ["Alaska", "Brazil", "Japan", "Australia"], "c": 1},
 {"q": "Which star made her film debut as Doralee?", "a": ["Lily Tomlin", "Jane Fonda", "Dolly Parton", "Goldie Hawn"], "c": 2},
]
DISHES = [
 {"n": "Loaded potato skins", "course": "s",
  "line": "Crisp baked skins with cheddar, bacon, sour cream and scallions, ordered as Violet quits for the day.",
  "note": "Crisp baked potato skins filled with melted cheddar and bacon, topped with sour cream and scallions.",
  "prep": 15, "cook": 80, "ahead": "Bake and scoop the potatoes up to a day ahead and chill; crisp and fill them to serve",
  "ing": [(6, "", "medium potatoes, scrubbed", "Produce"), (2, "tbsp", "vegetable oil", "Pantry"), (6, "", "rashers streaky bacon, diced", "Meat"), (150, "g", "cheddar, grated", "Dairy"), (150, "g", "sour cream", "Dairy"), (3, "", "spring onions, sliced", "Produce")],
  "steps": [("Bake the potatoes at 200C until tender, about 50 minutes, then cool a little.", 50), ("Halve, scoop out most of the flesh, brush the skins with oil and bake cut side up until crisp.", 15), ("Fry the bacon until crisp.", 8), ("Fill the skins with cheese and bacon and bake until melted.", 8), ("Top with sour cream and spring onions.", 4)],
  "alt": {"veg": {"n": "Loaded potato skins with mushrooms (vegetarian)", "note": "Crisp baked skins filled with melted cheddar and garlic mushrooms, with sour cream and scallions.",
                  "prep": 15, "cook": 80, "ahead": "Bake and scoop the potatoes and fry the mushrooms up to a day ahead and chill; crisp and fill to serve",
                  "ing": [(6, "", "medium potatoes, scrubbed", "Produce"), (2, "tbsp", "vegetable oil", "Pantry"), (200, "g", "button mushrooms, finely chopped", "Produce"), (1, "", "garlic clove, crushed", "Produce"), (1, "tsp", "smoked paprika", "Spices"), (150, "g", "cheddar, grated", "Dairy"), (150, "g", "sour cream", "Dairy"), (3, "", "spring onions, sliced", "Produce")],
                  "steps": [("Bake the potatoes at 200C until tender, about 50 minutes.", 50), ("Halve, scoop out most of the flesh, brush with oil and bake until crisp.", 15), ("Fry the mushrooms with the garlic and paprika until dark and dry.", 8), ("Fill with cheese and mushrooms and bake until melted.", 8), ("Top with sour cream and spring onions.", 4)]}}},
 {"n": "Shrimp cocktail", "course": "s",
  "line": "Chilled poached shrimp on shredded lettuce with tomato and horseradish cocktail sauce and lemon.",
  "note": "Poached and chilled shrimp over shredded iceberg lettuce with horseradish cocktail sauce and lemon wedges.",
  "prep": 45, "cook": 5, "ahead": "Poach the prawns and make the sauce up to a day ahead and chill; plate to serve",
  "ing": [(600, "g", "raw king prawns, peeled with tails on", "Seafood"), (1, "", "lemon, plus wedges to serve", "Produce"), (125, "ml", "tomato sauce", "Pantry"), (2, "tsp", "horseradish cream", "Pantry"), (1, "tsp", "Worcestershire sauce", "Pantry"), (0.5, "", "iceberg lettuce, finely shredded", "Produce")],
  "steps": [("Poach the prawns in simmering salted water with half the lemon until pink, about 2 minutes.", 5), ("Drain and plunge into iced water, then chill.", 30), ("Mix the tomato sauce, horseradish, Worcestershire and a squeeze of lemon.", 4), ("Pile lettuce into 4 glasses, hang the prawns on the rims and spoon the sauce in the middle.", 6), ("Serve with lemon wedges.", 3)],
  "alt": {"veg": {"n": "Avocado cocktail (vegetarian)", "note": "Chilled avocado and cucumber over shredded lettuce with horseradish cocktail sauce and lemon.",
                  "prep": 15, "cook": 0, "ahead": "Make the cocktail sauce up to a day ahead and chill; cut the avocado just before serving",
                  "ing": [(3, "", "ripe avocados", "Produce"), (1, "", "Lebanese cucumber, diced", "Produce"), (1, "", "lemon, plus wedges to serve", "Produce"), (125, "ml", "tomato sauce", "Pantry"), (2, "tsp", "horseradish cream", "Pantry"), (1, "tsp", "vegetarian Worcestershire-style sauce", "Pantry"), (0.5, "", "iceberg lettuce, finely shredded", "Produce")],
                  "steps": [("Mix the tomato sauce, horseradish, the sauce and a squeeze of lemon.", 4), ("Dice the avocado, toss with the cucumber and lemon juice.", 5), ("Pile lettuce into glasses, add the avocado mix and spoon the sauce on top.", 4), ("Serve with lemon wedges.", 2)]}}},
 {"n": "Doralee's barbecue chicken", "course": "m",
  "line": "Chicken leg quarters roasted sticky in smoky barbecue sauce with corn on the cob, rodeo style.",
  "note": "Chicken leg quarters glazed in smoky tomato, molasses and cider vinegar barbecue sauce, with buttered corn on the cob.",
  "prep": 15, "cook": 60, "ahead": "Make the barbecue sauce up to 3 days ahead and chill; roast the chicken and boil the corn to serve",
  "ing": [(4, "", "chicken marylands", "Meat"), (250, "ml", "tomato sauce", "Pantry"), (3, "tbsp", "treacle", "Pantry"), (3, "tbsp", "cider vinegar", "Pantry"), (2, "tbsp", "brown sugar", "Pantry"), (2, "tsp", "smoked paprika", "Spices"), (1, "tbsp", "Worcestershire sauce", "Pantry"), (4, "", "corn cobs", "Produce"), (40, "g", "butter", "Dairy")],
  "steps": [("Simmer the tomato sauce, treacle, vinegar, sugar, paprika and Worcestershire until thick.", 10), ("Season the chicken and roast skin up at 200C for 30 minutes.", 30), ("Brush thickly with sauce and roast for 20 minutes more, brushing again halfway, until sticky and cooked through.", 20), ("Boil the corn for 8 minutes while the chicken finishes, then butter it.", 10), ("Serve the chicken with the corn and the rest of the sauce.", 3)],
  "alt": {"veg": {"n": "Doralee's barbecue cauliflower steaks (vegetarian)", "note": "Thick cauliflower steaks roasted sticky in smoky barbecue sauce, with buttered corn on the cob.",
                  "prep": 15, "cook": 45, "ahead": "Make the meat-free barbecue sauce up to 3 days ahead; roast the cauliflower and boil the corn to serve",
                  "ing": [(2, "", "cauliflowers, cut into 4 thick steaks", "Produce"), (2, "tbsp", "olive oil", "Pantry"), (250, "ml", "tomato sauce", "Pantry"), (3, "tbsp", "treacle", "Pantry"), (3, "tbsp", "cider vinegar", "Pantry"), (2, "tbsp", "brown sugar", "Pantry"), (2, "tsp", "smoked paprika", "Spices"), (1, "tbsp", "soy sauce", "Pantry"), (4, "", "corn cobs", "Produce"), (40, "g", "butter", "Dairy")],
                  "steps": [("Simmer the tomato sauce, treacle, vinegar, sugar, paprika and soy until thick.", 10), ("Brush the cauliflower with oil, season and roast at 220C for 20 minutes.", 20), ("Brush with sauce and roast 15 minutes more until tender and sticky.", 15), ("Boil and butter the corn.", 10), ("Serve with the rest of the sauce.", 3)]}}},
 {"n": "Patty melt on rye", "course": "m",
  "line": "A ground beef patty with sweet onions and melted Swiss on grilled rye, with fries and a dill pickle.",
  "note": "A ground beef patty with slow-cooked onions and Swiss cheese grilled on buttered rye bread, with fries and pickles.",
  "prep": 15, "cook": 45, "ahead": "Cook the onions up to 2 days ahead and chill; shape the patties on the day and grill to serve",
  "ing": [(600, "g", "beef mince", "Meat"), (2, "", "brown onions, thinly sliced", "Produce"), (60, "g", "butter, softened", "Dairy"), (8, "", "slices rye bread", "Bakery"), (8, "", "slices Swiss cheese", "Dairy"), (1, "kg", "frozen chips", "Frozen"), (1, "", "jar dill pickles", "Pantry")],
  "steps": [("Bake the chips at 220C until crisp, about 25 minutes.", 25), ("Cook the onions slowly in a little butter until soft and golden.", 20), ("Shape the mince into 4 thin oval patties and sear in a hot frying pan for 2 minutes a side.", 6), ("Butter the bread, layer cheese, patty, onions and cheese between slices and grill in the pan until golden and melted.", 8), ("Halve and serve with the chips and pickles.", 3)],
  "alt": {"veg": {"n": "Mushroom melt on rye (vegetarian)", "note": "Garlic mushrooms with sweet onions and melted Swiss on grilled rye, with fries and a dill pickle.",
                  "prep": 15, "cook": 45, "ahead": "Cook the onions and mushrooms up to 2 days ahead and chill; grill the sandwiches to serve",
                  "ing": [(6, "", "large field mushrooms, sliced", "Produce"), (1, "", "garlic clove, crushed", "Produce"), (2, "", "brown onions, thinly sliced", "Produce"), (60, "g", "butter, softened", "Dairy"), (8, "", "slices rye bread", "Bakery"), (8, "", "slices Swiss cheese", "Dairy"), (1, "kg", "frozen chips", "Frozen"), (1, "", "jar dill pickles", "Pantry")],
                  "steps": [("Bake the chips at 220C until crisp.", 25), ("Cook the onions slowly in butter until golden, then fry the mushrooms and garlic until browned.", 20), ("Layer cheese, mushrooms, onions and cheese in buttered rye and grill in the pan until melted.", 8), ("Halve and serve with the chips and pickles.", 3)]}}},
 {"n": "Coffee mud pie", "course": "w",
  "line": "Coffee ice cream on a chocolate cookie crust under hot fudge, sweetened from the right box.",
  "note": "Coffee ice cream packed into a chocolate cookie crust, frozen and topped with hot fudge sauce and whipped cream.",
  "prep": 265, "cook": 5, "ahead": "Make and freeze the pie up to 3 days ahead; warm the fudge sauce and whip the cream to serve",
  "ing": [(250, "g", "chocolate biscuits", "Pantry"), (80, "g", "butter, melted", "Dairy"), (2, "l", "coffee ice cream", "Frozen"), (150, "g", "dark chocolate, chopped", "Pantry"), (200, "ml", "thickened cream", "Dairy"), (2, "tbsp", "golden syrup", "Pantry")],
  "steps": [("Crush the biscuits, mix with the butter and press into a 23cm pie dish, then freeze for 15 minutes.", 20), ("Soften the ice cream for 10 minutes and spread it into the crust.", 12), ("Freeze until firm, at least 4 hours.", 240), ("Heat the chocolate, half the cream and the golden syrup, stirring, until smooth and glossy.", 5), ("Whip the rest of the cream, pour the warm fudge over wedges of pie and top with cream.", 4)]},
 {"n": "Tequila sunrise", "course": "d",
  "line": "Tequila and fresh orange juice over ice with grenadine sunk red, while Doralee sticks to beer.",
  "note": "Tequila and fresh orange juice poured over ice, with grenadine sunk to the bottom and an orange slice.",
  "prep": 10, "cook": 0, "ahead": "Squeeze and chill the orange juice up to a day ahead; build the drinks over ice to serve",
  "ing": [(180, "ml", "tequila", "Bottle shop"), (6, "", "oranges, juiced, plus slices to serve", "Produce"), (60, "ml", "grenadine syrup", "Drinks"), (1, "", "bag of ice", "Frozen")],
  "steps": [("Fill 4 tall glasses with ice.", 2), ("Pour 45ml tequila into each and top with orange juice.", 4), ("Pour 15ml grenadine slowly down the side of each glass so it sinks, then add an orange slice.", 4)],
  "alt": {"af": {"n": "Orange sunrise (alcohol-free)", "note": "Fresh orange juice and soda water over ice, with grenadine sunk to the bottom and an orange slice.",
                 "prep": 10, "cook": 0, "ahead": "Squeeze the oranges up to a day ahead and chill; top with soda and grenadine to serve",
                 "ing": [(8, "", "oranges, juiced, plus slices to serve", "Produce"), (250, "ml", "soda water", "Drinks"), (60, "ml", "grenadine syrup", "Drinks"), (1, "", "bag of ice", "Frozen")],
                 "steps": [("Fill 4 tall glasses with ice and pour in the orange juice.", 4), ("Top each with a splash of soda water.", 2), ("Pour the grenadine slowly down the side so it sinks and add an orange slice.", 4)]}}},
]
