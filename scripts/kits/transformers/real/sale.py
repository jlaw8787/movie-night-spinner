"""Transformers (2007), showpiece: the car yard's bill of sale, canary copy. Real stills as photo prints taped to a printed form.
Flat paper only. Paper, tape and pens come from Point Break's sheet.py, prints, notes and stamps from Office Space's review.py.
Only stills with no actor's face are used: 63 the car, 22 Bumblebee, 54 the Autobots."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
import sheet as s,review as rv
from sheet import W,H,T,tile,blur,noise,ink,put,tape,pen
rv.CREDIT='Transformers (2007), DreamWorks and Paramount. Still via TMDB.'
FORM=(38,36,40);BIRO=(24,46,142);RED=(176,30,34);L,Rt=170,W-170
def ft(n,size,wt=None):
    f=ImageFont.truetype(f'fonts/{n}.ttf',size)
    if wt:f.set_variation_by_axes([wt])
    return f
def mach(size):          # the robots and the film's title: heavy machined letters
    f=ImageFont.truetype('fonts/Tektur.ttf',size);f.set_variation_by_axes([900 if a['maximum']>=900 else a['default'] for a in f.get_variation_axes()]);return f
def sten(size):return ImageFont.truetype('fonts/BlackOpsOne.ttf',size)   # Sector 7
def machfit(t,w,size):
    while mach(size).getlength(t)>w:size-=2
    return mach(size)
class Plate:
    """one plate of offset ink"""
    def __init__(p):p.im=Image.new('L',(W,H),0);p.d=ImageDraw.Draw(p.im)
    def t(p,x,y,text,f,a='la',sp=0):
        if not sp:p.d.text((x,y),text,font=f,fill=255,anchor=a);return x+f.getlength(text)
        for c in text:p.d.text((x,y),c,font=f,fill=255,anchor=a);x+=f.getlength(c)+sp
        return x
    def box(p,x0,y0,x1,y1,w=4):p.d.rectangle((x0,y0,x1,y1),outline=255,width=w)
    def bar(p,x0,y0,x1,y1,text,f):
        p.d.rectangle((x0,y0,x1,y1),fill=255);p.d.text((x0+28,(y0+y1)/2),text,font=f,fill=0,anchor='lm')
    def go(p,C,col,seed,op=.93):
        m=np.asarray(p.im,np.float32)/255;m=blur(m,.8)*np.clip(1+.05*noise(H,W,3,seed)-.10*(noise(H,W,2.2,seed+1)>2.1)+.03*s.GR,.5,1);ink(C,m,col,op)
def paper(colour):
    c=tile(T+'Paper001/Paper001_2K-JPG_Color.jpg',W,H,.8);m=blur(c,60).mean((0,1));g=(c/m-1).mean(2,keepdims=True)
    C=np.array([132,222,250],np.float32)*(1+g*.55);C*=(1+.010*noise(H,W,700,3)+.004*noise(H,W,200,4))[...,None]
    # folded in three for a glovebox
    for y,k in((1176,5),(2338,6)):
        f=(np.arange(H)-y)[:,None]+.9*noise(H,W,190,k);C*=(1-.055*np.exp(-((f-5)/5)**2)+.035*np.exp(-((f+5)/6)**2))[...,None]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.minimum.reduce([xx,yy,W-xx,H-yy]);C*=(1-.04*np.exp(-d/34))[...,None]
    return C
FIELDS=((('SOLD TO','Sam Witwicky',.36),('PAID BY','Dad. Half.',.30),('REASON FOR SALE','just take it',.34)),
        (('VEHICLE','Chevrolet Camaro',.36),('COLOUR','Yellow, mostly',.30),('WHERE WE GOT IT','ask Manny',.34)))
FAULTS=(('PAINT','Faded. Custom faded.',1),('RADIO','Picks its own songs',1),('DOORS','Dented the car next to it',1),('ENGINE','Dies at scenic lookouts',1),
        ('WINDOWS','Only ones left on the lot',0),('KEYS','Doesn\'t seem to need them',1),('HEIGHT','Varies',1))
def main(colour=True):
    C=paper(colour);P=Plate();lab=ft('Oswald',34,500);hd=ft('Oswald',52,600)
    P.t(L-6,120,"BOLIVIA'S",ft('AlfaSlabOne-Regular',212));P.t(L,384,'FINEST QUALITY USED CARS AND PETTING ZOO',ft('Oswald',61,500),sp=1.5)
    P.t(Rt,142,'BILL OF SALE',ft('Oswald',104,700),'ra');P.t(Rt,292,"BUYER'S COPY",ft('Oswald',40,500),'ra')
    y=500
    for row in FIELDS:
        x=L
        for k,(a,_,w) in enumerate(row):
            x1=Rt if k==2 else x+int((Rt-L)*w);P.box(x,y,x1,y+190);P.t(x+22,y+12,a,lab);x=x1
        y+=186
    # price
    px=1652;P.bar(px,940,Rt,1026,'PRICE',hd);P.box(px,940,Rt,1770)
    P.t(px+28,1050,'ASKING',lab);P.t(px+28,1330,'SOLD FOR',lab)
    P.d.line((px,1310,Rt,1310),fill=255,width=4);P.d.line((px,1590,Rt,1590),fill=255,width=4);P.t(px+28,1604,'WARRANTY',lab)
    # condition
    y0=1880;P.bar(L,y0,Rt,y0+86,'CONDITION REPORT',hd);P.t(Rt-205,y0+90,'OK',lab,'ma');P.t(Rt-72,y0+90,'FAULT',lab,'ma')
    top=y0+140;rh=96
    for k,(a,_,bad) in enumerate(FAULTS):
        yy=top+k*rh;P.d.line((L,yy,Rt,yy),fill=255,width=3);P.t(L+28,yy+22,a,ft('Oswald',44,600))
        for cx in(Rt-205,Rt-72):P.box(cx-27,yy+21,cx+27,yy+75,4)
    e=top+len(FAULTS)*rh;P.box(L,y0,Rt,e);P.d.line((L+330,top,L+330,e),fill=255,width=3);P.d.line((Rt-275,y0+86,Rt-275,e),fill=255,width=3)
    P.d.rectangle((-5,-5,62,H+5),fill=255);P.d.rectangle((88,-5,110,H+5),fill=255)     # the car's own stripes, down the edge
    P.go(C,FORM,11)
    N=Plate();N.t(Rt,352,'No. 04000',ft('CourierPrime-Bold',72),'ra');N.go(C,RED,15,.88)
    # what the yard wrote
    y=500
    for r,row in enumerate(FIELDS):
        x=L
        for k,(_,v,w) in enumerate(row):pen(C,[v],x-8,y+20,112,'ReenieBeanie',BIRO,-.8+.5*k,101+r*7+k);x+=int((Rt-L)*w)
        y+=186
    pen(C,['$5,000'],px+50,1036,210,'ReenieBeanie',BIRO,1,121);pen(C,['$4,000'],px+50,1318,210,'ReenieBeanie',BIRO,-1,122);pen(C,['to the gate'],px+30,1592,132,'ReenieBeanie',BIRO,-1,123)
    s.grease(C,[(px+95,1222),(px+230,1204),(px+400,1192),(px+560,1168)],BIRO,9,7,.9)
    for k,(_,v,bad) in enumerate(FAULTS):
        yy=top+k*rh;pen(C,[v],L+330,yy-36,108,'ReenieBeanie',BIRO,-.3,141+k);cx=Rt-72 if bad else Rt-205
        s.grease(C,[(cx-22,yy+48),(cx-4,yy+68),(cx+34,yy+8)],BIRO,9,161+k,.92)
    # photos
    I,A=rv.print_(63,(0,0,1,1),1330,760,21,crease=(0,560,330,850),gain=1.42);put(C,I,A,878,1368,-1.0,.36,6)
    I,A=rv.print_(22,(.06,.02,.97,1),960,520,33,gain=1.38);put(C,I,A,700,3036,-1.3,.36,6)
    I,A=rv.print_(54,(.0,.0,1,1),960,520,45,gain=1.42);put(C,I,A,1772,3032,1.1,.36,6)
    tape(C,4,215,985,44,270,124);tape(C,5,1545,965,-42,270,124);tape(C,6,700,2740,88,240,116);tape(C,5,1772,2736,92,230,112)
    s.label(C,['Same car. Later.'],480,3376,-.6,71,42);s.label(C,['Not included in the price.'],1700,3376,.8,73,42)
    rv.stamp(C,'NO RETURNS',1778,2128,-5,84,31)
    rv.sticky(C,['it followed','me home'],1812,2540,-4,7,74,350,290,'WaitingfortheSunrise',(60,60,66),(255,170,190) if colour else (246,246,246))
    r=np.random.default_rng(2007);C+=1.4*r.normal(0,1,(H,W,1)).astype(np.float32);C=C*.985+blur(C,2)*.015
    if not colour:        # one black plate: the paper drops out to white, the ink and photos stay
        g=C.mean(2);g=np.clip((g-18)/(192-18),0,1)*255;C=np.dstack([g]*3)
    n='sale' if colour else 'sale-black';o=np.clip(C,0,255).astype(np.uint8);cv2.imwrite(f'out/{n}.png',o);cv2.imwrite(f'out/{n}.jpg',cv2.resize(o,None,fx=.6667,fy=.6667,interpolation=cv2.INTER_AREA),[1,90]);print('ok',n)
if __name__=='__main__':
    import sys;main()
    if len(sys.argv)>1:main(False)
