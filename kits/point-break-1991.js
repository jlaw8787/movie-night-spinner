/* Point Break (1991) signature table kit. Built to the same standard as Pulp Fiction and Office Space.
   Loaded only when this film's kit is opened. It adds one entry to window.SIGKITS; app.js (openKit) draws the tick list,
   builds the ticked pages in the order shown and makes the PDF. Every page is a fixed A4 box in CSS pixels:
   794 x 1123 upright, 1123 x 794 on its side. Pictures live in assets/kits/point-break-1991/: 3D props rendered with one lamp top left.
   Only the door lantern and the bonfire glow. */
(function(){
"use strict";
const KEY="point-break-1991",A="assets/kits/"+KEY+"/",V=(window.KIT_VER||{})[KEY]||"";
const U=f=>A+f+(V?"?v="+V:"");
const E=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
const PAGE="box-sizing:border-box;position:relative;overflow:hidden;background:#ffffff;font-family:'Josefin Sans',sans-serif;color:#151515;text-align:left;letter-spacing:normal;text-transform:none;line-height:normal;font-size:16px;font-weight:400;";
const up=(html,pad=0)=>({w:794,h:1123,html:`<div style="width:794px;height:1123px;${PAGE}padding:${pad}px">${html}</div>`});
const side=(html,pad=0)=>({w:1123,h:794,html:`<div style="width:1123px;height:794px;${PAGE}padding:${pad}px">${html}</div>`});
/* max-width is cleared: the page around the kit caps pictures at their box */
const img=(f,alt,css)=>`<img src="${U(f)}" alt="${E(alt)}" style="max-width:none;max-height:none;${css}">`;
const full=(f,alt,w,h)=>img(f,alt,`position:absolute;left:0;top:0;width:${w}px;height:${h}px;display:block`);
const OR="#d94f0b",TEAL="#0c6f7e",NAVY="#0d2a4a",RED="#b8231a",INK="#1d1f22";
const SLAB="font-family:'Alfa Slab One',serif;font-weight:400;",HAND="font-family:'Covered By Your Grace',cursive;",TYPE="font-family:'Special Elite',monospace;",ANT="font-family:Anton,Impact,sans-serif;font-weight:400;",SCR="font-family:Yellowtail,cursive;font-weight:400;";

const CAST=[
  {first:"Johnny",last:"Utah",full:"Johnny Utah",job:"You're undercover. Get one secret out of every guest by the credits. Never say why you're asking."},
  {first:"Bodhi",last:"",full:"Bodhi",job:"Everyone follows you. If you get up from the table, talk two people into coming with you."},
  {first:"Angelo",last:"Pappas",full:"Angelo Pappas",job:"Shout one food order across the room tonight. Whatever it is, you need two of them."},
  {first:"Tyler",last:"",full:"Tyler",job:"Nothing comes free. Anyone who asks you to pass a dish has to say please like they mean it."},
  {first:"Roach",last:"",full:"Roach",job:"You pack the parachutes. When someone drops one, look worried and say you were nearly sure."},
  {first:"Ben",last:"Harp",full:"Ben Harp",job:"You run this office. Find fault with how three people are eating. Stay very calm about it."}];
const NAMEBOX={
  0:{css:`left:50px;right:50px;top:33px;height:64px;${ANT}font-size:52px;line-height:64px;letter-spacing:2px;color:${RED};text-transform:uppercase`},
  1:{css:`left:24px;right:24px;top:30px;height:84px;${SCR}font-size:68px;line-height:84px;color:#ffffff;text-shadow:0 2px 0 ${NAVY}`},
  2:{css:`left:50px;right:52px;top:46px;height:62px;${HAND}font-size:58px;line-height:62px;color:#1c3f8f`},
  3:{css:`left:48px;right:48px;top:34px;height:68px;${SCR}font-size:56px;line-height:68px;color:#ffffff`},
  4:{css:`left:52px;right:52px;top:52px;height:62px;${ANT}font-size:46px;line-height:60px;letter-spacing:1px;color:${INK};text-transform:uppercase`},
  5:{css:`left:42px;right:42px;top:40px;height:60px;${SLAB}font-size:42px;line-height:58px;color:#241a06;text-shadow:0 1px 0 rgba(255,240,190,.7)`}};

/* a dish on tonight's menu, picked by what it is, so a vegetarian swap or an unticked box follows it everywhere */
const DISH={shrimp:/shrimp|prawn/i,tacos:/taco/i,ahi:/\bahi\b/i,subs:/\bsubs?\b/i,snapper:/snapper/i,split:/split/i,marg:/margarita|cooler/i,crush:/crush/i};
const dish=(ctx,k)=>(ctx.dishes||[]).find(d=>DISH[k].test(d.raw))||null;
/* raw fish has no vegetarian twin on this menu, so it drops out on a vegetarian night */
const gone=(ctx,k)=>ctx.veg&&(k==="ahi"||k==="snapper")&&/ahi|snapper/i.test((dish(ctx,k)||{}).name||"");
const kept=(ctx,k)=>{const d=dish(ctx,k);return !!(d&&d.kept&&!gone(ctx,k))};
const drink=ctx=>{const m=dish(ctx,"marg"),c=dish(ctx,"crush"),ok=d=>d&&d.kept&&!(ctx.dry&&/tequila|margarita/i.test(d.name));return ok(m)?m:ok(c)?c:null};
const has=(ctx,id)=>ctx.ticked.includes(id);
const join=a=>a.length<2?a.join(""):a.slice(0,-1).join(", ")+" and "+a[a.length-1];
const cap=s=>s?s[0].toUpperCase()+s.slice(1):s;

/* ---------- the door sign: a beach shack wall ---------- */
function door(ctx){
  const t=ctx.time,css=`position:absolute;left:84px;width:416px;top:1000px;height:58px;${ANT}font-size:42px;line-height:58px;letter-spacing:1px;color:${NAVY};white-space:nowrap`;
  return up(full("door.webp","Weathered teal beach shack wall with a glowing lantern. Painted sign: Surf's up. Fear stays outside. Raised orange letters: Point Break. House rules, a red surfboard, tins of wax and campaign buttons.",794,1123)+
    (t?`<div class="sk-fitw" style="${css};text-align:center">Doors ${E(t)}</div>`:`<div style="${css};display:flex;gap:14px"><span>Doors</span><span style="flex:1;border-bottom:3px solid ${NAVY};height:44px"></span></div>`));
}
function doorLow(ctx){
  const t=ctx.time,big=(s,y)=>`<div style="position:absolute;left:0;right:0;top:${y}px;text-align:center;${ANT}font-size:226px;line-height:1;letter-spacing:7px;color:#ffffff;-webkit-text-stroke:4px ${OR};text-shadow:1px 1px 0 ${OR},2px 2px 0 ${OR},3px 3px 0 ${OR},4px 4px 0 ${OR},5px 5px 0 ${OR};white-space:nowrap">${s}</div>`;
  const note=(x,y,r,s)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:168px;height:92px;transform:rotate(${r}deg);background:#fff6d8;border:2px solid ${INK};box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;${HAND}font-size:26px;line-height:28px;white-space:nowrap;color:${NAVY}">${s}</div>`;
  return up(`<div style="position:absolute;left:32px;top:32px;width:730px;height:1059px;box-sizing:border-box;border:7px solid ${INK};border-radius:10px;overflow:hidden">
    <div style="position:absolute;left:32px;top:32px;width:652px;height:98px;box-sizing:border-box;border:2.5px solid ${INK};${SCR}font-size:52px;line-height:92px;text-align:center;white-space:nowrap;color:${NAVY}">Surf's up. Fear stays outside.</div>
    ${big("POINT",142)}${big("BREAK",368)}
    <div style="position:absolute;left:34px;top:628px;width:318px;height:308px;box-sizing:border-box;border:2.5px solid ${INK};padding:16px 20px;transform:rotate(-1.6deg);${TYPE}font-size:17.5px;line-height:25px"><div style="${ANT}font-size:32px;line-height:40px;color:${TEAL};border-bottom:4px solid ${INK};margin-bottom:12px">HOUSE RULES</div>1. Shoes off. Sand stays out.<br>2. Nobody runs in the shack.<br>3. Masks off at the table.<br>4. Subs come in twos.<br>5. You jump, you land it.<br>6. Phones in the wax tin.<div style="${HAND}font-size:28px;line-height:28px;color:${RED};margin-top:12px">No FBI. We can always tell.</div></div>
    ${note(378,632,2,"Out the back.<br>Come on in")}${note(374,744,-2,"Two subs each.<br>Ask Pappas")}
    <div style="position:absolute;left:574px;top:618px;width:112px;height:320px;overflow:hidden">${img("li-boards.webp","Line drawing of Tyler's board","position:absolute;left:-250px;top:-9px;width:503px;height:356px")}</div>
    <div style="position:absolute;left:34px;right:34px;bottom:26px;height:78px;box-sizing:border-box;border:4px solid ${INK};border-radius:6px;padding:0 24px;${ANT}font-size:42px;line-height:68px;white-space:nowrap;color:${NAVY}">${t?`<div class="sk-fitw" style="text-align:center">Doors ${E(t)}</div>`:`<div style="display:flex;gap:14px"><span>Doors</span><span style="flex:1;border-bottom:3px solid ${INK};height:50px"></span></div>`}</div></div>`);
}

/* ---------- the boards: a centrepiece, deck and underside ---------- */
const foot=t=>`<div style="position:absolute;left:0;right:0;bottom:10px;text-align:center;font-size:14.5px;line-height:18px">${t}</div>`;
const boards=()=>side(full("boards.webp","Four glossy surfboards to cut out: Johnny Utah, Bodhi, Tyler and The Ex-Presidents",1123,794)+foot("<b>The boards, decks.</b> Glue to thin card, cut out, stick a skewer up the back of each one and stand them in a bowl of raw sugar."));
const boardsUnder=()=>side(full("boards-under.webp","The undersides of the four boards, with fins. Dry so far, deep water, no lessons, re-elected",1123,794)+foot("<b>The boards, undersides.</b> Glue one behind each deck, over the skewer. Yellow and blue is Johnny's, white is Bodhi's, red nose is Tyler's."));
const boardsLow=()=>side(full("li-boards.webp","Line drawing of four surfboards to colour and cut out",1123,794)+foot("<b>The boards.</b> Colour them in or leave them raw. Glue to card, cut out, add a skewer and stand them in a bowl of raw sugar."));

/* ---------- the parachute and the drop zone ---------- */
const H1=(t,c=OR)=>`<div style="${ANT}font-size:40px;line-height:1.1;letter-spacing:.5px;color:${c}">${t}</div>`;
const chute=()=>up(`<div style="display:flex;justify-content:space-between;align-items:baseline;height:52px">${H1("The parachute")}<div style="font-size:16px">It really works. Print a few on plain paper.</div></div>
  ${img("chute.webp","Eight sided parachute to cut out, orange, teal and cream","width:714px;height:714px;display:block;margin-top:8px")}
  <div style="margin-top:14px;display:grid;grid-template-columns:1fr 1fr;gap:8px 32px;font-size:17px;line-height:1.34"><div><b>1.</b> Cut round the outside. Punch the eight holes and put tape behind each one.</div><div><b>2.</b> Tie 35cm of cotton to every hole. Bring all eight together in one knot.</div><div><b>3.</b> Tape a wrapped lolly to the knot. That's your jumper.</div><div><b>4.</b> Fold it loosely, hold it high and let go. Aim for the drop zone.</div></div>
  <div style="margin-top:12px;border-top:3px solid ${INK};padding-top:10px;font-size:15.5px;line-height:1.32"><b>Where to jump.</b> Drop from a raised arm with both feet on the floor. No chairs, no balconies, no stairs. The film has that covered.</div>`,40);
const zone=()=>up(`<div style="display:flex;justify-content:space-between;align-items:baseline;height:52px">${H1("The drop zone",TEAL)}<div style="font-size:16px">Lay it on the floor, well clear of dinner.</div></div>
  ${img("zone.webp","Round canvas landing target. 100 perfect, 50 nice, 25 on the beach, 10 in the drink","width:714px;height:714px;display:block;margin-top:8px")}
  <div style="margin-top:16px;display:grid;grid-template-columns:330px 1fr;gap:30px"><div style="font-size:17px;line-height:1.36"><b>Three jumps each.</b> Score where the lolly lands, not the chute.<br><br><b>The Utah.</b> Drop yours without a parachute. If somebody catches it before it hits the floor, you both score 100.</div>
   <div style="${TYPE}font-size:16px;line-height:33px">${[1,2,3,4,5].map(()=>`<div style="display:flex;gap:10px"><span style="flex:1;border-bottom:1.5px solid ${INK};height:27px"></span><span>1 ___ 2 ___ 3 ___</span></div>`).join("")}</div></div>`,40);

/* ---------- the dinner suit: a shirtfront to wear at the table ---------- */
const suitPage=(f,alt)=>up(`${img(f,alt,"position:absolute;left:40px;top:14px;width:714px;height:800px;display:block")}
  <div style="position:absolute;left:40px;right:40px;top:836px">${H1("The Ex-Presidents' dinner suit")}
  <div style="font-size:17px;margin-top:4px">They dressed up for the bank. You can dress up for dinner. Print one each.</div>
  <div style="margin-top:14px;display:grid;grid-template-columns:1fr 1fr;gap:9px 32px;font-size:16.5px;line-height:1.34"><div><b>1.</b> Glue to thin card and cut round the suit, following the collar at the neck.</div><div><b>2.</b> Punch the two shoulder holes. Thread ribbon through and tie it loosely behind your neck.</div><div><b>3.</b> Take the last serve of anything and you have to stand up and thank the voters.</div><div><b>4.</b> When the robbers walk into a bank, anyone in a suit stays silent until they leave.</div></div>
  <div style="margin-top:14px;font-size:15px;border-top:3px solid ${INK};padding-top:9px">Works as a bib. The subs have a lot of sauce.</div></div>`);
const suit=()=>suitPage("tux.webp","Black dinner suit shirtfront to cut out and wear, with satin lapels, a bow tie, an orange pocket square and a Bodhi for president button");
const suitLow=()=>suitPage("li-tux.webp","Line drawing of a dinner suit shirtfront to cut out and wear");

/* ---------- place cards: the prop faces the table, the secret job faces the guest ---------- */
function tent(ctx,name,i){
  const k=i%6,c=CAST[k],pic=`card-${k}.webp`;
  const nm=name?`<div class="sk-name" style="position:absolute;${NAMEBOX[k].css};text-align:center;white-space:nowrap;overflow:hidden">${E(name)}</div>`:"";
  return `<div style="border:2px dashed #8a8a8a;margin:-1px;height:337px;box-sizing:border-box">
   <div style="height:158px;box-sizing:border-box;border-top:2px dotted #8a8a8a;transform:rotate(180deg);position:relative;overflow:hidden;padding:10px 24px 12px;display:flex;flex-direction:column;justify-content:center;text-align:center">
    ${img("paper.webp","",`position:absolute;left:-${20+k*30}px;top:-${120+k*40}px;width:794px;height:1123px`)}
    <div style="position:absolute;left:0;right:0;top:0;height:7px;background:${[OR,TEAL,NAVY][k%3]}"></div>
    <div style="position:relative;${SLAB}font-size:18px;color:${[OR,TEAL,NAVY][k%3]}">Tonight you're ${E(c.full)}</div>
    <div style="position:relative;margin-top:7px;${TYPE}font-size:16px;line-height:1.3">${E(c.job)}</div></div>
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

/* ---------- evidence bags ---------- */
function bags(ctx){
  const slip=(h,t,c)=>`<div style="width:340px;height:122px;border:2px dashed #8a8a8a;box-sizing:border-box;padding:9px 14px"><div style="${SLAB}font-size:20px;line-height:1.05;color:${c}">${h}</div><div style="${TYPE}font-size:15px;line-height:1.27;margin-top:6px">${t}</div></div>`;
  return up(`<div style="display:flex;align-items:baseline;justify-content:space-between;height:38px"><div style="${SLAB}font-size:28px;line-height:1.1">Evidence bags</div><div style="font-size:15px">Whoever spots the moment opens the bag.</div></div>
   <div style="position:relative;width:714px;height:668px">${img("evidence.webp","Four evidence bags to cut and fold. Open when the masks come on, Pappas gets hungry, Johnny shoots the sky, somebody jumps","width:714px;height:668px;display:block")}
    ${[0,1,2,3].map(i=>`<div style="position:absolute;left:${i%2*364}px;top:${(i>>1)*342}px;width:350px;height:326px;box-sizing:border-box;border:1.5px dashed #6b5a3a"><div style="position:absolute;left:0;right:0;top:162px;border-top:1.5px dotted #6b5a3a"></div></div>`).join("")}</div>
   <div style="display:grid;grid-template-columns:350px 350px;gap:8px 14px;margin-top:12px">
    ${slip("Ninety seconds","Start a timer. Everyone swaps seats and takes their plate along. Last one sitting washes up.",RED)}${slip("Get him two","The person who opened this fetches two of something for the guest on their left. No questions.",TEAL)}
    ${slip("Let it out","Everybody face the ceiling and yell. The table picks the best one. They choose the next song.",NAVY)}${slip("Freefall","Arms out, chin up, hold it until a chute opens on screen. First to drop pours the next round.",OR)}</div>
   <div style="margin-top:10px;font-size:15px;line-height:1.3">Cut out, fold the top half behind on the dotted line, slide a slip in and tape the sides. Do not open early. That's tampering.</div>`,36);
}

/* ---------- the surf report: a game card for every guest ---------- */
function game(ctx){
  const n=guests(ctx),pages=Math.ceil(n/2),short={subs:"Subs",tacos:"Tacos",shrimp:ctx.veg?"Skewers":"Shrimp",snapper:"Snapper",ahi:"Ahi",split:"Banana split"};
  const on=["subs","tacos","shrimp","snapper","ahi"].filter(k=>kept(ctx,k)),left=on[0]?short[on[0]]:"Dinner",right=kept(ctx,"split")?short.split:on[1]?short[on[1]]:"Company";
  const scenes=["Johnny meets Pappas at the pool","Tyler drags Johnny out of the surf","The raid on the wrong house","Pappas puts in a lunch order","The whole crew goes skydiving","Johnny jumps with no parachute"],order=[3,5,0,2,4,1];
  const spot=["A petrol pump used as a flamethrower","Football on the beach","Surfing in the dark","A dog gets thrown","A bow tie","Pappas reads the comics","Someone shoots at the sky","Bodhi talks about the storm","A badge hits the water"];
  const card=x=>`<div style="position:absolute;left:${x}px;top:30px;width:520px;height:734px;outline:1.5px dashed #8a8a8a;overflow:hidden">${full("report.webp","",520,734)}
   <div style="position:absolute;left:32px;right:32px;top:20px;color:${INK}">
    <div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:5px solid ${INK};padding-bottom:7px"><div style="${ANT}font-size:46px;line-height:50px;color:${OR};white-space:nowrap;letter-spacing:1px">SURF REPORT</div><div style="${TYPE}font-size:13px;line-height:17px;text-align:right"><b>Undercover copy</b><br>Burn after dessert</div></div>
    <div style="display:flex;gap:8px;font-size:15px;line-height:20px;margin-top:12px"><b>Agent</b><span style="flex:1;border-bottom:1.5px solid ${INK}"></span></div>
    <div style="margin-top:13px;${SLAB}font-size:21px;line-height:25px">What happened first?</div><div style="font-size:13.5px;line-height:17px">Number these 1 to 6.</div>
    ${order.map(i=>`<div style="display:flex;align-items:center;gap:12px;height:36px;border-bottom:1.5px solid rgba(29,31,34,.35);font-size:16px"><span style="width:22px;height:22px;box-sizing:border-box;border:2px solid ${INK};background:#fff;flex:none"></span><span>${scenes[i]}</span></div>`).join("")}
    <div style="display:flex;align-items:baseline;justify-content:space-between;margin-top:14px"><span style="${SLAB}font-size:21px;line-height:25px">Did you see it?</span><span style="font-size:13.5px">Three in a row wins a button.</span></div>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5px;margin-top:6px">${spot.map((t,i)=>`<div style="height:58px;box-sizing:border-box;border:2px solid ${INK};background:${["#ffffff","#ffe0a3","#ffffff"][(i+(i/3|0))%3]};display:flex;align-items:center;justify-content:center;text-align:center;font-size:13.5px;line-height:15.5px;padding:0 6px">${t}</div>`).join("")}</div>
    <div style="font-size:15px;line-height:20px;margin-top:14px;display:flex;gap:8px"><b>My one last wave would be</b><span style="flex:1;border-bottom:1.5px solid ${INK}"></span></div>
    <div style="display:flex;justify-content:space-between;margin-top:18px;${HAND}font-size:27px;line-height:28px;color:${NAVY};white-space:nowrap"><span>${left} ___ / 10</span><span>${right} ___ / 10</span></div></div></div>`;
  const out=[];for(let p=0;p<pages;p++){const solo=p===pages-1&&n%2===1;
    out.push(side(card(30)+(solo?"":card(573))+`<div style="position:absolute;left:0;right:0;bottom:7px;text-align:center;font-size:12px;color:#555">One report per guest, handed in at the credits. ${has(ctx,"jobs")?"The real order is on the host's run sheet.":"The real order: the pool, the rescue, the raid, lunch, the skydive, no parachute."}</div>`))}
  return out;
}

/* ---------- food flags, bottle wraps and wax coasters ---------- */
const FLAGS=[["shrimp","Bonfire shrimp"],["tacos","Surf shack tacos"],["subs","Utah's subs"],["snapper","Bonfire snapper"],["ahi","Seared ahi"],["split","Banana split"]];
function flags(ctx){
  let html=full("flags.webp","Cloth food flags, two bottle wraps and four round board wax coasters",1123,794)+`<div style="position:absolute;left:32px;top:28px;font-size:16px"><b>Food flags.</b> Fold round a skewer at the white strip and glue.</div>`;
  const on=FLAGS.map(([k,n])=>{const d=dish(ctx,k);return {name:d&&(ctx.veg||d.name.length<24)?d.name:n,price:d?d.price:"",keep:d?kept(ctx,k):!(ctx.dishes||[]).length}}).filter(x=>x.keep);
  /* the cooked dishes close up and the spare notes get a joke, so the sheet never has holes in it */
  const spare=["Bodhi's. Ask first","Not evidence","Get two","Good for ninety seconds","Dropped once, still fine","Agent Harp's. Obviously"];
  while(on.length<6)on.push({name:spare.shift(),price:""});
  on.forEach((it,s)=>{
    const x=32+s%3*356,y=54+(s/3|0)*104;
    for(const dx of [0,184])html+=`<div class="sk-flag" style="position:absolute;left:${x+dx+7}px;top:${y+(it.price?8:10)}px;width:150px;height:${it.price?58:76}px;display:flex;align-items:center;justify-content:center;text-align:center;${HAND}font-size:26px;line-height:1.02;color:${NAVY}">${E(it.name)}</div>${it.price?`<div style="position:absolute;left:${x+dx}px;top:${y+68}px;width:164px;text-align:center;${ANT}font-size:14px;letter-spacing:.5px;color:${INK}">${E(it.price)}</div>`:""}`;
    html+=`<div style="position:absolute;left:${x-3}px;top:${y-3}px;width:354px;height:102px;box-sizing:border-box;border:1px dashed #a5a5a5"></div>`;
  });
  const d=drink(ctx);
  html+=`<div style="position:absolute;left:32px;top:267px;font-size:16px"><b>Bottle wraps.</b> 28cm long, so they go round a standard bottle. Trim the overlap.</div>
   <div class="sk-fitw" style="position:absolute;left:168px;width:746px;top:308px;height:62px;text-align:center;${SCR}font-size:46px;line-height:64px;color:${OR};white-space:nowrap">${E(d?d.name:"Cold ones, out the back")}</div>
   <div style="position:absolute;left:32px;top:503px;font-size:16px"><b>Board wax coasters.</b> Glue onto card. For glasses. Don't rub them on anything.</div>`;
  return side(html);
}
const buttons=()=>up(`<div style="text-align:center;${ANT}font-size:46px;line-height:1.1;letter-spacing:1px;color:${RED};padding-top:12px">Campaign buttons</div><div style="text-align:center;font-size:16px;margin-top:3px">Vote early. Vote for whoever has the best bow tie.</div>${img("buttons.webp","Fifteen glossy campaign buttons","position:absolute;left:0;top:92px;width:794px;height:1000px;display:block")}<div style="position:absolute;left:0;right:0;bottom:14px;text-align:center;font-size:14px">Sticker paper, or plain paper and double-sided tape. Shirts, hats, foreheads.</div>`);

/* ---------- lobby stills: real film stills, each with a tiny credit. A still that won't load falls back to a prop close-up ---------- */
const TMDB="https://image.tmdb.org/t/p/w1280";
const STILLS=[
  {src:TMDB+"/x5ycywkgb6Irw7np9QVXwwuySII.jpg",pos:"50% 50%",fb:"close-buttons.webp",cap:"The candidates",rot:-1.8,alt:"Two of the Ex-Presidents in rubber masks and suits"},
  {src:TMDB+"/tYiPOK9qM8mR9pfAJLJ5L1IT7WN.jpg",pos:"50% 50%",fb:"close-wax.webp",cap:"Meeting in progress",rot:1.5,alt:"Johnny and Bodhi clasp hands in freefall"},
  {src:TMDB+"/3PQLohxgvjUQgF94sY5SEgVKSS6.jpg",pos:"66% 50%",fb:"close-board.webp",cap:"Lesson one",rot:1.7,alt:"Johnny and Bodhi lean on a yellow surfboard"},
  {src:TMDB+"/tjOeKHWtHdNkeDbk7BUh0R48FIy.jpg",pos:"46% 50%",fb:"close-fire.webp",cap:"Pump number three",rot:-1.5,alt:"A masked robber turns a petrol pump into a flamethrower"}];
function lobby(){
  const pol=s=>`<div style="background:#ffffff;border:1px solid #999999;padding:14px 14px 0;transform:rotate(${s.rot}deg);box-shadow:4px 4px 0 rgba(0,0,0,.25)"><div style="position:relative;width:292px;height:330px;overflow:hidden">
    <img src="${s.src}" alt="${E(s.alt)}" data-fb="${U(s.fb)}" crossorigin="anonymous" style="width:292px;height:330px;display:block;object-fit:cover;object-position:${s.pos}">
    <div class="sk-credit" style="position:absolute;right:3px;bottom:2px;font-size:6.5px;line-height:1;color:#ffffff;opacity:.85;text-shadow:0 0 2px rgba(0,0,0,.9);white-space:nowrap">Point Break (1991), 20th Century Fox. Still via TMDB.</div></div>
    <div style="${HAND}font-size:33px;line-height:58px;text-align:center;color:${NAVY}">${s.cap}</div></div>`;
  return up(`${full("sand.webp","",794,1123)}<div style="position:relative;display:flex;flex-direction:column;align-items:center"><div style="background:#fff;padding:9px 34px 8px;box-shadow:3px 4px 0 rgba(0,0,0,.25);${ANT}font-size:45px;line-height:1.2;letter-spacing:.5px;color:${OR}">Surveillance photos</div>
   <div style="display:grid;grid-template-columns:repeat(2,322px);gap:52px 30px;margin-top:56px">${STILLS.map(pol).join("")}</div></div>`,34);
}
const cap2=(x,y,h,t)=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:16px"><b>${h}</b> ${t}</div>`;
const awards=()=>up(full("awards.webp","Big wave plaque, four awards and six skydive passes",794,1123)+cap2(40,240,"The plaque.","Stand it up, or tape it round a mug.")+cap2(40,630,"Awards.","Table votes, host signs.")+cap2(40,1036,"Skydive passes.","One each at the door. Last words before dessert."));
const hangers=()=>up(full("hangers.webp","Two door hangers shaped like surfboards. Paddling out, back in 15. Ninety seconds, in and out.",794,1123)+`<div style="position:absolute;left:0;right:0;bottom:34px;text-align:center;font-size:16px">Cut out the circle. Ninety seconds goes on the toilet door, paddling out goes on the lounge.</div>`);
const take=()=>up(img("take.webp","Eight novelty banknotes from the Bank of Bodhi, each with a ninety second dare","width:714px;height:964px;display:block")+`<div style="margin-top:16px;font-size:16.5px;line-height:1.38"><b>The take.</b> Cut them up and pile them in the middle. Pull a note, start a ninety second timer and do what it says. Pull it off and the note is yours. Most notes at the credits chooses the next film.</div>`,40);

/* ---------- the host's run sheet: only what's ticked and only what's cooking ---------- */
function jobs(ctx){
  const T=id=>has(ctx,id),K=k=>kept(ctx,k),r1=[],r2=[],r3=[],row=(l,a,b)=>l.push([a,b]);
  {const t=[T("place")&&"name cards",T("game")&&"surf reports",T("flags")&&"wax coasters",T("take")&&"the take"].filter(Boolean);if(t.length)row(r1,"Table",cap(join(t))+"."+(T("flags")?" Flags in the food.":""))}
  if(T("boards"))row(r1,"Boards","Mid-table, noses up, in raw sugar.");
  if(T("chute"))row(r1,"Drop zone","Clear some floor. Chutes threaded.");
  row(r1,"Lights","One warm lamp. Bonfire, not bank.");
  {const t=[T("door")&&"Sign out front.",T("hangers")&&"Hanger on the toilet door."].filter(Boolean);if(t.length)row(r1,"Doors",t.join(" "))}
  {const s=[K("shrimp")&&(ctx.veg?"skewers":"shrimp"),K("tacos")&&"tacos",K("ahi")&&"ahi"].filter(Boolean),t=[s.length&&cap(join(s))+" out.",drink(ctx)&&(/margarita/i.test(drink(ctx).name)?"Margaritas poured.":"Drinks poured.")].filter(Boolean);row(r2,"Johnny learns to surf",t.length?t.join(" "):"Top up the drinks.")}
  row(r2,"Surfing in the dark",K("snapper")?"Lights right down. Snapper on the table.":"Lights right down. Nobody talks.");
  row(r2,"Pappas wants lunch",(T("bags")?"Lunch bag. ":"")+(K("subs")?"Subs out, two at a time.":"Second helpings."));
  row(r2,"The skydive",T("chute")?"Pause it. Three jumps each.":"Arms out, everybody.");
  row(r3,"The masks come on",T("bags")?"Mask bag. Start the timer.":T("suit")?"Suits on. Nobody says a word.":"Everyone sits very still.");
  row(r3,"Johnny shoots the sky",T("bags")?"Sky bag. Warn the neighbours.":"Yell at the ceiling.");
  row(r3,"Any quiet bit",T("take")?"Someone pulls a note from the pile.":"Ask Johnny what he does for work.");
  row(r3,"No parachute",T("bags")?"Jump bag. Arms out.":"Hold on to the person next to you.");
  row(r2,"Bells Beach",(K("split")?"Banana split out. ":"")+(T("awards")?"Awards, then home.":"Say goodbye properly."));
  const R=([a,b])=>`<div style="display:grid;grid-template-columns:24px 190px minmax(0,1fr);gap:12px;padding:8px 0 5px;border-bottom:1.5px solid #9a9a95;font-size:16.5px;line-height:1.28"><span style="width:19px;height:19px;border:2.5px solid ${INK};box-sizing:border-box"></span><b>${E(a)}</b><span>${E(b)}</span></div>`;
  const H=t=>`<div style="margin-top:14px;${SLAB}font-size:22px">${t}</div>`;
  return up(`${full("paper.webp","",794,1123)}<div style="position:relative;${TYPE}padding:26px 22px">
    <div style="${ANT}display:flex;justify-content:space-between;align-items:flex-end;border-bottom:5px solid ${INK};padding-bottom:6px"><span style="font-size:27px;letter-spacing:1px">CASE FILE</span><span style="font-size:16px;letter-spacing:.5px">Host's eyes only</span></div>
    <div style="margin:12px 0 0;${ANT}font-size:52px;line-height:1.1;letter-spacing:.5px;color:${OR}">The run sheet</div>
    <div style="font-size:18.5px;margin-top:6px;line-height:1.35;width:640px">Watch the set, pick your moment, go. Nobody ever caught a wave by reading the whole page first.</div>
    ${H("Before they arrive")}${r1.map(R).join("")}${H("Once the film's on")}${r2.map(R).join("")}${H("When you see it")}${r3.map(R).join("")}
    <div style="margin-top:18px;display:grid;grid-template-columns:300px 1fr;gap:24px;font-size:16px;line-height:1.42"><div><div style="${SLAB}font-size:20px">The real order</div>1. The pool<br>2. The rescue<br>3. The raid<br>4. Lunch<br>5. The skydive<br>6. No parachute</div>
     <div style="width:330px"><div style="${SLAB}font-size:20px">Keep an eye on</div>Johnny. He's asking a lot of questions.${T("suit")?" Anyone in a suit.":""}<div style="${HAND}font-size:34px;line-height:36px;color:${NAVY};transform:rotate(-3deg);margin-top:14px">"Vaya con Dios."</div></div></div></div>`,36);
}

/* ---------- the phone invite: a board on the sand by the bonfire ---------- */
let BG=null;const bgImg=()=>BG||(BG=new Promise(ok=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>{BG=null;ok(null)};i.src=U("invite-bg.webp")}));
function wrapLines(x,t,max){const out=[];let l="";String(t).split(/\s+/).forEach(w=>{const n=l?l+" "+w:w;if(x.measureText(n).width>max&&l){out.push(l);l=w}else l=n});if(l)out.push(l);return out}
async function inviteDraw(cv,o){
  const x=cv.getContext("2d"),bg=await bgImg();x.setTransform(1,0,0,1,0,0);x.shadowColor="transparent";x.shadowBlur=0;
  x.fillStyle="#f3ead4";x.fillRect(0,0,1080,1920);if(bg)x.drawImage(bg,0,0,1080,1920);
  const c=CAST[(o.seat||0)%6],fitT=(t,cx,y,s,f,max,min=20)=>{x.font=f(s);while(x.measureText(t).width>max&&s>min)x.font=f(--s);x.fillText(t,cx,y);return s};
  const ant=s=>`${s}px Anton`,type=s=>`${s}px "Special Elite"`,hand=s=>`${s}px "Covered By Your Grace"`,scr=s=>`${s}px Yellowtail`;
  x.textAlign="center";x.textBaseline="middle";
  x.fillStyle="#ffffff";fitT("Surf's up",540,232,104,scr,420);
  x.fillStyle=INK;fitT(`From ${o.host||"your host"}`,540,408,42,type,720);
  fitT(o.guest?`${o.guest}, you're coming as`:"You're coming as",540,490,46,type,760);
  const one=!c.last;x.fillStyle=OR;fitT(c.first.toUpperCase(),540,one?730:670,one?270:216,ant,780);
  if(!one){x.fillStyle=TEAL;fitT(c.last.toUpperCase(),540,880,216,ant,780)}
  x.fillStyle=INK;fitT("Dinner and Point Break",540,one?940:1036,46,type,760);
  x.fillStyle=NAVY;fitT(o.when||"Date and time to come",540,one?1090:1138,84,ant,760);
  x.save();x.translate(735,1720);x.rotate(-.026);x.fillStyle=NAVY;x.font=hand(50);
  const L=wrapLines(x,"Bring a towel. Your secret job is waiting at the table.",530);L.forEach((l,i)=>x.fillText(l,0,(i-(L.length-1)/2)*56));x.restore();
}

const PIECES=[
  {id:"door",name:"Door sign",group:"Main props",thumb:"s-door.webp",pages:c=>[door(c)],lowPages:c=>[doorLow(c)]},
  {id:"boards",name:"The boards, both sides",group:"Main props",thumb:"s-boards.webp",pages:()=>[boards(),boardsUnder()],lowPages:()=>[boardsLow()]},
  {id:"chute",name:"The parachute and drop zone",group:"Main props",thumb:"s-chute.webp",pages:()=>[chute(),zone()]},
  {id:"place",name:"Place cards",group:"Main props",thumb:"s-place.webp",per:6,pages:place},
  {id:"bags",name:"Evidence bags",group:"Main props",thumb:"s-bags.webp",pages:c=>[bags(c)]},
  {id:"suit",name:"The Ex-Presidents' dinner suit",group:"Main props",thumb:"s-tux.webp",pages:()=>[suit()],lowPages:()=>[suitLow()]},
  {id:"game",name:"Surf report game cards",group:"Extras",thumb:"s-game.webp",per:2,pages:game},
  {id:"flags",name:"Food flags, bottle wraps and wax coasters",group:"Extras",thumb:"s-flags.webp",pages:c=>[flags(c)]},
  {id:"buttons",name:"Fifteen campaign buttons",group:"Extras",thumb:"s-buttons.webp",pages:()=>[buttons()]},
  {id:"lobby",name:"Lobby stills",group:"Extras",thumb:"s-lobby.webp",pages:()=>[lobby()]},
  {id:"awards",name:"Plaque, awards and skydive passes",group:"Extras",thumb:"s-awards.webp",pages:()=>[awards()]},
  {id:"hangers",name:"Door hangers",group:"Extras",thumb:"s-hangers.webp",pages:()=>[hangers()]},
  {id:"take",name:"The take, ninety second dares",group:"Extras",thumb:"s-take.webp",pages:()=>[take()]},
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
  fonts:"family=Alfa+Slab+One&family=Yellowtail&family=Special+Elite&family=Anton&family=Josefin+Sans:ital,wght@0,400;0,600;0,700;1,400&family=Covered+By+Your+Grace",
  fontNames:["Alfa Slab One","Yellowtail","Special Elite","Anton","Josefin Sans","Covered By Your Grace"],
  photo:U("whole-kit.webp"),photoAlt:"The whole Point Break kit laid out on the sand: beach shack door sign, four surfboards, a parachute, a black tie shirtfront, place cards, evidence bags, board wax and campaign buttons",
  inside:["A beach shack door sign","Four surfboards for the middle of the table","A parachute that works, and a drop zone to land it on","Place cards with a secret job each","Evidence bags to open when it happens","An Ex-Presidents' dinner suit to wear at the table","Surf report game cards, food flags and board wax coasters","Fifteen campaign buttons","Lobby stills, awards, skydive passes and door hangers","The take: eight ninety second dares","The host's run sheet","A phone invite for each guest"],
  groups:["Main props","Extras","Host"],quick:["place","game"],lowInk:true,
  pieces:PIECES,
  tips:[{when:"place",missing:"chute",text:"Roach packs the parachutes. Add them?"},
        {when:"game",missing:"buttons",text:"The surf reports win you a button. Add the buttons?"},
        {when:"suit",missing:"bags",text:"The mask bag starts the ninety second swap. Add the evidence bags?"}],
  cast:CAST.map(c=>c.full),
  invite:{draw:inviteDraw,w:1080,h:1920,bulbs:false},
  fit};
})();
