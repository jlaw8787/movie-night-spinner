"""Skydive waiver (two to a landscape A4, sign it, then land on it) and the paper parachute, cut from an air chart.
python3 skydive.py writes out/waiver.png, out/chute.png and black only versions of both. The jumper is a real still of Bodhi, cut round with scissors."""
import envelopes as ev,sheet,place,math
from envelopes import *
CW,CH=1700,2400
BLUE=(52,48,112)
def cprint(i,crop,w,h,seed,bd=26):
    """a colour print off the jump photographer's roll, thirty years in a drawer"""
    g=rd(f'src/{i}.jpg');x0,y0,x1,y1=[int(v*s) for v,s in zip(crop,(g.shape[1],g.shape[0])*2)];a=cv2.resize(g[y0:y1,x0:x1],(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    a=blur(a,.8);l=a.mean(2,keepdims=True);a=l+(a-l)*.80;a=np.array([.13,.10,.12],np.float32)+a*np.array([.72,.79,.84],np.float32)
    a+=(.55*noise(h,w,1.7,seed)+.45*noise(h,w,3,seed+1))[...,None]*.020;P=np.ones((h+2*bd,w+2*bd,3),np.float32)*np.array([.86,.93,.955],np.float32);P[bd:bd+h,bd:bd+w]=a;P=blur(P,.6);hh,ww=P.shape[:2]
    q=cv2.resize(cv2.cvtColor(rd(T+'Fingerprints006/Fingerprints006_2K-JPG_Opacity.jpg'),cv2.COLOR_BGR2GRAY)[seed*9%900:,seed*13%900:],(ww,hh)).astype(np.float32)/255;P+=(.10*q)[...,None]*(.9-P)
    I=np.clip(P,0,1)*255;t=Image.new('L',(700,28),0);ImageDraw.Draw(t).text((694,4),CREDIT,font=fnt('CourierPrime-Regular',16),fill=255,anchor='ra');m=np.asarray(t,np.float32)[...,None]/255*.9;S=I[bd+h+2:bd+h+24,bd+w-694:bd+w] if w>=694 else I[bd+h+2:bd+h+24,bd:bd+w];m=m[2:24,-S.shape[1]:];S[:]=S*(1-m)+90*m;return I
CL=['The plane is perfectly good and I am leaving it anyway.','I know who packed my parachute. I trust him. Mostly.','I will pull the cord before anyone has to ask me twice.','If I jump without one, I will land on somebody who has one.','What I yell on the way down is nobody\'s business.','Lunch was my own idea.']
def waiver(k,colour=True):
    canvas(CW,CH);sd=5000+k*70;yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32)
    if colour:
        P=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P=1+(P/P.mean()-1)*.5;P=np.tile(P,(3,2,1))[k*90:k*90+CH,k*130:k*130+CW];C=P*np.array((168,230,247),np.float32)*(1+.009*noise(CH,CW,400,sd))[...,None]
    else:C=np.full((CH,CW,3),255,np.float32)
    im=Image.new('L',(CW,CH),0);d=ImageDraw.Draw(im);t=lambda s,x,y,z,wt=500,an='la',f=255:d.text((x,y),s,font=osw(z,wt),fill=f,anchor=an);L,Rr=110,CW-110
    d.text((L-4,262),'SKYDIVE WAIVER',font=fnt('LeagueGothic',196),fill=255,anchor='ls');t('CUSTOMER COPY',Rr,196,34,500,'rs');t('READ IT ON THE WAY DOWN',Rr,250,34,400,'rs');d.rectangle((L,282,Rr,290),fill=255)
    for i,s in enumerate(('NAME','COURAGE  (ROUND UP)','LAST MEAL','IN CASE OF EMERGENCY, CALL')):y=320+i*112;t(s,L,y,28);d.line((L,y+100,L+760,y+100),fill=255,width=3)
    t('I HAVE READ THIS AND I AGREE',L,812,46,650,'la');t('INITIALS',Rr,826,28,500,'ra')
    for i,s in enumerate(CL):y=886+i*82;d.rectangle((Rr-110,y,Rr,y+62),outline=255,width=4)
    # the drop zone: sign in the middle, then try and land on your own name
    cx,cy=CW//2,1880;t('DROP ZONE',L,1420,46,650)
    for r,wd in((376,5),(256,5),(140,6)):d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=wd)
    for a in range(0,360,10):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a));q=390;e=408 if a%30 else 420;d.line((cx+q*c,cy+q*s,cx+e*c,cy+e*s),fill=255,width=3)
    t('100',cx,cy-112,46,650,'mm');t('50',cx,cy-198,56,650,'mm');t('25',cx,cy-316,56,650,'mm');d.line((cx-118,cy+34,cx+118,cy+34),fill=255,width=4);t('SIGN HERE',cx,cy+58,26,500,'mm')
    m=blur(np.asarray(im,np.float32)/255,1.0)
    def ty(ls,x,y,s,q,lead=1.4):
        a=np.clip(cv2.dilate(typed(int(max(map(len,ls))*s*.62+40),int(len(ls)*s*lead+s),ls,s,sd+q,lead=lead,x0=10,y0=6),np.ones((2,2)))*1.3,0,1);h,w=a.shape;x=int(x)-10;m[y:y+h,x:x+w]=np.maximum(m[y:y+h,x:x+w],a[:CH-y,:CW-x])
    for i,s in enumerate(CL):ty([f'{i+1}. {s}'],L,890+i*82,36,i)
    ty(['Sign the middle.','Waiver on the floor.','Drop your chute','from up high.'],L,1490,33,10);ty(['Three jumps each.','Score where the','jumper lands.','On the paper: 10.'],Rr-345,1490,33,11)
    ty(['Missed the paper?','That was the ocean.'],L,2176,33,12);ty(['No chute? Someone','has to catch you.','You both score 100.'],Rr-365,2140,33,13)
    if colour:m*=np.clip(.90+.14*noise(CH,CW,3,sd+20)+.09*noise(CH,CW,170,sd+21),.35,1)      # it is the bottom copy, so it came through a bit patchy
    ink(C,cv2.warpAffine(m,cv2.getRotationMatrix2D((CW/2,CH/2),(.12,-.14)[k],1),(CW,CH)),BLUE if colour else (28,28,28),.88 if colour else 1.)
    I=cprint(16,(.0,.0,1.,.97),620,340,31+k);A=np.ones(I.shape[:2],np.float32)
    if not colour:g=I.mean(2,keepdims=True);I=np.repeat(np.clip((g-60)*1.45,0,255),3,2)
    put(C,I,A,1290,520,(1.6,-1.3)[k],.36,5)
    if colour:tape(C,(4,6)[k],1270+k*50,338,(86,94)[k],190,84)
    write(C,'AP','who packed yours?',1010,(808,808)[k],sd+30,1.05,rot=2)
    if colour:
        d1=yy-CH*.5-2*noise(CH,CW,120,sd+40);C*=(1-.055*np.exp(-((d1-6)/7)**2)+.035*np.exp(-((d1+6)/7)**2))[...,None];C+=1.2*np.random.default_rng(sd).normal(0,1,(CH,CW,1)).astype(np.float32)
    else:g=C.mean(2,keepdims=True);C[:]=255-np.clip((255-g)*1.2,0,232)
    return C
def waivers(out,colour=True):
    S=np.full((2480,3508,3),255,np.float32)
    for k in range(2):x=46+k*1716;S[40:40+CH,x:x+CW]=waiver(k,colour)
    D=np.zeros((2480,3508),np.float32)
    for x in(46,46+CW,46+1716,46+1716+CW):dashes(D,(x,40),(x,40+CH),17,17,2)
    for y in(40,40+CH):dashes(D,(46,y),(46+CW,y),17,17,2);dashes(D,(46+1716,y),(46+1716+CW,y),17,17,2)
    ink(S,D,(100,100,100),.8);cv2.imwrite(out,np.clip(S,0,255).astype(np.uint8))
# ---- the canopy
N=px(196)
def contour(e,step,wd):
    gx=cv2.Sobel(e,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(e,cv2.CV_32F,0,1,ksize=3)/8;g=np.sqrt(gx*gx+gy*gy)+1e-7;f=e/step;d=np.abs(f-np.round(f))*step/g;return np.clip(wd-d+.5,0,1)
def chart(colour=True):
    canvas(N,N);yy,xx=np.mgrid[0:N,0:N].astype(np.float32);u,v=xx/N,yy/N
    e=(u-.40)*2.5+(v-.5)*.7+.50*noise(N,N,520,71)*.62+.26*noise(N,N,240,72)*.6+.10*noise(N,N,100,73)+.03*noise(N,N,42,74);e=blur(e,5)
    P=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P=1+(P/P.mean()-1)*.55;P=np.tile(P,(3,2,1))[:N,:N]
    if colour:
        stops=[(-3.,(226,206,170)),(-.9,(232,216,184)),(-.25,(238,228,204)),(-.001,(240,234,216)),(0.,(196,226,216)),(.35,(192,226,220)),(.8,(186,222,232)),(1.3,(170,208,232)),(2.6,(150,190,222))]
        q=np.clip(e,-2.9,2.5);q=np.where(q<0,np.floor(q/.42)*.42+.21,np.floor(q/.45)*.45+.2);C=np.dstack([np.interp(q,[s[0] for s in stops],[s[1][c] for s in stops]) for c in range(3)]).astype(np.float32);C=blur(C,.8)*P
    else:C=np.full((N,N,3),255,np.float32)
    k=lambda c:c if colour else (70,70,70)
    ink(C,contour(e,.15,.7)*(e>.03),k((150,108,66)),.55);ink(C,contour(e,.75,1.6)*(e>.1),k((150,108,66)),.65);ink(C,contour(e,.42,.8)*(e<-.05),k((60,112,160)),.6)
    ink(C,np.clip(2.6-np.abs(e)/(np.hypot(cv2.Sobel(e,cv2.CV_32F,1,0)/8,cv2.Sobel(e,cv2.CV_32F,0,1)/8)+1e-7)+.5,0,1),k((40,66,104)),.9)
    def layer(fn):
        im=Image.new('L',(N,N),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;return blur(m,.7)*np.clip(.97+.07*noise(N,N,3,90),.5,1)
    # graticule, soundings, magenta airspace and the compass rose, all as a chart prints them
    def grid(d):
        for q in range(1,6):
            p=q*N/6
            d.line((p,0,p,N),fill=255,width=2);d.line((0,p,N,p),fill=255,width=2)
            for r in range(0,N,int(N/60)):d.line((p-6,r,p+6,r),fill=255,width=2);d.line((r,p-6,r,p+6),fill=255,width=2)
    ink(C,layer(grid),k((92,92,112)),.55)
    r=np.random.default_rng(12)
    def snd(d):
        n=0
        while n<62:
            x,y=int(r.integers(60,N-60)),int(r.integers(60,N-60))
            if e[y,x]<-.22:d.text((x,y),str(int(2+(-e[y,x])*17+r.integers(0,4))),font=osw(26,300),fill=255,anchor='mm')
            n+=1
    ink(C,layer(snd),k((50,84,130)),.85)
    mag=k((170,42,112));dz=(int(N*.745),int(N*.36))
    def air(d):
        d.ellipse((dz[0]-330,dz[1]-330,dz[0]+330,dz[1]+330),outline=255,width=7);d.ellipse((dz[0]-46,dz[1]-46,dz[0]+46,dz[1]+46),outline=255,width=8);d.line((dz[0]-70,dz[1]+42,dz[0]+70,dz[1]-42),fill=255,width=14)
        x,y,R_=int(N*.205),int(N*.735),190
        d.ellipse((x-R_,y-R_,x+R_,y+R_),outline=255,width=3)
        for a in range(0,360,5):
            c,s=math.cos(math.radians(a)),math.sin(math.radians(a));q=R_-(34 if a%30==0 else 20 if a%10==0 else 11);d.line((x+R_*c,y+R_*s,x+q*c,y+q*s),fill=255,width=3)
        for a in(0,90,180,270):
            c,s=math.cos(math.radians(a-90)),math.sin(math.radians(a-90));d.polygon([(x+150*c,y+150*s),(x-16*s,y+16*c),(x+16*s,y-16*c)],fill=255)
        d.text((x,y-R_-24),'N',font=osw(46,600),fill=255,anchor='mm')
    ink(C,layer(air),mag,.80)
    def words(d):
        t=lambda s,x,y,z,wt=500:d.text((int(N*x),int(N*y)),s,font=osw(z,wt),fill=255,anchor='mm')
        t('DROP ZONE',.745,.405,54,650);t('aim for this',.745,.432,32,400);t('PERFECTLY GOOD AIRFIELD',.745,.262,30,500)
        t('CAR PARK, ALWAYS FULL',.60,.79,30,500);t('SHARP ROCKS',.52,.60,30,500);t('HIGH GROUND, LESS TIME TO THINK',.80,.60,30,500)
    ink(C,layer(words),k((36,34,44)),.92)
    def sea(d):
        x=N*.085
        for c in 'OCEAN':d.text((x,N*.40),c,font=osw(92,300),fill=255,anchor='mm');x+=112
        d.text((N*.19,N*.445),'deep. try not to',font=osw(32,400),fill=255,anchor='mm')
    ink(C,layer(sea),k((44,84,140)),.80)
    # Pappas has been at it with a biro
    PB=(24,52,140);pen(C,['they surf','HERE'],int(N*.335),int(N*.17),118,'ReenieBeanie',PB,5,401)
    t=np.linspace(0,1,60);A=[(N*.405+60*a+16*math.sin(a*5),N*.285+170*a) for a in t];M=np.zeros((N,N),np.float32)
    for a,b in list(zip(A,A[1:]))+[((A[-1][0],A[-1][1]),(A[-1][0]-46,A[-1][1]-34)),((A[-1][0],A[-1][1]),(A[-1][0]+22,A[-1][1]-54))]:cv2.line(M,tuple(int(q*8) for q in a),tuple(int(q*8) for q in b),1.,5,cv2.LINE_AA,3)
    ink(C,blur(M,.8)*np.clip(1+.2*noise(N,N,6,44),.4,1),PB if colour else (50,50,50),.9);pen(C,['good subs. get 2'],int(N*.62),int(N*.648),92,'ReenieBeanie',PB,3,402)
    if colour:
        for q in(1,2):       # road map folds, gone soft
            d=xx-N*q/3-2*noise(N,N,140,60+q);C*=(1-.07*np.exp(-((d-7)/8)**2)+.05*np.exp(-((d+7)/8)**2))[...,None];w=np.exp(-(d/3)**2)*np.clip(.5+.5*noise(N,N,9,64+q),0,1);C+=(255-C)*(w*.30)[...,None]
        d=yy-N*.5-2*noise(N,N,140,63);C*=(1-.07*np.exp(-((d-7)/8)**2)+.05*np.exp(-((d+7)/8)**2))[...,None];w=np.exp(-(d/3)**2)*np.clip(.5+.5*noise(N,N,9,67),0,1);C+=(255-C)*(w*.30)[...,None]
        C+=1.2*np.random.default_rng(3).normal(0,1,(N,N,1)).astype(np.float32)
    return np.clip(C,0,255)
def jumper(wpx):
    """Bodhi out of the still, cut round with kitchen scissors"""
    g=rd('src/27.jpg');h0,w0=g.shape[:2];x0,y0,x1,y1=int(.115*w0),int(.22*h0),int(.81*w0),int(.92*h0);g=g[y0:y1,x0:x1]
    f=g.astype(np.float32);sky=cv2.GaussianBlur(f,(0,0),3);b=np.median(np.vstack([f[:30].reshape(-1,3),f[-30:].reshape(-1,3)]),0);d=np.clip((sky[...,2]-sky[...,0])+95,0,255);m0=((d>70)|(sky.max(2)<100)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(m0);m0=(lab==1+np.argmax(st[1:,4])).astype(np.uint8);mk=np.where(cv2.erode(m0,np.ones((9,9)))>0,1,np.where(cv2.dilate(m0,np.ones((25,25)))>0,np.where(m0>0,3,2),0)).astype(np.uint8)
    cv2.grabCut(g,mk,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);m=((mk==1)|(mk==3)).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(m);m=cv2.erode((lab==1+np.argmax(st[1:,4])).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)));fr=np.clip(1-cv2.erode(m,np.ones((9,9))),0,1);g=g.astype(np.float32);bl=np.clip(g[...,0]-g[...,1:].max(2)*.92,0,255)*blur(fr,2);g[...,0]-=bl;g=np.clip(g,0,255).astype(np.uint8)
    s=wpx/g.shape[1];pad=60;g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);m=cv2.resize(blur(m,1.5),(g.shape[1],g.shape[0]));g=cv2.copyMakeBorder(g,pad,pad,pad,pad,cv2.BORDER_REPLICATE).astype(np.float32);m=cv2.copyMakeBorder(m,pad,pad,pad,pad,cv2.BORDER_CONSTANT)
    a=g/255;l=a.mean(2,keepdims=True);a=l+(a-l)*.82;a=np.array([.12,.09,.11],np.float32)+a*np.array([.74,.80,.85],np.float32);a+=(.018*noise(*m.shape,1.8,8))[...,None];I=a*255;I=I*m[...,None]+np.array([232,240,243],np.float32)*(1-m[...,None])
    e=blur(cv2.dilate((m>.5).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))),12);cut=np.clip((e-.5)*14+.5,0,1);return np.clip(I,0,255),cut
def chute(out,colour=True):
    PW,PH=2480,3508;S=np.full((PH,PW,3),255,np.float32);x,y=(PW-N)//2,px(6);C=chart(colour);R_=N/2;c=R_
    k=R_/math.cos(math.pi/8);V=[(c+k*math.cos(math.pi/8+i*math.pi/4),c+k*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]
    M=np.zeros((N,N),np.uint8);cv2.fillPoly(M,[np.array(V,np.int32)],255,cv2.LINE_AA);a=M.astype(np.float32)[...,None]/255;S[y:y+N,x:x+N]=S[y:y+N,x:x+N]*(1-a)+C*a
    D=np.zeros((PH,PW),np.float32);W2=[(x+p,y+q) for p,q in V]
    for p,q in zip(W2,W2[1:]+W2[:1]):dashes(D,p,q,17,17,2)
    for p,q in V:       # punch marks, 9 mm in from each corner
        f=1-px(9)/k;hx,hy=int(x+c+(p-c)*f),int(y+c+(q-c)*f);cv2.circle(S,(hx,hy),30,(248,250,250),-1,cv2.LINE_AA);cv2.circle(D,(hx,hy),30,1.,2,cv2.LINE_AA);cv2.line(D,(hx-12,hy),(hx+12,hy),1.,2);cv2.line(D,(hx,hy-12),(hx,hy+12),1.,2)
    vx,vy,vr=int(x+c),int(y+c),px(8);cv2.circle(S,(vx,vy),vr,(248,250,250),-1,cv2.LINE_AA)
    for i in range(0,360,12):cv2.ellipse(D,(vx,vy),(vr,vr),0,i,i+6,1.,2,cv2.LINE_AA)
    ink(S,D,(80,80,80),.85)
    im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(im);d.text((vx,vy),'CUT\nOUT',font=osw(38,600),fill=(70,70,70),anchor='mm',align='center',spacing=2);S=np.asarray(im)[...,::-1].astype(np.float32).copy()
    I,cut=jumper(px(82));h,w=cut.shape;jx,jy=px(8),y+N+px(6)
    if not colour:g=I.mean(2,keepdims=True);I=np.repeat(np.clip((g-40)*1.35,0,255),3,2)
    S[jy:jy+h,jx:jx+w]=S[jy:jy+h,jx:jx+w]*(1-cut[...,None])+I*cut[...,None]
    e=np.clip(1-np.abs(cut-.5)*2.2,0,1);R0=S[jy:jy+h,jx:jx+w];R0*=(1-e*.45)[...,None]
    im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(im);f=fnt('CourierPrime-Regular',37);X=px(106);Y=y+N+px(9)
    for i,(h1,ls) in enumerate((('1.',['Cut out the chart, the hole in the middle','and the jumper.']),('2.',['Punch the eight marks. Tape behind each','one first so they do not tear.']),('3.',['Tie 35 cm of cotton to each hole. Knot all','eight ends together.']),('4.',['Tape the knot to the back of the jumper, with','a wrapped lolly or two for weight.']),('5.',['Hold it flat by two edges, up high, and let','go. Land on your waiver.']))):
        yb=Y+i*158;d.text((X,yb),h1,font=osw(50,650),fill=(50,48,56),anchor='la')
        for j,l in enumerate(ls):d.text((X+64,yb+12+j*46),l,font=f,fill=(50,48,56))
    d.text((jx+w-16,jy+h-6),CREDIT,font=fnt('CourierPrime-Regular',16),fill=(110,110,110),anchor='ra')
    im.save(out)
if __name__=='__main__':
    waivers('out/waiver.png');chute('out/chute.png');waivers('out/waiver-black.png',False);chute('out/chute-black.png',False)
