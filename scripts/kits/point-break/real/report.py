"""Undercover report: the game card. An office form copied from a copy. Toner only, two to a landscape A4."""
import flyer
from flyer import *
CW,CH=1660,2380;flyer.W,flyer.H=CW,CH
def osw(size,wt=600):
    f=fnt('Oswald',size);f.set_variation_by_axes([wt]);return f
SCENES=['Johnny meets Pappas at the pool','Tyler drags Johnny out of the surf','The raid on the wrong house','Pappas puts in a lunch order','The whole crew goes skydiving','Johnny jumps with no parachute'];ORDER=[3,5,0,2,4,1]
SPOT=[('Petrol pump used','as a flamethrower'),('Football','on the beach'),('Surfing','in the dark'),('A dog','gets thrown'),('A bow tie',),('Pappas reads','the comics'),('Someone shoots','at the sky'),('Bodhi talks','about the storm'),('A badge','hits the water')]
def form(rate=('Subs','Banana split')):
    flyer.V=np.zeros((CH,CW),np.float32);im=Image.new('L',(CW,CH),0);d=ImageDraw.Draw(im);X0,X1=128,1572
    T_=lambda t,x,y,s,wt=600,fill=255,an='la':d.text((x,y),t,font=osw(s,wt),fill=fill,anchor=an)
    bx=lambda x0,y0,x1,y1,w=4:d.rectangle((x0,y0,x1,y1),outline=255,width=w)
    d.rectangle((X0,92,X1,214),fill=255);T_('UNDERCOVER REPORT',X0+26,153,88,700,0,'lm');T_('PAGE 1 OF 1',X1-26,130,26,500,0,'rm');T_('FORM 1991',X1-26,176,26,500,0,'rm')
    bx(X0,214,X1,330);d.line((X0+722,214,X0+722,330),fill=255,width=4);T_('AGENT',X0+14,222,23,500);T_('COVER STORY',X0+736,222,23,500)
    def head(n,t,y,note):
        d.rectangle((X0,y,X0+56,y+56),fill=255);T_(str(n),X0+28,y+27,40,700,0,'mm');T_(t,X0+76,y+28,44,650,255,'lm');NOTE.append((note,y))
    NOTE=[];head(1,'NAME THE SUSPECTS',368,'Masks count.')
    mw,mg=340,28;boxes=[(X0+k*(mw+mg),444) for k in range(4)]
    for k,(x,y) in enumerate(boxes):bx(x-3,y-3,x+mw+2,y+292,5);d.line((x,y+366,x+mw,y+366),fill=255,width=4)
    head(2,'WHAT HAPPENED FIRST?',856,'Number these 1 to 6.')
    for q in range(6):y=934+q*66;bx(X0,y,X0+50,y+50,4);d.line((X0+70,y+57,X1,y+57),fill=255,width=2)
    head(3,'DID YOU SEE IT?',1368,'Cross them off as they happen.');gx=(X1-X0)/3
    for a in range(4):d.line((X0,1444+a*138,X1,1444+a*138),fill=255,width=5);d.line((X0+a*gx,1444,X0+a*gx,1444+414),fill=255,width=5)
    head(4,'DAMAGE REPORT',1934,'Out of 10.')
    bx(X0,2010,X1,2106);d.line((X0+722,2010,X0+722,2106),fill=255,width=4)
    for x in(X0+722-190,X1-190):d.line((x,2010,x,2106),fill=255,width=3)
    d.line((X0+640,2196,X1,2196),fill=255,width=4)
    base=np.asarray(im,np.float32)/255;flyer.lay(base,CW/2,CH/2)
    ty=lambda t,x,y,s,sd:(lambda a:flyer.lay(a,x+a.shape[1]/2-26,y+a.shape[0]/2-26))(np.clip(cv2.dilate(typ(t,s,sd),np.ones((2,2)))*1.7,0,1))
    for i,(t,y) in enumerate(NOTE):w=fnt('CourierPrime-Regular',34).getlength(t);ty([t],X1-w,y+10,34,60+i)
    for q,s in enumerate(ORDER):ty([SCENES[s]],X0+78,934+q*66+4,38,70+q)
    f=fnt('CourierPrime-Regular',36)
    for i,ls in enumerate(SPOT):
        for j,l in enumerate(ls):ty([l],X0+(i%3+.5)*gx-f.getlength(l)/2,1444+(i//3)*138+69-len(ls)*23+j*46,36,90+i*3+j)
    ty(['Three in a row and you hand out a dare.'],X0,1872,34,130)
    for i,t in enumerate(rate):ty([t],X0+24+i*722,2036,40,140+i)
    ty(['My one last wave would be'],X0,2160,38,150);ty(['Answers are on the host\'s run sheet. No conferring with suspects.'],X0,2252,32,151)
    # the four faces, off the still, pasted into the form
    for k,(cx,cy) in enumerate(((.115,.236),(.392,.222),(.655,.212),(.846,.268))):
        w=.118;h=w*(290/mw)*(1920/1080);g=tone(25,(cx-w/2,cy-h*.50,cx+w/2,cy+h*.50),mw,290,cell=7.6,gam=1.45);x,y=boxes[k];flyer.V[y:y+290,x:x+mw]=g
    # written on the master by somebody senior, so it gets copied too
    flyer.lay(brush('Neatly this time, Utah.',72,8),1290,2330,1.6)
    return flyer.V
def worn(V,seed):
    """toner on an office copier: legible, but only just square and never clean"""
    r=np.random.default_rng(seed);v=blur(V,1.05)+.055*noise(CH,CW,2.4,seed+20)+.035*noise(CH,CW,6,seed+21);m=np.clip((v-.40)*5+.5,0,1)
    sol=np.clip((blur(V,14)-.80)*5,0,1);h=.5+.5*np.clip(noise(CH,CW,110,seed+22)*.6+noise(CH,CW,24,seed+23)*.35,-1,1);m*=1-sol*(.02+.16*h*h)-sol*.06*np.clip(noise(CH,CW,2.2,seed+24),0,2)
    sp=np.zeros((CH,CW),np.float32)
    for _ in range(190):cv2.circle(sp,(int(r.integers(0,CW)*16),int(r.integers(0,CH)*16)),int((.6+r.exponential(.8))*16),float(r.uniform(.4,1)),-1,cv2.LINE_AA,4)
    x=int(r.integers(1000,1500));sp[:,x:x+2]=np.maximum(sp[:,x:x+2],(np.clip(noise(CH,1,70,seed+25)[:,0]*.5,0,1)*.4)[:,None]);return np.maximum(m,blur(sp,.5))
def copied(V,seed,rot):
    """second generation: skewed on the glass, punch holes and a staple corner copied along with it"""
    r=np.random.default_rng(seed);yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32)
    v=V.copy()
    for y in(735,1655):q=np.hypot(xx-52,(yy-y));v=np.maximum(v,np.clip((q<25)*(.95-.45*np.clip(1-q/19,0,1)),0,1))
    v=np.maximum(v,np.clip(1-np.abs((xx-46)+(yy-40)*.9-46)/3.2,0,1)*(xx<96)*(yy<92)*.9)
    M=cv2.getRotationMatrix2D((CW/2,CH/2),rot,.992);M[0,2]+=r.uniform(-5,5);v=cv2.warpAffine(v,M,(CW,CH),flags=cv2.INTER_CUBIC)
    v=v+.012*noise(CH,CW,500,seed);m=worn(v,seed)
    fade=1-.16*np.clip(noise(CH,CW,520,seed+1)-.6,0,1);return np.clip(m*fade,0,1)
def page(out,rate=('Subs','Banana split')):
    A=form(rate);P=np.full((2480,3508),1.,np.float32)
    for k,(x,rot,sd) in enumerate(((62,.42,3),(1786,-.35,8))):
        m=copied(A,sd,rot);P[50:50+CH,x:x+CW]=1-m*.93
    P[40:2440:1,1752:1756]=np.where((np.arange(2400)//16%2==0)[:,None],.62,1)
    I=(P*255).clip(0,255).astype(np.uint8);im=Image.fromarray(I)
    f=fnt('CourierPrime-Regular',15)
    for x in(62,1786):
        t=Image.new('L',(560,26),255);ImageDraw.Draw(t).text((556,4),CREDIT,font=f,fill=40,anchor='ra');im.paste(t.crop((60,0,560,26)),(x+1572-498,50+738+0))
    im.save(out)
if __name__=='__main__':page('out/report.png')
