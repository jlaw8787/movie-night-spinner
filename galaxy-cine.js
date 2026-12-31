/* Galaxy Video stage (cinematic upgrade, step 4).
   Neon purple and teal: a giant GALAXY behind the floating logo, an outline VIDEO over the top,
   the shopfront in a neon frame, and a swipe deck of aisles with real tapes fanned out.
   The shop under it (search, filters, aisles, tapes, hire, member card) is unchanged;
   tapping an aisle just hands off to goAisle(). */
(function(){
  "use strict";
  const doc=document,$=id=>doc.getElementById(id);
  const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  /* one neon colour per aisle, the rest cycle through the shop's stripes */
  const AC={"New release wall":"255,181,71","Comedy and teen":"255,181,71","Family":"120,220,120","Horror":"240,60,70","Sci-fi":"46,211,200",
    "Drama":"190,150,255","Action and cops":"90,140,255","Superheroes":"255,90,90","Romance":"255,110,170","Crime and mob":"240,80,122",
    "Fantasy and adventure":"190,120,255","Westerns":"230,150,70","Musicals":"255,200,90","Around the world":"60,200,160","Late Show":"200,40,60"};
  const CYCLE=["240,80,122","255,181,71","46,211,200","190,120,255"];
  const acOf=(n,i)=>AC[n]||(/christmas|holiday|halloween|easter|valentine/i.test(n)?"230,60,70":CYCLE[i%CYCLE.length]);

  function build(){
    const shop=$("viewShop");if(!shop||$("gvStage"))return;
    const hero=doc.createElement("div");hero.className="gv-stage";hero.id="gvStage";
    hero.innerHTML=`<div class="gv-glow" aria-hidden="true"></div>
      <div class="gv-big" aria-hidden="true">BE KIND</div>
      <picture><source type="image/webp" srcset="assets/brand/galaxy-video-cut-800.webp 800w, assets/brand/galaxy-video-cut-1200.webp 1200w" sizes="(max-width:640px) 78vw, 420px"><img class="gv-logo" src="assets/brand/galaxy-video-cut-800.webp" alt="Galaxy Video, entertainment out of this world" width="800" height="533"></picture>
      <div class="gv-big line" aria-hidden="true">REWIND</div>
      <div class="gv-intro"><div class="gv-stripes" aria-hidden="true"></div><p>The video store inside the cinema. Walk the aisles, grab a tape, take the menu home.</p></div>`;
    shop.insertBefore(hero,shop.firstChild);

    /* the shopfront is at the foot of the shop now, so its sound button moves up to the logo */
    const front=$("svFront"),mute=front&&front.querySelector(".quick-mute");if(mute)hero.appendChild(mute);if(front&&!front.querySelector(".gv-open")){front.classList.add("gv-neon");const t=doc.createElement("span");t.className="gv-open";t.setAttribute("aria-hidden","true");t.textContent="OPEN LATE";front.appendChild(t)}

    const deck=doc.createElement("div");deck.className="gv-walk";deck.id="gvWalk";
    deck.innerHTML=`<h3 class="gv-h">Walk the aisles</h3><p class="gv-sub">Swipe through the shop, tap an aisle to walk down it.</p><div class="gv-deck" id="gvDeck"></div>`;
    const nav=$("aisleNav");shop.insertBefore(deck,nav||$("shopAisles"));
    $("gvDeck").addEventListener("click",e=>{const c=e.target.closest(".gv-aisle");if(!c)return;
      if(typeof goAisle==="function")goAisle(c.dataset.go||null);
      const tgt=$("aisleNav")&&!$("aisleNav").hidden?$("aisleNav"):$("shopAisles");if(typeof toEl==="function")toEl(tgt);else tgt.scrollIntoView()});
    fill();
    const later=()=>{clearTimeout(fill.t);fill.t=setTimeout(fill,60)};
    new MutationObserver(later).observe($("shopAisles"),{childList:true,attributes:true,attributeFilter:["class"]});
    ["shopSearch","shopDecade","shopSvc","shopUnwatched"].forEach(id=>{const el=$(id);if(el){el.addEventListener("input",later);el.addEventListener("change",later)}});
    if($("aisleNav"))$("aisleNav").addEventListener("click",later);
  }

  /* the deck follows whatever the shop is showing now, so search, filters and kids mode carry through */
  function fill(){
    const box=$("gvDeck"),wrap=$("gvWalk");if(!box)return;
    const secs=[...doc.querySelectorAll("#shopAisles .aisle[data-name]")].filter(s=>!s.closest(".aisles-later"));
    /* the deck is the way in to the shop: it steps aside while you search, filter or walk an aisle,
       and while it shows, the old aisle strip stays out of the way so there's only one picker */
    const v=id=>{const el=$(id);return el?(el.type==="checkbox"?el.checked:String(el.value||"").trim()):""};
    const busy=!!(v("shopSearch")||v("shopDecade")||v("shopSvc")||v("shopUnwatched"));
    let walking=false;try{walking=typeof hereAisle!=="undefined"&&!!hereAisle}catch(e){}
    const show=secs.length>=2&&!busy&&!walking;
    wrap.hidden=!show;doc.body.classList.toggle("gv-deck-on",show);
    if(!show)return;
    box.innerHTML=secs.map((s,i)=>{
      const n=s.dataset.name,c=+s.dataset.count||0;
      /* covers from the poster list itself (the shelf may still be showing its lazy-load placeholder), same size the tapes use */
      const imgs=[...s.querySelectorAll(".shelf .tape[data-id]")].map(t=>{const p=typeof TMDB_POSTERS!=="undefined"&&TMDB_POSTERS[t.dataset.id];return p?"https://image.tmdb.org/t/p/w185"+p:""}).filter(Boolean).slice(0,3);
      const k=imgs.length;
      const fan=imgs.map((src,j)=>{const o=j-(k-1)/2;return `<span class="gv-vhs" style="--o:${o}"><img src="${esc(src)}" alt="" loading="lazy" decoding="async"></span>`}).join("");
      return `<button type="button" class="gv-aisle" data-go="${esc(n)}" style="--ac:${acOf(n,i)}"><span class="gv-an">${esc(n)}</span><span class="gv-ac">${c} tape${c==1?"":"s"}</span><span class="gv-fan" aria-hidden="true">${fan}</span><span class="gv-go">Walk down this aisle</span></button>`;
    }).join("");
  }

  if(doc.readyState==="loading")doc.addEventListener("DOMContentLoaded",build);else build();
})();
