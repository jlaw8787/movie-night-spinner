/* Pulp Fiction (1994) signature table kit. Hand built from the design "Pulp Fiction table kit", page "Relit props".
   Loaded only when this film's kit is opened. It adds one entry to window.SIGKITS; app.js (openKit) draws the tick list,
   builds the ticked pages in the order shown and makes the PDF. Every page is a fixed A4 box in CSS pixels:
   794 x 1123 upright, 1123 x 794 on its side. Pictures live in assets/kits/pulp-fiction-1994/. */
(function(){
"use strict";
const KEY="pulp-fiction-1994",A=(window.KIT_BASE||"")+"assets/kits/"+KEY+"/",V=(window.KIT_VER||{})[KEY]||"";
/* every picture carries the kit's version, so a changed picture is fetched again rather than served from the phone's store */
const U=f=>A+f+(V?"?v="+V:"");
const E=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
/* text-align, letter-spacing and the like are set here, so nothing from the page around the kit reaches it */
const PAGE="box-sizing:border-box;position:relative;overflow:hidden;background:#ffffff;font-family:'Josefin Sans',sans-serif;color:#151515;text-align:left;letter-spacing:normal;text-transform:none;line-height:normal;font-size:16px;font-weight:400;";
const up=(html,pad=0)=>({w:794,h:1123,html:`<div style="width:794px;height:1123px;${PAGE}padding:${pad}px">${html}</div>`});
const side=(html,pad=0)=>({w:1123,h:794,html:`<div style="width:1123px;height:794px;${PAGE}padding:${pad}px">${html}</div>`});
const img=(f,alt,css)=>`<img src="${U(f)}" alt="${E(alt)}" style="${css}">`;
const full=(f,alt,w,h)=>img(f,alt,`position:absolute;left:0;top:0;width:${w}px;height:${h}px;display:block`);

/* the six characters, in the order Josh set: more than six guests start again at Vincent */
const CAST=[
  {first:"Vincent",last:"Vega",full:"Vincent Vega",card:"card-vincent.webp",job:"Announce every toilet trip before you go. Forget once and you clear the plates."},
  {first:"Mia",last:"Wallace",full:"Mia Wallace",card:"card-mia.webp",job:"You pick the first song. You also call the twist contest, whenever you like."},
  {first:"Jules",last:"Winnfield",full:"Jules Winnfield",card:"card-jules.webp",job:"First bite of the burger is yours. Give the whole table a verdict, loudly."},
  {first:"The",last:"Wolf",full:"The Wolf",card:"card-wolf.webp",job:"When the table is a mess, call it. Everyone follows your orders for two minutes."},
  {first:"Butch",last:"Coolidge",full:"Butch Coolidge",card:"card-butch.webp",job:"The gold watch is yours to guard. Call the break, then call everyone back in."},
  {first:"Fabienne",last:"",full:"Fabienne",card:"card-fabienne.webp",job:"Dessert is yours. Nobody gets pancakes until you say so."}];

/* the name on each prop card, set like the design's own lettering. The box is the width the name may take: kit.fit shrinks a long name to fit it */
const NAMEBOX={
  0:{css:"left:8px;right:8px;top:92px;height:60px;font-family:'Covered By Your Grace',cursive;font-size:60px;line-height:60px;color:#1b2f7a"},
  1:{css:"left:14px;right:14px;top:47px;height:70px;font-family:'Alfa Slab One',serif;font-size:66px;line-height:70px;color:#ffffff;-webkit-text-stroke:1.6px #151515;text-shadow:1px 1px 0 #151515,2px 2px 0 #151515,3px 3px 0 #151515,4px 4px 0 #151515;text-transform:uppercase"},
  2:{css:"left:12px;right:12px;top:52px;height:68px;font-family:'Alfa Slab One',serif;font-size:64px;line-height:68px;color:#ffffff;-webkit-text-stroke:1.5px #151515;text-shadow:1px 1px 0 #b3261e,2px 2px 0 #b3261e,3px 3px 0 #b3261e,4px 4px 0 #b3261e,5px 5px 0 #b3261e;text-transform:uppercase"},
  3:{css:"left:16px;right:16px;top:60px;height:56px;font-family:Georgia,'Times New Roman',serif;font-size:50px;line-height:56px;letter-spacing:2px"},
  4:{css:"left:10px;right:70px;top:34px;height:84px;font-family:'Anton',sans-serif;font-size:74px;line-height:84px;color:#b3261e;text-transform:uppercase"},
  5:{css:"left:62px;right:20px;top:46px;height:66px;font-family:'Alfa Slab One',serif;font-size:60px;line-height:66px;color:#ffffff;-webkit-text-stroke:1.5px #151515;text-shadow:1px 1px 0 #151515,2px 2px 0 #151515,3px 3px 0 #151515,4px 4px 0 #151515;text-transform:uppercase"}};

/* a dish on tonight's menu, picked by what it is, so a vegetarian swap or an unticked box follows it everywhere */
const DISH={chicken:/chicken|halloumi/i,eggs:/egg/i,fries:/fries/i,steak:/steak|cauli/i,burger:/burger|kahuna/i,stack:/pancake|stack/i,shake:/shake/i,coke:/coke/i};
const dish=(ctx,k)=>(ctx.dishes||[]).find(d=>DISH[k].test(d.raw))||null;
const kept=(ctx,k)=>{const d=dish(ctx,k);return !!(d&&d.kept)};
const has=(ctx,id)=>ctx.ticked.includes(id);
const join=a=>a.length<2?a.join(""):a.slice(0,-1).join(", ")+" and "+a[a.length-1];
const cap=s=>s?s[0].toUpperCase()+s.slice(1):s;

/* ---------- the door sign ---------- */
function door(ctx){
  const t=ctx.time;
  const raised="font-family:'Alfa Slab One',serif;font-size:43px;line-height:1;color:#f4f3ef;text-shadow:0 -1px 0 #ffffff,1px 1px 0 #a9a9a4,2px 2px 0 #6d6d69,3px 3px 0 #3b3b39,4px 4px 0 #1d1d1c,5px 5px 0 #121212,6px 8px 9px rgba(0,0,0,.42);white-space:nowrap";
  const doors=t?`<div class="sk-fitw" style="position:absolute;left:84px;width:312px;top:984px;${raised}">Doors ${E(t)}</div>`
    :`<div style="position:absolute;left:84px;width:312px;top:984px;display:flex;align-items:flex-end;gap:12px;${raised}"><span>Doors</span><span style="flex:1;height:5px;margin-bottom:4px;background:#f4f3ef;box-shadow:1px 1px 0 #a9a9a4,2px 2px 0 #6d6d69,3px 3px 0 #3b3b39,4px 4px 0 #1d1d1c,5px 6px 7px rgba(0,0,0,.4)"></span></div>`;
  return up(full("door.webp","Chipped tin sign with lit bulbs. Jack Rabbit Slim's. Tonight. One table. Every booth's a car. Twist contest, one song, shoes off. Pulp Fiction. Hands off the briefcase.",794,1123)+doors);
}
/* the low-ink door sign: line work on white, lit by one lamp top left. Only the bulbs glow */
function doorLow(ctx){
  const bulb=`<div style="width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 38% 32%,#ffffff 0 18%,#fff3b8 34%,#ffd75a 62%,#e7a51c);border:2px solid #151515;box-shadow:0 0 0 4px rgba(255,214,90,.22),0 0 9px 5px rgba(255,214,90,.28)"></div>`;
  const row=`<div style="display:flex;justify-content:space-between;width:640px">${bulb.repeat(17)}</div>`;
  const chk=img("li-checker.webp","","width:706px;height:30px;flex:none;display:block;object-fit:cover;object-position:left top");
  const t=ctx.time;
  const doors=t?`<div class="sk-fitw" style="width:300px;font-family:'Alfa Slab One',serif;font-size:40px;line-height:1;color:#151515;white-space:nowrap">Doors ${E(t)}</div>`
    :`<div style="width:300px;display:flex;align-items:flex-end;gap:10px;font-family:'Alfa Slab One',serif;font-size:40px;line-height:1"><span>Doors</span><span style="flex:1;border-bottom:3px solid #151515;margin-bottom:5px"></span></div>`;
  return up(`<div style="width:730px;height:1059px;box-sizing:border-box;border:12px solid #151515;border-radius:34px;overflow:hidden;position:relative;background:radial-gradient(ellipse 120% 80% at 0% 0%,#ffffff 0 30%,#f7f8f7 70%,#f1f2f1);box-shadow:inset 3px 3px 0 #ffffff,inset -2px -2px 0 #d9dad8">
    <div style="position:absolute;left:10px;top:10px;width:16px;height:16px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffffff,#d5d5d2 60%,#9b9b97);border:1.5px solid #151515"></div>
    <div style="position:absolute;right:10px;top:10px;width:16px;height:16px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffffff,#d5d5d2 60%,#9b9b97);border:1.5px solid #151515"></div>
    <div style="position:absolute;left:10px;bottom:10px;width:16px;height:16px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffffff,#d5d5d2 60%,#9b9b97);border:1.5px solid #151515"></div>
    <div style="position:absolute;right:10px;bottom:10px;width:16px;height:16px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffffff,#d5d5d2 60%,#9b9b97);border:1.5px solid #151515"></div>
    <div style="position:absolute;left:30px;top:44px;right:30px;bottom:44px;border:2px solid #b9bab6;border-radius:20px;box-shadow:1px 1px 0 #ffffff"></div>
    <div style="display:flex;flex-direction:column;align-items:center;height:100%;position:relative">${chk}
    <div style="font-family:'Yellowtail',cursive;font-size:98px;line-height:1.05;color:#e8336d;text-shadow:-1px -1px 0 #ffd0de,2px 2px 0 #b3204f;white-space:nowrap;margin-top:26px;transform:rotate(-4deg)">Jack Rabbit Slim's</div>
    <div style="font-family:'Special Elite',monospace;font-size:23px;margin-top:14px;background:linear-gradient(160deg,#fffbef,#fff3d6);padding:9px 18px 5px;border:3px solid #151515;box-shadow:3px 3px 0 #d9d2c0">Tonight. One table. Every booth's a car.</div>
    <div style="margin-top:30px">${row}</div>
    <div style="margin:12px 0;width:640px;box-sizing:border-box;background:linear-gradient(155deg,#ffffff 0 40%,#f3f3f3);border:5px solid #151515;box-shadow:inset 2px 2px 0 #ffffff,inset -3px -3px 0 #e2e2e2;padding:28px 0 34px;display:flex;flex-direction:column;align-items:center;gap:16px">
      <div style="font-family:'Alfa Slab One',serif;font-size:158px;line-height:1;color:#ffd23a;-webkit-text-stroke:3.8px #151515;text-shadow:-2px -2px 0 #fff4c2,1px 1px 0 #e8336d,2px 2px 0 #e8336d,3px 3px 0 #e8336d,4px 4px 0 #e8336d,5px 5px 0 #e8336d,6px 6px 0 #e8336d,7px 7px 0 #e8336d,8px 8px 0 #e8336d,9px 9px 0 #e8336d,10px 10px 0 #e8336d;white-space:nowrap">TWIST</div>
      <div style="font-family:'Alfa Slab One',serif;font-size:112px;line-height:1;color:#ffffff;-webkit-text-stroke:2.7px #151515;text-shadow:1px 1px 0 #e8336d,2px 2px 0 #e8336d,3px 3px 0 #e8336d,4px 4px 0 #e8336d,5px 5px 0 #e8336d,6px 6px 0 #e8336d,7px 7px 0 #e8336d,8px 8px 0 #e8336d;white-space:nowrap">CONTEST</div>
      <div style="font-family:'Yellowtail',cursive;font-size:52px;line-height:1;color:#c42355">one song, shoes off</div></div>
    ${row}
    <div style="margin-top:30px;width:100%;background:linear-gradient(180deg,#ffffff,#f6f6f6);border-top:7px solid #151515;border-bottom:7px solid #151515;padding:20px 0 24px;display:flex;justify-content:center">
      <div style="font-family:'Alfa Slab One',serif;font-size:80px;line-height:1;color:#ffd23a;-webkit-text-stroke:1.9px #151515;text-shadow:-1px -1px 0 #fff4c2,1px 1px 0 #151515,2px 2px 0 #151515,3px 3px 0 #151515,4px 4px 0 #151515,5px 5px 0 #151515,6px 6px 0 #151515,7px 7px 0 #151515,8px 8px 0 #151515;white-space:nowrap">PULP FICTION</div></div>
    <div style="margin-top:24px;width:610px;display:flex;justify-content:space-between;align-items:center">${doors}
      <div style="font-family:'Special Elite',monospace;font-size:21px;background:linear-gradient(160deg,#fffbef,#fff3d6);border:3px solid #151515;box-shadow:3px 3px 0 #d9d2c0;padding:12px 14px 6px">Hands off the briefcase.</div></div>
    <div style="margin-top:auto;width:100%">${chk}</div></div>
    ${img("li-grain.webp","","position:absolute;left:0;top:0;width:706px;height:1035px;pointer-events:none")}</div>`,32);
}

/* ---------- the briefcase ---------- */
const brief=()=>side(full("briefcase.webp","Black leather briefcase with scratched brass locks set to 666",1123,794)+`<div style="position:absolute;left:0;right:0;bottom:5px;text-align:center;font-size:13px">Glue to the front of a shoebox. Heavy on ink, so there's a low-ink version in the extras.</div>`);
const glow=()=>side(full("glow.webp","Quilted gold lining lit from inside the case",1123,794)+`<div style="position:absolute;left:24px;right:24px;top:708px;font-size:17px;line-height:1.35;text-align:center"><b>Tape this inside the lid.</b> Line the box with gold foil and hide a battery light under it. Never a candle.<br>Fill it with gold chocolate coins. Open it facing one guest, and never say what's inside.</div>`);
/* the low-ink briefcase parts are drawn art (assets li-*.webp, made from the design's own shapes with a brass sheen and one lamp top left),
   as pictures rather than inline drawings, which the PDF copy leaves out */
function briefLow(){
  const latch=img("li-latch.webp","","width:120px;height:150px;display:block");
  const corner=r=>img("li-corner.webp","",`width:84px;height:84px;display:block;transform:rotate(${r}deg)`);
  const wheel=`<div style="width:58px;height:84px;border:3px solid #151515;border-radius:6px;box-sizing:border-box;background:linear-gradient(180deg,#e9e9e6 0,#ffffff 30%,#ffffff 62%,#dcdcd8);font-family:'Alfa Slab One',serif;font-size:50px;line-height:78px;text-align:center">6</div>`;
  return up(`<div role="heading" aria-level="1" style="margin:0;font-family:'Alfa Slab One',serif;font-weight:400;font-size:40px;line-height:1.05">The briefcase</div>
   <div style="font-size:19px;line-height:1.35;margin-top:8px">Turns any shoebox into the centrepiece. Dessert goes inside. Everyone will ask.</div>
   <div style="margin-top:22px;display:flex;justify-content:space-between;align-items:center">${latch}
    ${img("li-handle.webp","","width:390px;height:130px;display:block")}
    ${latch}</div>
   <div style="margin-top:24px;display:flex;justify-content:space-between;align-items:center">${corner(0)}${corner(90)}
    <div style="width:260px;height:120px;box-sizing:border-box;border:3px solid #151515;border-radius:12px;background:linear-gradient(135deg,#fff0b5,#f2cf5c 45%,#dcae35);box-shadow:inset 2px 2px 0 #fff7d6;display:flex;align-items:center;justify-content:center;gap:9px">${wheel.repeat(3)}</div>
    ${corner(270)}${corner(180)}</div>
   <div style="margin-top:24px;position:relative;width:714px;height:330px;border:2px dashed #8a8a8a;box-sizing:border-box;overflow:hidden;background:radial-gradient(ellipse 70% 90% at 50% 100%,#fff3c4 0,#fff8df 45%,#ffffff 80%)">
    ${img("li-rays.webp","","display:block;position:absolute;left:0;top:0;width:714px;height:330px;opacity:.55")}
    <div style="position:absolute;left:0;right:0;top:104px;text-align:center;font-family:'Yellowtail',cursive;font-size:100px;line-height:1;color:#151515;text-shadow:0 0 18px rgba(255,214,90,.65)">Say nothing</div>
    <div style="position:absolute;left:0;right:0;top:262px;text-align:center;font-size:20px;font-weight:700">Glow card: sits inside the lid</div></div>
   <div style="margin-top:24px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 32px;font-size:18px;line-height:1.35">
    <div><b>1.</b> Wrap a hinged shoebox in black paper, or paint it.</div><div><b>2.</b> Glue on the handle, latches, lock and corners.</div>
    <div><b>3.</b> Stick the glow card inside the lid. Line the box with gold tissue or foil.</div><div><b>4.</b> Tuck a battery light under the tissue. Never a candle.</div>
    <div><b>5.</b> Fill it with wrapped sweets or gold chocolate coins.</div><div><b>6.</b> Dim the room, open it facing one guest only, and say nothing.</div></div>`,40);
}

/* ---------- the gold watch ---------- */
const watch=()=>up(`<div style="display:flex;gap:10px;align-items:flex-start">
  <div style="flex:none">${img("watch.webp","Old gold wristwatch on a worn leather strap, to cut out","width:200px;height:1010px;display:block")}</div>
  <div style="flex:none">${img("watch.webp","Old gold wristwatch on a worn leather strap, to cut out","width:200px;height:1010px;display:block")}</div>
  <div style="width:304px;height:690px;position:relative;overflow:hidden;margin-top:10px;transform:rotate(1.5deg);box-shadow:0 0 0 1px #a08a5c">
   ${img("paper-sheet.webp","","position:absolute;left:0;top:-40px;width:304px;height:770px;object-fit:cover;object-position:20% 50%")}
   <div style="position:relative;padding:32px 30px;font-family:'Special Elite',monospace;font-size:17px;line-height:1.35">
    <div style="font-family:'Alfa Slab One',serif;font-size:25px;line-height:1.12">This watch has been through a lot</div>
    <div style="margin-top:14px">
     <div style="padding:9px 0 6px;border-bottom:1.5px solid #7a6238"><b>Great-granddad</b><br>Bought it in Knoxville. Wore it to the First World War.</div>
     <div style="padding:9px 0 6px;border-bottom:1.5px solid #7a6238"><b>Granddad</b><br>Took it to Wake Island.</div>
     <div style="padding:9px 0 6px;border-bottom:1.5px solid #7a6238"><b>Dad</b><br>Kept it safe in Vietnam. Somehow.</div>
     <div style="padding:9px 0 6px;border-bottom:1.5px solid #7a6238"><b>Butch</b><br>Went back to the flat for it.</div>
     <div style="padding-top:14px"><b>Tonight</b></div><div style="border-bottom:2px solid #151515;height:34px"></div></div>
    <div style="font-family:'Covered By Your Grace',cursive;font-size:31px;line-height:1.05;color:#1b2f7a;transform:rotate(-3deg);margin-top:20px">Don't ask where he kept it.</div></div></div></div>
  <div style="position:absolute;left:474px;width:276px;top:768px;font-size:17px;line-height:1.35"><b style="font-family:'Alfa Slab One',serif;font-weight:400;font-size:23px">How it works</b><br>Glue the sheet to thin card and cut out the watch. Tape or clip the strap round Butch's wrist.<br><br>When Butch hands it over, the film stops for fifteen minutes. Whoever wears it next presses play.<br><br>There's a spare, because someone will lose one.</div>`,40);

/* ---------- place cards: the prop faces the table, the secret job faces the guest ---------- */
function tent(ctx,name,i){
  const c=CAST[i%6],k=i%6;
  let pic=c.card,extra="";
  /* on a vegetarian night Vincent's check reads cauli, like the menu */
  if(k===0&&ctx.veg){pic="card-vincent-blank1.webp";extra=`<div style="position:absolute;left:12px;top:23px;font-family:'Covered By Your Grace',cursive;font-size:25px;line-height:27px;color:#1b2f7a;white-space:nowrap">Cauli, charred</div>`}
  const nm=name?`<div class="sk-name" style="position:absolute;${NAMEBOX[k].css};text-align:center;white-space:nowrap;overflow:hidden">${E(name)}</div>`:"";
  /* the card's own surface laid back over the lettering at low strength: paper fibre, wear and scuffs show through, so the name reads printed in */
  const wear=name||extra?img(pic,"",`position:absolute;left:0;top:0;width:313px;height:156px;opacity:${k===0||k===3?.22:.3}`):"";
  return `<div style="border:2px dashed #8a8a8a;margin:-1px;height:337px;box-sizing:border-box">
   <div style="height:158px;box-sizing:border-box;border-top:2px dotted #8a8a8a;transform:rotate(180deg);position:relative;overflow:hidden;padding:18px 26px 8px;display:flex;flex-direction:column;justify-content:center;text-align:center">
    ${img("paper-sheet.webp","","position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:"+(20+k*12)+"% "+(15+k*13)+"%;opacity:.55")}
    <div style="position:absolute;left:0;right:0;top:0;height:9px;overflow:hidden">${img("li-checker.webp","","position:absolute;left:0;top:0;width:219px;height:9px")}${img("li-checker.webp","","position:absolute;left:219px;top:0;width:219px;height:9px")}</div>
    <div style="position:absolute;left:0;right:0;bottom:5px;font-family:'Yellowtail',cursive;font-size:15px;line-height:1;color:#b81c50;opacity:.8">Jack Rabbit Slim's</div>
    <div style="position:relative;font-family:'Alfa Slab One',serif;font-size:18px;color:#b81c50">Tonight you're ${E(c.full)}</div>
    <div style="position:relative;margin-top:7px;font-family:'Special Elite',monospace;font-size:17px;line-height:1.3">${E(c.job)}</div></div>
   <div style="height:175px;display:flex;align-items:center;justify-content:center"><div style="width:313px;height:156px;position:relative">${img(pic,"","width:313px;height:156px;display:block")}${extra}${nm}${wear}</div></div></div>`;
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

/* ---------- matchbooks ---------- */
function matchbooks(){
  const cov=(f,alt)=>`<div style="width:178px;height:562px;position:relative">${img(f,alt,"width:178px;height:562px;display:block")}<div style="position:absolute;left:0;top:0;width:178px;height:562px;box-sizing:border-box;border:1.5px dashed #6b6b6b"></div></div>`;
  const slip=(h,t)=>`<div style="width:178px;height:258px;border:2px dashed #8a8a8a;box-sizing:border-box">${img("matches.webp","","width:174px;height:81px;display:block")}<div style="padding:9px 10px;text-align:center"><div style="font-family:'Alfa Slab One',serif;font-size:20px;line-height:1.05;color:#b81c50">${h}</div><div style="font-family:'Special Elite',monospace;font-size:15px;line-height:1.26;margin-top:7px">${t}</div></div></div>`;
  return up(`<div role="heading" aria-level="1" style="margin:0 0 12px;font-family:'Alfa Slab One',serif;font-weight:400;font-size:30px;line-height:1.1">Open when matchbooks</div>
   <div style="display:flex;justify-content:space-between">${cov("match-shakes.webp","Open when the shakes land. Matchbook cover to cut and fold")}${cov("match-quiet.webp","Open when it goes quiet. Matchbook cover to cut and fold")}${cov("match-music.webp","Open when the music starts. Matchbook cover to cut and fold")}${cov("match-wolf.webp","Open when The Wolf calls. Matchbook cover to cut and fold")}</div>
   <div style="display:flex;justify-content:space-between;margin-top:16px">${slip("One sip each","Same shake, round the table. Worth five dollars? The loudest no buys the next one.")}${slip("Sixty seconds","Comfortable silence. First to talk, laugh or grab a phone gets the next round.")}${slip("Shoes off","Couples up, numbers on. One song, no sitting. The table votes.")}${slip("Two minutes","Hand this to The Wolf. Clear the table. Do as you are told and say please.")}</div>
   <div style="margin-top:14px;font-size:16px;line-height:1.35"><b>1.</b> Cut out the covers and the match slips. <b>2.</b> Fold the brown strip up over the bottom of a slip and staple it. <b>3.</b> Fold the cover down at the black spine and tuck it behind the strip. The dare stays hidden until someone opens it. No real matches needed.</div>`,40);
}
const fight=()=>up(full("fight.webp","Fight poster. Main event, one night only. Battle of the Titans. Coolidge vs Wilson. Also on the card: Vossler vs Martinez. Stamped: He won. Big problem.",794,1123));

/* ---------- game cards: two to a page, one per guest. Each is a Jack Rabbit Slim's menu card: aged card stock in a chrome frame,
   the sign's red header, a checker strip, a five dollar shake badge, and the 50s floor show along the foot. The score line rates a dish that's on tonight ---------- */
function game(ctx){
  const n=guests(ctx),pages=Math.ceil(n/2);
  /* the design scores the burger and asks if the shake was worth five dollars. An unticked dish gives way to the next one still on */
  const order=["burger","steak","chicken","fries","eggs","stack"],firstKept=order.find(k=>kept(ctx,k));
  const short={burger:"Burger",steak:ctx.veg?"Cauli":"Steak",chicken:ctx.veg?"Halloumi":"Chicken",fries:"Fries",eggs:"Eggs",stack:"Pancakes"};
  const left=firstKept?short[firstKept]:"Dinner",right=kept(ctx,"shake")?null:"Dinner";
  const hand="font-family:'Covered By Your Grace',cursive;font-size:24px;line-height:30px;color:#1b2f7a;white-space:nowrap";
  const scenes=["Two robbers stand up in a coffee shop","Jules and Vincent collect a briefcase","Mia and Vincent hit the dance floor","A captain hands a boy a gold watch","Butch and Fabienne leave by chopper","The Wolf turns up in a dinner suit"];
  const spot=["The glow","Red Apple smokes","Big Kahuna bag","A square drawn in the air","The gold watch","Samurai sword","Banana Slugs tee","Bare feet","A toilet door closing"];
  const chrome="linear-gradient(135deg,#fbfbfa 0%,#a3a6a9 18%,#eef0f0 34%,#7f8387 52%,#e4e6e6 70%,#9b9ea1 86%,#f4f5f5 100%)";
  const ring=(sz,inner)=>`<div style="width:${sz}px;height:${sz}px;border-radius:50%;background:${chrome};padding:3px;box-sizing:border-box;flex:none">${inner}</div>`;
  const card=x=>`<div style="position:absolute;left:${x}px;top:30px;width:520px;height:734px;border:1.5px dashed #9a9a9a;box-sizing:border-box;padding:7px">
   <div style="width:100%;height:100%;border-radius:22px;background:${chrome};padding:8px;box-sizing:border-box;box-shadow:0 0 0 1.5px #55585b">
    <div style="position:relative;width:100%;height:100%;border-radius:15px;overflow:hidden;box-shadow:0 0 0 1.5px #55585b">
     ${img("paper-sheet.webp","","position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:30% 40%")}
     <div style="position:absolute;left:0;top:0;right:0;bottom:0;background:radial-gradient(ellipse 90% 70% at 15% 0%,rgba(255,250,235,.55),rgba(255,250,235,0) 70%)"></div>
     <div style="position:relative;height:96px;background:linear-gradient(180deg,#ef4a7b 0%,#d42a5c 55%,#b51f4d 100%);box-shadow:0 2px 0 #7d1335;text-align:center">
      <div style="position:absolute;left:0;right:0;top:1px;height:2px;background:rgba(255,210,225,.7)"></div>
      <div style="padding-top:6px;font-family:'Yellowtail',cursive;font-size:54px;line-height:58px;color:#ffffff;white-space:nowrap;text-shadow:-1px -1px 0 #ffc2d4,2px 2px 0 #7d1335,3px 3px 0 #7d1335">Jack Rabbit Slim's</div>
      <div style="font-family:'Anton',sans-serif;font-size:13px;letter-spacing:.22em;line-height:20px;color:#ffe9a8;white-space:nowrap">GUEST CHECK &#183; NO. 1994 &#183; EVERY BOOTH'S A CAR</div></div>
     <div style="position:relative;height:14px;overflow:hidden;border-bottom:1.5px solid #151515">${img("li-checker.webp","","position:absolute;left:0;top:0;width:341px;height:14px")}${img("li-checker.webp","","position:absolute;left:341px;top:0;width:341px;height:14px")}</div>
     <div style="position:relative;padding:12px 20px 0">
      <div style="position:absolute;right:16px;top:8px;transform:rotate(9deg)">${ring(70,`<div style="width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 35% 30%,#5fd3cc,#1aa7a1 55%,#0e7d79);text-align:center;color:#ffffff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.35)"><div style="font-family:'Anton',sans-serif;font-size:28px;line-height:34px;padding-top:6px;text-shadow:1px 1px 0 #0b5c59">$5</div><div style="font-family:'Anton',sans-serif;font-size:10px;letter-spacing:.14em;line-height:10px">SHAKE</div></div>`)}</div>
      <div style="font-family:'Alfa Slab One',serif;font-size:24px;line-height:28px;color:#2c2423">What really happened first?</div>
      <div style="font-size:14px;line-height:19px;color:#3a302c;margin-top:2px">The film's out of order. Number these 1 to 6.</div>
      <div style="margin-top:6px">${scenes.map(t=>`<div style="display:flex;align-items:center;gap:11px;height:36px;border-bottom:1.5px dotted #8b7a62">${ring(25,`<div style="width:100%;height:100%;border-radius:50%;background:#fffdf6"></div>`)}<span style="font-size:16px;line-height:18px;color:#211a17;padding-top:3px">${t}</span></div>`).join("")}</div>
      <div style="display:flex;align-items:baseline;gap:10px;margin-top:16px"><span style="font-family:'Alfa Slab One',serif;font-size:22px;line-height:26px;color:#2c2423">Spot it, cross it off</span><span style="font-size:14px;color:#3a302c">Three in a row wins a refill.</span></div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:7px">${spot.map((t,i)=>`<div style="height:52px;border-radius:7px;border:2px solid #2c2423;background:${["rgba(255,253,246,.8)","rgba(255,239,184,.75)","rgba(255,226,236,.75)"][(i+Math.floor(i/3))%3]};display:flex;align-items:center;justify-content:center;text-align:center;font-size:13.5px;line-height:16px;padding:3px 6px 0;box-sizing:border-box;color:#211a17">${t}</div>`).join("")}</div>
      <div style="display:flex;justify-content:space-between;margin-top:14px;padding:0 2px;border-bottom:1.5px solid #8b7a62">
       <div style="${hand}">${left} ___ / 10</div><div style="${hand}">${right?`${right} ___ / 10`:"Shake worth $5? Yes / No"}</div></div>
     </div>
     <div style="position:absolute;left:0;right:0;bottom:0;height:30px;background:linear-gradient(180deg,#1aa7a1,#13857f);border-top:1.5px solid #0b5c59;display:flex;align-items:center;justify-content:center;font-family:'Special Elite',monospace;font-size:12px;color:#fff7df;white-space:nowrap">Ed Sullivan hosts. Ricky Nelson sings. Buddy Holly waits tables.</div>
    </div></div></div>`;
  const out=[];for(let p=0;p<pages;p++){
    const solo=p===pages-1&&n%2===1;
    out.push(side(card(30)+(solo?"":card(573))+`<div style="position:absolute;left:0;right:0;bottom:6px;text-align:center;font-size:12px;color:#555">One card per guest. Pencils down when the credits roll.${has(ctx,"jobs")?" The real order is on the host's job sheet.":" The real order: the watch, the briefcase, the Wolf, the coffee shop, the twist, the chopper."}</div>`));
  }
  return out;
}

/* ---------- food flags, bottle wraps and coasters ---------- */
const FLAGS=[{k:"chicken",n:"Buddy Holly chicken",p:"3.95"},{k:"eggs",n:"Mamie's devilled eggs",p:"2.95"},{k:"fries",n:"Slim's fries",p:"1.95"},{k:"steak",n:"Douglas Sirk steak",p:"15.95"},{k:"burger",n:"Big Kahuna burger",p:"6.95"},{k:"stack",n:"Coffee shop stack",p:"3.50"}];
const CELLX=[32,216,388,571,743,927],CELLW=[163.5,164,163,164,164,164],ROWY=[54,158],ROWH=[99.5,98.5];
function flags(ctx){
  const on=FLAGS.map(F=>{const d=dish(ctx,F.k);return {F,d,keep:d?d.kept:true}}).filter(x=>x.keep);
  let html=full("flags.webp","Food flags, two Vanilla Coke bottle wraps and four 45 record coasters",1123,794);
  for(let s=0;s<6;s++){
    const it=on[s],r=s<3?0:1,c0=(s%3)*2;
    const name=it?(it.d&&it.d.name?it.d.name:it.F.n):"",price=it?(it.d&&it.d.price?it.d.price:it.F.p):"";
    const same=it&&it.F===FLAGS[s]&&name===FLAGS[s].n&&price===FLAGS[s].p;
    if(same)continue;
    for(const c of [c0,c0+1]){const x=CELLX[c],y=ROWY[r],w=CELLW[c],h=ROWH[r];
      html+=it?`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;overflow:hidden">${img(`flag-${r}${c}.webp`,"",`position:absolute;left:0;top:0;width:${w}px;height:${h}px`)}
        <div class="sk-flag" style="position:absolute;left:8px;right:8px;top:17px;height:44px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'Alfa Slab One',serif;font-size:17.5px;line-height:19px;color:#2c2423;text-shadow:0 1px 0 rgba(255,255,255,.35),0 -1px 0 rgba(0,0,0,.18)">${E(name)}</div>
        <div style="position:absolute;left:0;right:0;top:63px;text-align:center;font-weight:700;font-size:13.5px;color:#2c2423;text-shadow:0 1px 0 rgba(255,255,255,.3)">${E(price)}</div>
        ${img(`flag-${r}${c}.webp`,"",`position:absolute;left:0;top:0;width:${w}px;height:${h}px;opacity:.2`)}</div>`
        :""}
    /* an empty pair goes white, dashes and fold strip with it */
    if(!it){const x=CELLX[c0]-6,w=CELLX[c0+1]+CELLW[c0+1]-CELLX[c0]+14;html+=`<div style="position:absolute;left:${x}px;top:${ROWY[r]-6}px;width:${w}px;height:${ROWH[r]+12}px;background:#ffffff"></div>`}
  }
  /* no Vanilla Coke tonight: the bottle wraps come off the sheet */
  /* the coasters move up into the space, so the sheet doesn't read as half empty */
  const coke=dish(ctx,"coke"),noCoke=coke&&!coke.kept,dy=noCoke?-268:0;
  if(noCoke)html+=`<div style="position:absolute;left:0;top:258px;width:1123px;height:536px;background:#ffffff"></div><div style="position:absolute;left:0;top:${545+dy}px;width:1123px;height:220px;overflow:hidden">${img("flags.webp","","position:absolute;left:0;top:-545px;width:1123px;height:794px")}</div>`;
  /* kids and no-alcohol nights: the teal coaster loses its bourbon */
  if(ctx.dry)html+=`<div style="position:absolute;left:520px;top:${575+dy}px;width:127.5px;height:122.5px">${img("coaster-blank.webp","","position:absolute;left:0;top:0;width:127.5px;height:122.5px")}<div style="position:absolute;left:0;right:0;top:69px;text-align:center;font-weight:700;font-size:13px;line-height:15px;color:#151515">Mia's<br>order</div>${img("coaster-blank.webp","","position:absolute;left:0;top:0;width:127.5px;height:122.5px;opacity:.25")}</div>`;
  return side(html);
}
/* the sticker sheet, finished with the sign's checker strip and the floor show along the foot */
const stickers=()=>up(full("stickers.webp","Nine glossy stickers: the briefcase, five dollar shake, the gold watch, Royale with cheese, twist trophy, Vincent is in here, one song, round five, pancakes",794,1123)+
  `<div style="position:absolute;left:60px;right:60px;top:1010px;height:12px;overflow:hidden;border-top:1.5px solid #151515;border-bottom:1.5px solid #151515">${img("li-checker.webp","","position:absolute;left:0;top:0;width:292px;height:12px")}${img("li-checker.webp","","position:absolute;left:292px;top:0;width:292px;height:12px")}${img("li-checker.webp","","position:absolute;left:584px;top:0;width:292px;height:12px")}</div>
   <div style="position:absolute;left:60px;right:60px;top:1032px;text-align:center;font-family:'Special Elite',monospace;font-size:16px;line-height:1.35;color:#2c2423">Marilyn and Mamie Van Doren work the floor. Jayne Mansfield has the night off.</div>`);

/* ---------- lobby stills: real film stills, each with a tiny credit. A still that won't load falls back to the design's prop close-up ---------- */
const TMDB="https://image.tmdb.org/t/p/w1280";
const STILLS=[
  {src:TMDB+"/vrk8HqZ6Q5vaW1fYqTbfupsPpXQ.jpg",pos:"50% 40%",fb:"close-twist.webp",cap:"Never in doubt",rot:-2,alt:"Mia and Vincent dancing at Jack Rabbit Slim's",via:"TMDB"},
  {src:TMDB+"/hiShwHIT1NAvTcA7ThCySbsUIH.jpg",pos:"50% 35%",fb:"close-burger.webp",cap:"That is a tasty burger",rot:1.6,alt:"Jules at the breakfast table with Brett's Big Kahuna cup",via:"TMDB"},
  {src:TMDB+"/1z0Mh1mVuIkAEqMXDzJwRSiahLm.jpg",pos:"50% 35%",fb:"close-watch.webp",cap:"Worth going back for",rot:1.4,alt:"Butch back at his flat for the gold watch",via:"TMDB"},
  {src:U("still-wolf.webp"),pos:"50% 50%",fb:"close-wolf.webp",cap:"Ahead of schedule",rot:-1.7,alt:"The Wolf looks over the car while Vincent and Jules wait",via:"FILMGRAB"}];
function lobby(){
  const pol=s=>`<div style="background:#ffffff;border:1px solid #999999;padding:14px 14px 0;transform:rotate(${s.rot}deg);box-shadow:4px 4px 0 rgba(0,0,0,.25)"><div style="position:relative;width:292px;height:330px;overflow:hidden">
    <img src="${s.src}" alt="${E(s.alt)}" data-fb="${U(s.fb)}"${s.src.startsWith("http")?' crossorigin="anonymous"':""} style="width:292px;height:330px;display:block;object-fit:cover;object-position:${s.pos}">
    <div class="sk-credit" style="position:absolute;right:3px;bottom:2px;font-size:6.5px;line-height:1;color:#ffffff;opacity:.85;text-shadow:0 0 2px rgba(0,0,0,.9);white-space:nowrap">Pulp Fiction (1994), Miramax. Still via ${s.via}.</div></div>
    <div style="font-family:'Covered By Your Grace',cursive;font-size:33px;line-height:58px;text-align:center;color:#1b2f7a">${s.cap}</div></div>`;
  return up(`${img("lobby-paper.webp","","position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover")}
   <div style="position:relative;display:flex;flex-direction:column;align-items:center"><div style="font-family:'Yellowtail',cursive;font-size:66px;line-height:1.1;color:#b81c50">Caught at Slim's</div>
   <div style="display:grid;grid-template-columns:repeat(2,322px);gap:34px 30px;margin-top:20px">${STILLS.map(pol).join("")}</div></div>`,34);
}
/* the awards sheet: each award pinned with its sticker from the kit, and a film nod after each caption */
const awards=()=>{
  const seal=(f,x,y,r)=>img(f,"",`position:absolute;left:${x}px;top:${y}px;width:46px;height:46px;transform:rotate(${r}deg)`);
  const note=(x,y,t)=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:15px;line-height:18px;color:#3a302c;white-space:nowrap;font-style:italic">${t}</div>`;
  return up(full("awards.webp","Twist champions trophy wrap, four awards and six ticket stubs",794,1123)+
   seal("seal-burger.webp",332,354,-8)+seal("seal-briefcase.webp",690,354,7)+seal("seal-watch.webp",332,512,6)+seal("seal-door.webp",690,512,-7)+
   note(378,236,"Vincent and Mia took theirs home.")+note(268,585,"Read them out the way Ed Sullivan calls the twist.")+note(325,1056,"Every booth's a car, so park yours on the fridge."));
};
const hangers=()=>up(full("hangers.webp","Two door hangers. Vincent is in here. Take 15.",794,1123));
const contest=()=>up(full("contest.webp","Twist contest numbers 1 to 4",794,1123));

/* ---------- The Wolf's job sheet: only what's ticked and only what's cooking ---------- */
function jobs(ctx){
  const T=id=>has(ctx,id),K=k=>kept(ctx,k),rows1=[],rows2=[];
  const row=(a,b,list)=>list.push([a,b]);
  {const t=[T("place")&&"prop cards",T("game")&&"game cards",T("flags")&&"coasters"].filter(Boolean);
   if(t.length)row("Table",cap(t.join(", "))+"."+(T("flags")?" Flags in the food.":""),rows1)}
  if(T("briefcase"))row("Briefcase","Middle of the table, light on, lid shut.",rows1);
  row("Lights","Big light off. One pink or red lamp behind the TV.",rows1);
  {const t=[T("door")&&"Sign out front.",T("hangers")&&"Vincent on the toilet door."].filter(Boolean);if(t.length)row("Doors",t.join(" "),rows1)}
  {const s=[K("chicken")&&(ctx.veg?"halloumi":"chicken"),K("eggs")&&"eggs",K("fries")&&"fries"].filter(Boolean);
   const t=[s.length&&cap(join(s))+" out.",K("coke")&&"Vanilla Cokes poured."].filter(Boolean);row("Press play",t.length?t.join(" "):"Lights down. Phones away.",rows2)}
  row("Breakfast at Brett's",K("burger")?"Burgers. Jules gets the first bite.":"Jules gives the table a verdict.",rows2);
  {const s=[K("steak")&&(ctx.veg?"Cauli":"Steak"),K("shake")&&"shakes"].filter(Boolean);
   const t=[s.length?cap(join(s))+".":"",T("matchbooks")?"Shakes matchbook.":""].filter(Boolean);row("Slim's",t.length?t.join(" "):"Mia picks the first song.",rows2)}
  row("The awkward pause",T("matchbooks")?"Quiet matchbook.":"Let the silence sit.",rows2);
  row("Twist contest","Pause it."+(T("matchbooks")?" Music matchbook.":T("contest")?" Numbers on.":""),rows2);
  row("The gold watch",(T("watch")?"Butch stops the film.":"Take fifteen.")+(K("stack")?" Pancakes on.":""),rows2);
  row("The Wolf arrives",(T("matchbooks")?"Wolf matchbook. ":"")+"Table clear in two minutes.",rows2);
  {const t=[K("stack")&&"Pancakes out.",T("briefcase")&&(K("stack")?"Then the briefcase.":"Open the briefcase.")].filter(Boolean);row("Back at the coffee shop",t.length?t.join(" "):"Last of the coffee.",rows2)}
  const R=([a,b])=>`<div style="display:grid;grid-template-columns:26px 214px minmax(0,1fr);gap:12px;padding:9px 0 6px;border-bottom:1.5px solid #8a7248;font-size:17px;line-height:1.28"><span style="width:20px;height:20px;border:2.5px solid #151515;box-sizing:border-box"></span><b>${E(a)}</b><span>${E(b)}</span></div>`;
  return up(`${img("paper-sheet.webp","","position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover")}
   <div style="position:relative;font-family:'Special Elite',monospace;padding:18px 20px">
    <div style="display:flex;justify-content:space-between;font-size:18px"><span>W. Wolf</span><span style="margin-right:90px">Host's eyes only</span></div>
    <div role="heading" aria-level="1" style="margin:14px 0 0;font-family:'Alfa Slab One',serif;font-weight:400;font-size:54px;line-height:1">The job sheet</div>
    <div style="font-size:20px;margin-top:12px;line-height:1.35;width:520px">Bonnie's home at 9:30. Here's how tonight runs, so nobody has to raise their voice.</div>
    <div style="margin-top:18px;font-family:'Alfa Slab One',serif;font-size:23px">Before they arrive</div>${rows1.map(R).join("")}
    <div style="margin-top:18px;font-family:'Alfa Slab One',serif;font-size:23px">Once the film's on</div>${rows2.map(R).join("")}
    <div style="margin-top:20px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px;font-size:16.5px;line-height:1.45">
     <div><div style="font-family:'Alfa Slab One',serif;font-size:21px">Songs from the film</div>Misirlou, Dick Dale<br>Jungle Boogie, Kool &amp; The Gang<br>Let's Stay Together, Al Green<br>For the twist: You Never Can Tell, Chuck Berry</div>
     <div><div style="font-family:'Alfa Slab One',serif;font-size:21px">The real order</div>1. The watch &nbsp;2. The briefcase<br>3. The Wolf &nbsp;4. The coffee shop<br>5. The twist &nbsp;6. The chopper</div></div>
    <div style="font-family:'Covered By Your Grace',cursive;font-size:36px;color:#b3261e;transform:rotate(-3deg);margin-top:16px;text-align:right">Good coffee, please.</div></div>`,34);
}

/* ---------- the phone invite: drawn on a canvas over the lit tin sign, so Share sends one picture ---------- */
const INV={label:[126,113,828,77],footer:[104,1654,873,141],panel:[67,478,947,614],teal:[1417,1654],bulbs:[436,1149],bulbX:[87,143,200,257,314,370,427,484,541,598,654,711,768,825,881,938,995],bulbR:21};
function raised(x,t,cx,y,size,o){
  /* raised enamel lettering, lit from the top left: a dark extrusion, a light edge, then the face */
  x.save();x.font=`${size}px "Alfa Slab One"`;x.textAlign="center";x.textBaseline="alphabetic";
  let w=x.measureText(t).width;const max=o.max||9999;if(w>max){size=size*max/w;x.font=`${size}px "Alfa Slab One"`;w=max}
  const d=Math.max(3,Math.round(size*(o.depth||.07)));
  x.shadowColor="rgba(0,0,0,.45)";x.shadowBlur=size*.12;x.shadowOffsetX=size*.05;x.shadowOffsetY=size*.08;x.fillStyle=o.ext||"#151515";x.fillText(t,cx+d,y+d);x.shadowColor="transparent";
  for(let i=d;i>0;i--){x.fillStyle=o.ext||"#151515";x.fillText(t,cx+i,y+i)}
  if(o.stroke){x.lineJoin="round";x.lineWidth=o.stroke;x.strokeStyle="#151515";x.strokeText(t,cx,y)}
  const g=x.createLinearGradient(0,y-size*.8,0,y);(o.face||["#ffffff","#e9e8e3"]).forEach((c,i,a)=>g.addColorStop(i/(a.length-1),c));
  x.fillStyle=g;x.fillText(t,cx,y);
  x.globalAlpha=.55;x.fillStyle="#ffffff";x.fillText(t,cx-1,y-1);x.globalAlpha=1;x.fillStyle=g;x.fillText(t,cx,y);
  x.restore();return size;
}
function wrapLines(x,t,max){const w=t.split(/\s+/),out=[];let l="";for(const s of w){const n=l?l+" "+s:s;if(x.measureText(n).width>max&&l){out.push(l);l=s}else l=n}if(l)out.push(l);return out}
async function inviteDraw(cv,o){
  const x=cv.getContext("2d");cv.width=1080;cv.height=1920;
  const bg=await new Promise(ok=>{const im=new Image();im.crossOrigin="anonymous";im.onload=()=>ok(im);im.onerror=()=>ok(null);im.src=U("invite-bg.webp")});
  x.clearRect(0,0,1080,1920);if(bg)x.drawImage(bg,0,0,1080,1920);
  const c=CAST[(o.seat||0)%6];
  /* top label */
  {const [lx,ly,lw,lh]=INV.label;x.fillStyle="#151515";x.textAlign="center";x.textBaseline="middle";let s=40;x.font=`${s}px "Special Elite"`;
   const t=`${o.host||"Your host"} booked you a car booth at`;while(x.measureText(t).width>lw-60&&s>22){s--;x.font=`${s}px "Special Elite"`}x.fillText(t,lx+lw/2,ly+lh/2+4)}
  /* the panel: who you are tonight */
  {const [px,py,pw,ph]=INV.panel,cx=px+pw/2;x.textAlign="center";x.textBaseline="alphabetic";x.fillStyle="#ffffff";x.font=`44px "Special Elite"`;
   const lead=o.guest?`${o.guest}, you're coming as`:"You're coming as";let s=44;while(x.measureText(lead).width>pw-90&&s>26){s--;x.font=`${s}px "Special Elite"`}
   x.fillText(lead,cx,py+96);
   const one=!c.last;
   raised(x,(c.first).toUpperCase(),cx,py+(one?390:300),one?190:210,{max:pw-110,ext:"#e8336d",stroke:6,face:["#fff6c8","#ffd23a","#f0b81c"],depth:.06});
   if(!one)raised(x,c.last.toUpperCase(),cx,py+505,124,{max:pw-110,ext:"#e8336d",stroke:4,face:["#ffffff","#f1f0ea","#d9d7ce"],depth:.06});}
  /* date and time in raised white on the teal */
  {const [t0,t1]=INV.teal;raised(x,o.when||"Date and time to come",540,(t0+t1)/2+30,o.when?76:54,{max:900,ext:"#151515",face:["#ffffff","#eeeeea","#cfcfca"],depth:.08})}
  /* footer label */
  {const [fx,fy,fw,fh]=INV.footer;x.fillStyle="#151515";x.textAlign="center";x.textBaseline="middle";x.font=`600 40px "Josefin Sans"`;
   const lines=wrapLines(x,"Bring your best twist. Your secret job is waiting at the table.",fw-80);lines.forEach((l,i)=>x.fillText(l,fx+fw/2,fy+fh/2+6+(i-(lines.length-1)/2)*48))}
  /* bulbs lit for the saved picture */
  if(o.lit!==false)for(const y of INV.bulbs)for(const bx of INV.bulbX){const g=x.createRadialGradient(bx-6,y-7,2,bx,y,INV.bulbR*2.2);g.addColorStop(0,"rgba(255,255,255,.95)");g.addColorStop(.35,"rgba(255,232,140,.75)");g.addColorStop(1,"rgba(255,200,60,0)");x.fillStyle=g;x.beginPath();x.arc(bx,y,INV.bulbR*2.2,0,7);x.fill()}
}

const PIECES=[
  {id:"door",name:"Door sign",group:"Main props",thumb:"s-door.webp",low:"doorLow",pages:ctx=>[door(ctx)],lowPages:ctx=>[doorLow(ctx)]},
  {id:"briefcase",name:"Briefcase, outside and inside glow",group:"Main props",thumb:"s-briefcase.webp",pages:()=>[brief(),glow()],lowPages:()=>[briefLow()]},
  {id:"watch",name:"Gold watch",group:"Main props",thumb:"s-watch.webp",pages:()=>[watch()]},
  {id:"place",name:"Place cards",group:"Main props",thumb:"s-card-mia.webp",per:6,pages:place},
  {id:"matchbooks",name:"Matchbooks",group:"Main props",thumb:"s-matchbooks.webp",pages:()=>[matchbooks()]},
  {id:"fight",name:"Fight poster",group:"Main props",thumb:"s-fight.webp",pages:()=>[fight()]},
  {id:"game",name:"Game cards",group:"Extras",thumb:"s-game.webp",per:2,pages:game},
  {id:"flags",name:"Food flags, bottle wraps and coasters",group:"Extras",thumb:"s-flags.webp",pages:ctx=>[flags(ctx)]},
  {id:"stickers",name:"Stickers",group:"Extras",thumb:"s-stickers.webp",pages:()=>[stickers()]},
  {id:"lobby",name:"Lobby stills",group:"Extras",thumb:"s-lobby.webp",pages:()=>[lobby()]},
  {id:"awards",name:"Trophy, awards and stubs",group:"Extras",thumb:"s-awards.webp",pages:()=>[awards()]},
  {id:"hangers",name:"Toilet door hangers",group:"Extras",thumb:"s-hangers.webp",pages:()=>[hangers()]},
  {id:"contest",name:"Contest numbers",group:"Extras",thumb:"s-contest.webp",pages:()=>[contest()]},
  {id:"jobs",name:"The Wolf's job sheet",group:"Host",thumb:"s-jobs.webp",pages:ctx=>[jobs(ctx)]}];

/* a long name shrinks to its box, never under 40%: run on the page in the document, fonts loaded */
function fit(page){
  page.querySelectorAll(".sk-name,.sk-fitw").forEach(e=>{const b=+(e.dataset.fz0||(e.dataset.fz0=parseFloat(getComputedStyle(e).fontSize)||0));if(!b)return;e.style.fontSize=b+"px";
    for(let k=.97;k>=.4&&e.scrollWidth>e.clientWidth+1;k-=.03)e.style.fontSize=(b*k).toFixed(1)+"px"});
  page.querySelectorAll(".sk-flag").forEach(e=>{const b=17.5;e.style.fontSize=b+"px";for(let k=.96;k>=.6&&(e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1);k-=.04)e.style.fontSize=(b*k).toFixed(1)+"px"});
}

window.SIGKITS=window.SIGKITS||{};
window.SIGKITS[KEY]={
  key:KEY,base:A,url:U,
  fonts:"family=Yellowtail&family=Alfa+Slab+One&family=Special+Elite&family=Josefin+Sans:ital,wght@0,400;0,600;0,700;1,400&family=Anton&family=Covered+By+Your+Grace",
  fontNames:["Yellowtail","Alfa Slab One","Special Elite","Josefin Sans","Anton","Covered By Your Grace"],
  photo:U("whole-kit.webp"),photoAlt:"The whole Pulp Fiction kit laid out on a wooden table: open briefcase of gold coins, tin sign, fight poster, watch, place cards, matchbooks, coasters, stubs and stickers",
  inside:["Jack Rabbit Slim's door sign","The briefcase, with a glow card for inside the lid","Butch's gold watch","Place cards with a secret job each","Open when matchbooks","Fight night poster","Game cards, food flags, coasters and stickers","Lobby stills, trophy and door hangers","The Wolf's job sheet for the host","A phone invite for each guest"],
  groups:["Main props","Extras","Host"],quick:["place","game"],lowInk:true,
  pieces:PIECES,
  tips:[{when:"matchbooks",missing:"contest",text:"The music matchbook uses the contest numbers. Add them?"},
        {when:"place",missing:"watch",text:"Butch's secret job needs the gold watch. Add it?"}],
  cast:CAST.map(c=>c.full),
  invite:{draw:inviteDraw,w:1080,h:1920},
  fit};
})();
