# Every Which Way but Loose (1978). Bar tab layout, the Palomino Club honky-tonk, Lankershim Boulevard, North Hollywood.
# Sources opened: Wikipedia (Every_Which_Way_but_Loose: plot, cast, Palomino Club, Black Widows, Tank Murdock, Denver, box office),
# Wikipedia (Palomino_Club_(North_Hollywood): 6907 Lankershim Blvd, beer bar, films shot there), LA Magazine "The Palomino: an oral history"
# ("The club was well known for the steaks and the cheese bread"), AFI Catalog (synopsis, filming Apr to Jul 1978), actionzone fandom (plot),
# Wikipedia (Manis_(orangutan)), zooscope.group.shef.ac.uk (Clyde shares a drink with Philo), Screen Slate review, IMDb copy at
# pages.cs.wisc.edu (El Patio restaurant lines, one source only, so no line is quoted on the card).
FILM = {"id": "Every Which Way but Loose (1978)", "theme": "western",
        "T": "A trucker, a brawler and an orangutan walk into a bar.",
        "D": "A San Fernando Valley trucker and bare-knuckle brawler chases a country singer to Denver with his best friend and his orangutan, Clyde.",
        "P": "Pour the boilermakers when Philo first hears Lynn sing."}
FORMAT = {"format": "bartab", "era": "1970s", "tone": "gritty"}
PALETTE = {"dark": "#1d140c", "accent": "#c08a3e"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = []
FLAVOUR = {"venue": "The Palomino Club", "sign": "Lankershim Boulevard, North Hollywood",
           "note": {"text": "Two steaks, rare, and keep the beers coming. Philo's got a fight lined up and I'm the one booking it.", "by": "Orville Boggs", "kind": "note"},
           "winks": ["Clyde in the truck at the red light", "The Black Widows' bikes, resprayed and sold", "A camper gone from the trailer park", "Tank Murdock's last fight"],
           "prop": {"kind": "coaster", "title": "Fight Night", "lines": ["Philo vs. Tank Murdock", "Booked by Orville"]},
           "number": ""}
HOUSE = {"s": {"n": "Salted peanuts in the shell", "note": "Roasted salted peanuts by the bowlful, shells straight onto the floor.", "meat": False},
         "d": {"n": "Pitcher of draft beer", "note": "A cold pitcher of draft lager for the table, with frosted glasses.", "alc": True}}
TRIVIA = [
 {"q": "What kind of animal is Clyde?", "a": ["A chimpanzee", "An orangutan", "A gorilla", "A baboon"], "c": 1},
 {"q": "Which city does Philo drive to when Lynn disappears?", "a": ["Albuquerque", "Reno", "Phoenix", "Denver"], "c": 3},
 {"q": "What is the name of the motorcycle gang that keeps coming after Philo?", "a": ["The Black Widows", "The Hells Riders", "The Road Vultures", "The Desert Kings"], "c": 0},
]
RING_ING = [(2, "", "large sweet white onions", "Produce"), (150, "g", "plain flour, plus extra for dusting", "Pantry"), (2, "tbsp", "cornflour", "Pantry"), (1, "tsp", "sweet paprika", "Spices"), (1, "", "egg", "Dairy"), (1.5, "l", "vegetable oil, for deep-frying", "Pantry"), (125, "ml", "tomato sauce", "Pantry")]
DISHES = [
 {"n": "Cheese bread", "course": "s",
  "line": "Garlic French bread baked under bubbling cheddar and Jack, the house favourite alongside the steaks.",
  "note": "A split French loaf spread with garlic butter and baked under melted cheddar and Monterey Jack.",
  "prep": 10, "cook": 15, "ahead": "Spread the garlic butter on the loaf up to a day ahead and chill; add the cheese and bake to serve",
  "ing": [(1, "", "French stick", "Bakery"), (100, "g", "butter, softened", "Dairy"), (3, "", "garlic cloves, crushed", "Produce"), (2, "tbsp", "flat-leaf parsley, chopped", "Produce"), (120, "g", "tasty cheese, grated", "Dairy"), (120, "g", "Monterey Jack cheese, grated", "Dairy")],
  "steps": [("Beat the butter with the garlic, parsley and a pinch of salt.", 3), ("Split the loaf lengthways and spread the cut sides with the garlic butter.", 4), ("Pile on both cheeses and bake at 220C until bubbling and browned at the edges.", 15), ("Cut into thick fingers and serve hot.", 3)]},
 {"n": "Beer-battered onion rings", "course": "s",
  "line": "Thick sweet onion rings in crisp lager batter with ketchup, piled high for the long night at the bar.",
  "note": "Thick-cut sweet onion rings dipped in a lager batter and fried crisp, with ketchup on the side.",
  "prep": 15, "cook": 20, "ahead": "Slice the onions up to a day ahead and keep them chilled; mix the batter and fry to serve",
  "ing": RING_ING + [(330, "ml", "cold lager", "Bottle shop")],
  "steps": [("Slice the onions into 1.5cm rings, separate them and dust with flour.", 6), ("Whisk the flour, cornflour, paprika and 1 tsp salt with the egg and the cold lager to a smooth batter.", 4), ("Heat the oil in a deep pan to 180C.", 10), ("Dip the rings in the batter and fry in batches until deep golden, then drain on paper towel and salt.", 12), ("Pile high and serve hot with the tomato sauce.", 3)],
  "alt": {"af": {"n": "Soda-battered onion rings (alcohol-free)", "note": "Thick-cut sweet onion rings in an ice-cold soda water batter, fried crisp, with ketchup.",
                 "prep": 15, "cook": 20, "ahead": "Slice the onions up to a day ahead and chill; whisk the soda batter just before frying",
                 "ing": RING_ING + [(330, "ml", "ice-cold soda water", "Drinks")],
                 "steps": [("Slice the onions into 1.5cm rings, separate them and dust with flour.", 6), ("Whisk the flour, cornflour, paprika and salt with the egg and the cold soda water.", 4), ("Heat the oil in a deep pan to 180C.", 10), ("Dip the rings and fry in batches until golden, then drain and salt.", 12), ("Serve hot with the tomato sauce.", 3)]}}},
 {"n": "Honky-tonk sirloin with a loaded baked potato", "course": "m",
  "line": "Charred sirloin and a baked potato loaded with sour cream, chives and bacon, the club's famous steak.",
  "note": "Thick sirloin charred in a hot pan, with a baked potato loaded with sour cream, chives and bacon.",
  "prep": 15, "cook": 75, "ahead": "Bake the potatoes up to a day ahead and reheat in a hot oven; cook the steaks to serve",
  "ing": [(4, "", "porterhouse (sirloin) steaks, about 300g each", "Meat"), (4, "", "large floury potatoes", "Produce"), (2, "tbsp", "vegetable oil", "Pantry"), (40, "g", "butter", "Dairy"), (4, "", "rashers streaky bacon", "Deli"), (200, "g", "sour cream", "Dairy"), (1, "", "bunch chives, snipped", "Produce"), (2, "", "garlic cloves, bruised", "Produce")],
  "steps": [("Rub the potatoes with a little oil and salt and bake at 200C until the skins are crisp and the middles soft.", 60), ("Fry the bacon until crisp and crumble it.", 6), ("Season the steaks well and sear in a very hot pan with the oil for 3 to 4 minutes a side for medium rare, adding the butter and garlic at the end to baste.", 8), ("Rest the steaks for 5 minutes.", 5), ("Split the potatoes, top with sour cream, chives and bacon, and serve beside the steaks.", 4)],
  "alt": {"veg": {"n": "Honky-tonk mushroom steak with a loaded baked potato (vegetarian)", "note": "Portobellos charred in garlic butter, with a baked potato loaded with sour cream, chives and cheddar.",
                  "prep": 15, "cook": 65, "ahead": "Bake the potatoes up to a day ahead and reheat in a hot oven; sear the mushrooms to serve",
                  "ing": [(8, "", "large portobello mushrooms", "Produce"), (4, "", "large floury potatoes", "Produce"), (2, "tbsp", "vegetable oil", "Pantry"), (60, "g", "butter", "Dairy"), (2, "", "garlic cloves, crushed", "Produce"), (80, "g", "tasty cheese, grated", "Dairy"), (200, "g", "sour cream", "Dairy"), (1, "", "bunch chives, snipped", "Produce")],
                  "steps": [("Rub the potatoes with oil and salt and bake at 200C until crisp outside and soft inside.", 60), ("Sear the mushrooms in a hot pan with the oil, then add the butter and garlic and baste until tender.", 10), ("Split the potatoes and top with cheese, sour cream and chives.", 4), ("Serve two mushrooms beside each potato.", 3)]}}},
 {"n": "Black Widows chili with saltines", "course": "m",
  "line": "Ground beef and bean chili with cheddar, onion and saltines, hot enough to clear out a biker gang.",
  "note": "Ground beef and pinto bean chili slow simmered with cumin, topped with cheddar and raw onion.",
  "prep": 15, "cook": 75, "ahead": "Make the chili up to 3 days ahead and chill; it tastes better reheated",
  "ing": [(800, "g", "beef mince", "Meat"), (1, "tbsp", "vegetable oil", "Pantry"), (2, "", "brown onions, 1 diced and 1 finely chopped to serve", "Produce"), (3, "", "garlic cloves, crushed", "Produce"), (3, "tbsp", "chilli powder (mild American style)", "Spices"), (2, "tsp", "ground cumin", "Spices"), (1, "tsp", "dried oregano", "Spices"), (1, "", "x 400g tin crushed tomatoes", "Pantry"), (2, "", "x 400g tins pinto beans, drained", "Pantry"), (375, "ml", "beef stock", "Pantry"), (120, "g", "tasty cheese, grated", "Dairy"), (1, "", "packet small salted crackers", "Pantry")],
  "steps": [("Soften the diced onion and garlic in the oil in a heavy pot, then brown the mince well, breaking it up.", 15), ("Stir in the chilli powder, cumin and oregano for a minute, then add the tomatoes, beans and stock.", 3), ("Simmer gently, partly covered, stirring now and then, until thick and dark.", 60), ("Season, ladle into bowls and top with cheese and chopped onion, with crackers on the side.", 4)],
  "alt": {"veg": {"n": "Black Widows bean chili with saltines (vegetarian)", "note": "Pinto and black bean chili, slow simmered with cumin and chili, topped with cheddar and raw onion.",
                  "prep": 15, "cook": 45, "ahead": "Make the bean chili up to 3 days ahead and chill; reheat with a splash of water",
                  "ing": [(1, "tbsp", "vegetable oil", "Pantry"), (2, "", "brown onions, 1 diced and 1 finely chopped to serve", "Produce"), (3, "", "garlic cloves, crushed", "Produce"), (1, "", "red capsicum, diced", "Produce"), (3, "tbsp", "chilli powder (mild American style)", "Spices"), (2, "tsp", "ground cumin", "Spices"), (1, "tsp", "dried oregano", "Spices"), (1, "", "x 400g tin crushed tomatoes", "Pantry"), (2, "", "x 400g tins pinto beans, drained", "Pantry"), (1, "", "x 400g tin black beans, drained", "Pantry"), (375, "ml", "vegetable stock", "Pantry"), (120, "g", "tasty cheese, grated", "Dairy"), (1, "", "packet small salted crackers", "Pantry")],
                  "steps": [("Soften the diced onion, garlic and capsicum in the oil in a heavy pot.", 10), ("Stir in the chilli powder, cumin and oregano, then add the tomatoes, beans and stock.", 4), ("Simmer gently, stirring now and then, until thick.", 40), ("Season, ladle into bowls and top with cheese and chopped onion, with crackers on the side.", 4)]}}},
 {"n": "Clyde's banana cream pie", "course": "w",
  "line": "Banana, vanilla custard and whipped cream in a graham cracker crust, with a spare banana for Clyde.",
  "note": "Graham cracker crust filled with sliced banana and cooked vanilla custard, topped with whipped cream.",
  "prep": 135, "cook": 25, "ahead": "Make the crust and custard up to a day ahead and chill; add the bananas and cream within a few hours of serving",
  "ing": [(250, "g", "plain sweet biscuits (such as Granita or digestives)", "Pantry"), (110, "g", "butter, melted", "Dairy"), (500, "ml", "milk", "Dairy"), (4, "", "egg yolks", "Dairy"), (110, "g", "caster sugar", "Pantry"), (35, "g", "cornflour", "Pantry"), (2, "tsp", "vanilla extract", "Pantry"), (4, "", "ripe bananas", "Produce"), (300, "ml", "thickened cream", "Dairy"), (1, "tbsp", "icing sugar", "Pantry")],
  "steps": [("Crush the biscuits, mix with the melted butter, press into a 23cm pie dish and bake at 180C for 10 minutes, then cool.", 15), ("Whisk the yolks, caster sugar and cornflour, pour on the hot milk, then stir over medium heat until thick and bubbling. Stir in the vanilla.", 12), ("Cover the custard with baking paper and chill for 2 hours.", 120), ("Slice 3 bananas over the crust and spread the custard on top.", 5), ("Whip the cream with the icing sugar, pile it on and chill until serving.", 5)]},
 {"n": "Boilermaker", "course": "d",
  "line": "Ice-cold lager with a shot of Kentucky bourbon on the side, the round after a fight night.",
  "note": "A cold lager in a frosted glass with a shot of Kentucky bourbon on the side, to sip or drop in.",
  "prep": 5, "cook": 0, "ahead": "Chill the lager and the glasses well; pour to order",
  "ing": [(4, "", "x 375ml bottles cold lager", "Bottle shop"), (120, "ml", "Kentucky bourbon", "Bottle shop")],
  "steps": [("Pour each lager into a frosted glass.", 2), ("Pour 30ml bourbon into 4 shot glasses and set one beside each beer.", 2)],
  "alt": {"af": {"n": "Alcohol-free boilermaker", "note": "A cold alcohol-free lager with a shot of strong sweet black tea and vanilla on the side.",
                 "prep": 10, "cook": 0, "ahead": "Brew and chill the vanilla tea shot up to 2 days ahead; pour the beer to order",
                 "ing": [(4, "", "x 375ml bottles alcohol-free lager", "Drinks"), (2, "", "black tea bags", "Pantry"), (2, "tsp", "brown sugar", "Pantry"), (0.5, "tsp", "vanilla extract", "Pantry")],
                 "steps": [("Steep the tea bags in 150ml boiling water for 5 minutes, stir in the sugar and vanilla and chill.", 5), ("Pour the beers into frosted glasses and set a shot of the cold tea beside each.", 3)]}}},
]
