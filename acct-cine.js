/* My card and account on the dark stage (cinematic upgrade, step 6).
   The ticket (cinema) or member card (Galaxy Video) floats on a stage with a giant word behind it,
   tilts with your finger or phone, and catches a slow shine. friends.js still draws everything;
   this only wraps the card once it lands, so sign-in, friends, duels and stats work as before. */
(function(){
  "use strict";
  const doc=document;
  const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;

  function wrap(dlg){
    const card=dlg.querySelector(".acct-tix:not(.acs-done),.acct-mc:not(.acs-done)");
    if(!card)return;
    card.classList.add("acs-done");
    const guest=!!card.querySelector(".mc.guest")||/guest pass/i.test(card.getAttribute("aria-label")||card.textContent||"");
    /* a guest pass already says GUEST PASS on the heading and the ticket, so the stage just says welcome, once */
    const word=guest?"WELCOME":card.classList.contains("acct-tix")?"ADMIT":"MEMBER";
    const st=doc.createElement("div");st.className="acs"+(card.classList.contains("acct-mc")?" gv":"")+(guest?" guest":"");
    st.innerHTML=`<div class="acs-big" aria-hidden="true">${word}</div><div class="acs-tilt"></div>${guest?"":`<div class="acs-big line" aria-hidden="true">${word}</div>`}`;
    card.parentNode.insertBefore(st,card);
    st.querySelector(".acs-tilt").appendChild(card);
    const sh=doc.createElement("span");sh.className="acs-shine";sh.setAttribute("aria-hidden","true");
    (card.querySelector(".mc")||card).appendChild(sh);
  }

  function tilt(dlg,x,y){
    const t=dlg.querySelector(".acs-tilt");if(!t||RM)return;
    t.style.setProperty("--ry",(x*16).toFixed(2)+"deg");t.style.setProperty("--rx",(-y*12).toFixed(2)+"deg");
  }

  function hook(dlg){
    if(dlg.__acs)return;dlg.__acs=true;
    wrap(dlg);
    new MutationObserver(()=>wrap(dlg)).observe(dlg,{childList:true,subtree:true});
    dlg.addEventListener("pointermove",e=>{const s=dlg.querySelector(".acs");if(!s)return;const r=s.getBoundingClientRect();
      tilt(dlg,Math.max(-1,Math.min(1,(e.clientX-r.left)/r.width-.5)),Math.max(-1,Math.min(1,(e.clientY-r.top)/r.height-.5)))});
    dlg.addEventListener("pointerleave",()=>tilt(dlg,0,0));
  }

  addEventListener("deviceorientation",e=>{if(e.gamma==null)return;const d=doc.querySelector("dialog.acct[open]");if(d)tilt(d,Math.max(-1,Math.min(1,e.gamma/30))/2,Math.max(-1,Math.min(1,(e.beta-45)/30))/2)});

  function scan(){doc.querySelectorAll("dialog.acct").forEach(hook)}
  function init(){scan();new MutationObserver(scan).observe(doc.body,{childList:true})}
  if(doc.readyState==="loading")doc.addEventListener("DOMContentLoaded",init);else init();
})();
