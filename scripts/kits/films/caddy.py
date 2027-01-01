"""Caddyshack (1980). Summer at Bushwood Country Club: caddies, a judge, a rich loudmouth, a zen golfer and a groundskeeper at war with one gopher.
Showpiece: Carl's own map of the gopher's tunnels, dance floor included. Door: the pool notice for caddy day, with something floating in the water. Place: the photo pops out of a fresh gopher hole on the green. Game: gopher holes, find the other player's three gophers. Invite: a guest scorecard on very loud golf trousers."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Caddyshack (1980)";KEY='caddyshack-1980';PRE='cs'
STILLS={
 'ty':(11,),
 'carl':(8,),
 'gopher':(2,),
 'green':(4,),
 'spray':(10,)
}
CREDIT="Caddyshack (1980), Orion Pictures and Warner Bros. Still via TMDB.";SHORT='Caddyshack (1980). Still via TMDB.'
INK=(26,34,28);GRN=(30,96,56);DGRN=(18,60,34);FAIR=(150,196,110);SAND=(232,214,170);CREAM=(248,244,230);RED=(196,40,40);BROWN=(120,80,46);NAVY=(28,40,82)
S=lambda i:f'cs-{i}'
CAST=[dict(n='Ty Webb',st='ty',f=(.205,.42,.56),g=1.08,job='You never keep score and you always win. Give one person a calm piece of advice that makes no sense, then refuse to explain it.'),
 dict(n='Judge Smails',st='ty',f=(.47,.3,.54),g=1.08,job='You are a terrible loser. If anyone beats you at anything tonight, demand a rematch, then lose that too.'),
 dict(n='Carl Spackler',st='carl',f=(.47,.3,.58),g=1.25,job='You are the groundskeeper and the garden is yours. Keep an eye on the floor all night and report any movement under the table.'),
 dict(n='The Gopher',st='gopher',f=(.53,.48,.62),g=1.15,job='Nobody can catch you. Every time someone looks away, move one small thing on the table. Never get caught doing it.'),
 dict(n='The Sprinkler',st='spray',f=(.5,.5,1.),g=1.2,job='You come on at the worst moment. Top up every water glass at the table, whether they want it or not.'),
 dict(n='The Caddy',st='green',f=(.37,.42,.8),g=1.08,job='You carry everything and say nothing. Pass every dish that needs passing, and hold the flag for anyone telling a long story.')]
stock=lambda k:CREAM
NAME=dict(x=835,y=290,w=520,s=122,a='m',rot=-1)
GSTOCK=[CREAM,(244,246,236)]
DISH=dict(x=110,y=(1830,1920),w=790,s=40)
FIELDS=dict(guest=dict(x=640,y=1136,w=620,s=100,f='felt',rot=-1,col=[26,34,28],a='m'),host=dict(x=340,y=1256,w=600,s=84),day=dict(x=340,y=1372,w=340,s=84),time=dict(x=730,y=1372,w=200,s=84))
def flag(p,x,y,s=1.,col=RED):
    """a pin flag in a hole, for scores"""
    p.lines([(x,y-60*s,x,y+40*s)],INK,max(3,int(5*s)))
    p.draw(lambda d:d.polygon([(x,y-60*s),(x+44*s,y-46*s),(x,y-32*s)],fill=255),p.on(col,TONER),1.)
    p.draw(lambda d:d.ellipse((x-22*s,y+32*s,x+22*s,y+46*s),outline=255,width=3),INK)
def turf(p,x0,y0,x1,y1,a=(70,142,66),b=(88,164,78),band=150,seed=1):
    """mown grass from above, in stripes"""
    if p.low:return
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1));h,w=y1-y0,x1-x0;xx=np.arange(w)[None]+np.arange(h)[:,None]*.35;k=(np.sin(xx/band*np.pi)>0).astype(np.float32);k=blur(k,5)[...,None];C=np.array(a[::-1],np.float32)*(1-k)+np.array(b[::-1],np.float32)*k
    C*=(1+.09*noise(h,w,2.6,seed)+.07*streak(h,w,seed+1,3,10)+.04*noise(h,w,70,seed+2))[...,None];p.C[y0:y1,x0:x1]=C
def mound(p,x,y,r,seed=1,sq=1.):
    """dug up dirt round a hole"""
    g=np.random.default_rng(seed);P=curve([(x+r*(1+g.uniform(-.1,.13))*np.cos(a),y+r*sq*(1+g.uniform(-.1,.13))*np.sin(a)) for a in np.linspace(0,2*np.pi,22,False)],6,True);clear(p,P)
    if p.low:p.draw(lambda d:d.line(P,fill=255,width=6),TONER);return
    p.draw(lambda d:d.polygon([(a+6,b+12) for a,b in P],fill=255),(20,30,14),.5,12);poly(p,P,(128,86,52),1.,4,(92,60,36));m,X,Y=inside(p,P,2);h,w=m.shape;tone(p,(1+m*(.16*noise(h,w,9,seed)+.13*noise(h,w,3,seed+1)+.1*noise(h,w,34,seed+2))).astype(np.float32),X,Y)
    for _ in range(26):a=g.uniform(0,6.3);d=r*g.uniform(.95,1.3);s=g.uniform(3,10);p.draw(lambda D,a=a,d=d,s=s:D.ellipse((x+d*np.cos(a)-s,y+d*sq*np.sin(a)-s,x+d*np.cos(a)+s,y+d*sq*np.sin(a)+s),fill=255),(112,74,44),1.)
def water(p,x0,y0,x1,y1,seed=3):
    """a pool in the sun: a net of light over blue"""
    if p.low:return
    h,w=int(y1-y0),int(x1-x0);n=noise(h,w,150,seed)+.5*noise(h,w,60,seed+1);m=noise(h,w,130,seed+2)+.5*noise(h,w,50,seed+3);c=np.exp(-(n/.13)**2)*.75+np.exp(-(m/.12)**2)*.65;c=np.clip(blur(c.astype(np.float32),2),0,1)[...,None];b=(1+.06*noise(h,w,380,seed+4))[...,None];C=np.array((206,176,34),np.float32)*b;p.C[int(y0):int(y1),int(x0):int(x1)]=C*(1-.62*c)+.62*c*np.array((250,250,226),np.float32)
def tunnel(p,P,w,col=(246,232,200)):
    """a burrow: a soft tube with a marker line down each side"""
    P=[tuple(q) for q in curve(P,12)];O=(70,44,26)
    def go(c,z,s):p.draw(lambda d:(d.line(P,fill=255,width=z,joint='curve'),[d.ellipse((x-z/2,y-z/2,x+z/2,y+z/2),fill=255) for x,y in P[::3]+P[-1:]]),c,1.,s)
    return (lambda:go(TONER if p.low else O,w+22,1.2)),(lambda:(go(col,w,.8) if not p.low else p_clear(p,P,w)))
def p_clear(p,P,w):
    im=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(im);d.line(P,fill=255,width=w,joint='curve');[d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=255) for x,y in P];p.C[np.asarray(im)>128]=250
def critter(p,x,y,s,kind):
    """Carl's clay friends. Squirrel or rabbit, with a fuse"""
    z=lambda L:[(x+a*s,y+b*s) for a,b in L];G=(150,150,138)
    L=[z(ring(0,20,62,74)),z(ring(0,-74,44,40))]
    L+=[z(ring(-20,-140,13,46)),z(ring(20,-142,13,46))] if kind=='r' else [z(curve([(50,80),(120,60),(132,-40),(96,-110),(60,-70),(86,-10),(56,30)],6,True)),z(ring(-24,-112,12,16)),z(ring(22,-112,12,16))]
    for Q in L[::-1]:clear(p,Q);poly(p,Q,G,1.,5,(60,60,54));puff(p,Q,.5,.04,int(x)%90)
    for a in(-15,15):p.draw(lambda d,a=a:d.ellipse((x+a*s-5,y-80*s-5,x+a*s+5,y-80*s+5),fill=255),INK,1.)
    path(p,curve(z([(0,-4),(-60,-20),(-96,20),(-130,-10)]),8),p.on((190,40,30)),7);star(ImageDraw.Draw(Image.new('L',(1,1))),0,0,1)
    p.draw(lambda d:star(d,x-134*s,y-12*s,30*s,6,.4),p.on((246,140,30)),1.)
PL=[((240,200,60),(210,50,60),(40,110,80)),((240,120,150),(70,160,90),(250,240,220)),((110,180,220),(240,190,50),(200,50,50)),((130,190,90),(230,90,50),(250,240,210)),((90,190,200),(240,110,140),(40,60,120)),((246,150,60),(70,130,190),(250,240,210))]
def plaid(p,c):
    """golf trousers"""
    w,h=p.W,p.H;I=np.ones((h,w,3),np.float32)*np.array(c[0][::-1],np.float32)
    for col,o,z,a in((c[1],0,92,.55),(c[1],120,24,.7),(c[2],190,40,.6),(c[2],250,10,.9)):
        C=np.array(col[::-1],np.float32)
        for ax in(0,1):
            n=(h,w)[ax];m=((np.arange(n)-o)%300<z).astype(np.float32)*a;m=m[:,None,None] if ax==0 else m[None,:,None];I=I*(1-m)+C*m
    t=((np.arange(h)[:,None]+np.arange(w)[None])%6<3).astype(np.float32);p.C[:]=I*(.93+.1*t)[...,None]*(1+p.g*.4)[...,None]
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (30,160,190),801,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT;water(p,0,0,2480,3508)
    for y0 in(0,3388):
        p.block(0,y0,2480,y0+120,(244,246,244),0,1.,5)
        for x in range(0,2480,124):p.block(x+6,y0+8,x+118,y0+112,(250,250,246) if x//124%2 else (40,92,160),8,1.,0)
    if not low:tone(p,np.linspace(.55,1,90)[:,None].astype(np.float32)*np.ones((1,2480),np.float32),0,120);p.draw(lambda d:d.rounded_rectangle((210,270,2330,2660),40,fill=255),(6,50,70),.5,34)
    wipe(p,180,220,2300,2610);p.block(180,220,2300,2610,(250,248,238),30,1.,8);p.box(214,254,2266,2576,p.on((196,40,40)),10,20)
    for x in(250,2230):
        for y in(290,2540):p.cut_dot(x,y,15,(150,154,160),INK,4)
    p.text(1240,620,'CADDY DAY','Chango',290,p.on((196,40,40)),'ms',1880)
    p.text(1240,800,'POOL OPEN TO CADDIES','BarlowCondensed-Bold',160,INK,'ms',1700);p.text(1240,1010,'1.00 TO 1.15','Chango',190,p.on((28,70,140)),'ms',1700)
    p.photo(S('ty'),(.02,.06,.98,.98),1620,870,1240,1560,-1.2,1.08,border=28,tapes=((-.9,-.95,34),(.9,-.95,-34)))
    p.text(1240,2240,'DINNER IS OPEN TO EVERYBODY','BarlowCondensed-Bold',140,INK,'ms',1900);p.text(1240,2390,'Members may complain to the Judge. He is already angry','BarlowCondensed-Medium',92,INK,'ms',1900);p.text(1240,2510,'Caddyshack tonight, with dinner','Chango',78,p.on((196,40,40)),'ms',1700)
    # the thing in the water
    f=lambda P,o=0:[(1240+(x*np.cos(.12)-y*np.sin(.12)),2930+(x*np.sin(.12)+y*np.cos(.12))+o) for x,y in P];g=np.random.default_rng(6)
    B=[(-430,-20),(-380,-86),(-250,-100),(-120,-84),(20,-104),(160,-90),(300,-100),(400,-70),(440,0),(396,70),(260,96),(120,82),(-20,104),(-170,88),(-310,98),(-410,56)]
    if not low:p.draw(lambda d:d.polygon(curve(f(B,54),8,True),fill=255),(8,70,92),.55,22)
    Q=curve(f(B),8,True);clear(p,Q);poly(p,Q,(92,52,28),1.,8);puff(p,Q,.5,.05,4)
    for _ in range(17):
        x,y,s=g.uniform(-350,350),g.uniform(-54,50),g.uniform(26,46);N=curve(f([(x+s*1.3*np.cos(a),y+s*.8*np.sin(a)) for a in np.linspace(0,6.28,7,False)]),5,True);poly(p,N,(112,66,36),.9,4);puff(p,N,.6,.02,int(x)+400)
    p.text(1240,3250,'IT IS ONLY CHOCOLATE. WE THINK','BarlowCondensed-Bold',150,p.on((255,255,255)),'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (236,214,170),803,low,tex='Paper006',amt=.7,folds=(1180,2340));p.CREDIT=CREDIT
    GR=(36,110,48);R=(190,36,32);B=(28,26,24);H=lambda x,y,t,s,c=B,w=None,r=0,a='l',f='PermanentMarker':p.hand(x,y,t,f,s,c,r,int(x+y)%97,w,a)
    H(130,250,'WHERE THE GOPHER LIVES',176,B,2200)
    H(140,370,'by Carl. Head of grounds, one day. Do not show the Judge',88,BIRO,2100,-.4,'l','GochiHand')
    # the ground
    top=[(x,640+26*np.sin(x/210)+14*np.sin(x/83)) for x in range(-40,2560,40)];E=top+[(2560,2560),(1900,2610),(1240,2570),(600,2620),(-40,2570)]
    if not low:
        poly(p,E,(150,104,62),.96,0);m,X,Y=inside(p,E,2);h,w=m.shape;tone(p,(1+m*(.07*streak(h,w,5,6,30,False)+.06*noise(h,w,6,6)+.05*noise(h,w,160,7))).astype(np.float32),X,Y)
        r=np.random.default_rng(4)
        for _ in range(70):x,y,s=r.uniform(0,2480),r.uniform(760,2520),r.uniform(8,26);q=ring(x,y,s*1.3,s,0,360,9);poly(p,q,(118,80,48),.8,3)
    path(p,top,p.on(GR),40 if not low else 9);r=np.random.default_rng(9)
    for x in range(0,2480,26):y=640+26*np.sin(x/210)+14*np.sin(x/83);p.lines([(x,y,x+r.uniform(-10,10),y-r.uniform(22,50))],p.on(GR),8)
    T=[([(330,640),(350,860),(560,980),(860,1010)],118),([(1250,640),(1240,830),(1120,960),(860,1010)],118),([(860,1010),(700,1240),(560,1420)],112),([(1120,980),(1330,1210),(1400,1440)],112),([(1400,1440),(1800,1300),(2040,1060),(2110,640)],118),([(560,1480),(640,1800),(560,2060)],112),([(1400,1500),(1560,1800),(1960,1900)],112),([(620,2080),(900,2240),(1200,2260)],108)]
    CH=[(860,1030,290,120),(540,1500,330,190),(1420,1500,470,330),(540,2130,330,170),(1990,1900,330,200),(1290,2270,260,120)]
    A=[tunnel(p,a,b) for a,b in T];O=(70,44,26);el=lambda x,y,a,b,g:(x-a-g,y-b-g,x+a+g,y+b+g)
    for a,_ in A:a()
    for c in CH:p.draw(lambda d,c=c:d.ellipse(el(*c,11),fill=255),TONER if low else O,1.,1.2)
    for _,b in A:b()
    for c in CH:
        if low:x,y=np.meshgrid(np.arange(2480),np.arange(3508));p.C[((x-c[0])/c[2])**2+((y-c[1])/c[3])**2<1]=250
        else:p.draw(lambda d,c=c:d.ellipse(el(*c,0),fill=255),(246,232,200),1.)
    # the star of the show, on his own dance floor
    for i in range(7):x=1120+i*100;p.block(x,1712,x+92,1738,((240,84,150),(250,206,40),(60,170,210))[i%3],4,1.,3)
    p.cut(S('gopher'),(.36,.22,.69,.76),480,392,1420,1532,lambda d,w,h:d.rounded_rectangle((0,0,w,h),90,fill=255),0,1.15);p.draw(lambda d:d.rounded_rectangle((1180,1336,1660,1728),45,outline=255,width=8),B)
    for x,y in((1060,1400),(1100,1560),(1750,1420),(1780,1580)):p.draw(lambda d,x=x,y=y:(d.ellipse((x-20,y+30,x+14,y+56),fill=255),d.line((x+12,y+42,x+12,y-30),fill=255,width=8),d.line((x+12,y-30,x+40,y-12),fill=255,width=9)),p.on((190,36,90)),1.)
    H(1420,1304,'DANCE FLOOR',80,R,520,0,'m')
    H(860,1020,'FRONT HALL',74,B,420,0,'m');H(860,1088,'wipes his feet. unbelievable',58,BIRO,470,0,'m','GochiHand')
    H(540,1450,'PANTRY',92,B,420,0,'m');H(540,1536,'my sandwiches',76,BIRO,520,0,'m','GochiHand');H(540,1614,'my OTHER sandwiches',76,BIRO,520,0,'m','GochiHand')
    H(540,2110,'BEDROOM',92,B,420,0,'m');H(540,2200,'nicer than mine',76,BIRO,520,0,'m','GochiHand')
    H(1990,1830,'GOLF BALLS',84,B,480,0,'m');[ (p.cut_dot(1990+a,1930+b,33,(252,252,248),(120,120,116),5),p.draw(lambda d,a=a,b=b:[d.ellipse((1990+a+u-3,1930+b+v-3,1990+a+u+3,1930+b+v+3),fill=255) for u,v in((-10,-8),(6,-12),(-2,4),(12,6),(-14,10))],(170,170,164))) for a,b in((-150,0),(-76,30),(0,0),(76,30),(150,0),(-38,64),(38,64))]
    H(1290,2250,'spare gopher?',74,R,400,0,'m','GochiHand');H(1290,2330,'do not think about it',62,B,420,0,'m','GochiHand')
    for x,t,c in((330,'16',R),(1250,'17',(28,70,140)),(2110,'18',R)):
        y=640+26*np.sin(x/210)+14*np.sin(x/83);p.lines([(x+74,y-6,x+74,y-236)],p.on(B),9);P=[(x+78,y-236),(x+236,y-196),(x+78,y-150)];poly(p,P,c,1.,6);p.text(x+124,y-176,t,'Oswald',54,p.on((255,255,255)),'ms',wt=600)
    critter(p,2190,1330,1.05,'s');critter(p,190,1240,1.,'r')
    p.slip(2190,1560,470,160,-3,(252,250,240),lambda q:(q.hand(235,70,'squirrel. sort of','GochiHand',64,B,0,3,440,'m'),q.hand(235,132,'do NOT light','GochiHand',60,R,0,4,440,'m')),811)
    p.slip(146,1386,256,92,3,(252,250,240),lambda q:q.hand(128,64,'not a rabbit','GochiHand',50,B,0,3,244,'m'),813)
    # the foot of the map
    p.photo(S('carl'),face((.5,.46,.92),1.3),860,660,560,3040,-2.5,1.2,border=28,tapes=((-.9,-.96,34),(.9,-.96,-34)))
    H(1130,2800,'"my enemy is a varmint.',122,B,1240);H(1130,2940,'And a varmint will never quit,',122,B,1240);H(1130,3080,'ever."',122,B,400);H(1560,3084,'(me)',100,BIRO,300,0,'l','GochiHand')
    H(1130,3240,'Plan: feed him dinner. Get him slow.',92,R,1240,0,'l','GochiHand')
    p.text(1130,3390,'Caddyshack, with dinner','Chango',82,p.on(GR),'ls',1240)
    return p.out('show-black' if low else 'show')
def sheet(q):
    P=(40,40,40);R=(170,30,30)
    q.hand(110,280,'OPERATION GOPHER',font='PermanentMarker',size=170,col=P,seed=1,w=1900)
    q.hand(120,400,'Carl. Head of grounds. Bushwood. Do not touch this clipboard.',font='GochiHand',size=70,col=BIRO,seed=2,w=1900)
    q.photo(S('carl'),(.1,.0,.95,1),900,620,620,860,-3,1.12,border=22,tapes=((0,-1,6),))
    q.photo(S('gopher'),(.2,.1,.85,1),620,440,1600,780,4,1.08,border=18,tapes=((0,-1,-6),))
    q.hand(1300,1110,'THE ENEMY',font='PermanentMarker',size=90,col=R,seed=3,rot=3)
    L=[('PLAN A','A hose down every hole.',1),('PLAN B','Plastic gophers, lots of them. Make it think it has friends.',1),('PLAN C','Lie very still by the hole. Wait. Talk to it.',1),('PLAN D','Feed the guests first. Then think of a plan D.',0)]
    for i,(a,b,x) in enumerate(L):
        y=1430+i*330;q.hand(140,y,a,font='PermanentMarker',size=110,col=R,seed=10+i);q.hand(660,y,b,font='GochiHand',size=82,col=P,seed=20+i,w=1500)
        if x:q.strike([(640,y-24),(1150,y-34),(1700,y-20),(2050,y-30)],BIRO,8)
    q.hand(140,2860,'NOTE: it is a gopher. It is not going anywhere.',font='GochiHand',size=80,col=BIRO,seed=40,w=1900)
    q.hand(1980,3120,'C.S.',font='PermanentMarker',size=120,col=P,seed=41,a='r')
def front(p,k,c):
    turf(p,0,0,CW,F,*(((70,142,66),(90,166,80)),((58,128,62),(78,152,74)))[k%2],seed=30+k);mound(p,268,F//2+4,222,50+k)
    p.draw(lambda d:d.ellipse((268-186,F//2-184,268+186,F//2+188),fill=255),(36,22,14) if not p.low else (255,255,255),1.)
    p.cut(S(c['st']),crop(c,1.),356,356,268,F//2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    def sc(q):
        q.block(0,0,600,46,(30,96,56),0,1.,4);q.text(20,34,'BUSHWOOD','BarlowCondensed-Bold',32,q.on((248,244,230)),'ls');q.text(580,34,'PLAYER','BarlowCondensed-Bold',32,q.on((248,244,230)),'rs');q.lines([(0,222,600,222)],q.on((30,96,56)),5);q.text(300,278,c['n'].upper(),'BarlowCondensed-Bold',58,q.on((196,40,40)),'ms',560);q.box(3,3,597,297,q.on((30,96,56)),5)
    p.slip(835,F//2-22,600,300,0,(250,246,232),sc,20+k)
    # a little pencil
    x,y=640,486;p.block(x,y-13,x+330,y+13,(246,196,50),3,1.,4);tube(p,x,y-13,x+330,y+13,.5,90);poly(p,[(x+330,y-13),(x+376,y),(x+330,y+13)],(236,206,160),1.,4);p.block(x-34,y-13,x,y+13,(226,120,120),4,1.,4)
    p.text(CW-16,F-10,SHORT,'CourierPrime-Regular',13,p.on((226,240,220)),'rs')
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,(30,96,56),0)
    p.text(60,86,'From the caddy shack','Chango',46,p.on((250,214,90)),'ls',720);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',42,p.on((248,244,230)),'rs',360)
    job(p,c,60,215,1060,50,'BarlowCondensed-Medium');p.text(60,505,'Tell nobody. The gopher already knows','BarlowCondensed-Bold',38,p.on((196,40,40)),'ls',1060)
def card(p,n):
    c1=(GRN,RED)[n];c2=(RED,GRN)[n]
    p.text(90,250,'Gopher holes','PinyonScript',210,c1,'ls',1300)
    p.text(90,380,'FOR TWO. A PENCIL EACH. NO PEEKING AT THE OTHER CARD','BarlowCondensed-Bold',42,INK,'ls',1480)
    p.para(90,450,'Before you start, shade three holes in YOUR LAWN where your gophers live. Keep your card hidden. Take turns calling a hole, like B3. The other player says dirt or gopher. Mark it on YOUR HUNT. First to find all three of the other gophers picks the film. The loser rakes the bunker, which means clears the plates.','BarlowCondensed-Medium',44,1480,INK,1.26)
    for gx,t in((110,'YOUR LAWN'),(870,'YOUR HUNT')):
        p.text(gx+300,960,t,'BarlowCondensed-Bold',44,c1,'ms',600)
        if not p.low:p.block(gx+60,1000,gx+620,1560,FAIR,10,.6)
        for i in range(5):
            p.text(gx+30,1060+i*110,'ABCDE'[i],'BarlowCondensed-Bold',40,INK,'ms')
            p.text(gx+115+i*110,1640,str(i+1),'BarlowCondensed-Bold',40,INK,'ms')
            for j in range(5):x=gx+115+j*110;y=1055+i*110;p.draw(lambda d,x=x,y=y:d.ellipse((x-36,y-30,x+36,y+30),outline=255,width=4),BROWN)
    p.text(90,1750,'LITTLE FLAGS FOR THE FOOD, OUT OF FIVE','BarlowCondensed-Bold',40,c2,'ls',1480)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):flag(p,960+q*130,DISH['y'][i]-10,.8,c2)
    p.text(90,2060,'Hit nothing three turns running? Say a kind word to the gopher.','BarlowCondensed-Medium',40,INK,'ls',1480)
    p.text(90,2140,'Shade lightly. You may want to play again.','BarlowCondensed-Medium',40,INK,'ls',1480)
IST=['ty','ty','carl','gopher','spray','green'];ICR=[(0,0.3,0.55,0.85),(0.2,0,0.75,0.55),(0.2,0,0.9,0.7),(0.2,0.15,0.9,0.85),(0.1,0.1,1,1),(0.05,0,0.85,0.8)];IG=[1.05,1.05,1.15,1.1,1.1,1.0]
def invite(k):
    p=Page(IW,IH,(240,200,60),840+k,tex='Paper006',amt=.5);p.CREDIT=SHORT;plaid(p,PL[k]);st=CAST[k]
    def card(q):
        q.block(0,0,960,170,(30,96,56),0,1.);q.text(480,126,'Bushwood','PinyonScript',128,(250,240,214),'ms',800);q.text(480,232,'GUEST FOR THE DAY. CADDYSHACK, WITH DINNER','BarlowCondensed-Bold',50,(196,40,40),'ms',880)
        q.bleed(S(st['st']),crop(st,880/680,True),40,262,880,680,st['g']);q.text(40,1060,'PLAYER','BarlowCondensed-Bold',50,INK,'ls')
        for y,t in((1180,'HOST'),(1296,'TEE OFF')):q.text(40,y,t,'BarlowCondensed-Bold',50,INK,'ls')
        for y in(1086,1200,1316):q.lines([(250,y,920,y)],INK,4)
        q.block(40,1380,920,1450,(30,96,56),0,1.);X=[240+i*76 for i in range(9)];q.text(60,1434,'HOLE','BarlowCondensed-Bold',50,(250,240,214),'ls');q.text(60,1530,'SCORE','BarlowCondensed-Bold',50,INK,'ls');q.box(40,1380,920,1560,(30,96,56),5)
        for i,x in enumerate(X):q.text(x+36,1434,str(i+1),'BarlowCondensed-Bold',50,(250,240,214),'ms');q.lines([(x-2,1450,x-2,1560)],(30,96,56),4)
        q.hand(580,1534,"who's counting",'GochiHand',88,BIRO,-2,4,600,'m');q.text(480,1660,'PLAYING AS '+the(st['n']).upper(),'BarlowCondensed-Bold',62,(30,96,56),'ms',860)
    p.slip(540,960,960,1740,0,(250,246,232),card,850+k)
    return p
TABLE=(40,86,52);ORDER="prime rib|surf|club|gopher|dogs|sundae|lemonade"
META={'host':'the member who lets everybody in','door':('Door sign: caddy day at the pool','The Bushwood pool notice, open to caddies from 1.00 to 1.15, with something brown floating in the water. It is only chocolate, we think. Caddyshack tonight.'),'show':("Carl's map of the gopher's tunnels","Carl's hand drawn map of what is under the golf course: the pantry with his sandwiches, a golf ball store, a bedroom nicer than his, and the gopher on his own dance floor"),'place':('Gopher hole place cards','Six fresh holes in the green with the photo popping out of the dirt, a scorecard for the name and a note from the caddy shack on the back'),'game':('Gopher holes','A two player hunt: hide three gophers on your lawn, find theirs first, then little flags for the food'),'whole':"The Caddyshack kit laid out flat: a caddy day pool notice, Carl's map of the gopher's tunnels, gopher hole place cards, a gopher holes game card and a guest scorecard invite",'inside':['A caddy day pool notice for the door',"Carl's map of the gopher's tunnels",'A gopher hole and a secret job for each guest','A gopher holes card for every two guests','A guest scorecard for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
