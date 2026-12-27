"""Office Space, page 1: the staff review. Real stills as 1999 office photo prints, taped to a green bar printout.
Flat paper only. Reuses the paper, tape and pens from the Point Break sheet.py."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
import sheet as s
from sheet import W,H,T,tile,blur,noise,ink,put,tape,typed,fnt,pen,rd
R=np.random.default_rng(1999)
CREDIT='Office Space (1999), 20th Century Fox. Still via TMDB.'
BIRO=(26,48,140);BLACK=(34,32,36);PENCIL=(70,70,76);RED=(176,30,34)

def printout(colour=True):
    """continuous feed paper: green bars, sprocket holes, a perforation each side"""
    c=tile(T+'Paper001/Paper001_2K-JPG_Color.jpg',W,H,.9);m=blur(c,60).mean((0,1));g=(c/m-1).mean(2,keepdims=True)
    C=np.array([226,238,242],np.float32)*(1+g*.55);C*=(1+.008*noise(H,W,700,3))[...,None]
    bar=np.zeros((H,W),np.float32)
    for y in range(250,H-60,300):bar[y:y+150,176:W-176]=1
    bar=blur(bar,.9)*(1+.05*noise(H,W,3,8));ink(C,bar,(196,226,200),.95 if colour else 0)
    e=np.zeros((H,W),np.float32)
    for y in range(250,H-60,300):
        for yy in(y,y+150):e[yy-1:yy+1,176:W-176]=1
    ink(C,blur(e,.7),(120,176,134),.6)
    p=np.zeros((H,W),np.float32)
    for x in(150,W-150):
        for y in range(0,H,22):p[y:y+11,x-1:x+2]=1
    ink(C,blur(p,.8),(120,120,118),.55)
    h=np.zeros((H,W),np.float32)
    for x in(75,W-75):
        for y in range(75,H,150):cv2.circle(h,(x,y),23,1.,-1,cv2.LINE_AA)
    sh=np.clip(np.roll(blur(h,3),(3,3),(0,1))-h,0,1);C*=(1-.30*sh)[...,None];C=C*(1-h[...,None])+h[...,None]*np.array([250,251,252],np.float32)
    f=(np.arange(H)-1754)[:,None]+.8*noise(H,W,200,12);C*=(1-.045*np.exp(-((f-4)/5)**2)+.03*np.exp(-((f+5)/5)**2))[...,None]
    return C

def matrix(C,x,y,text,cw=32,col=(40,38,56),bold=False,seed=1,op=.90,edge=140):
    """dot matrix, letter quality: Courier broken into pins, each pin one soft dot of ribbon. cw is the width of a letter"""
    f=ImageFont.truetype(f'fonts/CourierPrime-{"Bold" if bold else "Regular"}.ttf',25);n=int(15*len(text))+10;im=Image.new('L',(n,34),0);ImageDraw.Draw(im).text((3,3),text,font=f,fill=255);a=np.asarray(im)>(95 if bold else 80)
    k=cw/15;r=np.random.default_rng(seed);hh=int(34*k)+20;ww=int(n*k)+20;m=np.zeros((hh,ww),np.float32);row=r.normal(0,.10*k,34)
    for yy,xx in zip(*np.nonzero(a)):cv2.circle(m,(int((10+xx*k+row[yy])*16),int((10+yy*k)*16)),int(k*.58*16),float(r.uniform(.70,1)),-1,cv2.LINE_AA,4)
    m=blur(m,.7);m*=np.clip(1+.14*noise(hh,ww,9,seed+3),.4,1.1);X,Y=int(x),int(y);M=np.zeros((H,W),np.float32);q=M[Y:Y+hh,X:X+ww];q[:]=m[:q.shape[0],:q.shape[1]];ink(C,M,col,op)
    assert X+ww<W-edge,(text,X+ww)

def print_(i,crop,w,h,seed,crease=None,gain=1.):
    """a one hour lab print: matte, a touch green under the strip lights, soft grain"""
    g=rd(f'full/{i}.jpg');x0,y0,x1,y1=[int(v*k) for v,k in zip(crop,(g.shape[1],g.shape[0])*2)];g=g[y0:y1,x0:x1]
    ar=w/h;ch,cw=g.shape[:2]
    if cw/ch>ar:n=int(ch*ar);o=(cw-n)//2;g=g[:,o:o+n]
    else:n=int(cw/ar);o=(ch-n)//2;g=g[o:o+n]
    a=cv2.resize(g,(w,h),interpolation=cv2.INTER_AREA if g.shape[1]>w else cv2.INTER_CUBIC).astype(np.float32)/255
    a=np.clip(a*gain,0,1);l=a.mean(2,keepdims=True);a=l+(a-l)*.86;a=.055+.875*a**.95                       # faded blacks, less colour
    a*=np.array([.955,1.0,.985],np.float32);a+=(.55*noise(h,w,1.8,seed)+.45*noise(h,w,3.4,seed+1))[...,None]*.022
    bd=44;P=np.ones((h+2*bd,w+2*bd,3),np.float32)*np.array([.925,.945,.950],np.float32);P+=.006*noise(*P.shape[:2],2.2,seed+5)[...,None];P[bd:bd+h,bd:bd+w]=a
    r=lambda f,k:cv2.resize(cv2.cvtColor(rd(T+f),cv2.COLOR_BGR2GRAY),(P.shape[1],P.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255*k
    P=P+r('Scratches003/Scratches003_2K-JPG_Opacity.jpg',.05)*(P<.8)+r('Fingerprints006/Fingerprints006_2K-JPG_Opacity.jpg',.08)*(.9-P)
    hh,ww=P.shape[:2];yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32)
    if crease:
        x0,y0,x1,y1=crease;nx,ny=-(y1-y0),(x1-x0);L=np.hypot(nx,ny);dd=((xx-x0)*nx+(yy-y0)*ny)/L+2*noise(hh,ww,60,seed+8);cr=(np.exp(-(dd/1.4)**2)*(noise(hh,ww,9,seed+10)>-.5))[...,None];P=P*(1-.08*np.exp(-((dd-7)/7)**2))[...,None];P=P*(1-cr*.7)+.92*cr*.7
    d=np.minimum.reduce([xx,yy,ww-1-xx,hh-1-yy]);P=P-(.06*np.exp(-d/5)*(1+.6*noise(hh,ww,40,seed+11)))[...,None]
    im=Image.new('L',(w,30),0);ImageDraw.Draw(im).text((w-10,4),CREDIT,font=fnt('CourierPrime-Regular',17 if w>900 else 13),fill=255,anchor='ra');q=np.asarray(im,np.float32)/255
    z=P[bd+h-32:bd+h-2,bd:bd+w];z[:]=z*(1-.62*np.clip(blur(q,5)*2.4,0,1))[...,None];q=q[...,None]*.85;z[:]=z*(1-q)+.95*q   # a soft shade under the credit so it reads over anything
    return np.clip(P,0,1)*255,np.ones((hh,ww),np.float32)

def sticky(C,lines,cx,cy,rot,seed,size=88,w=470,h=430,font='ReenieBeanie',col=BIRO,colour=(255,236,120)):
    """a yellow note: one flat square of coloured paper, its foot lifting a hair"""
    p=tile(T+'Paper001/Paper001_2K-JPG_Color.jpg',w,h,.8);m=p.mean((0,1));p=np.array(colour[::-1],np.float32)*(1+(p/m-1)*.6)
    yy=np.linspace(0,1,h,dtype=np.float32)[:,None];p*=(1-.05*np.exp(-yy*12)+.015*yy)[...,None]
    r=np.random.default_rng(seed);f=fnt(font,size);y=int((h-len(lines)*size*.84)/2)-int(size*.10)
    M=np.zeros((h,w),np.float32)
    for ln in lines:
        x=34
        for c in ln:
            im=Image.new('L',(size*2,size*2),0);ImageDraw.Draw(im).text((size*.4,size*.3),c,font=f,fill=255);g=np.asarray(im,np.float32)/255
            A=cv2.getRotationMatrix2D((size*.7,size*.9),r.normal(0,2.2),r.uniform(.95,1.06));g=cv2.warpAffine(g,A,(size*2,size*2))
            X,Y=int(x-size*.4),int(y-size*.3+r.normal(0,1.6));a,b=max(X,0),max(Y,0);q=M[b:Y+size*2,a:X+size*2];np.maximum(q,g[b-Y:b-Y+q.shape[0],a-X:a-X+q.shape[1]]*r.uniform(.86,1),out=q);x+=f.getlength(c)*r.uniform(.96,1.05)
        y+=size*.84
    ink(p,np.clip(blur(M,1)*1.5-.2,0,1),col,.92)
    put(C,np.clip(p,0,255),np.ones((h,w),np.float32),cx,cy,rot,.34,7)

def stamp(C,text,cx,cy,rot,size,seed,col=RED,op=.80):
    f=ImageFont.truetype('fonts/Oswald.ttf',size);f.set_variation_by_axes([600]);w=int(f.getlength(text))+90;h=int(size*1.42)
    im=Image.new('L',(w+20,h+20),0);d=ImageDraw.Draw(im);d.rounded_rectangle((10,10,w+8,h+8),12,outline=255,width=9);d.text((w/2+10,h/2+8),text,font=f,fill=255,anchor='mm');m=np.asarray(im,np.float32)/255
    hh,ww=m.shape;m=np.clip(blur(m,1.2)*1.3-.1,0,1)*np.clip(1.0+.22*noise(hh,ww,5,seed)+.28*noise(hh,ww,60,seed+1)-.22*(noise(hh,ww,2.4,seed+2)>1.2),.12,1)
    A=cv2.getRotationMatrix2D((ww/2,hh/2),rot,1);A[0,2]+=cx-ww/2;A[1,2]+=cy-hh/2;ink(C,cv2.warpAffine(m,A,(W,H)),col,op)

def main(colour=True):
    global R;R=np.random.default_rng(1999);C=printout(colour)
    matrix(C,190,60,'STAFF REVIEW',84,bold=True,seed=2)
    matrix(C,1560,84,'PAGE 3 OF 11',36,seed=3);matrix(C,1560,152,'CONSULTANTS COPY',36,seed=4)
    I,A=print_(9,(0,0,1,1),1360,790,21,crease=(1080,0,1448,300),gain=1.12);put(C,I,A,915,815,-1.1,.36,6)
    x=1700;matrix(C,x,440,'INTERVIEW 14',44,bold=True,seed=5)
    for k,l in enumerate(('GIBBONS, PETER','','ARRIVED   LATE','SHOES     CASUAL','ANSWERS   HONEST','BOSSES    8','REAL WORK 15 MIN')):matrix(C,x,540+k*75,l,35,seed=10+k)
    matrix(C,x,540+7*75,'A WEEK',35,seed=18)
    stamp(C,'PROMOTE',1995,1300,-5,118,31)
    pen(C,['all week?'],1925,1052,88,'ReenieBeanie',BIRO,-3,91)
    # three desks
    X=(626,1386,2006);WW=(780,490,490)
    pic=((31,(.16,0,.94,1),1.08),(0,(.32,0,.86,1),1.0),(19,(.24,.0,.80,1),1.15))
    N=(('WADDAMS, MILTON',('LET GO 5 YEARS AGO','STILL TURNS UP','NOBODY TOLD HIM')),('LUMBERGH, BILL',('VICE PRESIDENT','CARRIES A MUG','LEANS ON THINGS')),('SMYKOWSKI, TOM',('TAKES THE SPECS','TO ENGINEERING','THAT IS THE JOB')))
    for k in range(3):
        i,crop,gn=pic[k];I,A=print_(i,crop,WW[k],560,41+k*9,gain=gn);put(C,I,A,X[k],1830+(0,16,-8)[k],(1.0,-1.5,.9)[k],.36,6)
        x=X[k]-WW[k]//2-20;matrix(C,x,2185,N[k][0],36,bold=True,seed=50+k)
        for j,l in enumerate(N[k][1]):matrix(C,x,2270+j*75,l,34 if k else 35,seed=60+k*5+j)
    stamp(C,'LET GO',935,2432,-6,68,33)
    pen(C,['payroll has been told'],175,2468,100,'ReenieBeanie',BIRO,1,93)
    pen(C,['but what does he do'],1722,2482,54,'NothingYouCouldDo',BLACK,-2,95,op=.85)
    # last row: the cake
    I,A=print_(14,(0,.02,1,.98),1010,570,77,gain=1.05);put(C,I,A,750,3010,.8,.36,6)
    matrix(C,1390,2725,'BIRTHDAY, ONE CAKE',44,bold=True,seed=80)
    for j,l in enumerate(('SLICES     SOME','STAFF      MORE','WENT WITHOUT  WADDAMS')):matrix(C,1390,2825+j*75,l,35,seed=81+j)
    tape(C,4,245,460,45,280,126);tape(C,5,1590,420,-40,280,126);tape(C,6,626,1500,88,240,116);tape(C,5,1386,1528,92,230,112);tape(C,4,2006,1500,86,230,112);tape(C,6,240,2725,42,250,118);tape(C,5,1262,2718,-44,240,118)
    sticky(C,['Excuse me','that is my','stapler. M.W.'],2020,3262,-4,7,84,480,370,'WaitingfortheSunrise',PENCIL,(255,236,120) if colour else (246,246,246))
    C+=1.4*R.normal(0,1,(H,W,1)).astype(np.float32);C=C*.985+blur(C,2)*.015
    if not colour:        # one black plate: the paper drops out to white, the ink and photos stay
        g=C.mean(2);g=np.clip((g-20)/(222-20),0,1)*255;C=np.dstack([g]*3)
    n='review' if colour else 'review-black';o=np.clip(C,0,255).astype(np.uint8);cv2.imwrite(f'out/{n}.png',o);cv2.imwrite(f'out/{n}.jpg',cv2.resize(o,None,fx=.6667,fy=.6667,interpolation=cv2.INTER_AREA),[1,90]);print('ok')
if __name__=='__main__':main();main(False)
