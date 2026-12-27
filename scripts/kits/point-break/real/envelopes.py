"""Evidence envelopes: four small brown envelopes to cut and fold, and the photo that goes in each one with a job on the back.
Flat printed paper only. The brown is a real scan of recycled stock. python3 envelopes.py writes out/env-1, env-2 (two nets each, landscape), env-photos, and env-black-1, -2 for real brown paper."""
import sheet,place,math
from sheet import *
from place import tele
MM=300/25.4;px=lambda v:int(round(v*MM))
TAB,FL,FW,FH,BH=px(11),px(24),px(118),px(86),px(80);NW,NH=FW+2*TAB,FL+FH+BH        # tab, flap, front w and h, back h
X0,X1,Y1,Y2=TAB,TAB+FW,FL,FL+FH
_GR=sheet.GR
def canvas(w,h):
    """point the shared pens and stamps at a canvas this size"""
    for m in(sheet,place):m.W,m.H=w,h;m.GR=np.tile(_GR,(2,2))[:h,:w]
def osw(s,wt=600):
    f=fnt('Oswald',s);f.set_variation_by_axes([wt]);return f
PEN=dict(AP=('ReenieBeanie',88,(24,52,140),1.),JU=('WaitingfortheSunrise',70,(34,34,42),1.),BH=('NothingYouCouldDo',55,(44,44,50),1.))
E_=[dict(x='A',when=['The masks','are on'],item='Ninety seconds',found='bank lobby',by='AP',
      log=[('AP','Pappas','Harp','it was the masks'),('BH','Harp','Pappas','not laughing'),('AP','Pappas','Utah','go buy a surfboard')],
      still=51,crop=(.10,.03,.99,.93),cap='Johnson and Carter. Polling well.',job='NINETY SECONDS',do=['Start a timer. Everyone swaps seats','and takes their plate along.','Last one sitting washes up.']),
 dict(x='B',when=['Pappas','wants lunch'],item='Lunch order, urgent',found='front seat',by='JU',
      log=[('JU','Utah','Pappas','one sub'),('AP','Pappas','Utah','I said TWO'),('JU','Utah','Pappas','second sub'),('AP','Pappas','bin','nothing left')],
      still=70,crop=(.0,.02,.41,.70),cap='Pappas. Has not eaten.',job='GET HIM TWO',do=['Whoever opened this fetches two of','something for the guest on their left.','No questions.']),
 dict(x='C',when=['Johnny shoots','the sky'],item='One good yell',found='storm drain',by='AP',
      log=[('JU','Utah','the sky','all of it'),('AP','Pappas','Utah','you missed?'),('JU','Utah','Pappas','it was my knee')],
      still=9,crop=(.02,.0,.99,.99),cap='Utah. Missed on purpose.',job='LET IT OUT',do=['Everybody face the ceiling and yell.','The table picks the best one.','They choose the next song.']),
 dict(x='D',when=['Johnny jumps with','no parachute'],item='Nothing. He forgot it.',found='door of the plane',by='BH',
      log=[('JU','Utah','gravity','no time to pack'),('AP','Pappas','Utah','you did WHAT'),('BH','Harp','Utah','my office. now')],
      still=78,crop=(.05,.02,.99,.99),cap='One parachute. Two people.',job='FREEFALL',do=['Stand up, arms out, chin up. Hold it','until a chute opens on screen.','First to drop pours the next round.'])]
KT=rd(T+'Paper002/Paper002_2K-JPG_Color.jpg').astype(np.float32)
def kraft(k):
    """scanned recycled board, dyed envelope brown: the flecks and fibres are the scan's own"""
    t=np.rot90(KT,k)[k*97:,k*61:];t=np.tile(t,(2,2,1))[:NH,:NW];m=blur(t,50);g=t/m-1;l=g.mean(2,keepdims=True)
    p=np.array([(118,163,197),(121,165,198),(115,160,195),(119,166,200)][k],np.float32)*(1+l*1.25+(g-l)*1.0)
    lay=noise(NH,NW//9,9,k+5);lay=cv2.resize(blur(noise(NH,NW,1.6,k+6),.6)+.0,(NW,NH));rib=.0035*np.sin(np.arange(NW)*2*np.pi/11.)[None,:]      # the faint rib of machine made brown
    p*=(1+rib+.006*blur(lay,1)+.012*noise(NH,NW,420,k+7)+.006*noise(NH,NW,90,k+8))[...,None];return p
def net():
    """outline of the net as a mask"""
    M=np.zeros((NH,NW),np.uint8);c=px(5)
    P=[(X0+px(9),0),(X1-px(9),0),(X1,Y1),(NW-1,Y1+c),(NW-1,Y2-c),(X1,Y2),(X1,NH-1),(X0,NH-1),(X0,Y2),(0,Y2-c),(0,Y1+c),(X0,Y1)]
    cv2.fillPoly(M,[np.array(P,np.int32)],255,cv2.LINE_AA);return M.astype(np.float32)/255,P
def dashes(M,a,b,on,off,wd):
    L=math.dist(a,b);u=((b[0]-a[0])/L,(b[1]-a[1])/L);q=0
    while q<L:e=min(q+on,L);cv2.line(M,(int(a[0]+u[0]*q),int(a[1]+u[1]*q)),(int(a[0]+u[0]*e),int(a[1]+u[1]*e)),1.,wd,cv2.LINE_AA);q+=on+off
def base_y(font,size,y):return int(y-(20+size*.2+fnt(font,size).getmetrics()[0]))   # y for pen() so the writing sits on a line
def write(C,who,t,x,y,seed,k=1.,rot=.6,wmax=None):
    f,s,c,_=PEN[who];s=int(s*k)
    while wmax and fnt(f,s).getlength(t)*1.04>wmax:s-=1
    pen(C,[t],x-40,base_y(f,s,y),s,f,c,rot,seed,op=.94)
def stamp(lines,seed,size=62):
    """rubber stamp: heavier at one side, bare where the pad was dry"""
    f=osw(size,600);w=int(max(f.getlength(l) for l in lines))+70;h=int(size*1.22*len(lines))+48;im=Image.new('L',(w+20,h+20),0);d=ImageDraw.Draw(im);d.rounded_rectangle((10,10,w+9,h+9),9,outline=255,width=7)
    for i,l in enumerate(lines):d.text((10+w/2,10+24+size*1.22*(i+.5)),l,font=f,fill=255,anchor='mm')
    m=blur(np.asarray(im,np.float32)/255,1.3);hh,ww=m.shape;m=np.clip(m*1.5-.2,0,1);g=.80+.16*noise(hh,ww,70,seed)+.13*noise(hh,ww,5,seed+1)+.10*noise(hh,ww,2,seed+2);return m*np.clip(g,.12,1)
def lay(C,m,cx,cy,rot,col,op):
    h,w=m.shape;M=cv2.getRotationMatrix2D((w/2,h/2),rot,1);M[:,2]+=(cx-w/2,cy-h/2);ink(C,cv2.warpAffine(m,M,(C.shape[1],C.shape[0])),col,op)
def envelope(k,brown=True):
    e=E_[k];canvas(NW,NH);C=kraft(k) if brown else np.full((NH,NW,3),255,np.float32);sd=k*100
    # ---- what the printer put on it, one black plate
    def plate(w,h,fn):
        im=Image.new('L',(w,h),0);fn(ImageDraw.Draw(im));return np.asarray(im,np.float32)/255
    def front(d):
        t=lambda s,x,y,z,wt=500,an='la',fill=255:d.text((x,y),s,font=osw(z,wt),fill=fill,anchor=an)
        L,Rr=62,FW-62;f=fnt('LeagueGothic',196);d.text((L-4,176),'EVIDENCE',font=f,fill=255,anchor='ls')
        d.rectangle((Rr-250,44,Rr,212),outline=255,width=5);t('EXHIBIT',Rr-238,50,26)
        t('CASE',L+610,64,26);d.line((L+610,176,Rr-282,176),fill=255,width=3)
        d.rectangle((L,212,Rr,217),fill=255)
        for a,b,s in((L,L+560,'ITEM'),(L+584,L+960,'FOUND'),(L+984,Rr,'LOGGED BY')):t(s,a,230,26);d.line((a,350,b,350),fill=255,width=3)
        d.rectangle((L,388,Rr,FH-58),outline=255,width=5);d.rectangle((L,388,L+300,452),fill=255);t('OPEN WHEN',L+150,419,46,650,'mm',0)
    def back(d):
        t=lambda s,x,y,z,wt=500,an='la',fill=255:d.text((x,y),s,font=osw(z,wt),fill=fill,anchor=an)
        L,Rr=62,FW-62;t('CHAIN OF CUSTODY',L,330,50,650,'ls');t('Who had it, who has it now',Rr,328,30,400,'rs')
        d.rectangle((L,350,Rr,355),fill=255);cx=(L,L+300,L+600,Rr)
        for s,x in zip(('FROM','TO','REMARKS'),cx):t(s,x+14,362,26)
        for r in range(5):y=402+r*100;d.rectangle((L,y,Rr,y+(3 if r else 2)),fill=255)
        for x in cx:d.rectangle((x-1,350,x+2,804),fill=255)
        t('FORM 90. ONE ENVELOPE, ONE GO.',L,826,28,400)
    pr=np.zeros((NH,NW),np.float32);pr[Y1:Y2,X0:X1]=plate(FW,FH,front);b=plate(FW,BH,back);pr[Y2:Y2+BH,X0:X1]=np.maximum(pr[Y2:Y2+BH,X0:X1],b[::-1,::-1])
    f=plate(FW,FL,lambda d:(d.text((FW/2,FL/2-24),'TAPE THIS DOWN',font=osw(50,600),fill=255,anchor='mm'),d.text((FW/2,FL/2+34),'Opening it early is tampering',font=osw(32,400),fill=255,anchor='mm')));pr[0:Y1,X0:X1]=np.maximum(pr[0:Y1,X0:X1],f[::-1,::-1])
    pr=blur(pr,.9);wear=np.clip(.95+.10*noise(NH,NW,3,sd+1)+.07*noise(NH,NW,150,sd+2)+.06*GRc(NH,NW),.45,1) if brown else 1.
    M=cv2.getRotationMatrix2D((NW/2,Y1+FH/2),(-.18,.15,.2,-.12)[k],1);pr=cv2.warpAffine(pr,M,(NW,NH));ink(C,pr*wear,(38,32,30),.90 if brown else 1.)
    # ---- what somebody filled in
    fx=lambda x:X0+62+x
    place.marker(C,e['x'],X0+FW-62-178,Y1+72,300,sd+11,rot=(-3,2,-2,4)[k],size=185)
    write(C,'AP','Ex-Presidents',fx(616),Y1+166,sd+12,.98)
    write(C,e['by'],e['item'],fx(12),Y1+338,sd+13,1.04,wmax=535);write(C,e['by'],e['found'],fx(594),Y1+338,sd+14,1.04,wmax=360);write(C,e['by'],dict(AP='Pappas',JU='J. Utah',BH='B. Harp')[e['by']],fx(994),Y1+338,sd+15,.98,wmax=265)
    s=225
    while max(fnt('covered-by-your-grace',s).getlength(l) for l in e['when'])*1.06>FW-124-90:s-=2
    for i,l in enumerate(e['when']):place.marker(C,l,fx(46)+i*20,Y1+452+(500-(s*1.86))/2+s*.24+i*s*.93,FW-124,sd+20+i,rot=(-1.2,-.8,-1.5,-.9)[k],size=s)
    # custody log, written with the envelope turned over
    B=C[::-1,::-1].copy() # whole net spun round, so the back panel reads upright at the top
    for r,(w,a,b_,c) in enumerate(e['log']):
        y=402+(r+1)*100-18
        for t,x,wm in((a,L_(0),275),(b_,L_(300),275),(c,L_(600),640)):write(B,w,t,X0+x+12,y,sd+40+r*3+x//200,.92,rot=(.5,-.4,.8,.2)[r],wmax=wm)
    C[:]=B[::-1,::-1]
    m=stamp(['NOT YET'],sd+60,74);lay(C,m,X0+FW-(225,215,232,220)[k],Y1+(438,430,440,434)[k],(4,-4,5,-3)[k],(172,34,34) if brown else (60,60,60),.80)
    if brown:
        yy,xx=np.mgrid[0:NH,0:NW].astype(np.float32)
        # been in and out of a filing cabinet: soft creases, rubbed edges, nothing with a hard edge
        for (a,b,c,d_),amp in{0:[((X1-260,Y1+20,X1+20,Y1+330),1.),((X0,Y2+500,X0+420,Y2+330),.7)],1:[((X0-10,Y2-260,X0+240,Y2+20),1.),((X1-500,Y2+640,X1,Y2+500),.6)],2:[((X0+60,Y1-60,X0+330,Y1+170),.6),((X1-200,Y2-20,X1+30,Y2-250),1.)],3:[((X1-380,Y1-10,X1+20,Y1+210),.9),((X0+10,Y2+260,X0+350,Y2+640),.7)]}[k]:
            nx,ny=-(d_-b),c-a;L=math.hypot(nx,ny);dd=((xx-a)*nx+(yy-b)*ny)/L+4*noise(NH,NW,110,sd+70);t=((xx-a)*(c-a)+(yy-b)*(d_-b))/L/L;w=np.exp(-((t-.5)/.45)**6)*amp
            C*=(1-.075*np.exp(-((dd-6)/6)**2)*w+.045*np.exp(-((dd+6)/7)**2)*w)[...,None]
        rub=np.clip(noise(NH,NW,240,sd+80)-1.0,0,1)*np.clip(.5+.5*noise(NH,NW,5,sd+81),0,1);C+=(rub*5)[...,None]
        C+=1.3*np.random.default_rng(sd).normal(0,1,(NH,NW,1)).astype(np.float32)
    else:g=C.mean(2,keepdims=True);C[:]=255-np.clip((255-g)*1.25,0,232)      # one black, so any printer and any brown paper will do
    A,P=net();C=C*A[...,None]+255*(1-A[...,None])
    D=np.zeros((NH,NW),np.float32)
    for a,b in zip(P,P[1:]+P[:1]):dashes(D,a,b,17,17,2)
    ink(C,D,(70,62,56) if brown else (120,120,120),.8)
    D[:]=0
    for a,b in(((X0,Y1),(X1,Y1)),((X0,Y2),(X1,Y2)),((X0,Y1),(X0,Y2)),((X1,Y1),(X1,Y2))):dashes(D,a,b,4,12,3)
    ink(C,D,(70,62,56) if brown else (120,120,120),.85);return C
L_=lambda x:62+14+x
def GRc(h,w):return np.tile(_GR,(2,2))[:h,:w]
def pages(brown,out):
    for p in range(2):
        PW,PH=3508,2480;S=np.full((PH,PW,3),255,np.float32);gap=px(4);x=(PW-2*NW-gap)//2;y=px(7)
        for i in range(2):S[y:y+NH,x+i*(NW+gap):x+i*(NW+gap)+NW]=envelope(p*2+i,brown)
        im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)[...,::-1]);ImageDraw.Draw(im).text((PW/2,y+NH+px(5.5)),'Cut the dashes, fold the dots. Side tabs in first, back panel up and glued onto them. Photo in, flap down, tape it.',font=fnt('CourierPrime-Regular',36),fill=(80,80,80),anchor='mm');im.save(f'{out}-{p+1}.png')
# ---- the photos that go inside
SW,SH=px(100),px(68)
def photo_card(k):
    e=E_[k];canvas(SW,2*SH);C=np.full((2*SH,SW,3),255,np.float32);bd=34;w,h=SW-2*bd,SH-2*bd
    # back of a photographic print: cool off white, a bit of handling
    P=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P=1+(P/P.mean()-1)*.35;P=np.tile(P,(1,1,1))[k*30:,k*60:];P=cv2.resize(P[:SH,:SW],(SW,SH))
    B=P*np.array((222,232,236),np.float32)*(1+.010*noise(SH,SW,260,k+3))[...,None]
    canvas(SW,SH)
    m=typed(SW,SH,[e['job']],64,900+k,x0=76,y0=70);ink(B,m,(34,32,40),.95)
    ink(B,typed(SW,SH,e['do'],44,910+k,lead=1.62,x0=76,y0=212),(34,32,40),.95)
    lay(B,stamp(['EXHIBIT '+e['x']],920+k,58),SW-235,SH-130,(4,-5,3,-4)[k],(172,34,34),.78)
    pen(B,['frame '+['1103','0388','1406','1991'][k]],50,base_y('NothingYouCouldDo',50,SH-96),50,'NothingYouCouldDo',(96,96,100),1.5,930+k,op=.62)
    C[:SH]=B[::-1,::-1]
    # the print
    b=tele(e['still'],e['crop'],w,h,60+k*13,soft=1.5,gain=(1.,1.06,1.12,1.)[k],gam=(1.,.80,.74,.95)[k]);F=np.full((SH,SW),.93,np.float32)+.006*noise(SH,SW,2.2,k+50);F[bd:bd+h,bd:bd+w]=b;F=blur(F,.6)
    q=cv2.resize(cv2.cvtColor(rd(T+'Fingerprints006/Fingerprints006_2K-JPG_Opacity.jpg'),cv2.COLOR_BGR2GRAY)[k*170:,k*140:],(SW,SH)).astype(np.float32)/255;F+=.12*q*(.9-F)
    q=cv2.resize(cv2.cvtColor(rd(T+'Scratches003/Scratches003_2K-JPG_Opacity.jpg'),cv2.COLOR_BGR2GRAY)[k*150:],(SW,SH)).astype(np.float32)/255;F+=.07*q*(F<.8)
    I=np.clip(np.dstack([F*.90,F*.968,F]),0,1)*255
    t=Image.new('L',(700,30),0);ImageDraw.Draw(t).text((690,4),CREDIT,font=fnt('CourierPrime-Regular',17),fill=255,anchor='ra');g=np.asarray(t,np.float32)[...,None]/255*.85;S=I[bd+h-34:bd+h-4,bd+w-700:bd+w];S[:]=S*(1-g)+240*g
    sheet.R=np.random.default_rng(k+5);label(I,[e['cap']],bd+40+int(fnt('CourierPrime-Regular',36).getlength(e['cap'])/2)+30,SH-bd-86,(-.8,1.,-.6,.8)[k],940+k,36);C[SH:]=I
    return C
def photos(out):
    S=np.full((3508,2480,3),255,np.float32);x=(2480-2*SW)//2;y=px(8);D=np.zeros((3508,2480),np.float32)
    for k in range(4):
        a,b=x+k%2*SW,y+k//2*2*SH;S[b:b+2*SH,a:a+SW]=photo_card(k);dashes(D,(a,b+SH),(a+SW,b+SH),4,12,3)
    for i in range(3):dashes(D,(x+min(i*SW,2*SW-1),y),(x+min(i*SW,2*SW-1),y+4*SH),17,17,2);dashes(D,(x,y+i*2*SH),(x+2*SW,y+i*2*SH),17,17,2)
    ink(S,D,(100,100,100),.8);im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)[...,::-1])
    ImageDraw.Draw(im).text((1240,y+4*SH+px(6)),'Cut the dashes, fold the dots, glue flat. Match the letter on the back to the envelope.',font=fnt('CourierPrime-Regular',36),fill=(80,80,80),anchor='mm');im.save(out)
def preview(out):
    """how they look made up, for showing Josh only: not a page of the kit"""
    PW,PH=2480,2690;fr=[envelope(k)[Y1+2:Y2-2,X0+2:X1-2] for k in range(4)];ph=[photo_card(k)[SH:] for k in range(4)];canvas(PW,PH)
    c=tile(T+'Paper006/Paper006_2K-JPG_Color.jpg',PW,PH,.8);m=blur(c,60).mean((0,1));g=(c/m-1).mean(2,keepdims=True);C=np.array([205,216,222],np.float32)*(1+g*.5);s=.83
    for k in range(4):
        cx,cy=(640,1840)[k%2]+(0,-10,8,0)[k],(890,2205)[k//2];a=(-1.2,.9,.7,-1.)[k]
        I=cv2.resize(ph[k],None,fx=s,fy=s,interpolation=cv2.INTER_AREA);put(C,I,np.ones(I.shape[:2],np.float32),cx+(20,-30,-15,25)[k],cy-505,a*-1.3,.4,6)
        I=cv2.resize(fr[k],None,fx=s,fy=s,interpolation=cv2.INTER_AREA);put(C,I,np.ones(I.shape[:2],np.float32),cx,cy,a,.42,7)
    cv2.imwrite(out,cv2.resize(np.clip(C,0,255).astype(np.uint8),(1654,1794),interpolation=cv2.INTER_AREA),[1,92])
if __name__=='__main__':
    preview('out/env-preview.jpg')
    photos('out/env-photos.png');pages(True,'out/env');pages(False,'out/env-black')
