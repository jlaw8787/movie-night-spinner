import sys;sys.path.insert(0,'/home/claude/osk')
from pages import *
from PIL import Image
D='/home/claude/movie-night-spinner/assets/kits/office-space-1999/';P='/home/claude/movie-night-spinner/assets/kits/pulp-fiction-1994/'
print({n:Image.open(P+n+'.webp').size for n in('s-door','s-briefcase','s-game','s-lobby','s-card-mia','s-jobs','whole-kit')})
run('t',dict(names=['Josh','Priya','Alex','Jordan','Sam','Leo'],time='7pm'),scale=1)
def sq(i,box=None,n='',s=320):
    i=i.convert('RGB')
    if box:i=i.crop(box)
    k=s/max(i.size);i=i.resize((round(i.width*k),round(i.height*k)),Image.LANCZOS);i.save(D+f's-{n}.webp',quality=82,method=6)
O=lambda f:Image.open(f'pg/t-{f}.png')
sq(O('door0'),(16,14,778,776),'door');sq(O('printer0'),(200,20,970,790),'printer');sq(Image.open('out/close-stapler.png'),(0,60,876,936),'stapler')
c=Image.new('RGB',(646,646),'#8b979c')
for k,(x,y) in enumerate(((8,40),(325,40),(8,245),(325,245),(8,450),(325,450))):c.paste(Image.open(f'pg/w-card{k}.png').convert('RGB').resize((313,156),Image.LANCZOS),(x,y))
sq(c,None,'place');sq(O('memos0'),(36,74,756,742),'memos');sq(O('mat0'),(16,16,778,778),'mat');sq(O('game0'),(30,30,550,550),'game');sq(O('flags0'),(30,270,560,790),'flags');sq(O('flair0'),(50,100,520,570),'flair')
# lobby thumbnail: the prop close-ups in the page's own frames, no film still baked in
b=Image.open(D+'cloth.webp').convert('RGB').crop((0,0,900,900))
for n,x,y in(('mug',60,40),('printer',480,40),('stapler',60,470),('flair',480,470)):
    f=Image.new('RGB',(360,400),'white');f.paste(Image.open(f'out/close-{n}.png').convert('RGB').resize((324,366),Image.LANCZOS).crop((0,20,324,340)),(18,18));b.paste(f,(x,y))
sq(b,None,'lobby')
sq(O('awards0'),(36,30,758,752),'awards');sq(O('hangers0'),(50,40,744,734),'hangers');sq(O('moves0'),(40,40,756,756),'moves');sq(O('jobs0'),(20,20,774,774),'jobs')
i=Image.open('out/whole.png').convert('RGB').resize((1200,1500),Image.LANCZOS);i.save(D+'whole-kit.webp',quality=84,method=6)
