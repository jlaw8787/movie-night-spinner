"""Camera stills page: real film stills, real scanned card and masking tape (ambientCG, CC0). No modelled props."""
import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
W,H=2480,3508;R=np.random.default_rng(1991);T='tex/'
rd=lambda f:cv2.imread(f,cv2.IMREAD_COLOR)
def noise(h,w,s,seed):
    n=np.random.default_rng(seed).normal(0,1,(max(2,int(h/s)+2),max(2,int(w/s)+2))).astype(np.float32);n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);return (n-n.mean())/n.std()
def tile(f,w,h,k=1.):
    t=rd(f);t=cv2.resize(t,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);return np.tile(t,(h//t.shape[0]+2,w//t.shape[1]+2,1))[:h,:w].astype(np.float32)
def blur(a,s):return cv2.GaussianBlur(a,(0,0),s)
def fnt(n,s):return ImageFont.truetype(f'fonts/{n}.ttf',s)
def camframe(i,crop,w,h,cam,clock,seed,gain=1.,lines=480,drop=None,flip=False):
    """what a time lapse recorder of the day would have kept of this frame"""
    g=cv2.cvtColor(rd(f'src/{i}.jpg'),cv2.COLOR_BGR2GRAY)
    x0,y0,x1,y1=[int(v*s) for v,s in zip(crop,(g.shape[1],g.shape[0])*2)];g=g[y0:y1,x0:x1]
    vw=int(lines*w/h*.80);a=cv2.resize(g,(vw,lines),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    # lens: a little barrel, dim corners
    yy,xx=np.mgrid[0:lines,0:vw].astype(np.float32);u=(xx/vw-.5)*2;v=(yy/lines-.5)*2;r2=u*u+v*v;k=1+.045*r2
    a=cv2.remap(a,((u*k/1.075)/2+.5)*vw,((v*k/1.075)/2+.5)*lines,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=np.clip((a*gain-.10)*1.22,0,None)*(1-.17*r2)
    hot=np.clip(a-.78,0,1);a=a+.9*blur(hot,7)                       # window light blooms
    s=np.zeros_like(a);acc=np.zeros(lines,np.float32)                 # bright areas smear to the right
    for x in range(vw):acc=acc*.90+hot[:,x]*.10;s[:,x]=acc
    a=a+s*.6;a=1-np.exp(-1.9*a**1.45);a=a/.86
    # the clock is on the tape, so it goes soft with everything else
    im=Image.new('L',(vw,lines),0);sh=Image.new('L',(vw,lines),0);f=fnt('VT323-Regular',34)
    for d,o,cc in((ImageDraw.Draw(sh),2,255),(ImageDraw.Draw(im),0,255)):d.text((22+o,lines-48+o),clock,font=f,fill=cc);d.text((22+o,14+o),cam,font=f,fill=cc)
    m=np.asarray(sh,np.float32)/255;a=a*(1-.85*m);m=np.asarray(im,np.float32)/255;a=a*(1-m)+.97*m
    q_=a-blur(a,2.2);a=a+.55*q_;g1=np.random.default_rng(seed)
    a+=cv2.GaussianBlur(g1.normal(0,1,a.shape).astype(np.float32),(5,1),1.1)*.075*(1.15-np.clip(a,0,1))    # tape noise runs along the line
    a+=g1.normal(0,.012,(lines,1)).astype(np.float32)
    # every line lands a hair out of place, and the head switch tears the foot of the frame
    sft=blur(g1.normal(0,1,(lines,1)).astype(np.float32),1.2)[:,0]*.55;tear=np.clip((np.arange(lines)-(lines-9))/9,0,1)*13;sft+=tear
    if drop:
        for y,hh,amp in drop:q=np.exp(-((np.arange(lines)-y)/hh)**2);sft+=q*amp;a+=(q[:,None]*g1.normal(.10,.30,a.shape)*(g1.random(a.shape)>.55)).astype(np.float32)
    for _ in range(3):y=g1.integers(6,lines-6);x=g1.integers(0,vw-60);L=g1.integers(8,60);a[y,x:x+L]=np.clip(a[y,x:x+L]+.5,0,1)
    a=cv2.remap(a,xx+sft[:,None],yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    b=cv2.resize(np.clip(a,0,1.05),(w,h),interpolation=cv2.INTER_CUBIC)
    ph=np.arange(h)*lines/h;b*=(.93+.07*np.cos(2*np.pi*ph))[:,None].astype(np.float32)          # scan lines, barely there
    # photographic print of the screen: silver grain, weak blacks, warm with age
    gr=.6*noise(h,w,1.7,seed+1)+.5*noise(h,w,3.1,seed+2);b=np.clip(b,0,1);b=b+gr*.040*(.35+4*b*(1-b))
    b=.062+.83*np.clip(b,0,1);b+=.018*noise(h,w,420,seed+3)
    return b
def photo(i,crop,w,h,seed,crease=None,**k):
    b=camframe(i,crop,w,h,seed=seed,**k);bd=int(46+R.integers(0,8));P=np.ones((h+2*bd,w+2*bd),np.float32)*.915
    P+=.006*noise(*P.shape,2.2,seed+5)+.010*noise(*P.shape,300,seed+6)
    oy,ox=bd+int(R.integers(-7,7)),bd+int(R.integers(-7,7));e=np.zeros_like(P);e[oy:oy+h,ox:ox+w]=1;e=blur(e,1.1);full=np.zeros_like(P);full[oy:oy+h,ox:ox+w]=b
    full=np.where(e>0.02,np.maximum(full,0),0);P=P*(1-e)+full*e
    # handling marks, taken from real scans
    r=lambda f,k_:cv2.resize(cv2.cvtColor(rd(T+f),cv2.COLOR_BGR2GRAY),(P.shape[1],P.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255*k_
    P=P+r('Scratches003/Scratches003_2K-JPG_Opacity.jpg',.10)*(P<.8)+r('Fingerprints006/Fingerprints006_2K-JPG_Opacity.jpg',.16)*(.9-P)
    hh,ww=P.shape;yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32)
    if crease:
        x0,y0,x1,y1=crease;nx,ny=-(y1-y0),(x1-x0);L=np.hypot(nx,ny);dd=((xx-x0)*nx+(yy-y0)*ny)/L+2.2*noise(hh,ww,60,seed+8)+.8*noise(hh,ww,7,seed+9)
        P=P*(1-.10*np.exp(-((dd-7)/7)**2))+.05*np.exp(-((dd+8)/9)**2);cr=np.exp(-(dd/1.5)**2)*(noise(hh,ww,9,seed+10)>-.55);P=P*(1-cr*.75)+.90*cr*.75
    # worn edges and soft corners
    d=np.minimum.reduce([xx,yy,ww-1-xx,hh-1-yy]);P=P-.07*np.exp(-d/5)*(1+.6*noise(hh,ww,40,seed+11))
    A=np.ones_like(P);rad=13
    for cx,cy in((0,0),(ww-1,0),(0,hh-1),(ww-1,hh-1)):
        qx=np.abs(xx-cx);qy=np.abs(yy-cy);z=(qx<rad)&(qy<rad);A[z]=np.clip(rad-np.hypot(rad-qx[z],rad-qy[z])+.5,0,1)
    age=np.dstack([P*.885,P*.962,P*1.0])
    return np.clip(age,0,1)*255,A
def put(C,I,A,cx,cy,rot,shadow=.42,sp=5):
    h,w=I.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),rot,1);M[0,2]+=cx-w/2;M[1,2]+=cy-h/2
    pad=np.float32(M);w_=lambda a:cv2.warpAffine(a,pad,(W,H),flags=cv2.INTER_CUBIC)
    a=np.clip(w_(A.astype(np.float32)),0,1);i=w_((I*A[...,None]).astype(np.float32))
    if shadow:
        s=np.maximum(blur(np.roll(a,(3,3),(0,1)),sp)*shadow,blur(a,1.6)*.35);C*=(1-s*(1-a))[...,None]
    C*=(1-a)[...,None];C+=i;return a
# ---- masking tape, cut out of a real scan
TC=rd(T+'Tape005/Tape005_2K-JPG_Color.jpg').astype(np.float32);TO=cv2.cvtColor(rd(T+'Tape005/Tape005_2K-JPG_Opacity.jpg'),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
n,lab,st,_=cv2.connectedComponentsWithStats((TO>.5).astype(np.uint8));TP=[st[i] for i in range(1,n) if st[i][4]>20000]
def tape(C,k,cx,cy,rot,L=None,wd=150):
    x,y,w,h=TP[k][:4];i=TC[y-3:y+h+3,x-3:x+w+3].copy();a=TO[y-3:y+h+3,x-3:x+w+3].copy()
    s=wd/w;i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);a=cv2.resize(a,(i.shape[1],i.shape[0]))
    if L and L<i.shape[0]:   # keep both torn ends
        q=L//2;i=np.vstack([i[:q],i[-(L-q):]]);a=np.vstack([a[:q],a[-(L-q):]])
    m=i.mean((0,1));g=(i/np.maximum(m,1)).mean(2,keepdims=True);j=np.clip(.55*i/m+.45*g,0,1.25)*np.array([143,186,212],np.float32)   # yellowed
    a=a*.90;put(C,np.clip(j,0,255),a,cx,cy,rot,.30,4)
def ink(C,mask,col,op=1.):
    m=np.clip(mask,0,1)[...,None]*op;C*=1-m*(1-np.array(col[::-1],np.float32)/255)
def typed(w,h,lines,size,seed,lead=1.32,x0=0,y0=0):
    """a tired electric typewriter: each letter sits and inks a bit differently"""
    r=np.random.default_rng(seed);f=fnt('CourierPrime-Regular',size);cw=f.getlength('M');M=np.zeros((h,w),np.float32);y=y0
    for ln in lines:
        x=x0
        for ch in ln:
            if ch!=' ':
                im=Image.new('L',(int(cw*2),int(size*1.6)),0);ImageDraw.Draw(im).text((cw*.5,size*.2),ch,font=f,fill=255);g=np.asarray(im,np.float32)/255
                A=cv2.getRotationMatrix2D((cw,size*.7),r.normal(0,.5),1);A[:,2]+=(r.normal(0,.7),r.normal(0,1.1));g=cv2.warpAffine(g,A,(g.shape[1],g.shape[0]))
                g=np.clip(blur(g,1.5)*1.9-.32,0,1)*r.uniform(.74,1.);X,Y=int(x-cw*.5),int(y)
                sy=slice(max(Y,0),min(Y+g.shape[0],h));sx=slice(max(X,0),min(X+g.shape[1],w))
                if sy.stop>sy.start and sx.stop>sx.start:M[sy,sx]=np.maximum(M[sy,sx],g[sy.start-Y:sy.stop-Y,sx.start-X:sx.stop-X])
            x+=cw
        y+=size*lead
    M*=np.clip(1.0+.17*noise(h,w,2.6,seed+1),0,1.0);return M
def label(C,lines,cx,cy,rot,seed,size=43,w=None):
    f=fnt('CourierPrime-Regular',size);w=w or int(max(f.getlength(l) for l in lines)+76);h=int(len(lines)*size*1.32+52)
    p=cv2.resize(rd(T+'Paper001/Paper001_2K-JPG_Color.jpg')[:h*2,:w*2] if h*2<1100 and w*2<2000 else rd(T+'Paper001/Paper001_2K-JPG_Color.jpg'),(w,h)).astype(np.float32);p*=np.array([.86,.945,.975],np.float32);p+=1.8*noise(h,w,2,seed+3)[...,None]
    ink(p,typed(w,h,lines,size,seed,x0=38,y0=18),(34,32,40),.93)
    # cut with scissors, not a ruler
    t=np.arange(w);A=np.ones((h,w),np.float32);e1=5+2.2*np.sin(t/w*3+seed)+t/w*R.uniform(-6,6);e2=h-6+2*np.sin(t/w*4+seed*2)+t/w*R.uniform(-5,5);yy=np.arange(h)[:,None];A*=np.clip(yy-e1,0,1)*np.clip(e2-yy,0,1)
    put(C,p,A.astype(np.float32),cx,cy,rot,.30,3)
GR=cv2.cvtColor(tile(T+'Paper001/Paper001_2K-JPG_Displacement.jpg',W,H,.9).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32);GR=GR-blur(GR,9);GR/=GR.std()
def grease(C,pts,col,wd=13,seed=1,op=.93):
    """china marker: waxy, skips over the tooth, heavier where it slows"""
    r=np.random.default_rng(seed);P=np.array(pts,np.float32);t=np.linspace(0,len(P)-1,900);P=np.stack([np.interp(t,range(len(P)),P[:,i]) for i in(0,1)],1);P=np.stack([blur(P[:,i:i+1].copy(),16)[:,0] for i in(0,1)],1)
    m=np.zeros((H,W),np.float32);pr=1+.28*blur(r.normal(0,1,(900,1)).astype(np.float32),40)[:,0]*9
    for k in range(899):cv2.line(m,tuple(int(v*8) for v in P[k]),tuple(int(v*8) for v in P[k+1]),1.,max(2,int(wd*np.clip(pr[k],.7,1.3))),cv2.LINE_AA,3)
    m=blur(m,1.3);g=.75*GR+.7*noise(H,W,2.4,seed+4);m=np.clip(m*1.5-.18-np.clip(g*.20+.10,0,1.0)*(1.25-blur(m,3)*.55),0,1)
    m=m[...,None]*op;C*=1-m;C+=m*np.array(col[::-1],np.float32)
def pen(C,text,x,y,size,font,col,rot,seed,lead=.86,wd=.9,op=.92):
    """ballpoint: letters wander, and the ink skips"""
    r=np.random.default_rng(seed);f=fnt(font,size);cw=int(size*len(max(text,key=len))*.75)+200;ch=int(size*lead*len(text)+size);M=np.zeros((ch,cw),np.float32);yy=20
    for ln in text:
        xx=40;yw=0
        for c in ln:
            a=f.getlength(c);im=Image.new('L',(int(size*1.6),int(size*1.8)),0);ImageDraw.Draw(im).text((size*.3,size*.2),c,font=f,fill=255);g=np.asarray(im,np.float32)/255
            q=cv2.getRotationMatrix2D((size*.6,size*.8),r.normal(0,2.4),r.uniform(.94,1.08));g=cv2.warpAffine(g,q,(g.shape[1],g.shape[0]));yw=yw*.7+r.normal(0,size*.018)
            X,Y=int(xx-size*.3),int(yy+yw);X=max(X,0);Y=max(Y,0);s=M[Y:Y+g.shape[0],X:X+g.shape[1]];np.maximum(s,g[:s.shape[0],:s.shape[1]]*r.uniform(.85,1),out=s);xx+=a*r.uniform(.95,1.06)
        yy+=size*lead
    M=np.clip(blur(M,1.0)*1.5-.2,0,1);A=cv2.getRotationMatrix2D((0,0),rot,1);A[:,2]+=(x,y);m=cv2.warpAffine(M,A,(W,H));m*=np.clip(1.02+.16*noise(H,W,5,seed+1)+.10*GR,.25,1);ink(C,m,col,op)
CREDIT='Point Break (1991), 20th Century Fox. Still via TMDB.'
def main():
    # the card: a real scan, lightened to manila, with the wear a file picks up
    c=tile(T+'Paper006/Paper006_2K-JPG_Color.jpg',W,H,.8);m=blur(c,60).mean((0,1));g=(c/m-1).mean(2,keepdims=True);C=np.array([176,211,229],np.float32)*(1+g*.62+(c/m-1)*.12)
    C*=(1+.009*noise(H,W,800,3)+.004*noise(H,W,260,4))[...,None]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.minimum.reduce([xx,yy,W-xx,H-yy]);C*=(1-.045*np.exp(-d/38))[...,None]
    dd=(xx-2050-.010*yy)+1.2*noise(H,W,160,7);C*=(1-.040*np.exp(-((dd-5)/5)**2)+.028*np.exp(-((dd+5)/5)**2))[...,None]
    ink(C,typed(W,170,['CAMERA STILLS                              SHEET 4 OF 9'],50,11,x0=205,y0=40) if False else np.vstack([np.zeros((120,W),np.float32),typed(W,190,['CAMERA STILLS                                 SHEET 4 OF 9','TAPE 2, LOBBY AND STREET'],50,11,x0=205,y0=10),np.zeros((H-310,W),np.float32)]),(38,36,44),.9)
    fr=dict
    I,A=photo(36,(.02,0,.985,1),1880,1150,21,cam='CAM 2',clock='10:41:07',gain=.92,drop=[(318,7,9)],crease=(1500,0,1974,330));put(C,I,A,1240,975,.7)
    I,A=photo(19,(.0,.02,.93,.97),980,650,33,cam='CAM 1',clock='10:42:19',gain=1.05,lines=400,drop=[(60,4,14),(66,3,-9)]);put(C,I,A,690,2135,-1.9)
    I,A=photo(25,(.0,.05,1,1),1010,650,45,cam='CAM 4',clock='10:39:52',gain=1.0,lines=410);put(C,I,A,1745,2190,1.2)
    I,A=photo(80,(.03,.0,.99,1),980,640,57,cam='CAM 3',clock='10:41:30',gain=.86,lines=400,crease=(0,560,230,740));put(C,I,A,700,2985,1.1)
    tape(C,4,330,395,47,300,132);tape(C,5,2160,388,-42,290,132);tape(C,6,700,1755,88,270,120);tape(C,5,2235,1870,-38,260,120);tape(C,4,235,2700,38,270,118);tape(C,6,1150,2690,-40,250,118)
    label(C,['Frame 1147. Subject A on the counter, black dinner','suit. Asks everyone nicely. Out in ninety seconds.'],1150,1655,-.5,71,42)
    label(C,['Frame 1219. Not ninety seconds.'],640,2540,1.0,73,40)
    label(C,['Frame 1052. All four, waiting.'],1830,2585,-1.2,75,40)
    label(C,['Frame 1170. Smiles. Always smiles.'],720,3385,-.7,77,40)
    # what the two agents had to say about it
    red=(158,30,26);a=np.linspace(-2.2,4.75,46);cx,cy=1232,515
    grease(C,[(cx+(150+13*np.sin(t*.9+1)+4*(t+2.2))*np.cos(t)-6*t,cy+(168-9*np.cos(t*1.1)+3*(t+2.2))*np.sin(t)+4*t) for t in a],red,15,5)
    pen(C,['They surf.',"I'm telling you."],1290,2720,176,'ReenieBeanie',(24,52,140),3,91);pen(C,['A.P.'],1880,3015,120,'ReenieBeanie',(24,52,140),4,92)
    pen(C,['Sure they do.'],1420,3150,92,'NothingYouCouldDo',(60,60,64),2,95,op=.72)
    f=fnt('CourierPrime-Regular',19)
    for x,y,rot in((2150,1534,.7),(1148,2438,-1.9),(2222,2502,1.2),(1163,3298,1.1)):
        t=Image.new('L',(700,40),0);ImageDraw.Draw(t).text((690,8),CREDIT,font=f,fill=255,anchor='ra');q=np.asarray(t,np.float32)/255;A=cv2.getRotationMatrix2D((690,20),rot,1);A[:,2]+=(x-690,y-20);m=cv2.warpAffine(q,A,(W,H))[...,None]*.8;C=C*(1-m)+m*240
    # one pass over the lot, as if it went through a flatbed
    C+=1.6*R.normal(0,1,(H,W,1)).astype(np.float32);C=C*.985+blur(C,2)*.015
    cv2.imwrite('out/page.png',np.clip(C,0,255).astype(np.uint8));print('ok')
if __name__=="__main__":main()
