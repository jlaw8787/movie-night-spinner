/* Snack Lab: the Candy bar as a snack recipe section (replaces the price board, combos, glass case and tray drawn by app.js).
   Reads window.SNACKS (films.js + snack-world.js). Adding a snack still goes through snackSet() in app.js,
   so the prep sheet, shopping list and "goes well with" keep working. renderSnacks() is replaced here; app.js is untouched. */
(function(){
  "use strict";
  const doc=document,$=id=>doc.getElementById(id);
  if(!window.SNACKS||!$("snackCounter"))return;
  const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const by=()=>SNACK_BY(),mins=x=>(x.prep_min||0)+(x.cook_min||0),made=x=>x.kind==="make";
  const vegOnly=()=>typeof DIET!=="undefined"&&DIET.veg,ok=x=>!vegOnly()||x.veg;
  const FILTERS=[
    ["all","All",()=>true],["world","Round the world",x=>!!x.from],["chef","Chef's snacks",x=>x.chef],["quick","15 minutes or less",x=>mins(x)<=15],
    ["nocook","No cooking",x=>!x.cook_min],["crowd","Feed a crowd",x=>x.crowd],["kids","Kids can help",x=>x.kids]];
  const RAILS=[
    ["world","Round the world","What the rest of the planet snacks on",x=>!!x.from],
    ["chef","Chef's snacks","A bit more care, a lot more flavour",x=>x.chef&&!x.from],
    ["pop","The popcorn pot","Start with the classic, then go further",x=>x.cat==="Popcorn"&&!x.from&&!x.chef],
    ["hot","Hot from the kitchen","For when popcorn won't cut it",x=>(x.cat==="Hot"||x.cat==="Savoury")&&!x.from&&!x.chef],
    ["party","Birthday party table","The ones you grew up on",x=>x.cat==="Retro"||x.cat==="Chocolate"],
    ["drink","Floats, slushies and shakes","In a tall glass, with a straw",x=>x.cat==="Drinks"]];
  /* the weaker photos sit at the end of their row */
  const LAST={"cheerios":3,"pretzels":2,"dagwood-dogs":1};
  let cat="all";

  /* snack of the week: turns over on Mondays */
  const WEEK=["gildas","caramel-popcorn","karaage","miso-popcorn","samosas","pao-de-queijo","churros","halloumi-fries","esquites","souvlaki"];
  function week(){const n=Math.floor((Date.now()-new Date(2026,11,28))/6048e5),l=WEEK.map(id=>by()[id]).filter(x=>x&&ok(x));return l.length?l[((n%l.length)+l.length)%l.length]:null}

  const time=x=>{const m=mins(x);return m>=60?`${Math.floor(m/60)} hr${m%60?` ${m%60} min`:""}`:`${m} min`};
  const pic=(x,w,h)=>`<img src="${esc(x.img)}" alt="" width="${w}" height="${h}" loading="lazy" decoding="async">`;
  const card=(x,on)=>`<li><button type="button" class="sl-card" data-sl="${esc(x.id)}" aria-haspopup="dialog">${pic(x,360,270)}<span class="sl-n">${esc(x.n)}</span><span class="sl-m">${time(x)}${x.from?`, ${esc(x.from)}`:""}</span>${on.has(x.id)?'<span class="sl-on">On tonight</span>':""}</button></li>`;

  /* the site header stays on screen, so the filters stop under it */
  function headH(){const t=doc.querySelector("header.top");return t&&/sticky|fixed/.test(getComputedStyle(t).position)?t.offsetHeight:0}
  addEventListener("resize",()=>{const b=$("snackCounter");if(b)b.style.setProperty("--sl-top",headH()+"px")});
  function render(){
    const box=$("snackCounter");if(!box)return;box.style.setProperty("--sl-top",headH()+"px");
    const f=snackFilm(),on=new Set(f?snackPicks(f):[]),all=window.SNACKS.filter(ok),make=all.filter(x=>made(x)&&x.img),keep={};
    box.querySelectorAll("[data-rail]").forEach(r=>{keep[r.dataset.rail]=r.scrollLeft});
    let h="";
    if(f&&on.size)h+=`<div class="sl-tonight"><p><b>${on.size} snack${on.size===1?"":"s"}</b> with ${esc(f.title)}</p><button type="button" data-sl-list>Shopping list</button></div>`;
    h+=`<div class="sl-chips" role="group" aria-label="Choose snacks" data-rail="chips">${FILTERS.map(([k,n,t])=>`<button type="button" data-sl-cat="${k}" aria-pressed="${k===cat}">${n}</button>`).join("")}</div>`;
    const rail=(k,t,s,l)=>l.length?`<section class="sl-sec" aria-labelledby="sl-${k}"><h3 id="sl-${k}">${t}</h3><p>${s}</p><ul class="sl-rail" data-rail="${k}">${l.map(x=>card(x,on)).join("")}</ul></section>`:"";
    if(cat==="all"){
      const w=week();
      if(w)h+=`<button type="button" class="sl-week" data-sl="${esc(w.id)}" aria-haspopup="dialog">${pic(w,960,720)}<span class="sl-wk">Snack of the week</span><span class="sl-wn">${esc(w.n)}</span><span class="sl-wf">${esc(w.fact||w.note)}</span><span class="sl-wb">Get the recipe</span></button>`;
      if(f){const l=snackPref(f).map(id=>by()[id]).filter(x=>x&&made(x)&&x.img).slice(0,6);h+=rail("film",`Good with ${esc(f.title)}`,"Picked to sit next to tonight's menu",l)}
      h+=RAILS.map(([k,t,s,test])=>rail(k,t,s,make.filter(x=>test(x)&&x!==w).sort((a,b)=>(LAST[a.id]||0)-(LAST[b.id]||0)))).join("");
      const buy=all.filter(x=>!made(x)&&x.img);
      h+=`<section class="sl-sec" aria-labelledby="sl-buy"><h3 id="sl-buy">Grab it from the shop</h3><p>${f?`Tap one and it goes on the list for ${esc(f.title)}`:"No recipe, no shame"}</p><ul class="sl-rail buy" data-rail="buy">${buy.map(x=>`<li>${f?`<button type="button" class="sl-buy" data-sl-add="${esc(x.id)}" aria-pressed="${on.has(x.id)}">`:'<div class="sl-buy">'}${pic(x,160,160)}<span>${esc(x.n)}</span>${f?`<small>${on.has(x.id)?"On the list":"Add"}</small></button>`:"</div>"}</li>`).join("")}</ul></section>`;
    }else{
      const F=FILTERS.find(x=>x[0]===cat),l=make.filter(F[2]);
      h+=`<section class="sl-sec" aria-labelledby="sl-g"><h3 id="sl-g">${F[1]}</h3><p>${l.length} recipe${l.length===1?"":"s"}</p><ul class="sl-grid">${l.map(x=>card(x,on)).join("")}</ul></section>`;
    }
    box.innerHTML=h+snackCredits();
    box.querySelectorAll("[data-rail]").forEach(r=>{if(keep[r.dataset.rail])r.scrollLeft=keep[r.dataset.rail]});
  }

  /* ingredient lines, scaled from 4 */
  const FR={.25:"¼",.5:"½",.75:"¾"},PL=[["egg","eggs"],["lemon","lemons"],["lime","limes"],["corn cob","corn cobs"],["garlic clove","garlic cloves"],["long green chilli","long green chillies"],["small hot red chilli","small hot red chillies"],["pita bread","pita breads"],["spring onion","spring onions"],["nori sheet","nori sheets"]];
  function line(i,k){
    let q=i.q*k,u=i.u,n=i.item;
    if(u==="g"||u==="ml"){q=q<20?Math.round(q):Math.round(q/5)*5;if(q>=1000){q=Math.round(q/100)/10;u=u==="g"?"kg":" litres"}else if(u==="ml")u="ml";return `${q}${u} ${n}`}
    q=u?Math.round(q*4)/4:(q<1?Math.max(.5,Math.round(q*2)/2):Math.ceil(q-.01));
    const w=Math.floor(q),t=(w||"")+(FR[q-w]||"")||"¼";
    if(!u){const p=PL.find(p=>p[0]===n||p[1]===n);if(p)n=q>1?p[1]:p[0];else if(q>1)n=n.replace(/^bunch /,"bunches ").replace(/^piece /,"pieces ")}
    if(u==="l")return `${t} litre${q>1?"s":""} ${n}`;
    return `${t}${u?" "+u+(u==="cup"&&q>1?"s":""):""} ${n}`;
  }

  function open(id,trigger){
    const x=by()[id];if(!x||!made(x))return;
    const o=doc.createElement("dialog");o.className="sl-dlg";o.setAttribute("aria-modal","true");o.setAttribute("aria-label",`${x.n} recipe`);
    let G=4,said="";const got=new Set();
    const text=()=>`${x.n} (serves ${G})\n\n${x.ingredients.map(i=>"- "+line(i,G/4)).join("\n")}\n\n${location.origin}/?snack=${encodeURIComponent(x.id)}`;
    const draw=()=>{const f=snackFilm(),on=f&&snackPicks(f).includes(x.id),sc=o.querySelector(".sl-sheet"),top=sc?sc.scrollTop:0,act=doc.activeElement&&o.contains(doc.activeElement)?doc.activeElement.getAttribute("data-k"):null;
      o.innerHTML=`<div class="sl-sheet"><div class="sl-hero"><img src="${esc(x.img)}" alt="${esc(x.n)}" width="960" height="720">${x.credit?`<a class="sl-cr" href="${esc(x.credit.url)}" target="_blank" rel="noopener">Photo: ${esc(x.credit.by)}, ${esc(x.credit.lic)}</a>`:""}<button type="button" class="x sl-x" aria-label="Close" data-a="x" data-k="x">&times;</button></div>
      <div class="sl-body"><h2>${esc(x.n)}</h2><p class="sl-note">${esc(x.note)}</p>
      <p class="sl-facts">${[time(x),x.from,x.veg?"Vegetarian":""].filter(Boolean).map(s=>`<span>${esc(s)}</span>`).join("")}</p>
      ${x.fact?`<p class="sl-fact">${esc(x.fact)}</p>`:""}
      <div class="sl-h"><h3>What you need</h3><div class="sl-serve" role="group" aria-label="Serves"><button type="button" data-a="-" data-k="-" aria-label="Fewer people"${G<=2?" disabled":""}>&minus;</button><output aria-live="polite">Serves ${G}</output><button type="button" data-a="+" data-k="+" aria-label="More people"${G>=40?" disabled":""}>+</button></div></div>
      <ul class="sl-ing">${x.ingredients.map((i,n)=>`<li><label><input type="checkbox" data-i="${n}" data-k="i${n}"${got.has(n)?" checked":""}><span>${esc(line(i,G/4))}</span></label></li>`).join("")}</ul>
      <h3>How to make it</h3>${G!==4?'<p class="sl-small">The steps are written for 4, so scale any amounts in them too.</p>':""}
      <ol class="sl-steps">${x.steps.map(s=>`<li><p>${esc(s.text)}</p></li>`).join("")}</ol>
      ${x.tip?`<div class="sl-tip"><h3>Chef's tip</h3><p>${esc(x.tip)}</p></div>`:""}
      ${x.make_ahead?`<p class="sl-ahead"><b>Get ahead:</b> ${esc(x.make_ahead)}.</p>`:""}</div></div>
      <div class="sl-foot"><p class="sl-msg" role="status">${esc(said)}</p><div>${f?`<button type="button" class="gold" data-a="add" data-k="add" aria-pressed="${!!on}">${on?`On tonight's list`:`Add to ${f.title.length>18?"tonight's film":esc(f.title)}`}</button>`:'<button type="button" class="gold" data-a="spin" data-k="spin">Spin a film for it</button>'}<button type="button" data-a="share" data-k="share">Share</button></div></div>`;
      o.querySelector(".sl-sheet").scrollTop=top;if(act){const b=o.querySelector(`[data-k="${act}"]`);if(b)b.focus({preventScroll:true})}};
    o.addEventListener("change",e=>{const n=e.target.dataset.i;if(n==null)return;e.target.checked?got.add(+n):got.delete(+n)});
    o.addEventListener("click",async e=>{
      if(e.target===o){dismissModal(o);return}
      const b=e.target.closest("[data-a]");if(!b)return;const a=b.dataset.a;said="";
      if(a==="x")dismissModal(o);
      else if(a==="-"||a==="+"){G=Math.min(40,Math.max(2,G+(a==="+"?2:-2)));draw()}
      else if(a==="add"){toggle(x.id);draw()}
      else if(a==="spin"){dismissModal(o);goView("wheel")}
      else if(a==="share"){try{if(navigator.share)await navigator.share({title:x.n,text:text()});else{await navigator.clipboard.writeText(text());said="Recipe list copied.";draw()}}catch(err){if(!err||err.name!=="AbortError"){said="Couldn't share that. Try again.";draw()}}}
    });
    draw();mountModal(o,".sl-x",trigger);
  }
  function toggle(id){const f=snackFilm();if(!f)return;const ids=snackPicks(f),i=ids.indexOf(id);if(i<0)ids.push(id);else ids.splice(i,1);snackSet(f,ids,`${by()[id].n} ${i<0?"added to":"taken off"} tonight's list`)}

  doc.addEventListener("click",e=>{
    const view=$("viewCrave");if(!view||!view.contains(e.target))return;
    const s=e.target.closest("[data-sl]");if(s){open(s.dataset.sl,s);return}
    const c=e.target.closest("[data-sl-cat]");
    if(c){cat=c.dataset.slCat;render();const b=view.querySelector(`[data-sl-cat="${cat}"]`);if(b){b.focus({preventScroll:true});b.scrollIntoView({block:"nearest",inline:"center"})}const ch=view.querySelector(".sl-chips"),y=ch.getBoundingClientRect().top;if(y<=headH()+2)scrollTo({top:$("snackCounter").getBoundingClientRect().top+scrollY-headH()});return}
    const a=e.target.closest("[data-sl-add]");if(a){const id=a.dataset.slAdd;toggle(id);const b=view.querySelector(`[data-sl-add="${CSS.escape(id)}"]`);if(b)b.focus({preventScroll:true});return}
    if(e.target.closest("[data-sl-list]")){const f=snackFilm();if(f)openTrolley(f)}
  });

  window.renderSnacks=render;
  window.snackLab={open,random(){const l=window.SNACKS.filter(x=>made(x)&&x.img&&ok(x));return l[Math.floor(Math.random()*l.length)].id}};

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
.sl-rail,.sl-grid{list-style:none;margin:0;padding:0}
.sl-rail{display:grid;grid-auto-flow:column;grid-auto-columns:min(62vw,250px);gap:14px;overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:none;margin:0 -14px;padding:0 14px 4px;scroll-padding:0 14px}
.sl-rail li{scroll-snap-align:start;min-width:0}
.sl-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:24px 14px}
.sl-card{position:relative;display:block;width:100%;padding:0;border:0;background:none;color:#f4ede3;text-align:left;cursor:pointer}
.sl-card img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:12px;background:#241013}
.sl-grid .sl-card img{aspect-ratio:1}
.sl-n{display:block;margin-top:10px;font:400 21px/1.15 Anton,Impact,sans-serif;letter-spacing:.01em}
.sl-m{display:block;margin-top:4px;font:400 15px/1.35 var(--f-body);color:#d9c6ac}
.sl-on{position:absolute;left:8px;top:8px;padding:5px 10px;border-radius:12px;background:#d9a441;color:#1d1404;font:600 14px/1.1 var(--f-body)}
.sl-rail.buy{grid-auto-columns:116px}
.sl-buy{display:block;width:100%;padding:0;border:0;background:none;color:#f4ede3;text-align:left;font:400 15px/1.3 var(--f-body)}
button.sl-buy{cursor:pointer}
.sl-buy img{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:cover;border-radius:12px;background:#241013;margin-bottom:8px}
.sl-buy span,.sl-buy small{display:block}.sl-buy small{font:600 14px/1.3 var(--f-body);color:#ffd987;margin-top:3px}
.sl-buy[aria-pressed=true] img{outline:3px solid #d9a441;outline-offset:-3px}
#viewCrave :is(.sl-card,.sl-week,.sl-buy,.sl-chips button,.sl-tonight button):focus-visible,.sl-dlg :focus-visible{outline:3px solid #ffe3a1;outline-offset:3px}
.sl-dlg{position:fixed;inset:0;padding:0;background:rgba(5,2,3,.8);color:#f4ede3}
.sl-dlg[open]{display:flex;flex-direction:column;align-items:center}
.sl-dlg::backdrop{background:none}
.sl-sheet{flex:1;min-height:0;width:100%;max-width:640px;overflow-y:auto;overscroll-behavior:contain;background:#14080b}
.sl-hero{position:relative}
.sl-hero img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;background:#241013}
.sl-cr{position:absolute;right:0;bottom:0;padding:3px 7px;background:rgba(0,0,0,.6);color:#f4ede3;font:400 10px/1.3 var(--f-body);text-decoration:none;max-width:80%}
.sl-dlg .sl-x{position:fixed;top:max(12px,env(safe-area-inset-top));right:max(12px,calc(50% - 308px));z-index:3;width:46px;height:46px;border:0;border-radius:50%;background:#14080b;color:#f4ede3;font:400 28px/1 var(--f-body);cursor:pointer}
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
@media (min-width:760px){.sl-chips{flex-wrap:wrap}.sl-week{min-height:480px;padding:40px;justify-content:center}.sl-week img{left:auto;right:0;width:62%;height:100%;aspect-ratio:auto}.sl-week::after{background:linear-gradient(90deg,#1a0d10 38%,rgba(26,13,16,.5) 52%,transparent 66%)}.sl-wf{max-width:17em}.sl-sec h3{font-size:34px}.sl-grid{grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}.sl-rail.buy{grid-auto-columns:140px}.sl-dlg[open]{padding:3vh 0}.sl-sheet{border-radius:16px 16px 0 0}.sl-foot{border-radius:0 0 16px 16px}.sl-dlg .sl-x{top:calc(3vh + 14px)}}
`;doc.head.appendChild(css);

  if(!$("viewCrave").hidden)render();
  /* a shared recipe link opens on its recipe */
  try{const id=new URLSearchParams(location.search).get("snack");if(id&&by()[id]&&made(by()[id]))window.addEventListener("load",()=>setTimeout(()=>{doc.querySelectorAll("dialog.welcome[open]").forEach(d=>dismissModal(d));goView("crave",true);open(id,null)},400))}catch(e){}
})();
