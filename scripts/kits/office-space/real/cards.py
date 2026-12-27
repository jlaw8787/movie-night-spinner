"""Office Space, piece 2: place cards. Staff cards on six colours of copy paper, one per person let near the table.
The guest is the replacement. Fold on the dots: the photo faces the table, the secret job faces the guest."""
import cv2,numpy as np
import sheet as s,place as p,review as v
from sheet import T,rd,noise,blur,ink,put,tape,typed,fnt,pen
PW,PH=2480,3508;CW,CH=1180,1090;F=CH//2;X0=(PW-2*CW)//2;Y0=70
GR=s.GR
def small(k):            # the drawing tools read the page size from their modules, so give them one card to work on
    for m in(s,p,v):m.W,m.H=CW,F
    s.GR=p.GR=GR[k*211:k*211+F,k*170:k*170+CW]
BLUE=('ReenieBeanie',v.BIRO);BLK=('NothingYouCouldDo',v.BLACK);PCL=('WaitingfortheSunrise',v.PENCIL)
# stock colours are the six sheets of a multi part form
CAST=[
 dict(who='GIBBONS, PETER',you='Peter Gibbons',still=8,crop=(.55,.0,1.,.633),seen='FISHING',mark='PROMOTE',note=(BLUE,'we really like him',74),job=['Turn down one request tonight.','No excuse, no sorry. Just say','you would rather not.'],col=(250,247,238)),
 dict(who='WADDAMS, MILTON',you='Milton Waddams',still=2,crop=(.33,.0,.78,.633),seen='STORAGE B',mark='LET GO',note=(PCL,'I still work here. M.W.',58),job=['Pick one thing on the table.','It is yours. If anyone moves it,','mutter until it comes back.'],col=(250,236,160)),
 dict(who='LUMBERGH, BILL',you='Bill Lumbergh',still=26,crop=(.26,.0,.86,.845),seen='BEHIND YOU',mark='KEEP',note=(BLK,'remind me why',50),job=['Stand behind two people, mug in','hand. Ask how that dinner is','coming along. Wander off.'],col=(246,204,206)),
 dict(who='JOANNA',you='Joanna',still=5,crop=(.50,.03,.96,.677),seen='ON BREAK',mark='NOT STAFF',note=(BLUE,'only 15 badges?',74),job=['Tell three people that what they','are wearing is the bare minimum.','Ask if they want to do more.'],col=(200,229,204)),
 dict(who='SAMIR',you='Samir',still=3,crop=(.0,.06,.52,.79),seen='PRINTER',mark='LET GO',note=(BLK,'say that name again',50),job=["Anything that jams, sticks or won't",'open is your job. Reason with it.','Then threaten it.'],col=(246,214,158)),
 dict(who='BOLTON, MICHAEL',you='Michael Bolton',still=23,crop=(.24,.0,.74,.70),seen='HIS CAR',mark='LET GO',note=(BLUE,'ask him to sing',74),job=['Someone will bring up the singer.','You had the name first. Hold that','line all night.'],col=(200,219,238))]
def stock(k,c,colour):
    a=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);g=1+(a/a.mean()-1)*.42;g=np.roll(np.tile(g,(1,1,1)),(-k*97,-k*140),(0,1))[:CH,:CW]
    return g*np.array(c['col'][::-1] if colour else (250,250,250),np.float32)*(1+.007*noise(CH,CW,300,k+3))[...,None]
def form(C,text,x,y,size=25,seed=1,bold=False,op=.85):
    """the printed part of the form, in one flat ink"""
    from PIL import Image,ImageDraw
    im=Image.new('L',(CW,F),0);ImageDraw.Draw(im).text((x,y),text,font=fnt('CourierPrime-Bold' if bold else 'CourierPrime-Regular',size),fill=255);ink(C,np.asarray(im,np.float32)/255,FORM,op)
FORM=(58,66,74)
def rules(C,segs,op=.7):
    m=np.zeros((F,CW),np.float32)
    for x0,y0,x1,y1 in segs:cv2.line(m,(x0,y0),(x1,y1),1.,3)
    ink(C,m,FORM,op)
def front(C,k,c,name,colour):
    L,Rr=612,CW-44
    rules(C,[(L,84,Rr,84),(L,262,Rr,262),(L,362,Rr,362),(L,466,Rr,466)])
    form(C,'STAFF CARD',L,46,32,bold=True);form(C,f'COPY {k+1} OF 6',Rr-165,50,25)
    form(C,'NAME',L,94);form(C,'REPLACES',L,274);form(C,'LAST SEEN',L,376)
    if name:p.marker(C,name,L+18,134,500,500+k,rot=[-2,1,-1.5,-2,1.5,-2][k],size=138)
    v.matrix(C,L-8,300,c['who'],30,bold=True,seed=20+k,edge=10)
    # crossed out in biro, two goes at it
    w=len(c['who'])*30;r=np.random.default_rng(k+9);m=np.zeros((F,CW),np.float32);t=np.linspace(0,1,40)
    for q in(0,1):
        pts=np.stack([L-4+t*(w+22),333+q*9+r.uniform(-5,5)*(1-2*t)+2.2*np.sin(t*7+k+q)],1);cv2.polylines(m,[np.int32(pts*16)],False,1.,4,cv2.LINE_AA,4)
    ink(C,blur(m,.9),v.BIRO,.86)
    v.matrix(C,L-8,404,c['seen'],27,seed=40+k,edge=10)
    I,A=v.print_(c['still'],c['crop'],470,372,60+k*11,gain=c.get('gain',1.05))
    f=min(1.,(F-118)/I.shape[0]);I=cv2.resize(I,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);A=np.ones(I.shape[:2],np.float32)
    rot=[-1.3,1.1,-.9,1.4,-1.1,.9][k];put(C,I,A,306,246,rot,.34,4);tape(C,[4,5,6,4,5,6][k],306+[110,120,90,100,120,-120][k],30,[88,93,86,91,94,87][k],170,72)
    (font,col),txt,sz=c['note'];pen(C,[txt],62,F-104+(8 if sz<55 else 0),sz,font,col,1,90+k,op=.9)
    n=c['mark'];v.stamp(C,n,1010,418,[-7,6,-5,-6,7,-8][k],{'NOT STAFF':44,'PROMOTE':50}.get(n,52),30+k)
def back(C,k,c):
    rules(C,[(60,112,CW-60,112),(60,206,CW-60,206)]+[(60,y,CW-60,y) for y in(312,392,472)],.55)
    v.matrix(C,50,34,'CONFIDENTIAL',34,bold=True,seed=70+k,edge=10);form(C,'DO NOT LEAVE ON THE PRINTER',CW-60-404,64,25)
    ink(C,typed(CW,F,["Tonight you're "+c['you']+'.'],42,360+k,x0=60,y0=132),(36,34,42),.92)
    form(C,'DUTIES',60,222);ink(C,typed(CW,F,c['job'],42,380+k,lead=80/42,x0=60,y0=258),(36,34,42),.92)
def page(names,out,colour=True):
    C=np.full((PH,PW,3),255,np.float32)
    for k,c in enumerate(CAST):
        if k>=len(names):continue
        small(k);a=stock(k,c,colour);b=a[:F][::-1,::-1].copy();back(b,k,c);a[:F]=b[::-1,::-1];f=a[F:].copy();front(f,k,c,names[k],colour);a[F:]=f
        x,y=X0+k%2*CW,Y0+k//2*CH;C[y:y+CH,x:x+CW]=a
    for m in(s,p,v):m.W,m.H=PW,PH
    D=np.zeros((PH,PW),np.float32)
    for gx in(X0,X0+CW,X0+2*CW-1):
        for y in range(Y0,Y0+3*CH,34):D[y:y+17,gx-1:gx+1]=1
    for q in range(4):
        for x in range(X0,X0+2*CW,34):D[Y0+q*CH-1:Y0+q*CH+1,x:x+17]=1
    for q in range(3):
        for x in range(X0,X0+2*CW,16):D[Y0+q*CH+F:Y0+q*CH+F+2,x:x+4]=.8
    p.paste_typed(C,['Cut the dashes, fold the dots. The photo faces the table, the secret job faces the guest.'],470,Y0+3*CH+34,28,900,col=(80,80,80));ink(C,D,(120,120,120),.75)
    C+=1.2*np.random.default_rng(5).normal(0,1,(PH,PW,1)).astype(np.float32)
    if not colour:g=C.mean(2);g=np.clip((g-20)/(228-20),0,1)*255;C=np.dstack([g]*3)
    o=np.clip(C,0,255).astype(np.uint8);cv2.imwrite(out+'.png',o);cv2.imwrite(out+'.jpg',cv2.resize(o,None,fx=.6667,fy=.6667,interpolation=cv2.INTER_AREA),[1,90])
if __name__=='__main__':
    N=['Josh','Priya','Alexandra','Jordan','Sam','Leo'];page(N,'out/cards');page(N,'out/cards-black',False);print('ok')
