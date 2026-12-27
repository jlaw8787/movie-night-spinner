"""python3 thumbs.py shots, then scenes.py whole, then thumbs.py pics"""
import sys
from pages import *
from PIL import Image
from pack import D
if sys.argv[1]=='shots':
    n=['Josh','Priya','Alex','Jordan','Sam','Leo'];run('t',dict(names=n,time='7pm'));run('w',dict(names=n,time='7pm'),only=['door','place','game','jobs'],scale=2)
    p=Image.open('pg/w-place0.png').convert('RGB')
    for k in range(6):   # 313 x 156 pictures inside the six tents
        x=40+(k%2)*356+(357-313)//2;y=40+(k//2)*335+158+10;p.crop((2*x+4,2*y+4,2*(x+313)-3,2*(y+156)-3)).save(f'pg/w-card{k}.png')
    g=Image.open('pg/w-game0.png');g.crop((60,60,1100,1528)).save('pg/w-game0.png')
    i=Image.open('out/evidence.png').convert('RGB');k=i.width/714;i.crop((0,int(167*k),int(350*k),int(326*k))).save('pg/w-bag0.png')
    sys.exit()
def sq(i,box=None,n='',s=320):
    i=i.convert('RGB')
    if box:i=i.crop(box)
    k=s/max(i.size);i=i.resize((round(i.width*k),round(i.height*k)),Image.LANCZOS);i.save(D+f's-{n}.webp',quality=82,method=6)
O=lambda f:Image.open(f'pg/t-{f}.png')
sq(O('door0'),(16,14,778,776),'door');sq(O('boards0'),(170,0,960,790),'boards');sq(O('chute0'),(30,90,764,824),'chute');sq(O('mask0'),(62,60,732,730),'mask');sq(O('bags0'),(36,74,756,742),'bags')
c=Image.new('RGB',(646,646),'#d9b983')
for k,(x,y) in enumerate(((8,40),(325,40),(8,245),(325,245),(8,450),(325,450))):c.paste(Image.open(f'pg/w-card{k}.png').convert('RGB').resize((313,156),Image.LANCZOS),(x,y))
sq(c,None,'place');sq(O('game0'),(30,30,550,550),'game');sq(O('flags0'),(30,270,560,790),'flags');sq(O('buttons0'),(50,90,520,560),'buttons')
b=Image.open(D+'sand.webp').convert('RGB').crop((0,0,900,900))   # prop close-ups in the page's frames, no film still baked in
for n,x,y in(('board',60,40),('fire',480,40),('wax',60,470),('buttons',480,470)):
    f=Image.new('RGB',(360,400),'white');f.paste(Image.open(f'out/close-{n}.png').convert('RGB').resize((324,366),Image.LANCZOS).crop((0,20,324,340)),(18,18));b.paste(f,(x,y))
sq(b,None,'lobby');sq(O('awards0'),(36,30,758,752),'awards');sq(O('hangers0'),(50,30,744,724),'hangers');sq(O('take0'),(40,40,756,756),'take');sq(O('jobs0'),(20,20,774,774),'jobs')
Image.open('out/whole.png').convert('RGB').resize((1200,1500),Image.LANCZOS).save(D+'whole-kit.webp',quality=84,method=6)
