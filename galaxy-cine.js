/* Galaxy Video, the walk through (31 Dec 2026).
   Outside: the shopfront at night fills the screen. Tonight's wall of tapes sits under it.
   Inside: one aisle at a time, a hanging sign, tapes face out on proper shelves by decade.
   At the counter: say what sort of night it is and get a pair of tapes with a note.
   Search, filters, tapes, hire and the member card still come from app.js. */
(function(){
  "use strict";
  const doc=document,$=id=>doc.getElementById(id);
  const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const calm=()=>matchMedia("(prefers-reduced-motion: reduce)").matches;
  const poster=(id,w)=>typeof TMDB_POSTERS!=="undefined"&&TMDB_POSTERS[id]?"https://image.tmdb.org/t/p/"+w+TMDB_POSTERS[id]:"";
  const film=id=>FILMS.find(f=>f.id===id);
  const okNow=f=>f&&!(typeof kidsMode!=="undefined"&&kidsMode&&!isKidSafe(f));
  const el=(cls,html,tag)=>{const e=doc.createElement(tag||"div");e.className=cls;e.innerHTML=html;return e};
  const arrow=d=>`<svg aria-hidden="true" viewBox="0 0 18 18" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3"><path d="${d}"/></svg>`;

  /* the counter. Two tapes and a note for each sort of night */
  const NIGHTS=[
    ["Big scare",[["Jaws (1975)","Tremors (1990)","Stay out of the water. Then stay off the ground."],
      ["Alien (1979)","The Thing (1982)","Somebody in the crew is not feeling well."],
      ["The Shining (1980)","Psycho (1960)","A hotel and a motel. One star each."],
      ["Halloween (1978)","A Nightmare on Elm Street (1984)","Do not babysit. Do not nap."],
      ["Poltergeist (1982)","Gremlins (1984)","Read the rules that come with the house."]]],
    ["Big laugh",[["Ghostbusters (1984)","Beetlejuice (1988)","Two very different ways to clear a house."],
      ["Dumb and Dumber (1994)","The Big Lebowski (1998)","Not one good decision in either."],
      ["Airplane! (1980)","Spaceballs (1987)","A joke every ten seconds. You will miss some."],
      ["Shaun of the Dead (2004)","Hot Fuzz (2007)","Have a Cornetto ready for both."],
      ["Mrs. Doubtfire (1993)","Home Alone (1990)","Two families, one very messy kitchen each."]]],
    ["Big adventure",[["Jurassic Park (1993)","The Goonies (1985)","One bad island. One good map."],
      ["Star Wars (1977)","Back to the Future (1985)","A long time ago, then thirty years back."],
      ["Raiders of the Lost Ark (1981)","Jumanji (1995)","Leave old things where you find them."],
      ["The Princess Bride (1987)","Hook (1991)","Sword fights, and grandad reads one of them out."],
      ["Point Break (1991)","Speed (1994)","Same bloke. Pack a wetsuit and a bus ticket."]]],
    ["Whole family",[["Finding Nemo (2003)","Up (2009)","Under the sea, then over the clouds. Bring tissues."],
      ["Toy Story (1995)","Shrek (2001)","Nobody in the room gets bored, adults included."],
      ["Ratatouille (2007)","Monsters, Inc. (2001)","Look under the hat. Look under the bed."],
      ["E.T. the Extra-Terrestrial (1982)","The NeverEnding Story (1984)","A bike that flies, and a dragon you will want to pat."],
      ["Paddington 2 (2017)","My Neighbor Totoro (1988)","The two kindest tapes in the shop."]]],
    ["Date night",[["When Harry Met Sally... (1989)","Notting Hill (1999)","Argue about it over dinner after."],
      ["Dirty Dancing (1987)","Grease (1978)","Push the couch back first."],
      ["Moonstruck (1987)","Amélie (2001)","Get the good bread."],
      ["Pretty Woman (1990)","10 Things I Hate About You (1999)","Big hair, bigger speeches."],
      ["Titanic (1997)","Ghost (1990)","Take the tissues and the pottery apron."]]],
    ["Good cry",[["The Shawshank Redemption (1994)","Forrest Gump (1994)","Long ones. Worth every minute."],
      ["The Lion King (1994)","Coco (2017)","Ring your dad after."],
      ["Stand by Me (1986)","Dead Poets Society (1989)","For anyone who was ever twelve."],
      ["Field of Dreams (1989)","Rocky (1976)","You will say it is the onions."]]]];
  const pairs=()=>NIGHTS.map(([n,l])=>[n,l.filter(p=>okNow(film(p[0]))&&okNow(film(p[1])))]).filter(x=>x[1].length);

  function counter(){
    if(doc.querySelector(".gx-counter-dlg[open]"))return;
    const trig=doc.activeElement,N=pairs();if(!N.length)return;
    let m=0,s=0;const day=new Date().getDate(),o=doc.createElement("dialog");
    o.className="gx-counter-dlg";o.setAttribute("aria-label","Ask the counter");
    o.innerHTML=`<div class="gx-c"><div class="gx-ctop"><h2 tabindex="-1">What sort of night is it?</h2><div class="gx-moods">${N.map((x,i)=>`<button type="button" data-m="${i}">${esc(x[0])}</button>`).join("")}</div></div><div class="gx-pair" id="gxPair" aria-live="polite"></div><div class="gx-cacts"><button type="button" class="gx-hot" data-both>Watch both</button><button type="button" class="gx-line" data-more>Something else</button></div></div>`;
    const cur=()=>{const l=N[m][1];return l[(s+day)%l.length]};
    const draw=()=>{const [a,b,note]=cur();
      o.querySelectorAll("[data-m]").forEach(x=>x.setAttribute("aria-pressed",String(+x.dataset.m===m)));
      const t=(id,c)=>{const f=film(id);return `<button type="button" class="gx-tape ${c}" data-f="${esc(id)}" aria-label="${esc(f.title)}, ${f.year}. Read the back"><img src="${poster(id,"w342")}" alt=""><span aria-hidden="true">GALAXY</span></button>`};
      $("gxPair").innerHTML=t(a,"a")+t(b,"b")+`<p class="gx-note">${esc(note)}</p>`};
    const close=()=>dismissModal(o);
    o.addEventListener("click",e=>{
      if(e.target===o||e.target.closest("[data-x]"))return close();
      const k=e.target.closest("[data-m]");if(k){m=+k.dataset.m;s=0;try{sfx.clunk()}catch(x){}return draw()}
      if(e.target.closest("[data-more]")){s++;return draw()}
      if(e.target.closest("[data-both]")){const c=cur();close();return openDouble(film(c[0]),film(c[1]))}
      const t=e.target.closest("[data-f]");if(t){const f=film(t.dataset.f);close();openCase(f)}});
    mountModal(o,"h2",trig);draw();
  }

  function build(){
    const shop=$("viewShop");if(!shop||$("gxFront"))return;
    shop.classList.add("gx");
    const front=el("gx-front",`<img src="assets/hero/galaxy-front-1400.webp" srcset="assets/hero/galaxy-front-1000.webp 1000w, assets/hero/galaxy-front-1400.webp 1400w, assets/hero/galaxy-front.webp 1774w" sizes="(max-width:700px) 900px, 1240px" width="1774" height="1057" alt="The Galaxy Video shopfront at night, lights on"><small class="gx-cr">Photo: Mathias Reding, Unsplash</small><div class="gx-door"><p class="gx-open">Open<br>late</p><button type="button" class="gx-hot" id="gxIn">Walk in</button></div>`);front.id="gxFront";
    const mute=shop.querySelector(".quick-mute");if(mute)front.appendChild(mute);
    const wall=el("gx-wall",`<div class="gx-wtop"><h3>On the wall tonight</h3><button type="button" id="gxWallAll">All staff picks</button></div><div class="gx-grid" id="gxGrid"></div>`);
    const ask=el("gx-ask",`<p>Can't decide?</p><button type="button" id="gxAsk">Ask the counter</button>`);
    const sign=el("gx-sign",`<button type="button" class="gx-prev"></button><h3 id="gxName"></h3><button type="button" class="gx-next"></button>`);sign.id="gxSign";
    const old=$("svFront");if(old)old.remove();
    const desk=el("gx-desk","");[".cnt-h","#svBoard","#memberCard",".req-line"].forEach(q=>{const e=shop.querySelector(q);if(e)desk.appendChild(e)});
    if($("shopCal")){const c=el("gx-soon","<h3>Holiday shelves</h3>");c.appendChild($("shopCal"));desk.prepend(c)}
    const inside=el("gx-in","");inside.id="gxIn2";
    [ask,shop.querySelector(".shop-head"),$("shopCount"),$("aisleNav"),sign,$("shopAisles")].forEach(e=>e&&inside.appendChild(e));
    shop.prepend(front,wall,inside,desk);
    const s=$("shopSearch");if(s)s.placeholder="Search the shelves";

    $("gxIn").addEventListener("click",()=>{try{sfx.chime()}catch(e){}
      if(calm())return toEl(inside);front.classList.add("going");setTimeout(()=>{toEl(inside);setTimeout(()=>front.classList.remove("going"),700)},420)});
    $("gxWallAll").addEventListener("click",()=>{const q=$("shopSearch");if(q&&q.value){q.value="";renderShop()}goAisle("Staff picks")});
    $("gxAsk").addEventListener("click",counter);
    $("gxGrid").addEventListener("click",e=>{const t=e.target.closest("[data-f]");if(t)openCase(film(t.dataset.f))});
    sign.addEventListener("click",e=>{const b=e.target.closest("[data-go]");if(b)goAisle(b.dataset.go)});
    const later=()=>{clearTimeout(later.t);later.t=setTimeout(()=>{hang();stock()},30)};
    new MutationObserver(later).observe($("shopAisles"),{childList:true,attributes:true,subtree:false,attributeFilter:["class"]});
    doc.addEventListener("rd-aisle",later);
    later();
  }
  /* ten staff picks face out under the shopfront, a fresh dozen each week */
  let wallKey="";
  function stock(){
    const g=$("gxGrid");if(!g||typeof FILMS==="undefined")return;
    const l=FILMS.filter(f=>isPick(f)&&okNow(f)&&poster(f.id,"w342")).slice(0,10),k=l.map(f=>f.id).join();
    if(k===wallKey)return;wallKey=k;$("gxGrid").parentNode.hidden=l.length<5;
    g.innerHTML=l.slice(0,l.length>=10?10:5).map(f=>`<button type="button" data-f="${esc(f.id)}" aria-label="${esc(f.title)}, ${f.year}"><img src="${poster(f.id,"w342")}" alt="" loading="lazy" decoding="async"></button>`).join("");
  }
  /* the hanging sign for the aisle you are in, with the ones either side */
  const NEON={"Horror":"#ff3d8b","Sci-fi":"#2fd6c8","Family":"#7ee08a","Romance":"#ff8fc0","Comedy and teen":"#ffc42e","Action and cops":"#ff8a3c","Superheroes":"#ff6464","Westerns":"#f0a35a","Late Show":"#ff5a6a","Staff picks":"#fff06a","New release wall":"#ff3d8b","Aussie and Kiwi":"#ffc42e","Christmas":"#7ee08a"};
  const CYCLE=["#ffc42e","#2fd6c8","#ff8fc0","#b79bff"];
  const short=n=>n.replace(" and adventure","").replace(" and cops","").replace(" and teen","").replace(" and mob","").replace("New release wall","New releases").replace(" and Kiwi","");
  function hang(){
    const box=$("shopAisles"),bar=$("gxSign");if(!bar)return;
    const secs=[...box.querySelectorAll(".aisle[data-name]")],i=secs.findIndex(s=>s.classList.contains("here"));
    const on=box.classList.contains("one-aisle")&&i>=0;bar.hidden=!on;if(!on)return;
    const n=secs[i].dataset.name,p=secs[(i-1+secs.length)%secs.length].dataset.name,x=secs[(i+1)%secs.length].dataset.name;
    const h=$("gxName");h.textContent=n;h.style.setProperty("--neon",NEON[n]||CYCLE[i%CYCLE.length]);h.classList.toggle("long",n.length>9);
    const a=bar.querySelector(".gx-prev"),b=bar.querySelector(".gx-next");
    a.dataset.go=p;a.setAttribute("aria-label","Aisle before: "+p);a.innerHTML=arrow("M12 2L5 9l7 7")+`<span>${esc(short(p))}</span>`;
    b.dataset.go=x;b.setAttribute("aria-label","Next aisle: "+x);b.innerHTML=`<span>${esc(short(x))}</span>`+arrow("M6 2l7 7-7 7");
  }

  if(doc.readyState==="loading")doc.addEventListener("DOMContentLoaded",build);else build();
})();
