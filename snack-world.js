/* Snack Lab recipes: world snacks and chef snacks, added to the snacks in films.js.
   Loads straight after films.js so every part of the site (prep sheet, shopping list, "goes well with") sees one list.
   Same shape as window.SNACKS, plus: from (place), chef (true), fact (one checked line), tip (cook's tip), crowd / kids (filters).
   Photo rule: real photographs only, cropped, with maker and licence in credit. No photo, no card. Amounts serve 4. */
(function(){
  "use strict";
  const I=(q,u,item,aisle)=>({q,u,item,aisle}),S=(text,min)=>({text,min});
  const NEW=[
    {id:"gildas",n:"Gildas",cat:"Savoury",kind:"make",price:4,from:"San Sebastián, Spain",chef:true,veg:false,af:true,prep_min:10,cook_min:0,
      note:"Olive, anchovy and pickled chilli on a stick",
      fact:"A bar snack named after a film: Gilda (1946), with Rita Hayworth. Green, salty and a bit spicy.",
      tip:"Buy the best anchovies you can afford. There is nowhere for a bad one to hide.",
      make_ahead:"Skewer them up to 4 hours ahead and keep cold; oil them as they go out",
      ingredients:[I(24,"","pitted green olives","Deli"),I(12,"","anchovy fillets in olive oil","Deli"),I(24,"","pickled guindilla chillies","Deli"),I(12,"","cocktail picks","Pantry"),I(2,"tbsp","extra virgin olive oil","Pantry"),I(1,"","lemon","Produce")],
      steps:[S("Trim the stalks off the guindilla chillies and drain the anchovy fillets on paper towel.",3),S("On each cocktail pick thread an olive, 2 folded chillies, a folded anchovy and a second olive.",6),S("Line them up on a cold plate, pour over the olive oil and finish with a little finely grated lemon zest.",1)]},

    {id:"miso-popcorn",n:"Brown butter miso popcorn",cat:"Popcorn",kind:"make",price:4,chef:true,crowd:true,veg:true,af:true,prep_min:3,cook_min:10,
      note:"Nutty, salty and very hard to put down",
      tip:"Take the butter off the heat before the miso goes in, or the miso catches and turns bitter.",
      make_ahead:"The miso butter keeps a week in the fridge; warm it and toss through fresh popcorn",
      ingredients:[I(120,"g","popping corn","Lollies and snacks"),I(3,"tbsp","neutral oil","Pantry"),I(80,"g","unsalted butter","Dairy"),I(1.5,"tbsp","white miso paste","Pantry"),I(1,"tbsp","honey","Pantry"),I(1,"tbsp","toasted sesame seeds","Pantry")],
      steps:[S("Heat the oil in a large lidded pot over medium-high heat with 3 kernels in. When they pop, add the rest of the popping corn, lid on, and shake until the popping slows. Tip into your biggest bowl.",5),S("Melt the butter in a small pan and keep it going until it foams, smells nutty and turns amber. Take it off the heat.",4),S("Whisk in the miso paste and honey until smooth, pour over the popcorn while you toss, then finish with the sesame seeds.",2)]},

    {id:"halloumi-fries",n:"Halloumi fries with hot honey",cat:"Hot",kind:"make",price:4.5,chef:true,veg:true,af:true,prep_min:10,cook_min:10,
      note:"Crisp outside, soft and squeaky inside",
      tip:"Pat the cheese properly dry. Wet halloumi spits and goes soggy.",
      make_ahead:"Cut the halloumi and make the honey a day ahead; fry just before serving",
      ingredients:[I(450,"g","halloumi","Deli"),I(80,"g","cornflour","Pantry"),I(1,"tsp","smoked paprika","Spices"),I(400,"ml","neutral oil, for frying","Pantry"),I(90,"g","honey","Pantry"),I(1,"tsp","chilli flakes","Spices"),I(1,"tbsp","apple cider vinegar","Pantry"),I(1,"","lemon","Produce")],
      steps:[S("Warm the honey with the chilli flakes for a minute, take it off the heat and stir in the vinegar.",3),S("Cut the halloumi into chip-sized batons, pat dry, and toss in the cornflour mixed with the smoked paprika.",6),S("Heat the oil to 180C in a deep pan, no more than a third full. Fry in batches for 2 minutes until golden, then drain on paper towel. Never leave hot oil alone.",8),S("Pile up, pour over the hot honey and serve with lemon wedges.",1)]},

    {id:"karaage",n:"Izakaya fried chicken",cat:"Hot",kind:"make",price:5,from:"Japan",chef:true,veg:false,af:true,prep_min:35,cook_min:15,
      note:"Karaage: soy, ginger, garlic and a craggy crust",
      tip:"Fry it twice. The second go is short, hot and makes all the crunch.",
      make_ahead:"Marinate the chicken overnight; fry just before the film",
      ingredients:[I(800,"g","boneless chicken thighs, skin on","Meat"),I(3,"tbsp","soy sauce","Pantry"),I(2,"","garlic cloves","Produce"),I(1,"","piece ginger, thumb sized","Produce"),I(1,"tsp","white sugar","Pantry"),I(150,"g","potato starch","Pantry"),I(1,"l","neutral oil, for frying","Pantry"),I(1,"","lemon","Produce"),I(80,"g","Japanese mayonnaise","Pantry")],
      steps:[S("Cut the chicken into 4cm pieces and mix with the soy sauce, grated ginger, crushed garlic and sugar. Rest for 20 minutes in the fridge.",25),S("Lift the chicken out of the marinade and toss it in the potato starch until it looks dry and craggy.",5),S("Heat the oil to 160C in a deep pan, no more than a third full. Fry in batches for 4 minutes, then rest on a rack for 4 minutes. Never leave hot oil alone.",10),S("Take the oil to 190C and fry again for 1 minute until deep gold. Cut the biggest piece open to check it is cooked through, with no pink.",4),S("Serve with lemon wedges and the mayonnaise.",1)]},

    {id:"chips-caviar",n:"Chips and caviar",cat:"Savoury",kind:"make",price:6,chef:true,veg:false,af:true,prep_min:5,cook_min:0,
      note:"The poshest thing you can do with a packet of chips",
      tip:"Use plain salted chips and go light on the lemon. Salmon roe does the same job for a lot less.",
      make_ahead:"Season the crème fraîche ahead; open the roe at the last minute",
      ingredients:[I(200,"g","thick cut salted potato chips","Lollies and snacks"),I(200,"g","crème fraîche","Dairy"),I(50,"g","caviar or salmon roe","Seafood"),I(0.5,"","bunch chives","Produce"),I(1,"","lemon","Produce")],
      steps:[S("Stir a little grated lemon zest and half the sliced chives through the crème fraîche.",2),S("Spoon it into a wide cold bowl, sit the caviar on top and scatter with the rest of the chives.",2),S("Pile the potato chips beside it and scoop.",1)]},

    {id:"churros",n:"Churros and hot chocolate",cat:"Retro",kind:"make",price:4.5,from:"Spain",crowd:true,veg:true,af:true,prep_min:20,cook_min:15,
      note:"Crisp ridges, soft middle, thick chocolate for dunking",
      tip:"Use a star nozzle, never a round one. The ridges let the steam out, so they don't burst in the oil.",
      make_ahead:"Make the chocolate ahead and warm it gently; fry the churros to order",
      ingredients:[I(250,"g","plain flour","Pantry"),I(1,"tsp","baking powder","Pantry"),I(50,"g","butter","Dairy"),I(0.5,"tsp","fine salt","Pantry"),I(1,"l","neutral oil, for frying","Pantry"),I(80,"g","caster sugar","Pantry"),I(200,"g","dark chocolate","Lollies and snacks"),I(300,"ml","milk","Dairy")],
      steps:[S("Melt the butter in 350ml boiling water with the salt. Beat it into the flour and baking powder to a smooth, thick dough and rest for 10 minutes.",14),S("Warm the milk, take it off the heat and whisk in the chopped dark chocolate until glossy.",5),S("Heat the oil to 175C in a deep pan, no more than a third full. Pipe 12cm lengths through a star nozzle, snipping with scissors, and fry a few at a time for 4 to 5 minutes until golden. Never leave hot oil alone.",15),S("Drain on paper towel, roll in the caster sugar and serve with the hot chocolate.",2)]},

    {id:"samosas",n:"Potato and pea samosas",cat:"Hot",kind:"make",price:4,from:"India",crowd:true,veg:true,af:true,prep_min:50,cook_min:25,
      note:"Hot, crisp and made for the interval",
      fact:"A regular at cinema counters across India, usually saved for the interval.",
      tip:"Fry them slow. Hot oil blisters the pastry and leaves the inside doughy.",
      make_ahead:"Fold them a day ahead, or freeze raw and fry from frozen on a lower heat",
      ingredients:[I(300,"g","plain flour","Pantry"),I(80,"g","ghee","Dairy"),I(500,"g","potatoes","Produce"),I(120,"g","frozen peas","Frozen"),I(2,"tsp","cumin seeds","Spices"),I(2,"tsp","garam masala","Spices"),I(1,"","long green chilli","Produce"),I(1,"","piece ginger, thumb sized","Produce"),I(1.5,"tsp","fine salt","Pantry"),I(1,"l","neutral oil, for frying","Pantry"),I(150,"g","tamarind or mint chutney","Pantry")],
      steps:[S("Rub 60g of the ghee and half the salt into the flour, then add about 110ml cold water to make a firm dough. Rest it, covered, for 30 minutes.",10),S("Boil the potatoes until tender and crush them roughly.",20),S("Fry the cumin seeds in the rest of the ghee with the chopped chilli and grated ginger. Add the peas, garam masala, potatoes and the rest of the salt. Cool.",8),S("Roll the dough into 6 balls, roll each into a thin oval and cut in half. Fold each half into a cone, fill, and pinch shut with a wet finger.",20),S("Heat the oil to 150C in a deep pan, no more than a third full. Fry in batches for 8 to 10 minutes until evenly golden. Never leave hot oil alone. Serve with chutney.",25)]},

    {id:"souvlaki",n:"Pork souvlaki sticks",cat:"Hot",kind:"make",price:5,from:"Greece",crowd:true,veg:false,af:true,prep_min:20,cook_min:10,
      note:"Lemon, oregano and a hot grill",
      fact:"Greece runs open-air cinemas all summer, and skewers are part of the night at some of them.",
      tip:"Salt them just before they hit the grill, not in the marinade, so they stay juicy.",
      make_ahead:"Marinate up to 24 hours ahead",
      ingredients:[I(700,"g","pork neck or scotch fillet","Meat"),I(3,"tbsp","olive oil","Pantry"),I(2,"","lemons","Produce"),I(3,"","garlic cloves","Produce"),I(1,"tbsp","dried oregano","Spices"),I(1.5,"tsp","sea salt flakes","Pantry"),I(12,"","wooden skewers","Pantry"),I(4,"","pita breads","Bakery"),I(200,"g","tzatziki","Deli")],
      steps:[S("Soak the skewers in water. Cut the pork into 2.5cm cubes and mix with the olive oil, juice of 1 lemon, crushed garlic and oregano.",12),S("Thread the pork onto the skewers and season with the sea salt.",8),S("Grill on high for 8 to 10 minutes, turning, until charred at the edges and cooked through. Rest for 3 minutes.",10),S("Warm the pita on the grill and serve with tzatziki and lemon wedges.",2)]},

    {id:"scotch-eggs",n:"Scotch eggs",cat:"Hot",kind:"make",price:4.5,from:"UK and Nigeria",veg:false,af:true,prep_min:25,cook_min:25,
      note:"Jammy egg, pork sausage, big crunch",
      fact:"A British pub snack that also sells at the movies in Nigeria.",
      tip:"Wet your hands before you wrap the egg and the sausage goes on without a fight.",
      make_ahead:"Crumb them a day ahead and keep cold; fry on the day",
      ingredients:[I(6,"","eggs","Dairy"),I(400,"g","good pork sausages","Meat"),I(1,"tbsp","wholegrain mustard","Pantry"),I(60,"g","plain flour","Pantry"),I(120,"g","panko breadcrumbs","Pantry"),I(1,"l","neutral oil, for frying","Pantry")],
      steps:[S("Boil 4 of the eggs for 6 minutes, chill in iced water and peel.",12),S("Squeeze the sausages out of their skins and mix with the mustard. Split into 4 and flatten each one.",4),S("Dust the boiled eggs in flour and wrap in sausage, sealing every gap. Roll in flour, then the 2 beaten eggs, then the panko.",9),S("Heat the oil to 170C in a deep pan, no more than a third full. Fry 2 at a time for 7 to 8 minutes, turning, until deep gold and the sausage is cooked through. Never leave hot oil alone.",16),S("Rest for 5 minutes, then halve and salt the yolks.",5)]},

    {id:"esquites",n:"Street corn in a cup",cat:"Hot",kind:"make",price:4,from:"Mexico",kids:true,veg:true,af:true,prep_min:8,cook_min:8,
      note:"Charred corn, lime, chilli and cheese, with a spoon",
      tip:"Leave the corn alone in the pan. It needs a couple of minutes without stirring to char.",
      make_ahead:"Char the corn ahead; warm it and dress it to order",
      ingredients:[I(4,"","corn cobs","Produce"),I(40,"g","butter","Dairy"),I(80,"g","whole egg mayonnaise","Pantry"),I(80,"g","feta","Deli"),I(2,"","limes","Produce"),I(1,"tsp","chilli powder","Spices"),I(0.5,"","bunch coriander","Produce")],
      steps:[S("Cut the kernels off the corn cobs.",4),S("Melt the butter in a heavy pan over high heat and cook the corn until it blisters and chars in spots.",7),S("Take it off the heat, stir in the mayonnaise, the juice of 1 lime and half the feta.",2),S("Spoon into cups and top with the rest of the feta, the chilli powder, chopped coriander and lime wedges.",3)]},

    {id:"pao-de-queijo",n:"Brazilian cheese puffs",cat:"Hot",kind:"make",price:4,from:"Brazil",crowd:true,kids:true,veg:false,af:true,prep_min:10,cook_min:20,
      note:"Pão de queijo: chewy, cheesy and gone in minutes",
      tip:"The batter looks too wet. It is meant to.",
      make_ahead:"Freeze them raw in the tin, then bake from frozen with 5 extra minutes",
      ingredients:[I(230,"g","tapioca flour","Pantry"),I(1,"","egg","Dairy"),I(160,"ml","milk","Dairy"),I(80,"ml","neutral oil","Pantry"),I(100,"g","parmesan","Deli"),I(1,"tsp","fine salt","Pantry")],
      steps:[S("Heat the oven to 200C and oil a 24 hole mini muffin tin.",3),S("Blitz the tapioca flour, egg, milk, oil, finely grated parmesan and salt in a blender until smooth.",3),S("Fill the holes three quarters full and bake for 16 to 18 minutes until puffed and golden. Eat them hot.",18)]}
  ];
  /* where each photo came from: file name, maker and licence, filled by hand from the photo's own page */
  const PHOTO={
    "gildas": {
        "by": "Biskuit",
        "lic": "CC BY-SA 2.0",
        "url": "https://commons.wikimedia.org/wiki/File:Gildas_en_Donostia.jpg"
    },
    "halloumi-fries": {
        "by": "Andy Li",
        "lic": "CC0",
        "url": "https://commons.wikimedia.org/wiki/File:HALLOUMI_FRIES_(small)_1_-_Jonny%27s_2025-05-27.jpg"
    },
    "chips-caviar": {
        "by": "Sarah Stierch",
        "lic": "CC BY 4.0",
        "url": "https://commons.wikimedia.org/wiki/File:Caviar_and_chips_at_Valley_-_Sarah_Stierch.jpg"
    },
    "miso-popcorn": {
        "by": "Charles Chen",
        "lic": "Unsplash",
        "url": "https://unsplash.com/photos/a-bowl-of-freshly-popped-popcorn-GrSMKl1cyAE"
    },
    "karaage": {
        "by": "ibmoon Kim",
        "lic": "Unsplash",
        "url": "https://unsplash.com/photos/a-plate-of-food-on-a-table-with-a-glass-of-beer-ydH1nhQks4Q"
    },
    "samosas": {
        "by": "kabir cheema",
        "lic": "Unsplash",
        "url": "https://unsplash.com/photos/samosas-with-green-chili-and-pomegranate-8T9AVksyt7s"
    },
    "souvlaki": {
        "by": "Markus Winkler",
        "lic": "Unsplash",
        "url": "https://unsplash.com/photos/grilled-meat-skewers-with-fries-WHtVB-RiW2I"
    },
    "scotch-eggs": {
        "by": "Jon Fell",
        "lic": "Unsplash",
        "url": "https://unsplash.com/photos/cordon-bleu-in-white-bowl-mXaNs5aYb1c"
    },
    "esquites": {
        "by": "Joshua Soliz",
        "lic": "Unsplash",
        "url": "https://unsplash.com/photos/creamy-corn-dish-topped-with-cilantro-and-chili-powder-afdIRfiLXr8"
    },
    "pao-de-queijo": {
        "by": "Ricardo Bacelar",
        "lic": "Unsplash",
        "url": "https://unsplash.com/photos/brown-bread-on-brown-woven-basket-9PJoYi_eqPY"
    },
    "churros": {
        "by": "J Torres",
        "lic": "Unsplash",
        "url": "https://unsplash.com/photos/a-plate-of-churros-next-to-a-cup-of-coffee-ZO606MdzJi0"
    },
    "caramel-popcorn": {
        "by": "Robert Anasch",
        "lic": "Unsplash",
        "url": "https://unsplash.com/photos/caramel-corn-JZfPQTc7ais"
    }
};
  const add=NEW.filter(x=>PHOTO[x.id]).map(x=>Object.assign(x,{img:`assets/snacks/lab/${x.id}.webp`,credit:PHOTO[x.id]}));
  const old=window.SNACKS||[],have=new Set(old.map(x=>x.id));
  window.SNACKS=[...old,...add.filter(x=>!have.has(x.id))];

  /* filters and tips for the snacks that were already on the counter */
  const EXTRA={
    "butter-popcorn":{crowd:true,kids:true},"caramel-popcorn":{crowd:true,tip:"Have the tray lined and the popcorn warm before the caramel is ready. It sets fast."},
    "golden-syrup-popcorn":{crowd:true},"choc-tops":{kids:true},"fairy-bread":{crowd:true,kids:true},"chocolate-crackles":{crowd:true,kids:true},
    "honey-joys":{crowd:true,kids:true},"coconut-ice":{crowd:true,kids:true},"rocky-road":{crowd:true,kids:true},"cheerios":{crowd:true,kids:true},
    "nachos":{crowd:true},"spider":{kids:true},"milkshakes":{kids:true},"slushies":{kids:true},"chips-dip":{crowd:true},"cheese-twists":{crowd:true,kids:true}
  };
  window.SNACKS.forEach(x=>{if(EXTRA[x.id])Object.assign(x,EXTRA[x.id])});
  /* bigger, sharper copies of the photos that were only 240px wide (same photos, same credits), and one better popcorn photo */
  const BIG=["butter-popcorn","golden-syrup-popcorn","fairy-bread","coconut-ice","rocky-road","cheerios","dagwood-dogs","hot-chips","nachos","pretzels","spider","slushies","milkshakes","caramel-popcorn"];
  window.SNACKS.forEach(x=>{if(BIG.includes(x.id))x.img=`assets/snacks/lab/${x.id}.webp`;if(x.id==="caramel-popcorn")x.credit=PHOTO[x.id]});
  window._snackBy=null;
})();
