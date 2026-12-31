/* Cinema landing (cinematic upgrade, step 1).
   A dark stage on the Box office view: one glow per film, a giant title behind a floating poster,
   an outline title over the top, swipe to change the film. The wheel, menus and everything under it
   are unchanged; this only sits on top and hands off to spin() and openFilm(). */
(function(){
  "use strict";
  const doc=document,$=id=>doc.getElementById(id);
  const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  const STOP=new Set(["the","a","an","of","and","in","on","to","at","for","with","part","ii","iii","iv","vol","from","my","i","is","it","who","what","me"]);
  const fid=f=>f.id||`${f.title} (${f.year})`;
  const fpath=f=>{try{if(typeof filmFile==="function")return filmFile(f)}catch(e){}return "data/film/"+fid(f).toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"")+".json"};
  const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));

  /* the one big word: the longest word that isn't filler, so Back to the Future reads FUTURE */
  function bigWord(t){
    const w=String(t).replace(/[:.,!?]/g," ").split(/\s+/).filter(Boolean);
    const keep=w.filter(x=>!STOP.has(x.toLowerCase())&&!/^\d+$/.test(x));
    const pool=keep.length?keep:w;let best=pool[0]||t;
    pool.forEach(x=>{if(x.replace(/[^A-Za-z]/g,"").length>best.replace(/[^A-Za-z]/g,"").length)best=x});
    best=best.replace(/'s$/i,"");
    const whole=String(t).replace(/[:.,!?]/g,"").trim();
    if(best.replace(/[^A-Za-z]/g,"").length<6&&whole.length<=16)best=whole;
    return best.toUpperCase();
  }
  /* fit the big word: about 1.15 screens wide on a phone, capped so short titles don't blow up on desktop */
  function bigFit(w,cap){const n=Math.max(3,String(w).length);return `font-size:min(${cap}px,${Math.min(34,94/(n*.5)).toFixed(1)}vw)`}
  /* measure and fit: the word fills about 94% of its own frame (the header is narrower than the screen on desktop),
     and short words can grow past the normal cap so they still show either side of the poster */
  function fitBig(el,cap,frame){
    const box=frame||el.offsetParent||el.parentNode;if(!box||!box.clientWidth||!el.textContent)return;
    const len=el.textContent.replace(/\s/g,"").length,top=len<=4?Math.round(cap*1.35):cap;
    el.style.removeProperty("letter-spacing");el.style.removeProperty("padding-left");
    el.style.fontSize=top+"px";const w=el.scrollWidth,t=box.clientWidth*.94;
    if(w>t)el.style.fontSize=Math.max(36,Math.floor(top*t/w))+"px";
    /* a tiny word like IT can end up no wider than the poster and hide behind it: spread the letters
       so they show either side (important, so the drop-in letter spacing can't undo it) */
    const po=el.parentNode&&el.parentNode.querySelector(".cine-poster:not([hidden]),.crv-poster:not([hidden])");
    if(po&&len>1){const pw=po.getBoundingClientRect().width,want=Math.min(t,pw*1.7),w2=el.scrollWidth,ls=Math.round((want-w2)/(len-1));
      if(pw&&ls>2){el.style.setProperty("letter-spacing",ls+"px","important");el.style.paddingLeft=ls+"px"}}
    /* film header: the poster and printed menu sit just under the big word so the whole word reads */
    if(el.classList.contains("ch-big")&&!el.classList.contains("line")){const h=el.closest(".cine-head");if(h){h.style.setProperty("--bigH",parseFloat(el.style.fontSize)+"px");fitHero(h)}}
  }
  /* the header is as tall as the poster and printed menu need, no dead space under a wide menu, no cut-off tall one */
  function fitHero(h){
    const hero=h&&h.querySelector(".ch-hero");if(!hero||h.hidden)return;
    const top=hero.getBoundingClientRect().top;let low=0;
    h.querySelectorAll(".ch-poster:not([hidden]) img,.ch-menu:not([hidden]) img").forEach(i=>{if(i.complete&&i.naturalWidth){const b=i.getBoundingClientRect().bottom-top;if(b>low)low=b}});
    if(low>0)hero.style.height=Math.min(Math.round(low+22),parseFloat(getComputedStyle(h).getPropertyValue("--bigH")||120)*.86+440)+"px";
  }
  function fitAll(){
    doc.querySelectorAll(".cine-big").forEach(b=>fitBig(b,300,cine));
    doc.querySelectorAll(".crv-big").forEach(b=>fitBig(b,300,rv));
    doc.querySelectorAll(".ch-big").forEach(b=>fitBig(b,210));
  }
  let fitT=0;addEventListener("resize",()=>{clearTimeout(fitT);fitT=setTimeout(fitAll,120)});
  /* the drop-in animation runs with wide letter spacing, so measure again once it has landed */
  doc.addEventListener("animationend",e=>{const t=e.target;if(!t||!t.classList)return;
    if(t.classList.contains("ch-big"))fitBig(t,210);else if(t.classList.contains("crv-big"))fitBig(t,300,rv);else if(t.classList.contains("cine-big"))fitBig(t,300,cine)},true);
  if(doc.fonts&&doc.fonts.ready)doc.fonts.ready.then(()=>setTimeout(fitAll,50));
  /* Anton can arrive after fonts.ready has already settled, so measure again when it lands */
  if(doc.fonts&&doc.fonts.addEventListener)doc.fonts.addEventListener("loadingdone",()=>{clearTimeout(fitT);fitT=setTimeout(fitAll,60)});

  /* glow from the film's palette accent, lifted so it reads on a dark stage */
  function glowOf(hex){
    const m=/^#?([0-9a-f]{6})$/i.exec(hex||"");if(!m)return"232,176,74";
    let r=parseInt(m[1].slice(0,2),16)/255,g=parseInt(m[1].slice(2,4),16)/255,b=parseInt(m[1].slice(4,6),16)/255;
    const mx=Math.max(r,g,b),mn=Math.min(r,g,b);let h=0,s=0,l=(mx+mn)/2;
    if(mx!==mn){const d=mx-mn;s=l>.5?d/(2-mx-mn):d/(mx+mn);h=mx===r?(g-b)/d+(g<b?6:0):mx===g?(b-r)/d+2:(r-g)/d+4;h/=6}
    if(s<.12)return"232,176,74";
    s=Math.max(s,.6);l=Math.min(Math.max(l,.52),.62);
    const q=l<.5?l*(1+s):l+s-l*s,p=2*l-q,hue=t=>{t<0&&(t+=1);t>1&&(t-=1);return t<1/6?p+(q-p)*6*t:t<.5?q:t<2/3?p+(q-p)*(2/3-t)*6:p};
    return [hue(h+1/3),hue(h),hue(h-1/3)].map(v=>Math.round(v*255)).join(",");
  }

  /* shared with the candy bar stage, so it glows in the same colour as the film */
  window.cineGlowOf=glowOf;

  function poster(f){const p=typeof TMDB_POSTERS!=="undefined"&&TMDB_POSTERS[fid(f)];return p?"https://image.tmdb.org/t/p/w500"+p:""}

  function seasonNow(){try{return typeof bigSeason==="function"?bigSeason():null}catch(e){return null}}

  /* tonight's line-up: the film you last locked in (if any) up front, then eight picked fresh each day */
  function lineup(){
    const all=(typeof FILMS!=="undefined"?FILMS:[]).filter(f=>poster(f)&&(typeof wheelFilm!=="function"||wheelFilm(f))&&(!(typeof kidsMode!=="undefined"&&kidsMode)||typeof isKidSafe!=="function"||isKidSafe(f)));
    const d=new Date(),seed0=d.getFullYear()*1000+Math.floor((d-new Date(d.getFullYear(),0,0))/864e5);
    let s=seed0;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
    const out=[],seen=new Set();
    /* the film dressed behind the curtain on a first visit is nobody's pick, so it never takes the first spot */
    const cur=typeof current!=="undefined"&&!doc.body.classList.contains("staged")&&current;if(cur&&poster(cur)){out.push(cur);seen.add(fid(cur))}
    /* close to a big day (Christmas, Easter, Halloween and so on) half the line-up comes off that shelf, first in line */
    try{const w=typeof weekPick==="function"&&weekPick();if(w&&poster(w)&&!seen.has(fid(w))){seen.add(fid(w));w._season="This week's";out.push(w)}}catch(e){}
    const S=seasonNow();if(S){const pool=all.filter(f=>S.ids.has(fid(f))),n=out.length+4;let g=0;while(out.length<n&&g++<200&&pool.length){const f=pool[Math.floor(rnd()*pool.length)];if(!seen.has(fid(f))){seen.add(fid(f));f._season=S.name;out.push(f)}}}
    let guard=0;while(out.length<8&&guard++<500&&all.length){const f=all[Math.floor(rnd()*all.length)];if(!seen.has(fid(f))){seen.add(fid(f));out.push(f)}}
    return out;
  }

  let films=[],at=0,palette=null,slides=[],dots=[],built=false;
  const cine=doc.createElement("section");
  cine.className="cine";cine.id="cine";cine.setAttribute("aria-label","Now showing");cine.setAttribute("aria-roledescription","carousel");
  cine.innerHTML=`<div class="cine-glow" aria-hidden="true"></div><div class="cine-grain" aria-hidden="true"></div>
  <div class="cine-brand"><img src="assets/app/reel-dinner-logo.webp" alt="" width="40" height="40"><span>Reel Dinner</span></div>
  <div class="cine-meta"><span>Now showing</span><span id="cineCount"></span></div>
  <div class="cine-track" id="cineTrack" tabindex="0" role="group" aria-label="Films, swipe or use the arrow keys"></div>
  <div class="cine-actions"><button type="button" class="cine-btn gold" id="cineSpin"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3v9l6 4"/></svg>Spin the wheel</button><button type="button" class="cine-btn ghost" id="cineMenu">See the menu</button></div>
  <div class="cine-dots" id="cineDots" role="tablist" aria-label="Films"></div>
  <button type="button" class="cine-down" id="cineDown" aria-label="Down to the box office"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>`;

  function setGlow(i){const f=films[i];if(!f)return;cine.style.setProperty("--cg",f._g)}

  function fillLine(f,el){
    if(f._line!==undefined){el.textContent=f._line;return}
    fetch(fpath(f)).then(r=>r.ok?r.json():null).then(j=>{f._line=(j&&(j.T||j.D))||"";el.textContent=f._line}).catch(()=>{f._line=""});
  }

  function build(){
    films=lineup();if(!films.length)return;built=true;
    films.forEach(f=>{f._big=bigWord(f.title);const p=palette&&palette[fid(f)];f._g=glowOf(p&&p.g)});
    const track=$("cineTrack");
    track.innerHTML=films.map((f,i)=>`<section class="cine-slide${f.title.length>24?" long":""}" role="group" aria-roledescription="slide" aria-label="${i+1} of ${films.length}: ${esc(f.title)}" style="--g:${f._g}">
      <div class="cine-scene"><div class="cine-big" aria-hidden="true" style="${bigFit(f._big,300)}">${esc(f._big)}</div><div class="cine-poster"><img crossorigin="anonymous" src="${esc(poster(f))}" alt="${esc(f.title)} poster" ${i>1?'loading="lazy"':""} decoding="async"></div><div class="cine-big line" aria-hidden="true" style="${bigFit(f._big,300)}">${esc(f._big)}</div></div><div class="cine-fade" aria-hidden="true"></div>
      <div class="cine-copy"><div class="cine-kick">${i===0&&typeof current!=="undefined"&&current===f?"Your feature":f._season?esc(f._season)+" pick":"Tonight's pick"} &middot; ${esc(f.year)}</div><h2>${esc(f.title)}</h2><p class="cine-line"></p></div></section>`).join("");
    slides=[...track.children];
    $("cineDots").innerHTML=films.map((f,i)=>`<button type="button" class="cine-dot" role="tab" aria-label="${esc(f.title)}" data-i="${i}"></button>`).join("");
    dots=[...$("cineDots").children];
    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)setActive(slides.indexOf(e.target))}),{root:track,threshold:.6});
    slides.forEach(s=>io.observe(s));
    dots.forEach(d=>d.onclick=()=>slideTo(+d.dataset.i));
    setActive(0);
    requestAnimationFrame(()=>slides.forEach(sl=>sl.querySelectorAll(".cine-big").forEach(b=>fitBig(b,300,cine))));
  }

  function setActive(i){
    if(i<0)return;at=i;
    slides.forEach((s,k)=>s.classList.toggle("on",k===i));
    dots.forEach((d,k)=>{d.classList.toggle("on",k===i);d.setAttribute("aria-selected",String(k===i))});
    $("cineCount").textContent=String(i+1).padStart(2,"0")+" / "+String(films.length).padStart(2,"0");
    setGlow(i);fillLine(films[i],slides[i].querySelector(".cine-line"));
    if(slides[i+1])fillLine(films[i+1],slides[i+1].querySelector(".cine-line"));
  }
  function slideTo(i){const t=$("cineTrack");i=(i+films.length)%films.length;t.scrollTo({left:i*t.clientWidth,behavior:RM?"auto":"smooth"})}

  function toWheel(then){
    const w=$("viewWheel")||$("spin");if(!w){then&&then();return}
    const y=w.getBoundingClientRect().top+scrollY-((doc.querySelector(".top")||{}).offsetHeight||0)-8;
    scrollTo({top:y,behavior:RM?"auto":"smooth"});if(then)setTimeout(then,RM?50:650);
  }

  function wire(){
    $("cineSpin").onclick=()=>toWheel(()=>{const b=$("spin");if(b&&!b.disabled)b.click()});
    $("cineMenu").onclick=()=>{const f=films[at];if(f&&typeof openFilm==="function"){openFilm(f);if(typeof seeWholeMenu==="function")seeWholeMenu(f,$("cineMenu"))}};
    $("cineDown").onclick=()=>toWheel();
    cine.addEventListener("keydown",e=>{if(e.key==="ArrowRight"){e.preventDefault();slideTo(at+1)}else if(e.key==="ArrowLeft"){e.preventDefault();slideTo(at-1)}});
    if(!RM)addEventListener("pointermove",e=>{if(e.pointerType!=="mouse"||!slides[at])return;const r=cine.getBoundingClientRect();if(e.clientY>r.bottom)return;
      const x=e.clientX/innerWidth-.5,y=(e.clientY-r.top)/r.height-.5,s=slides[at];
      s.querySelector(".cine-poster img").style.translate=`${x*-18}px ${y*-12}px`;s.querySelectorAll(".cine-big").forEach(b=>b.style.marginLeft=(x*30)+"px")},{passive:true});
  }


  /* ===== Step 2: the wheel reveal. When the real wheel lands, the lights drop and tonight's film takes the stage.
     The wheel, menu build, countdown and curtains all still run underneath; this only sits over the top. ===== */
  const rv=doc.createElement("div");
  rv.className="cine-reveal";rv.id="cineReveal";rv.hidden=true;
  rv.setAttribute("role","dialog");rv.setAttribute("aria-modal","true");rv.setAttribute("aria-labelledby","crvTitle");
  rv.innerHTML=`<div class="crv-glow" aria-hidden="true"></div><div class="cine-grain" aria-hidden="true"></div>
  <div class="crv-bulbs" aria-hidden="true">${"<i></i>".repeat(9)}</div>
  <div class="crv-top"><div class="crv-head">The wheel has spoken</div><div class="crv-sub">Tonight's feature</div></div>
  <div class="crv-scene"><div class="crv-big" aria-hidden="true"></div><div class="crv-poster"><img crossorigin="anonymous" alt=""></div><div class="crv-big line" aria-hidden="true"></div></div>
  <div class="crv-copy"><h2 id="crvTitle"></h2><p class="crv-line"></p></div>
  <div class="crv-actions"><button type="button" class="cine-btn gold" id="crvOpen">Open tonight's menu</button><button type="button" class="cine-btn ghost" id="crvAgain">Spin again</button></div>`;
  let forced=false,lastFocus=null;

  function showReveal(f){
    if(!f)return;
    const g=glowOf(palette&&palette[fid(f)]&&palette[fid(f)].g),big=bigWord(f.title);
    rv.style.setProperty("--rg",g);
    rv.querySelectorAll(".crv-big").forEach(b=>{b.textContent=big;b.setAttribute("style",bigFit(big,300))});
    const im=rv.querySelector(".crv-poster img"),src=poster(f);im.src=src;im.alt=f.title+" poster";rv.querySelector(".crv-poster").hidden=!src;
    $("crvTitle").textContent=f.title;
    const ln=rv.querySelector(".crv-line");ln.textContent=f.year;
    fetch(fpath(f)).then(r=>r.ok?r.json():null).then(j=>{const t=j&&(j.T||"");ln.textContent=t?f.year+". "+t:f.year}).catch(()=>{});
    lastFocus=doc.activeElement;rv.hidden=false;rv.querySelectorAll(".crv-big").forEach(b=>fitBig(b,300,rv));rv.classList.remove("landed");void rv.offsetWidth;rv.classList.add("landed");
    doc.documentElement.classList.add("crv-open");
    [...doc.body.children].forEach(el=>{if(el!==rv&&!el.inert&&el.tagName!=="SCRIPT"){el.inert=true;el.dataset.crvInert="1"}});
    /* the app moves focus to the menu about now too, so land ours after it */
    $("crvOpen").focus({preventScroll:true});setTimeout(()=>{if(!rv.hidden&&!rv.contains(doc.activeElement))$("crvOpen").focus({preventScroll:true})},RM?60:950);
  }
  function hideReveal(){if(rv.hidden)return;rv.hidden=true;rv.classList.remove("landed");doc.documentElement.classList.remove("crv-open");
    doc.querySelectorAll("[data-crv-inert]").forEach(el=>{el.inert=false;delete el.dataset.crvInert});
    const back=lastFocus&&lastFocus.focus&&lastFocus!==doc.body&&lastFocus.isConnected?lastFocus:$("spin");if(back)try{back.focus({preventScroll:true})}catch(e){}}

  function wireReveal(){
    doc.body.appendChild(rv);
    $("crvOpen").onclick=()=>{hideReveal();if(typeof seeWholeMenu==="function"){let f=null;try{f=current}catch(e){}seeWholeMenu(f,$("cineHead"))}setTimeout(()=>{const h=$("cineHead"),t=h&&!h.hidden?h:($("easel")||$("theatre"));if(t){const y=t.getBoundingClientRect().top+scrollY-((doc.querySelector(".top")||{}).offsetHeight||0)-8;scrollTo({top:Math.max(0,y),behavior:RM?"auto":"smooth"})}},80)};
    $("crvAgain").onclick=()=>{hideReveal();toWheel(()=>{const b=$("spin");if(b&&!b.disabled)b.click();else setTimeout(()=>{const c=$("spin");if(c&&!c.disabled)c.click()},1500)})};
    doc.addEventListener("focusin",e=>{if(!rv.hidden&&!rv.contains(e.target))$("crvOpen").focus({preventScroll:true})});
    rv.addEventListener("keydown",e=>{if(e.key==="Escape"){e.preventDefault();hideReveal()}
      if(e.key==="Tab"){const fs=[$("crvOpen"),$("crvAgain")],i=fs.indexOf(doc.activeElement);e.preventDefault();fs[(i+(e.shiftKey?-1:1)+fs.length)%fs.length].focus()}});
    /* watch the real wheel: note Match night's forced spins at the start (they have their own reveal), show ours when it lands */
    let was="";
    new MutationObserver(()=>{const c=doc.body.className;
      if(/\bspinning\b/.test(c)&&!/\bspinning\b/.test(was))forced=!!window.spinForce;
      if(/\bwinner\b/.test(c)&&!/\bwinner\b/.test(was)&&!forced){
        let f=null;try{f=(typeof wedges!=="undefined"&&typeof winner!=="undefined"&&winner>=0)?wedges[winner]:null}catch(e){}
        if(f)setTimeout(()=>showReveal(f),RM?0:350);
      }
      was=c}).observe(doc.body,{attributes:true,attributeFilter:["class"]});
  }


  /* ===== Step 3: film page header. Whatever film the menu is showing gets a cinematic header above it:
     a still behind, the giant title, the poster and the printed menu floating, then the cue and the numbers.
     The menu, tabs, prep sheet and shopping list below are untouched. ===== */
  const head=doc.createElement("section");
  head.className="cine-head";head.id="cineHead";head.hidden=true;head.setAttribute("aria-label","Tonight's film");
  head.innerHTML=`<div class="ch-hero"><img class="ch-still" crossorigin="anonymous" alt="" decoding="async"><div class="ch-shade" aria-hidden="true"></div>
    <div class="ch-big" aria-hidden="true"></div><div class="ch-poster"><img crossorigin="anonymous" alt="" decoding="async"></div>
    <button type="button" class="ch-menu" aria-label="Read the printed menu"><img alt="" decoding="async"></button><div class="ch-big line" aria-hidden="true"></div></div>
  <div class="ch-body"><div class="ch-kick"></div><h2 class="ch-title"></h2><p class="ch-tag"></p>
    <div class="ch-cue"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg><div><span class="ch-cue-k">Tonight's cue</span><span class="ch-cue-t"></span></div></div>
    <div class="ch-stats"><button type="button" class="ch-st" data-go="menu"><b class="ch-n"></b><span>On the menu</span><i aria-hidden="true">See it</i></button><button type="button" class="ch-st" data-go="prep"><b class="ch-c"></b><span>To cook</span><i aria-hidden="true">Prep sheet</i></button><div><b class="ch-y"></b><span>Released</span></div></div>
    <button type="button" class="cine-btn gold ch-see">See the whole menu</button></div>`;
  let shown=null;
  const slugOf=f=>fid(f).toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"");
  function renderHead(f){
    if(!f){head.hidden=true;shown=null;return}
    if(shown===f&&!head.hidden)return;shown=f;
    const c=(palette&&palette[fid(f)])||{},q=sel=>head.querySelector(sel);
    head.style.setProperty("--hg",glowOf(c.g));
    const st=q(".ch-still");if(c.s){st.src="https://image.tmdb.org/t/p/w780"+c.s;st.hidden=false}else st.hidden=true;
    {const bw=bigWord(f.title);head.querySelectorAll(".ch-big").forEach(b=>{b.textContent=bw;b.setAttribute("style",bigFit(bw,210))})}
    const pi=q(".ch-poster img"),ps=poster(f);pi.src=ps;pi.alt=f.title+" poster";q(".ch-poster").hidden=!ps;
    q(".ch-hero").style.height="";head.querySelectorAll(".ch-hero img").forEach(i=>i.onload=()=>setTimeout(()=>fitHero(head),30));
    const mi=q(".ch-menu img");mi.src="assets/menu-previews/"+slugOf(f)+".jpg";mi.alt=f.title+" printed menu";q(".ch-menu").hidden=false;mi.onerror=()=>{q(".ch-menu").hidden=true};
    q(".ch-kick").textContent=[f.year,c.v].filter(Boolean).join(" · ");
    q(".ch-title").textContent=f.title;q(".ch-y").textContent=f.year;
    q(".ch-tag").textContent="";q(".ch-cue").hidden=true;q(".ch-n").textContent="";q(".ch-c").textContent="";
    fetch(fpath(f)).then(r=>r.ok?r.json():null).then(j=>{if(!j||shown!==f)return;
      q(".ch-tag").textContent=j.T||j.D||"";
      let cue=j.P||"";try{if(cue&&typeof dietText==="function")cue=dietText(f,cue)}catch(e){}
      q(".ch-cue-t").textContent=cue;q(".ch-cue").hidden=!cue;
      const n=["S","M","W","K"].reduce((a,k)=>a+((j[k]&&j[k].length)||0),0);
      q(".ch-n").textContent=n||"";/* same count the prep sheet cooks: the recipe menu's dishes, or up to five picked from the film's recipes */const rm=j.recipe||null,rc=rm?["s","m","w","d"].reduce((a,k)=>a+((rm[k]&&rm[k].length)||0),0):Math.min(5,(j.r2&&j.r2.dishes&&j.r2.dishes.length)||0);q(".ch-c").textContent=rc||"";q(".ch-c").parentNode.hidden=!rc;
      /* then the exact number the prep sheet cooks, ticks included */
      cookCount(f);}).catch(()=>{});
    head.hidden=false;
    requestAnimationFrame(()=>head.querySelectorAll(".ch-big").forEach(b=>fitBig(b,210)));
    setTimeout(()=>head.querySelectorAll(".ch-big").forEach(b=>fitBig(b,210)),1300);
  }
  function cookCount(f){
    try{if(typeof ensureExact!=="function"||typeof planDishes!=="function")return;
      ensureExact(f).then(()=>{if(shown!==f)return;let n=0;try{n=planDishes(f).filter(d=>!d.extra).length}catch(e){return}
        const c=head.querySelector(".ch-c");c.textContent=n||"";c.parentNode.hidden=!n}).catch(()=>{})}catch(e){}
  }
  function watchFilm(){
    const tabs=doc.querySelector(".side .tabs");if(!tabs)return;
    tabs.before(head);
    /* every way into a film (See the menu, history, search, the shop) lands on the header, not past it */
    if(typeof toMenu==="function"&&!toMenu.__cine){const orig=toMenu;const nu=function(){orig.apply(this,arguments);setTimeout(()=>{const h=$("cineHead");if(h&&!h.hidden){const y=h.getBoundingClientRect().top+scrollY-((doc.querySelector(".top")||{}).offsetHeight||0)-8;scrollTo({top:Math.max(0,y),behavior:RM?"auto":"smooth"})}},120)};nu.__cine=true;try{window.toMenu=nu}catch(e){}}
    /* the printed menu picture, the On the menu tile and the big button all open the whole menu in the pop-up */
    const whole=b=>{let f=null;try{f=current}catch(e){}if(typeof seeWholeMenu==="function")seeWholeMenu(f,b)};
    head.querySelector(".ch-menu").onclick=e=>whole(e.currentTarget);
    head.querySelector(".ch-see").onclick=e=>whole(e.currentTarget);
    head.querySelector('.ch-st[data-go="menu"]').onclick=e=>whole(e.currentTarget);
    head.querySelector('.ch-st[data-go="prep"]').onclick=()=>{if(typeof setTab==="function")setTab("prep");const t=$("theatre")||doc.querySelector(".side .tabs");if(t){const y=t.getBoundingClientRect().top+scrollY-((doc.querySelector(".top")||{}).offsetHeight||0)-8;scrollTo({top:Math.max(0,y),behavior:RM?"auto":"smooth"})}};
    /* the film dressed behind the curtain on a first visit isn't anyone's pick yet, so no header for it */
    const check=()=>{let f=null;try{f=typeof current!=="undefined"?current:null}catch(e){}renderHead(doc.body.classList.contains("staged")?null:f)};
    /* the floating spin bar steps aside while the film header is on screen, so it never sits over the title */
    new IntersectionObserver(es=>es.forEach(e=>doc.body.classList.toggle("ch-in",e.isIntersecting&&!head.hidden)),{threshold:0}).observe(head);
    const pv=$("preview");if(pv)new MutationObserver(check).observe(pv,{childList:true,subtree:true});
    new MutationObserver(check).observe(doc.body,{attributes:true,attributeFilter:["class"]});
    check();
  }

  function init(){
    const palace=doc.querySelector(".palace");if(!palace||$("cine"))return;
    palace.after(cine);const hold=$("cineHold");if(hold)hold.remove();doc.body.classList.add("cine-on");wire();wireReveal();
    /* the hero has its own spin button, so the floating spin bar waits until the hero scrolls away */
    new IntersectionObserver(es=>es.forEach(e=>doc.body.classList.toggle("cine-in",e.isIntersecting)),{threshold:.35}).observe(cine);
    fetch("data/cine.json").then(r=>r.ok?r.json():null).catch(()=>null).then(p=>{palette=p||{};build();watchFilm()});
  }
  if(doc.readyState==="loading")doc.addEventListener("DOMContentLoaded",init);else init();
})();
