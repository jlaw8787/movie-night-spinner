const {chromium}=require('/opt/npm-tools/node_modules/playwright'),fs=require('fs')
const [,,MODE,LIST,OUT,NP]=process.argv,ORIGIN=process.env.ORIGIN||'http://127.0.0.1:4190',REAL=!!process.env.REAL,SPEED=REAL?1:+process.env.SPEED||8,BASE=+process.env.BASE||0,W=+process.env.W||3,SHOTS=process.env.SHOTS
const NAMES=['Josh','Maximilian Barthol',"Dan <b>O'Neil",'Bex','Sam','Leo','Priya','Kit','Ada','Moe','Zed','Ivy']
const N=+NP||4,sleep=ms=>new Promise(r=>setTimeout(r,ms))
let seed=+process.env.SEED||7;const R=()=>(seed=(seed*1103515245+12345)%2147483648)/2147483648
const init=({SPEED,BASE,REAL})=>{if(!REAL){const d=Date.now.bind(Date),p=performance.now.bind(performance),st=window.setTimeout.bind(window),si=window.setInterval.bind(window);Date.now=()=>Math.floor(BASE+(d()-BASE)*SPEED);performance.now=()=>p()*SPEED;window.setTimeout=(f,ms,...a)=>st(f,(ms||0)/SPEED,...a);window.setInterval=(f,ms,...a)=>si(f,(ms||0)/SPEED,...a);const of=window.fetch.bind(window);window.fetch=(u,o)=>of(String(u).replace(/^https:\/\/zpcg[^/]+/,''),o)}}
/* what a phone shows, and anything that looks wrong on it */
const look=()=>{const g=document.querySelector('#g'),bad=[],W=innerWidth,vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'}
 const t=(g.innerText||'').replace(/\s+/g,' ').trim(),pg=g.querySelector('.pg')
 if(document.documentElement.scrollWidth>W+1)bad.push('page wider than phone '+document.documentElement.scrollWidth)
 for(const m of t.matchAll(/undefined|NaN|\bnull\b|\[object|Infinity|\$\{|&amp;|&lt;/g))bad.push('text: '+m[0]+' in "'+t.slice(Math.max(0,m.index-30),m.index+30)+'"')
 for(const m of t.matchAll(/\bYou (picks|does|clears|has|is|takes|works|pays|rows|waters|packs|owes|gets|finds|rakes|was)\b|(?<!and )(?<!and Maximilian )(?<!\w )\b(Josh|Bex|Barthol) (pick|do|clear|have|take|work|pay|row|water|pack|owe|rake) (the|galley|dish)|\b1 (strikes|swaps|questions|rounds)\b|\ba [aeio]\w+ (is|was)\b/g))bad.push('grammar: '+m[0])
 if([...g.querySelectorAll('b')].some(b=>/^O'Neil/.test(b.textContent)))bad.push('name not escaped')
 if(pg||document.body.classList.contains('lobby'))for(const e of g.querySelectorAll('*')){if(!vis(e))continue;const r=e.getBoundingClientRect(),own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
  if(own&&(r.right>W+1||r.left<-1))bad.push('off the side: '+e.textContent.slice(0,30))
  if(own&&e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!=='inline')bad.push('text spills: '+e.tagName+'.'+e.className+' '+e.textContent.slice(0,30))
  if(own&&parseFloat(getComputedStyle(e).fontSize)<10)bad.push('tiny text '+getComputedStyle(e).fontSize+': '+e.textContent.slice(0,20))
  if(e.tagName==='BUTTON'&&e.dataset.do&&(r.height<40||r.width<30))bad.push('small button '+Math.round(r.width)+'x'+Math.round(r.height)+': '+e.dataset.do.split(':')[0])}
 const b=[...g.querySelectorAll('[data-do]')].filter(e=>!e.disabled&&vis(e)&&!/^(exit|how|text|pals|ask|again|leave)\b/.test(e.dataset.do)).map(e=>({d:e.dataset.do,m:e.classList.contains('main'),p:e.getAttribute('aria-pressed')==='true',t:(e.innerText||'').replace(/\s+/g,' ')}))
 let done=false,k='';try{done=T.done();k=(T.step==='play'?'':'~')+JSON.stringify([T.st.g,T.at,T.open])}catch(e){}
 return {t,bad:[...new Set(bad)],b,done:/This one needs two players/.test(t)||/\b16 spotted\b/.test(t)&&/Beach Bingo/.test(t)||/^\S* ?.*Test complete ESP TEST 2/.test(t)||!!g.querySelector("[data-do=again]"),fresh:!!T.fresh,step:T.step,res:[...g.querySelectorAll('.res li')].map(x=>x.innerText.replace(/\s+/g,' ')),h:pg?pg.scrollHeight:0,sig:!document.querySelector('#sig').hidden}}
const tap=d=>{const e=[...document.querySelectorAll('#g [data-do]')].find(x=>x.dataset.do===d);if(!e||e.disabled)return 'gone';e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect(),o=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);if(!o||!(e.contains(o)||o.contains(e)))return 'covered by '+(o?o.tagName+'.'+o.className:'nothing');e.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,clientX:r.left+r.width/2,clientY:r.top+r.height/2}));return 'ok'}
const solve=()=>{const has=d=>{const e=[...document.querySelectorAll('#g [data-do]')].find(x=>x.dataset.do===d);return e&&!e.disabled?d:null},id=location.pathname.split('/').pop().replace('.html','');try{
 if(id==='detroit-or-bh'){if(!document.querySelector('#bh')||!T.loc.f)return null;const i=DIFF.findIndex((d,k)=>!T.loc.f.includes(k));if(i>=0){hit(T,DIFF[i].x,DIFF[i].y);return 'did'}}
 if(id==='trust-your-feelings'&&T.st.ph===2&&document.querySelector('[data-tap]')&&document.querySelector('[data-tap]').getBoundingClientRect().width>50){const e=document.querySelector('[data-tap]'),b=e.getBoundingClientRect();e.dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:b.left+b.width*Math.random(),clientY:b.top+b.height*Math.random()}));return 'did'}
 if(id==='which-fork'&&T.loc.b){const b=T.loc.b,i=b.findIndex(x=>x==null);if(i>=0)return has('b:'+i+'-'+[0,1,2,3,4,5,6,7].find(k=>!b.includes(k)))}
 if(id==='beach-bingo'){const e=[...document.querySelectorAll('#g .grid button')].find(x=>x.getAttribute('aria-pressed')!=='true');return e&&has(e.dataset.do)}
 if(id==='hot-seat')return has('r:1')
 if(id==='stepping-stones'&&T.loc.path){const a=T.actor(T.at);if(!a||T.loc.k!==T.at+'-'+a)return null;const w=word(T,T.at),g=floor(T,T.at),ok=(n,c)=>{if(g[n][c]!==w[n])return false;if(n===w.length-1)return true;return [-1,0,1].some(d=>c+d>=0&&c+d<6&&ok(n+1,c+d))},n=T.loc.path.length,pc=T.loc.path[n-1],c=[0,1,2,3,4,5].find(c=>(pc==null||Math.abs(c-pc)<2)&&ok(n,c));return has('s:'+n+'-'+c)}
 if(id==='out-of-the-maze'&&T.loc.tr){const op=maze(T,T.at),D=[-W,1,W,-1],go=(c,from)=>{if(c===EXIT)return [];for(let d=0;d<4;d++)if(op[c][d]&&c+D[d]!==from){const z=go(c+D[d],c);if(z)return [d].concat(z)}return null},z=go(T.loc.pos,-1);return z&&z.length?has('mv:'+z[0]):null}
}catch(e){return null}return null}
const fill=()=>{const w=['apple','river','seven','tiger','purple','kettle','window','forty','rocket','pepper','lemon','garden','ladder','pillow','thunder'];let n=0;for(const e of document.querySelectorAll('#g input,#g textarea')){if(e.disabled||e.value||/checkbox|radio|range|hidden/.test(e.type)||e.id==='nm')continue;const x=e.type==='number'||e.inputMode==='numeric'?String(1+Math.floor(Math.random()*9)):w[Math.floor(Math.random()*w.length)];e.value=x;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));n++}return n}
/* pictures and drawing pads: a real finger on the glass */
const rub=async p=>{const b=await p.evaluate(()=>{const e=[...document.querySelectorAll('#g [data-pad],#g canvas,#g svg:not([aria-hidden]),#g .pad,#g .pic,#g .sky,#g [data-h]')].filter(x=>{const r=x.getBoundingClientRect();return r.width>120&&r.height>80});if(!e.length)return null;const x=e[Math.floor(Math.random()*e.length)];x.scrollIntoView({block:'center'});const r=x.getBoundingClientRect();return [r.left,r.top,r.width,r.height]});if(!b)return false;const q=()=>[b[0]+b[2]*(.05+.9*Math.random()),b[1]+b[3]*(.05+.9*Math.random())];if(Math.random()<.5)await p.mouse.click(...q());else{await p.mouse.move(...q());await p.mouse.down();await p.mouse.move(...q(),{steps:4});await p.mouse.up()}return true}
async function game(br,id){
 const out={id,bad:new Set(),log:[],steps:0},note=(s,x)=>out.bad.add(x?s+' | '+x.slice(0,140):s),P=[],shot=new Set()
 const add=async i=>{const c=await br.newContext({viewport:{width:+process.env.VW||390,height:+process.env.VH||844},isMobile:true,hasTouch:true,serviceWorkers:'block'}),p=await c.newPage();await p.addInitScript(init,{SPEED,BASE,REAL});p.i=i;p.live=true
  p.on('pageerror',e=>note('JS error: '+e.message));p.on('console',m=>m.type()==='error'&&!/Failed to load resource|net::/.test(m.text())&&note('console: '+m.text().slice(0,120)))
  p.on('response',r=>{if(r.status()>=400&&!/goatcounter|favicon/.test(r.url()))note('http '+r.status()+' '+r.url().split('/').slice(-1)[0].slice(0,50))})
  await p.route(u=>!u.href.startsWith(ORIGIN)&&!/supabase/.test(u.href),r=>r.abort());return p}
 const url=ORIGIN+'/games/'+id+'.html'
 const see=async p=>{const s=await p.evaluate(look);for(const b of s.bad)if(!/spills: (LABEL|H1)\.sr|VALET ONLY|B\. LAMBERT|small button \d+x\d+: peek|page wider than phone 39[12]$|spills: DIV\.car|off the side: (Dan|Bex|Josh|Max)|small button (27x27: c|69x34: l|\d+x38: b)$/.test(b))note(b);const k=s.t.replace(/\d+/g,'#').replace(new RegExp(NAMES.map(n=>n.replace(/[<>\/]/g,'.')).join('|'),'g'),'N').slice(0,70);if(SHOTS&&s.step==='play'&&!shot.has(k)&&shot.size<14&&p.i<2){shot.add(k);await p.screenshot({path:`${SHOTS}/${id}-${MODE}-${String(shot.size).padStart(2,'0')}.png`})}return s}
 const settle=()=>sleep(REAL?500:MODE==='many'?90:15)
 const cnt={}
 async function step(clash){ /* one tap somewhere. false when nobody has anything to tap */
  const S=[];for(const p of P)if(p.live)S.push([p,await see(p)])
  out.log.push(S.map(([p,s])=>'  p'+p.i+': '+s.t.slice(0,260)).join('\n'))
  for(const [q,z] of S)if(!z.done)await q.evaluate(fill);if(R()<.25||!S.some(([,z])=>z.b.length&&!z.done))for(const [q,z] of S)if(!z.done)await rub(q);const act=S.filter(([,s])=>s.b.length&&!s.done);
  if(R()<.9)for(const [q,z] of S)if(q.live&&!z.done){const d=await q.evaluate(solve);if(!d)continue;if(d!=='did')await q.evaluate(tap,d);out.steps++;out.log.push('> p'+q.i+' plays '+d);await settle();return {S,b:1,p:q}}
  if(!act.length)return {S,none:true};const [p,s]=act[Math.floor(R()*act.length)];let c=s.b.filter(b=>!/^(clear|hide|drop|dn|left)/.test(b.d)||R()<.1);if(!c.length)c=s.b;{const u=c.filter(b=>!b.p);if(u.length&&R()<.9)c=u}
  const key=b=>s.t.replace(/\d+/g,'').slice(0,60)+b.d,mn=Math.min(...c.map(b=>cnt[key(b)]||0)),ms=c.filter(b=>b.m)
  let b=ms.length&&R()<.5?ms[0]:(x=>x[Math.floor(R()*x.length)])(c.filter(b=>(cnt[key(b)]||0)===mn));cnt[key(b)]=(cnt[key(b)]||0)+1
  const two=clash&&act.filter(([q,z])=>q!==p&&z.b.some(y=>y.d===b.d))[0]
  const r=await Promise.all([p.evaluate(tap,b.d),two&&R()<.3?two[0].evaluate(tap,b.d):0]);if(/covered/.test(r[0])&&!(id==='find-someone'&&b.d==='sure'))note('button covered: '+b.d+' '+r[0])
  out.log.push('> p'+p.i+(two?'+':'')+' taps '+b.d+' ['+b.t.slice(0,40)+']');out.steps++;await settle();return {S,b,p}}
 async function finish(tag,max,hook){let idle=0
  for(let n=0;n<max;n++){if(hook&&await hook(n)==='stop')return true
   const r=await step(MODE==='many');if(r.S.every(([,s])=>s.done))return r.S
   if(r.none){await sleep(REAL?500:120);if(++idle>(REAL?50:+process.env.IDLE||110)){note(tag+': STUCK, nothing to tap on any phone',r.S.map(([p,s])=>'p'+p.i+' '+s.t.replace(/^.*?How to play ?/,'').slice(0,90)).join(' // '));return null}}else idle=0}
  note(tag+': never finished in '+max+' taps');return null}
 try{
  if(MODE==='one'){const p=await add(0);P.push(p);await p.goto(url);await p.waitForSelector('[data-do=one]');await see(p);await p.evaluate(tap,'one');await see(p)
   const solo=!(await p.$('[data-do^=add],form[data-form=add]'));if(!solo)for(let i=0;i<N;i++){await p.fill('#nm',NAMES[i]);await p.evaluate(()=>document.querySelector('form[data-form=add] button').click())}
   await see(p);out.log.push('lobby: '+(await p.evaluate(look)).t.slice(0,500));await p.evaluate(tap,'startOne')
  }else{const h=await add(0);P.push(h);await h.goto(url);await h.fill('#nm',NAMES[0]);await h.evaluate(tap,'make');await h.waitForSelector('.code',{timeout:15000});const code=await h.evaluate(()=>T.code);out.code=code
   for(let i=1;i<N;i++){const p=await add(i);P.push(p);await p.goto(url+'?t='+code);await p.fill('#nm',NAMES[i]);await p.evaluate(tap,'sit');await p.waitForFunction(()=>T.step==='lobby',null,{timeout:15000})}
   await h.waitForFunction(n=>T.here().length===n&&!document.querySelector('[data-l=go]').disabled,N,{timeout:15000});for(const p of P)await see(p);await h.evaluate(tap,'start')
   for(const p of P)await p.waitForFunction(()=>T.step==='play',null,{timeout:15000})}
  let did=false
  const S=await finish('game',+process.env.MAX||420,async n=>{if(n===6&&!did){did=true;const p=P[Math.floor(R()*P.length)],a=await p.evaluate(()=>JSON.stringify([T.st.i,T.st.r,T.st.k,T.at,T.step]));await p.reload();try{await p.waitForFunction(()=>T.seats.length&&T.step==='play',null,{timeout:8000})}catch(e){note('reload lost the seat')}await sleep(100);const b=await p.evaluate(()=>JSON.stringify([T.st.i,T.st.r,T.st.k,T.at,T.step]));out.log.push('> reload p'+p.i+' '+a+' '+b)}})
  if(S){await sleep(REAL?5000:900);for(const x of S)x[1]=await see(x[0]);const f=s=>s.res.map(x=>x.replace(/^You\b/,'')).length,rs=S.map(([p,s])=>s.res.map(x=>x.replace(/\bYou\b|\byou\b/g,NAMES[p.i])).sort().join('|'));if(new Set(rs).size>1)if(id!=='in-common')note('phones disagree on the scores',rs.join(' // '))
   out.end=S[0][1].t.slice(0,300)
   /* go again */
   await P[0].evaluate(tap,'again');await sleep(REAL?2500:700)
   for(const p of P.slice(1)){const s=await see(p);if(!s.fresh){if(s.done)note('play again: phone '+p.i+' was not told')}else await p.evaluate(tap,'again')}
   await sleep(REAL?1500:400);for(const p of P){const s=await see(p);if(s.done)note('play again: phone '+p.i+' still on the end screen')}
   if(MODE==='many'){let gone=null;const F=await finish('someone leaves',+process.env.MAX||420,async n=>{if(gone)return;const A=[];for(const p of P)if((await see(p)).b.length)A.push(p);if((A.length===1&&n>1)||n===25){gone=A[0]||P[2];const t=(await see(gone)).t;await gone.evaluate(()=>{document.querySelector('[data-do=exit]').click();const d=document.querySelector('#leave');if(d.open)d.querySelector('[data-do=leave]').click()});gone.live=false;out.log.push('> p'+gone.i+' LEAVES on: '+t.slice(0,120));await sleep(300)}});if(F)out.end2=F[0][1].t.slice(0,300)}
   else await finish('second game',+process.env.MAX||420)}
 }catch(e){note('bot: '+e.message.split('\n')[0])}
 for(const p of P)await p.context().close().catch(()=>{})
 fs.writeFileSync(`${OUT}/${id}-${MODE}${N}.txt`,out.log.join('\n'))
 return {id,mode:MODE+N,steps:out.steps,bad:[...out.bad],end:out.end,end2:out.end2}}
(async()=>{fs.mkdirSync(OUT,{recursive:true});if(SHOTS)fs.mkdirSync(SHOTS,{recursive:true});const L=fs.existsSync(LIST)?fs.readFileSync(LIST,'utf8').trim().split(/\s+/):LIST.split(','),res=[],q=L.slice()
 await Promise.all(Array.from({length:W},async()=>{const br=await chromium.launch(process.env.PX?{proxy:{server:process.env.HTTPS_PROXY}}:{});while(q.length){const id=q.shift(),t=Date.now(),r=await game(br,id);res.push(r);console.log((r.bad.length?'BAD ':'ok  ')+id+' '+r.mode+' '+r.steps+' taps '+((Date.now()-t)/1000).toFixed(0)+'s'+r.bad.map(b=>'\n      '+b).join(''))}await br.close()}))
 fs.writeFileSync(`${OUT}/result-${MODE}${N}.json`,JSON.stringify(res,null,1));console.log(res.filter(r=>!r.bad.length).length+' of '+res.length+' clean')})()
