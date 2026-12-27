/* Drives the signature table kits like a phone: opens each kit, types seven names, saves the PDF in colour, low ink, and vegetarian with no alcohol, and draws every invite.
   Fails on a page error, a missing file, a wrong page count or a kit that doesn't load. node scripts/check-kits.cjs [film key ...]. MNS_SITE=https://beta.reeldinner.com runs it against beta. SHOTS=folder keeps pictures of the live pages. */
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
const REPO=path.resolve(__dirname,'..'),PORT=4191,SITE=process.env.MNS_SITE||'http://127.0.0.1:'+PORT,SHOTS=process.env.SHOTS;
const all=fs.readdirSync(path.join(REPO,'kits')).filter(f=>f.endsWith('.js')).map(f=>f.slice(0,-3)),keys=process.argv.slice(2).length?process.argv.slice(2):all.filter(k=>fs.readFileSync(path.join(REPO,'kits',k+'.js'),'utf8').includes('kit-template')||/Made by scripts\/kits\/lib/.test(fs.readFileSync(path.join(REPO,'kits',k+'.js'),'utf8')));
const srv=process.env.MNS_SITE?null:spawn('python3',['-m','http.server',String(PORT),'--bind','127.0.0.1'],{cwd:REPO,stdio:'ignore'});process.on('exit',()=>srv&&srv.kill());
const NAMES=['Josh','Priya','Alexandra','Jordan','Sam','Leo','Bartholomew'];let bad=0;
(async()=>{await new Promise(r=>setTimeout(r,900));
 const b=await chromium.launch({executablePath:process.env.MNS_BROWSER,args:['--no-sandbox'],...(process.env.MNS_SITE&&process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{})});
 for(const key of keys){
  const cx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,serviceWorkers:'block',acceptDownloads:true}),p=await cx.newPage(),err=[];p.setDefaultTimeout(60000);
  await cx.addInitScript(()=>{localStorage.setItem('mns-welcome','1');localStorage.setItem('mns-view','wheel');localStorage.setItem('mns-sound','0')});
  p.on('pageerror',e=>err.push('error '+e.message));p.on('response',r=>{if(r.url().startsWith(SITE)&&r.status()>=400)err.push(r.status()+' '+r.url().slice(SITE.length))});
  await p.goto(SITE+'/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>typeof FILMS!=='undefined'&&typeof openKit==='function');
  const id=await p.evaluate(k=>{const f=FILMS.find(f=>sigKey(f)===k);return f&&f.id},key);
  const r=await p.evaluate(async({id,names,shots})=>{
    const f=FILMS.find(x=>x.id===id);await ensureExact(f).catch(()=>{});await show(f,true);const kit=await sigLoad(f);if(!kit)return {fail:'kit did not load'};await sigFonts(kit);const out={runs:[],shots:{}};
    for(const [mode,low,veg,dry] of [['colour',0,0,0],['low ink',1,0,0],['veg, no alcohol',0,1,1]]){
      DIET.veg=!!veg;DIET.dry=!!dry;await show(f,true);
      const plan=kitPlan(f,kit,{t:kit.pieces.map(q=>q.id),low:!!low},names,names.length),pages=plan.flatMap(x=>x.make()),done=await sigReady(kit,pages);
      /* sigReady keeps the pages in a holder of its own, so look at the pages, not the document */
      const q=x=>pages.flatMap(y=>[...y.querySelectorAll(x)]),im=q('img');await Promise.all(im.map(i=>i.decode().catch(()=>{})));
      const inked=i=>{const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;const x=c.getContext('2d');x.drawImage(i,0,0);const d=x.getImageData(0,0,c.width,c.height).data;let n=0,edge=0;for(let y=0;y<c.height;y++)for(let z=0;z<c.width;z++)if(d[(y*c.width+z)*4+3]>120){n++;if(!y||!z||y===c.height-1||z===c.width-1)edge++}return [n,edge]};
      const live=q('img.sk-ink').map(i=>[i.alt,...inked(i)]);
      out.runs.push({mode,pages:pages.length,per:plan.map(x=>x.p.id+' '+x.n).join(', '),broken:im.filter(i=>!i.naturalWidth).length,live:live.length,blank:live.filter(x=>x[1]<60).length,cut:live.filter(x=>x[2]).map(x=>x[0]),dishes:(q('img.sk-ink').find(i=>i.dataset.ink.includes('"rate"'))||{alt:''}).alt});
      if(shots){const h=document.createElement('div');h.id='shots-'+mode.replace(/\W+/g,'-');h.style.cssText='position:absolute;left:0;top:0;z-index:99999;background:#fff;display:none';pages.forEach(x=>h.appendChild(x.cloneNode(true)));document.body.appendChild(h)}
      done&&done()}
    DIET.veg=false;DIET.dry=false;out.inv=[];
    for(let i=0;i<names.length;i++){const c=document.createElement('canvas');c.width=1080;c.height=1920;await kit.invite.draw(c,{host:'Josh',guest:names[i],seat:i,when:'Saturday, 7pm'});const d=c.getContext('2d').getImageData(540,300,1,1).data;out.inv.push(d[3]);if(shots&&i<6)out.shots['invite-'+i]=c.toDataURL('image/jpeg',.8)}
    return out},{id,names:NAMES,shots:!!SHOTS});
  if(r.fail)err.push(r.fail);else{r.runs.forEach(x=>{if(x.broken)err.push(x.mode+': '+x.broken+' pictures missing');if(!x.live||x.blank)err.push(x.mode+': '+x.blank+' of '+x.live+' live boxes blank');if(x.cut.length)err.push(x.mode+': cut off '+x.cut.join(', '));if(!x.dishes)err.push(x.mode+': no dishes');if(x.pages!==r.runs[0].pages)err.push('page counts differ')});if(r.inv.some(a=>!a))err.push('an invite is blank')}
  if(SHOTS&&!r.fail){fs.mkdirSync(SHOTS,{recursive:true});for(const [n,u] of Object.entries(r.shots))fs.writeFileSync(`${SHOTS}/${key}-${n}.jpg`,Buffer.from(u.split(',')[1],'base64'));
    await p.setViewportSize({width:1200,height:1200});for(const m of ['colour','low-ink']){await p.evaluate(m=>{document.querySelectorAll('[id^=shots-]').forEach(x=>x.style.display=x.id==='shots-'+m?'block':'none')},m);const L=await p.$$(`#shots-${m} .sk-page`);for(let i=0;i<L.length;i++)if(i>1)await L[i].screenshot({path:`${SHOTS}/${key}-${m}-${i}.jpg`,type:'jpeg',quality:85})}}
  /* and once through the real buttons */
  if(!r.fail){await p.evaluate(()=>document.querySelectorAll('[id^=shots-]').forEach(x=>x.remove()));await p.setViewportSize({width:390,height:844});await p.evaluate(()=>openKit());await p.waitForSelector('dialog.kit .kit-card');await p.fill('dialog.kit textarea',NAMES.join('\n'));await p.waitForTimeout(400);
    if(SHOTS)await p.screenshot({path:`${SHOTS}/${key}-phone.jpg`,type:'jpeg',quality:85});
    try{const [d]=await Promise.all([p.waitForEvent('download',{timeout:90000}),p.click('dialog.kit [data-a=pdf]')]);const f=await d.path(),t=fs.readFileSync(f).toString('latin1'),n=(t.match(/\/Type\s*\/Page\b(?!s)/g)||[]).length;r.pdf=n+' pages, '+(t.length/1e6).toFixed(1)+' MB';if(n!==r.runs[0].pages)err.push('PDF has '+n+' pages, wanted '+r.runs[0].pages)}catch(e){err.push('no PDF: '+e.message.split('\n')[0]+' | '+await p.locator('.kit-msg').innerText().catch(()=>''))}}
  console.log(err.length?'FAIL':'PASS',key,JSON.stringify(r.runs&&{pages:r.runs[0].pages,per:r.runs[0].per,dishes:r.runs.map(x=>x.dishes),pdf:r.pdf}),err.slice(0,6).join(' | '));if(err.length)bad++;await cx.close()}
 await b.close();process.exit(bad?1:0)})();
