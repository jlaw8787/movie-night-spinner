import sys,json
from playwright.sync_api import sync_playwright
JS='''async(o)=>{const s=document.createElement("script");s.src="/kits/office-space-1999.js?"+Math.random();document.head.appendChild(s);await new Promise(r=>s.onload=r);const k=SIGKITS["office-space-1999"];window.K=k;
const l=document.createElement("link");l.rel="stylesheet";l.href=rdFontHref(k.fonts,"swap");document.head.appendChild(l);await new Promise(r=>{l.onload=r;setTimeout(r,2000)});await Promise.all(k.fontNames.map(n=>document.fonts.load('32px "'+n+'"')));
const all=k.pieces.map(p=>p.id),D=[["Loaded potato skins","9.95"],["TPS report crackers","7.95"],["Red stapler roast bell pepper bruschetta","8.95"],[o.veg?"Peter's halloumi with lemon and capers":"Peter's fish","16.95"],["Chotchkie's sticky barbecue ribs","18.95"],["Office birthday cake","5.95"],["Lumbergh's vanilla iced coffee","4.50"]].filter(d=>!(o.veg&&/ribs/.test(d[0])));
const ctx={names:o.names||[],count:o.count||4,ticked:all,low:!!o.low,time:o.time||"",veg:!!o.veg,dry:!!o.dry,dishes:D.map(d=>({raw:d[0],name:d[0],price:d[1],kept:!(o.off||[]).some(x=>new RegExp(x,"i").test(d[0]))}))};
document.body.innerHTML="";document.body.style.margin=0;const out=[];for(const p of k.pieces){const sp=(o.low&&p.lowPages?p.lowPages:p.pages)(ctx);sp.forEach((s,i)=>{const d=document.createElement("div");d.id="p-"+p.id+i;d.style.cssText=`width:${s.w}px;height:${s.h}px;position:relative;overflow:hidden`;d.innerHTML=s.html;document.body.appendChild(d);out.push(d.id)})}
await Promise.all([...document.images].map(i=>i.decode().catch(()=>{i.dataset.bad=1})));out.forEach(i=>k.fit(document.getElementById(i)));
const bad=[...document.images].filter(i=>i.dataset.bad).map(i=>i.src);return [out,bad]}'''
def run(tag,o,only=None,scale=1):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1130,'height':1130},device_scale_factor=scale);g.goto('http://localhost:4199/privacy.html');g.add_script_tag(url='/assets/fonts/fonts.js');ids,bad=g.evaluate(JS,o)
        if bad:print('BAD',bad)
        for i in ids:
            if not only or i[2:-1] in only:g.locator('#'+i).screenshot(path=f'pg/{tag}-{i[2:]}.png')
        b.close();return ids
def sheet(tag,ids,out,h=1000):
    from PIL import Image
    im=[Image.open(f'pg/{tag}-{i}.png').convert('RGB') for i in ids];im=[i.resize((int(i.width*h/i.height),h),Image.LANCZOS) for i in im];S=Image.new('RGB',(sum(i.width+8 for i in im),h),'#777');x=0
    for i in im:S.paste(i,(x,0));x+=i.width+8
    S.save(out,quality=90)
