# Picnic at Hanging Rock (1975). Tearoom layout read as a party: the Appleyard College St Valentine's Day picnic at Hanging Rock,
# Victoria, 14 February 1900. Dry card: a girls' school outing, nobody drinks, nobody pays.
# Sources opened: Wikipedia (Picnic_at_Hanging_Rock_(film): plot, Valentine's Day 1900, Appleyard College, watches stopped at noon,
# Edith's red cloud, Martindale Hall near Mintaro, Zamfir pan flute), TV Tropes (the ants on the leftover Valentine's cake, Sara's
# Valentine with a swan, Woodend), BFI "great picnics on film" (sandwiches infested with ants), Frame Rated review (heart-shaped cake,
# ants on the leftovers), NFSA tea set page (the Fitzhuberts taking tea from English china at the Rock), TCM clip notes (driver Hussey),
# aso.gov.au clip 2 and Harvard CHS Classical Inquiries (Miranda's line, word for word on both), moviemistakes.com quotes (one source only).
FILM = {"id": "Picnic at Hanging Rock (1975)", "theme": "aussie",
        "T": "One Valentine's picnic, and three who never come home.",
        "D": "On Valentine's Day 1900, girls from a Victorian boarding school picnic at Hanging Rock, and three of them never come back.",
        "P": "Cut the heart cake when the watches stop at twelve."}
FORMAT = {"format": "tearoom", "era": "1930s-40s", "tone": "eerie"}
PALETTE = {"dark": "#1f2a24", "accent": "#a8646f"}
SERIES = []
SET_YEAR = 1900
DRY = True
QUOTES = ["Everything begins and ends at exactly the right time and place."]
FLAVOUR = {"venue": "Appleyard College Picnic", "sign": "St Valentine's Day picnic party, Hanging Rock",
           "note": {"text": "Everything begins and ends at exactly the right time and place.", "by": "Miranda", "kind": "quote"},
           "winks": ["Both watches stopped at twelve", "Sara's Valentine with a swan", "Michael and Albert by the creek", "Mlle de Poitiers and her Botticelli angel", "A red cloud over the Rock"],
           "prop": {"kind": "tag", "title": "14 February 1900", "lines": ["Appleyard College", "Driver: Mr Hussey"]},
           "number": "14", "pay": "", "priceEra": "1800s", "currency": "£sd",
           "words": {"The lights dim at closing. Do keep together.": "Back down before dark. Do keep together.",
                     "Tea party, all welcome": "A picnic at the Rock",
                     "Tea served all afternoon.": "Lunch in the shade, tea from the urn.",
                     "The Tea Party": "The Picnic",
                     "Tea and cake for every guest.": "Tea and cake for every girl."}}
HOUSE = {"s": {"n": "Scones with jam and cream", "note": "Warm plain scones split and spread with strawberry jam and thick whipped cream.", "meat": False},
         "d": {"n": "Tea in the good china", "note": "Hot black tea with milk and sugar, poured from a china pot on the picnic rug.", "alc": False}}
TRIVIA = [
 {"q": "On which day of the year is the picnic?", "a": ["New Year's Day", "Christmas Eve", "Valentine's Day", "Easter Sunday"], "c": 2},
 {"q": "At what time have the teachers' watches stopped?", "a": ["Twelve noon", "Three o'clock", "Midnight", "Half past four"], "c": 0},
 {"q": "Which South Australian mansion near Mintaro was a filming location?", "a": ["Como House", "Martindale Hall", "Werribee Mansion", "Rippon Lea"], "c": 1},
]
DISHES = [
 {"n": "Egg and cress finger sandwiches", "course": "s",
  "line": "Soft white bread with chopped egg, mayonnaise and mustard cress in fingers, kept clear of the ants.",
  "note": "Chopped hard-boiled egg with butter, mayonnaise and mustard cress in soft white bread, crusts off, cut into fingers.",
  "prep": 20, "cook": 10, "ahead": "Boil and chop the egg filling up to a day ahead and chill; make the sandwiches on the morning and wrap in a damp cloth",
  "ing": [(6, "", "eggs", "Dairy"), (3, "tbsp", "whole-egg mayonnaise", "Pantry"), (60, "g", "butter, softened", "Dairy"), (1, "", "punnet mustard cress", "Produce"), (12, "", "slices soft white sandwich bread", "Bakery")],
  "steps": [("Lower the eggs into boiling water and cook for 9 minutes, then cool them in cold water.", 10), ("Peel and finely chop the eggs and mix with the mayonnaise, salt and white pepper.", 6), ("Butter the bread thinly, spread half the slices with egg and scatter with cress.", 6), ("Top with the other slices, cut off the crusts and cut each into three fingers.", 5), ("Stack on a plate under a damp tea towel until the rug is laid.", 3)]},
 {"n": "Devilled eggs with cayenne", "course": "s",
  "line": "Hard-boiled egg halves piped with mustard yolk cream and dusted with cayenne, for a hot February.",
  "note": "Hard-boiled egg halves filled with yolk beaten with butter, mustard and cream, dusted with cayenne pepper.",
  "prep": 20, "cook": 10, "ahead": "Boil the eggs and make the yolk filling a day ahead and chill separately; fill the whites on the morning",
  "ing": [(8, "", "eggs", "Dairy"), (30, "g", "butter, softened", "Dairy"), (2, "tsp", "hot English mustard", "Pantry"), (2, "tbsp", "thickened cream", "Dairy"), (0.5, "tsp", "cayenne pepper", "Spices"), (1, "", "small bunch chives", "Produce")],
  "steps": [("Boil the eggs for 10 minutes, then cool them in cold water.", 10), ("Peel, halve lengthways and tip the yolks into a bowl.", 5), ("Beat the yolks with the butter, mustard, cream, salt and pepper until smooth.", 5), ("Pipe or spoon the filling back into the whites.", 6), ("Dust with cayenne, add a snip of chives and set out on a cold plate.", 4)]},
 {"n": "Chicken and ham picnic pie", "course": "m",
  "line": "Shortcrust packed with chicken, ham, parsley and nutmeg, baked ahead and sliced cold at the Rock.",
  "note": "A deep shortcrust pie of chicken thigh, leg ham, parsley and nutmeg, baked golden, chilled and cut in wedges.",
  "prep": 225, "cook": 75, "ahead": "Bake the pie the day before and chill it overnight in the tin; slice cold and carry it whole in a cloth",
  "ing": [(375, "g", "plain flour", "Pantry"), (190, "g", "cold butter, diced", "Dairy"), (2, "", "eggs", "Dairy"), (700, "g", "chicken thigh fillets, diced", "Meat"), (250, "g", "leg ham, diced", "Deli"), (1, "", "brown onion, finely chopped", "Produce"), (1, "", "bunch flat-leaf parsley, chopped", "Produce"), (0.5, "tsp", "ground nutmeg", "Spices"), (1, "", "lemon, zested", "Produce"), (125, "ml", "chicken stock", "Pantry"), (1, "", "jar mustard pickles", "Pantry")],
  "steps": [("Rub the butter into the flour and a pinch of salt, mix in 1 egg and 3 tbsp iced water to a dough, and chill for 30 minutes.", 40), ("Mix the chicken, ham, onion, parsley, nutmeg, zest, stock, salt and plenty of pepper.", 10), ("Roll two thirds of the pastry to line a 20cm springform tin, pack in the filling and cover with the rest, crimping the edges.", 15), ("Cut a hole in the top, brush with the other egg, beaten, and bake at 190C for 30 minutes, then 160C for 45 minutes.", 75), ("Cool in the tin, then chill until cold and firm, at least 3 hours.", 180), ("Slice in wedges and serve cold with mustard pickles.", 4)],
  "alt": {"veg": {"n": "Egg and leek picnic pie (vegetarian)", "note": "A deep shortcrust pie of leeks, potato, cheddar, parsley and whole eggs, chilled and cut in wedges.",
                  "prep": 225, "cook": 70, "ahead": "Bake the leek pie the day before and chill it overnight in the tin; slice cold to serve",
                  "ing": [(375, "g", "plain flour", "Pantry"), (190, "g", "cold butter, diced", "Dairy"), (7, "", "eggs", "Dairy"), (3, "", "leeks, sliced", "Produce"), (400, "g", "waxy potatoes, peeled and diced", "Produce"), (150, "g", "tasty cheese, grated", "Dairy"), (1, "", "bunch flat-leaf parsley, chopped", "Produce"), (0.5, "tsp", "ground nutmeg", "Spices"), (1, "", "jar mustard pickles", "Pantry")],
                  "steps": [("Rub the butter into the flour and a pinch of salt, mix in 1 egg and 3 tbsp iced water to a dough, and chill for 30 minutes.", 40), ("Soften the leeks in a knob of butter and boil the potato until just tender, then cool both.", 10), ("Line a 20cm springform tin with two thirds of the pastry, layer in the leeks, potato, cheese, parsley and nutmeg, and crack in 5 eggs.", 15), ("Cover with the rest of the pastry, brush with the last egg and bake at 190C for 30 minutes, then 160C for 40 minutes.", 70), ("Cool in the tin, then chill until firm, at least 3 hours.", 180), ("Slice in wedges and serve cold with mustard pickles.", 4)]}}},
 {"n": "Cold roast lamb with mint sauce", "course": "m",
  "line": "Rosemary roast leg of lamb sliced cold, with sharp mint sauce and buttered new potatoes on the rug.",
  "note": "Rosemary roast leg of lamb, cooled and sliced thin, with fresh mint sauce and buttered new potatoes.",
  "prep": 50, "cook": 100, "ahead": "Roast the lamb the day before and chill it whole; make the mint sauce on the morning and slice the lamb to serve",
  "ing": [(1.8, "kg", "lamb leg, bone in", "Meat"), (3, "", "garlic cloves, sliced", "Produce"), (3, "", "sprigs rosemary", "Produce"), (2, "tbsp", "olive oil", "Pantry"), (1, "", "large bunch mint", "Produce"), (2, "tbsp", "caster sugar", "Pantry"), (80, "ml", "malt vinegar", "Pantry"), (800, "g", "small new potatoes", "Produce"), (40, "g", "butter", "Dairy")],
  "steps": [("Cut small slits in the lamb, push in the garlic and rosemary, rub with oil, salt and pepper.", 8), ("Roast at 180C for about 1 hour 20 minutes for pink, then rest and cool completely.", 80), ("Chop the mint finely, dissolve the sugar in 3 tbsp boiling water, and stir both with the vinegar.", 8), ("Boil the potatoes until tender, drain and toss with the butter and a little chopped mint.", 20), ("Leave the potatoes and lamb to cool to room temperature.", 30), ("Slice the lamb thinly and lay it on a platter with the potatoes and mint sauce in a jug.", 4)],
  "alt": {"veg": {"n": "Cheese and potato pasties with mint sauce (vegetarian)", "note": "Shortcrust pasties of potato, swede, onion and cheddar, baked golden and served cold with mint sauce.",
                  "prep": 40, "cook": 45, "ahead": "Bake the pasties the day before and keep them chilled; make the mint sauce on the morning",
                  "ing": [(2, "", "sheets frozen shortcrust pastry, thawed", "Frozen"), (2, "", "potatoes, peeled and finely diced", "Produce"), (1, "", "small swede, peeled and finely diced", "Produce"), (1, "", "brown onion, finely chopped", "Produce"), (150, "g", "tasty cheese, grated", "Dairy"), (1, "", "egg", "Dairy"), (1, "", "large bunch mint", "Produce"), (2, "tbsp", "caster sugar", "Pantry"), (80, "ml", "malt vinegar", "Pantry")],
                  "steps": [("Mix the potato, swede, onion and cheese with plenty of salt and pepper.", 10), ("Cut two 18cm rounds from each pastry sheet, pile filling on one half of each, fold and crimp the edges.", 15), ("Brush with beaten egg and bake at 190C until deep golden, about 40 minutes, then cool.", 45), ("Chop the mint, dissolve the sugar in 3 tbsp boiling water and stir both with the vinegar.", 8), ("Serve the pasties cold with the mint sauce.", 4)]}}},
 {"n": "Valentine's heart sponge with pink icing", "course": "w",
  "line": "Light sponge layered with raspberry jam and whipped cream under pink icing, the ants get the rest.",
  "note": "A heart-shaped butter sponge filled with raspberry jam and whipped cream and finished with pink glace icing.",
  "prep": 75, "cook": 25, "ahead": "Bake the sponges a day ahead and keep them wrapped; fill and ice on the morning of the picnic",
  "ing": [(4, "", "eggs", "Dairy"), (220, "g", "caster sugar", "Pantry"), (150, "g", "self-raising flour", "Pantry"), (30, "g", "cornflour", "Pantry"), (60, "g", "butter, melted", "Dairy"), (125, "ml", "milk", "Dairy"), (160, "g", "raspberry jam", "Pantry"), (300, "ml", "thickened cream", "Dairy"), (250, "g", "icing sugar", "Pantry"), (1, "", "bottle pink food colouring", "Pantry")],
  "steps": [("Beat the eggs and caster sugar until pale and thick enough to hold a trail, about 8 minutes.", 10), ("Sift in the flours and fold gently, then fold in the warm butter and milk.", 5), ("Divide between a greased 20cm round tin and a 20cm square tin and bake at 180C for about 22 minutes until springy.", 25), ("Cool on a rack.", 30), ("Cut the round in half, set the square as a diamond and butt the two halves against its top sides to make a heart, then split each piece.", 10), ("Whip the cream and spread the bottom layer with jam and cream, then put the top layer on.", 8), ("Mix the icing sugar with a drop of colour and enough hot water to pour, spread over the top and let it set.", 12)]},
 {"n": "Raspberry cordial with lemon", "course": "d",
  "line": "Simmered raspberries, sugar and lemon topped up with cold water, as red as the cloud Edith saw.",
  "note": "Homemade raspberry and lemon cordial syrup, strained and topped up with cold water and ice.",
  "prep": 50, "cook": 10, "ahead": "Make and bottle the cordial up to a week ahead and keep it chilled; mix with cold water to serve",
  "ing": [(500, "g", "frozen raspberries", "Frozen"), (300, "g", "caster sugar", "Pantry"), (2, "", "lemons", "Produce"), (1, "tbsp", "white wine vinegar", "Pantry"), (1, "l", "cold water", "Pantry"), (1, "", "bag of ice", "Frozen")],
  "steps": [("Simmer the raspberries, sugar, juice of both lemons and 250ml water, stirring, until the sugar dissolves and the fruit breaks down.", 10), ("Press through a fine sieve, stir in the vinegar and leave to cool.", 45), ("Pour a little cordial into each glass and top up with cold water and ice.", 4)]},
]
