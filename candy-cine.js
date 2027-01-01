/* Candy bar stage (cinematic upgrade, step 7).
   A dark stage like the landing: a giant CANDY behind a floating popcorn box, an outline BAR over the top,
   tonight's snacks floating either side, all lit in tonight's film colour.
   Popcorn Lab, Choc Top Lab and Refreshment Station open the labs (popcorn.html, choctop.html, refreshments.html); See the recipes scrolls to them.
   Everything under it (the Snack Lab) is drawn by snack-lab.js. */
(function(){
  "use strict";
  const doc=document,$=id=>doc.getElementById(id);
  const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const fid=f=>f.id||`${f.title} (${f.year})`;
  const BRASS="217,164,65";
  let palette=null,lastKey="";

  function build(){
    const view=$("viewCrave"),sc=$("snackCounter");if(!view||!sc||$("kbStage"))return;
    const st=doc.createElement("div");st.className="kb-stage";st.id="kbStage";
    st.innerHTML=`<div class="kb-glow" aria-hidden="true"></div><div class="cine-grain" aria-hidden="true"></div>
      <div class="kb-big" aria-hidden="true">CANDY</div>
      <div class="kb-float" aria-hidden="true"><span class="kb-side a"></span><img class="kb-pop" src="assets/hero/popcorn-bucket.webp" alt="" width="676" height="780" decoding="async"><span class="kb-side b"></span></div>
      <div class="kb-big line" aria-hidden="true">BAR</div>
      <div class="kb-fade" aria-hidden="true"></div>
      <div class="kb-copy"><p class="kb-kick" id="kbKick"></p><h2 class="kb-h" id="kbH">The candy bar</h2><p class="kb-line" id="kbLine"></p>
        <div class="kb-actions"><a class="cine-btn gold" href="popcorn.html" style="text-decoration:none">Popcorn Lab</a><a class="cine-btn gold" href="choctop.html" style="text-decoration:none">Choc Top Lab</a><a class="cine-btn gold" href="refreshments.html" style="text-decoration:none">Refreshment Station</a><button type="button" class="cine-btn ghost" id="kbBrowse">See the recipes</button></div></div><a class="kb-cr" href="https://unsplash.com/photos/spilled-popcorn-bucket-on-a-dark-movie-theater-floor-0JKnQPebXSw" target="_blank" rel="noopener">Andrii Solok, Unsplash</a>`;
    view.insertBefore(st,view.firstChild);
    view.classList.add("kb-on");

    $("kbBrowse").onclick=()=>{if(typeof toEl==="function")toEl(sc);else sc.scrollIntoView({behavior:RM?"auto":"smooth"})};

    /* renderSnacks() redraws the counter every time the film or the tray changes, so the stage follows it */
    new MutationObserver(()=>{clearTimeout(update.t);update.t=setTimeout(update,30)}).observe(sc,{childList:true});
    (doc.readyState==="complete"?Promise.resolve():new Promise(r=>addEventListener("load",r))).then(()=>fetch("data/cine.json")).then(r=>r.ok?r.json():null).catch(()=>null).then(p=>{palette=p||{};lastKey="";update()});
    update();
  }

  function film(){try{return typeof snackFilm==="function"?snackFilm():null}catch(e){return null}}

  /* two snacks to float either side of the popcorn: tonight's first combo, or the counter's best sellers */
  function sides(f){
    const by=typeof SNACK_BY==="function"?SNACK_BY():{};let ids=[];
    try{if(f&&typeof snackCombos==="function"){const c=snackCombos(f)[0];if(c)ids=c.ids.filter(id=>!/popcorn/.test(id))}}catch(e){}
    ids=[...ids,"choc-tops","slushies","spider","hot-chips"].filter((id,i,a)=>a.indexOf(id)===i&&by[id]&&by[id].img);
    return ids.slice(0,2).map(id=>by[id]);
  }

  function update(){
    const st=$("kbStage");if(!st)return;
    const f=film(),n=(window.SNACKS||[]).filter(x=>x.kind==="make"&&x.img).length||30,key=(f?fid(f):"")+"|"+(palette?1:0)+"|"+n+"|"+(typeof SNACK_BY==="function");
    const g=f&&palette&&palette[fid(f)]&&typeof window.cineGlowOf==="function"?window.cineGlowOf(palette[fid(f)].g):BRASS;
    $("viewCrave").style.setProperty("--kg",g);
    if(key===lastKey)return;lastKey=key;
    const T=f?esc(f.title):"";
    $("kbKick").textContent=f?`Now showing: ${f.title}`:"The snack lab";
    $("kbH").innerHTML=f?`Snacks for <span>${T}</span>`:"Make something good";
    $("kbLine").textContent=`126 popcorn mixes, 264 choc tops, 256 drinks and ${n} snack recipes, right down to a skewer named after a Rita Hayworth film.`;
    const [a,b]=sides(f),pic=(x,el)=>{el.innerHTML=x?`<img src="${esc(x.img)}" alt="" width="200" height="200" loading="lazy" decoding="async">`:""};
    pic(a,st.querySelector(".kb-side.a"));pic(b,st.querySelector(".kb-side.b"));
  }

  /* loads async, so it draws as soon as the page is parsed and never waits for the rest of the site */
  if($("snackCounter"))build();else doc.addEventListener("readystatechange",build,{once:true});
})();
