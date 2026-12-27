"""Transformers, piece 2: place cards. A window card off six lots at the car yard, one per guest. The guest is the buyer, the vehicle is who they are tonight.
Fold on the dots: the photo faces the table, the secret job faces the guest. No actor's face in any still."""
import cv2,numpy as np
from PIL import Image,ImageDraw
import sheet as s,place as p,review as v,sale
from sheet import T,rd,noise,blur,ink,put,tape,typed,fnt,pen
from sale import ft,FORM,BIRO,machfit
PW,PH=2480,3508;CW,CH=1180,1090;F=CH//2;X0=(PW-2*CW)//2;Y0=70;GR=s.GR
SHORT='Transformers (2007), Paramount. Still via TMDB.'
def small(k):
    for m in(s,p,v):m.W,m.H=CW,F
    s.GR=p.GR=GR[k*211:k*211+F,k*170:k*170+CW]
CAST=[
 dict(you='Bumblebee',still=22,crop=(.36,.05,.84,.72),car='Camaro, yellow',runs='when it wants to',mark='SOLD',note='talks through the radio',job=['Your voice box is broken. Answer','three questions with a line from','a song. Humming counts.'],col=(252,226,128),gain=1.35),
 dict(you='Optimus Prime',still=43,crop=(.28,.0,.80,.73),car='Truck, flames',runs='on speeches',mark='OVERSIZE',note='will not fit in the garage',job=['Stand up once and make a grand','speech about something small.','The salt will do.'],col=(200,219,238),gain=1.05),
 dict(you='Ratchet',still=54,crop=(.64,.0,.96,.45),car='Rescue truck',runs='into power lines',mark='SERVICED',note='he owes us for the lights',job=["You're the medic. Look two people","over and tell them what's wrong.",'Nobody asked. Be kind about it.'],col=(212,232,160),gain=1.45),
 dict(you='Bonecrusher',still=12,crop=(.46,.02,1.,.78),car='Mine clearer',runs='through traffic',mark='RECALLED',note='there was a bus in the way',job=["You don't go around things. When",'you want something, reach straight','across the table. Say beep.'],col=(246,206,160),gain=1.08),
 dict(you='Megatron',still=48,crop=(.14,.0,.76,.87),car='Jet, silver',runs='cold',mark='ON ICE',note='keep the freezer shut',job=['You run the ice tonight. Nobody',"gets a cube until they've said your",'name properly. You decide.'],col=(236,240,244),gain=1.12),
 dict(you='the AllSpark',still=70,crop=(.0,.0,.62,.87),car='Cube, no wheels',runs='everything else',mark='NOT A CAR',note='keep it away from the phone',job=['Anything you touch comes alive.','Pick two things on the table and','do their voices.'],col=(248,204,208),gain=1.75)]
# each one's own paint: main colour, stripe
PAINT=[((30,28,32),(30,28,32)),((26,56,142),(196,32,38)),((62,98,22),(206,44,32)),((112,66,24),(60,40,24)),((58,62,84),(120,34,130)),((8,92,90),(8,92,90))]
def stock(k,c,colour):
    a=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);g=1+(a/a.mean()-1)*.42;g=np.roll(g,(-k*97,-k*140),(0,1))[:CH,:CW]
    return g*np.array(c['col'][::-1] if colour else (250,250,250),np.float32)*(1+.007*noise(CH,CW,300,k+3))[...,None]
def plate(C,draw,seed,op=.92,col=FORM):
    im=Image.new('L',(CW,F),0);draw(ImageDraw.Draw(im));m=blur(np.asarray(im,np.float32)/255,.7);ink(C,m*np.clip(1+.05*noise(F,CW,3,seed)-.10*(noise(F,CW,2.2,seed+1)>2.1),.5,1),col,op)
def stripes(C,k,flip):
    x=lambda a,b:(CW-b,0,CW-a,F) if flip else (a,0,b,F)
    plate(C,lambda d:d.rectangle(x(0,17),fill=255),51+k,col=PAINT[k][0]);plate(C,lambda d:d.rectangle(x(25,33),fill=255),53+k,col=PAINT[k][1])
def front(C,k,c,name,colour):
    L,Rr=612,CW-44
    def form(d):
        pass
        for y in(262,362,466):d.line((L,y,Rr,y),fill=255,width=3)
        for t,y in(('SOLD TO',92),('VEHICLE',268),('RUNS',370)):d.text((L,y),t,font=ft('Oswald',25,500),fill=255)
    def bar(d):d.rectangle((L,26,Rr,88),fill=255);d.text((L+18,57),f'LOT {k+1}',font=ft('Oswald',46,700),fill=0,anchor='lm');d.text((Rr-18,57),"BOLIVIA'S",font=ft('AlfaSlabOne-Regular',34),fill=0,anchor='rm')
    plate(C,form,11+k);plate(C,bar,31+k,col=PAINT[k][0]);stripes(C,k,0)
    if name:p.marker(C,name,L+18,146,500,500+k,rot=[-2,1,-1.5,-2,1.5,-2][k],size=124)
    def fits(t,x,y,rot,sd):
        z=84
        while fnt('ReenieBeanie',z).getlength(t)*1.06>Rr-x:z-=2
        pen(C,[t],x-40,y+int((84-z)*.8),z,'ReenieBeanie',BIRO,rot,sd)
    fits(c['car'],L+92,250,-.6,120+k);fits(c['runs'],L+70,352,.5,130+k)
    v.CREDIT=SHORT;I,A=v.print_(c['still'],c['crop'],470,372,60+k*11,gain=c['gain'])
    f=min(1.,(F-118)/I.shape[0]);I=cv2.resize(I,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);A=np.ones(I.shape[:2],np.float32)
    put(C,I,A,306,246,[-1.3,1.1,-.9,1.4,-1.1,.9][k],.34,4);tape(C,[4,5,6,4,5,6][k],306+[110,120,90,100,120,-120][k],30,[88,93,86,91,94,87][k],170,72)
    pen(C,[c['note']],62,F-104,74,'ReenieBeanie',BIRO,1,90+k,op=.9)
    v.stamp(C,c['mark'],1030,507,[-3,2,-2,-3,2,-3][k],40,30+k)
def back(C,k,c):
    def form(d):
        d.text((60,30),"TONIGHT YOU'RE",font=ft('Oswald',32,600),fill=255);d.text((CW-60,30),'GLOVEBOX COPY, FOR THE DRIVER ONLY',font=ft('Oswald',27,500),fill=255,anchor='ra')
        for y in(206,312,392,472):d.line((60,y,CW-60,y),fill=255,width=3)
        d.text((60,214),'HOW IT DRIVES',font=ft('Oswald',25,500),fill=255)
    t=c['you'].upper();plate(C,form,71+k);stripes(C,k,1);plate(C,lambda d:d.text((56,140),t,font=machfit(t,CW-125,132),fill=255,anchor='lm'),81+k,col=PAINT[k][0])
    ink(C,typed(CW,F,c['job'],42,380+k,lead=80/42,x0=60,y0=258),(36,34,42),.92)
def page(names,out,colour=True):
    C=np.full((PH,PW,3),255,np.float32)
    for k,c in enumerate(CAST):
        if k>=len(names):continue
        small(k);a=stock(k,c,colour);b=a[:F][::-1,::-1].copy();back(b,k,c);a[:F]=b[::-1,::-1];f=a[F:].copy();front(f,k,c,names[k],colour);a[F:]=f
        x,y=X0+k%2*CW,Y0+k//2*CH;C[y:y+CH,x:x+CW]=a
    for m in(s,p,v):m.W,m.H=PW,PH
    s.GR=p.GR=GR;D=np.zeros((PH,PW),np.float32)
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
