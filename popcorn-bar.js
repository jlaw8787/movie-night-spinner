/* Popcorn Lab in the Candy bar: the big card and the Big hits row at the top, straight under the stage.
   The lab itself is its own page, popcorn.html. This file only draws the way in, so app.js and snack-lab.js stay as they are. */
(function(){
  "use strict";
  const doc=document,A="assets/snacks/popcorn/";
  /* name, what's on it, link, photo, colour, text colour (same as HITS in popcorn.html) */
  const HITS=[["Buffalo Bill","Buffalo and blue cheese","buff.blue","blue","#cfe0ea","#10244a"],["The Charcuterie","Hot honey, prosciutto","honey.board","board","#74122c","#ffe9d6"],["Smokehouse","Caramel and barbecue","caramel.bbq","bbq","#a92c08","#fff"],["Chicago Rules","Caramel and cheese","caramel.pec","pec","#ffcf1a","#1d0a0c"],["Big Dill","Butter and dill pickle","butter.pickle","pickle","#14905c","#fff"],["Candy Drop","Butter, M&amp;M's, pretzels","butter.mnm","mnm","#1f46e0","#fff"],["Wing Night","Hot honey barbecue","honey.bbq","honey","#a92c08","#fff"],["Surf and Turf","Half charcuterie, half nori","honey.board,butter.nori","nori","#0b5d4e","#f4ede3"],["The Truce","Half cheese, half M&amp;M's","butter.pec,caramel.mnm","caramel","#c8680f","#fff"]];
  const vegOnly=()=>typeof DIET!=="undefined"&&DIET.veg;
  function build(){
    const sc=doc.getElementById("snackCounter");if(!sc||doc.getElementById("popLab"))return;
    const s=doc.createElement("section");s.id="popLab";s.className="pb";s.setAttribute("aria-labelledby","pbH");
    s.innerHTML=`<a class="pb-card" href="popcorn.html"><h3 id="pbH"><span>Popcorn</span> <span>Lab</span></h3><p>Pop it, pour it, season it. 117 mixes, and every one comes with a film.</p><span class="pb-go">Start popping</span><img src="${A}heap.webp" alt="" width="1000" height="640" decoding="async"></a>
      <h3 class="pb-t">Big hits</h3><p class="pb-s">Tap one and it pops up ready made</p><ul class="pb-row"></ul>`;
    sc.parentNode.insertBefore(s,sc);row();
    /* renderSnacks() runs when the diet switches change, so the row follows it */
    new MutationObserver(row).observe(sc,{childList:true});
  }
  let last=null;
  function row(){const v=vegOnly();if(v===last)return;last=v;
    doc.querySelector("#popLab .pb-row").innerHTML=HITS.filter(h=>!v||!/board/.test(h[2])).map(([n,w,m,p,c,t])=>`<li><a href="popcorn.html?mix=${m}" style="--c:${c};--t:${t}"><img src="${A}t/${p}.webp" alt="" width="400" height="264" loading="lazy" decoding="async"><span><b>${n}</b>${w}</span></a></li>`).join("")}
  const css=doc.createElement("style");css.textContent=`
.pb{margin:0 0 34px;scroll-margin-top:110px}
.pb-card{position:relative;display:block;overflow:hidden;border-radius:18px;background:#1f46e0;color:#fff;text-decoration:none;padding:24px 22px 0}
.pb-card h3{margin:0;font:400 clamp(60px,21.6vw,150px)/.98 Anton,Impact,sans-serif;text-transform:uppercase;letter-spacing:0;color:#fff}
.pb-card h3 span{display:block}
.pb-card p{margin:12px 0 18px;max-width:21em;font:400 18px/1.4 var(--f-body);color:#fff;text-wrap:pretty}
.pb-go{position:relative;z-index:2;display:inline-flex;align-items:center;min-height:56px;padding:0 28px;border-radius:28px;background:#f4ede3;color:#1d0a0c;font:400 25px/1 Anton,Impact,sans-serif}
.pb-card img{display:block;width:calc(100% + 44px);max-width:none;height:auto;margin:-26px -22px 0;transition:transform .5s cubic-bezier(.2,1.4,.4,1);transform-origin:50% 100%}
.pb-card:active img{transform:scale(1.04)}
.pb-t{margin:30px 0 0;font:400 28px/1.1 Anton,Impact,sans-serif;color:#f4ede3;letter-spacing:.01em;text-transform:none}
.pb-s{margin:4px 0 14px;font:400 16px/1.4 var(--f-body);color:#d9c6ac}
.pb-row{list-style:none;display:grid;grid-auto-flow:column;grid-auto-columns:min(46vw,200px);gap:12px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:none;margin:0 -14px;padding:4px 14px;scroll-padding:0 14px}
.pb-row::-webkit-scrollbar{display:none}
.pb-row li{scroll-snap-align:start;min-width:0}
.pb-row a{display:flex;flex-direction:column;height:100%;border-radius:14px;overflow:hidden;background:var(--c);color:var(--t);text-decoration:none;font:400 15px/1.25 var(--f-body)}
.pb-row img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover}
.pb-row span{padding:10px 12px 14px}
.pb-row b{display:block;margin-bottom:3px;font:400 23px/1.08 Anton,Impact,sans-serif;letter-spacing:.01em}
.pb a:focus-visible{outline:3px solid #ffe3a1;outline-offset:3px}
@media (hover:hover){.pb-card:hover img{transform:scale(1.03)}}
@media (min-width:760px){.pb-card{padding:34px 40px 0}.pb-card h3{font-size:clamp(100px,14.5vw,190px)}.pb-card h3 span{display:inline}.pb-card img{width:calc(100% + 80px);height:330px;object-fit:cover;object-position:50% 0;margin:-60px -40px 0}.pb-row{grid-auto-columns:200px}.pb-t{font-size:34px}}
@media (prefers-reduced-motion:reduce){.pb-card img{transition:none}}
`;doc.head.appendChild(css);
  build();
})();
