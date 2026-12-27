"""HTML -> PNG textures, using the site's own bundled fonts."""
from playwright.sync_api import sync_playwright
Q="family=Yellowtail&family=Alfa+Slab+One&family=Special+Elite&family=Josefin+Sans:ital,wght@0,400;0,600;0,700;1,400&family=Anton&family=Covered+By+Your+Grace&family=Arimo:wght@400;700&family=Press+Start+2P"
FN=["Yellowtail","Alfa Slab One","Special Elite","Josefin Sans","Anton","Covered By Your Grace","Arimo","Press Start 2P"]
class Art:
    def __enter__(s):
        s.p=sync_playwright().start();s.b=s.p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--no-proxy-server','--allow-file-access-from-files']);return s
    def __exit__(s,*a): s.b.close();s.p.stop()
    def shot(s,name,html,w,h,scale=2,bg='transparent',out=None):
        c=s.b.new_context(viewport={'width':int(w),'height':int(h)},device_scale_factor=scale);g=c.new_page()
        g.goto('http://localhost:4199/assets/fonts/OFL.txt')
        g.set_content(f'<!doctype html><html><head><style>*{{box-sizing:border-box}}body{{margin:0;background:{bg};width:{w}px;height:{h}px;overflow:hidden;position:relative;font-family:"Josefin Sans"}}</style></head><body>{html}</body></html>')
        g.add_script_tag(url='http://localhost:4199/assets/fonts/fonts.js')
        r=g.evaluate('''async([q,fn])=>{const l=document.createElement("link");l.rel="stylesheet";l.href=rdFontHref(q,"swap");document.head.appendChild(l);await new Promise(r=>{l.onload=r;setTimeout(r,3000)});
          const x=await Promise.all(fn.flatMap(n=>["400","600","700"].map(w=>document.fonts.load(w+' 32px "'+n+'"').then(a=>n+w+":"+a.length))));await document.fonts.ready;await new Promise(r=>setTimeout(r,60));return x}''',[Q,FN])
        s.fonts=r
        g.screenshot(path=out or f'/home/claude/osk/tex/{name}.png',omit_background=(bg=='transparent'));c.close()
