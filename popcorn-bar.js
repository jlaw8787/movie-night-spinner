/* Popcorn Lab, Choc Top Lab and the Refreshment Station in the Candy bar: a big card and a row of ready-made ones each, straight under the stage.
   The labs are their own pages, popcorn.html, choctop.html and refreshments.html. This file only draws the way in, so app.js and snack-lab.js stay as they are. */
(function(){
  "use strict";
  const doc=document,A="assets/snacks/popcorn/";
  /* name, what's on it, link, colour, text colour (same as HITS in popcorn.html). Pictures in h/ are the lab's own popcorn */
  const HITS=[["The Big Breakfast","Maple, bacon and pecans","maple.bacon","#f2a08a","#1d0a0c"],["The Villa","Truffle parmesan, olive oil","oil.truf","#17120f","#f4ede3"],["Cacio e Popcorn","Pecorino, black pepper","oil.pec","#ffcf1a","#1d0a0c"],["Candy Drop","Butter, M&amp;M's, pretzels","butter.mnm","#1f46e0","#fff"],["Buffalo Bill","Buffalo and blue cheese","buff.blue","#cfe0ea","#10244a"],["The Charcuterie","Hot honey, prosciutto","honey.board","#74122c","#ffe9d6"],["Smokehouse","Caramel and barbecue","caramel.bbq","#a92c08","#fff"],["Chicago Rules","Caramel and cheese","caramel.pec","#ffcf1a","#1d0a0c"],["Wing Night","Hot honey barbecue","honey.bbq","#a92c08","#fff"],["Big Dill","Butter and dill pickle","butter.pickle","#0f7d4e","#fff"],["Surf and Turf","Half charcuterie, half nori","honey.board,butter.nori","#0b5d4e","#f4ede3"],["The Truce","Half cheese, half M&amp;M's","butter.pec,caramel.mnm","#1f46e0","#fff"]];
  /* choc tops: name, what's on it, link, colour, text colour, kids mode ok (same as HITS in choctop.html). Pictures in h/ are the lab's own cones */
  const CT="assets/snacks/choctop/",TOPS=[["Around the Fire","S'mores: biscuit, toasted fluff","van.dark.smore","#ff6f1a","#1d0a0c",1],["Bedrock Breakfast","Bubblegum, Fruity Pebbles","bub.white.pebb","#00a3e0","#1d0a0c",1],["Lolly Scramble","Hokey pokey, Maltesers","hok.milk.malt","#d3121b","#fff",1],["Rocket Fuel","Choc orange, honeycomb","choc.jaf.hcmb","#ffb01f","#1d0a0c",1],["Iced VoVo","Raspberry, dark choc, coconut","rsb.dark.shred","#1b9aaa","#1d0a0c",1],["Slimed","Mint, dark choc, Oreo","mint.dark.oreo","#cfe0ea","#10244a",1],["Biscuit Tin","Cookies on cookies","cnc.ccs.cook","#5b3214","#fff",1],["Taste of Home","Mango, pistachio","mango.gold.pista","#5c7a12","#fff",1],["Unicorn Horn","Bubblegum, fruit loops","bub.white.loop","#7a1fa8","#fff",1],["Small Fry","Vanilla, M&amp;M's Minis","van.gold.mini","#ffd400","#1d0a0c",1],["Rocky Road Trip","Chocolate, marshmallows","choc.milk.marsh","#ff8fb1","#1d0a0c",0],["Six Degrees","Caramel, crispy bacon","car.pb.bacon","#f2a08a","#1d0a0c",0]];
  /* drinks: same shape (ready-made ones in refreshments.html). Pictures in h/ are the station's own cups, named by pour, flavour, mix-in and top */
  const RS="assets/snacks/drinks/",DRINKS=[["Vanilla Cloud","Iced latte, vanilla cold foam","latte.vanilla.nomix.fvan","#f0d9a8","#1d0a0c",0],["Passionfruit Pop","Lemonade, popping pearls","lemonade.pass.pearls.plain","#ffb01f","#1d0a0c",1],["Cherry Cola Spider","Cherry cola, a scoop","cola.cherry.nomix.scoop","#8e0c22","#fff",1],["Blue Steel","Blue heaven, lime, sherbet rim","slush.blue-lime.nomix.sherbet","#1f46e0","#fff",1],["Strawberries and Cream","Creaming soda, fresh strawberries","csoda.vanilla.strawb-sweet.fstraw","#ff9fb8","#3a0a16",1],["Peach Bubble Tea","Peach green tea, popping pearls","tea.peach.pearls.plain.green-cubes","#ffb27a","#1d0a0c",1],["Cookies and Cream Crush","Thickshake, choc top in it","thick.cookies-vanilla.nomix.choctop","#2b2b2b","#fff",1],["Dirty Cola","Cola, coconut, lime, cream","cola.coconut-lime.nomix.cream","#5fbf1f","#0f2a05",1],["Ginger Snap","Ginger beer, lime, mint","ginger.lime.nomix.mint","#2e8b4a","#fff",1],["Red Carpet Freeze","Blood orange, passionfruit","slush.bor-pass.nomix.whip","#b3001e","#fff",1],["Caramel Cloud","Cold brew, salted caramel foam","coldbrew.none.nomix.fcar","#8a4a0f","#fff",0],["Jelly Fizz","Blood orange soda, jelly cubes","sparkling.bor.jelly.lemon","#7a1fa8","#fff",1]];
  const vegOnly=()=>typeof DIET!=="undefined"&&DIET.veg;
  function build(){
    const sc=doc.getElementById("snackCounter");if(!sc||doc.getElementById("popLab"))return;
    const s=doc.createElement("section");s.id="popLab";s.className="pb";s.setAttribute("aria-labelledby","pbH");
    s.innerHTML=`<a class="pb-card" href="popcorn.html"><h3 id="pbH"><span>Popcorn</span> <span>Lab</span></h3><p>Pop it, pour it, season it. 126 mixes, each with a recipe and a film.</p><span class="pb-go">Start popping</span><img src="${A}heap.webp" alt="" width="1000" height="570" decoding="async"></a>
      <h3 class="pb-t">Big hits</h3><p class="pb-s">Tap one and it pops up ready made</p><div class="sl-rw"><ul class="pb-row"></ul><button type="button" class="sl-ar l" data-sl-step="-1" aria-label="Back along the row" hidden></button><button type="button" class="sl-ar r" data-sl-step="1" aria-label="More along the row"></button></div>`;
    sc.parentNode.insertBefore(s,sc);
    const c=doc.createElement("section");c.id="ctLab";c.className="pb ct";c.setAttribute("aria-labelledby","ctH");
    c.innerHTML=`<a class="pb-card" href="choctop.html"><h3 id="ctH"><span>Choc Top</span> <span>Lab</span></h3><p>Scoop it, dip it, top it. 12 ice creams, 11 shells, 22 toppings, and a film for every one.</p><span class="pb-go">Grab a cone</span><img src="${CT}cones.webp" alt="" width="1000" height="620" loading="lazy" decoding="async"></a>
      <h3 class="pb-t">Ready-made choc tops</h3><p class="pb-s">Tap one and watch it get made</p><div class="sl-rw"><ul class="pb-row" data-rail="ct"></ul><button type="button" class="sl-ar l" data-sl-step="-1" aria-label="Back along the row" hidden></button><button type="button" class="sl-ar r" data-sl-step="1" aria-label="More along the row"></button></div>`;
    sc.parentNode.insertBefore(c,sc);
    const r=doc.createElement("section");r.id="rsLab";r.className="pb rs";r.setAttribute("aria-labelledby","rsH");
    r.innerHTML=`<a class="pb-card" href="refreshments.html"><h3 id="rsH"><span>Refreshment</span> <span>Station</span></h3><p>Pour it, flavour it, top it. 256 drinks, from slushies to dirty sodas, and a film for every one.</p><span class="pb-go">Grab a cup</span><img src="${RS}cups.webp" alt="" width="1500" height="800" loading="lazy" decoding="async"></a>
      <h3 class="pb-t">Ready-made drinks</h3><p class="pb-s">Tap one and watch it get poured</p><div class="sl-rw"><ul class="pb-row" data-rail="rs"></ul><button type="button" class="sl-ar l" data-sl-step="-1" aria-label="Back along the row" hidden></button><button type="button" class="sl-ar r" data-sl-step="1" aria-label="More along the row"></button></div>`;
    sc.parentNode.insertBefore(r,sc);row();
    /* renderSnacks() runs when the diet switches change, so the row follows it */
    new MutationObserver(row).observe(sc,{childList:true});
  }
  let last=null;
  const kids=()=>typeof kidsMode!=="undefined"&&kidsMode;
  function row(){const v=vegOnly(),kd=kids(),key=v+"|"+kd;if(key===last)return;last=key;
    /* Kids mode: only the hits whose film is G or PG */
    doc.querySelector("#popLab .pb-row").innerHTML=HITS.filter(h=>(!v||!/board|bacon/.test(h[2]))&&(!kd||/^(butter\.mnm|maple\.bacon|oil\.pec)$/.test(h[2]))).map(([n,w,m,c,t])=>`<li><a href="popcorn.html?mix=${m}" style="--c:${c};--t:${t}"><img src="${A}h/${m.replace(/[.,]/g,"-")}.webp" alt="" width="400" height="300" loading="lazy" decoding="async"><span><b>${n}</b>${w}</span></a></li>`).join("");
    doc.querySelector("#ctLab .pb-row").innerHTML=TOPS.filter(h=>(!v||!/bacon|marsh/.test(h[2]))&&(!kd||h[5])).map(([n,w,m,c,t])=>`<li><a href="choctop.html?mix=${m}" style="--c:${c};--t:${t}"><img src="${CT}h/${m.replace(/\./g,"-")}.webp" alt="" width="400" height="300" loading="lazy" decoding="async"><span><b>${n}</b>${w}</span></a></li>`).join("");
    doc.querySelector("#rsLab .pb-row").innerHTML=DRINKS.filter(h=>(!v||!/jelly/.test(h[2]))&&(!kd||h[5])).map(([n,w,m,c,t])=>`<li><a href="refreshments.html?mix=${m}" style="--c:${c};--t:${t}"><img src="${RS}h/${m.split(".").slice(0,4).join("_")}.webp" alt="" width="400" height="300" loading="lazy" decoding="async"><span><b>${n}</b>${w}</span></a></li>`).join("")}
  const css=doc.createElement("style");css.textContent=`
.pb{margin:0 0 26px;scroll-margin-top:110px}
.pb-card{position:relative;display:block;overflow:hidden;border-radius:18px;background:#1f46e0;color:#fff;text-decoration:none;padding:24px 22px 0}
.pb-card h3{margin:0;font:400 clamp(60px,21.6vw,150px)/.98 Anton,Impact,sans-serif;text-transform:uppercase;letter-spacing:0;color:#fff}
.pb-card h3 span{display:block}
.pb-card p{margin:12px 0 18px;max-width:21em;font:400 18px/1.4 var(--f-body);color:#fff;text-wrap:pretty}
.pb-go{position:relative;z-index:2;display:inline-flex;align-items:center;min-height:56px;padding:0 28px;border-radius:28px;background:#f4ede3;color:#1d0a0c;font:400 25px/1 Anton,Impact,sans-serif}
.pb-card img{display:block;width:calc(100% + 44px);max-width:none;height:auto;margin:-26px -22px 0;transition:transform .5s cubic-bezier(.2,1.4,.4,1);transform-origin:50% 100%}
.pb-card:active img{transform:scale(1.04)}
.pb-t{margin:30px 0 0;font:400 28px/1.1 Anton,Impact,sans-serif;color:#f4ede3;letter-spacing:.01em;text-transform:none}
.pb-s{margin:4px 0 14px;font:400 16px/1.4 var(--f-body);color:#d9c6ac}
.pb-row{list-style:none;display:grid;grid-auto-flow:column;grid-auto-columns:min(46vw,200px);gap:12px;overflow-x:auto;overflow-y:hidden;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch;scroll-snap-type:x proximity;scrollbar-width:none;margin:0 -14px;padding:4px 14px;scroll-padding:0 14px}
.pb-row::-webkit-scrollbar{display:none}
.pb-row li{scroll-snap-align:start;min-width:0}
.pb-row a{display:flex;flex-direction:column-reverse;justify-content:space-between;height:100%;border-radius:14px;overflow:hidden;background:var(--c);color:var(--t);text-decoration:none;font:400 15px/1.25 var(--f-body)}
.pb-row img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;object-position:50% 100%}
.pb-row span{padding:12px 12px 2px}
.pb-row b{display:block;margin-bottom:3px;font:400 27px/1.08 Anton,Impact,sans-serif;letter-spacing:.01em}
.pb a:focus-visible{outline:3px solid #ffe3a1;outline-offset:3px}
#ctLab .pb-card{background:#e5127d}#ctLab .pb-card img{margin-top:-6px}
#rsLab .pb-card{background:#ffb01f;color:#1d0a0c}#rsLab .pb-card h3{color:#1d0a0c;font-size:clamp(40px,14.3vw,150px)}#rsLab .pb-card p{color:#1d0a0c}#rsLab .pb-go{background:#1d0a0c;color:#f4ede3}#rsLab .pb-card img{margin-top:10px}
@media (hover:hover){.pb-card:hover img{transform:scale(1.03)}}
@media (min-width:760px){.pb-card{padding:34px 40px 0}.pb-card h3{font-size:clamp(100px,14.5vw,190px)}.pb-card h3 span{display:inline}.pb-card img{width:calc(100% + 80px);height:330px;object-fit:cover;object-position:50% 0;margin:-60px -40px 0}.pb-row{grid-auto-columns:200px}#ctLab .pb-card img{height:450px;margin-top:-120px}#rsLab .pb-card h3{font-size:clamp(70px,10.4vw,150px)}#rsLab .pb-card img{height:450px;margin-top:-60px}.pb-t{font-size:34px}}
@media (prefers-reduced-motion:reduce){.pb-card img{transition:none}}
`;doc.head.appendChild(css);
  /* async, like candy-cine.js: up as soon as the page is parsed */
  if(doc.getElementById("snackCounter"))build();else doc.addEventListener("readystatechange",build,{once:true});
})();
