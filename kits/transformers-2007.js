/* Transformers (2007) table kit: the paperwork for a second hand car that is hiding something. The lighter kit, five pieces: bill of sale, door sign, place cards, game card, phone invite.
   Flat paper only, built round real film stills. Loaded only when this film's kit is opened; app.js (openKit) draws the tick list and makes the PDF.
   The pages are pictures in assets/kits/transformers-2007/, made by scripts/kits/transformers/real/ (web.py packs them); -k is the black only version, used by Low ink.
   Written here, live: guest names, the two dishes on the game card, and everything on the invite. The pens are the same as in kits/point-break-1991.js.
   Positions are in the scripts' own units, 300 to the inch. */
(function(){
"use strict";
const KEY="transformers-2007",A=(window.KIT_BASE||"")+"assets/kits/"+KEY+"/",V=(window.KIT_VER||{})[KEY]||"";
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
const FONT={type:["Courier Prime",.782],bob:["Reenie Beanie",.75],milton:["Waiting for the Sunrise",1.12],bob2:["Nothing You Could Do",.937],felt:["Covered By Your Grace",.972]};
const ff=(f,s,wt)=>`${wt||400} ${s}px "${FONT[f][0]}"`;
let MX=null;const meas=(f,s,t,wt)=>{MX=MX||document.createElement("canvas").getContext("2d");MX.font=ff(f,100,wt);return MX.measureText(t).width*s/100};
const BIRO=[26,48,140],PENCIL=[60,60,66];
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
/* black felt pen: x,y as place.py has it */
const feltSize=(t,s,wmax)=>{while(meas("felt",s,t)*1.04>wmax&&s>30)s-=2;return s};
function felt(g,t,px,py,s,o){const {out,k,ox,oy}=g,r=rng(o.seed),w=meas("felt",s,t)*1.1+s;
  pass(out,k,ox,oy,[px-s*.4,py-s*.7-w*.05,w+s*.4,s*2.2+w*.1],{col:[26,25,30],paper:o.paper,op:.94,gain:1.5,bias:.16,base:1.0,nz:[[9,.05],[2.5,.06]]},x=>{
    x.font=ff("felt",s);x.lineWidth=Math.max(2,Math.floor(s/34));x.translate(px-40,py-s*.55);x.rotate((o.rot||0)*DEG);let xx=40;const base=s*(.25+FONT.felt[1]);
    for(const c of t){const a=x.measureText(c).width;glyph(x,c,xx,base+r.n(s*.02),s,r.n(2.2),r.u(.95,1.06),true);xx+=a*r.u(.98,1.05)}})}
/* ---------- who and what ---------- */
const CAST=["Bumblebee","Optimus Prime","Ratchet","Bonecrusher","Megatron","The AllSpark"];
const guests=ctx=>Math.max(1,ctx.names.length||ctx.count);

/* ---------- pages ---------- */
const CARD_Y=70,CW=1180,CH=1090;
function place(ctx,k){
  const list=ctx.names.length?ctx.names.slice():Array.from({length:ctx.count},()=>""),out=[];
  if(ctx.names.length)try{document.fonts.load('32px "Covered By Your Grace"',ctx.names.join(""))}catch(e){}
  for(let i=0;i<Math.max(1,list.length);i+=6){let h=pic("place"+k,"Six car yard window cards to cut and fold, a photo on the front and a secret job on the back",794,1123);
    for(let j=0;j<6;j++){const n=list[i+j],x=60+j%2*CW,y=CARD_Y+(j>>1)*CH;
      if(n)h+=live("name",{t:n,seat:j,bw:!!k},x+600,y+545+60,572,250,n);
      /* a seat nobody is in stays white */
      if(n===undefined){const l=j%2?x+3:55,r=j%2?x+CW+7:2425,t=j>1&&list[i+j-2]!==undefined?y+4:y-4;h+=`<div style="position:absolute;background:#ffffff;left:${(l*M).toFixed(2)}px;top:${(t*M).toFixed(2)}px;width:${((r-l)*M).toFixed(2)}px;height:${((y+CH+6-t)*M).toFixed(2)}px"></div>`}}
    out.push(up(h))}
  return out}
/* the two dishes to score: the first two being cooked, by the name they have after the diet swaps */
const ORDER=[/ribs/i,/chilli/i,/nachos/i,/wedges/i,/quesadilla/i,/kofta/i,/brownie/i,/shake/i];
const SHORT=[[/cauliflower/i,"Cauliflower"],[/corn ribs/i,"Corn ribs"],[/ribs/i,"Ribs"],[/chilli/i,"Chilli"],[/nachos/i,"Nachos"],[/wedges/i,"Wedges"],[/quesadilla/i,"Quesadillas"],[/kofta/i,"Kofta"],[/brownie/i,"Brownies"],[/thickshake/i,"Thickshake"],[/shake/i,"Shakes"]];
function scored(ctx){const d=ctx.dishes||[],on=ORDER.map(q=>d.find(x=>x.kept&&q.test(x.raw))).filter(Boolean).map(x=>(SHORT.find(s=>s[0].test(x.name))||[0,x.name])[1]);
  if(!d.length)return ["Ribs","Chilli"];return [on[0]||"Dinner",on[1]||"Company"]}
const game=(ctx,k)=>{const t=scored(ctx);return Array.from({length:Math.ceil(guests(ctx)/2)},()=>side(pic("game"+k,"Roadworthy inspection game card. Tick twelve moments, test the table, score the food",1123,794)+[0,1].map(i=>live("rate",{t,i,bw:!!k},[62,1786][i]+80,50+2100,900,180,t.join(". "))).join("")))};

/* ---------- drawing the live boxes ---------- */
const STOCK=[[252,226,128],[200,219,238],[212,232,160],[246,206,160],[236,240,244],[248,204,208]],CANARY=[250,222,132];
const DRAW={
  name(g,d){const x=60+d.seat%2*CW,y=CARD_Y+(d.seat>>1)*CH+545;felt(g,d.t,x+630,y+146,feltSize(d.t,124,500),{seed:501+d.seat*7+d.t.length,rot:[-2,1,-1.5,-2,1.5,-2][d.seat],paper:d.bw?null:STOCK[d.seat]})},
  rate(g,d){pass(g.out,g.k,g.ox,g.oy,[d.x,d.y,d.w,d.h],{col:[26,26,30],paper:d.bw?null:[[250,214,160],[206,222,238]][d.i],op:.95,gain:1.3,bias:.08,base:1,nz:[[2.6,.06]]},x=>{
    d.t.forEach((t,i)=>{let s=44;while(meas("type",s,t,700)>800&&s>22)s--;x.font=ff("type",s,700);x.fillText(t,[62,1786][d.i]+94,50+2112+i*84+14+.782*44)})})}};
/* runs on the page in the document, fonts loaded */
function fit(page){page.querySelectorAll("img.sk-ink").forEach(im=>{const d=JSON.parse(im.dataset.ink),c=document.createElement("canvas");c.width=Math.round(d.w*K);c.height=Math.round(d.h*K);DRAW[d.kind]({out:c.getContext("2d"),k:K,ox:d.x,oy:d.y},d);im.src=c.toDataURL("image/png");c.width=c.height=1})}

/* ---------- the phone invite: a yellow car yard docket under a photo of the vehicle the guest is tonight ---------- */
const NOTE=["bring your own radio","use the path this time","mind the power lines","take the back streets","bring ice","do not touch the toaster"];
const BG={},bgImg=k=>BG[k]||(BG[k]=new Promise(ok=>{const i=new Image();i.crossOrigin="anonymous";i.onload=()=>ok(i);i.onerror=()=>{delete BG[k];ok(null)};i.src=U(`invite-${k}.webp`)}));
/* "Saturday, 7pm" fills in the date and the time. With a night locked in, the day gets its date. Anything else typed in goes on the date line */
function when2(when){when=String(when||"").trim();if(!when)return ["soon",""];let [a,...b]=when.split(/\s*,\s*/);b=b.join(" ");if(!b){const m=/^(.*?)\s*\b(?:at\s+)?(\d{1,2}(?:[:.]\d{2})?\s*[ap]m)$/i.exec(a);if(m){a=m[1];b=m[2]}}
  const D=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
  try{if(typeof week!=="undefined"&&week&&week.date&&/^Transformers \(2007/.test(week.id)){const x=new Date(week.date+"T12:00:00");if(!isNaN(x)&&D[x.getDay()].toLowerCase()===a.toLowerCase())a=`${D[x.getDay()].slice(0,3)} ${x.getDate()} ${["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][x.getMonth()]}`}}catch(e){}
  return [a,b]}
let TURN=0;
async function inviteDraw(cv,o){
  const turn=++TURN,k=(o.seat||0)%6,bg=await bgImg(k);if(turn!==TURN)return;
  const c=document.createElement("canvas");c.width=1080;c.height=1920;const x=c.getContext("2d"),g={out:x,k:1,ox:0,oy:0},paper=CANARY,X=70,Y=905;x.fillStyle="#8c8478";x.fillRect(0,0,1080,1920);
  if(bg)x.drawImage(bg,0,0,1080,1920);else{x.fillStyle="#fade84";x.fillRect(X,Y,940,950)}
  const put=(t,px,y,s,wmax,seed,f,col)=>{if(!t)return;while(s>26&&meas(f||"bob",s,t)*1.05>wmax)s-=2;pen(g,f||"bob",[t],X+px,Y+y,s,{col:col||BIRO,paper,rot:.6,seed:seed+k})};
  const [day,time]=when2(o.when),name=o.guest||"You";
  felt(g,name,X+190,Y+206,feltSize(name,150,640),{seed:20+k,rot:-1.5,paper});
  put(day,170,400,88,360,310);put(time,655,400,88,235,320);put(o.host||"the car yard",170,510,88,700,330);
  put("Dinner and a movie.",130,728,84,750,340);put(NOTE[k],60,912,58,820,360,"milton",PENCIL);
  if(turn!==TURN)return;const q=cv.getContext("2d");q.setTransform(1,0,0,1,0,0);q.drawImage(c,0,0)}

const G=["On the door","On the table","Something to do"];
const piece=(id,name,g,pages)=>({id,name,group:G[g],thumb:`s-${id}.webp`,pages:c=>pages(c,""),lowPages:c=>pages(c,"-k")});
const PIECES=[
  piece("door","Door sign: keep off the lawn",0,(c,k)=>[P("door"+k,"Keep off the lawn. That includes anything over 20 feet tall. Transformers tonight, with dinner.")]),
  piece("sale","The bill of sale",1,(c,k)=>[P("sale"+k,"The car yard's bill of sale for a yellow Camaro, with a list of faults and photos taped on")]),
  piece("place","Place cards with a secret job",1,place),
  piece("game","Sector 7 inspection game cards",2,game)];

window.SIGKITS=window.SIGKITS||{};
window.SIGKITS[KEY]={
  key:KEY,base:A,url:U,
  fonts:"family=Courier+Prime:wght@400;700&family=Reenie+Beanie&family=Waiting+for+the+Sunrise&family=Covered+By+Your+Grace",
  fontNames:["Courier Prime","Reenie Beanie","Waiting for the Sunrise","Covered By Your Grace"],
  photo:U("whole-kit.webp"),photoAlt:"The Transformers kit laid out flat: the bill of sale, a red and blue door sign, window cards, an inspection sheet and a phone invite",
  inside:["A door sign about the lawn","The bill of sale for the Camaro, for the table or the wall","A robot and a secret job for each guest","A Sector 7 inspection sheet each: tick the moments, test the table","A phone invite for each guest"],
  groups:G,lowInk:true,pieces:PIECES,tips:[],
  cast:CAST,invite:{draw:inviteDraw,w:1080,h:1920,bulbs:false},fit};
})();
