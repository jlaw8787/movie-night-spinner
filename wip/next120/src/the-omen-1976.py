# The Omen (1976). Invite layout used for Damien's fifth birthday party on the lawn of the Thorns' English country manor.
# Sources opened: Wikipedia "The Omen" (plot, cast, Pyrford Court as the Thorns' manor, Oscar for Jerry Goldsmith's score, filming dates),
# AFI Catalog (synopsis: large fifth birthday party at the English manor, Keith Jennings photographing Holly, the Rottweiler, Pyrford Court
# in Surrey, born 6 June), filmsite.org (merry-go-round at the party, Mrs. Baylock's lines), TV Tropes, moviemistakes.com quotes,
# Forever Dreaming transcript (refused to quote; used only to confirm the photographer and the ambassador lines exist).
# Quote check: "I am here to protect thee." read word for word on filmsite.org and moviemistakes.com (Mrs. Baylock to Damien).
FILM = {"id": "The Omen (1976)", "theme": "horror",
        "T": "Five candles, one black dog on the lawn.",
        "D": "An American ambassador in London begins to fear that the boy he secretly adopted at birth is the Antichrist.",
        "P": "Bring out the cake when the merry-go-round starts at Damien's party."}
FORMAT = {"format": "invite", "era": "1970s", "tone": "eerie"}
PALETTE = {"dark": "#160c0c", "accent": "#9e1b1b"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = ["I am here to protect thee."]
FLAVOUR = {"venue": "The Thorn Estate", "sign": "Damien's fifth birthday, England",
           "note": {"text": "I am here to protect thee.", "by": "Mrs. Baylock", "kind": "quote"},
           "winks": ["The black Rottweiler on the lawn", "Keith Jennings and his camera", "Father Brennan's warning", "Three sixes under the hair", "Seven daggers from Megiddo"],
           "prop": {"kind": "card", "title": "Birthday Party", "lines": ["Damien Thorn, five today", "Party games and cake"]},
           "number": "666", "currency": "£", "country": "GB",
           "words": {"after dark, for dinner and a film at": "on the lawn, for a fifth birthday party at", "Dessert": "Birthday Cake"}}
HOUSE = {"s": {"n": "Cucumber sandwiches", "note": "Thin white bread, butter and peeled cucumber, crusts off and cut into fingers.", "meat": False},
         "d": {"n": "Orange squash", "note": "Orange cordial topped up with cold water in big jugs, for the little guests.", "alc": False}}
TRIVIA = [
 {"q": "Which Academy Award did the film win?", "a": ["Best Director", "Best Original Score", "Best Cinematography", "Best Visual Effects"], "c": 1},
 {"q": "Who played Robert Thorn?", "a": ["Charlton Heston", "William Holden", "Gregory Peck", "Lee Remick"], "c": 2},
 {"q": "Which Surrey house played the Thorns' country manor?", "a": ["Pyrford Court", "Hatfield House", "Knebworth House", "Longleat"], "c": 0},
]
DISHES = [
 {"n": "Devilled eggs with cress", "course": "s",
  "line": "Hard-boiled eggs filled with mustard and mayonnaise yolks, topped with cress and paprika.",
  "note": "Halved hard-boiled eggs piped with yolks beaten with mayonnaise and English mustard, cress and paprika on top.",
  "prep": 20, "cook": 25, "ahead": "Boil and fill the eggs up to a day ahead and keep them covered in the fridge; add the cress to serve",
  "ing": [(8, "", "eggs", "Dairy"), (80, "ml", "whole-egg mayonnaise", "Pantry"), (2, "tsp", "English mustard", "Pantry"), (1, "tsp", "white wine vinegar", "Pantry"), (1, "", "punnet mustard cress", "Produce"), (0.5, "tsp", "sweet paprika", "Spices")],
  "steps": [("Lower the eggs into boiling water and cook for 10 minutes.", 12), ("Cool them in iced water, then peel and halve them.", 10), ("Mash the yolks with the mayonnaise, mustard, vinegar, salt and pepper until smooth.", 5), ("Pipe or spoon the yolk back into the whites.", 10), ("Top with snipped cress and a pinch of paprika and set out on a platter.", 4)]},
 {"n": "Sausage rolls with English mustard", "course": "s",
  "line": "Pork sausage meat with sage and onion in puff pastry, baked golden, hot English mustard on the side.",
  "note": "Pork sausage meat with sage and onion in flaky puff pastry, baked golden and served with English mustard.",
  "prep": 25, "cook": 30, "ahead": "Roll and cut the sausage rolls up to a day ahead and chill, or freeze; bake to serve",
  "ing": [(500, "g", "pork sausage meat", "Meat"), (1, "", "small brown onion, grated", "Produce"), (1, "tbsp", "dried sage", "Spices"), (40, "g", "fresh breadcrumbs", "Bakery"), (3, "", "sheets frozen puff pastry, thawed", "Frozen"), (1, "", "egg, beaten", "Dairy"), (1, "", "jar English mustard", "Pantry")],
  "steps": [("Mix the sausage meat, onion, sage, breadcrumbs, salt and pepper.", 5), ("Halve each pastry sheet, lay a log of filling along each strip, roll it up and seal the edge with egg.", 12), ("Cut into short lengths, brush with egg, snip the tops and set on lined trays.", 8), ("Bake at 200C until puffed, golden and cooked through.", 28), ("Serve warm with the mustard.", 3)],
  "alt": {"veg": {"n": "Cheese and onion rolls (vegetarian)", "note": "Sharp cheddar, onion, potato and sage in flaky puff pastry, baked golden, with English mustard.",
                  "prep": 25, "cook": 30, "ahead": "Roll the cheese and onion filling in the pastry up to a day ahead and chill; bake to serve",
                  "ing": [(250, "g", "vintage cheddar, grated", "Dairy"), (1, "", "brown onion, finely diced", "Produce"), (1, "", "potato, peeled, boiled and mashed", "Produce"), (1, "tsp", "dried sage", "Spices"), (3, "", "sheets frozen puff pastry, thawed", "Frozen"), (1, "", "egg, beaten", "Dairy"), (1, "", "jar English mustard", "Pantry")],
                  "steps": [("Mix the cheddar, onion, potato, sage and pepper.", 5), ("Halve each pastry sheet, lay a log of filling along each strip, roll it up and seal with egg.", 12), ("Cut into short lengths, brush with egg and set on lined trays.", 8), ("Bake at 200C until puffed and golden.", 25), ("Serve warm with the mustard.", 3)]}}},
 {"n": "Coronation chicken with rice salad", "course": "m",
  "line": "Cold chicken in curried mayonnaise with apricot and almonds on a herb rice salad, buffet style.",
  "note": "Poached chicken folded through a mild curried mayonnaise with apricot, on a rice salad with peas and herbs.",
  "prep": 30, "cook": 95, "ahead": "Poach the chicken and make the sauce and rice salad up to a day ahead and chill; fold together to serve",
  "ing": [(800, "g", "chicken breast fillets", "Meat"), (1, "", "brown onion, halved", "Produce"), (1, "tbsp", "vegetable oil", "Pantry"), (2, "tsp", "mild curry powder", "Spices"), (2, "tbsp", "apricot jam", "Pantry"), (200, "ml", "whole-egg mayonnaise", "Pantry"), (100, "g", "natural yoghurt", "Dairy"), (60, "g", "dried apricots, chopped", "Pantry"), (40, "g", "flaked almonds, toasted", "Pantry"), (250, "g", "long-grain rice", "Pantry"), (150, "g", "frozen peas", "Frozen"), (0.5, "", "bunch parsley, chopped", "Produce"), (1, "", "lemon", "Produce")],
  "steps": [("Poach the chicken gently with the onion in salted water until cooked, then cool in the liquid.", 25), ("Fry the curry powder in the oil for a minute, stir in the jam and cool, then mix into the mayonnaise and yoghurt.", 8), ("Boil the rice until tender, adding the peas for the last 2 minutes, then drain and cool.", 15), ("Dress the rice with lemon juice, a little oil and the parsley.", 3), ("Shred the chicken and fold it through the sauce with the apricots, then chill.", 60), ("Spoon onto the rice and scatter with the almonds.", 3)],
  "alt": {"veg": {"n": "Coronation chickpeas with rice salad (vegetarian)", "note": "Chickpeas and roast cauliflower in a mild curried mayonnaise with apricot, on a herb rice salad.",
                  "prep": 25, "cook": 90, "ahead": "Roast the cauliflower and make the sauce and rice salad up to a day ahead and chill; fold together to serve",
                  "ing": [(0.5, "", "cauliflower, in small florets", "Produce"), (2, "", "x 400g tins chickpeas, drained", "Pantry"), (2, "tbsp", "vegetable oil", "Pantry"), (2, "tsp", "mild curry powder", "Spices"), (2, "tbsp", "apricot jam", "Pantry"), (200, "ml", "whole-egg mayonnaise", "Pantry"), (100, "g", "natural yoghurt", "Dairy"), (60, "g", "dried apricots, chopped", "Pantry"), (40, "g", "flaked almonds, toasted", "Pantry"), (250, "g", "long-grain rice", "Pantry"), (150, "g", "frozen peas", "Frozen"), (0.5, "", "bunch parsley, chopped", "Produce"), (1, "", "lemon", "Produce")],
                  "steps": [("Roast the cauliflower with half the oil at 210C until golden, then cool.", 25), ("Fry the curry powder in the rest of the oil, stir in the jam and cool, then mix into the mayonnaise and yoghurt.", 8), ("Boil the rice, adding the peas for the last 2 minutes, then drain, cool and dress with lemon and parsley.", 18), ("Fold the chickpeas, cauliflower and apricots through the sauce and chill.", 60), ("Spoon onto the rice and scatter with the almonds.", 3)]}}},
 {"n": "Cold poached salmon with dill mayonnaise", "course": "m",
  "line": "Salmon poached and chilled under cucumber scales, with dill mayonnaise and buttered new potatoes.",
  "note": "Poached side of salmon served cold, dressed with thin cucumber, dill mayonnaise and minted new potatoes.",
  "prep": 30, "cook": 140, "ahead": "Poach and chill the salmon and make the dill mayonnaise up to a day ahead; dress and boil the potatoes to serve",
  "ing": [(1, "kg", "side of salmon, skin on, pin-boned", "Seafood"), (1, "", "lemon, sliced, plus 1 in wedges", "Produce"), (2, "", "bay leaves", "Spices"), (1, "", "Lebanese cucumber", "Produce"), (200, "ml", "whole-egg mayonnaise", "Pantry"), (0.5, "", "bunch dill, chopped", "Produce"), (800, "g", "small new potatoes", "Produce"), (40, "g", "butter", "Dairy"), (4, "", "sprigs mint", "Produce")],
  "steps": [("Lay the salmon in a roasting pan with the lemon slices and bay, cover with boiling salted water and foil and bake at 160C until just set.", 25), ("Cool the salmon in the liquid, then lift it out and chill.", 90), ("Stir most of the dill and a squeeze of lemon into the mayonnaise.", 3), ("Boil the potatoes with the mint until tender, drain and toss with the butter.", 20), ("Peel the skin off the salmon, lay thin cucumber slices over it like scales and serve with the potatoes, mayonnaise, dill and lemon.", 10)],
  "alt": {"veg": {"n": "Asparagus and egg salad with dill mayonnaise (vegetarian)", "note": "Asparagus and soft-boiled eggs with cucumber, dill mayonnaise and minted new potatoes, served cold.",
                  "prep": 20, "cook": 30, "ahead": "Make the dill mayonnaise and boil the eggs up to a day ahead and chill; cook the asparagus and potatoes to serve",
                  "ing": [(3, "", "bunches asparagus, trimmed", "Produce"), (6, "", "eggs", "Dairy"), (1, "", "Lebanese cucumber", "Produce"), (200, "ml", "whole-egg mayonnaise", "Pantry"), (0.5, "", "bunch dill, chopped", "Produce"), (1, "", "lemon", "Produce"), (800, "g", "small new potatoes", "Produce"), (40, "g", "butter", "Dairy"), (4, "", "sprigs mint", "Produce")],
                  "steps": [("Boil the potatoes with the mint until tender, drain and toss with the butter.", 20), ("Soft-boil the eggs for 7 minutes, cool in iced water and peel.", 10), ("Blanch the asparagus for 2 minutes and refresh in iced water.", 5), ("Stir the dill and a squeeze of lemon into the mayonnaise.", 3), ("Lay out the asparagus, halved eggs, cucumber and potatoes with the mayonnaise.", 6)]}}},
 {"n": "Victoria sponge birthday cake", "course": "w",
  "line": "Two vanilla sponges sandwiched with strawberry jam and whipped double cream, five candles on top.",
  "note": "Vanilla butter sponge layered with strawberry jam, whipped cream and fresh strawberries, dusted with sugar.",
  "prep": 30, "cook": 70, "ahead": "Bake the sponges up to a day ahead and keep them wrapped; fill with jam and cream on the day",
  "ing": [(225, "g", "butter, softened", "Dairy"), (225, "g", "caster sugar", "Pantry"), (4, "", "eggs", "Dairy"), (225, "g", "self-raising flour", "Pantry"), (2, "tbsp", "milk", "Dairy"), (1, "tsp", "vanilla extract", "Pantry"), (150, "g", "strawberry jam", "Pantry"), (300, "ml", "thickened cream", "Dairy"), (250, "g", "strawberries", "Produce"), (1, "tbsp", "icing sugar", "Pantry"), (5, "", "birthday candles", "Pantry")],
  "steps": [("Beat the butter and sugar until pale, then beat in the eggs one at a time with the vanilla.", 10), ("Fold in the flour and milk and divide between two lined 20cm tins.", 5), ("Bake at 180C until golden and springy.", 25), ("Cool the sponges completely on a rack.", 45), ("Whip the cream, spread jam over one sponge, then the cream and sliced strawberries, and sit the other on top.", 8), ("Dust with icing sugar, add the candles and bring it out lit.", 3)]},
 {"n": "Pimm's cup by the jug", "course": "d",
  "line": "Pimm's No. 1 and lemonade over ice with strawberries, cucumber, orange and mint, for the grown-ups.",
  "note": "Pimm's No. 1 topped with fizzy lemonade over ice, with strawberries, cucumber, orange and mint.",
  "prep": 10, "cook": 0, "ahead": "Slice the fruit up to 2 hours ahead and chill; build the jug just before serving",
  "ing": [(200, "ml", "Pimm's No. 1 liqueur", "Bottle shop"), (1, "l", "chilled lemonade", "Drinks"), (6, "", "strawberries, sliced", "Produce"), (0.5, "", "Lebanese cucumber, sliced", "Produce"), (1, "", "orange, sliced", "Produce"), (1, "", "bunch mint", "Produce"), (1, "", "bag of ice", "Frozen")],
  "steps": [("Fill a big jug with ice, strawberries, cucumber, orange and mint.", 5), ("Pour in the Pimm's, top with lemonade and stir gently.", 3), ("Pour into tall glasses with plenty of fruit.", 2)],
  "alt": {"af": {"n": "Garden cup by the jug (no alcohol)", "note": "Ginger beer, apple juice and fizzy lemonade over ice with strawberries, cucumber, orange and mint.",
                 "prep": 10, "cook": 0, "ahead": "Slice the fruit up to 2 hours ahead and chill; mix the garden cup just before serving",
                 "ing": [(500, "ml", "chilled ginger beer", "Drinks"), (250, "ml", "apple juice", "Drinks"), (500, "ml", "chilled lemonade", "Drinks"), (6, "", "strawberries, sliced", "Produce"), (0.5, "", "Lebanese cucumber, sliced", "Produce"), (1, "", "orange, sliced", "Produce"), (1, "", "bunch mint", "Produce"), (1, "", "bag of ice", "Frozen")],
                 "steps": [("Fill a big jug with ice, strawberries, cucumber, orange and mint.", 5), ("Pour in the ginger beer, apple juice and lemonade and stir gently.", 3), ("Pour into tall glasses with plenty of fruit.", 2)]}}},
]
