/* Office Space (1999) signature table kit. Built to the Pulp Fiction kit's standard (kits/pulp-fiction-1994.js).
   Loaded only when this film's kit is opened. It adds one entry to window.SIGKITS; app.js (openKit) draws the tick list,
   builds the ticked pages in the order shown and makes the PDF. Every page is a fixed A4 box in CSS pixels:
   794 x 1123 upright, 1123 x 794 on its side. Pictures live in assets/kits/office-space-1999/: 3D props rendered with one lamp top left.
   Only the shelf tube, the printer display, its warning light and the monitor glow. */
(function(){
"use strict";
const KEY="office-space-1999",A="assets/kits/"+KEY+"/",V=(window.KIT_VER||{})[KEY]||"";
const U=f=>A+f+(V?"?v="+V:"");
const E=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
const PAGE="box-sizing:border-box;position:relative;overflow:hidden;background:#ffffff;font-family:'Josefin Sans',sans-serif;color:#151515;text-align:left;letter-spacing:normal;text-transform:none;line-height:normal;font-size:16px;font-weight:400;";
const up=(html,pad=0)=>({w:794,h:1123,html:`<div style="width:794px;height:1123px;${PAGE}padding:${pad}px">${html}</div>`});
const side=(html,pad=0)=>({w:1123,h:794,html:`<div style="width:1123px;height:794px;${PAGE}padding:${pad}px">${html}</div>`});
/* max-width is cleared: the page around the kit caps pictures at their box, which cut the paper short */
const img=(f,alt,css)=>`<img src="${U(f)}" alt="${E(alt)}" style="max-width:none;max-height:none;${css}">`;
const full=(f,alt,w,h)=>img(f,alt,`position:absolute;left:0;top:0;width:${w}px;height:${h}px;display:block`);
const RED="#b80f17",TEAL="#0c7a6c",NAVY="#22326e",INK="#1f2022";
const SLAB="font-family:'Alfa Slab One',serif;font-weight:400;",HAND="font-family:'Covered By Your Grace',cursive;",TYPE="font-family:'Special Elite',monospace;",OFF="font-family:Arimo,Arial,sans-serif;";

const CAST=[
  {first:"Peter",last:"Gibbons",full:"Peter Gibbons",job:"Turn down one request tonight. No excuse, no apology. Just say you'd rather not."},
  {first:"Milton",last:"Waddams",full:"Milton Waddams",job:"The red stapler is yours to guard. If anyone takes it, mutter until it comes back."},
  {first:"Bill",last:"Lumbergh",full:"Bill Lumbergh",job:"Mug in hand, lean on a chair. Ask two people for their TPS reports. Drift away."},
  {first:"Joanna",last:"",full:"Joanna",job:"You hand out the flair. One piece for every good line. Decide what the minimum means."},
  {first:"Samir",last:"",full:"Samir",job:"Anything that jams, sticks or won't open is your problem. You may threaten it."},
  {first:"Michael",last:"Bolton",full:"Michael Bolton",job:"Someone will ask about the singer. No relation. You are not changing your name."}];
const NAMEBOX={
  0:{css:`left:30px;right:30px;top:42px;height:68px;${SLAB}font-size:56px;line-height:68px;color:#eef0f1;text-shadow:0 1px 0 #000,0 -1px 0 rgba(255,255,255,.35)`},
  1:{css:`left:26px;right:26px;top:48px;height:66px;${OFF}font-weight:700;font-size:52px;line-height:66px;letter-spacing:4px;color:#f6f6f1;text-transform:uppercase;text-shadow:1px 1px 0 #8f8f8a`},
  2:{css:`left:22px;right:22px;top:52px;height:66px;${SLAB}font-size:58px;line-height:66px;color:${INK}`},
  3:{css:`left:52px;right:52px;top:57px;height:70px;${HAND}font-size:66px;line-height:70px;color:${NAVY}`},
  4:{css:"left:28px;right:28px;top:41px;height:44px;font-family:'Press Start 2P',monospace;font-size:36px;line-height:48px;color:#0b2a10;text-transform:uppercase"},
  5:{css:`left:38px;right:38px;top:64px;height:70px;${HAND}font-size:66px;line-height:70px;color:${NAVY}`}};

/* a dish on tonight's menu, picked by what it is, so a vegetarian swap or an unticked box follows it everywhere */
const DISH={skins:/skins/i,crackers:/cracker/i,brusch:/bruschetta/i,fish:/fish|halloumi/i,ribs:/ribs?\b|barbecue/i,cake:/cake/i,coffee:/coffee/i};
const dish=(ctx,k)=>(ctx.dishes||[]).find(d=>DISH[k].test(d.raw))||null;
const kept=(ctx,k)=>{const d=dish(ctx,k);return !!(d&&d.kept)};
const has=(ctx,id)=>ctx.ticked.includes(id);
const join=a=>a.length<2?a.join(""):a.slice(0,-1).join(", ")+" and "+a[a.length-1];
const cap=s=>s?s[0].toUpperCase()+s.slice(1):s;

/* ---------- the door sign: a cubicle wall ---------- */
function door(ctx){
  const t=ctx.time,css=`position:absolute;left:78px;width:314px;top:1000px;height:54px;${SLAB}font-size:36px;line-height:54px;color:#eef0f1;text-shadow:0 1px 0 #000,0 -1px 0 rgba(255,255,255,.35);white-space:nowrap`;
  return up(full("door.webp","Grey cubicle wall under a strip light. Banner: Is this good for the company? Raised red letters: Office Space. A pinned memo, four sticky notes, flair and a red stapler on the ledge.",794,1123)+
    (t?`<div class="sk-fitw" style="${css};text-align:center">Doors ${E(t)}</div>`:`<div style="${css};display:flex;gap:12px"><span>Doors</span><span style="flex:1;border-bottom:3px solid #eef0f1;height:41px"></span></div>`));
}
function doorLow(ctx){
  const t=ctx.time,note=(x,y,r,s)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:160px;height:132px;transform:rotate(${r}deg);background:#fff6bf;border:2px solid ${INK};display:flex;align-items:center;justify-content:center;text-align:center;${HAND}font-size:21px;line-height:26px;white-space:nowrap;color:${NAVY}">${s}</div>`;
  const big=(s,y)=>`<div style="position:absolute;left:0;right:0;top:${y}px;text-align:center;${SLAB}font-size:164px;line-height:1;color:#ffffff;-webkit-text-stroke:3.5px ${RED};text-shadow:1px 1px 0 ${RED},2px 2px 0 ${RED},3px 3px 0 ${RED},4px 4px 0 ${RED},5px 5px 0 ${RED};white-space:nowrap">${s}</div>`;
  return up(`<div style="position:absolute;left:32px;top:32px;width:730px;height:1059px;box-sizing:border-box;border:7px solid ${INK};border-radius:22px;overflow:hidden">
    <div style="position:absolute;left:32px;top:38px;width:652px;height:112px;box-sizing:border-box;border:2.5px solid ${INK};${OFF}font-size:42px;line-height:104px;text-align:center;letter-spacing:-.5px;white-space:nowrap;color:#3a3d42">Is this good for the <b style="font-style:italic;color:${TEAL}">COMPANY</b>?</div>
    ${big("OFFICE",186)}${big("SPACE",370)}
    <div style="position:absolute;left:34px;top:590px;width:300px;height:330px;box-sizing:border-box;border:2.5px solid ${INK};padding:20px 22px;transform:rotate(-1.6deg);${TYPE}font-size:17px;line-height:1.34"><div style="${OFF}font-weight:700;font-size:32px;border-bottom:4px solid ${INK};margin-bottom:10px">MEMO</div>To: Everyone at the table<br>From: Upstairs<br>Re: Tonight<div style="border-top:1.5px solid ${INK};margin:10px 0"></div>One film. One table.<br>Cover sheets go on before the snacks go in.<br><br>There is enough cake for everybody. We checked.</div>
    ${note(362,594,2,"Yeah, so shoes off<br>would be great")}${note(536,602,-2,"No Mondays<br>past this door")}${note(364,752,-2,"15 pieces of flair.<br>That's the minimum")}${note(536,760,2,"Has anyone seen<br>my stapler")}
    <div style="position:absolute;left:34px;right:34px;bottom:30px;height:78px;box-sizing:border-box;border:4px solid ${INK};border-radius:6px;padding:0 24px;${SLAB}font-size:42px;line-height:70px;white-space:nowrap">${t?`<div class="sk-fitw" style="text-align:center">Doors ${E(t)}</div>`:`<div style="display:flex;gap:14px"><span>Doors</span><span style="flex:1;border-bottom:3px solid ${INK};height:52px"></span></div>`}</div></div>`);
}

/* ---------- the printer ---------- */
const printer=()=>side(full("printer.webp","Beige office printer with a jam in its mouth. The green display reads PC LOAD LETTER",1123,794));
const printerSide=()=>side(img("side.webp","Side of the printer, dented and scuffed, with an Out of order notice taped on","position:absolute;left:0;top:0;width:1123px;height:640px;display:block")+
  `<div style="position:absolute;left:36px;right:36px;top:652px;display:grid;grid-template-columns:270px 1fr 1fr;gap:26px;font-size:16.5px;line-height:1.34"><div style="${SLAB}font-size:27px;line-height:1.08;color:${RED}">The field<br>trip</div><div><b>1.</b> Glue the front and this side onto a cardboard box, about A4 across.<br><b>2.</b> Fill it with wrapped lollies and shredded paper. Tape it shut.</div><div><b>3.</b> When the printer scene comes on, pause it and carry the box outside.<br><b>4.</b> One guest at a time with a wooden spoon. Everyone else well back.</div></div>`);
const printerLow=()=>up(`<div style="${SLAB}font-size:42px;line-height:1.05">The printer</div><div style="font-size:19px;line-height:1.35;margin-top:8px">Turns any cardboard box into the machine everyone hates. Lollies go inside.</div>
  ${img("li-printer.webp","Line drawing of the printer to cut out and glue on a box","width:714px;height:505px;display:block;margin-top:18px")}
  <div style="margin-top:20px;border:3px solid ${INK};padding:14px 22px;display:flex;justify-content:space-between;align-items:center"><div style="${SLAB}font-size:46px;line-height:1;color:${RED}">OUT OF ORDER</div><div style="${TYPE}font-size:18px;line-height:1.35">Do not call the help desk.<br>Take it to the field.</div></div>
  <div style="margin-top:22px;display:grid;grid-template-columns:1fr 1fr;gap:14px 32px;font-size:18px;line-height:1.35"><div><b>1.</b> Cut out the printer and glue it to the front of a box.</div><div><b>2.</b> Fill the box with wrapped lollies and shredded paper. Tape it shut.</div><div><b>3.</b> Stick the notice on the side.</div><div><b>4.</b> When the printer scene comes on, pause it and carry the box outside.</div><div><b>5.</b> One guest at a time with a wooden spoon.</div><div><b>6.</b> Everyone else stands well back. Then pick up every bit of paper.</div></div>`,40);

/* ---------- the red stapler ---------- */
const stapler=()=>up(`${img("staplers.webp","Red stapler, left side and right side, to cut out","width:714px;height:560px;display:block")}
  <div style="display:flex;gap:34px;margin-top:14px"><div style="width:352px;height:436px;position:relative;overflow:hidden;box-shadow:0 0 0 1px #aaa9a2;flex:none">${img("paper.webp","","position:absolute;left:-60px;top:-90px;width:794px;height:1123px")}
   <div style="position:relative;padding:22px 26px;${TYPE}font-size:16.5px;line-height:1.34"><div style="${SLAB}font-size:25px;line-height:1.1">Where it's been</div>
    ${[["By the window","Good view. Squirrels."],["Lumbergh's office","Borrowed. Not returned."],["Storage B","With a lot of boxes."],["The basement","The lights were off."]].map(([a,b])=>`<div style="padding:9px 0 5px;border-bottom:1.5px solid #8d8d88"><b>${a}</b><br>${b}</div>`).join("")}
    <div style="padding-top:10px"><b>Tonight</b></div><div style="border-bottom:2px solid ${INK};height:26px"></div><div style="${HAND}font-size:29px;line-height:1.05;color:${NAVY};transform:rotate(-2deg);margin-top:16px">If found, give it back to Milton. Please.</div></div></div>
   <div style="font-size:17.5px;line-height:1.36;padding-top:6px"><div style="${SLAB}font-size:25px;line-height:1.1;color:${RED};margin-bottom:8px">How it works</div>Glue the page to thin card and cut out both sides. Stick them either side of a butter box so it stands up.<br><br>Milton guards it. Everyone else tries to move it without being seen. Best hiding spot by the credits wins.<br><br>Whoever has it when the cake comes out gets the first slice.
    <div style="${HAND}font-size:35px;line-height:1.05;color:${NAVY};transform:rotate(-3deg);margin-top:20px">Put it back when you're done.</div></div></div>`,40);

/* ---------- place cards: the prop faces the table, the secret job faces the guest ---------- */
function tent(ctx,name,i){
  const k=i%6,c=CAST[k],pic=`card-${k}.webp`;
  const nm=name?`<div class="sk-name" style="position:absolute;${NAMEBOX[k].css};text-align:center;white-space:nowrap;overflow:hidden">${E(name)}</div>`+img(pic,"",`position:absolute;left:0;top:0;width:313px;height:156px;opacity:.16`):"";
  return `<div style="border:2px dashed #8a8a8a;margin:-1px;height:337px;box-sizing:border-box">
   <div style="height:158px;box-sizing:border-box;border-top:2px dotted #8a8a8a;transform:rotate(180deg);position:relative;overflow:hidden;padding:10px 26px 12px;display:flex;flex-direction:column;justify-content:center;text-align:center">
    ${img("paper.webp","",`position:absolute;left:-${20+k*30}px;top:-${120+k*40}px;width:794px;height:1123px`)}
    <div style="position:absolute;left:0;right:0;top:0;height:7px;background:${[NAVY,RED,TEAL][k%3]}"></div>
    <div style="position:relative;${SLAB}font-size:18px;color:${RED}">Tonight you're ${E(c.full)}</div>
    <div style="position:relative;margin-top:7px;${TYPE}font-size:16.5px;line-height:1.3">${E(c.job)}</div></div>
   <div style="height:175px;display:flex;align-items:center;justify-content:center"><div style="width:313px;height:156px;position:relative">${img(pic,"","width:313px;height:156px;display:block")}${nm}</div></div></div>`;
}
function place(ctx){
  const list=ctx.names.length?ctx.names.slice():Array.from({length:ctx.count},()=>"");while(list.length%6)list.push(null);
  const out=[];
  for(let i=0;i<list.length;i+=6){
    const cards=list.slice(i,i+6).map((n,j)=>n===null?`<div style="border:2px dashed #8a8a8a;margin:-1px;height:337px;box-sizing:border-box;visibility:hidden"></div>`:tent(ctx,n,i+j)).join("");
    out.push(up(`<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr))">${cards}</div><div style="margin-top:14px;text-align:center;font-size:16px">Cut the dashes, fold the dots. The prop faces the table, the secret job faces the guest.</div>`,40));
  }
  return out;
}
const guests=ctx=>Math.max(1,ctx.names.length||ctx.count);

/* ---------- inter-office envelopes ---------- */
function memos(ctx){
  const slip=(h,t,c)=>`<div style="width:340px;height:122px;border:2px dashed #8a8a8a;box-sizing:border-box;padding:9px 14px"><div style="${SLAB}font-size:20px;line-height:1.05;color:${c}">${h}</div><div style="${TYPE}font-size:15px;line-height:1.27;margin-top:6px">${t}</div></div>`;
  return up(`<div style="display:flex;align-items:baseline;justify-content:space-between;height:38px"><div style="${SLAB}font-size:28px;line-height:1.1">Open when envelopes</div><div style="font-size:15px">Whoever spots the moment opens the envelope.</div></div>
   <div style="position:relative;width:714px;height:668px">${img("envs.webp","Four inter-office envelopes to cut and fold. Open when the printer jams, someone says Monday, the Bobs sit down, the cake comes out","width:714px;height:668px;display:block")}
    ${[0,1,2,3].map(i=>`<div style="position:absolute;left:${i%2*364}px;top:${(i>>1)*342}px;width:350px;height:326px;box-sizing:border-box;border:1.5px dashed #6b5a3a"><div style="position:absolute;left:0;right:0;top:162px;border-top:1.5px dotted #6b5a3a"></div></div>`).join("")}</div>
   <div style="display:grid;grid-template-columns:350px 350px;gap:8px 14px;margin-top:12px">
    ${slip("Paper jam","Everyone freezes mid-bite. First to move gets the next round of drinks. There is no paper jam.",RED)}${slip("A case of the Mondays","From now on, anyone who says that day hands a piece of flair to the person on their left.",NAVY)}
    ${slip("What do you do here?","Fifteen seconds each to explain what you do all day. The table votes on who gets promoted.",INK)}${slip("Pass it down",kept(ctx,"cake")||!dish(ctx,"cake")?"Pass every slice to the left. Whoever ends up without one gets the stapler, then the biggest slice.":"Pass every plate to the left. Whoever ends up without one gets the stapler, then first pick.",TEAL)}</div>
   <div style="margin-top:10px;font-size:15px;line-height:1.3">Cut out, fold the top half behind on the dotted line, slide a slip in and staple the sides. Use any stapler except the red one.</div>`,36);
}
const jump=()=>up(full("mat.webp","Yellow Jump to Conclusions mat with twelve squares, from Yes to Down to the basement",794,1123));

/* ---------- a TPS report for every guest, on green-bar printer paper ---------- */
function game(ctx){
  const n=guests(ctx),pages=Math.ceil(n/2),short={fish:ctx.veg?"Halloumi":"Fish",ribs:"Ribs",skins:"Skins",brusch:"Bruschetta",crackers:"Crackers",cake:"Cake"};
  const on=["fish",...(ctx.veg?[]:["ribs"]),"skins","brusch","crackers"].filter(k=>kept(ctx,k)),left=on[0]?short[on[0]]:"Dinner",right=kept(ctx,"cake")?"Cake":on[1]?short[on[1]]:"Company";
  const scenes=["A walking frame beats the traffic","The cover sheet comes up. Again","The hypnotherapist drops mid-session","Peter tells the Bobs the truth","The printer goes to the field","Initech burns down"],order=[3,5,0,4,2,1];
  const spot=["Lumbergh's mug","The red stapler","A fish on the desk","Fifteen pieces of flair","MY PRSCHE","The falling blocks game","A cubicle wall comes down","The Bobs taking notes","Cake runs out"];
  const card=x=>`<div style="position:absolute;left:${x}px;top:30px;width:520px;height:734px;outline:1.5px dashed #8a8a8a;overflow:hidden">${full("greenbar.webp","",520,734)}
   <div style="position:absolute;left:44px;right:44px;top:20px;${OFF}color:${INK}">
    <div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:5px solid ${INK};padding-bottom:5px"><div style="${SLAB}font-size:41px;line-height:1;color:${RED};white-space:nowrap">TPS REPORT</div><div style="font-size:12.5px;line-height:15px;text-align:right"><b>COVER SHEET</b><br>Yes, it needs one</div></div>
    <div style="display:flex;gap:8px;font-size:15px;line-height:20px;margin-top:13px"><b>Prepared by</b><span style="flex:1;border-bottom:1.5px solid ${INK}"></span></div>
    <div style="margin-top:14px;${SLAB}font-size:21px;line-height:25px">What happened first?</div><div style="font-size:13.5px;line-height:17px">Number these 1 to 6.</div>
    ${order.map(i=>`<div style="display:flex;align-items:center;gap:12px;height:39px;border-bottom:1.5px solid rgba(31,32,34,.35);font-size:16px"><span style="width:23px;height:23px;box-sizing:border-box;border:2px solid ${INK};background:#fff;flex:none"></span><span>${scenes[i]}</span></div>`).join("")}
    <div style="display:flex;align-items:baseline;justify-content:space-between;margin-top:14px"><span style="${SLAB}font-size:21px;line-height:25px">Did you see it?</span><span style="font-size:13.5px">Three in a row wins a piece of flair.</span></div>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5px;margin-top:6px">${spot.map((t,i)=>`<div style="height:56px;box-sizing:border-box;border:2px solid ${INK};background:${["#ffffff","#ffef9c","#ffffff"][(i+(i/3|0))%3]};display:flex;align-items:center;justify-content:center;text-align:center;font-size:13.5px;line-height:15.5px;padding:0 6px">${t}</div>`).join("")}</div>
    <div style="font-size:15px;line-height:20px;margin-top:14px;display:flex;gap:8px"><b>With a million dollars I'd</b><span style="flex:1;border-bottom:1.5px solid ${INK}"></span></div>
    <div style="display:flex;justify-content:space-between;margin-top:19px;${HAND}font-size:26px;line-height:28px;color:${NAVY};white-space:nowrap"><span>${left} ___ / 10</span><span>${right} ___ / 10</span></div></div></div>`;
  const out=[];for(let p=0;p<pages;p++){const solo=p===pages-1&&n%2===1;
    out.push(side(card(30)+(solo?"":card(573))+`<div style="position:absolute;left:0;right:0;bottom:7px;text-align:center;font-size:12px;color:#555">One report per guest, due when the credits roll. ${has(ctx,"jobs")?"The real order is on the host's run sheet.":"The real order: walking frame, cover sheet, hypnotherapist, the Bobs, the printer, the fire."}</div>`))}
  return out;
}

/* ---------- food flags, bottle wraps and floppy disk coasters ---------- */
const FLAGS=[["skins","Loaded potato skins"],["crackers","TPS report crackers"],["brusch","Red stapler bruschetta"],["fish","Peter's fish"],["ribs","Chotchkie's ribs"],["cake","Office birthday cake"]];
function flags(ctx){
  let html=full("flags.webp","Sticky note food flags, two bottle wraps and four floppy disk coasters",1123,794)+`<div style="position:absolute;left:32px;top:28px;font-size:16px"><b>Food flags.</b> Fold round a skewer at the white strip and glue.</div>`;
  const on=FLAGS.map(([k,n])=>{const d=dish(ctx,k);return {k,name:d&&(ctx.veg||d.name.length<24)?d.name:n,price:d?d.price:"",
    /* a dish that isn't on tonight's menu at all (ribs on a vegetarian night) gets no flag */
    keep:d?d.kept&&!(ctx.veg&&k==="ribs"):!(ctx.dishes||[]).length}}).filter(x=>x.keep);
  /* the cooked dishes close up and the spare notes get an office joke, so the sheet never has holes in it */
  const spare=["Milton's. Hands off","Has a cover sheet","Good for the company","Moved from Storage B","Still says paper jam","Needed by Saturday"];
  while(on.length<6)on.push({name:spare.shift(),price:""});
  on.forEach((it,s)=>{
    const x=32+s%3*356,y=54+(s/3|0)*104;
    for(const dx of [0,184])html+=`<div class="sk-flag" style="position:absolute;left:${x+dx+7}px;top:${y+(it.price?8:10)}px;width:150px;height:${it.price?58:76}px;display:flex;align-items:center;justify-content:center;text-align:center;${HAND}font-size:26px;line-height:1.02;color:${NAVY}">${E(it.name)}</div>${it.price?`<div style="position:absolute;left:${x+dx}px;top:${y+68}px;width:164px;text-align:center;${OFF}font-weight:700;font-size:13px;color:${INK}">${E(it.price)}</div>`:""}`;
    html+=`<div style="position:absolute;left:${x-3}px;top:${y-3}px;width:354px;height:102px;box-sizing:border-box;border:1px dashed #a5a5a5"></div>`;
  });
  html+=`<div style="position:absolute;left:32px;top:267px;font-size:16px"><b>Bottle wraps.</b> 28cm long, so they go round a standard bottle. Trim the overlap.</div><div style="position:absolute;left:32px;top:503px;font-size:16px"><b>Floppy disk coasters.</b> Glue onto card. Nobody has a drive for them anyway.</div>`;
  const c=dish(ctx,"coffee");
  /* no iced coffee tonight: its wrap gives way to a second plain one */
  if(c&&!c.kept)html+=`<div style="position:absolute;left:0;top:286px;width:1123px;height:104px;background:#fff"></div><div style="position:absolute;left:0;top:289px;width:1123px;height:100px;overflow:hidden">${img("flags.webp","","position:absolute;left:0;top:-399px;width:1123px;height:794px")}</div>`;
  return side(html);
}
const flair=()=>up(`<div style="text-align:center;${SLAB}font-size:44px;line-height:1;color:${RED};padding-top:18px">Fifteen pieces of flair</div><div style="text-align:center;font-size:16px;margin-top:7px">That's the minimum. Print the page again if you want to express yourself.</div>${img("flair.webp","Fifteen glossy button badges","position:absolute;left:0;top:92px;width:794px;height:1000px;display:block")}<div style="position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:14px">Sticker paper, or plain paper and double-sided tape. Braces, shirts, foreheads.</div>`);

/* ---------- lobby stills: real film stills, each with a tiny credit. A still that won't load falls back to a prop close-up ---------- */
const TMDB="https://image.tmdb.org/t/p/w1280";
const STILLS=[
  {src:TMDB+"/4E7grqFZgRgmovXZK7nbDiZHON1.jpg",pos:"52% 50%",zoom:1.09,fb:"close-mug.webp",cap:"One slice short",rot:-1.8,alt:"The office birthday cake goes round and misses Milton"},
  {src:TMDB+"/jYBL1Psydu3UrASfFDgBRoVqogs.jpg",pos:"27% 50%",fb:"close-printer.webp",cap:"Help desk, field office",rot:1.5,alt:"Peter, Michael and Samir take the printer to a field"},
  {src:TMDB+"/s3VSphyrCmXGGpt5zyJrLHb8u34.jpg",pos:"56% 50%",fb:"close-stapler.webp",cap:"Bob and Bob",rot:1.7,alt:"The two Bobs at the interview table"},
  {src:TMDB+"/fiHM8pXsCW99gQEXFQeAwrAalf9.jpg",pos:"92% 50%",fb:"close-flair.webp",cap:"Off the clock",rot:-1.5,alt:"Joanna across the table at lunch"}];
function lobby(){
  const pol=s=>`<div style="background:#ffffff;border:1px solid #999999;padding:14px 14px 0;transform:rotate(${s.rot}deg);box-shadow:4px 4px 0 rgba(0,0,0,.25)"><div style="position:relative;width:292px;height:330px;overflow:hidden">
    <img src="${s.src}" alt="${E(s.alt)}" data-fb="${U(s.fb)}" crossorigin="anonymous" style="width:292px;height:330px;display:block;object-fit:cover;object-position:${s.pos}${s.zoom?`;transform:scale(${s.zoom})`:""}">
    <div class="sk-credit" style="position:absolute;right:3px;bottom:2px;font-size:6.5px;line-height:1;color:#ffffff;opacity:.85;text-shadow:0 0 2px rgba(0,0,0,.9);white-space:nowrap">Office Space (1999), 20th Century Fox. Still via TMDB.</div></div>
    <div style="${HAND}font-size:33px;line-height:58px;text-align:center;color:${NAVY}">${s.cap}</div></div>`;
  return up(`${full("cloth.webp","",794,1123)}<div style="position:relative;display:flex;flex-direction:column;align-items:center"><div style="background:#fff;padding:12px 34px 8px;box-shadow:3px 4px 0 rgba(0,0,0,.25);${SLAB}font-size:44px;line-height:1.1;color:${RED}">Caught on company time</div>
   <div style="display:grid;grid-template-columns:repeat(2,322px);gap:52px 30px;margin-top:56px">${STILLS.map(pol).join("")}</div></div>`,34);
}
const cap2=(x,y,h,t)=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:16px"><b>${h}</b> ${t}</div>`;
const awards=()=>up(full("awards.webp","Wall of fame plaque, four awards and six time cards",794,1123)+cap2(40,240,"Wall of fame.","Stand the big one up, or tape it round a mug.")+cap2(40,630,"Awards.","Table votes, host signs.")+cap2(40,1036,"Time cards.","Clock in at the door, clock out at the credits."));
const hangers=()=>up(full("hangers.webp","Two door hangers. Meeting with the Bobs. Gone fishing.",794,1123)+`<div style="position:absolute;left:0;right:0;bottom:44px;text-align:center;font-size:16px">Cut out the circle and hang one on the toilet door, one on the lounge door.</div>`);
const moves=()=>up(img("moves.webp","Four desk move notices: one seat to the left, the seat by the window, Storage B, the basement","width:714px;height:964px;display:block")+`<div style="margin-top:16px;font-size:16.5px;line-height:1.38"><b>Desk moves.</b> The host hands one over whenever they like, mid-bite if possible. That guest picks up their plate and goes. No reason is given. By the fourth one, someone will be on the floor.</div>`,40);

/* ---------- the host's run sheet: only what's ticked and only what's cooking ---------- */
function jobs(ctx){
  const T=id=>has(ctx,id),K=k=>kept(ctx,k),r1=[],r2=[],r3=[],row=(l,a,b)=>l.push([a,b]);
  {const t=[T("place")&&"name cards",T("game")&&"TPS reports",T("flags")&&"floppy coasters",T("mat")&&"the mat"].filter(Boolean);if(t.length)row(r1,"Table",cap(join(t))+"."+(T("flags")?" Flags in the food.":""))}
  if(T("printer"))row(r1,"Printer","Lollies in, lid taped, middle of the table.");
  if(T("stapler"))row(r1,"Stapler","In front of Milton. Look at it a bit too long.");
  row(r1,"Lights","One desk lamp. It's an office, but it's not a punishment.");
  {const t=[T("door")&&"Sign out front.",T("hangers")&&"Bobs hanger on the toilet door."].filter(Boolean);if(t.length)row(r1,"Doors",t.join(" "))}
  {const s=[K("skins")&&"potato skins",K("crackers")&&"TPS crackers",K("brusch")&&"bruschetta"].filter(Boolean),t=[s.length&&cap(join(s))+" out.",K("coffee")&&"Iced coffees poured."].filter(Boolean);row(r2,"The traffic jam",t.length?t.join(" "):"Lights down. Phones away.")}
  row(r3,"The printer plays up",T("memos")?"Printer envelope.":"Everyone groans together.");
  row(r2,"The Bobs sit down",T("memos")?"Bobs envelope. Promote someone.":"Promote whoever has done the least.");
  {const s=[K("fish")&&(ctx.veg?"halloumi":"fish"),!ctx.veg&&K("ribs")&&"ribs"].filter(Boolean);row(r2,"Peter cleans a fish",s.length?cap(join(s))+" on the table.":"Top up the plates.")}
  row(r3,"Any quiet bit",T("moves")?"Desk move. Say nothing else.":"Ask who did the cover sheet.");
  row(r2,"Off to the field",T("printer")?"Pause it. Box outside. Wooden spoon.":"Turn it up.");
  row(r3,"The cake goes round",(T("memos")?"Cake envelope. ":"")+(K("cake")?"Cake out. Milton gets a slice this time.":"Something sweet for Milton."));
  row(r2,"The fire",T("awards")?"Awards, time cards, home.":"Collect the reports. Well done, everyone.");
  const R=([a,b])=>`<div style="display:grid;grid-template-columns:24px 200px minmax(0,1fr);gap:12px;padding:8px 0 5px;border-bottom:1.5px solid #9a9a95;font-size:16.5px;line-height:1.28"><span style="width:19px;height:19px;border:2.5px solid ${INK};box-sizing:border-box"></span><b>${E(a)}</b><span>${E(b)}</span></div>`;
  const H=t=>`<div style="margin-top:14px;${SLAB}font-size:22px">${t}</div>`;
  return up(`${full("paper.webp","",794,1123)}<div style="position:relative;${TYPE}padding:26px 22px">
    <div style="${OFF}display:flex;justify-content:space-between;align-items:flex-end;border-bottom:5px solid ${INK};padding-bottom:8px"><b style="font-size:26px">INTERNAL MEMO</b><span style="font-size:15px">Host's eyes only</span></div>
    <div style="margin:14px 0 0;${SLAB}font-size:46px;line-height:1;color:${RED}">The run sheet</div>
    <div style="font-size:19px;margin-top:11px;line-height:1.35;width:600px">Yeah, so if you could go ahead and run tonight in this order, that would be terrific.</div>
    ${H("Before they arrive")}${r1.map(R).join("")}${H("Once the film's on")}${r2.map(R).join("")}${H("Whenever it happens")}${r3.map(R).join("")}
    <div style="margin-top:18px;display:grid;grid-template-columns:300px 1fr;gap:24px;font-size:16px;line-height:1.42"><div><div style="${SLAB}font-size:20px">The real order</div>1. Walking frame<br>2. Cover sheet<br>3. Hypnotherapist<br>4. The Bobs<br>5. The printer<br>6. The fire</div>
     <div style="width:240px"><div style="${SLAB}font-size:20px">Keep an eye on</div>The stapler. It will move.${T("stapler")?" So will Milton.":""}<div style="${HAND}font-size:32px;line-height:1.05;color:${NAVY};transform:rotate(-3deg);margin-top:16px">No need to come in Sunday.</div></div></div></div>`,34);
}

/* ---------- the phone invite: drawn on a canvas over the lit monitor, so Share sends one picture ---------- */
const wrapLines=(x,t,max)=>{const w=t.split(/\s+/),out=[];let l="";for(const s of w){const n=l?l+" "+s:s;if(x.measureText(n).width>max&&l){out.push(l);l=s}else l=n}if(l)out.push(l);return out};
async function inviteDraw(cv,o){
  const x=cv.getContext("2d");cv.width=1080;cv.height=1920;
  const bg=await new Promise(ok=>{const im=new Image();im.onload=()=>ok(im);im.onerror=()=>ok(null);im.src=U("invite-bg.webp")});
  x.fillStyle="#59666c";x.fillRect(0,0,1080,1920);if(bg)x.drawImage(bg,0,0,1080,1920);
  const c=CAST[(o.seat||0)%6],fitT=(t,cx,y,s,f,max,min=20)=>{x.font=f(s);while(x.measureText(t).width>max&&s>min)x.font=f(--s);x.fillText(t,cx,y);return s};
  const slab=s=>`${s}px "Alfa Slab One"`,type=s=>`${s}px "Special Elite"`,hand=s=>`${s}px "Covered By Your Grace"`,off=s=>`700 ${s}px Arimo`;
  x.textAlign="center";x.textBaseline="middle";
  x.save();x.translate(540,152);x.rotate(.021);x.fillStyle="#1f2022";fitT("Yeah, I'm gonna need you here",0,0,50,type,700);x.restore();
  /* the message on screen */
  x.textAlign="left";x.fillStyle="#0a2d74";fitT("NEW MESSAGE (1)",150,394,27,off,400);
  x.textAlign="center";x.shadowColor="rgba(150,200,255,.75)";x.shadowBlur=16;x.fillStyle="#d9e8ff";
  fitT(`From: ${o.host||"Your host"}`,540,470,38,type,730);
  fitT(o.guest?`${o.guest}, you're coming as`:"You're coming as",540,560,42,type,730);
  x.fillStyle="#ffffff";const one=!c.last;fitT(c.first.toUpperCase(),540,one?745:690,one?190:158,slab,730);
  if(!one){x.fillStyle="#ffe45c";fitT(c.last.toUpperCase(),540,840,128,slab,730)}
  x.fillStyle="#d9e8ff";fitT("Dinner and Office Space",540,970,40,type,730);
  x.shadowColor="transparent";x.shadowBlur=0;
  x.fillStyle="#f2f3f3";fitT(o.when||"Date and time to come",540,1375,62,slab,820);
  x.save();x.translate(540,1722);x.rotate(-.021);x.fillStyle=NAVY;x.font=hand(56);
  const L=wrapLines(x,"Bring one piece of flair. Your secret job is waiting at the table.",690);L.forEach((l,i)=>x.fillText(l,0,(i-(L.length-1)/2)*62));x.restore();
}

const PIECES=[
  {id:"door",name:"Door sign",group:"Main props",thumb:"s-door.webp",pages:c=>[door(c)],lowPages:c=>[doorLow(c)]},
  {id:"printer",name:"The printer, front and side",group:"Main props",thumb:"s-printer.webp",pages:()=>[printer(),printerSide()],lowPages:()=>[printerLow()]},
  {id:"stapler",name:"The red stapler",group:"Main props",thumb:"s-stapler.webp",pages:()=>[stapler()]},
  {id:"place",name:"Place cards",group:"Main props",thumb:"s-place.webp",per:6,pages:place},
  {id:"memos",name:"Open when envelopes",group:"Main props",thumb:"s-memos.webp",pages:c=>[memos(c)]},
  {id:"mat",name:"Jump to Conclusions mat",group:"Main props",thumb:"s-mat.webp",pages:()=>[jump()]},
  {id:"game",name:"TPS report game cards",group:"Extras",thumb:"s-game.webp",per:2,pages:game},
  {id:"flags",name:"Food flags, bottle wraps and floppy coasters",group:"Extras",thumb:"s-flags.webp",pages:c=>[flags(c)]},
  {id:"flair",name:"Fifteen pieces of flair",group:"Extras",thumb:"s-flair.webp",pages:()=>[flair()]},
  {id:"lobby",name:"Lobby stills",group:"Extras",thumb:"s-lobby.webp",pages:()=>[lobby()]},
  {id:"awards",name:"Wall of fame, awards and time cards",group:"Extras",thumb:"s-awards.webp",pages:()=>[awards()]},
  {id:"hangers",name:"Door hangers",group:"Extras",thumb:"s-hangers.webp",pages:()=>[hangers()]},
  {id:"moves",name:"Desk move notices",group:"Extras",thumb:"s-moves.webp",pages:()=>[moves()]},
  {id:"jobs",name:"The host's run sheet",group:"Host",thumb:"s-jobs.webp",pages:c=>[jobs(c)]}];

/* a long name shrinks to its box, never under 40%: run on the page in the document, fonts loaded */
function fit(page){
  page.querySelectorAll(".sk-name,.sk-fitw").forEach(e=>{const b=+(e.dataset.fz0||(e.dataset.fz0=parseFloat(getComputedStyle(e).fontSize)||0));if(!b)return;e.style.fontSize=b+"px";
    for(let k=.97;k>=.2&&e.scrollWidth>e.clientWidth+1;k-=.03)e.style.fontSize=(b*k).toFixed(1)+"px"});
  page.querySelectorAll(".sk-flag").forEach(e=>{const b=26;e.style.fontSize=b+"px";for(let k=.96;k>=.55&&(e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1);k-=.04)e.style.fontSize=(b*k).toFixed(1)+"px"});
}

window.SIGKITS=window.SIGKITS||{};
window.SIGKITS[KEY]={
  key:KEY,base:A,url:U,
  fonts:"family=Alfa+Slab+One&family=Special+Elite&family=Josefin+Sans:ital,wght@0,400;0,600;0,700;1,400&family=Covered+By+Your+Grace&family=Arimo:wght@400;700&family=Press+Start+2P",
  fontNames:["Alfa Slab One","Special Elite","Josefin Sans","Covered By Your Grace","Arimo","Press Start 2P"],
  photo:U("whole-kit.webp"),photoAlt:"The whole Office Space kit laid out on a grey desk: jammed printer, red stapler, cubicle door sign, Jump to Conclusions mat, place cards, flair, floppy disks and a mug of coffee",
  inside:["A cubicle wall door sign","The printer, to build, fill with lollies and take outside","The red stapler, both sides","Place cards with a secret job each","Open when envelopes","A Jump to Conclusions mat","TPS report game cards, food flags and floppy disk coasters","Fifteen pieces of flair","Lobby stills, awards, door hangers and desk moves","The host's run sheet","A phone invite for each guest"],
  groups:["Main props","Extras","Host"],quick:["place","game"],lowInk:true,
  pieces:PIECES,
  tips:[{when:"place",missing:"stapler",text:"Milton's secret job needs the red stapler. Add it?"},
        {when:"place",missing:"flair",text:"Joanna hands out the flair. Add the badges?"},
        {when:"game",missing:"flair",text:"The game cards win you flair. Add the badges?"}],
  cast:CAST.map(c=>c.full),
  invite:{draw:inviteDraw,w:1080,h:1920,bulbs:false},
  fit};
})();
