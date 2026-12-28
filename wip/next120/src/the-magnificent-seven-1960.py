# The Magnificent Seven (1960). Banquet layout, read as the village's welcome supper for the seven gunmen, a Mexican farming village.
# Sources: Wikipedia (The_Magnificent_Seven: plot, the choice food Bernardo notices and shares with the children, filming at
# Cuernavaca, Durango and Tepoztlan), IMDb plot summary (the village women make the seven a meal when they arrive; closing line),
# filmsite.org magnificentseven (recruiting, the wall, Bernardo and the three boys, closing line), TV Tropes
# Heartwarming/TheMagnificentSeven1960 (the villagers eat only tortillas and a few beans; Vin and Harry serve food to the children).
# Quote checked word for word on filmsite.org and the IMDb plot summary.
FILM = {"id": "The Magnificent Seven (1960)", "theme": "western",
        "T": "Seven guns, one village, the best food it has.",
        "D": "A poor Mexican farming village hires seven American gunfighters to defend it from Calvera and his bandits.",
        "P": "Serve the mains when the village women bring the seven their first supper."}
FORMAT = {"format": "banquet", "era": "1960s", "tone": "warm"}
PALETTE = {"dark": "#3a2416", "accent": "#c8502a"}
SERIES = []
SET_YEAR = None
DRY = False
QUOTES = ["Only the farmers won. We lost. We always lose."]
FLAVOUR = {"venue": "The Village Welcome Supper", "sign": "For the seven, from the village",
           "note": {"text": "Only the farmers won. We lost. We always lose.", "by": "Chris Adams", "kind": "quote"},
           "winks": ["To Chico and Petra", "To Bernardo and the three boys", "To the Old Man in the hills", "To Harry, who came back"],
           "prop": {"kind": "card", "title": "Guests of the Village", "lines": ["Room and board", "Paid in gold eagles"]},
           "number": "7", "country": "MX", "priceEra": "1800s",
           "words": {"From the host": "From a guest"}}
HOUSE = {"s": {"n": "Toasted pepitas with chilli and lime", "note": "Pumpkin seeds toasted in a dry pan with dried chilli, salt and lime, passed along the table.", "meat": False},
         "d": {"n": "Tequila with lime and salt", "note": "Small clay cups of tequila with lime wedges and coarse salt, poured for the village's guests.", "alc": True}}
TRIVIA = [{"q": "What is the name of the bandit leader who raids the village?", "a": ["Calvera", "Sotero", "Hilario", "Chamlee"], "c": 0},
          {"q": "Which of the seven stays behind in the village with Petra?", "a": ["Chico", "Vin", "Chris", "Britt"], "c": 0},
          {"q": "Where in Mexico was the film shot?", "a": ["Cuernavaca, Durango and Tepoztlán", "Tijuana and Ensenada", "Oaxaca and Puebla", "Monterrey and Saltillo"], "c": 0}]
DISHES = [
 {"n": "Frijoles de olla with corn tortillas", "course": "s",
  "line": "Pinto beans simmered soft with onion, garlic and dried chilli, with corn tortillas hot off the comal.",
  "note": "Clay-pot pinto beans with onion, garlic and chilli, and fresh corn tortillas.",
  "prep": 30, "cook": 578, "ahead": "Soak the beans overnight and cook them up to 2 days ahead; reheat and press the tortillas to serve",
  "ing": [(400, "g", "dried pinto beans", "Pantry"), (1, "", "white onion, halved", "Produce"), (4, "", "garlic cloves", "Produce"), (1, "", "dried ancho chilli", "Spices"), (1, "tsp", "dried Mexican oregano", "Spices"), (250, "g", "masa harina", "Pantry"), (330, "ml", "warm water", "Pantry"), (1, "", "lime", "Produce")],
  "steps": [("Cover the beans with plenty of cold water and leave to soak overnight.", 480), ("Drain, cover with fresh water by 5cm, add the onion, garlic, chilli and oregano and simmer gently, topping up with water, until soft and creamy.", 90), ("Mix the masa harina, warm water and a pinch of salt into a soft dough, cover and rest.", 15), ("Press or roll small balls of dough between baking paper into thin rounds and cook in a hot dry frying pan, 1 minute a side.", 20), ("Season the beans with salt and a squeeze of lime and serve in bowls with the warm tortillas wrapped in a cloth.", 3)]},
 {"n": "Calabacitas with corn and green chilli", "course": "s",
  "line": "Young squash, sweet corn, tomato and green chilli cooked down under crumbled fresh white cheese.",
  "note": "Squash, corn, tomato and green chilli cooked with crumbled fresh cheese.",
  "prep": 15, "cook": 20, "ahead": "Cut the vegetables up to a day ahead and keep them cold; cook to serve",
  "ing": [(4, "", "zucchini, diced", "Produce"), (2, "", "corn cobs, kernels cut off", "Produce"), (2, "", "tomatoes, diced", "Produce"), (1, "", "white onion, diced", "Produce"), (2, "", "long green chillies, chopped", "Produce"), (2, "", "garlic cloves, chopped", "Produce"), (2, "tbsp", "vegetable oil", "Pantry"), (150, "g", "fresh queso fresco or mild feta, crumbled", "Dairy"), (0.5, "cup", "coriander leaves", "Produce")],
  "steps": [("Cut the zucchini, onion and tomatoes and strip the corn.", 12), ("Soften the onion, garlic and chillies in the oil.", 6), ("Add the zucchini and corn and cook until just tender and lightly browned.", 8), ("Add the tomatoes and cook until saucy, then season.", 6), ("Crumble over the cheese and coriander and serve warm.", 3)]},
 {"n": "Chicken mole poblano with red rice", "course": "m",
  "line": "Thighs in dark mole of dried chillies, chocolate and sesame, red rice, the choice food Bernardo saw.",
  "note": "Chicken simmered in dark chilli, chocolate and sesame mole, with tomato red rice.",
  "prep": 40, "cook": 100, "ahead": "Make the mole up to 3 days ahead; it gets better. Simmer the chicken in it and cook the rice to serve",
  "ing": [(1.5, "kg", "chicken thighs, bone in, skin off", "Meat"), (4, "", "dried ancho chillies, seeds out", "Spices"), (2, "", "dried guajillo chillies, seeds out", "Spices"), (2, "", "tomatoes, halved", "Produce"), (1, "", "white onion, quartered", "Produce"), (4, "", "garlic cloves", "Produce"), (50, "g", "blanched almonds", "Pantry"), (3, "tbsp", "sesame seeds, plus extra to serve", "Spices"), (30, "g", "raisins", "Pantry"), (1, "", "corn tortilla, torn", "Bakery"), (1, "", "cinnamon stick", "Spices"), (3, "", "cloves", "Spices"), (60, "g", "dark chocolate", "Pantry"), (1, "l", "chicken stock", "Pantry"), (3, "tbsp", "vegetable oil", "Pantry"), (300, "g", "long-grain rice", "Pantry"), (2, "tbsp", "tomato paste", "Pantry")],
  "steps": [("Toast the dried chillies in a dry pan for a few seconds a side, then soak them in hot water.", 15), ("Char the tomatoes, onion and garlic in the pan, then fry the almonds, sesame, raisins, tortilla and spices in a little oil until toasted.", 12), ("Blend everything with the drained chillies and 500ml of the stock until very smooth.", 6), ("Fry the paste in the rest of the oil, stirring, until it darkens, then stir in the chocolate and 250ml stock.", 12), ("Add the chicken and simmer gently, turning, until tender and the mole is thick.", 50), ("Fry the rice in a little oil until golden, stir in the tomato paste, 500ml of water and the last 250ml stock, cover and cook on low until tender.", 25), ("Serve the chicken in its mole with the rice and a scatter of sesame.", 3)],
  "alt": {"veg": {"n": "Pumpkin and black bean mole poblano with red rice (vegetarian)", "note": "Roast pumpkin and black beans in dark chilli, chocolate and sesame mole, red rice.", "prep": 40, "cook": 85, "ahead": "Make the mole up to 3 days ahead; roast the pumpkin and cook the rice to serve",
                  "ing": [(1, "kg", "butternut pumpkin, cut in chunks", "Produce"), (1, "", "x 400g tin black beans, drained", "Pantry"), (4, "", "dried ancho chillies, seeds out", "Spices"), (2, "", "dried guajillo chillies, seeds out", "Spices"), (2, "", "tomatoes, halved", "Produce"), (1, "", "white onion, quartered", "Produce"), (4, "", "garlic cloves", "Produce"), (50, "g", "blanched almonds", "Pantry"), (3, "tbsp", "sesame seeds", "Spices"), (30, "g", "raisins", "Pantry"), (1, "", "corn tortilla, torn", "Bakery"), (1, "", "cinnamon stick", "Spices"), (60, "g", "dark chocolate", "Pantry"), (1, "l", "vegetable stock", "Pantry"), (4, "tbsp", "vegetable oil", "Pantry"), (300, "g", "long-grain rice", "Pantry"), (2, "tbsp", "tomato paste", "Pantry")],
                  "steps": [("Toast and soak the chillies.", 15), ("Char the tomatoes, onion and garlic, then fry the almonds, sesame, raisins, tortilla and cinnamon until toasted.", 12), ("Blend with the chillies and 500ml stock, then fry the paste until dark and stir in the chocolate and 250ml stock.", 18), ("Roast the pumpkin with a little oil at 200°C until tender and browned.", 35), ("Cook the rice with the tomato paste, water and the last of the stock, then warm the pumpkin and beans in the mole and serve.", 30)]}}},
 {"n": "Calabaza en tacha", "course": "w",
  "line": "Pumpkin wedges candied slowly in dark sugar with cinnamon and orange peel, served with cold milk.",
  "note": "Pumpkin slow-candied in dark sugar, cinnamon and orange syrup, with cold milk to pour.",
  "prep": 15, "cook": 75, "ahead": "Candy the pumpkin up to 2 days ahead and keep it in its syrup in the fridge; serve cold or warmed",
  "ing": [(1, "kg", "Kent or Jap pumpkin, in wedges with the skin on", "Produce"), (250, "g", "piloncillo or dark brown sugar", "Pantry"), (500, "ml", "water", "Pantry"), (2, "", "cinnamon sticks", "Spices"), (1, "", "orange, peel in strips", "Produce"), (4, "", "cloves", "Spices"), (500, "ml", "cold milk", "Dairy")],
  "steps": [("Cut the pumpkin into wedges, scrape out the seeds and leave the skin on.", 12), ("Simmer the sugar, water, cinnamon, orange peel and cloves until the sugar dissolves.", 5), ("Lay the pumpkin in the syrup, cover and cook on low, basting now and then, until tender and glossy.", 60), ("Uncover and simmer until the syrup is thick and dark.", 10), ("Serve the wedges in bowls with the syrup spooned over and cold milk to pour.", 3)]},
 {"n": "Agua de jamaica", "course": "d",
  "line": "Hibiscus flowers steeped deep red and sweetened with raw sugar and lime, poured from the clay jug.",
  "note": "Chilled hibiscus flower water with raw sugar and lime.",
  "prep": 10, "cook": 70, "ahead": "Make the hibiscus water up to 3 days ahead and keep it in the fridge",
  "ing": [(40, "g", "dried hibiscus flowers", "Pantry"), (1.5, "l", "water", "Pantry"), (120, "g", "raw sugar", "Pantry"), (2, "", "limes", "Produce"), (1, "", "bag of ice", "Frozen")],
  "steps": [("Bring 500ml of the water to the boil, add the hibiscus and sugar, then take off the heat and steep.", 20), ("Strain, pressing on the flowers, and add the rest of the cold water and the juice of 1 lime.", 5), ("Chill well.", 50), ("Pour over ice with lime wedges.", 3)]},
]
