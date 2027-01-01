/* Snack Lab: the Candy bar as a snack recipe section (replaces the price board, combos, glass case and tray drawn by app.js).
   Reads window.SNACKS (films.js + snack-world.js). Adding a snack still goes through snackSet() in app.js,
   so the prep sheet, shopping list and "goes well with" keep working. renderSnacks() in app.js hands over to render() here.
   Loads straight after films.js and snack-world.js, well before app.js, so the recipes are up and open on a weak signal while
   the other 700KB of the site comes in. Until then (early) there is no film, and anything that needs the site waits in later(). */
(function(){
  "use strict";
  const doc=document,$=id=>doc.getElementById(id);
  if(!window.SNACKS||!$("snackCounter"))return;
  const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  let early=true;const waiting=[],later=fn=>{early?waiting.push(fn):fn()};
  const by=()=>{if(!window._snackBy){window._snackBy={};window.SNACKS.forEach(x=>{window._snackBy[x.id]=x})}return window._snackBy},film=()=>early?null:snackFilm();
  /* the Candy bar is on screen: opened by the site, or by the boot script in index.html before the site is in */
  const shown=()=>!$("viewCrave").hidden||doc.documentElement.classList.contains("boot-crave");
  const mins=x=>(x.prep_min||0)+(x.cook_min||0),full=x=>mins(x)+(x.wait_min||0),made=x=>x.kind==="make";
  const savedVeg=(()=>{try{return !!JSON.parse(localStorage.getItem("mns-diet")||"{}").veg}catch(e){return false}})(),vegOnly=()=>early?savedVeg:DIET.veg,ok=x=>!vegOnly()||x.veg;
  const FILTERS=[
    ["all","All",()=>true],["classic","Easy classics",x=>(x.cat==="Hot"||x.cat==="Savoury")&&!x.from&&!x.chef],["chef","Chef's snacks",x=>x.chef],["world","Round the world",x=>!!x.from],["quick","15 minutes or less",x=>full(x)<=15],
    ["nocook","No cooking",x=>!x.cook_min],["crowd","Feed a crowd",x=>x.crowd],["kids","Kids can help",x=>x.kids]];
  const RAILS=[
    ["hot","Easy classics","Fire it up, sit down, press play",x=>(x.cat==="Hot"||x.cat==="Savoury")&&!x.from&&!x.chef],
    ["chef","Chef's snacks","For the nights you want to go a bit harder",x=>x.chef],
    ["world","Round the world","What the rest of the planet snacks on",x=>!!x.from&&!x.chef],
    ["party","Party table","The ones you grew up on, and something tall with a straw",x=>!x.from&&!x.chef&&(x.cat==="Retro"||x.cat==="Chocolate"||x.cat==="Drinks")]];
  /* tonight's film's country: its own snacks go first in the Good with row */
  const SN={asia:["karaage","gyoza","satay","takoyaki","korean-corn-dogs"],it:["arancini"],mx:["esquites","churros"],in:["samosas","pakoras"],fr:["chips-caviar"]};
  const slugOf=t=>t.toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"");
  /* the weaker photos sit at the end of their row */
  const LAST={"golden-syrup-popcorn":2,"cheese-twists":2,"coconut-ice":2,"miso-popcorn":1,
    /* the strongest of each row lead it */
    "wings":-6,"hot-dogs":-5,"loaded-fries":-4,"sausage-rolls":-3,"garlic-bread":-2,"mozzarella-sticks":-1,"croquetas":-6,"tsukune":-5,"karaage":-4,"oysters":-3.5,"scotch-eggs":-3,"chilli-prawn-toast":-2.8,"salt-pepper-squid":-2.5,"halloumi-fries":-2,"pistachio-bark":-1,
    "satay":-6,"gyoza":-5,"korean-corn-dogs":-4,"bitterballen":-3,"arancini":-2,"empanadas":-1.5,"falafel":-1,"mini-pavlovas":-3,"lamingtons":-2};
  let cat="all";
  /* a row can be swiped, stepped with the arrows, or opened out with See all, so no dish is ever stuck off the side */
  const wide=new Set(),ARROWS='<button type="button" class="sl-ar l" data-sl-step="-1" aria-label="Back along the row" hidden></button><button type="button" class="sl-ar r" data-sl-step="1" aria-label="More along the row"></button>';
  function arrows(w){const r=w.querySelector(".sl-rail,.pb-row"),[l,n]=w.querySelectorAll(".sl-ar");if(!r||!n)return;if(r.classList.contains("gl")){l.hidden=true;n.hidden=false;return}l.hidden=r.scrollLeft<8;n.hidden=r.scrollLeft+r.clientWidth>r.scrollWidth-8}
  const allArrows=()=>doc.querySelectorAll("#viewCrave .sl-rw").forEach(arrows);
  doc.addEventListener("scroll",e=>{const w=e.target.closest&&e.target.closest(".sl-rw");if(w){arrows(w);const r=w.querySelector(".sl-rail,.pb-row");if(r&&!r.classList.contains("gl"))hold(r)}},true);addEventListener("resize",allArrows);
  /* The row in the middle of the screen glides like a film strip: one slow, even movement that loops with no jump.
     It runs as one transform on the whole strip, so the phone draws it smoothly. Swipe it and it follows the finger, then picks the glide back up once it has been left alone. Scrolling the page past it never stops it */
  const held=new Map(),strips=new Map(),calm=matchMedia("(prefers-reduced-motion:reduce)"),PACE=24;
  const hold=r=>held.set(rowKey(r),performance.now()+3500),free=r=>!((held.get(rowKey(r))||0)>performance.now());
  const rowKey=r=>r.dataset.rail||"hits",rowOf=w=>w.querySelector(".sl-rail,.pb-row");
  function strip(r){const was=r.scrollLeft;let g=strips.get(r);if(g&&r.querySelector("[data-twin]"))return g;if(g){g.a.cancel();unstrip(r)}
    r.querySelectorAll("[data-twin]").forEach(t=>t.remove());const own=[...r.children],k=own.length;if(k<3)return null;const w=r.parentNode;
    own.forEach(li=>{const c=li.cloneNode(true);c.dataset.twin="";c.setAttribute("aria-hidden","true");c.querySelectorAll("a,button").forEach(b=>{b.tabIndex=-1});r.appendChild(c)});
    const x0=was%(r.children[k].offsetLeft-r.children[0].offsetLeft);r.classList.add("gl");w.classList.add("gl");const L=r.children[k].offsetLeft-r.children[0].offsetLeft;
    const a=r.animate([{transform:"translate3d(0,0,0)"},{transform:`translate3d(${-L}px,0,0)`}],{duration:L/PACE*1000,iterations:Infinity});
    a.currentTime=x0/PACE*1000;a.playbackRate=.001;g={a,L,rate:0,want:0};strips.set(r,g);return g}
  function unstrip(r){r.classList.remove("gl");r.parentNode.classList.remove("gl");strips.delete(r)}
  /* hand the strip over to normal scrolling at the exact spot it was at */
  function grab(r){const g=strips.get(r);hold(r);if(!g)return;const x=(g.a.currentTime||0)/1000*PACE%g.L;g.a.cancel();unstrip(r);r.style.scrollSnapType="none";r.scrollLeft=x;arrows(r.parentNode)}
  let ramp=0;function ease(){ramp=0;let more=false;strips.forEach((g,r)=>{if(!r.isConnected){g.a.cancel();strips.delete(r);return}const d=g.want-g.rate;if(!d)return;if(Math.abs(d)<.02)g.rate=g.want;else{g.rate+=d*.06;more=true}
      if(g.rate<.02&&!g.want){if(g.a.playState==="running")g.a.pause()}else{if(g.a.playState!=="running")g.a.play();g.a.playbackRate=g.rate}});if(more)ramp=requestAnimationFrame(ease)}
  function choose(){const v=$("viewCrave");let best=null,bd=1e9;if(v&&shown()&&!doc.hidden&&!calm.matches&&!doc.querySelector("dialog[open]"))v.querySelectorAll(".sl-rw").forEach(w=>{const r=rowOf(w);if(!r||!free(r))return;const b=w.getBoundingClientRect();if(b.bottom<headH()+90||b.top>innerHeight-90)return;const d=Math.abs((b.top+b.bottom)/2-innerHeight*.55);if(d<bd){bd=d;best=r}});
    if(best&&!strips.has(best)&&best.scrollWidth<best.clientWidth+20)best=null;
    if(best)strip(best);strips.forEach((g,r)=>{g.want=r===best&&!(matchMedia("(hover:hover)").matches&&r.matches(":hover"))?1:0});let due=false;strips.forEach((g,r)=>{if(g.want!==g.rate||!r.isConnected)due=true});if(due&&!ramp)ramp=requestAnimationFrame(ease)}
  let ct=0;const soon=()=>{if(!ct)ct=setTimeout(()=>{ct=0;choose()},160)};addEventListener("scroll",soon,{passive:true});doc.addEventListener("visibilitychange",soon);setInterval(choose,900);
  /* a finger that lands on a moving strip drags it straight away, with a bit of roll when it lets go */
  doc.addEventListener("touchstart",e=>{const w=e.target.closest&&e.target.closest("#viewCrave .sl-rw"),r=w&&rowOf(w);if(!r)return;if(!strips.has(r)){hold(r);return}
    if(e.touches.length!==1||e.target.closest(".sl-ar"))return;const t=e.touches[0],x0=t.clientX,y0=t.clientY;let s0=0;let side=0,lx=x0,lt=e.timeStamp,v=0;
    const mv=m=>{const q=m.touches[0],dx=q.clientX-x0,dy=q.clientY-y0;if(!side&&Math.hypot(dx,dy)>8){side=Math.abs(dx)>Math.abs(dy)?1:2;if(side===1){grab(r);s0=r.scrollLeft+dx}}if(side!==1)return;if(m.cancelable)m.preventDefault();hold(r);r.scrollLeft=s0-dx;const dt=m.timeStamp-lt;if(dt>0)v=v*.6+(lx-q.clientX)/dt*.4;lx=q.clientX;lt=m.timeStamp},
      up=m=>{r.removeEventListener("touchmove",mv);r.removeEventListener("touchend",up);r.removeEventListener("touchcancel",up);if(side!==1)return;if(m.cancelable)m.preventDefault();let p=0,x=r.scrollLeft;if(m.timeStamp-lt>80)return;const roll=n=>{const d=Math.min(34,n-(p||n));p=n;x+=v*d;v*=Math.pow(.996,d);r.scrollLeft=x;if(Math.abs(v)>.03)requestAnimationFrame(roll)};requestAnimationFrame(roll)};
    r.addEventListener("touchmove",mv,{passive:false});r.addEventListener("touchend",up,{passive:false});r.addEventListener("touchcancel",up)},{capture:true,passive:true});
  ["mousedown","wheel","focusin"].forEach(t=>doc.addEventListener(t,e=>{const w=e.target.closest&&e.target.closest("#viewCrave .sl-rw"),r=w&&rowOf(w);if(r&&(t!=="wheel"||Math.abs(e.deltaX)>Math.abs(e.deltaY)))grab(r)},{capture:true,passive:true}));

  /* snack of the week: turns over on Mondays */
  const WEEK=["gildas","caramel-popcorn","karaage","miso-popcorn","samosas","pao-de-queijo","churros","halloumi-fries","esquites","souvlaki"];
  function week(){const n=Math.floor((Date.now()-new Date(2026,11,28))/6048e5),l=WEEK.map(id=>by()[id]).filter(x=>x&&ok(x));return l.length?l[((n%l.length)+l.length)%l.length]:null}

  const time=x=>{const m=mins(x);return (m>=60?`${Math.floor(m/60)} hr${m%60?` ${m%60} min`:""}`:`${m} min`)+(x.wait?`, plus ${x.wait}`:"")};
  const pic=(x,w,h)=>`<img src="${esc(x.img)}" alt="" width="${w}" height="${h}" loading="lazy" decoding="async">`;
  const card=(x,on)=>`<li><button type="button" class="sl-card" data-sl="${esc(x.id)}" aria-haspopup="dialog">${pic(x,360,270)}<span class="sl-n">${esc(x.n)}</span><span class="sl-m">${time(x)}${x.from?`, ${esc(x.from)}`:""}</span>${x.line?`<span class="sl-l">${esc(x.line)}</span>`:""}${on.has(x.id)?'<span class="sl-on">On tonight</span>':""}</button></li>`;

  /* the site header stays on screen, so the filters stop under it */
  function headH(){const t=doc.querySelector("header.top");return t&&/sticky|fixed/.test(getComputedStyle(t).position)?t.offsetHeight:0}
  addEventListener("resize",()=>{const b=$("snackCounter");if(b)b.style.setProperty("--sl-top",headH()+"px")});
  function render(){
    const box=$("snackCounter");if(!box)return;box.style.setProperty("--sl-top",headH()+"px");
    const f=film(),on=new Set(f?snackPicks(f):[]),all=window.SNACKS.filter(ok),make=all.filter(x=>made(x)&&x.img),keep={};
    box.querySelectorAll("[data-rail]").forEach(r=>{const g=strips.get(r);keep[r.dataset.rail]=g?(g.a.currentTime||0)/1000*PACE%g.L:r.scrollLeft});
    let h="";
    if(f&&on.size)h+=`<div class="sl-tonight"><p><b>${on.size} snack${on.size===1?"":"s"}</b> with ${esc(f.title)}</p><button type="button" data-sl-list>Shopping list</button></div>`;
    h+=`<div class="sl-chips" role="group" aria-label="Choose snacks" data-rail="chips">${FILTERS.map(([k,n,t])=>`<button type="button" data-sl-cat="${k}" aria-pressed="${k===cat}">${n}</button>`).join("")}</div>`;
    const rail=(k,t,s,l)=>l.length?`<section class="sl-sec sl-c ${k}" aria-labelledby="sl-${k}"><h3 id="sl-${k}">${t}</h3><p>${s}</p><div class="sl-rw"><ul class="${wide.has(k)?"sl-grid":"sl-rail"}" data-rail="${k}">${l.map(x=>card(x,on)).join("")}</ul>${wide.has(k)?"":ARROWS}</div>${l.length>2?`<button type="button" class="sl-all" data-sl-all="${k}" aria-expanded="${wide.has(k)}">${wide.has(k)?"Back to one row":`See all ${l.length}`}</button>`:""}</section>`:"";
    if(cat==="all"){
      const w=week();
      if(w)h+=`<button type="button" class="sl-week" data-sl="${esc(w.id)}" aria-haspopup="dialog">${pic(w,960,720)}<span class="sl-wk">Snack of the week</span><span class="sl-wn">${esc(w.n)}</span><span class="sl-wf">${esc(w.fact||w.note)}</span><span class="sl-wb">Get the recipe</span></button>`;
      h+=RAILS.map(([k,t,s,test])=>rail(k,t,s,make.filter(x=>test(x)&&x!==w).sort((a,b)=>(LAST[a.id]||0)-(LAST[b.id]||0)))).join("");
      if(f){const l=[...new Set([...(SN[f.sn]||[]),...snackPref(f)])].map(id=>by()[id]).filter(x=>x&&ok(x)&&made(x)&&x.img).slice(0,6);h+=rail("film",`Good with ${esc(f.title)}`,"Picked to sit next to tonight's menu",l)}
      const buy=early?[]:all.filter(x=>!made(x)&&x.img);
      if(buy.length)h+=`<section class="sl-sec" aria-labelledby="sl-buy"><h3 id="sl-buy">Grab it from the shop</h3><p>${f?`Tap one and it goes on the list for ${esc(f.title)}`:"No recipe, no shame"}</p><p class="sl-need" role="status" hidden>Pick tonight's film first, then these go on its shopping list. <button type="button" data-sl-wheel>Spin a film</button></p><div class="sl-rw"><ul class="sl-rail buy" data-rail="buy">${buy.map(x=>`<li><button type="button" class="sl-buy" ${f?`data-sl-add="${esc(x.id)}" aria-pressed="${on.has(x.id)}"`:"data-sl-need"}>${pic(x,160,160)}<span>${esc(x.n)}</span><small>${on.has(x.id)?"On the list":"Add"}</small></button></li>`).join("")}</ul>${ARROWS}</div></section>`;
    }else{
      const F=FILTERS.find(x=>x[0]===cat),l=make.filter(F[2]);
      h+=`<section class="sl-sec" aria-labelledby="sl-g"><h3 id="sl-g">${F[1]}</h3><p>${l.length} recipe${l.length===1?"":"s"}</p><ul class="sl-grid">${l.map(x=>card(x,on)).join("")}</ul></section>`;
    }
    box.innerHTML=h+(early?"":snackCredits());
    box.querySelectorAll("[data-rail]").forEach(r=>{if(keep[r.dataset.rail])r.scrollLeft=keep[r.dataset.rail]});allArrows();
  }

  /* ingredient lines, scaled from 4 */
  const FR={.25:"¼",.5:"½",.75:"¾"},PL=[["egg","eggs"],["lemon","lemons"],["lime","limes"],["corn cob","corn cobs"],["garlic clove","garlic cloves"],["long green chilli","long green chillies"],["small hot red chilli","small hot red chillies"],["pita bread","pita breads"],["avocado","avocados"],["spring onion","spring onions"],["nori sheet","nori sheets"]];
  function line(i,k){
    if(/for frying/.test(i.item))k=1; /* the pan sets how much oil, not the guests */
    let q=i.q*k,u=i.u,n=i.item;const pk=/^(tin|jar) (.*)/.exec(n);if(pk&&u==="g"){const c=Math.max(1,Math.ceil(k-.01));return `${c>1?c+" x ":""}${i.q}g ${pk[1]}${c>1?"s":""} ${pk[2]}`}
    if(u==="g"||u==="ml"){q=q<20?Math.round(q):Math.round(q/5)*5;if(q>=1000){q=Math.round(q/100)/10;u=u==="g"?"kg":q>1?" litres":" litre"}else if(u==="ml")u="ml";return `${q}${u} ${n}`}
    q=u?Math.round(q*4)/4:(q<1?Math.max(.5,Math.round(q*2)/2):Math.ceil(q-.01));
    const w=Math.floor(q),t=(w||"")+(FR[q-w]||"")||"¼";
    if(!u){const p=PL.find(p=>p[0]===n||p[1]===n);if(p)n=q>1?p[1]:p[0];else if(q>1)n=n.replace(/^bunch /,"bunches ").replace(/^piece /,"pieces ").replace(/^packet /,"packets ")}
    if(u==="l")return `${t} litre${q>1?"s":""} ${n}`;
    return `${t}${u?" "+u+(u==="cup"&&q>1?"s":""):""} ${n}`;
  }

  /* the open recipe, so one opened early can be handed to the site's own pop-ups once they are in */
  let up=null;
  function open(id,trigger,was){
    const x=by()[id];if(!x||!made(x))return;
    const o=doc.createElement("dialog");o.className="sl-dlg";o.setAttribute("aria-modal","true");o.setAttribute("aria-label",`${x.n} recipe`);
    let G=was?was.G:4,said="";const got=new Set(was&&was.got),shut=()=>o._soon?closeSoon():dismissModal(o);
    const text=()=>`${x.n} (serves ${G})\n\n${x.ingredients.map(i=>"- "+line(i,G/4)).join("\n")}\n\n${/(^|\.)reeldinner\.com$/.test(location.hostname)?location.origin:"https://reeldinner.com"}/?snack=${encodeURIComponent(x.id)}`;
    const draw=()=>{const f=film(),on=f&&snackPicks(f).includes(x.id),sc=o.querySelector(".sl-sheet"),top=sc?sc.scrollTop:0,act=doc.activeElement&&o.contains(doc.activeElement)?doc.activeElement.getAttribute("data-k"):null;
      o.innerHTML=`<div class="sl-sheet"><div class="sl-bar"><b>${esc(x.n)}</b><button type="button" class="x sl-x" aria-label="Close" data-a="x" data-k="x">&times;</button></div><div class="sl-hero"><img src="${esc(x.img)}" alt="${esc(x.n)}" width="960" height="720">${x.credit?`<a class="sl-cr" href="${esc(x.credit.url)}" target="_blank" rel="noopener">Photo: ${esc(x.credit.by)}, ${esc(x.credit.lic)}</a>`:""}</div>
      <div class="sl-body"><h2>${esc(x.n)}</h2><p class="sl-note">${esc(x.note)}</p>
      <p class="sl-facts">${[time(x),x.from,x.veg?"Vegetarian":""].filter(Boolean).map(s=>`<span>${esc(s)}</span>`).join("")}</p>
      ${x.fact?`<p class="sl-fact">${esc(x.fact)}</p>`:""}
      ${x.watch?`<p class="sl-watch">Watch it with <a href="menu/${slugOf(x.watch)}/">${esc(x.watch)}</a></p>`:""}
      <div class="sl-h"><h3>What you need</h3><div class="sl-serve" role="group" aria-label="Serves"><button type="button" data-a="-" data-k="-" aria-label="Fewer people"${G<=2?" disabled":""}>&minus;</button><output aria-live="polite">Serves ${G}</output><button type="button" data-a="+" data-k="+" aria-label="More people"${G>=40?" disabled":""}>+</button></div></div>
      <ul class="sl-ing">${x.ingredients.map((i,n)=>`<li><label><input type="checkbox" data-i="${n}" data-k="i${n}"${got.has(n)?" checked":""}><span>${esc(line(i,G/4))}</span></label></li>`).join("")}</ul>
      <h3>How to make it</h3>${G!==4?'<p class="sl-small">Amounts in the steps are for 4.</p>':""}
      <ol class="sl-steps">${x.steps.map(s=>`<li><p>${esc(s.text)}</p></li>`).join("")}</ol>
      ${x.tip?`<div class="sl-tip"><h3>Chef's tip</h3><p>${esc(x.tip)}</p></div>`:""}
      ${x.make_ahead?`<p class="sl-ahead"><b>Get ahead:</b> ${esc(x.make_ahead)}.</p>`:""}</div></div>
      <div class="sl-foot"><p class="sl-msg" role="status">${esc(said)}</p><div>${f?`<button type="button" class="gold" data-a="add" data-k="add" aria-pressed="${!!on}">${on?`On tonight's list`:`Add to ${f.title.length>18?"tonight's film":esc(f.title)}`}</button>`:'<button type="button" class="gold" data-a="spin" data-k="spin">Spin a film for it</button>'}<button type="button" data-a="share" data-k="share">Share</button></div></div>`;
      o.querySelector(".sl-sheet").scrollTop=top;if(act){const b=o.querySelector(`[data-k="${act}"]`);if(b)b.focus({preventScroll:true})}};
    o.addEventListener("change",e=>{const n=e.target.dataset.i;if(n==null)return;e.target.checked?got.add(+n):got.delete(+n)});
    o.addEventListener("click",async e=>{
      if(e.target===o){shut();return}
      const b=e.target.closest("[data-a]");if(!b)return;const a=b.dataset.a;said="";
      if(a==="x")shut();
      else if(a==="-"||a==="+"){G=Math.min(40,Math.max(2,G+(a==="+"?2:-2)));draw()}
      else if(a==="add"){toggle(x.id);const f=film();if(f&&snackPicks(f).includes(x.id)&&typeof PLAN!=="undefined"&&f===current&&PLAN.guests!==G)said=`Added. The shopping list is set for ${PLAN.guests}, you can change that on the list.`;draw()}
      else if(a==="spin"){if(early){said="Getting the wheel ready. It opens as soon as it is in.";draw();spin=true}else toWheel(()=>dismissModal(o))}
      else if(a==="share"){try{if(navigator.share)await navigator.share({title:x.n,text:text()});else{await navigator.clipboard.writeText(text());said="Ingredients copied.";draw()}}catch(err){if(!err||err.name!=="AbortError"){said="Couldn't share that. Try again.";draw()}}}
    });
    draw();const me={id,trigger,o,got,get G(){return G},top:()=>o.querySelector(".sl-sheet").scrollTop};
    if(early)mountSoon(o,trigger);else mountModal(o,".sl-x",trigger,()=>{if(up===me)up=null});up=me;
    if(was){o.querySelector(".sl-sheet").scrollTop=was.top;const b=was.key&&o.querySelector(`[data-k="${was.key}"]`);if(b)b.focus({preventScroll:true})}
  }
  /* before the site is in: a plain pop-up that Back and Esc still close */
  let spin=false,manual=false;
  function mountSoon(o,trigger){o._soon=true;Object.assign(o.style,{margin:"0",border:"0",maxWidth:"none",maxHeight:"none",width:"100%",height:"100%",boxSizing:"border-box"});
    o.addEventListener("cancel",e=>{e.preventDefault();closeSoon()});doc.body.appendChild(o);o.showModal();
    /* a Back made while the page is still loading would jump it to the top once loaded, so the browser leaves the scroll alone until then */
    try{history.scrollRestoration="manual";if(!manual){manual=true;addEventListener("load",()=>setTimeout(()=>{history.scrollRestoration="auto"},300))}history.pushState(Object.assign({},history.state||{},{m:1}),"")}catch(e){}const x=o.querySelector(".sl-x");if(x)x.focus({preventScroll:true})}
  function closeSoon(popped){const u=up;if(!u)return;up=null;spin=false;u.o.close();u.o.remove();if(u.trigger&&u.trigger.isConnected)u.trigger.focus({preventScroll:true});
    if(!popped){window.__ignorePop=(window.__ignorePop||0)+1;history.back()}}
  addEventListener("popstate",()=>{if(!early)return;if(window.__ignorePop>0){window.__ignorePop--;return}if(up)closeSoon(true)});
  /* the whole site is in: put tonight's film on the counter without moving the page, and hand over an open recipe where it was left */
  function ready(){
    if(!early)return;const v=$("viewCrave"),drawn=!!doc.querySelector("#snackCounter .sl-chips"),mark=()=>[...doc.querySelectorAll("#snackCounter .sl-week,#snackCounter .sl-sec")],name=e=>e.getAttribute("aria-labelledby")||"week";
    const at=drawn&&mark().find(e=>e.getBoundingClientRect().bottom>headH()+60),y=at&&at.getBoundingClientRect().top,k=at&&name(at),moved=scrollY>40;
    early=false;
    if(!v.hidden){render();const n=k&&moved&&mark().find(e=>name(e)===k);if(n)scrollBy({top:n.getBoundingClientRect().top-y,behavior:"instant"})}
    const u=up,go=spin;spin=false;
    if(u){const a=doc.activeElement,was={G:u.G,got:u.got,top:u.top(),key:a&&u.o.contains(a)?a.getAttribute("data-k"):null};u.o.close();u.o.remove();up=null;
      /* mountModal() takes over the history step the early pop-up already made */
      window.__histHandoff=setTimeout(()=>{},0);open(u.id,doc.querySelector(`#snackCounter [data-sl="${CSS.escape(u.id)}"]`),was);if(go&&up){const o=up.o;toWheel(()=>dismissModal(o))}}
    waiting.splice(0).forEach(fn=>{try{fn()}catch(e){console.error(e)}});
  }
  /* closing a pop-up steps the history back a moment later, so the wheel waits for that, then opens at its top */
  function toWheel(close){let done=false;const go=()=>{if(done)return;done=true;setTimeout(()=>goView("wheel"),40)};if(close){addEventListener("popstate",go,{once:true});close();setTimeout(go,500)}else go()}
  function toggle(id){const f=film();if(!f)return;const ids=snackPicks(f),i=ids.indexOf(id);if(i<0)ids.push(id);else ids.splice(i,1);snackSet(f,ids,`${by()[id].n} ${i<0?"added to":"taken off"} tonight's list`)}

  doc.addEventListener("click",e=>{
    const view=$("viewCrave");if(!view||!view.contains(e.target))return;
    const s=e.target.closest("[data-sl]");if(s){open(s.dataset.sl,s);return}
    const st=e.target.closest("[data-sl-step]");if(st){const r=st.parentNode.querySelector(".sl-rail,.pb-row");r.scrollBy({left:st.dataset.slStep*Math.max(200,r.clientWidth*.72),behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"});return}
    const al=e.target.closest("[data-sl-all]");if(al){const k=al.dataset.slAll,shut=wide.has(k);shut?wide.delete(k):wide.add(k);render();const n=view.querySelector(`[data-sl-all="${k}"]`);if(n){n.focus({preventScroll:true});if(shut){const y=n.closest(".sl-sec").getBoundingClientRect().top+scrollY-headH()-70;scrollTo({top:y})}}return}
    const c=e.target.closest("[data-sl-cat]");
    if(c){cat=c.dataset.slCat;render();const b=view.querySelector(`[data-sl-cat="${cat}"]`);if(b){b.focus({preventScroll:true});b.scrollIntoView({block:"nearest",inline:"center"})}const ch=view.querySelector(".sl-chips"),y=ch.getBoundingClientRect().top;if(y<=headH()+2)scrollTo({top:$("snackCounter").getBoundingClientRect().top+scrollY-headH()});return}
    const a=e.target.closest("[data-sl-add]");if(a){const id=a.dataset.slAdd;toggle(id);const b=view.querySelector(`[data-sl-add="${CSS.escape(id)}"]`);if(b)b.focus({preventScroll:true});return}
    if(e.target.closest("[data-sl-need]")){const n=view.querySelector(".sl-need");if(n){n.hidden=false;n.scrollIntoView({block:"nearest"})}return}
    if(e.target.closest("[data-sl-wheel]")){later(()=>toWheel());return}
    if(e.target.closest("[data-sl-list]")){const f=film();if(f)openTrolley(f)}
  });

  /* the search at the top finds snacks and the Popcorn Lab too, above the films */
  (function(){const inp=$("findFilm"),box=$("findList");if(!inp||!box)return;const nm=s=>s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[^a-z0-9 ]+/g," ").trim();
    const add=()=>{if(box.hidden||box.querySelector("[data-snk]"))return;const q=nm(inp.value);if(q.length<3)return;const l=window.SNACKS.filter(x=>made(x)&&x.img&&ok(x)&&nm(x.n).split(" ").some(w=>w.startsWith(q))||(made(x)&&x.img&&ok(x)&&q.includes(" ")&&nm(x.n).includes(q))).slice(0,3).map(x=>[x.id,x.n,"Recipe"]);
      if("popcorn lab".startsWith(q)||q==="popcorn")l.unshift(["lab","Popcorn Lab","Make it"]);if("choc top lab".startsWith(q)||"ice cream".startsWith(q)||q==="choctop"||q==="choc tops")l.unshift(["lab2","Choc Top Lab","Make it"]);if(["refreshment station","drinks","slushies","milkshakes","iced coffee","bubble tea","dirty soda"].some(x=>x.startsWith(q)))l.unshift(["lab3","Refreshment Station","Make it"]);if(!l.length)return;const none=box.querySelector(".none");if(none)none.remove();
      box.insertAdjacentHTML("afterbegin",l.map(x=>`<button type="button" role="option" aria-selected="false" data-snk="${esc(x[0])}"><span>${esc(x[1])}</span><small>${x[2]}</small></button>`).join(""))};
    new MutationObserver(add).observe(box,{childList:true});
    box.addEventListener("click",e=>{const b=e.target.closest("[data-snk]");if(!b)return;e.stopPropagation();const id=b.dataset.snk;inp.value="";box.hidden=true;box.innerHTML="";if(id==="lab"){location.href="popcorn.html";return}if(id==="lab2"){location.href="choctop.html";return}if(id==="lab3"){location.href="refreshments.html";return}goView("crave",true);open(id,inp)});
  })();

  /* opened straight on the Candy bar: tell Back which room this was */
  later(()=>{try{if(location.hash==="#crave"&&(history.state||{}).v!=="crave")history.replaceState(Object.assign({},history.state||{},{v:"crave"}),"")}catch(e){}});

  window.snackLab={open,render,early:()=>early,random(){const l=window.SNACKS.filter(x=>made(x)&&x.img&&ok(x));return l[Math.floor(Math.random()*l.length)].id}};

  const css=doc.createElement("style");css.textContent=`
#viewCrave.kb-on .sc{gap:0;display:block}
body.in-crave #spinbar{display:none}
.sl-tonight{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 14px;padding:10px 10px 10px 18px;border-radius:14px;background:#d9a441;color:#1d1404}
.sl-tonight p{margin:0;font:400 16px/1.3 var(--f-body)}
.sl-tonight button{flex:none;min-height:44px;padding:0 18px;border:0;border-radius:22px;background:#1d1404;color:#f4ede3;font:600 15px/1 var(--f-body);cursor:pointer}
.sl-chips{position:sticky;top:var(--sl-top,0px);z-index:6;display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;margin:0 -14px 20px;padding:10px 14px;background:#0d0508}
.sl-chips::-webkit-scrollbar,.sl-rail::-webkit-scrollbar{display:none}
.sl-chips button{flex:none;min-height:44px;padding:0 18px;border-radius:22px;border:1px solid rgba(244,237,227,.35);background:none;color:#f4ede3;font:600 15px/1 var(--f-body);cursor:pointer}
.sl-chips button[aria-pressed=true]{background:#d9a441;border-color:#d9a441;color:#1d1404}
.sl-week{position:relative;display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start;width:100%;min-height:min(118vw,500px);margin:0 0 40px;padding:22px;border:0;border-radius:18px;overflow:hidden;background:#1a0d10;color:#f4ede3;text-align:left;cursor:pointer;isolation:isolate}
.sl-week img{position:absolute;left:0;top:0;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;z-index:-2}
.sl-week::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(transparent 26%,rgba(26,13,16,.72) 43%,#1a0d10 52%)}
.sl-wk{font:600 16px/1.3 var(--f-body);color:#ffd987}
.sl-wn{font:400 clamp(46px,14vw,84px)/1 Anton,Impact,sans-serif;margin:4px 0 8px}
.sl-wf{font:400 17px/1.4 var(--f-body);max-width:30em}
.sl-wb{margin-top:18px;min-height:48px;display:inline-flex;align-items:center;padding:0 24px;border-radius:24px;background:#d9a441;color:#1d1404;font:600 16px/1 var(--f-body)}
.sl-sec{margin:0 0 38px;min-width:0}
.sl-sec h3{margin:0;font:400 28px/1.1 Anton,Impact,sans-serif;color:#f4ede3;text-wrap:balance;letter-spacing:.01em;text-transform:none}
.sl-sec>p{margin:4px 0 14px;font:400 16px/1.4 var(--f-body);color:#d9c6ac}
.cb-fold:not([open])>summary span::after{content:"\\00a0+"!important}
.sl-c{margin:0 -14px;padding:30px 14px 32px}.sl-c h3{font-size:clamp(38px,11vw,60px);line-height:1.04}.sl-c>p,.sl-c .sl-m{color:#fff}
.sl-c.film{background:#5e1420}.sl-c.world{background:#0b5d4e}.sl-c.chef{background:#1f46e0}.sl-c.hot{background:#b83406}.sl-c.party{background:#c00e5e;margin-bottom:38px}
.sl-need{padding:12px 16px;border-radius:12px;background:#f4ede3;color:#1d1404!important}.sl-need button{min-height:44px;padding:0 4px;border:0;background:none;color:inherit;font:600 16px/1 var(--f-body);text-decoration:underline;text-underline-offset:4px;cursor:pointer}
.sl-rail,.sl-grid{list-style:none;margin:0;padding:0}
.sl-rail{display:grid;grid-auto-flow:column;grid-auto-columns:min(62vw,250px);gap:14px;overflow-x:auto;overflow-y:hidden;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch;scroll-snap-type:x proximity;scrollbar-width:none;margin:0 -14px;padding:0 14px 4px;scroll-padding:0 14px}
.sl-rw{position:relative}
.sl-rw.gl{overflow:hidden;overflow:clip;margin:0 -14px}.sl-rw.gl>ul{overflow:visible!important;width:max-content;margin:0!important;will-change:transform}.sl-rw.gl .sl-ar.r{right:8px}
.sl-ar{position:absolute;z-index:3;top:min(23vw,94px);translate:0 -50%;width:48px;height:48px;padding:0;border:0;border-radius:50%;background:#f4ede3;cursor:pointer;box-shadow:0 2px 14px rgba(0,0,0,.45)}.sl-ar[hidden]{display:none}
.sl-ar.r{right:-6px}.sl-ar.l{left:-6px}.sl-ar::before{content:"";position:absolute;inset:0;margin:auto;width:12px;height:12px;border:solid #1d0a0c;border-width:3.5px 3.5px 0 0;rotate:45deg;translate:-3px 0}.sl-ar.l::before{rotate:-135deg;translate:3px 0}
.sl-rw:has(.buy) .sl-ar{top:58px}.sl-rw:has(.pb-row) .sl-ar{top:auto;bottom:24px;translate:0 0}
.sl-all{display:block;min-height:48px;margin-top:20px;padding:0 24px;border:2px solid currentColor;border-radius:24px;background:none;color:#fff;font:600 17px/1 var(--f-body);cursor:pointer}
.sl-rail li{scroll-snap-align:start;min-width:0}
.sl-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:24px 14px}
.sl-card{position:relative;display:block;width:100%;padding:0;border:0;background:none;color:#f4ede3;text-align:left;cursor:pointer}
.sl-card img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:12px;background:#241013}
.sl-grid .sl-card img{aspect-ratio:1}
.sl-n{display:block;margin-top:10px;font:400 21px/1.15 Anton,Impact,sans-serif;letter-spacing:.01em}
.sl-m{display:block;margin-top:4px;font:400 15px/1.35 var(--f-body);color:#d9c6ac}.sl-l{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;margin-top:6px;font:italic 400 15px/1.35 var(--f-body);color:#fff3e2}.sl-watch{margin:0 0 22px;font:500 16px/1.4 var(--f-body);color:#d9c6ac}.sl-watch a{color:#f2c14e;font-weight:600;text-decoration:underline;text-underline-offset:3px}
.sl-on{position:absolute;left:8px;top:8px;padding:5px 10px;border-radius:12px;background:#d9a441;color:#1d1404;font:600 14px/1.1 var(--f-body)}
.sl-rail.buy{grid-auto-columns:116px}
.sl-buy{display:block;width:100%;padding:0;border:0;background:none;color:#f4ede3;text-align:left;font:400 15px/1.3 var(--f-body)}
button.sl-buy{cursor:pointer}
.sl-buy img{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:cover;border-radius:12px;background:#241013;margin-bottom:8px}
.sl-buy span,.sl-buy small{display:block}.sl-buy small{font:600 14px/1.3 var(--f-body);color:#ffd987;margin-top:3px}
.sl-buy[aria-pressed=true] img{outline:3px solid #d9a441;outline-offset:-3px}
#viewCrave :is(.sl-ar,.sl-all,.sl-card,.sl-week,.sl-buy,.sl-chips button,.sl-tonight button):focus-visible,.sl-dlg :focus-visible{outline:3px solid #ffe3a1;outline-offset:3px}
.sl-dlg{position:fixed;inset:0;padding:0;background:rgba(5,2,3,.8);color:#f4ede3}
.sl-dlg[open]{display:flex;flex-direction:column;align-items:center}
.sl-dlg::backdrop{background:none}
.sl-sheet{flex:1;min-height:0;width:100%;max-width:640px;overflow-y:auto;overscroll-behavior:contain;background:#14080b}
.sl-hero{position:relative}
.sl-hero img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;background:#241013}
.sl-cr{position:absolute;right:0;bottom:0;padding:3px 7px;background:rgba(0,0,0,.6);color:#f4ede3;font:400 10px/1.3 var(--f-body);text-decoration:none;max-width:80%}
.sl-bar{position:sticky;top:0;z-index:4;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:max(4px,env(safe-area-inset-top)) 6px 4px 20px;background:#d9a441;color:#1d1404}.sl-bar b{font:400 21px/1.1 Anton,Impact,sans-serif;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.sl-dlg .sl-x{position:static;flex:none;width:48px;height:48px;border:0;background:none;color:inherit;font:400 32px/1 var(--f-body);cursor:pointer}
.sl-body{padding:24px 20px 32px;font:400 17px/1.5 var(--f-body)}
.sl-body h2{margin:0;font:400 clamp(38px,10.5vw,54px)/1.04 Anton,Impact,sans-serif;color:#f4ede3;text-wrap:balance;letter-spacing:.01em;text-transform:none}
.sl-body h3{margin:0;font:400 24px/1.15 Anton,Impact,sans-serif;color:#f4ede3;letter-spacing:.01em;text-transform:none}
.sl-note{margin:8px 0 14px;color:#e6d8c4}
.sl-facts{display:flex;flex-wrap:wrap;gap:4px 20px;margin:0 0 18px;font-weight:600;color:#ffd987}
.sl-fact{margin:0 0 26px;padding:16px 18px;border-radius:12px;background:#5e1420;color:#fff3e2}
.sl-h{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.sl-serve{display:flex;align-items:center;gap:8px}
.sl-serve button{width:44px;height:44px;border-radius:50%;border:1px solid rgba(244,237,227,.4);background:none;color:#f4ede3;font:400 24px/1 var(--f-body);cursor:pointer}
.sl-serve button:disabled{opacity:.35}
.sl-serve output{min-width:76px;text-align:center;font-weight:600;font-variant-numeric:tabular-nums}
.sl-ing{list-style:none;margin:10px 0 30px;padding:0}
.sl-ing li{border-bottom:1px solid rgba(244,237,227,.14)}
.sl-ing label{display:flex;align-items:center;gap:14px;min-height:48px;padding:6px 0;cursor:pointer}
.sl-ing input{flex:none;width:22px;height:22px;margin:0;accent-color:#d9a441}
.sl-ing input:checked+span{text-decoration:line-through;color:#b09e8a}
.sl-small{margin:6px 0 0;font-size:15px;color:#d9c6ac}
.sl-steps{list-style:none;counter-reset:s;margin:14px 0 26px;padding:0}
.sl-steps li{counter-increment:s;display:grid;grid-template-columns:40px 1fr;margin:0 0 18px}
.sl-steps li::before{content:counter(s);font:400 30px/1 Anton,Impact,sans-serif;color:#d9a441}
.sl-steps p{margin:0}
.sl-tip{margin:0 0 20px;padding:18px;border-radius:12px;background:#f4ede3;color:#1d1404}
.sl-tip h3{color:#5e1420;margin:0 0 4px}.sl-tip p{margin:0}
.sl-ahead{margin:0;color:#e6d8c4}
.sl-foot{flex:none;width:100%;max-width:640px;box-sizing:border-box;padding:10px 16px max(12px,env(safe-area-inset-bottom));background:#1f0d11}
.sl-foot>div{display:flex;gap:10px}
.sl-foot button{min-height:50px;padding:0 20px;border-radius:25px;border:1px solid rgba(244,237,227,.4);background:none;color:#f4ede3;font:600 16px/1.15 var(--f-body);cursor:pointer}
.sl-foot .gold{flex:1;background:#d9a441;border-color:#d9a441;color:#1d1404}
.sl-foot .gold[aria-pressed=true]{background:#f4ede3;border-color:#f4ede3}
.sl-msg{margin:0 0 8px;font:400 15px/1.3 var(--f-body)}.sl-msg:empty{display:none}
@media (min-width:760px){.sl-chips{flex-wrap:wrap}.sl-week{min-height:480px;padding:40px;justify-content:center}.sl-week img{left:auto;right:0;width:62%;height:100%;aspect-ratio:auto}.sl-week::after{background:linear-gradient(90deg,#1a0d10 38%,rgba(26,13,16,.5) 52%,transparent 66%)}.sl-wf{max-width:17em}.sl-sec h3{font-size:34px}.sl-grid{grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}.sl-rail.buy{grid-auto-columns:140px}.sl-dlg[open]{padding:3vh 0}.sl-sheet{border-radius:16px 16px 0 0}.sl-foot{border-radius:0 0 16px 16px}}
`;doc.head.appendChild(css);

  /* a shared recipe link opens on its recipe, in the Candy bar */
  let asked=null;try{asked=new URLSearchParams(location.search).get("snack")}catch(e){}
  if(asked&&by()[asked]&&made(by()[asked])){if(location.hash!=="#crave")try{history.replaceState(history.state,"",location.pathname+location.search+"#crave")}catch(e){}}else asked=null;
  if(shown())render();
  if(asked)open(asked,null);
  /* "See the list" in the Popcorn Lab opens that film's shopping list */
  later(()=>{const q=new URLSearchParams(location.search);if(q.get("list")&&q.get("film")){const f=FILMS.find(x=>x.id===q.get("film"));if(f)window.addEventListener("load",()=>setTimeout(()=>openTrolley(f),500))}});
  /* every deferred file has run by now, app.js included. If app.js never arrived, the recipes carry on as they are */
  doc.addEventListener("DOMContentLoaded",()=>{if(typeof snackFilm==="function"&&typeof goView==="function")ready()});
})();
