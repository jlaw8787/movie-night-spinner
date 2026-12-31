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
    "nachos":{crowd:true},"spider":{kids:true},"milkshakes":{kids:true},"slushies":{kids:true},"chips-dip":{crowd:true},"cheese-twists":{crowd:true,kids:true,tip:"The ones in the photo have bacon in them. For those, scatter 100g of cooked, chopped bacon over the cheese before you roll."}
  };
  window.SNACKS.forEach(x=>{if(EXTRA[x.id])Object.assign(x,EXTRA[x.id])});
  /* bigger, sharper copies of the photos that were only 240px wide (same photos, same credits), and one better popcorn photo */
  const BIG=["butter-popcorn","golden-syrup-popcorn","fairy-bread","coconut-ice","rocky-road","cheerios","dagwood-dogs","hot-chips","nachos","pretzels","spider","slushies","milkshakes","caramel-popcorn"];
  window.SNACKS.forEach(x=>{if(BIG.includes(x.id))x.img=`assets/snacks/lab/${x.id}.webp`;if(x.id==="caramel-popcorn")x.credit=PHOTO[x.id]});
  /* 31 Dec review: photos that showed the wrong food or were too small, replaced with real ones that match the recipe */
  const U=(by,slug)=>({by,lic:"Unsplash",url:"https://unsplash.com/photos/"+slug});
  const NEWPIC={"choc-tops":U("Phil Hearing","ice-cream-cone-dipped-in-chocolate-DZ29kqNt3J4"),"slushies":U("Edge2Edge Media","clear-drinking-glass-with-ice-and-red-straw-0KxfiWujzyY"),"milkshakes":U("Knight Duong","chocolate-ice-cream-on-brown-wooden-coaster-BjUq2rdl9_s"),"pretzels":U("Mariah Hewines","brown-cookies-on-black-ceramic-bowl-Ua3MJ6imXaE"),"hot-chips":U("Durenne Loris","a-pile-of-french-fries-sitting-on-top-of-a-table-VzGdnv5URPI"),"cheerios":U("charlesdeluvio","hotdogs-in-white-ceramic-bowl-AKgU49tlVLw"),"dagwood-dogs":U("Blake Guidry","selective-focus-photography-of-baked-bread-2KgCckEeF2g"),"chips-dip":U("sheri silver","a-jar-of-dip-surrounded-by-potato-chips-QrqlUxI5K2A"),"butter-popcorn":U("LexScope","a-close-up-of-a-bowl-of-popcorn-hzFiyGYBN8w")};
  /* 31 Dec: three that were only 240px wide */
  const C=(by,lic,url)=>({by,lic,url});
  NEWPIC["honey-joys"]=C("various brennemans","CC BY-SA 2.0","https://www.flickr.com/photos/58143970@N00/7643386050");
  NEWPIC["chocolate-crackles"]=C("Finbar.concaig","CC BY-SA 4.0","https://commons.wikimedia.org/wiki/File:1D0AC9AB-BBCD-482choccrckle.jpg");
  NEWPIC["cheese-twists"]=C("Pixabay","Pexels","https://www.pexels.com/photo/baked-breads-263070/");
  /* time the food sits by itself, in minutes, and how to say it. The quick filter counts it */
  const WAIT={"slushies":[600,"overnight"],"coconut-ice":[120,"2 hr chilling"],"chips-dip":[30,"30 min chilling"],"choc-tops":[60,"1 hr freezing"],"rocky-road":[120,"2 hr chilling"],"chocolate-crackles":[30,"30 min chilling"],"pretzels":[45,"45 min resting"],"samosas":[30,"30 min resting"]};
  /* 31 Dec: every method rewritten so each step says what goes on what, in which bowl or tray, and what to look for. [minutes, step] */
  const STEPS={
    "butter-popcorn":[[2,"Put the oil and 3 kernels in a big pot over medium-high heat, lid on. When all 3 pop, tip in the rest of the popping corn and put the lid back on."],[3,"Shake the pot every 20 seconds until the pops are a few seconds apart, then tip the popcorn into a big bowl."],[1,"Melt the butter, drizzle it over the popcorn while you toss, then sprinkle on the salt and toss again."]],
    "caramel-popcorn":[[6,"Heat the oven to 120C and line your biggest roasting tray with baking paper. Pop the corn in the oil in a big pot, lid on, then spread the popcorn over the lined tray."],[5,"Put the butter, brown sugar, golden syrup and salt in a medium pot and boil for 4 minutes. Take the pot off the heat and stir in the bicarbonate of soda. It will foam up, which is what you want."],[2,"Pour the hot caramel over the popcorn on the tray and fold it with a wooden spoon until the popcorn is coated. It is hotter than boiling water, so no fingers."],[35,"Bake the tray of popcorn for 30 minutes, stirring it every 10. Let it cool on the tray until it snaps, then break it into clusters."]],
    "golden-syrup-popcorn":[[5,"Pop the corn in the oil in a big pot, lid on, shaking it now and then. When the pops are a few seconds apart, tip the popcorn into a big bowl."],[2,"Melt the butter and golden syrup in a small pan until they bubble. Drizzle it over the bowl of popcorn, tossing with a big spoon, then scatter over the sea salt flakes. It is hotter than boiling water, so no fingers."]],
    "choc-tops":[[10,"Pack the vanilla ice cream down into the cones, then sit a big round scoop on top of each and press it on firmly. Stand each cone in a glass and freeze for 1 hour, until the ice cream is hard."],[5,"Melt the dark chocolate and coconut oil together in a bowl, stirring until smooth. Pour it into a mug wide enough to fit the ice cream and let it cool until it is barely warm."],[5,"Take one cone at a time from the freezer, turn it upside down and dip the ice cream right into the chocolate. Lift it out, let it drip, and turn it upright. The shell sets in about 20 seconds. Put the cones back in the freezer until the film."]],
    "fairy-bread":[[10,"Spread the soft butter over the white bread, right to the edges. Tip the hundreds and thousands onto a plate and press each slice into them, butter side down. Cut each slice into 4 triangles."]],
    "chocolate-crackles":[[3,"Put the puffed rice cereal, icing sugar, cocoa and desiccated coconut in a big bowl and mix."],[5,"Melt the copha in a small pan over low heat and let it cool for a couple of minutes. Pour it into the bowl of cereal and stir until every bit is coated and chocolatey."],[7,"Spoon the mix into the paper patty cases and put them in the fridge for 30 minutes, until they are set hard."]],
    "honey-joys":[[4,"Heat the oven to 150C and set the paper patty cases out on a tray. Melt the butter, honey and caster sugar in a small pan until frothy."],[5,"Put the cornflakes in a big bowl, pour the hot honey butter over them and stir gently until they are all coated. Spoon the cornflakes into the patty cases."],[12,"Bake for 10 minutes, until golden. Leave them on the tray to cool. They come out soft and turn crisp as they cool."]],
    "coconut-ice":[[5,"Put the sweetened condensed milk, icing sugar and desiccated coconut in a big bowl and mix to a stiff dough. Your hands do it best."],[4,"Line a slice tin with baking paper and press half the dough over the base, nice and flat."],[6,"Work the red food colouring into the other half until it is evenly pink. Press the pink layer on top of the white one. Chill the tin for 2 hours, then lift the slab out and cut it into squares."]],
    "rocky-road":[[5,"Melt the milk chocolate in a big bowl over a pan of barely simmering water, stirring until smooth. Take the bowl off the heat and let it cool for 5 minutes, so it doesn't melt the marshmallows."],[5,"Cut the marshmallows and raspberry lollies in half. Tip them into the bowl of chocolate with the peanuts and coconut and stir until everything is coated."],[5,"Line a slice tin with baking paper and press the mix into it. Chill for 2 hours, until hard, then lift it out and cut it into chunks."]],
    "cheerios":[[6,"Bring a pot of water to a gentle simmer and drop in the cocktail frankfurts. Leave them for 5 minutes, until hot right through. Don't let the water boil or the skins split."],[1,"Drain the frankfurts and pile them on a plate, with toothpicks and a bowl of tomato sauce for dunking."]],
    "dagwood-dogs":[[5,"Set aside 2 tablespoons of the self-raising flour on a plate. Whisk the rest in a bowl with the fine polenta, egg and 180ml of the milk to make a thick batter. It should coat a spoon. If it is too stiff, whisk in a bit more milk."],[5,"Pat the frankfurts dry and push a wooden skewer into the end of each one. Roll them in the flour on the plate, so the batter has something to grip."],[4,"Pour the oil into a deep pan, no more than a third full, and heat it to 180C. Never leave hot oil alone. Pour the batter into a tall glass."],[8,"Dip each frankfurt in the glass of batter, let it drip, then lower it into the oil. Fry 2 or 3 at a time for 3 minutes, turning, until golden. Drain them on paper towel and serve with the tomato sauce."]],
    "hot-chips":[[25,"Heat the oven to 220C and line two trays with baking paper. Spread the frozen chips over the trays in one layer and bake for 25 minutes, turning them once, until crisp."],[1,"Tip the hot chips into a big bowl, shake the chicken salt over them and toss."]],
    "nachos":[[10,"Heat the oven to 200C. Spread half the corn chips in an ovenproof dish and scatter over half the cheddar. Do the same again with the rest, then bake for 8 minutes, until the cheese melts."],[3,"Dice the avocado. Spoon the tomato salsa and sour cream over the hot chips and scatter the avocado on top."]],
    "pretzels":[[10,"Put the plain flour, dried yeast, brown sugar, warm water and melted butter in a big bowl and mix to a soft dough. Knead it on the bench for 5 minutes, until smooth. Cover the bowl and rest the dough for 45 minutes, until puffy."],[5,"Heat the oven to 220C and line a tray with baking paper. Roll the dough into ropes as thick as your thumb and cut them into bite-sized pieces."],[10,"Bring 2 litres of water to a simmer in a big pot and add the bicarbonate of soda slowly, as it fizzes. Drop in the dough a few pieces at a time for 30 seconds, then lift them onto the lined tray with a slotted spoon."],[15,"Scatter the sea salt flakes over the wet dough and bake for 12 minutes, until deep brown. Serve warm with the mustard for dipping."]],
    "spider":[[5,"Fill 4 tall glasses two thirds full with cold soft drink. Lower a big scoop of vanilla ice cream into each one and stand back while it fizzes up. Serve with long spoons and straws."]],
    "slushies":[[2,"Pour two thirds of the cola into ice cube trays and freeze overnight. Keep the rest in the fridge."],[3,"Put the frozen cola cubes in a blender with the cold cola and the juice of the lime. Blend until slushy, pour into glasses and serve straight away with straws."]],
    "milkshakes":[[5,"Put the milk, vanilla ice cream, chocolate topping and malted milk powder in a blender. Blend until frothy, then pour into 4 tall glasses. Do it in two goes if your blender is small."]],
    "chips-dip":[[5,"Tip the sour cream into a bowl and stir in the French onion soup mix. Put it in the fridge for 30 minutes to thicken, then serve it with the potato chips for dunking."]],
    "cheese-twists":[[5,"Heat the oven to 200C and line a tray with baking paper. Lay the thawed puff pastry sheets on the bench and spread a thin layer of yeast spread over each one."],[5,"Scatter the grated cheddar over the pastry, right to the edges. Roll each sheet up tightly into a log and cut it into 2cm rounds."],[15,"Lay the rounds flat on the tray, swirl side up, with a bit of space between them. Bake for 15 minutes, until puffed and golden."]],
    "gildas":[[3,"Trim the stalks off the guindilla chillies and drain the anchovies on paper towel."],[6,"Thread each cocktail pick in this order: an olive, 2 folded chillies, a folded anchovy, then another olive."],[1,"Line the picks up on a cold plate. Drizzle the olive oil over them and finely grate a little lemon zest on top."]],
    "miso-popcorn":[[5,"Put the oil and 3 kernels in a big pot over medium-high heat, lid on. When all 3 pop, tip in the rest of the popping corn and put the lid back on. Shake the pot until the pops are a few seconds apart, then tip the popcorn into your biggest bowl."],[4,"Melt the butter in a small pan over medium heat and keep it going until it foams, smells nutty and turns amber. Take the pan off the heat."],[2,"Whisk the miso paste and honey into the hot butter until smooth. Drizzle it over the bowl of popcorn while you toss, then scatter over the sesame seeds."]],
    "halloumi-fries":[[3,"Warm the honey and chilli flakes in a small pan for a minute. Take the pan off the heat and stir in the vinegar. This is your hot honey."],[6,"Cut the halloumi into sticks the size of a fat chip and pat them very dry. Mix the cornflour and smoked paprika on a plate and roll the halloumi in it until coated."],[8,"Pour the oil into a deep pan, no more than a third full, and heat it to 180C. Never leave hot oil alone. Fry the halloumi in batches for 2 minutes, until golden, then drain it on paper towel."],[1,"Pile the halloumi on a plate and drizzle the hot honey over it. Serve with lemon wedges to squeeze on top."]],
    "karaage":[[25,"Cut the chicken into 4cm pieces and put them in a bowl. Grate in the ginger, crush in the garlic, add the soy sauce and sugar, and mix. Put the bowl in the fridge for 20 minutes."],[5,"Tip the potato starch onto a plate. Lift the chicken out of the marinade, let it drip, and roll each piece in the starch until it looks dry and craggy."],[10,"Pour the oil into a deep pan, no more than a third full, and heat it to 160C. Never leave hot oil alone. Fry the chicken in batches for 4 minutes, then rest it on a rack for 4 minutes. It will still look pale."],[4,"Turn the oil up to 190C and fry the chicken again for 1 minute, until deep gold. Cut the biggest piece open to check there is no pink left."],[1,"Pile the chicken on a plate with lemon wedges and a bowl of the mayonnaise for dipping."]],
    "chips-caviar":[[2,"Tip the crème fraîche into a bowl. Grate in a little lemon zest, add half the sliced chives and stir."],[2,"Spoon the crème fraîche into a wide, cold bowl. Sit the caviar on top and scatter over the rest of the chives."],[1,"Pile the potato chips beside the bowl and use them to scoop."]],
    "churros":[[14,"Put the flour and baking powder in a big bowl. Stir the butter and salt into 350ml of boiling water until the butter melts, pour it over the flour and beat to a smooth, thick dough. Rest it for 10 minutes."],[5,"Warm the milk in a small pan until it steams. Take it off the heat, add the dark chocolate in small pieces and whisk until glossy. This is your dipping chocolate."],[5,"Pour the oil into a deep pan, no more than a third full, and heat it to 175C. Never leave hot oil alone. Spoon the dough into a piping bag with a star nozzle."],[10,"Pipe 12cm lengths of dough straight into the oil, snipping them off with scissors. Fry a few at a time for 4 to 5 minutes, turning, until golden."],[2,"Drain the churros on paper towel, then roll them in the caster sugar while they are hot. Serve with the hot chocolate for dunking."]],
    "samosas":[[10,"Put the flour and half the salt in a big bowl and rub in 60g of the ghee until it looks like crumbs. Mix in about 110ml of cold water, a bit at a time, to make a firm dough. Cover the bowl and rest it for 30 minutes."],[20,"Peel the potatoes and boil them until a knife slides in. Drain them and crush them roughly with a fork."],[8,"Melt the rest of the ghee in a frying pan and sizzle the cumin seeds, chopped chilli and grated ginger for a minute. Stir in the peas, garam masala, potatoes and the rest of the salt. Take the pan off the heat and let the filling cool."],[20,"Roll the dough into 6 balls, roll each ball into a thin oval and cut it in half. Wet the straight edge of each half and fold it into a cone. Spoon in the filling and pinch the top shut."],[17,"Pour the oil into a deep pan, no more than a third full, and heat it to 150C. Never leave hot oil alone. Fry the samosas a few at a time for 8 to 10 minutes, turning, until golden all over. Drain them on paper towel and serve with the chutney."]],
    "souvlaki":[[12,"Put the wooden skewers in water to soak, so they don't burn. Cut the pork into 2.5cm cubes and put them in a bowl with the olive oil, the juice of 1 lemon, the crushed garlic and the oregano. Mix until the pork is coated."],[8,"Thread the pork onto the skewers and sprinkle the sea salt over the meat."],[10,"Get a grill pan or barbecue very hot. Cook the skewers for 8 to 10 minutes, turning, until charred at the edges and cooked through. Rest them on a plate for 3 minutes."],[2,"Warm the pita bread on the grill. Serve the skewers with the pita, the tzatziki and wedges of the other lemon."]],
    "scotch-eggs":[[12,"Bring a pot of water to the boil, lower in 4 of the eggs and boil for 6 minutes. Move the eggs to a bowl of iced water, let them go cold, then peel them."],[4,"Squeeze the sausage meat out of its skins into a bowl and mix in the mustard. Split it into 4 and flatten each piece into a patty as big as your palm."],[9,"Put the flour, the last 2 eggs (beaten) and the panko in three separate bowls. Roll each boiled egg in flour, wrap a patty of sausage meat around it and pinch every gap shut. Then roll it in the flour, the beaten egg and the panko, in that order."],[16,"Pour the oil into a deep pan, no more than a third full, and heat it to 170C. Never leave hot oil alone. Fry 2 at a time for 7 to 8 minutes, turning, until deep gold and the sausage meat is cooked through."],[5,"Drain them on paper towel and rest for 5 minutes. Cut each one in half and put a pinch of salt on the yolk."]],
    "esquites":[[4,"Stand each corn cob on its end and slice down the sides to cut the kernels off."],[7,"Melt the butter in a heavy frying pan over high heat and tip in the corn. Leave it alone for a couple of minutes at a time, then stir, until it is charred in spots."],[2,"Take the pan off the heat. Stir the mayonnaise, the juice of 1 lime and half the crumbled feta through the corn."],[3,"Spoon the corn into 4 cups. Top each one with the rest of the feta, a shake of chilli powder and chopped coriander. Serve with wedges of the other lime."]],
    "pao-de-queijo":[[3,"Heat the oven to 200C and brush a 24 hole mini muffin tin with a little oil."],[3,"Finely grate the parmesan. Put it in a blender with the tapioca flour, egg, milk, oil and salt and blend until smooth. The batter should be runny."],[18,"Pour the batter into the muffin tin, filling each hole three quarters full. Bake for 16 to 18 minutes, until puffed and golden. Eat them hot."]]
  };
  window.SNACKS.forEach(x=>{const l=STEPS[x.id];if(l)x.steps=l.map(([min,text])=>({text,min}))});
  window.SNACKS.forEach(x=>{const p=NEWPIC[x.id],w=WAIT[x.id];if(p){x.img=`assets/snacks/lab/${x.id}.webp`;x.credit=p}if(w){x.wait_min=w[0];x.wait=w[1]}
    if(x.id==="cheese-twists")x.note="Puff pastry pinwheels with a lick of yeast spread. The ones pictured have bacon rolled in too";
    if(x.id==="dagwood-dogs"){x.n="Dagwood dogs";x.note="Straight from sideshow alley, dunked in tomato sauce"}
    if(x.id==="scotch-eggs"){x.from="UK";x.fact="The great British pub snack, made for eating with one hand."}
    if(x.id==="golden-syrup-popcorn")x.chef=true});
  window._snackBy=null;

  /* mixes put on a film's list in the Popcorn Lab (popcorn.html saves them as rd-lab-mixes). They have no photo, so they only show on the prep sheet and shopping list */
  function lab(){let m={};try{m=JSON.parse(localStorage.getItem("rd-lab-mixes")||"{}")||{}}catch(e){}
    window.SNACKS=window.SNACKS.filter(x=>x.kind!=="lab").concat(Object.values(m).filter(x=>x&&/^lab:/.test(x.id)&&Array.isArray(x.ingredients)&&Array.isArray(x.steps)));window._snackBy=null}
  lab();
  addEventListener("pageshow",e=>{if(e.persisted){lab();try{if(typeof renderSnacks==="function")renderSnacks()}catch(x){}}});
})();
