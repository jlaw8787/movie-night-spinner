"""Transformers, piece 3: the door sign. A dad's sign about his lawn, after the Autobots have been through the garden.
One portrait A4. Flat paper: green stock, black print, one taped still, Dad's biro and Sam's pencil."""
import cv2,numpy as np
from PIL import Image,ImageDraw
import sheet as s,review as v
from sheet import W,H,T,tile,blur,noise,ink,put,tape,pen
from sale import ft,BIRO,machfit
v.CREDIT='Transformers (2007), DreamWorks and Paramount. Still via TMDB.'
TONER=(30,34,30)
BLUE=(24,54,142);RED=(196,30,36)      # his own paint
def pr(C,draw,seed,op=.94,col=TONER):
    im=Image.new('L',(W,H),0);draw(ImageDraw.Draw(im));m=blur(np.asarray(im,np.float32)/255,.9);m*=1-.5*(noise(H,W,2.6,seed)>2.5);m*=np.clip(1+.05*noise(H,W,70,seed+1),.93,1);ink(C,m,col,op)
def fit(n,t,w,size,wt=None):
    while ft(n,size,wt).getlength(t)>w:size-=4
    return ft(n,size,wt)
def main(colour=True):
    a=tile(T+'Paper001/Paper001_2K-JPG_Color.jpg',W,H,.9);g=(a/blur(a,60).mean((0,1))-1).mean(2,keepdims=True)
    C=np.array((236,244,248) if colour else (250,250,250),np.float32)*(1+g*.55)*(1+.008*noise(H,W,700,3))[...,None]
    f=(np.arange(H)-1754)[:,None]+.8*noise(H,W,200,12);C*=(1-.05*np.exp(-((f-4)/5)**2)+.03*np.exp(-((f+5)/5)**2))[...,None]
    L,R=150,W-150
    K0=0 if colour else 255        # low ink: black letters on white, no solid blocks
    def head(d):
        d.rectangle((0,0,W,836) if colour else (L,824,R,836),fill=255)
        for y,t in((250,'KEEP OFF'),(610,'THE LAWN')):d.text((W/2,y),t,font=machfit(t,R-L,460),fill=K0,anchor='mm')
    def band(d):
        d.rectangle((0,860,W,980),fill=255);d.text((W/2,917),'THAT INCLUDES ANYTHING OVER 20 FEET TALL',font=ft('Oswald',86,600),fill=0,anchor='mm')
    pr(C,head,11,col=BLUE if colour else TONER);pr(C,band,13,col=RED if colour else TONER)
    I,A=v.print_(43,(.0,.0,1,1),1840,1010,21,gain=1.05);put(C,I,A,W/2,1562,-.7,.36,6);tape(C,4,330,1080,43,300,132);tape(C,5,W-345,1092,-44,300,132)
    top,mid,bot=2180,2272,2516;cw=(R-L)/4;K=(('LAWN','gone'),('PATH','ignored'),('POWER LINES','one down'),('THE DOG','started it'))
    def table(d):
        d.rectangle((L,top,R,mid),fill=255);d.rectangle((L,top,R,bot),outline=255,width=7)
        for i,(t,_) in enumerate(K):
            d.text((L+cw*(i+.5),(top+mid)/2),t,font=ft('Oswald',56,600),fill=0,anchor='mm')
            if i:x=int(L+cw*i);d.line((x,mid,x,bot),fill=255,width=5)
    pr(C,table,17)
    for i,(_,t) in enumerate(K):
        w=s.fnt('ReenieBeanie',146).getlength(t)*1.04;pen(C,[t],int(L+cw*(i+.5)-w/2-44),mid-8,146,'ReenieBeanie',BIRO,1.5-i,40+i)
    pen(C,['there is a path. use the path. Dad'],140,2522,120,'ReenieBeanie',BIRO,1,53);pen(C,['he said sorry'],1660,2566,104,'WaitingfortheSunrise',(66,66,72),2,57,op=.88)
    def foot(d):
        d.rectangle((0,2850,W,H) if colour else (0,0,0,0),fill=255);t='TRANSFORMERS'
        d.text((W/2,3040),t,font=machfit(t,R-L,420),fill=K0,anchor='mm');t='TONIGHT, WITH DINNER. PARK IT AND COME IN';d.text((W/2,3300),t,font=fit('Oswald',t,R-L,150,600),fill=K0,anchor='mm')
    def rail(d):d.rectangle((0,2806,W,2830),fill=255)
    pr(C,foot,23,col=RED if colour else TONER);pr(C,rail,25,col=BLUE if colour else TONER)
    C+=1.4*np.random.default_rng(5).normal(0,1,(H,W,1)).astype(np.float32);C=C*.985+blur(C,2)*.015
    if not colour:g=C.mean(2);g=np.clip((g-20)/(226-20),0,1)*255;C=np.dstack([g]*3)
    n='door' if colour else 'door-black';o=np.clip(C,0,255).astype(np.uint8);cv2.imwrite(f'out/{n}.png',o);cv2.imwrite(f'out/{n}.jpg',cv2.resize(o,None,fx=.6667,fy=.6667,interpolation=cv2.INTER_AREA),[1,90])
if __name__=='__main__':main();main(False);print('ok')
