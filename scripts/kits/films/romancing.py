"""Romancing the Stone (1984). A shy romance novelist flies to Colombia to save her sister and ends up in the jungle with a rough-edged adventurer, chasing a huge emerald.
Showpiece: the treasure map, which only gives up its heart when you fold the middle away. Door: the back of the wrong bus. Place: a cut emerald. Game: pulp novel. Invite: a dog-eared Joan Wilder paperback with the guest as the star."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Romancing the Stone (1984)";KEY='romancing-the-stone-1984';PRE='rts'
STILLS={'both':(8,),'jack':(14,),'ralph':(16,),'pair':(10,),'stone':(9,),'river':(15,),'village':(18,),'hide':(6,)
}
CREDIT="Romancing the Stone (1984), 20th Century Fox. Still via TMDB.";SHORT='Romancing the Stone (1984). Still via TMDB.'
INK=(32,30,26);JUNGLE=(34,84,56);EMERALD=(30,150,100);ROSE=(200,60,90);TAN=(226,204,160);CREAM=(250,244,230)
S=lambda i:f'rts-{i}'
CAST=[dict(n='Joan Wilder',st='both',f=(.27,.4,.72),job='You write romance novels. Narrate the meal as if it were the big ending of a book.'),
 dict(n='Jack Colton',st='both',f=(.74,.35,.7),job='You live off the land. Offer to carry any plate that looks heavy.'),
 dict(n='Ralph',st='ralph',f=(.51,.36,.72),g=1.15,job='You are always one step behind. Arrive late to every course, very sure of yourself.'),
 dict(n='Joan and Jack',st='pair',f=(.57,.28,.56),job='You are a team now. Pick a partner and clear the table together.'),
 dict(n='El Corazon',st='stone',f=(.38,.42,.84),job='You are the biggest emerald in the world. Shine. Compliment the green food.'),
 dict(n='The River',st='river',f=(.46,.44,.86),job='You sweep everyone along. Keep the conversation flowing when it goes quiet.')]
VEL=(40,26,44)
stock=lambda k:VEL
NAME=dict(x=640,y=330,w=430,s=116)
GSTOCK=[CREAM,(238,232,214)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1346,w=720,s=112,f='felt',rot=-1,col=[32,30,26],a='m'),host=dict(x=400,y=1502,w=480,s=92),day=dict(x=400,y=1614,w=310,s=92),time=dict(x=745,y=1614,w=150,s=92))
def gem(p,x,y,s=1.,col=INK):
    p.draw(lambda d:d.polygon([(x-16*s,y-8*s),(x-8*s,y-18*s),(x+8*s,y-18*s),(x+16*s,y-8*s),(x,y+20*s)],outline=255,width=3),col,1.)
Y_=(250,196,40);R_=(206,44,40);B_=(34,92,170);G_=(30,136,84);W_=(250,246,232);O_=(238,120,36)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else G_,7701,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    if not low:tone(p,(1.04+.05*noise(3508,2480,500,3)-.16*(((np.mgrid[0:3508,0:2480][1]-1240)/1240.)**2)).astype(np.float32))
    def disc(x,y,R,C):
        for r,c in zip((1,.76,.52,.28),C):
            if low:p.draw(lambda d:d.ellipse((x-r*R,y-r*R,x+r*R,y+r*R),outline=255,width=5),TONER)
            else:p.draw(lambda d:d.ellipse((x-r*R,y-r*R,x+r*R,y+r*R),fill=255),c,1.)
        for i in range(16):
            a=i*np.pi/8;poly(p,[(x+R*.98*np.cos(a),y+R*.98*np.sin(a)),(x+R*.78*np.cos(a-.13),y+R*.78*np.sin(a-.13)),(x+R*.78*np.cos(a+.13),y+R*.78*np.sin(a+.13))],C[2],1.,3)
    def tri(y,h,n,c1,c2,x0=90,x1=2390):
        w=(x1-x0)/n;p.block(x0,y,x1,y+h,c1,0,1.,5)
        for i in range(n):poly(p,[(x0+i*w,y+h),(x0+(i+1)*w,y+h),(x0+(i+.5)*w,y)],c2,1.,4)
    # the destination board
    wipe(p,170,130,2310,520);p.block(170,130,2310,520,(24,24,28),30,1.,10)
    if not low:p.box(196,156,2284,494,Y_,7,20)
    p.hand(1240,388,'CARTAGENA','PermanentMarker',210,p.on(W_),0,2,1500,'m');sketch(p,[(430,360),(900,300),(1400,350),(2050,290)],p.on(R_,TONER),30,5,amp=8);p.text(1240,478,'SOMEWHERE ELSE','Oswald',74,p.on(Y_),'ms',1500,wt=600)
    tri(600,110,22,Y_,R_);tri(1990,110,22,B_,Y_)
    # the back window
    wipe(p,330,760,2150,1930);p.block(330,760,2150,1930,W_,120,1.,10);p.block(372,802,2108,1888,(30,28,30),90,1.,0)
    p.cut(S('village'),(.0,.0,1,1),1700,1050,1240,1345,lambda d,w,h:d.rounded_rectangle((0,0,w,h),150,fill=255),0,1.12);p.text(2040,1848,CREDIT,'CourierPrime-Regular',20,W_,'rs')
    for x in(200,2280):
        for y,c in((900,(R_,Y_,B_,W_)),(1220,(B_,W_,R_,Y_)),(1540,(O_,B_,Y_,W_)),(1820,(Y_,R_,W_,B_))):disc(x,y,118 if y<1800 else 108,c)
    # painted panel
    wipe(p,90,2130,2390,2960);p.block(90,2130,2390,2960,R_,40,1.,10)
    if not low:p.box(124,2164,2356,2926,Y_,10,26)
    p.text(1240,2440,'WRONG BUS','Bevan',300,p.on(Y_),'ms',1900);p.text(1240,2610,'STAY FOR DINNER ANYWAY','Oswald',150,p.on(W_),'ms',1900,wt=600)
    for i,t in enumerate(('The next one may be a while. It may also have goats.','Pack light. Heels will be dealt with.')):p.text(1240,2750+i*112,t,'IMFell',92,p.on(W_),'ms',2000)
    # bumper
    wipe(p,0,3030,2480,3290);p.block(0,3030,2480,3290,(206,208,206),20,1.,10)
    if not low:shade(p,0,3030,2480,3290,.5)
    p.block(880,3070,1600,3250,Y_,14,1.,8);p.text(1240,3214,'RTS 1984','BarlowCondensed-Bold',150,p.on((24,24,28)),'ms',660)
    for x in(300,2180):
        for o,c in((-90,(200,30,30)),(90,(240,140,30))):
            p.draw(lambda d:d.ellipse((x+o-72,3088,x+o+72,3232),outline=255 if low else None,fill=None if low else 255,width=7),c if not low else TONER,1.)
            if not low:puff(p,ring(x+o,3160,72),.6,0)
    p.text(1240,3430,'Romancing the Stone tonight, with dinner','Lobster',118,p.on(W_),'ms',2200)
    return p.out('door-black' if low else 'door')
def palm(p,x,y,s,col,seed=0):
    r=np.random.default_rng(seed);path(p,curve([(x,y),(x+4*s*r.normal(),y-22*s),(x+6*s*r.normal(),y-46*s)],8),col,max(4,int(s*2.2)));X,Y=x,y-46*s
    for a in(-2.9,-2.3,-1.57,-.85,-.25):q=a+r.normal(0,.1);path(p,curve([(X,Y),(X+17*s*np.cos(q),Y+17*s*np.sin(q)-4*s),(X+30*s*np.cos(q),Y+30*s*np.sin(q)+10*s)],8),col,max(4,int(s*2.2)))
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (228,204,154),7703,low,tex='Paper006',amt=1.);p.CREDIT=CREDIT;SP=(92,58,34)
    FA,FB=840,1640
    if not low:
        yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);e=np.minimum.reduce([xx,yy,2480-xx,3508-yy]);tone(p,(1-.42*np.exp(-e/90)+.05*noise(3508,2480,260,5)-.10*np.clip(noise(3508,2480,420,8)-.6,0,2)).astype(np.float32))
        for f in(FA,FB):tone(p,(1-.16*np.exp(-((np.arange(60)-26)/7)**2)[None,:]+.10*np.exp(-((np.arange(60)-40)/6)**2)[None,:])*np.ones((3508,1),np.float32),f-30,0)
        coffee(p,2150,420,120,seed=4)
    # the two lagoons. folded, they are one heart
    hy=1560;t=np.linspace(0,np.pi,60);hx=16*np.sin(t)**3;hv=-(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t));k=33
    EM=(34,150,104)
    L=[(FA-k*a,hy+k*b) for a,b in zip(hx,hv)];R=[(FB+k*a,hy+k*b) for a,b in zip(hx,hv)]
    top=hy+k*hv[0];bot=hy+k*hv[-1]
    M=curve([(FA,top),(970,1500),(1120,1660),(1280,1560),(1460,1690),(FB,top)],14);N=curve([(FB,bot),(1480,1860),(1300,1760),(1130,1850),(980,1720),(FA,bot)],14)
    if low:path(p,L,TONER,10);path(p,R,TONER,10)
    else:
        p.draw(lambda d:(d.polygon(L+[(FA,top)],fill=255),d.polygon(R+[(FB,top)],fill=255)),EM,.92,2)
        for P,f in((L,FA),(R,FB)):                       # cut like a stone, if you look twice
            c=(f,hy-20);s=-1 if f==FA else 1
            for i in range(0,60,8):path(p,[P[i],(f+s*.42*abs(P[i][0]-f),hy+(P[i][1]-hy)*.42)],(150,230,190),5)
            path(p,[(f+s*.42*abs(a-f),hy+(b-hy)*.42) for a,b in P],(150,230,190),6)
        path(p,L,SP,9);path(p,R,SP,9)
    RV=M+N;poly(p,RV,(126,176,160),.9,5);path(p,M,p.on(SP),8);path(p,N,p.on(SP),8)
    for i in range(6):x=930+i*115;path(p,curve([(x,1660+(i%2)*40),(x+30,1648+(i%2)*40),(x+62,1662+(i%2)*40)],8),p.on((60,110,100)),5)
    ink=p.on(SP)
    # the country round it
    def peak(x,y,s):path(p,[(x-90*s,y),(x-20*s,y-130*s),(x+10*s,y-90*s),(x+40*s,y-140*s),(x+110*s,y)],ink,8);[path(p,[(x+40*s+i*14*s,y-120*s+i*26*s),(x+20*s+i*14*s,y-60*s+i*18*s)],ink,5) for i in range(4)]
    for x,y,s in((240,830,1.),(430,800,.9),(600,840,1.),(1830,830,1.),(2030,800,1.1),(2260,840,1.)):peak(x,y,s)
    r=np.random.default_rng(7)
    for x,y in((180,1850),(290,1960),(170,2070),(960,1160),(1090,1230),(1500,1180),(1400,1110),(2400,1260),(2350,1880),(2260,1990),(2380,2090),(950,2060),(1080,2140),(1480,2120),(1560,2040)):palm(p,x,y,2.1,ink,int(x))
    # the forked tree and the falls
    path(p,curve([(1240,1260),(1236,1150),(1240,1060)]),ink,26);path(p,curve([(1240,1066),(1180,980),(1190,860)]),ink,20);path(p,curve([(1240,1066),(1310,980),(1296,850)]),ink,20)
    for i in range(7):path(p,curve([(2000+i*22,2150),(1994+i*22,2260),(2002+i*22,2380)],8),p.on((60,130,120)),7)
    path(p,curve([(1900,2150),(1950,2130),(2000,2150)]),ink,9);path(p,curve([(2140,2150),(2200,2126),(2260,2156)]),ink,9)
    # the way
    path(p,curve([(300,2330),(520,2240),(640,2180),(760,2230),(1000,2300),(1240,2240),(1330,2000),(1500,1960),(1700,2130),(1940,2290)],20),p.on(R_),14,62)
    for s in(-1,1):path(p,[(300-46,2330-46*s),(300+46,2330+46*s)],p.on(R_),18)
    for s in(-1,1):path(p,[(2060-46,2440-46*s),(2060+46,2440+46*s)],p.on(R_),18)
    F_='IMFell';p.text(1240,1330,"The Devil's Fork",F_,72,ink,'ms',560);p.text(2070,2100,'the falls',F_,80,ink,'ms');p.text(430,920,'bandits, probably',F_,68,ink,'ms');p.text(2040,920,'more bandits',F_,68,ink,'ms');p.text(1240,1945,'nothing to see here',F_,62,ink,'ms',560)
    for t_,x,a in(('EL COR',FA-14,'rs'),('AZON',FB+14,'ls')):p.text(x,1112,t_,'PlayfairSC-Black',180,p.on((20,110,72)),a)
    bl=p.on((30,50,140));H=lambda x,y,t,w=None,z=96,r_=-2,a='m':p.hand(x,y,t,'ReenieBeanie',z,bl,r_,int(x+y)%83,w,a)
    H(420,2450,'bus stopped here',700);H(420,2540,'(wrong bus)',500);H(1240,2420,'mudslide. ruined the blouse',740);H(1240,2510,'best bit of the trip',740);H(2060,2560,'X. do not tell Ralph',720)
    # title and the fold
    p.text(1240,300,'El mapa','Rye',210,ink,'ms',740);p.text(1240,410,'looks like two ponds and a river','IMFell',60,ink,'ms',740)
    for f,t_ in((FA,'A'),(FB,'B')):
        p.lines([(f,0,f,3508)],p.on((150,110,70),(130,130,130)),3)
        for y in(520,2600):p.cut_dot(f,y,52,W_,ink,7);p.text(f,y+2,t_,'PlayfairSC-Black',70,ink,'mm')
    H(420,330,'hold on.',None,130,-4);H(420,450,'fold it so A meets B',740,112,-4);H(2060,330,'two halves.',None,130,3);H(2060,450,'of what?? fold it, Jack',740,112,3)
    p.photo(S('hide'),(.03,0,1,1),700,400,420,3060,-2,1.05,border=22,tapes=((-.95,-1,34),(.95,-1,-34)));p.photo(S('stone'),(.02,0,.86,.95),700,450,2060,3060,2,1.1,border=22,tapes=((-.95,-1,34),(.95,-1,-34)))
    p.text(1240,2900,'Romancing','Lobster',170,p.on(R_),'ms',740);p.text(1240,3050,'the Stone','Lobster',170,p.on((20,110,72)),'ms',740);p.text(1240,3170,'with dinner','Lobster',110,ink,'ms',740);H(1240,3320,'map folds. story does not',740,96,-1)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);tone(p,(1.5-1.1*(((xx-300)/620)**2+((yy-260)/420)**2)**.7+.10*noise(F,CW,2.4,k+1)).clip(.62,1.5).astype(np.float32))
    else:p.box(4,4,CW-4,F-4,TONER,5)
    cx,cy=290,272
    def oct_(w,h,q):return [(cx-w+q,cy-h),(cx+w-q,cy-h),(cx+w,cy-h+q),(cx+w,cy+h-q),(cx+w-q,cy+h),(cx-w+q,cy+h),(cx-w,cy+h-q),(cx-w,cy-h+q)]
    O=[oct_(250,246,84),oct_(214,210,72),oct_(178,174,58)]
    if not p.low:p.draw(lambda d:d.polygon([(a+8,b+14) for a,b in O[0]],fill=255),(30,190,120),.45,26)
    wipe(p,cx-250,cy-246,cx+250,cy+246);LT=(1.5,1.16,.86,.62,.55,.72,1.0,1.34)
    for j in(0,1):
        for i in range(8):
            a,b=O[j],O[j+1];m=(i+1)%8;v=LT[i]*(1. if j==0 else 1.18);col=tuple(int(min(255,q*v+(24 if v>1.3 else 0))) for q in(26,148,96));poly(p,[a[i],a[m],b[m],b[i]],col,1.,4)
            if not p.low:path(p,[a[i],b[i]],(170,240,205),3)
    if not p.low:path(p,O[0]+O[0][:1],(130,230,180),4);path(p,O[1]+O[1][:1],(170,240,205),3)
    w,h=356,348;p.cut(S(c['st']),crop(c,w/h),w,h,cx,cy,lambda d,a,b:d.polygon([(x*a,y*b) for x,y in((58/w,0),(1-58/w,0),(1,58/h),(1,1-58/h),(1-58/w,1),(58/w,1),(0,1-58/h),(0,58/h))],fill=255),0,c.get('g',1.06));path(p,O[2]+O[2][:1],p.on((170,240,205)),5)
    # the jeweller's tag
    T=[(600,130),(1116,130),(1116,452),(600,452),(566,400),(566,182)]
    if not p.low:p.draw(lambda d:d.polygon([(a+6,b+9) for a,b in T],fill=255),(0,0,0),.6,7)
    poly(p,T,(250,246,234),1.,6);p.draw(lambda d:d.ellipse((582,278,606,302),outline=255,width=5),p.on((120,90,50)));path(p,curve([(594,290),(566,300),(548,330)]),p.on((236,214,160)),5)
    p.text(856,198,c['n'],'Lobster',58,p.on((20,110,72)),'ms',460);p.lines([(636,362,1090,362)],p.on((120,90,50)),3);p.text(856,420,'ONE OF A KIND. DO NOT SWALLOW','Oswald',34,INK,'ms',450,wt=600)
    p.text(CW-20,F-14,SHORT,'CourierPrime-Regular',12,p.on((180,160,190)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,118,(20,110,72),0,1.,5);p.text(60,86,'Chapter one','Lobster',80,p.on((250,226,140)),'ls',640);p.text(CW-60,80,c['n'],'Oswald',46,p.on(CREAM),'rs',420,wt=600);job(p,c,60,160,1060,59,'IMFell',lead=1.2);p.text(60,506,'Do not spoil the ending.','Lobster',54,p.on(ROSE),'ls',1060)
def card(p,n):
    c1=(ROSE,JUNGLE)[n];c2=(JUNGLE,ROSE)[n]
    p.text(90,240,'Pulp novel','Lobster',150,c1,'ls',1480)
    p.text(90,360,'TELL THE CLIFFHANGER. THE TABLE VOTES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick an opening line below and carry on the story for thirty seconds, as dramatic as you can, and stop on a cliffhanger. The table votes thumbs up or down. Thumbs up from most of the table and you score.','IMFell',48,1480,INK,1.28)
    L=['The bus stopped in the middle of nowhere...','The map was folded inside the menu...','Someone at the next table was watching...','The river was rising fast...','The crocodile was not alone...','The last bite of cake held a secret...']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'IMFell',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'EMERALDS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,140,120),2)
        for q in range(5):gem(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes, then writes the sequel.','IMFell',44,INK,'ls',1480)
COV=((170,30,60),(24,96,70),(210,110,30),(90,40,110),(20,110,84),(26,84,140))
def invite(k):
    p=Page(IW,IH,COV[k],7740+k,tex='Paper006',amt=.8);p.CREDIT=SHORT;c=CAST[k]
    if not p.low:yy,xx=np.mgrid[0:IH,0:IW].astype(np.float32);e=np.minimum.reduce([xx,yy,IW-xx,IH-yy]);tone(p,(1+.16*np.cos(yy/IH*3.)+.03*noise(IH,IW,120,k)).astype(np.float32));p.paint((np.exp(-e/7)*np.clip(.5+.5*noise(IH,IW,18,k+3),0,1)).astype(np.float32),(246,234,206),.9,0,0,False)
    path(p,[(64,-5),(58,900),(66,IH+5)],(250,236,200),3);G=(252,222,130)
    p.text(560,210,'Joan Wilder','Lobster',170,G,'ms',880);p.text(560,284,'AUTHOR OF QUITE A FEW OF THESE','Oswald',42,(255,244,220),'ms',860,wt=500)
    p.bleed(S(c['st']),crop(c,1080/700,True),0,330,IW,700,c.get('g',1.08));p.lines([(0,330,IW,330),(0,1030,IW,1030)],G,8)
    p.text(560,1146,'Dinner in the Jungle','Lobster',110,G,'ms',900)
    def strip(q):q.text(40,52,'STARRING','Oswald',40,ROSE,'ls',300,wt=600);q.lines([(40,196,q.W-40,196)],INK,3)
    def rows(q):
        for y,s in((116,'HOST'),(228,'WHEN')):q.text(40,y,s,'Oswald',46,(20,110,72),'ls',200,wt=600);q.lines([(220,y+22,q.W-40,y+22)],INK,3)
    p.slip(550,1290,860,210,0,(252,246,230),strip,7750+k);p.slip(550,1550,860,280,0,(252,246,230),rows,7760+k)
    p.text(560,1776,'Romancing the Stone, with dinner','Lobster',62,(255,244,220),'ms',880);p.text(560,1846,'Slightly damp. Been through a river','Oswald',40,G,'ms',880,wt=500)
    poly(p,[(IW-120,IH),(IW,IH-120),(IW,IH)],(236,222,190),1.);poly(p,[(IW-120,IH),(IW,IH-120),(IW-104,IH-104)],(206,186,146),1.)
    return p
TABLE=(24,40,30);ORDER="arepas|empanadas|fruit cups|sancocho|snapper|emerald jelly|iced coffee"
META={'host':'a romance novelist who has just come back from the jungle','door':('Door sign: wrong bus','The back of a hand painted Colombian bus with Joan and Jack in the rear window. Stay for dinner anyway'),'show':('The fold away treasure map','A hand inked jungle map with two green lagoons. Fold the middle away so A meets B and the heart turns up'),'place':('Cut emerald place cards','Six big emeralds with the photo in the flat of the stone and the name on a jeweller\'s tag'),'game':('Pulp novel','Carry on a dramatic opening line for thirty seconds and stop on a cliffhanger, the table votes, then emeralds for the food'),'whole':'The Romancing the Stone kit laid out flat: a wrong bus door sign, a fold away treasure map, emerald place cards, a pulp novel game card and a paperback invite','inside':['The back of the wrong bus for the door','A treasure map that folds to find the stone','An emerald and a chapter for each guest','A pulp novel card for the table',"A Joan Wilder paperback for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
