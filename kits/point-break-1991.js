/* Point Break (1991) signature table kit: the case file on the Ex-Presidents. Flat paper only, built round real film stills.
   Loaded only when this film's kit is opened. It adds one entry to window.SIGKITS; app.js (openKit) draws the tick list,
   builds the ticked pages in the order shown and makes the PDF. Every page is a fixed A4 box in CSS pixels:
   794 x 1123 upright, 1123 x 794 on its side. The pages are pictures in assets/kits/point-break-1991/, made by
   scripts/kits/point-break/real/ (web.py packs them); a name ending in -k is the black only version, used by Low ink.
   Whatever can change is written here, live, letter by letter: guest names, dishes, the drink, the door time, the run sheet, the invite.
   Positions below are in the scripts' own units, 300 to the inch, so the two can be checked against each other. */
(function(){
"use strict";
const KEY="point-break-1991",A=(window.KIT_BASE||"")+"assets/kits/"+KEY+"/",V=(window.KIT_VER||{})[KEY]||"";
const U=f=>A+f+(V?"?v="+V:"");
const E=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
const PAGE="box-sizing:border-box;position:relative;overflow:hidden;background:#ffffff;";
const up=html=>({w:794,h:1123,html:`<div style="width:794px;height:1123px;${PAGE}">${html}</div>`});
const side=html=>({w:1123,h:794,html:`<div style="width:1123px;height:794px;${PAGE}">${html}</div>`});
const M=794/2480,K=.8;                              /* page units to CSS pixels, and to the PDF's own dots */
/* max-width is cleared: the page around the kit caps pictures at their box */
const pic=(f,alt,w,h)=>`<img src="${U(f+".webp")}" alt="${E(alt)}" style="max-width:none;max-height:none;position:absolute;left:0;top:0;width:${w}px;height:${h}px;display:block">`;
const at=(f,alt,x,y,w,h)=>`<img src="${U(f+".webp")}" alt="${E(alt)}" style="max-width:none;max-height:none;position:absolute;left:${(x*M).toFixed(2)}px;top:${(y*M).toFixed(2)}px;width:${(w*M).toFixed(2)}px;height:${(h*M).toFixed(2)}px;display:block">`;
const P=(f,alt)=>up(pic(f,alt,794,1123)),L=(f,alt)=>side(pic(f,alt,1123,794));
/* a box of live writing. fit() draws it once the fonts are in */
const BLANK="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7";
const live=(kind,data,x,y,w,h,alt)=>`<img class="sk-ink" src="${BLANK}" alt="${E(alt||"")}" data-ink="${E(JSON.stringify({kind,x,y,w,h,...data}))}" style="max-width:none;max-height:none;position:absolute;left:${(x*M).toFixed(2)}px;top:${(y*M).toFixed(2)}px;width:${(w*M).toFixed(2)}px;height:${(h*M).toFixed(2)}px;display:block">`;

/* ---------- the pens. Each letter sits a little differently and the ink is uneven, as in the approved pages ---------- */
const FONT={type:["Courier Prime",.782],pappas:["Reenie Beanie",.75],utah:["Waiting for the Sunrise",1.12],harp:["Nothing You Could Do",.937],felt:["Covered By Your Grace",.972],osw:["Oswald",1.193],lg:["League Gothic",.968],vt:["VT323",.8]};
const ff=(f,s,wt)=>`${wt||400} ${s}px "${FONT[f][0]}"`;
let MX=null;const meas=(f,s,t,wt)=>{MX=MX||document.createElement("canvas").getContext("2d");MX.font=ff(f,100,wt);return MX.measureText(t).width*s/100};
const HAND={AP:["pappas",88,[24,52,140]],JU:["utah",70,[34,34,42]],BH:["harp",55,[44,44,50]]};      /* Pappas blue biro, Utah thin black pen, Harp grey pencil */
function rng(a){const u=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296};for(let i=0;i<4;i++)u();
  return {u:(p,q)=>p+(q-p)*u(),n:s=>s*Math.sqrt(-2*Math.log(1-u()))*Math.cos(6.2832*u())}}
/* soft paper grain, 256 square and seamless, about 1 either side of 0 */
const NZ={};
function grain(s){s=Math.max(1,Math.round(s*10)/10);if(NZ[s])return NZ[s];const N=256,g=Math.max(2,Math.round(N/s)),r=rng(Math.round(s*977)),G=Float32Array.from({length:g*g},()=>r.n(1)),o=new Float32Array(N*N);let q=0;
  for(let y=0;y<N;y++){const v=y*g/N,j=v|0,b=v-j,B=b*b*(3-2*b),j1=(j+1)%g;for(let x=0;x<N;x++){const u=x*g/N,i=u|0,a=u-i,C=a*a*(3-2*a),i1=(i+1)%g,p=G[j*g+i]*(1-C)+G[j*g+i1]*C,w=G[j1*g+i]*(1-C)+G[j1*g+i1]*C,z=p*(1-B)+w*B;o[y*N+x]=z;q+=z*z}}
  q=Math.sqrt(q/(N*N))||1;for(let i=0;i<o.length;i++)o[i]/=q;return NZ[s]=o}
/* one pass of ink onto a canvas. box is in page units; draw() puts plain letters down, then the ink is spread, broken up and coloured */
function pass(out,k,ox,oy,box,o,draw){
  const x0=Math.max(0,Math.floor((box[0]-ox)*k)),y0=Math.max(0,Math.floor((box[1]-oy)*k)),x1=Math.min(out.canvas.width,Math.ceil((box[0]+box[2]-ox)*k)),y1=Math.min(out.canvas.height,Math.ceil((box[1]+box[3]-oy)*k)),W=x1-x0,H=y1-y0;if(W<2||H<2)return;
  const c=document.createElement("canvas");c.width=W;c.height=H;const x=c.getContext("2d",{willReadFrequently:true});x.setTransform(k,0,0,k,-(x0+ox*k),-(y0+oy*k));x.fillStyle=x.strokeStyle="#000";x.lineJoin=x.lineCap="round";x.textBaseline="alphabetic";draw(x);
  const I=x.getImageData(0,0,W,H),d=I.data,a=new Float32Array(W*H);for(let i=0,j=3;i<a.length;i++,j+=4)a[i]=d[j]/255;
  const col=o.col.map((v,i)=>Math.round(v*(o.paper?o.paper[i]/255:1))),gain=o.gain||1,bias=o.bias||0,op=o.op==null?.94:o.op,T=(o.nz||[]).map(([s,m])=>[grain(s*k),m]),S=(o.add||[]).map(([s,m])=>[grain(s*k),m]),base=o.base||1;
  for(let y=0;y<H;y++)for(let q=0;q<W;q++){const i=y*W+q;let v=a[i];
    if(q&&y&&q<W-1&&y<H-1)v=(v*4+(a[i-1]+a[i+1]+a[i-W]+a[i+W])*2+a[i-W-1]+a[i-W+1]+a[i+W-1]+a[i+W+1])/16;
    if(!v){d[i*4+3]=0;continue}
    const n=((y+y0)&255)*256+((q+x0)&255);for(const t of S)v+=t[0][n]*t[1];v=v*gain-bias;v=v<0?0:v>1?1:v;
    let m=base;for(const t of T)m+=t[0][n]*t[1];m=m<.3?.3:m>1?1:m;
    d[i*4]=col[0];d[i*4+1]=col[1];d[i*4+2]=col[2];d[i*4+3]=v*m*op*255}
  x.setTransform(1,0,0,1,0,0);x.putImageData(I,0,0);out.drawImage(c,x0,y0)}
const DEG=Math.PI/180;
/* one letter, turned and scaled about the middle of its own space */
function glyph(x,c,px,base,s,turn,sc,stroke){x.save();x.translate(px+s*.3,base-s*.25);x.rotate(turn*DEG);x.scale(sc,sc);x.translate(-s*.3,s*.25);x.fillText(c,0,0);if(stroke)x.strokeText(c,0,0);x.restore()}
/* ballpoint and pencil: y is the line the writing sits on */
function pen(g,f,lines,px,y,s,o){const {out,k,ox,oy}=g,r=rng(o.seed),asc=FONT[f][1],lead=o.lead||s*.86,w=Math.max(...lines.map(t=>meas(f,s,t)))*1.12+s,top=y-(20+s*.2+asc*s),h=(lines.length-1)*lead+s*2.2;
  pass(out,k,ox,oy,[px-s*.6,top-w*.04,w+s,h+w*.08],{col:o.col,paper:o.paper,op:o.op||.94,gain:1.5,bias:.12,base:1.0,nz:[[5,.13],[2.5,.07]]},x=>{
    x.font=ff(f,s);x.translate(px-40,top);x.rotate(-(o.rot||0)*DEG);if(o.heavy)x.lineWidth=o.heavy;let yy=20+s*.2+asc*s;
    for(const t of lines){let xx=40,yw=0;for(const c of t){const a=x.measureText(c).width;yw=yw*.7+r.n(s*.018);x.globalAlpha=r.u(.85,1);glyph(x,c,xx,yy+yw,s,r.n(2.4),r.u(.94,1.08),o.heavy);xx+=a*r.u(.95,1.06)}yy+=lead}})}
function write(g,who,t,px,y,o){const [f,b,col]=HAND[who];let s=Math.floor(b*(o.k||1));while(o.wmax&&s>20&&meas(f,s,t)*1.04>o.wmax)s--;pen(g,f,[t],px,y,s,Object.assign({col},o))}
/* black felt pen: x,y as place.py has it */
const feltSize=(t,s,wmax)=>{while(meas("felt",s,t)*1.04>wmax&&s>30)s-=2;return s};
function felt(g,t,px,py,s,o){const {out,k,ox,oy}=g,r=rng(o.seed),w=meas("felt",s,t)*1.1+s;
  pass(out,k,ox,oy,[px-s*.4,py-s*.7-w*.05,w+s*.4,s*2.2+w*.1],{col:[26,25,30],paper:o.paper,op:.94,gain:1.5,bias:.16,base:1.0,nz:[[9,.05],[2.5,.06]]},x=>{
    x.font=ff("felt",s);x.lineWidth=Math.max(2,Math.floor(s/34));x.translate(px-40,py-s*.55);x.rotate((o.rot||0)*DEG);let xx=40;const base=s*(.25+FONT.felt[1]);
    for(const c of t){const a=x.measureText(c).width;glyph(x,c,xx,base+r.n(s*.02),s,r.n(2.2),r.u(.95,1.06),true);xx+=a*r.u(.98,1.05)}})}
/* a tired electric typewriter. x is an open pass, y the top of the line as the scripts count it */
function keys(x,t,px,y,s,r,heavy){x.font=ff("type",s);const cw=s*.5996,b=y+s*.982;for(const c of t){if(c!==" "){x.globalAlpha=r.u(.76,1);x.save();x.translate(px+cw*.5+r.n(.7),b-s*.25+r.n(1.1));x.rotate(r.n(.5)*DEG);x.fillText(c,-cw*.5,s*.25);if(heavy){x.lineWidth=heavy;x.strokeText(c,-cw*.5,s*.25)}x.restore()}px+=cw}x.globalAlpha=1}
const TYPED={gain:1.62,bias:.2,base:1,nz:[[2.6,.13]]};
function typed(g,rows,o){pass(g.out,g.k,g.ox,g.oy,o.box,Object.assign({col:[34,32,40],op:.95,paper:o.paper},TYPED),x=>{const r=rng(o.seed);x.lineWidth=.8;for(const [t,px,y,s] of rows)keys(x,t,px,y,s,r)})}

/* ---------- who and what ---------- */
const CAST=["Johnny Utah","Bodhi","Angelo Pappas","Tyler","An Ex-President","Ben Harp"];
/* a dish on tonight's menu, picked by what it is, so a vegetarian swap or an unticked box follows it everywhere */
const DISH={shrimp:/shrimp|prawn/i,tacos:/taco/i,subs:/\bsubs?\b/i,snapper:/snapper/i,split:/split/i,drink:/margarita|cooler/i};
const dish=(ctx,k)=>(ctx.dishes||[]).find(d=>DISH[k].test(d.raw))||null;
/* the snapper has no vegetarian twin on this menu, so it drops out on a vegetarian night */
const kept=(ctx,k)=>{const d=dish(ctx,k);return !!(d&&d.kept&&!(ctx.veg&&k==="snapper"&&/snapper/i.test(d.name))&&!(ctx.dry&&k==="drink"&&/tequila|margarita/i.test(d.name)))};
const has=(ctx,id)=>ctx.ticked.includes(id);
const guests=ctx=>Math.max(1,ctx.names.length||ctx.count);
const join=a=>a.length<2?a.join(""):a.slice(0,-1).join(", ")+" and "+a[a.length-1];
const cap=s=>s?s[0].toUpperCase()+s.slice(1):s;
const per=(ctx,n,f)=>Array.from({length:Math.ceil(guests(ctx)/n)},f);

/* ---------- pages ---------- */
const door=(ctx,k)=>up(pic("flyer"+k,"Photocopied surf comp flyer. Point Break. Surf's up. Fear stays outside.",794,1123)+live("doors",{t:ctx.time,bw:!!k},1290,2430,1130,360,ctx.time?"Doors "+ctx.time:"Doors"));
const CARD_Y=70,CW=1180,CH=1090;
function place(ctx,k){
  const list=ctx.names.length?ctx.names.slice():Array.from({length:ctx.count},()=>""),out=[];
  if(ctx.names.length)try{document.fonts.load('32px "Covered By Your Grace"',ctx.names.join(""))}catch(e){}
  for(let i=0;i<Math.max(1,list.length);i+=6){let h=pic("place"+k,"Six file cards to cut and fold, a photo on the front and a secret job on the back",794,1123);
    for(let j=0;j<6;j++){const n=list[i+j],x=60+j%2*CW,y=CARD_Y+(j>>1)*CH;
      if(n)h+=live("name",{t:n,seat:j,bw:!!k},x+596,y+545+110,578,260,n);
      /* a seat nobody is in stays white */
      if(n===undefined){const l=j%2?x+3:55,r=j%2?x+CW+7:2425,t=j>1&&list[i+j-2]!==undefined?y+4:y-4;h+=`<div style="position:absolute;background:#ffffff;left:${(l*M).toFixed(2)}px;top:${(t*M).toFixed(2)}px;width:${((r-l)*M).toFixed(2)}px;height:${((y+CH+6-t)*M).toFixed(2)}px"></div>`}}
    out.push(up(h))}
  return out}
/* order dockets: one for each dish being cooked, in the order the kitchen gets them. A spare one gets a joke */
const PADS=[
  {k:"shrimp",pad:0,paper:[222,234,214],tb:"beach",g:"6",sv:"Tyler",f:"pappas",s:128,col:[26,52,138],q:"1",dish:"Beach bonfire shrimp",note:["to share","send napkins","lots"]},
  {k:"tacos",pad:1,paper:[243,226,150],tb:"van",g:"4",sv:"Tyler",f:"pappas",s:128,col:[26,52,138],q:"4",dish:"Bodhi's surf shack fish tacos",note:["extra lime","says he will","fix me up later"]},
  {k:"subs",pad:2,paper:[222,234,214],tb:"to go",g:"2",sv:"Sal",f:"harp",s:80,col:[34,34,42],q:"2",dish:"Utah's meatball subs",note:["TWO of them","big guy in the car","keeps yelling"],tot:"19.91"},
  {k:"snapper",pad:6,paper:[242,238,228],tb:"beach",g:"6",sv:"Tyler",f:"pappas",s:124,col:[26,52,138],q:"1",dish:"Bonfire whole snapper",note:["whole crew","one fish"]},
  {k:"split",pad:3,paper:[240,196,196],tb:"4",g:"4",sv:"Dot",f:"utah",s:96,col:[34,34,42],q:"1",dish:"Reagan banana split",note:["4 spoons","all in nice suits","would not take","the masks off"]},
  {k:"drink",pad:4,paper:[242,238,228],tb:"bar",g:"6",sv:"Tyler",f:"pappas",s:124,col:[26,52,138],q:"6",dish:"Ex-Presidents tequila and lime margaritas",note:["salt on all","last round. ha"]},
  {k:"",pad:5,paper:[243,226,150],tb:"Harp",g:"1",sv:"Sal",f:"harp",s:80,col:[34,34,42],q:"0",dish:"Nothing for Agent Harp",note:["he is working","so should you be"],tot:"0.00"}];
function dockets(ctx,k){
  const all=!(ctx.dishes||[]).length,on=PADS.map((p,i)=>({i,p,t:p.k?(all?(p.k==="snapper"?"":p.dish):kept(ctx,p.k)?dish(ctx,p.k).name:""):p.dish})).filter(x=>x.t).slice(0,6);
  return up(on.map(({i,p,t},n)=>{const x=[88,870,1652][n%3],y=n<3?190:1800;return at("docket-"+p.pad+k,"Order docket",x,y,742,1380)+live("docket",{i,t,bw:!!k},x-20,y,790,1380,t)}).join("")+
    live("print",{t:"Cut them out. Push a skewer through both crosses, spike it in the food, keep the paper up off the plate."},100,(on.length>3?1800:190)+1380+30,2280,60))}
const nameOf=(ctx,k)=>k==="split"?"Banana split":k==="shrimp"&&!/shrimp|prawn/i.test(dish(ctx,k).name)?"Skewers":cap(k);
function game(ctx){
  const on=["subs","tacos","shrimp","snapper"].filter(k=>kept(ctx,k)),a=on[0]?nameOf(ctx,on[0]):"Dinner",b=kept(ctx,"split")?"Banana split":on[1]?nameOf(ctx,on[1]):"Company";
  return per(ctx,2,()=>side(pic("report","Undercover report game card. Name the suspects, put six scenes in order, spot nine moments, score the food",1123,794)+[0,1].map(i=>live("rate",{a,b,i},[62,1786][i]+110,50+1980,1480,160,a+". "+b)).join("")))}
const wraps=(ctx,k)=>{const d=kept(ctx,"drink")?dish(ctx,"drink").name:(ctx.dishes||[]).length?"":"Ex-Presidents tequila and lime margaritas";
  return side(pic("wraps"+k,"Three evidence label bottle wraps",1123,794)+(d?live("drink",{t:d,bw:!!k},1050,240,1420,300,d):""))};
const drinks=(ctx,k)=>[...per(ctx,6,()=>P("mats"+k,"Six beer mats to cut out")),wraps(ctx,k)];
const sky=(ctx,k)=>[...per(ctx,2,()=>L("waiver"+k,"Two skydive waivers. Sign the middle, put it on the floor and land on it")),...per(ctx,1,()=>P("chute"+k,"A working paper parachute printed as an air chart, and Bodhi to hang from it"))];
const env=(ctx,k)=>[L("env-1"+k,"Evidence envelopes A and B to cut and fold"),L("env-2"+k,"Evidence envelopes C and D to cut and fold"),P("photos"+k,"Four photos to fold, with a job on the back of each")];

/* ---------- the host's run sheet: only what is ticked and only what is cooking ---------- */
function sheetWords(ctx){
  const T=id=>has(ctx,id),C=k=>kept(ctx,k)||!(ctx.dishes||[]).length&&k!=="snapper",o={};
  o.early=["Cut everything out. It takes a while. Put something on.",T("skydive")&&"Make up the parachutes, one each. Punch, tape, tie, knot.",T("skydive")&&"Drop one. Better to find out now.",T("env")&&"Photos into envelopes A to D. Tape them shut.",T("drinks")&&"Beer mats glued to a cereal box."].filter(Boolean);
  o.get=["scissors",T("skydive")&&"hole punch",(T("env")||T("drinks"))&&"glue",(T("env")||T("drinks")||T("skydive")||T("door")||T("folder"))&&"sticky tape",T("skydive")&&"cotton",T("toilet")&&"string",T("dockets")&&"skewers",T("skydive")&&"wrapped lollies",T("drinks")&&"a cereal box",(T("game")||T("skydive")||T("folder"))&&"pens",(T("env")||T("dares"))&&"a timer"].filter(Boolean);
  const seat=[T("place")&&"name card",T("drinks")&&"beer mat",T("game")&&"game card",T("game")&&"pen"].filter(Boolean);
  o.set=[T("door")&&"Surf flyer on the front door.",T("toilet")&&"Window card on the toilet door, green side out.",seat.length&&cap(join(seat))+" at every seat.",
    [T("dockets")&&"Dockets in the food.",T("drinks")&&"Labels on the bottles."].filter(Boolean).join(" "),
    [T("folder")?(T("stills")?"Folder on the table, stills inside.":"Folder on the table."):T("stills")&&"Camera stills on the table.",T("dares")&&"Dares in a pile, face down."].filter(Boolean).join(" "),
    T("skydive")&&"Clear some floor for the parachutes. Waivers handy.",T("folder")&&"Everyone signs the folder on the way in."].filter(Boolean);
  const first=[C("shrimp")&&(dish(ctx,"shrimp")?nameOf(ctx,"shrimp").toLowerCase():"shrimp"),C("tacos")&&"tacos",C("snapper")&&"snapper"].filter(Boolean),d=dish(ctx,"drink"),
    surf=[first.length&&cap(join(first))+" out.",C("drink")&&(!d||/margarita/i.test(d.name)?"Margaritas poured.":"Coolers poured.")].filter(Boolean).join(" "),
    end=[C("split")&&"Banana split out.",T("game")&&"Game cards in."].filter(Boolean).join(" ");
  o.cues=[T("env")&&["The masks are on","A","Swap seats. Last one down washes up."],surf&&["Johnny learns to surf","",surf],(T("env")||C("subs"))&&["Pappas wants lunch",T("env")?"B":"",C("subs")?"Subs out, two at a time.":"Second helpings.",C("subs")],
    T("env")&&["Johnny shoots the sky","C","Everyone yells. Warn the neighbours."],T("skydive")&&["The crew goes skydiving","","Pause it. Sign waivers. Three jumps each."],T("env")&&["Johnny, no parachute","D","Arms out. First to drop pours."],end&&["The big storm","",end]].filter(Boolean);
  o.quiet=T("dares")&&"Any quiet bit: somebody pulls a dare and starts the timer.";o.env=T("env");o.game=T("game");return o}
const RUN_TOP=600;
const runs=(ctx,k)=>{const o=sheetWords(ctx);return up(pic("runs"+k,"The host's run sheet, with a photo of Pappas, Utah and Harp",794,1123)+live("runs",{o,bw:!!k},0,RUN_TOP,2480,3508-RUN_TOP,[...o.early,"Get "+o.get.join(", ")+".",...o.set,...o.cues.map(c=>[c[0],c[1]&&"envelope "+c[1],c[2]].filter(Boolean).join(": ")),o.quiet].filter(Boolean).join(" ")))};

/* ---------- drawing the live boxes ---------- */
const PAPER={card:[242,231,202],sheet:[244,237,217],label:[245,242,236],flyer:[250,182,112],invite:[242,234,214]};
const DRAW={
  name(g,d){const x=60+d.seat%2*CW,y=CARD_Y+(d.seat>>1)*CH+545,s=feltSize(d.t,150,480);felt(g,d.t,x+655,y+172,s,{seed:501+d.seat*7+d.t.length,rot:[-2,1,-1.5,-3,1.5,-2][d.seat],paper:d.bw?null:PAPER.card})},
  /* the door time is on the master, so it went through the copier with the rest */
  doors(g,d){const t="Doors"+(d.t?" "+d.t:""),r=rng(31);let s=d.t&&d.t.length<5?250:d.t?190:210;while(meas("felt",s,t)*1.03>1000)s-=4;const w=meas("felt",s,t)*1.02,line=d.t?0:430;
    pass(g.out,g.k,g.ox,g.oy,[d.x,d.y,d.w,d.h],{col:[34,31,33],op:d.bw?1:.9,paper:d.bw?null:PAPER.flyer,gain:5,bias:1.8,add:[[2.6,.085],[6,.05]],base:1},x=>{
      x.font=ff("felt",s);x.lineWidth=Math.floor(s/30);x.translate(1798,2600);x.rotate(-2.4*DEG);let xx=-(w+line)/2;for(const c of t){const a=x.measureText(c).width;glyph(x,c,xx,s*.33,s,r.n(2),r.u(.95,1.06),true);xx+=a*r.u(.98,1.05)}
      if(line){x.lineWidth=7;x.beginPath();x.moveTo(xx+30,s*.36);x.lineTo(xx+line,s*.35);x.stroke()}})},
  docket(g,d){const p=PADS[d.i],x=d.x+20,y=d.y,sd=d.i*100+3,ln=(t,f,s)=>{const o=[];let l="";for(const w of t.split(/\s+/)){const n=l?l+" "+w:w;if(l&&meas(f,s,n)>452){o.push(l);l=w}else l=n}o.push(l);return o};
    let s=p.s,ls=ln(d.t,p.f,s);while((ls.length>5||ls.some(l=>meas(p.f,s,l)>540))&&s>40){s-=3;ls=ln(d.t,p.f,s)}
    const o=(rot,seed,op,e)=>Object.assign({rot,seed:sd+seed,op,col:d.bw?[34,34,38]:p.col,paper:d.bw?null:p.paper},e),sm=Math.floor(p.s*.6),ns=Math.floor(p.s*.74),n=ls.length;
    pen(g,p.f,[p.tb],x+222,y+250,sm,o(1.5,1,.93));pen(g,p.f,[p.g],x+446,y+250,sm,o(0,2,.93));pen(g,p.f,[p.sv],x+552,y+250,sm,o(2,3,.93));
    pen(g,p.f,[p.q],x+62,y+346,p.s,o(1,4,.96));pen(g,p.f,ls,x+130,y+346,s,o(.9,5,.97,{lead:86,heavy:1.1}));pen(g,p.f,p.note,x+152,y+346+86*n+(n<4?40:4),ns,o(1.6,6,.84,{lead:80}));
    if(p.tot)pen(g,p.f,[p.tot],x+560,y+265+860-16,ns,o(1,7,.93))},
  print(g,d){pass(g.out,g.k,g.ox,g.oy,[d.x,d.y,d.w,d.h],{col:[70,70,70],op:1},x=>{x.font=ff("type",34);x.textAlign="center";x.fillText(d.t,1240,d.y+40)})},
  /* the two dishes to score: typed on the form before it was copied, so it sits as crooked as the copy does */
  rate(g,d){const [bx,rot,dx]=[[62,.42,-4.144],[1786,-.35,-1.733]][d.i];pass(g.out,g.k,g.ox,g.oy,[d.x,d.y,d.w,d.h],{col:[18,18,18],op:1,gain:3.4,bias:.75,add:[[2.4,.055],[6,.035]],base:1},x=>{
    x.translate(bx+830+dx,50+1190);x.rotate(-rot*DEG);x.scale(.992,.992);x.translate(-830,-1190);const r=rng(140+d.i);keys(x,d.a,152,2032,40,r,2.2);keys(x,d.b,874,2032,40,r,2.2)})},
  drink(g,d){const lw=1370;let s=118,ls=[d.t];while(meas("felt",s,d.t)*1.06>lw-150&&s>84)s-=2;
    if(meas("felt",s,d.t)*1.06>lw-150){s=100;const cut=()=>{const o=[];let l="";for(const w of d.t.split(/\s+/)){const n=l?l+" "+w:w;if(l&&meas("felt",s,n)*1.06>lw-330){o.push(l);l=w}else l=n}o.push(l);return o};ls=cut();while(ls.length>2&&s>50){s-=4;ls=cut()}}
    ls.forEach((l,i)=>felt(g,l,100+968+16,106+(ls.length===1?272:204+i*90),s,{seed:8010+i,rot:-.6,paper:d.bw?null:PAPER.label}))},
  runs(g,d){const o=d.o,LX=190,R=2290,Z=44,pr=[],ty=[],mk=[],pn=[],paper=d.bw?null:PAPER.sheet;let y=636,num=0;
    const box=(x,Y,w,h,f)=>pr.push(["r",x,Y,w,h,f]),osw=(t,x,Y,s,w)=>pr.push(["t",t,x,Y+s*1.193,s,w]);
    const head=(t,Y,note)=>{num++;pr.push(["n",String(num),LX,Y]);pr.push(["t",t,LX+86,Y+31+52*.452,52,600]);box(LX,Y+72,R-LX,6,1);if(note)ty.push([note,R-meas("type",38,note),Y+14,38])};
    const ticks=(rows,Y)=>{rows.forEach((t,i)=>{box(LX+6,Y+i*70+8,37,37,0);ty.push([t,LX+76,Y+i*70,Z])});return Y+rows.length*70};
    head("DO THIS EARLY",y,"The day before, if you can.");const drop=o.early.findIndex(t=>/^Drop one/.test(t));if(drop>=0)pn.push(["JU","mine was fine. mostly",LX+990,y+98+drop*70+50,{k:.98,rot:.3,seed:661}]);
    y=ticks(o.early,y+98)+8;osw("GET",LX+4,y+2,38,600);
    {const out=[];let l="";o.get.forEach((w,i)=>{const t=(i?w:cap(w))+(i===o.get.length-1?".":","),n=l?l+" "+t:t;if(l&&n.length>66){out.push(l);l=t}else l=n});out.push(l);out.forEach((t,i)=>ty.push([t,LX+106,y+i*56,Z]));y+=54+out.length*56}
    if(o.set.length){head("BEFORE THEY KNOCK",y);const w=o.set.findIndex(t=>LX+76+meas("type",Z,t)<R-640);if(w>=0)pn.push(["BH","Who approved this.",R-620,y+98+w*70+70,{k:1.3,rot:1,seed:663}]);y=ticks(o.set,y+98)+44}
    if(o.cues.length||o.quiet){head("ONCE THE FILM'S ON",y,o.env?"A letter means open that envelope.":"");const y0=y+77;
      o.cues.forEach(([a,b,c,sub],i)=>{const q=y0+i*92;let z=Z;while(meas("type",z,c)>1130)z--;ty.push([a,LX+6,q+24,Z],[c,LX+960,q+24+(Z-z)*.7,z]);box(LX,q+92,R-LX,3,1);if(b){box(LX+740,q+9,141,77,0);mk.push([b,LX+786,q+21,84,{seed:640+i,rot:{A:2,B:-2,C:1,D:-1}[b]}])}
        if(sub)pn.push(["AP","TWO. EACH.",LX+1640,q+76,{rot:1,seed:662}])});
      y=y0+o.cues.length*92+26;if(o.quiet){ty.push([o.quiet,LX+6,y,Z]);y+=112}else y+=40}
    if(o.game){head("GAME CARD ANSWERS",y);y+=98;osw("THE SUSPECTS, LEFT TO RIGHT",LX+4,y,36,600);osw("WHAT HAPPENED FIRST, DOWN THE PAGE",LX+960,y,36,600);
      ["Nixon","Carter","Reagan","Johnson"].forEach((t,i)=>ty.push([`${i+1}. ${t}`,LX+6,y+64+i*66,Z]));
      [["4","Pappas puts in a lunch order"],["6","Johnny jumps with no parachute"],["1","Johnny meets Pappas at the pool"],["3","The raid on the wrong house"],["5","The whole crew goes skydiving"],["2","Tyler drags Johnny out of the surf"]].forEach(([a,b],i)=>ty.push([a,LX+966,y+64+i*66,Z,1.6],[b,LX+1040,y+64+i*66,Z]));
      ty.push(["Most right picks",LX+6,y+350,Z],["the next film.",LX+6,y+406,Z])}
    const all=[0,RUN_TOP,2480,3508-RUN_TOP];
    pass(g.out,g.k,g.ox,g.oy,all,{col:d.bw?[30,30,30]:[36,34,40],op:d.bw?1:.92,paper,gain:1.25,bias:.08,base:.95,nz:[[3,.09],[170,.05]]},x=>{for(const p of pr){
      if(p[0]==="r"){if(p[5])x.fillRect(p[1],p[2],p[3],p[4]);else{x.lineWidth=4;x.lineJoin="miter";x.strokeRect(p[1]+2,p[2]+2,p[3]-4,p[4]-4)}}
      else if(p[0]==="t"){x.font=ff("osw",p[4],p[5]);x.fillText(p[1],p[2],p[3])}
      else{x.fillRect(p[2],p[3],62,62);x.globalCompositeOperation="destination-out";x.font=ff("osw",46,700);x.textAlign="center";x.fillText(p[1],p[2]+31,p[3]+30+46*.452);x.textAlign="left";x.globalCompositeOperation="source-over"}}});
    pass(g.out,g.k,g.ox,g.oy,all,Object.assign({col:d.bw?[20,20,20]:[34,32,40],op:d.bw?1:.95,paper},TYPED),x=>{const r=rng(610);for(const [t,px,Y,s,h] of ty)keys(x,t,px,Y,s,r,h||.5)});
    for(const [t,px,Y,s,q] of mk)felt(g,t,px,Y,s,Object.assign({paper},q));
    for(const [w,t,px,Y,q] of pn)write(g,w,t,px,Y,Object.assign({paper},q,d.bw?{col:[60,60,60]}:{}))}};
/* runs on the page in the document, fonts loaded */
function fit(page){page.querySelectorAll("img.sk-ink").forEach(im=>{const d=JSON.parse(im.dataset.ink),c=document.createElement("canvas");c.width=Math.round(d.w*K);c.height=Math.round(d.h*K);DRAW[d.kind]({out:c.getContext("2d"),k:K,ox:d.x,oy:d.y},d);im.src=c.toDataURL("image/png");c.width=c.height=1})}

/* ---------- the phone invite: each guest's own character off the tape, date and time stamped on it ---------- */
const TAPE=[["CAM 1","AP","bring a towel"],["CAM 3","AP","he always turns up"],["CAM 2","BH","why is there one of me"],["CAM 1","AP","be nice to this one"],["CAM 4","AP","SEE. bow tie"],["CAM 2","AP","act busy"]];
const BG={},bgImg=k=>BG[k]||(BG[k]=new Promise(ok=>{const i=new Image();i.crossOrigin="anonymous";i.onload=()=>ok(i);i.onerror=()=>{delete BG[k];ok(null)};i.src=U(`invite-${k}.webp`)}));
/* "Saturday, 7pm" becomes what a recorder would stamp: SAT 9 JAN, then 7.00PM. Anything else typed in is stamped as it is */
function stampOf(when){when=String(when||"").trim();if(!when)return ["DATE TO COME",""];let [a,...b]=when.split(/\s*,\s*/);b=b.join(" ");if(!b){const m=/^(.*?)\s*\b(?:at\s+)?(\d{1,2}(?:[:.]\d{2})?\s*[ap]m)$/i.exec(a);if(m){a=m[1];b=m[2]}}
  const D=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
  try{if(typeof week!=="undefined"&&week&&week.date&&/^Point Break/.test(week.id)){const x=new Date(week.date+"T12:00:00");if(!isNaN(x)&&D[x.getDay()].toLowerCase()===a.toLowerCase())a=`${D[x.getDay()].slice(0,3)} ${x.getDate()} ${["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][x.getMonth()]}`}}catch(e){}
  const t=/^(\d{1,2})(?:[:.](\d{2}))?\s*([ap]m)$/i.exec(b);if(t)b=`${+t[1]}.${t[2]||"00"}${t[3]}`;return [a.toUpperCase(),b.toUpperCase()]}
let TURN=0;
async function inviteDraw(cv,o){
  const turn=++TURN,k=(o.seat||0)%6,bg=await bgImg(k);if(turn!==TURN)return;
  const c=document.createElement("canvas");c.width=1080;c.height=1920;const x=c.getContext("2d"),g={out:x,k:1,ox:0,oy:0},paper=PAPER.invite;x.fillStyle="#10151a";x.fillRect(0,0,1080,1920);if(bg)x.drawImage(bg,0,0,1080,1920);
  else{x.fillStyle="#f2ead6";x.fillRect(70,1258,940,610)}
  const osd=(t,px,y,s,right)=>{if(!t)return;while(meas("vt",s,t)>952)s-=2;const w=meas("vt",s,t),l=right?px-w:px;for(const [q,col,op] of [[5,[0,0,0],.9],[0,[242,244,238],1]])pass(x,1,0,0,[l-10,y-s,w+30,s*1.3],{col,op},p=>{p.font=ff("vt",s);p.fillText(t,l+q,y+q)})};
  const [day,time]=stampOf(o.when),[cam,who,note]=TAPE[k];osd(cam,64,150,92);osd("REC",1016,150,92,true);osd(day,64,time?1062:1190,150);osd(time,64,1190,150);
  const fits=(t,s)=>{while(meas("type",s,t)>800&&s>18)s--;return s},aka=CAST[k].toUpperCase(),host=o.host?`Dinner and Point Break at ${o.host}'s.`:"Dinner and Point Break.",z=fits(aka,72),h=fits(host,44);
  typed(g,[["SPOTTED",116,1316,44],["Also known as",116,1604,44],[aka,116,1656,z],[host,116,1780,h]],{box:[60,1240,980,640],seed:820+k,paper});
  const name=o.guest||"You";felt(g,name,118,1418,feltSize(name,200,840),{seed:830+k,rot:-1.5,paper});
  write(g,who,note,450,1378,{k:.92,rot:1,seed:870+k,wmax:540,paper});
  if(turn!==TURN)return;const q=cv.getContext("2d");q.setTransform(1,0,0,1,0,0);q.drawImage(c,0,0)}

const G=["On the door","On the table","Something to do","Host"];
const piece=(id,name,g,pages)=>({id,name,group:G[g],thumb:`s-${id}.webp`,pages:c=>pages(c,""),lowPages:c=>pages(c,"-k")});
const PIECES=[
  piece("door","Surf flyer for the front door",0,(c,k)=>[door(c,k)]),
  piece("toilet","Toilet door sign, two sided",0,(c,k)=>[P("window"+k,"Teller's window card to fold over a string. One side says next window please, the other says now serving you")]),
  piece("folder","Case file cover and sign out sheet",1,(c,k)=>[P("folder"+k,"Case file folder cover on the Ex-Presidents, with a sheet for guests to sign")]),
  piece("stills","Camera stills",1,(c,k)=>[P("stills"+k,"Four bank camera stills of the Ex-Presidents, taped to card and marked up by two agents")]),
  piece("place","Place cards with a secret job",1,place),
  piece("dockets","Order dockets for the food",1,(c,k)=>[dockets(c,k)]),
  piece("drinks","Beer mats and bottle wraps",1,drinks),
  piece("env","Evidence envelopes and what's in them",2,env),
  piece("game","Undercover report game cards",2,game),
  piece("dares","Ninety second dares",2,(c,k)=>[P("slips"+k,"Eight bank withdrawal slips, each with a ninety second dare")]),
  piece("skydive","Skydive waivers and parachutes",2,sky),
  piece("jobs","The host's run sheet",3,(c,k)=>[runs(c,k)])];

window.SIGKITS=window.SIGKITS||{};
window.SIGKITS[KEY]={
  key:KEY,base:A,url:U,
  fonts:"family=Courier+Prime:wght@400;700&family=Reenie+Beanie&family=Waiting+for+the+Sunrise&family=Nothing+You+Could+Do&family=Covered+By+Your+Grace&family=Oswald:wght@500;600;700&family=VT323",
  fontNames:["Courier Prime","Reenie Beanie","Waiting for the Sunrise","Nothing You Could Do","Covered By Your Grace","Oswald","VT323"],
  photo:U("whole-kit.webp"),photoAlt:"The Point Break case file spread out: folder cover, bank camera stills, surf flyer, place cards, order dockets, evidence envelopes, beer mats and the run sheet",
  inside:["A surf flyer for the front door","A two sided sign for the toilet door","The case file cover, which guests sign on the way in","Bank camera stills with notes from the agents","A place card and a secret job for each guest","Order dockets to spike in the food","Beer mats and evidence label bottle wraps","Four evidence envelopes to open when it happens","Undercover report game cards","Eight ninety second dares","A skydive waiver and a paper parachute each","The host's run sheet, with the answers","A phone invite for each guest"],
  groups:G,quick:["place","game"],lowInk:true,pieces:PIECES,
  tips:[{when:"game",missing:"jobs",text:"The answers are on the run sheet. Add it?"},{when:"game",missing:"dares",text:"Three in a row hands out a dare. Add the dares?"},{when:"env",missing:"jobs",text:"The run sheet says when to open each envelope. Add it?"},{when:"folder",missing:"stills",text:"The camera stills go inside the folder. Add them?"}],
  cast:CAST,invite:{draw:inviteDraw,w:1080,h:1920,bulbs:false},fit};
})();
