"""Door sign: a photocopied surf comp flyer. One toner layer, pasted up by hand, copied too many times onto coloured paper."""
from sheet import *
import math
V=np.zeros((H,W),np.float32)                         # toner, 1 is black
rn=np.random.default_rng(77)
def lay(a,cx,cy,rot=0.,clear=None,s=1.):
    """paste a scrap onto the artwork: its white covers what is under it, its cut edge leaves a hairline on the copy"""
    global V
    h,w=a.shape;M=cv2.getRotationMatrix2D((w/2,h/2),rot,s);M[:,2]+=(cx-w/2,cy-h/2);b=cv2.warpAffine(a.astype(np.float32),M,(W,H),flags=cv2.INTER_CUBIC)
    if clear is not None:
        m=cv2.warpAffine(np.ones((h,w),np.float32),M,(W,H));V*=1-m;e=np.clip(np.abs(cv2.Sobel(m,cv2.CV_32F,1,0))+np.abs(cv2.Sobel(m,cv2.CV_32F,0,1)),0,1)
        sh=np.roll(m,(5,4),(0,1))*(1-m);keep=np.clip(noise(H,W,34,int(cx)+int(cy))*1.1+.25,0,1);V=np.maximum(V,sh*keep*clear)
    V=np.maximum(V,b)
def word(t,h,wmax,seed,font='Anton'):
    """rub down capitals, each one laid by eye"""
    f=fnt(font,1000);r=np.random.default_rng(seed);G=[]
    for c in t:
        im=Image.new('L',(1400,1700),0);ImageDraw.Draw(im).text((200,200),c,font=f,fill=255);x0,y0,x1,y1=im.getbbox();G.append(np.asarray(im.crop((x0,y0,x1,y1)),np.float32)/255)
    k=h/max(g.shape[0] for g in G);gap=.045*h;tot=sum(g.shape[1]*k for g in G)+gap*(len(G)-1);sx=wmax/tot;out=np.zeros((int(h*1.25),int(wmax+120)),np.float32);x=60
    for g in G:
        gw,gh=int(g.shape[1]*k*sx),int(g.shape[0]*k);q=cv2.resize(g,(gw,gh),interpolation=cv2.INTER_AREA);A=cv2.getRotationMatrix2D((gw/2,gh/2),r.normal(0,.75),1);A[:,2]+=(x+r.normal(0,3),h*.12+r.normal(0,h*.011));out=np.maximum(out,cv2.warpAffine(q,A,(out.shape[1],out.shape[0])));x+=gw+gap*sx
    return out
def tone(i,crop,w,h,cell=13.5,ang=45,gam=.8):
    """newspaper dots, copied until the middle greys fall over"""
    g=cv2.cvtColor(rd(f'src/{i}.jpg'),cv2.COLOR_BGR2GRAY);x0,y0,x1,y1=[int(v*s) for v,s in zip(crop,(g.shape[1],g.shape[0])*2)];a=cv2.resize(g[y0:y1,x0:x1],(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
    lo,hi=np.percentile(a,(1.5,97));a=np.clip((a-lo)/(hi-lo),0,1)**gam;a=np.clip(a+.9*(a-blur(a,14)),0,1);a=np.clip((a-.5)*1.35+.54,0,1);s=blur(a,2.2)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);t=math.radians(ang);u=(xx*math.cos(t)+yy*math.sin(t))*2*math.pi/cell;v=(-xx*math.sin(t)+yy*math.cos(t))*2*math.pi/cell
    d=(np.cos(u)+np.cos(v))/4+.5;return np.clip(((1-s)-d)*5.5+.5,0,1)
def typ(lines,size,seed,lead=1.36,pad=26):
    f=fnt('CourierPrime-Regular',size);w=int(max(f.getlength(l) for l in lines)+2*pad);h=int(len(lines)*size*lead+2*pad);return typed(w,h,lines,size,seed,lead=lead,x0=pad,y0=pad-size*.1)
def brush(t,size,seed,wmax=None):
    f=fnt('covered-by-your-grace',size);r=np.random.default_rng(seed);w=int(f.getlength(t)*1.1+size);M=np.zeros((int(size*1.7),w),np.float32);x=size*.35
    for c in t:
        im=Image.new('L',(int(size*1.5),int(size*1.7)),0);ImageDraw.Draw(im).text((size*.3,size*.2),c,font=f,fill=255);g=cv2.dilate(np.asarray(im,np.float32)/255,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(2,size//30),)*2));A=cv2.getRotationMatrix2D((size*.6,size*.8),r.normal(0,2),r.uniform(.95,1.06));g=cv2.warpAffine(g,A,(g.shape[1],g.shape[0]));X=max(0,int(x-size*.3));s=M[:g.shape[0],X:X+g.shape[1]];np.maximum(s,g[:s.shape[0],:s.shape[1]],out=s);x+=f.getlength(c)*r.uniform(.98,1.05)
    ys,xs=np.where(M>.3);return np.pad(M[ys.min():ys.max()+1,xs.min():xs.max()+1],22)
TAB=3010
def art(doors='7pm'):
    lay(typ(['ONE NIGHT ONLY. RAIN, HAIL OR FIFTY YEAR STORM.'],62,1),1240,140,.35)
    ph=tone(46,(.0,.05,1,.945),2180,1100);lay(ph,1238,1765,-.55,clear=.8)
    lay(word('POINT',500,2120,5),1240,500,.5);lay(word('BREAK',500,2120,8),1236,1055,-.35)
    
    lay(typ(['Dinner first. Then the film.','Subs come in twos.','Masks off at the table.','You jump, you land it.','No feds. We can always tell.'],52,12),690,2745,-.8,clear=.8)
    if doors is not False:lay(brush('Doors '+doors if doors else 'Doors',250 if len(doors or '')<5 else 190,31),1790,2640,2.4)
    lay(typ(['Out the back. Come on in.','Bring a towel.'],48,33),1790,2850,.9)
    lay(brush("Surf's up. Fear stays outside.",176,3),1235,2432,.8)
    # the strip of tabs along the foot
    x0,x1=110,2370;n=8;tw=(x1-x0)/n
    global V
    for q in range(x0,x1,30):cv2.line(V,(q,TAB),(q+15,TAB),1.,3)
    for i in range(n+1):
        for q in range(TAB,3440,30):cv2.line(V,(int(x0+i*tw),q),(int(x0+i*tw),q+15),1.,3)
    for i in range(n):lay(np.rot90(typ(['SURF LESSONS','Ask for Tyler','Bring a board'],43,50+i%2,lead=1.4,pad=10)),x0+(i+.5)*tw,3226,(.4,-.3)[i%2])
    return x0,tw
def copy(V):
    """what a tired office copier does to it"""
    v=blur(V,1.5);v+=.085*noise(H,W,2.6,201)+.05*noise(H,W,6,202);m=np.clip((v-.46)*5+.5,0,1)
    solid=np.clip((blur(V,15)-.80)*5,0,1);hol=.5+.5*np.clip(noise(H,W,130,203)*.6+noise(H,W,28,204)*.35,-1,1)       # big blacks go hollow
    m*=1-solid*np.clip(.02+.17*hol*hol,0,1)-solid*.07*np.clip(noise(H,W,2.2,205),0,2)
    sp=np.zeros((H,W),np.float32);r=np.random.default_rng(9)
    for _ in range(620):cv2.circle(sp,(int(r.integers(0,W)),int(r.integers(0,H))),int(1+r.exponential(1.0)),float(r.uniform(.4,1)),-1,cv2.LINE_AA)
    for x in r.integers(150,W-150,3):L=np.clip(noise(H,1,60,int(x))[:,0]*.5+.15,0,1);sp[:,x:x+2]=np.maximum(sp[:,x:x+2],L[:,None]*.45)
    m=np.maximum(m,blur(sp,.6));xx=np.arange(W)[None,:];yy=np.arange(H)[:,None]
    e=np.exp(-(xx-40)/9.)*(xx>=40)+np.exp(-np.abs(yy-46)/6.)*.55;m=np.maximum(m,np.clip(e*(1+.5*noise(H,W,50,206)),0,1)*.85)          # lid left open
    return np.clip(m,0,1)
def sheetpaper(m,x0,tw,col=(86,158,246)):
    P=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P=1+(P/P.mean()-1)*.75;P=np.tile(P,(4,2,1))[:H,:W];xx=np.arange(W,dtype=np.float32)[None,:];yy=np.arange(H,dtype=np.float32)[:,None]
    base=np.array(col,np.float32);fade=np.clip(.40-.20*(yy/H)+.12*noise(H,W,900,301)+.05*noise(H,W,240,302),0,1)[...,None]     # sun got the top of it
    C=(base*(1-fade)+np.array([150,206,250],np.float32)*fade)*P
    # folded in four to fit a back pocket; toner cracks off along the folds
    for d,sd in((yy-1716-.004*(xx-1240)+2.0*noise(H,W,110,311),1),(xx-1262+.005*(yy-1700)+2.0*noise(H,W,110,312),2)):
        wob=1+.35*noise(H,W,70,320+sd);C*=(1-.10*np.exp(-((d-8)/8)**2)*wob+.05*np.exp(-((d+8)/9)**2))[...,None]
        c=np.exp(-(d/2.6)**2)*np.clip(noise(H,W,7,330+sd)*.9+.75,0,1)+.55*np.exp(-(d/9)**2)*(noise(H,W,5,340+sd)>1.15);m=m*(1-np.clip(c,0,1)*.85);C=C*(1-(np.clip(c,0,1)*.30)[...,None])+255*np.array([.86,.92,.97],np.float32)*(np.clip(c,0,1)*.30)[...,None]
    for (a,b,c_,e),sd in(((300,3000,900,2500),5),((1900,60,2440,520),6)):
        nx,ny=-(e-b),c_-a;L=math.hypot(nx,ny);d=((xx-a)*nx+(yy-b)*ny)/L+7*noise(H,W,120,350+sd);t=((xx-a)*(c_-a)+(yy-b)*(e-b))/L/L;w=np.exp(-((t-.5)/.33)**4);C*=(1-.055*np.exp(-((d-7)/7)**2)*w+.03*np.exp(-((d+7)/7)**2)*w)[...,None]
    ink(C,m,(34,31,33),.90)
    # edge of the sheet, one corner gone with the staple, one tab already taken
    xi=xx-(38+2*noise(H,W,300,360));xj=(W-34+2*noise(H,W,300,361))-xx;yi=yy-(36+.004*xx);yj=(H-40+.003*xx)-yy;A=np.clip(np.minimum(np.minimum(xi,xj),np.minimum(yi,yj)),0,1)
    fib=np.zeros((H,W),np.float32)
    def rip(d,seed,wd):   # d>0 is kept
        nonlocal A,fib
        d=d+13*noise(H,W,75,seed)+5*noise(H,W,17,seed+1)+1.6*noise(H,W,4,seed+2);w=wd*(1+.55*noise(H,W,60,seed+3));A=A*np.clip(d,0,1);fib=np.maximum(fib,np.clip(1-d/np.maximum(w,2),0,1)**.5*(d>0))
    rip(((xx-2140)*-.52-(yy-60)*-.85)/1.0+60,401,20)
    a,b=x0+5*tw,x0+6*tw;inx=np.minimum(xx-a,b-xx)+3*noise(H,W,30,410);iny=(yy-(TAB+16+.05*(xx-a)));d=-np.minimum(inx,iny)+0*xx;d+=3.5*noise(H,W,26,411);A=A*np.clip(d,0,1);fib=np.maximum(fib,np.clip(1-d/9,0,1)*(d>0)*(yy<TAB+60))
    C=C*(1-fib[...,None]*.85)+np.array([214,232,246],np.float32)*(fib*.85)[...,None]*P
    # staple gun: two legs, a bruise, a bit of rust
    for sx,sy,an in((150,150,.2),(2330,3340*0+2930,1.4),(175,2880,-.3)):
        c,s=math.cos(an),math.sin(an);u=(xx-sx)*c+(yy-sy)*s;v=-(xx-sx)*s+(yy-sy)*c;br=np.exp(-((u/62)**2+(v/13)**2));C*=(1-.16*br)[...,None];rust=np.clip(np.exp(-((np.abs(u)-52)/13)**2-(v/15)**2)*(.9+.5*noise(H,W,6,int(sx))),0,1);C=C*(1-rust[...,None]*np.array([.62,.45,.28],np.float32))
        hole=np.clip(4.6-np.hypot((np.abs(u)-52)*.75,v*1.0)+.8*noise(H,W,3,int(sx)+1),0,1);C=C*(1-hole[...,None])+58*hole[...,None]
    C=C*A[...,None]+255*(1-A[...,None]);return C
def credit(C,x,y,op=.95):
    t=Image.new('L',(800,40),0);ImageDraw.Draw(t).text((790,8),CREDIT,font=fnt('CourierPrime-Regular',20),fill=255,anchor='ra');q=np.asarray(t,np.float32)/255
    bg=blur((q>0).astype(np.float32),5)*2.2;y,x=int(y),int(x);S=C[y:y+40,x-800:x];b=np.clip(bg,0,1)[...,None]*.92;S[:]=S*(1-b)+30*b;S[:]=S*(1-q[...,None]*op)+238*q[...,None]*op;return C
if __name__=='__main__':
    x0,tw=art('7pm');m=copy(V);C=sheetpaper(m.copy(),x0,tw);C=credit(C,2316,2288);C+=1.3*R.normal(0,1,(H,W,1)).astype(np.float32);cv2.imwrite('out/flyer.png',np.clip(C,0,255).astype(np.uint8))
    B=np.full((H,W,3),255,np.float32);k=m.copy();k[:60]=0;k[:,:60]=0;ink(B,k,(24,22,24),1.);B=credit(B,2316,2288);cv2.imwrite('out/flyer-black.png',np.clip(B,0,255).astype(np.uint8))
