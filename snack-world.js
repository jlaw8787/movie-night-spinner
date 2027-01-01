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

  /* Candy bar expansion (2 Jan 2027): easy classics, more chef's and world snacks, and a line plus a film to watch with every recipe.
     Same shape as NEW above. Photos are real, from Unsplash, cropped only. */
  const MORE=[
    {id:"hot-dogs",n:"Cinema hot dogs",cat:"Hot",kind:"make",price:4,crowd:true,kids:true,veg:false,af:true,prep_min:5,cook_min:12,
      note:"Frankfurts, soft rolls, sticky fried onions and a zigzag of mustard",
      tip:"Never boil a frankfurt hard. A gentle simmer keeps the skin from splitting.",
      make_ahead:"Fry the onions up to a day ahead and warm them through in the pan",
      ingredients:[I(8,"","frankfurts","Deli"),I(8,"","hot dog rolls","Bakery"),I(2,"","brown onions","Produce"),I(20,"g","butter","Dairy"),I(1,"tbsp","neutral oil","Pantry"),I(4,"tbsp","American mustard","Pantry"),I(4,"tbsp","tomato sauce","Pantry")],
      steps:[S("Slice the onions thinly. Cook them in the butter and oil in a frying pan over medium-low heat, stirring now and then, for 10 minutes until soft and golden.",10),S("Bring a saucepan of water to a gentle simmer, slip in the frankfurts and heat them for 5 minutes. Keep it below a boil.",5),S("Warm the rolls in a 160C oven for 3 minutes so they go soft, not crisp.",3),S("Put a frankfurt in each roll, pile on the onions and finish with a zigzag of mustard and tomato sauce.",2)]},

    {id:"loaded-fries",n:"Loaded fries",cat:"Hot",kind:"make",price:5,crowd:true,veg:false,af:true,prep_min:12,cook_min:25,
      note:"Crisp fries and corn chips under spiced beef, melted cheese, sour cream and fresh salsa",
      tip:"Melt the cheese on before the cold toppings go on, so everything stays where you put it.",
      make_ahead:"Cook the beef and chop the salsa ahead; bake the fries and build it when the film starts",
      ingredients:[I(1,"kg","frozen chips","Frozen"),I(100,"g","corn chips","Lollies and snacks"),I(400,"g","beef mince","Meat"),I(1,"tbsp","neutral oil","Pantry"),I(2,"tsp","ground cumin","Spices"),I(2,"tsp","smoked paprika","Spices"),I(1,"tsp","chilli powder","Spices"),I(2,"tbsp","tomato paste","Pantry"),I(150,"g","cheddar, grated","Dairy"),I(2,"","tomatoes","Produce"),I(0.5,"","red onion","Produce"),I(1,"","lime","Produce"),I(0.5,"","bunch coriander","Produce"),I(1,"","avocado","Produce"),I(150,"g","sour cream","Dairy")],
      steps:[S("Bake the chips on a tray at 220C for about 25 minutes, or as the packet says, until crisp.",3),S("Meanwhile heat the oil in a frying pan over high heat and brown the mince for 6 minutes, breaking it up. Add the cumin, paprika, chilli powder, tomato paste and 125ml water and simmer for 5 minutes until thick. Season with salt.",12),S("For the salsa, dice the tomatoes and red onion, chop half the coriander and mix with half the lime juice and a pinch of salt. Mash the avocado with the rest of the lime juice.",6),S("Tip the hot chips into a baking dish, tuck in the corn chips, spoon over the beef and scatter with the cheese. Back in the oven for 3 minutes until the cheese melts.",4),S("Top with the sour cream, salsa, avocado and the rest of the coriander. Serve straight away.",3)]},

    {id:"toasties",n:"Cheese toasties in the pan",cat:"Hot",kind:"make",price:3,kids:true,veg:true,af:true,prep_min:5,cook_min:16,
      note:"Sourdough, sharp cheddar and a proper cheese pull, done in a frying pan",
      tip:"Low and slow. High heat burns the bread before the cheese has melted.",
      make_ahead:"Build the toasties ahead and keep them covered in the fridge; cook them to order",
      ingredients:[I(8,"","slices sourdough","Bakery"),I(40,"g","butter, softened","Dairy"),I(200,"g","vintage cheddar, grated","Dairy"),I(50,"g","mozzarella, grated","Dairy"),I(2,"tsp","Dijon mustard","Pantry")],
      steps:[S("Butter one side of each slice of sourdough. Turn 4 slices butter side down and spread the other side thinly with the mustard.",2),S("Mix the two cheeses and pile them on the mustard slices. Top with the other slices, butter side up.",2),S("Cook 2 at a time in a frying pan over medium-low heat for 4 minutes a side, pressing down with a spatula, until deep golden and the cheese has melted.",16),S("Rest for 1 minute so the cheese sets a little, then cut in half and serve.",1)]},

    {id:"mozzarella-sticks",n:"Mozzarella sticks",cat:"Hot",kind:"make",price:4,kids:true,veg:true,af:true,prep_min:20,cook_min:10,wait_min:30,wait:"30 min freezing",
      note:"Golden crumb, stretchy middle and a warm tomato sauce to dunk them in",
      tip:"Crumb them twice and freeze them before frying, or the cheese bursts out before the crumb is golden.",
      make_ahead:"Crumb them up to a week ahead and keep them frozen; fry straight from the freezer",
      ingredients:[I(250,"g","block mozzarella","Dairy"),I(50,"g","plain flour","Pantry"),I(2,"","eggs","Dairy"),I(120,"g","panko breadcrumbs","Pantry"),I(1,"tsp","dried oregano","Spices"),I(1,"l","neutral oil, for frying","Pantry"),I(400,"g","jar tomato pasta sauce","Pantry")],
      steps:[S("Cut the mozzarella into 12 fingers. Set out three bowls: the flour, the beaten eggs, and the panko mixed with the oregano.",4),S("Roll each finger in flour, then egg, then crumbs. Dip it in the egg and crumbs a second time so it is fully sealed.",12),S("Lay them on a tray and freeze for 30 minutes.",2),S("Warm the pasta sauce in a small pan.",3),S("Pour the oil into a deep pan, no more than a third full, and heat it to 180C. Never leave hot oil alone. Fry the sticks in batches for 1 to 2 minutes until golden, then drain on paper towel and serve with the sauce.",8)]},

    {id:"pistachio-bark",n:"Pistachio crunch bark",cat:"Chocolate",kind:"make",price:5,chef:true,crowd:true,veg:true,af:true,prep_min:15,cook_min:10,wait_min:60,wait:"1 hr chilling",
      note:"Dark chocolate with toasted kataifi and pistachio cream inside, the Dubai chocolate way",
      fact:"It takes its lead from the Dubai chocolate bar that went viral online: pistachio, tahini and crunchy kataifi pastry in chocolate.",
      tip:"Toast the kataifi until it is properly golden. Pale pastry goes soft once the chocolate is on.",
      make_ahead:"Keeps a week in an airtight container in the fridge",
      ingredients:[I(300,"g","dark chocolate","Baking"),I(100,"g","kataifi pastry","Frozen"),I(30,"g","butter","Dairy"),I(120,"g","pistachio spread","Pantry"),I(1,"tbsp","tahini","Pantry"),I(60,"g","shelled pistachios","Baking"),I(1,"pinch","sea salt flakes","Pantry")],
      steps:[S("Line a 20 x 30cm tray with baking paper. Pull the kataifi apart and snip it into short strands.",4),S("Melt the butter in a frying pan over medium heat and toast the kataifi, stirring all the time, for 6 to 8 minutes until deep golden. Tip it into a bowl and cool for 5 minutes, then stir in the pistachio spread and tahini.",10),S("Melt the chocolate in short bursts in the microwave, stirring between each. Spread half of it over the tray and chill for 10 minutes until just set.",5),S("Spread the kataifi mix over the chocolate, pour the rest of the chocolate over the top and smooth it out.",3),S("Chop the pistachios and scatter them over with the salt. Chill for 1 hour, then snap into shards.",3)]},

    {id:"arancini",n:"Arancini",cat:"Hot",kind:"make",price:5,from:"Sicily, Italy",crowd:true,veg:false,af:true,prep_min:30,cook_min:35,wait_min:60,wait:"1 hr cooling",
      note:"Crisp risotto balls with a melting mozzarella middle, on warm tomato sauce",
      fact:"The name means little oranges. In Sicily they are street food, eaten hot from a paper bag.",
      tip:"The risotto has to be completely cold before you roll it, or the balls slump and split in the oil.",
      make_ahead:"Roll and crumb them the day before and keep them in the fridge; fry before the film",
      ingredients:[I(300,"g","arborio rice","Pantry"),I(1,"l","chicken stock","Pantry"),I(1,"","small brown onion","Produce"),I(20,"g","butter","Dairy"),I(50,"g","parmesan, finely grated","Dairy"),I(100,"g","mozzarella","Dairy"),I(75,"g","plain flour","Pantry"),I(2,"","eggs","Dairy"),I(150,"g","dry breadcrumbs","Pantry"),I(1,"l","neutral oil, for frying","Pantry"),I(400,"g","jar tomato pasta sauce","Pantry")],
      steps:[S("Finely chop the onion and soften it in the butter in a wide pan over medium heat for 4 minutes. Add the rice and stir for 1 minute.",6),S("Bring the stock to a simmer in another pan. Add it to the rice a ladle at a time, stirring, letting each ladle soak in before the next, for about 18 minutes until the rice is just tender.",18),S("Stir in the parmesan, spread the risotto on a tray and leave it to cool completely, about 1 hour.",3),S("Cut the mozzarella into 16 cubes. With wet hands, wrap a golf ball of risotto around each cube and roll it smooth.",12),S("Roll each ball in flour, then beaten egg, then breadcrumbs.",8),S("Heat the oil in a deep pan, no more than a third full, to 170C. Never leave hot oil alone. Fry in batches for 4 to 5 minutes until deep golden and hot right through. Warm the sauce and serve the arancini on top.",15)]},

    {id:"falafel",n:"Falafel with tahini",cat:"Hot",kind:"make",price:4,from:"Middle East",crowd:true,veg:true,af:true,prep_min:25,cook_min:15,wait_min:720,wait:"overnight soaking",
      note:"Crisp outside, bright green inside, with a lemony tahini sauce for dunking",
      tip:"Use dried chickpeas, soaked overnight. Tinned ones are too wet and the falafel fall apart in the oil.",
      make_ahead:"Blend the mix up to a day ahead and keep it covered in the fridge; add the bicarb just before shaping",
      ingredients:[I(250,"g","dried chickpeas","Pantry"),I(1,"","small brown onion","Produce"),I(3,"","garlic cloves","Produce"),I(1,"","bunch flat-leaf parsley","Produce"),I(0.5,"","bunch coriander","Produce"),I(2,"tsp","ground cumin","Spices"),I(1,"tsp","ground coriander","Spices"),I(0.5,"tsp","bicarbonate of soda","Pantry"),I(1,"l","neutral oil, for frying","Pantry"),I(80,"g","tahini","Pantry"),I(1,"","lemon","Produce")],
      steps:[S("Cover the chickpeas with plenty of cold water and soak them overnight. Drain them well.",2),S("Blitz the chickpeas in a food processor with the onion, 2 garlic cloves, the herbs, spices and 1 tsp salt until it looks like damp, coarse crumbs. Stop before it turns to paste.",8),S("Stir in the bicarbonate of soda and rest the mix for 15 minutes. Shape it into 20 small balls.",10),S("For the sauce, whisk the tahini with the lemon juice, the last garlic clove, crushed, a pinch of salt and enough cold water to make it pour.",5),S("Heat the oil in a deep pan, no more than a third full, to 175C. Never leave hot oil alone. Fry in batches for 3 to 4 minutes until deep brown, drain on paper towel and serve with the sauce.",15)]}
  ];
  const MOREPIC={"hot-dogs":U("engin akyurt","hot-dog-with-mustard-in-a-bun-L6FM5ZPkQ7U"),"loaded-fries":U("Taine Noble","a-wooden-table-topped-with-a-bowl-of-fries-aii_jyCufzY"),"toasties":U("Ashwini Chaudhary (Monty)","grilled-cheese-sandwiches-in-frying-pan-1NaUnl-mTLM"),"mozzarella-sticks":U("Shoeib Abolhassani","several-breaded-mozzarella-sticks-with-melted-cheese-pTwN-C1w1Vc"),"pistachio-bark":U("Tamanna Rumee","dark-chocolate-bar-with-chopped-pistachios-on-white-background-aWkHB4LJ0yk"),"arancini":U("Zoshua Colah","fried-food-balls-with-tomato-sauce-are-served-M3Vax7A5Hac"),"falafel":U("Rodrigo Rodrigues","bowl-of-falafel-with-dipping-sauce-and-parsley-MlcewVImrOM")};
  {const have=new Set(window.SNACKS.map(x=>x.id));MORE.forEach(x=>{if(!have.has(x.id)&&MOREPIC[x.id])window.SNACKS.push(Object.assign(x,{img:`assets/snacks/lab/${x.id}.webp`,credit:MOREPIC[x.id]}))})}

  /* Candy bar expansion, round two (2 Jan 2027): more easy classics, Round the world back up, a chef's squid and the Aussie party table.
     Same shape as MORE. Photos are real, from Unsplash and Pexels, cropped only. */
  const MORE2=[
    {id:"satay",n:"Chicken satay",cat:"Hot",kind:"make",price:5,from:"Malaysia and Singapore",crowd:true,veg:false,af:true,prep_min:25,cook_min:15,wait_min:120,wait:"2 hrs marinating",
      note:"Turmeric chicken skewers off a hot grill with a proper peanut sauce",
      fact:"At the hawker centres of Singapore and Malaysia satay is grilled over charcoal and sold by the stick, ten at a time.",
      tip:"Thigh, not breast. It stays juicy on a hot grill and takes the char.",
      make_ahead:"Marinate the chicken and make the sauce the day before; grill when the film starts",
      ingredients:[I(800,"g","chicken thigh fillets","Meat"),I(2,"","eschalots","Produce"),I(3,"","garlic cloves","Produce"),I(1,"","stalk lemongrass","Produce"),I(2,"tsp","ground turmeric","Spices"),I(2,"tsp","ground coriander","Spices"),I(1,"tsp","ground cumin","Spices"),I(2,"tbsp","brown sugar","Pantry"),I(2,"tbsp","neutral oil","Pantry"),I(1,"tbsp","fish sauce","Pantry"),I(150,"g","crunchy peanut butter","Pantry"),I(270,"ml","can coconut milk","Pantry"),I(1,"tbsp","sweet chilli sauce","Pantry"),I(1,"","lime","Produce"),I(1,"","Lebanese cucumber","Produce"),I(20,"","bamboo skewers","Pantry")],
      steps:[S("Soak the skewers in water for 30 minutes so they do not burn.",1),S("Blitz the eschalots, garlic, the white part of the lemongrass, the spices, sugar, oil and fish sauce to a paste.",6),S("Cut the chicken into 3cm strips, toss them in the paste and marinate in the fridge for at least 2 hours.",8),S("For the sauce, warm the peanut butter, coconut milk, sweet chilli sauce and half the lime juice in a small pan, stirring, for 5 minutes until smooth and thick. Loosen with water if needed.",5),S("Thread the chicken onto the skewers. Cook on a hot barbecue or grill pan for 8 to 10 minutes, turning, until charred and cooked through.",10),S("Serve with the peanut sauce, lime wedges and cucumber cut into chunks.",2)]},

    {id:"poutine",n:"Poutine",cat:"Hot",kind:"make",price:5,from:"Quebec, Canada",crowd:true,veg:false,af:true,prep_min:5,cook_min:25,
      note:"Crisp chips, squeaky cheese curds and hot gravy poured over the lot",
      fact:"It came out of rural Quebec in the 1950s. The cheese curds should squeak when you bite them.",
      tip:"The gravy has to be properly hot so the curds go soft at the edges but keep their shape.",
      make_ahead:"Make the gravy ahead and reheat it; cook the chips just before serving",
      ingredients:[I(1,"kg","frozen thick-cut chips","Frozen"),I(250,"g","cheese curds or torn fresh mozzarella","Dairy"),I(40,"g","butter","Dairy"),I(3,"tbsp","plain flour","Pantry"),I(500,"ml","beef stock","Pantry"),I(1,"tbsp","Worcestershire sauce","Pantry"),I(1,"tsp","cornflour","Pantry"),I(1,"","garlic clove","Produce")],
      steps:[S("Bake the chips at 220C for about 25 minutes, or as the packet says, until very crisp.",3),S("Melt the butter in a saucepan over medium heat, add the crushed garlic and flour and stir for 2 to 3 minutes until nutty brown.",4),S("Whisk in the stock a little at a time, then the Worcestershire. Simmer for 8 minutes. If it needs thickening, stir the cornflour into a splash of cold water and whisk it in. Season with pepper.",10),S("Pile the hot chips into bowls, scatter over the curds and pour the hot gravy over the top. Eat straight away.",3)]},

    {id:"korean-corn-dogs",n:"Korean corn dogs",cat:"Hot",kind:"make",price:5,from:"South Korea",crowd:true,kids:true,veg:false,af:true,prep_min:25,cook_min:15,wait_min:60,wait:"1 hr rising",
      note:"Sausage and mozzarella on a stick in a crunchy, sugar-rolled coat with sauce zigzags",
      fact:"Street carts in Seoul roll them in sugar first, then squeeze on tomato sauce and mustard. Sweet and salty is the point.",
      tip:"Keep the batter thick and sticky. If it runs off the stick, add flour a spoonful at a time.",
      make_ahead:"Skewer the sausages and cheese ahead; make the batter an hour before frying",
      ingredients:[I(4,"","frankfurts","Deli"),I(150,"g","block mozzarella","Dairy"),I(8,"","wooden chopsticks or thick skewers","Pantry"),I(250,"g","plain flour","Pantry"),I(7,"g","sachet dried yeast","Baking"),I(2,"tbsp","caster sugar","Pantry"),I(1,"","egg","Dairy"),I(180,"ml","warm milk","Dairy"),I(120,"g","panko breadcrumbs","Pantry"),I(1,"l","neutral oil, for frying","Pantry"),I(3,"tbsp","tomato sauce","Pantry"),I(2,"tbsp","American mustard","Pantry")],
      steps:[S("Mix the flour, yeast, 1 tbsp of the sugar and a pinch of salt. Add the egg and warm milk and beat to a thick, sticky batter. Cover and leave somewhere warm for 1 hour until bubbly.",6),S("Cut the frankfurts in half and the mozzarella into fingers the same size. Push half a frankfurt then a cheese finger onto each stick.",6),S("Pour the batter into a tall glass. Dip each stick and twist it to coat, then roll it in the panko, pressing it on.",10),S("Heat the oil in a deep pan, no more than a third full, to 170C. Never leave hot oil alone. Fry 2 at a time for 3 to 4 minutes, turning, until deep golden.",12),S("Drain, roll in the rest of the sugar and zigzag with tomato sauce and mustard.",2)]},

    {id:"gyoza",n:"Pan-fried gyoza",cat:"Hot",kind:"make",price:5,from:"Japan",crowd:true,veg:false,af:true,prep_min:35,cook_min:15,
      note:"Crisp bottoms, juicy pork and cabbage filling and a sharp dipping sauce",
      fact:"Gyoza came to Japan from China after the Second World War. In Utsunomiya they eat so many there is a statue of one.",
      tip:"Fry, steam, then fry again. The lid goes on after the bottoms brown, and comes off to crisp them back up.",
      make_ahead:"Fold them ahead and freeze them on a tray; cook from frozen with an extra 2 minutes of steaming",
      ingredients:[I(300,"g","pork mince","Meat"),I(150,"g","wombok cabbage","Produce"),I(3,"","spring onions","Produce"),I(2,"","garlic cloves","Produce"),I(2,"cm","piece ginger","Produce"),I(1,"tbsp","soy sauce","Pantry"),I(1,"tsp","sesame oil","Pantry"),I(30,"","round gyoza wrappers","Frozen"),I(2,"tbsp","neutral oil","Pantry"),I(3,"tbsp","soy sauce, for dipping","Pantry"),I(2,"tbsp","rice vinegar","Pantry"),I(1,"tsp","chilli oil","Pantry")],
      steps:[S("Finely chop the cabbage, toss it with 1/2 tsp salt and leave for 10 minutes. Squeeze out as much water as you can.",12),S("Mix the cabbage with the pork, finely chopped spring onions, grated garlic and ginger, soy sauce and sesame oil.",5),S("Put a teaspoon of filling in the middle of a wrapper, wet the edge, fold it in half and pleat one side to seal. Repeat with the rest.",20),S("Heat 1 tbsp oil in a large non-stick frying pan with a lid over medium-high heat. Sit half the gyoza in flat side down and fry for 2 minutes until golden underneath.",3),S("Pour in 80ml water, put the lid on and steam for 3 minutes. Take the lid off and fry for another 1 to 2 minutes until the bottoms crisp again. Repeat with the rest.",10),S("Mix the soy sauce, vinegar and chilli oil and serve for dipping.",1)]},

    {id:"empanadas",n:"Beef empanadas",cat:"Hot",kind:"make",price:5,from:"Argentina",crowd:true,veg:false,af:true,prep_min:35,cook_min:25,wait_min:30,wait:"30 min cooling",
      note:"Golden pastry half moons packed with spiced beef, egg and olive",
      fact:"Every province in Argentina argues its empanadas are the real ones. The fold on the edge, the repulgue, tells you what is inside.",
      tip:"Let the filling go completely cold before you fill the pastry, or the fat melts through and they split.",
      make_ahead:"Fill and crimp them the day before and keep them covered in the fridge; bake from cold",
      ingredients:[I(500,"g","beef mince","Meat"),I(1,"","brown onion","Produce"),I(1,"","red capsicum","Produce"),I(2,"tsp","sweet paprika","Spices"),I(2,"tsp","ground cumin","Spices"),I(1,"tsp","dried oregano","Spices"),I(1,"tbsp","olive oil","Pantry"),I(2,"","hard-boiled eggs","Dairy"),I(60,"g","pitted green olives","Deli"),I(4,"","sheets frozen shortcrust pastry","Frozen"),I(1,"","egg, for glazing","Dairy")],
      steps:[S("Finely chop the onion and capsicum and soften them in the oil in a frying pan over medium heat for 6 minutes.",7),S("Add the mince and brown it for 6 minutes. Stir in the spices, oregano and 1 tsp salt and cook for 2 minutes. Spread it on a plate and cool completely.",10),S("Chop the boiled eggs and olives and stir them through the cold filling.",4),S("Heat the oven to 200C. Cut 12cm rounds from the thawed pastry.",6),S("Spoon filling onto one half of each round, fold it over and crimp the edge with a fork or by twisting it over itself.",15),S("Brush with beaten egg and bake on lined trays for 20 to 25 minutes until deep golden.",25)]},

    {id:"takoyaki",n:"Takoyaki",cat:"Hot",kind:"make",price:6,from:"Osaka, Japan",crowd:true,veg:false,af:true,prep_min:15,cook_min:15,
      note:"Crisp octopus balls with Kewpie, takoyaki sauce, nori and dancing bonito flakes",
      fact:"Osaka street stalls have turned these in cast-iron pans since the 1930s. The bonito flakes move in the heat, which is why they look alive.",
      tip:"Overfill the moulds and let the batter run. The spill is what you tuck back in to make them round.",
      make_ahead:"Chop the fillings and mix the batter ahead; they are best cooked and eaten straight away",
      ingredients:[I(150,"g","cooked octopus","Seafood"),I(120,"g","plain flour","Pantry"),I(2,"","eggs","Dairy"),I(500,"ml","dashi stock","Pantry"),I(3,"","spring onions","Produce"),I(2,"tbsp","pickled ginger","Pantry"),I(20,"g","tempura flakes","Pantry"),I(2,"tbsp","neutral oil","Pantry"),I(4,"tbsp","takoyaki or okonomiyaki sauce","Pantry"),I(3,"tbsp","Kewpie mayonnaise","Pantry"),I(1,"tbsp","aonori seaweed flakes","Pantry"),I(5,"g","bonito flakes","Pantry")],
      steps:[S("Whisk the flour, eggs, dashi and a pinch of salt to a thin batter. Cut the octopus into 1cm pieces and finely slice the spring onions and pickled ginger.",8),S("Heat a takoyaki pan over medium heat and brush every hole and the flat edges well with oil.",3),S("Fill the holes to the brim with batter, letting it spill over. Drop a piece of octopus into each, then scatter spring onion, ginger and tempura flakes over the whole pan.",3),S("After 2 to 3 minutes, when the bottoms have set, use a skewer to turn each ball a quarter, tucking the spilled batter in. Keep turning every minute or so for 8 to 10 minutes until round and golden.",12),S("Pile onto a plate, drizzle with the sauce and mayonnaise and finish with aonori and bonito flakes.",2)]},

    {id:"bitterballen",n:"Bitterballen",cat:"Hot",kind:"make",price:5,from:"Netherlands",crowd:true,veg:false,af:true,prep_min:40,cook_min:30,wait_min:360,wait:"2 hrs simmering, 4 hrs setting",
      note:"Crunchy little balls of rich beef ragout, with mustard for dipping",
      fact:"The Dutch pub snack, served with a beer and a pot of sharp mustard. The inside should be molten, so blow on it first.",
      tip:"The ragout must set firm in the fridge or it will not roll. Overnight is better than four hours.",
      make_ahead:"Crumb them and freeze them for up to a month; fry straight from frozen",
      ingredients:[I(400,"g","beef chuck","Meat"),I(750,"ml","beef stock","Pantry"),I(1,"","brown onion","Produce"),I(1,"","bay leaf","Spices"),I(60,"g","butter","Dairy"),I(60,"g","plain flour","Pantry"),I(1,"tsp","ground nutmeg","Spices"),I(2,"tbsp","chopped parsley","Produce"),I(2,"","eggs","Dairy"),I(150,"g","panko breadcrumbs","Pantry"),I(1,"l","neutral oil, for frying","Pantry"),I(4,"tbsp","Dijon mustard","Pantry")],
      steps:[S("Simmer the beef in the stock with the halved onion and bay leaf, covered, for 2 hours until it falls apart. Lift it out, shred it finely and keep 400ml of the stock.",10),S("Melt the butter in a saucepan, stir in the flour and cook for 2 minutes. Whisk in the hot stock and cook, stirring, for 5 minutes until very thick.",8),S("Stir in the beef, nutmeg and parsley and season well. Spread it in a dish, cover and chill for at least 4 hours until firm.",4),S("Roll the ragout into walnut-sized balls. Roll them in beaten egg then panko, then do the egg and panko a second time.",20),S("Heat the oil in a deep pan, no more than a third full, to 180C. Never leave hot oil alone. Fry in batches for 3 to 4 minutes until golden and serve with the mustard.",15)]},

    {id:"lumpia",n:"Lumpia",cat:"Hot",kind:"make",price:4,from:"Indonesia and the Philippines",crowd:true,veg:true,af:true,prep_min:35,cook_min:15,
      note:"Crisp fried spring rolls packed with vegies, with sweet chilli to dip",
      fact:"Lumpia came to South East Asia with Chinese traders centuries ago. Semarang in Java and Manila both claim the best.",
      tip:"Roll them tight and cool the filling first. Warm, loose filling is what makes spring rolls burst.",
      make_ahead:"Roll them ahead and freeze them on a tray; fry from frozen for an extra minute",
      ingredients:[I(20,"","spring roll wrappers","Frozen"),I(2,"","carrots","Produce"),I(200,"g","wombok cabbage","Produce"),I(100,"g","bean sprouts","Produce"),I(100,"g","bamboo shoots","Pantry"),I(3,"","spring onions","Produce"),I(2,"","garlic cloves","Produce"),I(2,"tbsp","soy sauce","Pantry"),I(1,"tsp","sesame oil","Pantry"),I(1,"tbsp","cornflour","Pantry"),I(1,"l","neutral oil, for frying","Pantry"),I(125,"ml","sweet chilli sauce","Pantry")],
      steps:[S("Finely shred the carrots and cabbage, cut the bamboo shoots into matchsticks and slice the spring onions.",10),S("Stir-fry the vegies and garlic in 1 tbsp oil over high heat for 3 minutes until just wilted. Add the sprouts, soy sauce and sesame oil, toss and spread out to cool completely.",6),S("Mix the cornflour with 2 tbsp water. Put a line of filling near one corner of a wrapper, fold the corner over, fold in the sides and roll up tight. Seal the tip with the cornflour paste.",20),S("Heat the oil in a deep pan, no more than a third full, to 180C. Never leave hot oil alone. Fry in batches for 3 minutes until golden and crisp. Drain and serve with the sweet chilli sauce.",12)]},

    {id:"pakoras",n:"Chicken pakoras",cat:"Hot",kind:"make",price:4,from:"India",crowd:true,veg:false,af:true,prep_min:20,cook_min:15,wait_min:30,wait:"30 min marinating",
      note:"Spiced chicken in a crisp gram flour batter, with mint yoghurt",
      fact:"Pakoras are the rainy day snack across India, fried at home and at every roadside stall with a cup of chai.",
      tip:"Keep the batter thick so it clings. A spoonful of rice flour makes it crunchier.",
      make_ahead:"Marinate the chicken and mix the dry batter ahead; add the water and fry when you are ready",
      ingredients:[I(500,"g","chicken thigh fillets","Meat"),I(150,"g","besan (chickpea flour)","Pantry"),I(2,"tbsp","rice flour","Pantry"),I(2,"tsp","garam masala","Spices"),I(1,"tsp","chilli powder","Spices"),I(1,"tsp","ground turmeric","Spices"),I(1,"tsp","cumin seeds","Spices"),I(2,"cm","piece ginger","Produce"),I(2,"","garlic cloves","Produce"),I(0.5,"","bunch coriander","Produce"),I(1,"","lemon","Produce"),I(1,"l","neutral oil, for frying","Pantry"),I(200,"g","Greek yoghurt","Dairy"),I(0.5,"","bunch mint","Produce")],
      steps:[S("Cut the chicken into bite-size pieces. Toss with the grated ginger and garlic, half the lemon juice and 1 tsp salt and leave for 30 minutes.",6),S("Mix the besan, rice flour, spices and chopped coriander with enough cold water, about 150ml, to make a thick batter. Stir in the chicken.",6),S("Heat the oil in a deep pan, no more than a third full, to 175C. Never leave hot oil alone. Drop in pieces one at a time and fry in batches for 5 to 6 minutes until deep golden and cooked through.",15),S("Stir the chopped mint and the rest of the lemon juice through the yoghurt with a pinch of salt and serve with the hot pakoras.",3)]},

    {id:"salt-pepper-squid",n:"Salt and pepper squid",cat:"Hot",kind:"make",price:6,chef:true,crowd:true,veg:false,af:true,prep_min:20,cook_min:10,
      note:"Scored squid in a light, peppery crust with fried chilli, spring onion and lime",
      fact:"It is a Cantonese restaurant classic that Australian pubs made their own.",
      tip:"Fry it hot and fast, 90 seconds at most. Any longer and squid goes rubbery.",
      make_ahead:"Clean and score the squid ahead and keep it in the fridge; coat and fry at the last minute",
      ingredients:[I(600,"g","squid tubes, cleaned","Seafood"),I(60,"g","cornflour","Pantry"),I(30,"g","rice flour","Pantry"),I(2,"tsp","Sichuan peppercorns","Spices"),I(1,"tsp","black peppercorns","Spices"),I(2,"tsp","sea salt flakes","Pantry"),I(2,"","long red chillies","Produce"),I(3,"","spring onions","Produce"),I(2,"","garlic cloves","Produce"),I(1,"l","neutral oil, for frying","Pantry"),I(2,"","limes","Produce"),I(3,"tbsp","Kewpie mayonnaise","Pantry")],
      steps:[S("Cut the squid open flat, score the inside in a fine criss-cross and cut it into 5cm pieces. Pat very dry.",8),S("Toast both peppercorns in a dry pan for 1 minute, then grind with the salt. Mix half of it with the cornflour and rice flour.",4),S("Slice the chillies, spring onions and garlic.",3),S("Heat the oil in a deep pan, no more than a third full, to 190C. Never leave hot oil alone. Toss the squid in the flour, shake off the extra and fry in small batches for 60 to 90 seconds until pale golden. Drain.",8),S("Fry the chilli, spring onion and garlic in the oil for 30 seconds and scoop them out. Toss everything with the rest of the salt and pepper and serve with lime and mayonnaise.",2)]},

    {id:"onion-rings",n:"Beer-battered onion rings",cat:"Hot",kind:"make",price:3,crowd:true,kids:true,veg:true,af:true,prep_min:15,cook_min:15,
      note:"Big, crunchy rings of sweet onion with a smoky dipping sauce",
      tip:"Use soda water instead of beer and the kids can have them too. The cold fizz is what makes the batter light.",
      make_ahead:"Slice the onions ahead; mix the batter right before frying so it stays fizzy",
      ingredients:[I(2,"","large brown onions","Produce"),I(150,"g","plain flour","Pantry"),I(2,"tbsp","cornflour","Pantry"),I(1,"tsp","baking powder","Baking"),I(1,"tsp","smoked paprika","Spices"),I(250,"ml","ice-cold soda water","Pantry"),I(1,"l","neutral oil, for frying","Pantry"),I(4,"tbsp","mayonnaise","Pantry"),I(2,"tbsp","barbecue sauce","Pantry")],
      steps:[S("Cut the onions into 1cm thick slices and separate the rings. Toss them in 2 tbsp of the flour.",5),S("Whisk the rest of the flour, the cornflour, baking powder, paprika and a big pinch of salt with the cold soda water until just smooth.",3),S("Heat the oil in a deep pan, no more than a third full, to 180C. Never leave hot oil alone. Dip the rings in the batter and fry a few at a time for 2 to 3 minutes until golden. Drain and salt straight away.",12),S("Mix the mayonnaise and barbecue sauce for dipping.",1)]},

    {id:"wings",n:"Sticky chilli wings",cat:"Hot",kind:"make",price:5,crowd:true,veg:false,af:true,prep_min:10,cook_min:45,
      note:"Oven-crisp wings tossed in a sticky, sweet and hot glaze",
      tip:"A little baking powder on dry wings is what makes the skin crisp in the oven. No deep fryer needed.",
      make_ahead:"Make the glaze ahead and keep it in the fridge; roast the wings just before the film",
      ingredients:[I(1.5,"kg","chicken wings, jointed","Meat"),I(2,"tsp","baking powder","Baking"),I(1,"tsp","garlic powder","Spices"),I(4,"tbsp","sriracha","Pantry"),I(3,"tbsp","honey","Pantry"),I(2,"tbsp","soy sauce","Pantry"),I(30,"g","butter","Dairy"),I(1,"","lime","Produce"),I(2,"","spring onions","Produce"),I(1,"","long red chilli","Produce")],
      steps:[S("Heat the oven to 220C. Pat the wings very dry and toss them with the baking powder, garlic powder and 1 tsp salt.",5),S("Spread them on a rack over a lined tray and roast for 40 to 45 minutes, turning once, until deep golden and crisp.",45),S("Meanwhile simmer the sriracha, honey, soy sauce and butter in a small pan for 3 minutes until glossy. Add the lime juice.",4),S("Toss the hot wings in the glaze and scatter with the sliced spring onions and chilli.",2)]},

    {id:"sausage-rolls",n:"Sausage rolls",cat:"Hot",kind:"make",price:4,crowd:true,kids:true,veg:false,af:true,prep_min:20,cook_min:25,
      note:"Flaky puff pastry, juicy pork and herb filling and plenty of tomato sauce",
      tip:"Grated onion and apple keep the filling moist. Squeeze them first so the pastry stays crisp.",
      make_ahead:"Roll and freeze them unbaked; bake from frozen for an extra 10 minutes",
      ingredients:[I(500,"g","pork mince","Meat"),I(250,"g","sausage mince","Meat"),I(1,"","brown onion","Produce"),I(1,"","green apple","Produce"),I(1,"","carrot","Produce"),I(40,"g","fresh breadcrumbs","Bakery"),I(1,"tbsp","chopped thyme","Produce"),I(1,"tsp","fennel seeds","Spices"),I(3,"","sheets frozen puff pastry","Frozen"),I(1,"","egg, beaten","Dairy"),I(1,"tbsp","sesame seeds","Pantry"),I(125,"ml","tomato sauce","Pantry")],
      steps:[S("Heat the oven to 200C. Grate the onion, apple and carrot and squeeze out the juice.",6),S("Mix them with both minces, the breadcrumbs, thyme, crushed fennel seeds, 1 tsp salt and plenty of pepper.",4),S("Cut each pastry sheet in half. Lay a sausage of filling along each, roll the pastry around it and seal with egg. Cut each log into 4.",8),S("Put them seam side down on lined trays, brush with egg, sprinkle with sesame seeds and score the tops.",3),S("Bake for 25 minutes until puffed and deep golden. Serve with tomato sauce.",25)]},

    {id:"garlic-bread",n:"Cheesy garlic bread",cat:"Hot",kind:"make",price:3,crowd:true,kids:true,veg:true,af:true,prep_min:10,cook_min:15,
      note:"Crusty bread, garlic butter and melted cheese, golden at the edges",
      tip:"Grate the garlic into soft butter, do not melt it. Melted butter soaks straight through and the bread goes soggy.",
      make_ahead:"Butter the loaf ahead, wrap it in foil and keep it in the fridge; bake when you need it",
      ingredients:[I(1,"","Vienna loaf or baguette","Bakery"),I(100,"g","butter, softened","Dairy"),I(4,"","garlic cloves","Produce"),I(2,"tbsp","chopped parsley","Produce"),I(100,"g","mozzarella, grated","Dairy"),I(30,"g","parmesan, grated","Dairy")],
      steps:[S("Heat the oven to 200C. Mash the butter with the grated garlic, parsley and a pinch of salt.",4),S("Split the loaf in half lengthways and spread the cut sides thickly with the garlic butter.",3),S("Bake on a tray for 8 minutes, then cover with the mozzarella and parmesan and bake for 5 to 7 minutes more until bubbling and golden.",15),S("Cut into thick slices and serve hot.",1)]},

    {id:"sliders",n:"Cheeseburger sliders",cat:"Hot",kind:"make",price:5,crowd:true,kids:true,veg:false,af:true,prep_min:15,cook_min:15,
      note:"Little smashed beef patties, melted cheese and pickles in soft buns",
      tip:"Smash the patties thin on a very hot pan and do not move them. The crust is the flavour.",
      make_ahead:"Roll the mince into balls ahead and keep them in the fridge; smash and cook to order",
      ingredients:[I(600,"g","beef mince, 20 per cent fat","Meat"),I(12,"","slider buns","Bakery"),I(6,"","slices cheddar","Dairy"),I(12,"","pickle slices","Pantry"),I(0.5,"","white onion","Produce"),I(3,"tbsp","mayonnaise","Pantry"),I(2,"tbsp","tomato sauce","Pantry"),I(1,"tbsp","American mustard","Pantry"),I(1,"tbsp","neutral oil","Pantry")],
      steps:[S("Roll the mince into 12 balls. Mix the mayonnaise, tomato sauce and mustard for the sauce. Finely chop the onion.",6),S("Heat a heavy frying pan or barbecue plate over high heat with the oil. Add the balls, a few at a time, and smash each one flat with a spatula. Season with salt.",4),S("Cook for 2 minutes without moving, flip, top with half a slice of cheese and cook for 1 minute more.",9),S("Toast the buns cut side down. Build with sauce, a patty, pickle and a pinch of onion.",4)]},

    {id:"lamingtons",n:"Lamingtons",cat:"Retro",kind:"make",price:4,crowd:true,kids:true,veg:true,af:true,prep_min:30,cook_min:25,wait_min:720,wait:"overnight resting",
      note:"Soft sponge squares in chocolate icing and a thick coat of coconut",
      fact:"Named after Lord Lamington, Governor of Queensland in the 1890s. Lamington Day is 21 July.",
      tip:"Day-old sponge is easier to dip. Fresh cake crumbles into the icing.",
      make_ahead:"Bake the sponge the day before; they keep 3 days in an airtight container",
      ingredients:[I(4,"","eggs","Dairy"),I(150,"g","caster sugar","Pantry"),I(150,"g","self-raising flour","Baking"),I(30,"g","cornflour","Pantry"),I(60,"g","butter, melted","Dairy"),I(60,"ml","milk","Dairy"),I(400,"g","icing sugar","Baking"),I(40,"g","cocoa powder","Baking"),I(20,"g","butter, for the icing","Dairy"),I(125,"ml","boiling water","Pantry"),I(250,"g","desiccated coconut","Baking")],
      steps:[S("Heat the oven to 180C and line a 20 x 30cm tin. Beat the eggs and sugar for 8 minutes until thick and pale.",10),S("Sift in the flour and cornflour and fold gently. Fold in the melted butter and milk. Pour into the tin and bake for 25 minutes. Cool, then leave overnight, covered.",28),S("Cut the sponge into 15 squares. Whisk the icing sugar, cocoa, butter and boiling water into a thin, smooth icing. Tip the coconut into a shallow dish.",6),S("Using two forks, dip each square in the icing, let the extra drip off, then roll it in coconut. Set on a rack for 1 hour.",15)]},

    {id:"anzac-biscuits",n:"Anzac biscuits",cat:"Retro",kind:"make",price:2,crowd:true,kids:true,veg:true,af:true,prep_min:10,cook_min:12,
      note:"Golden syrup, oats and coconut, crisp at the edge and chewy in the middle",
      fact:"Tied to Anzac Day since the First World War. The name is protected in Australia, so the recipe has to stay the traditional one to be sold as Anzac biscuits.",
      tip:"Take them out while they still look soft in the middle. They firm up as they cool.",
      make_ahead:"Keeps a week in an airtight tin",
      ingredients:[I(150,"g","rolled oats","Pantry"),I(150,"g","plain flour","Pantry"),I(125,"g","brown sugar","Pantry"),I(80,"g","desiccated coconut","Baking"),I(125,"g","butter","Dairy"),I(2,"tbsp","golden syrup","Pantry"),I(1,"tsp","bicarbonate of soda","Pantry"),I(2,"tbsp","boiling water","Pantry")],
      steps:[S("Heat the oven to 170C and line two trays. Mix the oats, flour, sugar and coconut in a bowl.",3),S("Melt the butter and golden syrup in a saucepan. Mix the bicarb with the boiling water and stir it in. It will foam up.",3),S("Pour it into the dry mix and stir well. Roll tablespoons into balls, put them on the trays with room to spread and flatten slightly.",6),S("Bake for 10 to 12 minutes until golden. Cool on the trays for 5 minutes, then on a rack.",12)]},

    {id:"mini-pavlovas",n:"Mini pavlovas",cat:"Retro",kind:"make",price:4,crowd:true,kids:true,veg:true,af:true,prep_min:20,cook_min:60,wait_min:60,wait:"1 hr cooling in the oven",
      note:"Crisp meringue nests, marshmallow middles, whipped cream and fresh berries",
      fact:"Australia and New Zealand have argued for a century over who made the first pavlova. It was named after the ballerina Anna Pavlova.",
      tip:"Add the sugar a spoonful at a time and keep beating until you cannot feel any grains between your fingers.",
      make_ahead:"Bake the meringues up to 3 days ahead and keep them airtight; top just before serving",
      ingredients:[I(4,"","egg whites","Dairy"),I(220,"g","caster sugar","Pantry"),I(2,"tsp","cornflour","Pantry"),I(1,"tsp","white vinegar","Pantry"),I(1,"tsp","vanilla extract","Baking"),I(300,"ml","thickened cream","Dairy"),I(250,"g","strawberries","Produce"),I(125,"g","blueberries","Produce"),I(2,"","passionfruit","Produce")],
      steps:[S("Heat the oven to 120C and line two trays. Beat the egg whites to soft peaks, then add the sugar a spoonful at a time, beating until thick, glossy and smooth.",12),S("Fold in the cornflour, vinegar and vanilla. Spoon 10 mounds onto the trays and make a hollow in each with the back of a spoon.",6),S("Bake for 60 minutes, then turn the oven off and leave them inside with the door ajar for 1 hour.",61),S("Whip the cream. Fill each nest with cream, berries and passionfruit pulp.",6)]}
  ];
  const MORE2PIC={"satay":U("K Azwan","a-white-plate-topped-with-meat-and-veggies-next-to-a-bowl-of-sauce-qCmoHnvA94o"),"poutine":U("Allen Y","a-burger-and-poutine-served-on-a-white-plate-b_5sDJD6K20"),"korean-corn-dogs":U("Andy Luo","a-close-up-of-a-hot-dog-covered-in-toppings-pTtDnv0Pk0w"),"gyoza":U("Mikey Frost","a-black-plate-topped-with-dumplings-on-top-of-a-wooden-table-klTf2RN37Ts"),"empanadas":U("Anton","brown-bread-on-gray-round-plate-kJ6myhO23PI"),"takoyaki":U("Allen Y","delicious-takoyaki-served-on-a-rectangular-plate-uKdzZgTP398"),"bitterballen":U("Haberdoedas II","a-bowl-of-food-with-a-flag-sticking-out-of-it-CUWxcFGCfh0"),"pakoras":U("Abhijit Biswas","a-plate-of-golden-brown-pakora-appetizers-inz8vyeEumY"),"salt-pepper-squid":U("Tobias Nii Kwatei Quartey","squid-fries-with-chilli-tpjJ3KHXGEs"),"onion-rings":U("Prateek Jaiswal","a-basket-filled-with-onion-rings-next-to-a-cup-of-dip-qAqY_N2o73I"),"wings":U("Snappr","a-black-plate-topped-with-wings-covered-in-sauce--7xpgPVH8bw"),"sausage-rolls":U("Sandie Clarke","a-close-up-of-some-food-on-a-table-FTFOrun21UA"),"garlic-bread":U("joe boshra","toasted-bread-topped-with-melted-cheese-and-herbs-ZibrloV_aEY"),"lamingtons":C("Karen Laårk Boshoff","Pexels","https://www.pexels.com/photo/close-up-of-lamingtons-6441630/"),"anzac-biscuits":C("Jess Bailey Designs","Pexels","https://www.pexels.com/photo/brown-cookies-on-white-ceramic-plate-beside-milk-in-clear-glass-jar-4182679/"),"mini-pavlovas":U("Serghey Savchuk","two-desserts-with-strawberries-and-blueberries-on-a-wooden-platter-Mbz_syZ04B4")};
  {const have=new Set(window.SNACKS.map(x=>x.id));MORE2.forEach(x=>{if(!have.has(x.id)&&MORE2PIC[x.id])window.SNACKS.push(Object.assign(x,{img:`assets/snacks/lab/${x.id}.webp`,credit:MORE2PIC[x.id]}))})}
  /* chef's snacks, round three */
  const MORE3=[
    {id:"croquetas",n:"Ham and cheese croquetas",cat:"Hot",kind:"make",price:5,chef:true,crowd:true,veg:false,af:true,prep_min:30,cook_min:15,wait_min:240,wait:"4 hrs setting",
      note:"Crisp crumbed croquetas with a molten ham and béchamel middle",
      fact:"Every bar in Spain has its own, and they started as a way to use up the last of the ham.",
      tip:"The filling should be thick enough to hold a spoon upright. Only cold, set filling will roll.",
      make_ahead:"Roll and crumb them the day before, or freeze them crumbed and fry from frozen for an extra minute",
      ingredients:[I(60,"g","butter","Dairy"),I(70,"g","plain flour","Pantry"),I(500,"ml","full-cream milk","Dairy"),I(100,"g","prosciutto or jamón, finely chopped","Deli"),I(40,"g","parmesan or manchego, finely grated","Dairy"),I(1,"pinch","ground nutmeg","Spices"),I(50,"g","plain flour, for coating","Pantry"),I(2,"","eggs","Dairy"),I(120,"g","panko breadcrumbs","Pantry"),I(1,"l","neutral oil, for frying","Pantry")],
      steps:[S("Melt the butter in a saucepan, stir in the 70g flour and cook for 3 minutes without letting it colour.",5),S("Add the milk a splash at a time, whisking, then cook on low for 10 minutes, stirring, until very thick.",12),S("Stir in the ham, cheese and nutmeg. Spread it in a dish, press plastic wrap onto the surface and chill for at least 4 hours.",3),S("With wet hands, roll tablespoons of the filling into short logs. Roll each in flour, then beaten egg, then panko.",15),S("Heat the oil in a deep pan, no more than a third full, to 180C. Never leave hot oil alone. Fry a few at a time for 2 to 3 minutes until deep golden. Drain and serve hot.",10)]},

    {id:"chilli-prawn-toast",n:"Chilli garlic prawns on toast",cat:"Hot",kind:"make",price:6,chef:true,crowd:false,veg:false,af:true,prep_min:8,cook_min:8,
      note:"Sizzling garlic and chilli prawns piled on grilled sourdough",
      fact:"Garlic prawns in a sizzling dish are an Aussie pub classic, borrowed from Spain's gambas al ajillo.",
      tip:"Take the prawns off the heat the second they curl into a C. An O means overcooked.",
      make_ahead:"Peel the prawns and slice the garlic ahead; cook right before serving",
      ingredients:[I(500,"g","raw king prawns, peeled, tails on","Seafood"),I(4,"","garlic cloves","Produce"),I(1,"","long red chilli","Produce"),I(0.5,"tsp","chilli flakes","Spices"),I(60,"ml","olive oil","Pantry"),I(30,"g","butter","Dairy"),I(1,"","lemon","Produce"),I(1,"small bunch","flat-leaf parsley","Produce"),I(4,"thick slices","sourdough","Bakery")],
      steps:[S("Brush the sourdough with a little of the oil and grill or pan-toast it until charred at the edges.",4),S("Thinly slice the garlic and chilli and chop the parsley.",4),S("Warm the rest of the oil with the garlic, chilli and chilli flakes on low for 2 minutes. Turn the heat to high, add the prawns and cook for 2 to 3 minutes, turning once.",6),S("Stir in the butter, a squeeze of lemon and the parsley, then pile it all onto the toast with the pan juices.",2)]},

    {id:"shishito-peppers",n:"Blistered shishito peppers",cat:"Hot",kind:"make",price:4,chef:true,crowd:true,veg:true,af:true,prep_min:2,cook_min:6,
      note:"Pan-blistered green peppers with sea salt, lemon and sesame",
      fact:"About one in ten is hot, and nobody knows which one until they bite.",
      tip:"Get the pan smoking hot and leave them alone. The blisters only come when you stop stirring.",
      make_ahead:"Nothing to do ahead. They take six minutes, so cook them as the film starts",
      ingredients:[I(300,"g","shishito or padrón peppers","Produce"),I(1,"tbsp","neutral oil","Pantry"),I(1,"tsp","sesame oil","Pantry"),I(2,"tsp","sea salt flakes","Pantry"),I(0.5,"","lemon","Produce"),I(1,"tsp","toasted sesame seeds","Pantry")],
      steps:[S("Rinse the peppers and dry them really well.",1),S("Heat a heavy pan until smoking, add the oil and the peppers in one layer. Cook for 5 to 6 minutes, turning only now and then, until blistered all over.",6),S("Toss with the sesame oil, salt, a squeeze of lemon and the sesame seeds. Eat them by the stalk.",1)]},

    {id:"devilled-eggs",n:"Devilled eggs",cat:"Savoury",kind:"make",price:2,chef:true,crowd:true,kids:true,veg:true,af:true,prep_min:17,cook_min:10,
      note:"Silky piped yolks with mustard, paprika and chives",
      fact:"Devilled is an old English cooking word for anything spiced up with mustard or pepper.",
      tip:"Push the yolks through a sieve for the smoothest filling, and pipe it for the bar look.",
      make_ahead:"Boil and peel the eggs the day before; fill them up to 2 hours ahead and keep them cold",
      ingredients:[I(6,"","eggs","Dairy"),I(3,"tbsp","Kewpie mayonnaise","Pantry"),I(1,"tsp","Dijon mustard","Pantry"),I(1,"tsp","white wine vinegar","Pantry"),I(1,"pinch","smoked paprika","Spices"),I(1,"small bunch","chives","Produce")],
      steps:[S("Lower the eggs into simmering water and cook for 10 minutes.",10),S("Move them straight into iced water for 5 minutes, then peel and cut them in half.",10),S("Push the yolks through a sieve and beat in the mayonnaise, mustard, vinegar and a pinch of salt until smooth.",5),S("Pipe or spoon the filling back into the whites and finish with paprika and snipped chives.",2)]},

    {id:"tsukune",n:"Tsukune chicken skewers",cat:"Hot",kind:"make",price:5,chef:true,crowd:true,veg:false,af:true,prep_min:20,cook_min:12,
      note:"Glazed chicken meatball skewers with a sweet soy tare and egg yolk to dip",
      fact:"Izakaya cooks grill them over charcoal and dip them back in the tare jar again and again.",
      tip:"Knead the mince until it turns sticky. That's what holds it on the stick. Only use very fresh eggs for the raw yolk, and skip it for pregnant guests and young kids.",
      make_ahead:"Shape the skewers the day before; the tare keeps for a week in the fridge",
      ingredients:[I(500,"g","chicken thigh mince","Meat"),I(2,"","spring onions","Produce"),I(1,"tsp","grated ginger","Produce"),I(1,"tbsp","cornflour","Pantry"),I(1,"tbsp","soy sauce","Pantry"),I(80,"ml","soy sauce, for the tare","Pantry"),I(3,"tbsp","brown sugar","Baking"),I(1,"tbsp","rice vinegar","Pantry"),I(8,"","bamboo skewers, soaked","Pantry"),I(4,"","very fresh egg yolks","Dairy")],
      steps:[S("Mix the mince, finely chopped spring onions, ginger, cornflour, 1 tbsp soy and a pinch of salt. Knead for 2 minutes until sticky.",5),S("Simmer the 80ml soy, brown sugar, rice vinegar and 60ml water for 6 to 8 minutes until syrupy. This is the tare.",8),S("With wet hands, press the mince into long ovals around the skewers.",7),S("Cook on an oiled grill or pan over medium-high for 8 to 10 minutes, turning, brushing with tare for the last 3 minutes.",10),S("Serve each person a yolk in a little bowl to dip into.",2)]},

    {id:"oysters",n:"Oysters with chilli, lime and pickled shallot",cat:"Savoury",kind:"make",price:8,chef:true,crowd:false,veg:false,af:true,prep_min:15,cook_min:0,
      note:"Freshly shucked oysters on ice with a sharp, hot and sour dressing",
      fact:"Sydney rock oysters have been eaten on this coast for thousands of years. The old shell middens prove it.",
      tip:"Buy them freshly shucked on the day, keep them on ice and dress them right before they go out.",
      make_ahead:"Make the dressing a few hours ahead; dress the oysters at the last minute",
      ingredients:[I(12,"","freshly shucked oysters","Seafood"),I(1,"","French shallot","Produce"),I(60,"ml","rice vinegar","Pantry"),I(1,"tsp","caster sugar","Baking"),I(1,"","lime","Produce"),I(1,"","small red chilli","Produce"),I(1,"tsp","fish sauce","Pantry"),I(1,"","spring onion","Produce"),I(1,"bag","ice","Frozen")],
      steps:[S("Finely dice the shallot and cover it with the rice vinegar and sugar. Leave it for 10 minutes to pickle.",10),S("Stir in the lime juice, fish sauce and finely chopped chilli.",3),S("Crush the ice onto a platter, sit the oysters on it, spoon a little dressing onto each and top with thinly sliced spring onion.",2)]},

    {id:"pork-belly-bites",n:"Crispy five-spice pork belly",cat:"Hot",kind:"make",price:6,chef:true,crowd:true,veg:false,af:true,prep_min:15,cook_min:70,wait_min:720,wait:"overnight drying",
      note:"Crackling-topped pork belly cut into bites with a hoisin dip",
      fact:"Cantonese roast shops dry the skin for hours first. That's the trick to glassy crackling.",
      tip:"Keep the seasoning off the skin and the skin bone dry. Wet skin never crackles.",
      make_ahead:"Rub and dry it the day before; roast in the afternoon and crisp it in a hot oven right before serving",
      ingredients:[I(1,"kg","boneless pork belly, skin on","Meat"),I(1,"tbsp","Chinese five-spice","Spices"),I(2,"tsp","brown sugar","Baking"),I(1,"tbsp","salt","Pantry"),I(1,"tsp","white vinegar","Pantry"),I(3,"tbsp","hoisin sauce","Pantry"),I(1,"tbsp","rice vinegar","Pantry"),I(2,"","spring onions","Produce")],
      steps:[S("Pat the skin very dry and prick it all over with a skewer. Rub the meat side (not the skin) with the five-spice, sugar and 1 tsp of the salt. Leave it uncovered in the fridge overnight.",10),S("Heat the oven to 180C. Brush the skin with the white vinegar, rub in the rest of the salt and roast for 45 minutes.",45),S("Turn the oven to 240C and roast for 20 to 25 minutes more until the skin puffs and crackles.",25),S("Rest for 10 minutes, cut into bite-size pieces and serve with the hoisin mixed with the rice vinegar and sliced spring onions.",5)]},

    {id:"burrata",n:"Burrata with blistered tomatoes",cat:"Savoury",kind:"make",price:6,chef:true,crowd:true,veg:true,af:true,prep_min:6,cook_min:8,
      note:"A whole burrata on warm blistered tomatoes, with grilled bread to tear and scoop",
      fact:"Burrata means buttered in Italian. Inside the mozzarella skin is soft cream and cheese.",
      tip:"Take it out of the fridge 30 minutes early. Cold burrata tastes of nothing.",
      make_ahead:"Slice the bread ahead; blister the tomatoes and plate it just before serving",
      ingredients:[I(1,"","burrata (about 200g)","Dairy"),I(400,"g","mixed cherry tomatoes","Produce"),I(3,"tbsp","extra virgin olive oil","Pantry"),I(1,"","garlic clove","Produce"),I(1,"small bunch","basil","Produce"),I(1,"tsp","balsamic vinegar","Pantry"),I(1,"","baguette","Bakery")],
      steps:[S("Take the burrata out of the fridge. Slice the baguette, brush with a little oil and grill until golden.",5),S("Heat 1 tbsp oil in a hot pan and cook the tomatoes for 4 to 5 minutes until they split. Add the sliced garlic for the last minute, then the basil and balsamic.",6),S("Spoon the tomatoes into a shallow bowl, sit the burrata on top, drizzle with the rest of the oil and finish with salt and pepper.",2)]}
  ];
  const MORE3PIC={"croquetas":U("Poul Hoang","a-close-up-of-a-plate-of-food-on-a-table-kEYieb7pzAM"),"chilli-prawn-toast":U("patrick le","brown-bread-with-green-vegetable-and-meat-6HvDmcA0W1w"),"shishito-peppers":U("tommao wang","grilled-green-peppers-on-a-dark-rectangular-plate-KWKnWFGyCJM"),"devilled-eggs":U("Rosalie Barley","white-and-yellow-icing-covered-cupcakes-qb8EK1uQF9w"),"tsukune":U("HYEWON HWANG","two-grilled-chicken-skewers-with-an-egg-yolk-dip-tKJ1T1Vvvnw"),"oysters":U("Louis Hansel","oysters-at-a-gray-plate-M4unRvvUmTE"),"pork-belly-bites":U("Zion C","slices-of-crispy-roasted-pork-belly-on-a-white-plate-ypLK2aLvF1Q")};
  {const have=new Set(window.SNACKS.map(x=>x.id));MORE3.forEach(x=>{if(!have.has(x.id)&&MORE3PIC[x.id])window.SNACKS.push(Object.assign(x,{img:`assets/snacks/lab/${x.id}.webp`,credit:MORE3PIC[x.id]}))})}

  /* one line for the card, and a film from the 1,000 to watch it with (title as in films.js) */
  const HOOK={
    "butter-popcorn":["The smell of every cinema foyer, made at home","Grease (1978)"],
    "caramel-popcorn":["Crunchy, sticky and gone before the trailers end","Big (1988)"],
    "golden-syrup-popcorn":["An Aussie pantry staple doing its best toffee","The Castle (1997)"],
    "miso-popcorn":["Salty, nutty and a little bit fancy","Lost in Translation (2003)"],
    "choc-tops":["The Aussie cinema classic, dipped at home","Muriel's Wedding (1994)"],
    "fairy-bread":["Every Aussie kid's birthday, on a plate","Babe (1995)"],
    "chocolate-crackles":["Copha, cocoa and crackle. Party rules apply","Matilda (1996)"],
    "honey-joys":["The crunchy one at every school fete","Storm Boy (1976)"],
    "coconut-ice":["Pink, white and very sweet","Strictly Ballroom (1992)"],
    "rocky-road":["The road is rocky. The marshmallows help","Willy Wonka & the Chocolate Factory (1971)"],
    "cheerios":["Little red saveloys and a squeeze of sauce","The Dish (2000)"],
    "dagwood-dogs":["Straight from sideshow alley","Crocodile Dundee (1986)"],
    "hot-chips":["Chicken salt is not optional","Red Dog (2011)"],
    "nachos":["Made to share, fought over anyway","Napoleon Dynamite (2004)"],
    "pretzels":["Chewy, salty and made for mustard","The Warriors (1979)"],
    "spider":["Fizz, foam and a scoop going under","The Sapphires (2012)"],
    "slushies":["Brain freeze is part of the deal","Heathers (1988)"],
    "milkshakes":["Thick enough to stand a straw in","Pulp Fiction (1994)"],
    "chips-dip":["Two ingredients. Nobody leaves any","Wayne's World (1992)"],
    "cheese-twists":["The canteen favourite, warm from the oven","Kenny (2006)"],
    "gildas":["Green, salty, spicy, on a stick","Casablanca (1942)"],
    "halloumi-fries":["Squeaky cheese, hot honey, no regrets","My Big Fat Greek Wedding (2002)"],
    "karaage":["Fried twice. That's the whole secret","Spirited Away (2001)"],
    "chips-caviar":["The poshest thing a packet of chips can do","Trading Places (1983)"],
    "churros":["Dunk, bite, repeat","The Mask of Zorro (1998)"],
    "samosas":["Hot, crisp and made for the interval","Lion (2016)"],
    "souvlaki":["Lemon, oregano and a hot grill","Mamma Mia! (2008)"],
    "scotch-eggs":["The pub snack you eat with one hand","Shaun of the Dead (2004)"],
    "esquites":["Corn, lime and chilli, eaten with a spoon","Coco (2017)"],
    "pao-de-queijo":["Chewy, cheesy and gone in minutes","Ratatouille (2007)"],
    "hot-dogs":["Fried onions, mustard, done","Ferris Bueller's Day Off (1986)"],
    "loaded-fries":["Fries with everything on top","Superbad (2007)"],
    "toasties":["Crunchy outside, cheese pull inside","Chef (2014)"],
    "mozzarella-sticks":["Pull one apart for the stretch","Mean Girls (2004)"],
    "pistachio-bark":["The chocolate bar that broke the internet, as bark","Charlie and the Chocolate Factory (2005)"],
    "arancini":["Crunchy rice, melting cheese","The Godfather (1972)"],
    "satay":["Peanut sauce on everything","Crazy Rich Asians (2018)"],
    "poutine":["Chips, gravy, squeaky cheese. Canada's finest","The Mighty Ducks (1992)"],
    "korean-corn-dogs":["Crunchy, cheesy and rolled in sugar","Train to Busan (2016)"],
    "gyoza":["Crisp on the bottom, juicy inside","Kill Bill: Vol. 1 (2003)"],
    "empanadas":["Golden pockets, made for passing round","Encanto (2021)"],
    "takoyaki":["Octopus balls with flakes that dance","My Neighbor Totoro (1988)"],
    "bitterballen":["Blow on them first. The middle is molten","Ocean's Twelve (2004)"],
    "lumpia":["Crackly rolls and sweet chilli","Raya and the Last Dragon (2021)"],
    "pakoras":["Crisp, spiced and made for the rainy nights","Lion (2016)"],
    "salt-pepper-squid":["Ninety seconds in the oil, no more","Jaws (1975)"],
    "onion-rings":["Big rings, crunchy batter","American Graffiti (1973)"],
    "wings":["Sticky fingers guaranteed","Step Brothers (2008)"],
    "sausage-rolls":["Flaky, juicy and heavy on the sauce","Mad Max (1979)"],
    "garlic-bread":["Slice the garlic thin. Very thin","Goodfellas (1990)"],
    "sliders":["Small burgers, big crust","Harold & Kumar Go to White Castle (2004)"],
    "lamingtons":["Sponge, chocolate and a lot of coconut","Australia (2008)"],
    "anzac-biscuits":["Oats, golden syrup and a bit of history","Gallipoli (1981)"],
    "mini-pavlovas":["Crisp shell, soft middle, all the fruit","The Dressmaker (2015)"],
    "croquetas":["Crisp outside, molten inside, gone in a minute","Chef (2014)"],
    "chilli-prawn-toast":["Garlic, chilli and a slice to mop it up","Forrest Gump (1994)"],
    "shishito-peppers":["One in ten bites back","Lost in Translation (2003)"],
    "devilled-eggs":["The retro party plate, done properly","Muriel's Wedding (1994)"],
    "tsukune":["Dip it in the yolk like they do in Tokyo","Spirited Away (2001)"],
    "oysters":["Ice, a little heat and a lot of lime","Casino Royale (2006)"],
    "pork-belly-bites":["Crackling you can hear from the couch","The Menu (2022)"],
    "burrata":["Tear it open at the table","Big Night (1996)"],
    "falafel":["Crisp outside, green inside","Aladdin (1992)"]};
  window.SNACKS.forEach(x=>{const h=HOOK[x.id];if(h){x.line=h[0];x.watch=h[1]}if(x.id==="scotch-eggs")x.chef=true});

  window._snackBy=null;

  /* mixes put on a film's list in the Popcorn Lab (popcorn.html saves them as rd-lab-mixes). They have no photo, so they only show on the prep sheet and shopping list */
  function lab(){let m={};try{m=JSON.parse(localStorage.getItem("rd-lab-mixes")||"{}")||{}}catch(e){}
    window.SNACKS=window.SNACKS.filter(x=>x.kind!=="lab").concat(Object.values(m).filter(x=>x&&/^lab:/.test(x.id)&&Array.isArray(x.ingredients)&&Array.isArray(x.steps)));window._snackBy=null}
  lab();
  addEventListener("pageshow",e=>{if(e.persisted){lab();try{if(typeof renderSnacks==="function")renderSnacks()}catch(x){}}});
})();
