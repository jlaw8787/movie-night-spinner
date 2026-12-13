/* Candy bar stage (cinematic upgrade, step 7).
   A dark stage like the landing: a giant CANDY behind a floating popcorn box, an outline BAR over the top,
   tonight's snacks floating either side, all lit in tonight's film colour.
   Spin a film hands off to the wheel; Browse the counter opens the whole counter in place.
   Everything under it (price board, combos, glass case, tray, counter) is drawn by renderSnacks() in app.js. */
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
      <div class="kb-float" aria-hidden="true"><span class="kb-side a"></span><img class="kb-pop" src="assets/hero/popcorn.webp" alt="" width="500" height="625" decoding="async"><span class="kb-side b"></span></div>
      <div class="kb-big line" aria-hidden="true">BAR</div>
      <div class="kb-fade" aria-hidden="true"></div>
      <div class="kb-copy"><p class="kb-kick" id="kbKick"></p><h2 class="kb-h" id="kbH">The candy bar</h2><p class="kb-line" id="kbLine"></p>
        <div class="kb-actions"><button type="button" class="cine-btn gold" id="kbSpin"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3v9l6 4"/></svg>Spin a film</button><button type="button" class="cine-btn ghost" id="kbBrowse">Browse the counter</button></div></div>`;
    view.insertBefore(st,view.firstChild);
    view.classList.add("kb-on");

    $("kbSpin").onclick=()=>{
      if(typeof goView==="function")goView("wheel");
      setTimeout(()=>{const b=$("spin");if(b&&!b.disabled)b.click()},RM?60:700);
    };
    $("kbBrowse").onclick=()=>{
      const more=sc.querySelector("[data-sc-all]");
      if(more&&more.getAttribute("aria-expanded")!=="true")more.click();
      setTimeout(()=>{const t=$("scAll")||sc;if(typeof toEl==="function")toEl(t);else t.scrollIntoView({behavior:RM?"auto":"smooth"});
        const c=t.querySelector("[data-sc-cat][aria-pressed=true]");if(c)c.focus({preventScroll:true})},40);
    };

    /* renderSnacks() redraws the counter every time the film or the tray changes, so the stage follows it */
    new MutationObserver(()=>{clearTimeout(update.t);update.t=setTimeout(update,30)}).observe(sc,{childList:true});
    fetch("data/cine.json").then(r=>r.ok?r.json():null).catch(()=>null).then(p=>{palette=p||{};lastKey="";update()});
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
    const f=film(),key=(f?fid(f):"")+"|"+(palette?1:0);
    const g=f&&palette&&palette[fid(f)]&&typeof window.cineGlowOf==="function"?window.cineGlowOf(palette[fid(f)].g):BRASS;
    $("viewCrave").style.setProperty("--kg",g);
    if(key===lastKey)return;lastKey=key;
    const T=f?esc(f.title):"";
    $("kbKick").textContent=f?`Now showing: ${f.title}`:"Nothing showing yet";
    $("kbH").innerHTML=f?`Snacks for <span>${T}</span>`:"Popcorn's on";
    $("kbLine").textContent=f?`Three combos made up for the film, at ${f.year} prices. Add one and it goes on the prep sheet and shopping list.`
      :"Choc tops, slushies and the whole counter. Spin a film and we make up three combos to match it.";
    const [a,b]=sides(f),pic=(x,el)=>{el.innerHTML=x?`<img src="${esc(x.img)}" alt="" width="200" height="200" loading="lazy" decoding="async">`:""};
    pic(a,st.querySelector(".kb-side.a"));pic(b,st.querySelector(".kb-side.b"));
  }

  if(doc.readyState==="loading")doc.addEventListener("DOMContentLoaded",build);else build();
})();
