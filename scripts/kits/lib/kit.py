"""The shared kit maker: flat paper, real stills, ink, tape and pens. Each film is one script (../films/<film>.py) that draws its own pages with this.
Measures are 300 to the inch, so A4 is 2480 x 3508. Run from a work folder made by setup.sh (full/ stills, tex/ scans, fonts/).
low=True is the black only version: paper drops out to white, solid blocks become outlines, every colour prints as toner."""
import cv2,numpy as np,json,os,sys
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
T='tex/';TONER=(32,32,36);BIRO=(26,48,142);PENCIL=(74,74,80);RED=(182,30,34);FELT=(26,25,30);WHITE=(252,250,244)
rd=lambda f:cv2.imread(f,cv2.IMREAD_COLOR)
blur=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def noise(h,w,s,seed):
    n=np.random.default_rng(seed).normal(0,1,(max(2,int(h/s)+2),max(2,int(w/s)+2))).astype(np.float32);n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);return (n-n.mean())/n.std()
@lru_cache(None)
def speck(s,seed=1):return noise(4300,4300,s,seed)
@lru_cache(None)
def grain(name):
    c=rd(f'{T}{name}/{name}_2K-JPG_Color.jpg').astype(np.float32);g=(c/blur(c,60)-1).mean(2);g=np.vstack([g,g[::-1]]);g=np.hstack([g,g[:,::-1]]);return g
@lru_cache(None)
def ft(n,size,wt=None):
    f=ImageFont.truetype(f'fonts/{n}.ttf',int(size))
    if wt:f.set_variation_by_axes([wt])
    return f
def width(t,n,size,wt=None,sp=0):return ft(n,size,wt).getlength(t)+sp*max(0,len(t)-1)
def shrink(t,n,size,w,wt=None,sp=0):
    while size>14 and width(t,n,size,wt,sp)>w:size-=2 if size<90 else 4
    return int(size)
def wrap(t,n,size,w,wt=None):
    out=['']
    for a in t.split():
        b=(out[-1]+' '+a).strip()
        if width(b,n,size,wt)<=w:out[-1]=b
        else:out.append(a)
    return out
class Page:
    def __init__(s,w,h,paper=(250,248,240),seed=1,low=False,tex='Paper001',amt=.55,folds=(),mono=False):
        s.W,s.H,s.low,s.seed=w,h,low,seed;s.n=0
        G=grain(tex);y,x=seed*37%300,seed*91%300;s.g=np.tile(G,(h//G.shape[0]+2,w//G.shape[1]+2))[y:y+h,x:x+w]
        s.C=np.array(((250,250,250) if low else paper)[::-1],np.float32)*(1+s.g*amt)[...,None]
        if not low:s.C*=(1+.007*noise(h,w,700,seed+3))[...,None]
        for k,y in enumerate(folds):
            f=(np.arange(h)-y)[:,None]+.9*noise(h,w,190,seed+k);s.C*=(1-.05*np.exp(-((f-5)/5)**2)+.03*np.exp(-((f+5)/6)**2))[...,None]
    def c(s,col):return TONER if s.low else col
    def paint(s,m,col,op=.95,x=0,y=0,wear=True):
        """m: ink where 1, put down at x,y. Ink sits in the paper, so the grain shows through"""
        x,y=int(x),int(y);x0,y0,x1,y1=max(x,0),max(y,0),min(x+m.shape[1],s.W),min(y+m.shape[0],s.H)
        if x1<=x0 or y1<=y0:return
        s.n+=1;m=m[y0-y:y1-y,x0-x:x1-x]
        if wear:
            o=s.n*53%700;k=np.s_[o:o+y1-y0,o:o+x1-x0];m=m*np.clip(1+.045*speck(3)[k]-.10*(speck(2.2,2)[k]>2.2),.5,1)
        m=(np.clip(m,0,1)*op)[...,None];q=np.s_[y0:y1,x0:x1];s.C[q]=s.C[q]*(1-m)+m*np.array(col[::-1],np.float32)*(1+s.g[q]*.35)[...,None]
    def draw(s,fn,col,op=.95,soft=.8):
        im=Image.new('L',(s.W,s.H),0);fn(ImageDraw.Draw(im));b=im.getbbox()
        if not b:return
        g=max(6,int(soft*3));b=(max(b[0]-g,0),max(b[1]-g,0),min(b[2]+g,s.W),min(b[3]+g,s.H));s.paint(blur(np.asarray(im.crop(b),np.float32)/255,soft),s.c(col),op,b[0],b[1])
    def text(s,x,y,t,font,size,col=TONER,a='la',w=None,wt=None,sp=0,rot=0,op=.95):
        """returns the size used. w shrinks it to fit"""
        if w:size=shrink(t,font,size,w,wt,sp)
        f=ft(font,size,wt);W=int(width(t,font,size,wt,sp)+size);H=int(size*3.2);im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);xx=size*.5;b=size*1.5
        v={'a':'a','m':'m','s':'s','d':'d'}[a[1]]
        if sp:
            for c in t:d.text((xx,b),c,font=f,fill=255,anchor='l'+v);xx+=f.getlength(c)+sp
        else:d.text((xx,b),t,font=f,fill=255,anchor='l'+v)
        m=blur(np.asarray(im,np.float32)/255,.8 if size>30 else .55);tw=width(t,font,size,wt,sp);ax=size*.5+{'l':0,'m':tw/2,'r':tw}[a[0]]
        if rot:
            D=int(np.hypot(W,H))+8;M=cv2.getRotationMatrix2D((ax,b),rot,1);M[:,2]+=(D-ax,D-b);m=cv2.warpAffine(m,M,(2*D,2*D));s.paint(m,s.c(col),op,x-D,y-D)
        else:s.paint(m,s.c(col),op,x-ax,y-b)
        return size
    def para(s,x,y,t,font,size,w,col=TONER,lead=1.3,a='l',wt=None):
        L=t if isinstance(t,list) else wrap(t,font,size,w,wt)
        for i,l in enumerate(L):s.text(x,y+i*size*lead,l,font,size,col,a+'a',wt=wt)
        return y+len(L)*size*lead
    def block(s,x0,y0,x1,y1,col,r=0,op=.95,low=7):
        """a solid block of colour. On the black only version just its outline prints (low=0: nothing)"""
        x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
        if s.low:
            if low:s.draw(lambda d:d.rounded_rectangle((x0,y0,x1,y1),r,outline=255,width=low),TONER)
        else:s.draw(lambda d:d.rounded_rectangle((x0,y0,x1,y1),r,fill=255),col,op)
    def box(s,x0,y0,x1,y1,col=TONER,w=5,r=0):s.draw(lambda d:d.rounded_rectangle((x0,y0,x1,y1),r,outline=255,width=w),col)
    def lines(s,L,col=TONER,w=4):s.draw(lambda d:[d.line(tuple(map(int,l)),fill=255,width=w) for l in L],col)
    def on(s,light,dark=TONER):return dark if s.low else light          # lettering that sits on a block
    def place(s,I,A,cx,cy,rot=0,shadow=.36,sp=6):
        h,w=I.shape[:2];D=int(np.hypot(w,h)/2)+30;M=cv2.getRotationMatrix2D((w/2,h/2),rot,1);M[0,2]+=D-w/2;M[1,2]+=D-h/2
        f=lambda a:cv2.warpAffine(a,M,(2*D,2*D),flags=cv2.INTER_CUBIC);a=np.clip(f(A.astype(np.float32)),0,1);i=f((I*A[...,None]).astype(np.float32));x,y=int(cx-D),int(cy-D)
        x0,y0,x1,y1=max(x,0),max(y,0),min(x+2*D,s.W),min(y+2*D,s.H);k=np.s_[y0-y:y1-y,x0-x:x1-x];q=np.s_[y0:y1,x0:x1];C=s.C[q]
        if shadow:sh=np.maximum(blur(np.roll(a,(3,3),(0,1)),sp)*shadow,blur(a,1.6)*.32);C=C*(1-sh*(1-a))[k][...,None]
        s.C[q]=C*(1-a[k])[...,None]+i[k]
    def still(s,i,crop,w,h,gain=1.,seed=1,sat=.9,credit=True,fade=.05):
        g=rd(f'full/{i}.jpg');x0,y0,x1,y1=[int(v*k) for v,k in zip(crop,(g.shape[1],g.shape[0])*2)];g=g[y0:y1,x0:x1];ch,cw=g.shape[:2]
        if cw/ch>w/h:n=int(ch*w/h);o=(cw-n)//2;g=g[:,o:o+n]
        else:n=int(cw*h/w);o=(ch-n)//2;g=g[o:o+n]
        a=cv2.resize(g,(w,h),interpolation=cv2.INTER_AREA if g.shape[1]>w else cv2.INTER_CUBIC).astype(np.float32)/255;a=np.clip(a*gain,0,1);l=a.mean(2,keepdims=True);a=l+(a-l)*sat;a=fade+(.94-fade)*a**.96
        a+=(.55*noise(h,w,1.8,seed)+.45*noise(h,w,3.4,seed+1))[...,None]*.02
        if credit:
            z=20 if w>1500 else 17 if w>900 else 13;t=s.CREDIT if width(s.CREDIT,'CourierPrime-Regular',z)<w-24 else s.CREDIT.split('.')[0]+'. TMDB.'
            im=Image.new('L',(w,34),0);ImageDraw.Draw(im).text((w-12,16),t,font=ft('CourierPrime-Regular',z),fill=255,anchor='rm');q=np.asarray(im,np.float32)/255;b=a[h-36:h-2];b[:]=b*(1-.6*np.clip(blur(q,5)*2.4,0,1))[...,None];q=q[...,None]*.85;b[:]=b*(1-q)+.95*q
        return np.clip(a,0,1)*255
    def photo(s,i,crop,w,h,cx,cy,rot=0,gain=1.,border=40,seed=None,tapes=(),credit=True,sat=.88):
        """a matte photo print with a white border, taped down. tapes: (corner x, corner y, turn) from the middle, -1 to 1"""
        seed=seed or int(cx+cy)%997;a=s.still(i,crop,w,h,gain,seed,sat,credit)/255;bd=border;P=np.ones((h+2*bd,w+2*bd,3),np.float32)*np.array([.93,.95,.955],np.float32);P+=.006*noise(*P.shape[:2],2.2,seed+5)[...,None];P[bd:bd+h,bd:bd+w]=a
        q=lambda f,k:cv2.resize(cv2.cvtColor(rd(T+f),cv2.COLOR_BGR2GRAY),(P.shape[1],P.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255*k
        P=P+q('Scratches003/Scratches003_2K-JPG_Opacity.jpg',.045)*(P<.8);hh,ww=P.shape[:2];yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32);d=np.minimum.reduce([xx,yy,ww-1-xx,hh-1-yy]);P=P-(.06*np.exp(-d/5))[...,None]
        s.place(np.clip(P,0,1)*255,np.ones((hh,ww),np.float32),cx,cy,rot)
        for k,(u,v,r) in enumerate(tapes):
            an=np.radians(-rot);dx,dy=u*ww/2,v*hh/2;s.tape(cx+dx*np.cos(an)-dy*np.sin(an),cy+dx*np.sin(an)+dy*np.cos(an),r,seed+k)
    def cut(s,i,crop,w,h,cx,cy,mask,rot=0,gain=1.,sat=.9,credit=False,shadow=0):
        """a still in any shape. mask(d,w,h) draws the shape in white"""
        m=Image.new('L',(w*2,h*2),0);mask(ImageDraw.Draw(m),w*2,h*2);A=np.asarray(m.resize((w,h),Image.LANCZOS),np.float32)/255;s.place(s.still(i,crop,w,h,gain,int(cx+cy)%991+3,sat,credit),A,cx,cy,rot,shadow)
    def cut_dot(s,x,y,r,fill,edge=TONER,w=6):
        """a round spot with an outline, for scores"""
        if not s.low:s.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),fill=255),fill,1.)
        else:q=s.C[int(y-r):int(y+r),int(x-r):int(x+r)];yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]];q[np.hypot(xx-r,yy-r)<r]=250
        s.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=w),edge)
    def bleed(s,i,crop,x,y,w,h,gain=1.,sat=.95,credit=True):
        """a still printed straight onto the sheet"""
        a=s.still(i,crop,int(w),int(h),gain,int(x+y)%997+7,sat,credit,.035);s.C[int(y):int(y+h),int(x):int(x+w)]=a*(1+s.g[int(y):int(y+h),int(x):int(x+w)]*.3)[...,None]
    def tape(s,cx,cy,rot,k=0,L=270,wd=124):
        i,a=TAPE[k%len(TAPE)];z=wd/i.shape[1];i=cv2.resize(i,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC);a=cv2.resize(a,(i.shape[1],i.shape[0]))
        if L<i.shape[0]:q=L//2;i=np.vstack([i[:q],i[-(L-q):]]);a=np.vstack([a[:q],a[-(L-q):]])
        m=i.mean((0,1));g=(i/np.maximum(m,1)).mean(2,keepdims=True);j=np.clip(.55*i/m+.45*g,0,1.25)*np.array([143,186,212],np.float32);s.place(np.clip(j,0,255),a*.9,cx,cy,rot,.3,4)
    def hand(s,x,y,t,font='ReenieBeanie',size=100,col=BIRO,rot=0,seed=0,w=None,a='l',op=.93,bold=0):
        """pen on paper. y is the line the writing sits on"""
        if w:size=shrink(t,font,size,w/1.05)
        r=np.random.default_rng(seed+len(t)*7+int(x));f=ft(font,size);tw=f.getlength(t)*1.03;W=int(tw+size*2);H=int(size*2.6);M=np.zeros((H,W),np.float32);xx=size*.6;yw=0;b=size*1.55
        for c in t:
            im=Image.new('L',(int(size*2),int(size*2.6)),0);ImageDraw.Draw(im).text((size*.5,b),c,font=f,fill=255,anchor='ls');g=np.asarray(im,np.float32)/255
            if bold:g=cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(bold,bold)))
            q=cv2.getRotationMatrix2D((size*.8,b-size*.3),r.normal(0,2.2),r.uniform(.95,1.07));g=cv2.warpAffine(g,q,(g.shape[1],g.shape[0]));yw=yw*.7+r.normal(0,size*.018);X=int(xx-size*.5);Y=int(yw)
            z=M[max(Y,0):max(Y,0)+g.shape[0],max(X,0):X+g.shape[1]];np.maximum(z,g[:z.shape[0],max(-X,0):max(-X,0)+z.shape[1]]*r.uniform(.86,1),out=z);xx+=f.getlength(c)*r.uniform(.97,1.06)
        m=np.clip(blur(M,1.)*1.5-.18,0,1);ax=size*.6+{'l':0,'m':tw/2,'r':tw}[a]
        D=int(np.hypot(W,H))+8;A=cv2.getRotationMatrix2D((ax,b),rot,1);A[:,2]+=(D-ax,D-b);m=cv2.warpAffine(m,A,(2*D,2*D));c=(PENCIL if col==PENCIL else TONER) if s.low else col;s.paint(m,c,op,x-D,y-D);return size
    def strike(s,P,col=BIRO,wd=9):
        P=np.array(P,np.float32);t=np.linspace(0,len(P)-1,200);q=np.stack([np.interp(t,range(len(P)),P[:,i]) for i in(0,1)],1);q=np.stack([blur(q[:,i:i+1].copy(),6)[:,0] for i in(0,1)],1);s.draw(lambda d:d.line([tuple(v) for v in q],fill=255,width=wd),col,.92,1.1)
    def stamp(s,t,cx,cy,rot=-4,size=100,col=RED,font='Oswald',wt=600,op=.82,frame=True):
        f=ft(font,size,wt);w=int(f.getlength(t))+90;h=int(size*1.42);im=Image.new('L',(w+20,h+20),0);d=ImageDraw.Draw(im)
        if frame:d.rounded_rectangle((10,10,w+8,h+8),12,outline=255,width=max(6,size//13))
        d.text((w/2+10,h/2+10),t,font=f,fill=255,anchor='mm');m=np.asarray(im,np.float32)/255;hh,ww=m.shape;k=s.n+31
        m=np.clip(blur(m,1.2)*1.3-.1,0,1)*np.clip(1.+.22*noise(hh,ww,5,k)+.28*noise(hh,ww,60,k+1)-.22*(noise(hh,ww,2.4,k+2)>1.2),.12,1);D=int(np.hypot(ww,hh)/2)+6;A=cv2.getRotationMatrix2D((ww/2,hh/2),rot,1);A[:,2]+=(D-ww/2,D-hh/2);s.paint(cv2.warpAffine(m,A,(2*D,2*D)),s.c(col),op,cx-D,cy-D,False)
    def slip(s,cx,cy,w,h,rot,paper,fn,seed=5,torn=False):
        """a smaller bit of paper laid on this one. fn(p) writes on it"""
        p=Page(w,h,paper,seed,s.low);p.CREDIT=s.CREDIT;fn(p);A=np.ones((h,w),np.float32)
        if torn:e=10+7*noise(1,w,34,seed)[0]+3*noise(1,w,6,seed+1)[0];A=np.clip(np.arange(h)[:,None]-e[None],0,1).astype(np.float32)
        s.place(np.clip(p.C,0,255),A,cx,cy,rot,.34,6)
        if s.low:                                        # white paper on white paper: give it an edge
            q=np.array([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]);an=np.radians(-rot);R=np.array([[np.cos(an),-np.sin(an)],[np.sin(an),np.cos(an)]]);z=[tuple(v+(cx,cy)) for v in q@R.T];s.draw(lambda d:d.line(z+z[:1],fill=255,width=3),(90,90,90),.6)
    def out(s,name):
        C=s.C+1.3*np.random.default_rng(5).normal(0,1,(s.H,s.W,1)).astype(np.float32)
        if s.low:g=C.mean(2);g=np.clip((g-20)/(228-20),0,1)*255;C=np.dstack([g]*3)
        os.makedirs('out',exist_ok=True);o=np.clip(C,0,255).astype(np.uint8);cv2.imwrite(f'out/{name}.png',o,[cv2.IMWRITE_PNG_COMPRESSION,1]);return o
def _tapes():
    C=rd(T+'Tape005/Tape005_2K-JPG_Color.jpg').astype(np.float32);O=cv2.cvtColor(rd(T+'Tape005/Tape005_2K-JPG_Opacity.jpg'),cv2.COLOR_BGR2GRAY).astype(np.float32)/255;n,_,st,_=cv2.connectedComponentsWithStats((O>.5).astype(np.uint8))
    return [(C[y-3:y+h+3,x-3:x+w+3],O[y-3:y+h+3,x-3:x+w+3]) for x,y,w,h,a in st[1:n] if a>20000][4:7]
TAPE=_tapes()
# ---------- the parts every kit has, whatever it looks like ----------
CW,CH=1180,1090;F=CH//2;X0,Y0=60,70
NAMES=['Josh','Priya','Alexandra','Jordan','Sam','Leo']
def star(d,x,y,r,n=8,k=.16,fill=255,rot=0):
    """an atomic star, the sort on a bowling alley wall"""
    P=[]
    for i in range(2*n):a=np.pi*i/n+rot;q=r*(1 if i%4==0 else .56 if i%2==0 else k);P.append((x+q*np.sin(a),y-q*np.cos(a)))
    d.polygon(P,fill=fill)
def hazard(d,x0,y0,x1,y1,s=60):
    im=Image.new('L',(int(x1-x0),int(y1-y0)),0);q=ImageDraw.Draw(im);h=y1-y0
    for x in range(-int(h)-2*s,int(x1-x0)+2*s,2*s):q.polygon([(x,h),(x+h,0),(x+h+s,0),(x+s,h)],fill=255)
    d.bitmap((x0,y0),im,fill=255)
def place_page(film,front,back,low,live=True):
    """six fold over cards to an A4. front(p,k,c) and back(p,k,c) draw one face each. film.NAME says where the live name goes"""
    pg=Page(2480,3508,(255,255,255),3,True);pg.C[:]=255
    for k,c in enumerate(film.CAST):
        a=Page(CW,F,film.stock(k),20+k,low);a.CREDIT=film.SHORT;front(a,k,c)
        if live:name(a,film.NAME,NAMES[k],k)
        b=Page(CW,F,film.stock(k),20+k,low);b.CREDIT=film.SHORT;back(b,k,c);x,y=X0+k%2*CW,Y0+k//2*CH;pg.C[y:y+F,x:x+CW]=b.C[::-1,::-1];pg.C[y+F:y+CH,x:x+CW]=a.C
    g=(120,120,120);L=[]
    for x in(X0,X0+CW,X0+2*CW-1):L+=[(x,y,x,y+17) for y in range(Y0,Y0+3*CH,34)]
    for q in range(4):L+=[(x,Y0+q*CH,x+17,Y0+q*CH) for x in range(X0,X0+2*CW,34)]
    for q in range(3):L+=[(x,Y0+q*CH+F,x+4,Y0+q*CH+F) for x in range(X0,X0+2*CW,16)]
    pg.low=False;pg.lines(L,g,2);pg.text(1240,Y0+3*CH+50,'Cut the dashes, fold the dots. The photo faces the table, the secret job faces the guest.','CourierPrime-Regular',28,(90,90,90),'ma');pg.low=low;pg.out('place-black' if low else 'place')
def name(p,n,t,k):p.hand(n['x'],n['y'],t,'covered-by-your-grace',n.get('s',124),FELT,n.get('rot',(-2,1,-1.5,-2,1.5,-2)[k]),500+k,n['w'],n.get('a','l'),bold=4)
def job(p,c,x,y,w,size=54,font='CourierPrime-Regular',col=TONER,lead=1.34,rows=4):
    while len(wrap(c['job'],font,size,w))>rows:size-=1
    p.para(x,y,c['job'],font,size,w,col,lead)
GW,GH=1660,2380;GX=(62,1786)
def game_page(film,card,low,live=True,v=0):
    """a game card each, two to a landscape A4. card(p,n) draws one. film.DISH says where the two dishes go"""
    pg=Page(3508,2480,(255,255,255),3,True);pg.C[:]=255
    for n in(0,1):
        p=Page(GW,GH,film.GSTOCK[n],40+n,low);p.CREDIT=film.CREDIT;card(p,n+2*v)
        if live:
            for i in(0,1):d=film.DISH;p.text(d['x'],d['y'][i],('Dish number one','Dish number two')[i],'CourierPrime-Bold',d['s'],a='ls',w=d['w'])
        pg.C[50:50+GH,GX[n]:GX[n]+GW]=p.C
    pg.low=False;pg.lines([(1754,y,1754,y+17) for y in range(0,2480,34)],(150,150,150),2);pg.low=low;pg.out('game'+(str(v+1) if v else '')+('-black' if low else ''))
def rate(p,film,x1,step,size=54,font='Oswald',col=TONER):
    d=film.DISH
    for i in(0,1):
        for q in range(5):p.text(x1-(4-q)*step,d['y'][i]-size*.3,str(q+1),font,size,col,'mm')
IW,IH=1080,1920
def invites(film,draw):
    """six phone invites. draw(k) gives the page with nothing written on it, film.FIELDS says where the kit writes"""
    S=Image.new('RGB',(3*560+40,2*990+40),'white')
    for k in range(6):
        p=draw(k);o=np.clip(p.C,0,255).astype(np.uint8);cv2.imwrite(f'out/invite-bg-{k}.png',o)
        for n,t in(('guest',NAMES[k]),('host','Josh'),('day','Sat 16 Jan'),('time','7pm')):
            f=film.FIELDS[n];p.hand(f['x'],f['y'],t,{'felt':'covered-by-your-grace','bob':'ReenieBeanie'}[f.get('f','bob')],f['s'],tuple(f.get('col',BIRO)),f.get('rot',.6),30+k,f['w'],f.get('a','l'),bold=4 if f.get('f')=='felt' else 0)
        S.paste(Image.fromarray(np.clip(p.C,0,255).astype(np.uint8)[...,::-1]).resize((540,960),Image.LANCZOS),(30+k%3*560,30+k//3*990))
    S.save('out/invites.png')
def run(M):
    """python3 <film>.py, or name the pieces: door show place game invite"""
    for a in sys.argv[1:] or ['door','show','place','game','invite']:
        if a=='invite':invites(M,M.invite);continue
        for low in(False,True):
            if a=='place':place_page(M,M.front,M.back,low)
            elif a=='game':[game_page(M,M.card,low,v=v) for v in range(getattr(M,'GAMES',1))]
            else:getattr(M,a)(low)
def face(f,a=1.):
    """a crop with a face in the middle of it. f: (x, y, height) as shares of a 16 by 9 still. a: width over height of the frame it goes in"""
    x,y,h=f;w=h*a*.5625
    if w>1:h/=w;w=1.
    x0=min(max(x-w/2,0),1-w);y0=min(max(y-h/2,0),1-h);return (x0,y0,x0+w,y0+h)
def poly(p,P,col,op=1.,edge=6,line=None):
    """a filled shape. On the black only version just its outline prints"""
    P=[tuple(q) for q in P]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),col,op)
    if p.low or line:p.draw(lambda d:d.line(P+P[:1],fill=255,width=edge,joint='curve'),line or TONER)
def path(p,P,col,w=5,dash=0):
    """a line through points. dash: dash length in points along the path"""
    P=np.array(P,np.float32)
    if not dash:p.draw(lambda d:d.line([tuple(q) for q in P],fill=255,width=w,joint='curve'),col);return
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];g=lambda t:(float(np.interp(t,s,P[:,0])),float(np.interp(t,s,P[:,1])))
    p.draw(lambda d:[d.line([g(t),g(t+dash*.3),g(t+dash*.6)],fill=255,width=w) for t in np.arange(0,s[-1],dash)],col)
def the(n):return n.replace('The ','the ',1) if n.startswith('The ') else n

def wipe(p,x0,y0,x1,y1):
    """black only version: clear what is underneath before something sits on top"""
    if p.low:p.C[int(max(y0,0)):int(y1),int(max(x0,0)):int(x1)]=250
def coffee(p,x,y,r,col=(120,74,34),seed=1):
    """a cup ring on the paper, uneven like a real one. Left off the black only version"""
    if p.low:return
    n=int(r*2.6);yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-n/2;d=np.hypot(xx,yy)+4*noise(n,n,60,seed);m=.42*np.exp(-((d-r)/7)**2)+.16*np.exp(-((d-r+16)/14)**2);m*=np.clip(.75+.4*noise(n,n,110,seed+1),0,1.4);p.paint(np.clip(m,0,1),col,.8,x-n/2,y-n/2,False)
def smudge(p,x,y,w,h,col=(40,34,30),seed=1,op=.4):
    """a greasy thumb mark or rubbed dirt. Left off the black only version"""
    if p.low:return
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2;m=np.clip(1-d,0,1)*np.clip(.6+.10*noise(h,w,5,seed)+.22*noise(h,w,90,seed+2),0,1);p.paint(m,col,op,x-w/2,y-h/2,False)
def ogee(w,h,x=0,y=0,k=.42,n=26):
    """a pointed onion arch, as points"""
    B=lambda t,a,b,c,d:(1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
    L=[(B(t,0,0,.42*w,.5*w),B(t,k*h,.4*k*h,.4*k*h,0)) for t in np.linspace(0,1,n)];R=[(w-a,b) for a,b in L[::-1]];return [(x+a,y+b) for a,b in [(0,h)]+L+R[1:]+[(w,h)]]
def sketch(p,P,col,w=6,seed=1,close=False,amp=3.):
    """a line drawn by hand: two loose passes over the same points"""
    P=[tuple(q) for q in P]+([tuple(P[0])] if close else []);P=np.array(P,np.float32);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(4,int(s[-1]/16));t=np.linspace(0,s[-1],n);r=np.random.default_rng(abs(int(seed)))
    for k in(0,1):
        j=np.stack([np.interp(t,s,P[:,i])+np.interp(t,np.linspace(0,s[-1],max(3,n//7)),r.normal(0,amp,max(3,n//7))) for i in(0,1)],1);p.draw(lambda d:d.line([tuple(q) for q in j],fill=255,width=w if not k else max(2,w-2),joint='curve'),col,.9-.35*k,1.1)
def ring(x,y,rx,ry=None,a=0,b=360,n=48):
    """points round an ellipse, in degrees"""
    ry=ry or rx;return [(x+rx*np.cos(np.radians(q)),y+ry*np.sin(np.radians(q))) for q in np.linspace(a,b,n)]
def crop(c,a,inv=False):
    """the part of a still a seat uses. box: the part itself, f: a face to go round, fi: a face crop for the invite only"""
    return c['box'] if 'box' in c else face(c.get('fi',c['f']) if inv else c['f'],a)
def tone(p,m,x=0,y=0):
    """darken or lighten a patch of the sheet: m is a multiplier the size of the patch. Left off the black only version"""
    if p.low:return
    x,y=int(x),int(y);h,w=m.shape;x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,p.W),min(y+h,p.H);p.C[y0:y1,x0:x1]*=m[y0-y:y1-y,x0-x:x1-x][...,None]
def ball(p,x,y,r,col):
    """a glass ball: dark rim, light through the far side, one window of light"""
    if p.low:p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=5),TONER);return
    n=int(r*2)+8;yy,xx=(np.mgrid[0:n,0:n].astype(np.float32)-n/2)/r;d=np.hypot(xx,yy);A=np.clip((1-d)*r/1.5,0,1);L=.42+.55*np.clip(1-np.hypot(xx-.22,yy-.3)/1.05,0,1)**1.1;I=L[...,None]*np.array(col[::-1],np.float32)
    h=np.exp(-(((xx+.34)/.2)**2+((yy+.42)/.14)**2)**1.5);I=I*(1-h[...,None]*.85)+255*h[...,None]*.85;I=I*(1-.5*np.clip((d-.82)/.18,0,1))[...,None];p.place(np.clip(I,0,255),A,x,y,0,.4,8)

def streak(h,w,seed=1,fine=3,long=16,vert=True):
    """long soft lines, the way wood grain or brushed metal runs"""
    a,b=(h,w) if vert else (w,h);n=cv2.resize(noise(max(4,a//long),b,fine,seed),(b,a),interpolation=cv2.INTER_CUBIC);return n if vert else n.T
def wood(p,x0,y0,x1,y1,col,n=5,vert=True,seed=1,k=.05):
    """boards side by side. The black only version leaves the gaps out, they would cut through the words"""
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1));p.block(x0,y0,x1,y1,col,0,1.,6);W=(x1-x0) if vert else (y1-y0)
    for i in range(n):
        a,b=int(W*i/n),int(W*(i+1)/n);X0,Y0,X1,Y1=(x0+a,y0,x0+b,y1) if vert else (x0,y0+a,x1,y0+b);r=np.random.default_rng(seed*31+i)
        tone(p,(r.uniform(.9,1.08)+k*streak(Y1-Y0,X1-X0,seed*17+i,7,22,vert)+k*.6*streak(Y1-Y0,X1-X0,seed*19+i,2.4,30,vert)).astype(np.float32),X0,Y0)
        if i:
            L=(X0,Y0,X0,Y1) if vert else (X0,Y0,X1,Y0)
            if not p.low:p.draw(lambda d:d.line(L,fill=255,width=9),(20,12,8),.7,2.2)
def splat(p,x,y,r,col,seed=1,drops=9):
    """a thrown blob of something, with flecks round it and a wet shine"""
    g=np.random.default_rng(seed);n=90;a=np.linspace(0,2*np.pi,n,False);q=np.ones(n)
    for _ in range(9):q+=g.uniform(.12,.5)*np.exp(-((np.angle(np.exp(1j*(a-g.uniform(0,6.28)))))/g.uniform(.07,.16))**2)
    q*=r*.72;P=[(x+v*np.cos(t),y+v*np.sin(t)) for v,t in zip(q,a)];poly(p,P,col,1.,6)
    for _ in range(drops):
        t=g.uniform(0,6.28);d=r*g.uniform(1.15,1.75);z=r*g.uniform(.03,.11);X,Y=x+d*np.cos(t),y+d*np.sin(t)
        if p.low:p.draw(lambda D:D.ellipse((X-z,Y-z,X+z,Y+z),outline=255,width=4),TONER)
        else:p.draw(lambda D:D.ellipse((X-z,Y-z,X+z,Y+z),fill=255),col,1.)
    if not p.low:p.draw(lambda d:d.arc((x-r*.56,y-r*.56,x+r*.56,y+r*.56),195,265,fill=255,width=max(6,int(r*.07))),tuple(min(255,int(v+70)) for v in col),.75,3)
def shade(p,x0,y0,x1,y1,k=.3,ang=90):
    """light to dark across a patch. ang 0: left to right, 90: top to bottom"""
    h,w=int(y1-y0),int(x1-x0);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);t=(xx/w) if ang==0 else (yy/h);tone(p,1+k/2-k*t,x0,y0)
def tube(p,x0,y0,x1,y1,k=.45,ang=0):
    """round a flat strip off: light down the middle, dark at the edges"""
    h,w=int(y1-y0),int(x1-x0);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);t=(xx/w if ang==0 else yy/h);tone(p,(1.12-k*(2*t-.85)**2),x0,y0)
def inside(p,P,soft=3):
    """a mask of a shape, the size of its own box: (mask, x, y)"""
    P=np.array(P,np.float32);x,y=int(P[:,0].min())-8,int(P[:,1].min())-8;w,h=int(P[:,0].max())-x+8,int(P[:,1].max())-y+8;im=Image.new('L',(w,h),0);ImageDraw.Draw(im).polygon([(a-x,b-y) for a,b in P],fill=255);return blur(np.asarray(im,np.float32)/255,soft),x,y
def puff(p,P,k=.5,grain=.02,seed=1,bias=(-.16,-.2)):
    """make a flat shape look full and round: lighter toward the top left, darker at the edge. Only inside the shape"""
    if p.low:return
    m,x,y=inside(p,P);h,w=m.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=((xx/w-.5-bias[0])**2+(yy/h-.5-bias[1])**2)*2;e=blur(m,max(6,min(h,w)*.07));t=1.14-k*d-.3*np.clip(1-e*1.25+.2,0,1)+grain*noise(h,w,5,seed)+grain*noise(h,w,60,seed+1);tone(p,(1+(t-1)*m).astype(np.float32),x,y)
def curve(P,n=14,close=False):
    """a smooth line through points"""
    P=[tuple(q) for q in P];Q=[P[-1]]+P+[P[0],P[1]] if close else [P[0]]+P+[P[-1]];O=[];Q=np.array(Q,np.float32)
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,False):a,b,c,d=Q[i-1:i+3];O.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return O+([O[0]] if close else [tuple(Q[-2])])
def clear(p,P):
    """black only version: blank out a shape before it is drawn, so what is behind does not show through"""
    if p.low:
        m,x,y=inside(p,P,1);h,w=m.shape;x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,p.W),min(y+h,p.H);q=p.C[y0:y1,x0:x1];q[m[y0-y:y1-y,x0-x:x1-x]>.5]=250
def grad(p,x0,y0,x1,y1,stops,op=1.):
    """a smooth run of colours top to bottom: stops [(0..1, colour)]. Left off the black only version"""
    if p.low:return
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1));t=np.linspace(0,1,y1-y0);a=np.array([s[0] for s in stops]);c=np.array([s[1] for s in stops],np.float32)
    I=np.stack([np.interp(t,a,c[:,i]) for i in(2,1,0)],1)[:,None].astype(np.float32);q=np.s_[y0:y1,x0:x1];p.C[q]=p.C[q]*(1-op)+op*I*(1+p.g[q]*.3)[...,None]
def neon(p,x,y,t,font,size,col,a='ms',w=None,wt=None,rot=0,glow=1.):
    """a lit tube in the shape of letters: wide glow, colour, pale core. Plain letters on the black only version"""
    if w:size=shrink(t,font,size,w,wt)
    if p.low:return p.text(x,y,t,font,size,TONER,a,None,wt,0,rot)
    f=ft(font,size,wt);g=int(size*.7);W=int(f.getlength(t))+2*g;H=int(size*1.5)+2*g;im=Image.new('L',(W,H),0);ImageDraw.Draw(im).text((g,g+size*1.1),t,font=f,fill=255,anchor='ls');m=np.asarray(im,np.float32)/255
    L=[(blur(m,size*.22)*.75*glow,col),(blur(m,size*.07)*.8*glow,col),(blur(m,1.2),col),(blur(cv2.erode(m,np.ones((max(3,int(size*.035)),)*2)),2.2)*.9,tuple(int(v+(255-v)*.82) for v in col))]
    ax=g+{'l':0,'m':f.getlength(t)/2,'r':f.getlength(t)}[a[0]];ay=g+size*1.1;D=int(np.hypot(W,H))+4;M=cv2.getRotationMatrix2D((ax,ay),rot,1);M[:,2]+=(D-ax,D-ay)
    for k,(z,c) in enumerate(L):p.paint(np.clip(cv2.warpAffine(z,M,(2*D,2*D)),0,1),c,1.,x-D,y-D,False)
    return size
def slime(p,P,col=(238,70,150),seed=1,edge=(150,20,86)):
    """wet slime: a smooth blob, dark at the rim, with runs of light on it"""
    P=curve(P,10,True);clear(p,P);poly(p,P,col,1.,6)
    if p.low:return
    m,x,y=inside(p,P,2);h,w=m.shape;e=blur(m,24);d=np.clip(1-e,0,1)*m;p.paint(d*1.1,edge,.75,x,y,False);hi=np.roll(blur(m,13),(16,10),(0,1));r=np.clip((m-hi),0,1)*m;p.paint(np.clip(blur(r,5)*1.5-.25,0,1),(255,214,236),.9,x,y,False)
    n=np.clip(noise(h,w,70,seed)-1.1,0,1)*blur(m,3)*np.clip(e*2-1.3,0,1);p.paint(np.clip(n*1.5,0,1),(255,190,222),.6,x,y,False)
def jag(x0,y0,x1,y1,amp=14,step=26,seed=1):
    """points from one place to another with a torn, uneven line"""
    r=np.random.default_rng(seed);n=max(2,int(np.hypot(x1-x0,y1-y0)/step));t=np.linspace(0,1,n+1);nx,ny=-(y1-y0),(x1-x0);L=np.hypot(nx,ny) or 1;j=r.uniform(-amp,amp,n+1);j[0]=j[-1]=0
    return [(x0+(x1-x0)*a+nx/L*b,y0+(y1-y0)*a+ny/L*b) for a,b in zip(t,j)]
