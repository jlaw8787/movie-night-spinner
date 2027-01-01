/* The Games room: Play the movie (31 Dec 2026, after the six reviewer check, docs/games-room-review.md).
   A ring of real film posters turns once when you arrive, then your thumb drives it. The front film's game card slides out from behind it.
   Under it, every game as a poster with its card tucked behind, with filters for players and the sort of fun. The search at the top finds games in here.
   The games themselves are listed in friends.js (RDPlay.games). Card pictures are card.webp (480 wide, the ring) and card-s.webp (200 wide, the wall) in the kits repo. No card-s? It uses card.webp.
   Adding a game: put its page name in one line of BANDS, and in ONE, THREE, FOUR or PAIR if it does not suit two or more. A game in no line still shows under All games. */
(function(){
  "use strict";
  /* id, name, two old band colours (not used now), lead card, then the games by page name */
  const BANDS=[
    ["film","While the|film plays","#17386b","#ffd23f","beach-bingo",""],
    ["mind","Read their|mind","#16211c","#8ee04e","esp","esp wishes ten-foods twelve-words sorting-hat campfire twenty-questions where-to in-common find-someone what-am-i"],
    ["bluff","Bluff|and lie","#c4241c","#ffeccb","aztec-gold","an-offer the-cut contraband aztec-gold fact-or-bluff hide-three bluff-the-expert sit-in-a-circle the-wink who-bears-it the-rat guilty-or-not real-or-rekall spot-the-replicant the-swap battle-of-wits first-clean-shot dream-job alias fish-story product-placement hide-the-scarab"],
    ["act","Act|it up","#f4a9c4","#5a0f33","pull-a-face","bad-jokes take-it-literally breaking-news say-it speak-whale pull-a-face big-face straight-face sound-check forest-talk clap-it-back sell-it talk-your-way-in good-vibes freeze stare-down quick-draw ants-eye-view ninny-muggins summon-me five-notes tear-it engine-noise coop-charades campfire-clues stay-polite beep-talk badge-hunt the-invention imaginary-feast cartoon-physics family-dinner silent-picture shape-shift pulp-novel race-caller ring-name"],
    ["race","Beat|the clock","#f07a1c","#1d0d02","fifty-seconds","fifty-seconds shrimp-list hot-seat categories twenty-seconds detroit-or-bh mathletes hidden la-or-hk answer-the-phone hero-or-villain partners count-the-beat last-standing the-order out-of-the-maze anagrams grab-it up-and-down carpet-ride eleven-seconds rope-team keep-it-spinning chopstick-challenge"],
    ["dice","Roll|the dice","#1f6b3c","#f6e7b4","jungle-run","jungle-run fill-the-canister twenty-one higher-lower dice-baseball bunny-home over-or-under drill-deep anyone-can-cook four-elements whatever storm-duel buy-or-sell judgment-day"],
    ["side","Pick|a side","#f3e6c8","#a5161f","barbershop-debate","most-likely barbershop-debate objection caption-contest last-brownie incident-report explain-yourself excuse ligers dare-ladder mission-fix"],
    ["sharp","Look|sharp","#ffc93c","#3a1206","the-tangle","dig-at-tanis gopher-holes heat-vision motion-tracker sneak-up find-the-pea multiply the-tangle flick-golf trust-your-feelings stack-training sharp-eyes spot-the-change feet-up teacher-says mother-says crane-stance moving-day coat-check stepping-stones combination highland-games island-time bobsled-run cornfield-ball ask-nicely fine-machine statues the-vault hot-and-cold princess-lessons robot-moves"],
    ["know","Know|your stuff","#6b3416","#ffe0a8","excellent-or-bogus","excellent-or-bogus guess-the-year pub-quiz six-steps real-paint whats-it-worth before-or-after then-or-now party-hangman whose-pet"]];
  const SHORT={film:"While it plays",mind:"Read minds",bluff:"Bluff",act:"Act it up",race:"Beat the clock",dice:"Roll the dice",side:"Pick a side",sharp:"Look sharp",know:"Film buffs"};
  /* fewest players, where it is not two. Read from each game's own min and oneMin */
  const ONE="ten-frames what-happened-first undercover-report beach-bingo how-many-times whose-pet last-one-standing night-in-order detroit-or-bh take-the-stairs hidden one-in-a-million food-bracket build-the-phone flick-golf who-cops-it stepping-stones helicopter-list guess-the-year the-tangle which-fork judges-card trust-your-feelings party-hangman fill-the-chest out-of-the-maze anagrams real-paint twenty-one who-said-it moving-day kansas-or-oz lock-on categories up-and-down what-year coat-check find-the-pea".split(" ");
  const THREE="first-clean-shot wishes barbershop-debate most-likely incident-report objection explain-yourself mother-says last-brownie sneak-up caption-contest who-bears-it sit-in-a-circle last-standing freeze guilty-or-not sharp-eyes talk-your-way-in the-swap teacher-says real-or-rekall spot-the-replicant mission-fix bluff-the-expert statues the-vault ask-nicely princess-lessons robot-moves".split(" ");
  const FOUR="the-wink the-rat partners".split(" ");
  /* made for exactly two */
  const PAIR="contraband dice-baseball dig-at-tanis gopher-holes heat-vision jungle-run multiply ten-foods twenty-questions".split(" ");
  /* the films that take turns on the ring, and lead the wall */
  const STARS="jaws-1975 ghostbusters-1984 jurassic-park-1993 back-to-the-future-1985 home-alone-1990 grease-1978 the-big-lebowski-1998 die-hard-1988 jumanji-1995 pulp-fiction-1994 the-goonies-1985 e-t-the-extra-terrestrial-1982 star-wars-1977 shrek-2001 top-gun-1986 the-matrix-1999 dirty-dancing-1987 beetlejuice-1988 toy-story-1995 rocky-1976 the-princess-bride-1987 titanic-1997 gremlins-1984 the-lion-king-1994 dumb-and-dumber-1994 the-karate-kid-1984 forrest-gump-1994 the-breakfast-club-1985 alien-1979 goodfellas-1990".split(" ");
  const slug=u=>u.replace(/^.*\/|\.html$/g,"");
  const least=s=>ONE.includes(s)?1:THREE.includes(s)?3:FOUR.includes(s)?4:2;
  const most=s=>PAIR.includes(s)?2:99;
  const E=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const plain=s=>s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/['\u2019.]/g,"").replace(/[^a-z0-9 ]/g," ").replace(/ +/g," ").trim();
  const $=id=>document.getElementById(id);
  const calm=()=>matchMedia("(prefers-reduced-motion: reduce)").matches;
  const here=()=>document.body.classList.contains("in-games");
  const snap=()=>{try{sfx.clunk()}catch(e){}try{buzz(12)}catch(e){}};
  const base=()=>(window.KIT_BASE==null?"https://kits.reeldinner.com/":window.KIT_BASE)+"assets/kits/";
  const poster=(g,w)=>typeof TMDB_POSTERS!=="undefined"&&TMDB_POSTERS[g.f.id]?"https://image.tmdb.org/t/p/"+w+TMDB_POSTERS[g.f.id]:"";
  const pimg=(g,sizes,lazy)=>`<img src="${E(poster(g,"w342"))}" srcset="${E(poster(g,"w185"))} 185w, ${E(poster(g,"w342"))} 342w, ${E(poster(g,"w500"))} 500w" sizes="${sizes}" alt="" width="342" height="513"${lazy?' loading="lazy"':""} decoding="async" draggable="false">`;
  const who=g=>g.max===2?"Just for two":g.min===1?"1 or more players":g.min+" or more players";
  let L=[],pl=0,kind="all",az=false;
  try{pl=Math.min(5,Math.max(0,+localStorage.getItem("rd-players")||0))}catch(e){}

  function list(){
    const G=window.RDPlay&&RDPlay.games;if(!G)return [];
    return Object.keys(G).map(k=>{const f=RDPlay.find(k);if(!f)return null;const g=G[k],s=slug(g[0]);
      const b=g[3]?"film":(BANDS.find(b=>b[5].split(" ").includes(s))||["more"])[0],star=STARS.indexOf(k);
      return {k,f,s,b,star,url:g[0],name:g[1],line:g[2],min:least(s),max:most(s),az:plain(f.title).replace(/^(the|a|an) /,""),q:" "+plain([f.title,g[1],f.year].join(" ")),q2:" "+plain(g[2])}}).filter(Boolean);
  }
  const fits=(g,n,k)=>(k==="all"||g.b===k)&&(!n||(g.min<=n&&g.max>=n));

  /* ---------- the ring ---------- */
  let ring=[],a=0,raf=0,front=-1,K=1,Rx=172,spun=false;
  function pickRing(){
    const S=L.filter(g=>g.star>=0).sort((x,y)=>x.star-y.star),day=Math.floor(Date.now()/864e5);let lead=null;try{const w=weekPick();lead=w&&L.find(g=>g.f.id===w.id)}catch(e){}
    /* the first eight are the biggest films every day, the rest take turns */
    const big=S.filter(g=>g!==lead&&g.star<10),rest=S.filter(g=>g!==lead&&g.star>=10);
    const turn=rest.map((_,i)=>rest[(i+day*3)%rest.length]);
    const out=[lead,...big.slice(0,7),...turn,...big.slice(7),...L].filter(Boolean);
    return out.filter((g,i)=>out.indexOf(g)===i).slice(0,Math.min(10,L.length));
  }
  function size(){
    const st=$("pmStage");if(!st)return;const w=st.clientWidth,wide=innerWidth>=900;
    K=wide?Math.min(1.5,Math.max(.8,(innerHeight-478)/282)):Math.min(1.12,Math.max(.7,(innerHeight-383)/282));Rx=wide?Math.min(w*.36,430):Math.min(172*K,w*.44);
    st.style.setProperty("--k",K);frame();
  }
  function frame(){
    const N=ring.length;if(!N)return;const now=((Math.round(a)%N)+N)%N,off=Math.abs(a-Math.round(a)),set=Math.max(0,1-off*2.6);
    ring.forEach((r,i)=>{
      let d=((i-a)%N+N)%N;if(d>N/2)d-=N;r.d=d;
      const t=d*Math.PI*2/N,z=Math.cos(t),q=(z+1)/2,near=Math.max(0,1-Math.abs(d)*2.6);
      const x=Math.sin(t)*Rx-32*K*near,y=-(1-z)*32*K,s=.4+.6*Math.pow(q,1.4);
      r.el.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)}) rotate(${(-3*near).toFixed(1)}deg)`;
      r.el.style.zIndex=near?200:Math.round(100+z*80);r.sh.style.opacity=(.74*(1-Math.pow(q,1.6))).toFixed(2);
    });
    const c=$("pmCard");c.style.opacity=set>0?1:0;c.style.transform=`translate(${(62*K*set).toFixed(1)}px,${(6*K*set).toFixed(1)}px) rotate(${(9*set).toFixed(1)}deg)`;
    if(now!==front){front=now;tell()}
  }
  function tell(){
    const g=ring[front].g,c=$("pmCardImg");c.style.visibility="visible";c.src=base()+g.k+"/card.webp";
    $("pmFilm").textContent=g.f.title;const n=$("pmName");n.textContent=g.name;n.classList.toggle("long",g.name.length>21);
    $("pmLine").textContent=g.line;$("pmWho").textContent=who(g)+(g.b==="film"?", while the film plays":"");$("pmPlay").href=g.url;
    ring.forEach((r,i)=>{r.el.setAttribute("aria-label",i===front?`Play ${r.g.name}, the ${r.g.f.title} game`:`${r.g.f.title}: ${r.g.name}`);r.el.tabIndex=Math.abs(r.d)<1.5?0:-1});
  }
  function roll(to,ms){
    cancelAnimationFrame(raf);to=Math.round(to);if(calm()){a=to;return frame()}
    const a0=a,t0=performance.now();let last=Math.round(a0);
    const step=t=>{const k=Math.min(1,Math.max(0,(t-t0)/ms)),e=1-Math.pow(1-k,3);a=k<1?a0+(to-a0)*e:to;frame();
      if(ms>900&&Math.round(a)!==last){last=Math.round(a);try{tick()}catch(x){}}
      if(k<1)raf=requestAnimationFrame(step);else{a=((to%ring.length)+ring.length)%ring.length;snap()}};
    raf=requestAnimationFrame(step);
  }
  const face=g=>`${pimg(g,"(min-width:900px) 258px, 180px")}<i></i>`;
  function fillRing(){
    const st=$("pmRing");st.innerHTML=pickRing().map((g,i)=>`<button type="button" class="pm-p" data-i="${i}">${face(g)}</button>`).join("");
    const G=pickRing();ring=[...st.children].map((el,i)=>({el,g:G[i],sh:el.querySelector("i"),d:0}));a=0;front=-1;
  }
  function surprise(){
    let P=L.filter(g=>fits(g,pl,kind)&&g!==ring[front].g);if(!P.length)P=L.filter(g=>g!==ring[front].g);if(!P.length)return;
    const g=P[Math.floor(Math.random()*P.length)],N=ring.length;let i=ring.findIndex(r=>r.g===g);
    /* a film that is not on the ring slips in round the back, where it is dark */
    if(i<0){i=(front+Math.floor(N/2))%N;const r=ring[i];r.g=g;r.el.innerHTML=face(g);r.sh=r.el.querySelector("i")}
    new Image().src=base()+g.k+"/card.webp";const now=Math.round(a);roll(now+N+((i-now)%N+N)%N,1700);
  }
  function drive(){
    const st=$("pmStage");let x0=null,a0=0,moved=false;
    st.addEventListener("pointerdown",e=>{if(e.button)return;cancelAnimationFrame(raf);x0=e.clientX;a0=a;moved=false});
    addEventListener("pointermove",e=>{if(x0==null)return;const d=e.clientX-x0;if(Math.abs(d)>8)moved=true;if(moved){a=a0-d/(150*K);frame()}});
    const end=e=>{if(x0==null)return;const d=e.clientX-x0;x0=null;if(!moved){if(a!==Math.round(a))roll(a,300);return}
      let to=Math.round(a);if(to===Math.round(a0)&&Math.abs(d)>24)to-=Math.sign(d);roll(to,520);setTimeout(()=>{moved=false},60)};
    addEventListener("pointerup",end);addEventListener("pointercancel",end);
    st.addEventListener("dragstart",e=>e.preventDefault());
    st.addEventListener("click",e=>{if(moved)return;const b=e.target.closest(".pm-p");if(b){const r=ring[+b.dataset.i];if(Math.abs(r.d)<.5)location.assign(r.g.url);else roll(Math.round(a)+Math.round(r.d),550)}else if(e.target.closest("#pmCard"))location.assign($("pmPlay").href)});
    st.addEventListener("keydown",e=>{if(e.key==="ArrowRight"||e.key==="ArrowLeft"){e.preventDefault();roll(Math.round(a)+(e.key==="ArrowRight"?1:-1),450);setTimeout(()=>ring[front].el.focus({preventScroll:true}),470)}});
  }

  /* ---------- every game ---------- */
  const tag=g=>g.max===2?"Just for two":g.min>2?g.min+" or more":"";
  const tile=g=>`<li><a class="pm-t" href="${E(g.url)}"><span class="pm-pair"><img class="pm-c" src="${E(base()+g.k)}/card-s.webp" alt="" width="200" height="283" loading="lazy" decoding="async" onerror="if(this.src.includes('card-s')){this.src=this.src.replace('card-s','card')}else this.remove()">${pimg(g,"(min-width:900px) 128px, 26vw",1)}</span><b>${E(g.name)}</b><span class="pm-f">${E(g.f.title)}</span>${tag(g)?`<small>${tag(g)}</small>`:""}</a></li>`;
  const kinds=()=>[["all","All games"],...BANDS.map(b=>[b[0],SHORT[b[0]]||b[1].replace("|"," ")])];
  function wall(){
    const T=L.filter(g=>fits(g,pl,kind)).sort((x,y)=>az?x.az.localeCompare(y.az):(x.star<0)-(y.star<0)||(x.star<0?x.az.localeCompare(y.az):x.star-y.star));
    $("pmWall").innerHTML=T.map(tile).join("");
    $("pmHead").textContent=T.length===L.length?`All ${L.length} games`:T.length?`${T.length} ${T.length===1?"game":"games"}`:"No games for that";
    $("pmNone").hidden=!!T.length;
    $("pmSeats").querySelectorAll("[data-n]").forEach(b=>b.setAttribute("aria-pressed",String(+b.dataset.n===pl)));
    $("pmKinds").innerHTML=kinds().map(([k,n])=>{const c=L.filter(g=>fits(g,pl,k)).length;return `<button type="button" data-k="${k}" aria-pressed="${k===kind}"${c||k===kind?"":" disabled"}>${E(n)} <b>${c}</b></button>`}).join("");
    $("pmAz").setAttribute("aria-pressed",String(az));
  }

  function room(){
    const v=$("viewGames");if(!v||!window.RDPlay)return;
    L=list();if(!L.length)return;const chips=$("pmKinds")?$("pmKinds").scrollLeft:0;
    v.innerHTML=`<section class="pm-room"><h2>Play the movie</h2><p class="pm-sub">${L.length} movie games, each made for one film</p>
      <div class="pm-stage" id="pmStage" role="group" aria-label="Films with a game. Swipe or use the arrow keys"><span class="pm-floor" aria-hidden="true"></span><span class="pm-card" id="pmCard" aria-hidden="true"><img id="pmCardImg" alt="" width="480" height="678" decoding="async" draggable="false" onerror="this.style.visibility='hidden'"></span><div id="pmRing"></div></div>
      <div class="pm-say" aria-live="polite"><p class="pm-film" id="pmFilm"></p><h3 id="pmName"></h3><p id="pmLine"></p><p class="pm-who" id="pmWho"></p></div>
      <div class="pm-acts"><a class="pm-go" id="pmPlay" href="#">Play this game</a><button type="button" id="pmAny">Surprise me</button></div></section>
      <section class="pm-lib"><div class="pm-top"><h3 id="pmHead" role="status"></h3><button type="button" id="pmAz" aria-pressed="false">A to Z</button></div>
      <div class="pm-seats" id="pmSeats" role="group" aria-label="How many are playing"><span>Players</span>${["Any","1","2","3","4","5+"].map((t,i)=>`<button type="button" data-n="${i}">${t}</button>`).join("")}</div>
      <div class="pm-kinds" id="pmKinds" role="group" aria-label="Sort of game"></div>
      <ul class="pm-wall" id="pmWall"></ul><p class="pm-none" id="pmNone" hidden>Nothing like that for this many players. <button type="button" id="pmAll">Show every game</button></p>
      <form class="pm-code"><label for="gmCode">Someone sent you a table code?</label><span><input id="gmCode" maxlength="4" autocomplete="off" autocapitalize="characters" spellcheck="false" enterkeyhint="go" placeholder="Code" aria-describedby="gmErr"><button type="submit">Join</button></span><p id="gmErr" role="alert"></p></form>
      <h3 class="pm-h">For any film at all</h3><ul class="pm-anyfilm" id="grAny"></ul><small class="pm-cr">Posters via TMDB</small></section>`;
    {const h=document.querySelector(".top");if(h)v.style.setProperty("--pmTop",h.offsetHeight+"px")}
    fillRing();size();drive();wall();$("pmKinds").scrollLeft=chips;
    if(!spun&&!calm()){spun=true;a=-ring.length;frame();roll(0,1900)}
    /* get the neighbours' cards in while nobody is looking */
    setTimeout(()=>ring.slice(0,3).concat(ring.slice(-1)).forEach(r=>{new Image().src=base()+r.g.k+"/card.webp"}),2200);

    $("pmAny").onclick=surprise;
    $("pmSeats").onclick=e=>{const b=e.target.closest("[data-n]");if(!b)return;pl=+b.dataset.n;try{localStorage.setItem("rd-players",pl)}catch(x){}const s=$("pmKinds").scrollLeft;wall();$("pmKinds").scrollLeft=s;snap()};
    $("pmKinds").onclick=e=>{const b=e.target.closest("[data-k]");if(!b)return;kind=b.dataset.k;const s=$("pmKinds").scrollLeft;wall();const n=$("pmKinds");n.scrollLeft=s;const on=n.querySelector('[aria-pressed="true"]');
      n.scrollTo({left:on.offsetLeft-n.clientWidth/2+on.offsetWidth/2,behavior:calm()?"auto":"smooth"});snap();
      /* filtered from further down the wall: start again from its top */
      const h=document.querySelector(".top"),pin=(h?h.offsetHeight:0)+n.offsetHeight;if($("pmWall").getBoundingClientRect().top<pin-4)scrollTo({top:$("pmWall").getBoundingClientRect().top+scrollY-pin,behavior:"auto"})};
    $("pmAz").onclick=()=>{az=!az;wall();snap()};
    $("pmAll").onclick=()=>{pl=0;kind="all";wall()};
    v.querySelector(".pm-code").onsubmit=e=>{e.preventDefault();const c=$("gmCode").value.toUpperCase().replace(/[^A-Z0-9]/g,"");if(/^[A-Z]{3}[2-9]$/.test(c))location.assign("/join.html?t="+c);else{$("gmErr").textContent="Codes are three letters and a number.";$("gmCode").focus()}};
    const any=$("grAny"),add=(t,s,fn)=>{const li=document.createElement("li"),b=document.createElement("button");b.type="button";b.innerHTML=`<b>${t}</b><span>${s}</span>`;b.onclick=fn;li.append(b);any.append(li)};
    add("Name that film","Today's puzzle",()=>RDNameFilm.open());
    add("Quiz night","Ten questions, whole table",()=>{goView("wheel");$("modeQuiz").click()});
    add("Match night","Swipe to find a film",()=>{goView("wheel");$("modeMatch").click()});
    add("Mystery night","A sealed menu",()=>RDMystery.open());
    add("Film trivia","Pick any film",()=>RDPlay.pick());
  }

  /* ---------- the search at the top finds games while you are in here ---------- */
  const inp=$("findFilm"),box=$("findList");let hit=-1,PH="";
  function find(){
    const q=plain(inp.value);hit=-1;if(q.length<2){box.hidden=true;box.innerHTML="";inp.setAttribute("aria-expanded","false");return}
    const w=q.split(" "),at=g=>w.every(x=>g.q.includes(" "+x))?0:w.every(x=>g.q.includes(x))?1:w.every(x=>(g.q+g.q2).includes(" "+x))?2:9;
    const r=L.map(g=>[at(g),g]).filter(x=>x[0]<9).sort((x,y)=>x[0]-y[0]||(x[1].star<0)-(y[1].star<0)||x[1].az.localeCompare(y[1].az)).slice(0,7).map(x=>x[1]);
    let F=[];try{F=findFilms(inp.value,typeof kidsMode!=="undefined"&&kidsMode?FILMS.filter(isKidSafe):FILMS).filter(x=>x.tier<4&&!L.some(g=>g.f===x.f)).slice(0,r.length?2:4).map(x=>x.f)}catch(e){}
    box.innerHTML=`<i data-snk hidden></i>`+r.map(g=>`<a role="option" aria-selected="false" class="pm-hit" href="${E(g.url)}"><img src="${E(poster(g,"w92"))}" alt="" width="34" height="51"><span><b>${E(g.name)}</b><em>${E(g.f.title)}</em></span><small>Play</small></a>`).join("")
      +(F.length?`<p class="pm-nogame">${r.length?"No game of its own yet":"No game for that one yet, but there is a menu"}</p>`+F.map(f=>`<button type="button" role="option" aria-selected="false" class="pm-hit" data-film="${E(f.id)}"><span><b class="pl">${E(f.title)}</b><em>${E(f.year)}</em></span><small>Menu</small></button>`).join(""):"")
      +(r.length||F.length?"":`<p class="none">No game or film matches that. Try a film title.</p>`);
    box.hidden=false;inp.setAttribute("aria-expanded","true");
  }
  const mine=e=>here()&&L.length&&e.target===inp;
  addEventListener("input",e=>{if(mine(e)){e.stopImmediatePropagation();find()}},true);
  addEventListener("rd-search",e=>{if(here()&&inp&&inp.value){e.stopImmediatePropagation();find()}},true);
  addEventListener("keydown",e=>{if(!mine(e)||box.hidden)return;const H=[...box.querySelectorAll(".pm-hit")];
    if(e.key==="ArrowDown"||e.key==="ArrowUp"){e.preventDefault();e.stopImmediatePropagation();if(!H.length)return;hit=(hit+(e.key==="ArrowDown"?1:-1)+H.length)%H.length;H.forEach((h,i)=>h.setAttribute("aria-selected",String(i===hit)));H[hit].scrollIntoView({block:"nearest"})}
    else if(e.key==="Enter"){e.preventDefault();e.stopImmediatePropagation();const h=H[Math.max(0,hit)];if(h)h.click()}
    else if(e.key==="Escape"){e.stopImmediatePropagation();box.hidden=true}},true);
  if(box)box.addEventListener("click",e=>{const b=e.target.closest("[data-film]");if(!b||!here())return;e.stopPropagation();const f=FILMS.find(x=>x.id===b.dataset.film);inp.value="";box.hidden=true;box.innerHTML="";openFilm(f)});
  /* the words in the search box follow the room */
  if(inp){PH=inp.placeholder;let was=null;const sync=()=>{const g=here();if(g===was)return;was=g;inp.placeholder=g?"Find a film or its game":PH;if(box.querySelector(".pm-hit,.pm-nogame")){inp.value="";box.hidden=true;box.innerHTML=""}};new MutationObserver(sync).observe(document.body,{attributes:true,attributeFilter:["class"]});sync()}

  addEventListener("resize",()=>{if(here())size()});
  document.addEventListener("rd-games",room);
  if(here())room();
  window.RDGames={BANDS,least,most,slug};
})();
