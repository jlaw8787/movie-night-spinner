/* Match night and Quiz night stages (cinematic upgrade, step 5).
   Each mode gets the cinema treatment on top: its own glow, a giant word behind, real posters floating.
   The stage sits beside the panel, never inside it, so match.js and quiz.js keep full control of their screens. */
(function(){
  "use strict";
  const doc=document,$=id=>doc.getElementById(id);
  const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const poster=f=>{const p=typeof TMDB_POSTERS!=="undefined"&&TMDB_POSTERS[f.id];return p?"https://image.tmdb.org/t/p/w342"+p:""};

  /* three films for tonight, the same all day, kid safe when kids mode is on */
  function three(salt){
    const all=(typeof FILMS!=="undefined"?FILMS:[]).filter(f=>poster(f)&&(!(typeof kidsMode!=="undefined"&&kidsMode)||typeof isKidSafe!=="function"||isKidSafe(f)));
    if(!all.length)return[];
    const d=new Date();let s=((d.getFullYear()*1000+d.getMonth()*40+d.getDate())*31+salt*7919)%2147483646+1;for(let w=0;w<salt;w++)s=(s*16807)%2147483647;
    const rnd=()=>(s=(s*16807)%2147483647)/2147483647,out=[],seen=new Set();let g=0;
    while(out.length<3&&g++<200){const f=all[Math.floor(rnd()*all.length)];if(!seen.has(f.id)){seen.add(f.id);out.push(f)}}
    return out;
  }

  const MODES={
    matchPanel:{word:"MATCH",home:"#mnDeal",glow:"214,70,140",salt:7,quiz:false},
    quizPanel:{word:"QUIZ",home:".qz-cards",glow:"140,110,255",salt:13,quiz:true}
  };

  function stageFor(id){
    const m=MODES[id],panel=$(id);if(!panel)return null;
    let st=doc.querySelector(`.mstage[data-for="${id}"]`);
    if(st)return st;
    st=doc.createElement("div");st.className="mstage"+(m.quiz?" quiz":"");st.dataset.for=id;st.setAttribute("aria-hidden","true");
    st.style.setProperty("--mg",m.glow);
    panel.parentNode.insertBefore(st,panel);
    return st;
  }

  function paint(id){
    const m=MODES[id],st=stageFor(id);if(!st)return;
    const fs=three(m.salt);
    const cards=fs.map((f,i)=>{const o=i-1;
      return `<span class="ms-card" style="--o:${o};--d:${i*.6}s"><img crossorigin="anonymous" src="${esc(poster(f))}" alt="" loading="lazy" decoding="async">${m.quiz&&i===1?'<b class="ms-q">?</b>':""}${!m.quiz&&i===1?'<b class="ms-keep">KEEP</b>':""}</span>`}).join("");
    st.innerHTML=`<div class="ms-glow"></div><div class="ms-big">${m.word}</div><div class="ms-fan">${cards}</div><div class="ms-big line">${m.word}</div>`;
    st.dataset.k=typeof kidsMode!=="undefined"&&kidsMode?"1":"0";
  }

  function sync(){
    Object.keys(MODES).forEach(id=>{
      const p=$(id);if(!p)return;const st=stageFor(id);if(!st)return;
      /* only on the mode's opening screen: once a game is dealt or a quiz starts, the stage gets out of the way */
      const on=!p.hidden&&!!p.querySelector(MODES[id].home);
      const k=typeof kidsMode!=="undefined"&&kidsMode?"1":"0";
      if(on&&(!st.firstChild||st.dataset.k!==k))paint(id);
      st.hidden=!on;
    });
  }

  function init(){
    Object.keys(MODES).forEach(id=>{const p=$(id);if(p)new MutationObserver(sync).observe(p,{attributes:true,attributeFilter:["hidden"],childList:true})});
    sync();
  }
  if(doc.readyState==="loading")doc.addEventListener("DOMContentLoaded",init);else init();
})();
