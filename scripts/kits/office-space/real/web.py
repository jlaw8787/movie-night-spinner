"""Packs the Office Space pages for the site at 200 dpi: python3 web.py <repo>, after review, cards, door, tps and invite.
Guest names, the two dishes on the game card and all the writing on the invite are left off here; kits/office-space-1999.js writes those live.
-k on the end of a name is the black only version. Also makes the tick list pictures and the photo at the top of the kit."""
import sys,os,cv2,numpy as np
from PIL import Image
D=os.path.join(sys.argv[1],'assets/kits/office-space-1999/');os.makedirs(D,exist_ok=True);os.makedirs('web',exist_ok=True)
def sv(i,n,size,q=78):
    i=(i.convert('L') if n.endswith('-k') else i).convert('RGB');i.resize(size,Image.LANCZOS).save(D+n+'.webp',quality=q,method=6);print(n,os.path.getsize(D+n+'.webp')//1024,'KB',flush=True)
UP,SIDE=(1654,2339),(2339,1654)
def pages():
    for n in('review','door'):
        for k,z in(('',''),('-black','-k')):sv(Image.open(f'out/{n}{k}.png'),n+z,UP)
    import cards,tps
    for c,z in((True,''),(False,'-k')):
        cards.page(['']*6,'web/place',c);sv(Image.open('web/place.png'),'place'+z,UP);tps.page('web/tps',c,live=False);sv(Image.open('web/tps.png'),'game'+z,SIDE)
    for k in range(6):sv(Image.open(f'out/invite-bg-{k}.jpg'),f'invite-{k}',(1080,1920),80)
def thumbs():
    for f,n,(x,y,z) in(('review','review',(150,240,1520)),('door','door',(90,300,2300)),('cards','place',(80,632,528)),('tps','game',(62,50,1660))):Image.open(f'out/{f}.png').convert('RGB').crop((x,y,x+z,y+z)).resize((320,320),Image.LANCZOS).save(D+f's-{n}.webp',quality=82,method=6)
    import sheet
    from sheet import tile,T,blur,put
    W,H=2400,3000;sheet.W,sheet.H=W,H;c=tile(T+'Paper006/Paper006_2K-JPG_Color.jpg',W,H,.8);m=blur(c,60).mean((0,1));g=(c/m-1).mean(2,keepdims=True);C=np.array([128,122,112],np.float32)*(1+g*.5)
    def lay(f,cx,cy,w,rot,box=None):
        i=cv2.imread('out/'+f)
        if box:x0,y0,x1,y1=box;i=i[y0:y1,x0:x1]
        k=w/i.shape[1];i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32);put(C,i,np.ones(i.shape[:2],np.float32),cx,cy,rot,.5,9)
    lay('door.png',1790,840,1040,3);lay('review.png',630,930,1080,-3);lay('tps.png',620,2330,840,3,(62,50,1722,2430));lay('invite-1.jpg',2080,2350,520,5)
    for k,(x,y,r) in enumerate(((1420,1900,-4),(1360,2290,3),(1450,2680,-2))):
        q=(3,2,0)[k];x0=60+q%2*1180;y0=70+q//2*1090+545;lay('cards.png',x,y,760,r,(x0+3,y0+3,x0+1177,y0+542))
    Image.fromarray(np.clip(C,0,255).astype(np.uint8)[...,::-1]).resize((1200,1500),Image.LANCZOS).save(D+'whole-kit.webp',quality=82,method=6)
if len(sys.argv)<3:pages()
thumbs();print(sum(os.path.getsize(D+f) for f in os.listdir(D))//1024,'KB')
