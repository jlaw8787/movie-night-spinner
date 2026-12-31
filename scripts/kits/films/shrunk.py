"""Honey, I Shrunk the Kids (1989). An inventor's shrinking machine accidentally shrinks his kids and the neighbours' kids, who must cross the backyard to get home.
Showpiece: the actual size chart, with everything drawn as small or as big as it really is. Door: keep off the lawn. Place: the cereal ring. Game: ant's eye view. Invite: the control panel of the shrinking machine."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Honey, I Shrunk the Kids (1989)";KEY='honey-i-shrunk-the-kids-1989';PRE='hk'
STILLS={'wayne':(9,),'machine':(17,),'ant':(16,),'yard':(15,),'search':(7,),'tiny':(4,),'look':(24,)
}
CREDIT="Honey, I Shrunk the Kids (1989), Walt Disney Pictures. Still via TMDB.";SHORT='Honey, I Shrunk the Kids (1989). Still via TMDB.'
INK=(22,26,22);GRASS=(70,140,60);RED=(214,58,44);SUN=(240,190,40);CREAM=(246,242,228);DARK=(30,48,30)
S=lambda i:f'hk-{i}'
LAWN=(96,158,70);LAWN2=(66,126,54);OAT=(222,176,104);OAT2=(188,136,70);MILK=(246,250,252);BOWL=(70,130,190)
stock=lambda k:MILK
NAME=dict(x=600,y=300,w=490,s=116)
FIELDS=dict(guest=dict(x=540,y=470,w=820,s=122,f='felt',rot=-1,col=[22,26,22],a='m'),host=dict(x=360,y=1630,w=600,s=84),day=dict(x=360,y=1740,w=330,s=84),time=dict(x=760,y=1740,w=210,s=84))
CAST=[dict(n='The Inventor',st='wayne',f=(0.52, 0.4, 0.78),job='Your ideas never quite work first time. Invent a new way to eat one dish.'),
 dict(n='The Machine',st='machine',f=(0.27, 0.42, 0.82),job='You make things smaller. Cut the next round of food into tiny pieces for everyone.'),
 dict(n='The Ant',st='ant',f=(0.3, 0.45, 0.88),job='You are a friendly helper. Carry plates for anybody who needs a hand.'),
 dict(n='The Backyard',st='yard',f=(0.7, 0.5, 0.96),job='You are a huge jungle. Make a wild animal noise whenever someone gets up from the table.'),
 dict(n='The Search Party',st='search',f=(0.47, 0.45, 0.88),job='You look very closely. Hunt for the last crumb on the table and point it out.'),
 dict(n='The Tiny Crew',st='tiny',f=(0.54, 0.42, 0.82),job='You are very small tonight. Speak in a squeaky little voice for one whole course.')]
GSTOCK=[CREAM,(236,240,220)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def glass(p,x,y,s=1.):
    """a little magnifying glass, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-24*s,x+12*s,y+8*s),outline=255,width=3),INK,1.)
    p.lines([(x+9*s,y+6*s,x+24*s,y+24*s)],INK,5)
THINGS=['A fork','A sponge','A toothbrush','A garden hose','A sock','A spoonful of honey','A paper clip','A lawn mower','A cookie','A pair of glasses']
def card(p,n):
    c1=(GRASS,RED)[n];c2=(RED,GRASS)[n]
    p.text(90,240,"Ant's eye view",'Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'DESCRIBE IT LIKE YOU ARE TINY','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a thing below in secret, or think of your own. Describe it as if you were the size of an ant, without saying its name. A fork could be a shiny metal tree with four trunks. The first person to guess it scores a point, and so do you. Nobody gets it in a minute, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'THINGS TO DESCRIBE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(THINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'MAGNIFYING GLASSES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,160,140),2)
        for q in range(5):glass(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does a giant job: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def blades(p,y0,h,seed,n=90,W=2480):
    """grass, seen from the ground"""
    r=np.random.default_rng(seed)
    for i in range(n):
        x=r.uniform(-60,W+60);H=h*r.uniform(.55,1.05);b=r.uniform(26,46);l=r.uniform(-.28,.28)*H;t=np.linspace(0,1,12);L=[(x-b*(1-u)**.8+l*u*u,y0-H*u) for u in t]+[(x+b*(1-u)**.8+l*u*u,y0-H*u) for u in t[::-1]]
        poly(p,L,((104,168,72),(78,140,58),(128,186,84),(58,116,50))[i%4],1.,4,p.on((44,92,40)))
def door(low):
    p=Page(2480,3508,(196,226,240),9501,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    for x in(700,1780):p.block(x-44,2300,x+44,3508,(200,190,170),0,1.)
    p.block(170,150,2310,2440,(250,246,226),30,1.);p.box(216,196,2264,2394,p.on(RED),16,16)
    p.text(1240,560,'KEEP OFF','AlfaSlabOne',330,p.on(RED),'ms',1850);p.text(1240,860,'THE LAWN','AlfaSlabOne',330,p.on(RED),'ms',1850);p.text(1240,1000,'The kids are on it. Look before you step','BarlowCondensed-Medium',108,INK,'ms',1850)
    p.photo(S('look'),(.05,0,.95,1),1500,900,1240,1560,-1.5,1.5,border=30)
    p.text(1240,2230,'HONEY, I SHRUNK THE KIDS TONIGHT, WITH DINNER','Oswald',88,INK,'ms',1900,wt=600)
    blades(p,3560,820,5,110);return p.out('door-black' if low else 'door')
MM=11.811
def show(low):
    p=Page(2480,3508,(250,247,234),9503,low,tex='Paper001',amt=.5,folds=(1754,));p.CREDIT=CREDIT;G=p.on(LAWN2);R=p.on(RED)
    p.text(130,250,'ACTUAL SIZE','AlfaSlabOne',210,R,'ls',1500);p.text(134,350,'PRINT AT 100 PER CENT. BRING A MAGNIFYING GLASS','Oswald',62,INK,'ls',1700,wt=600,sp=2);p.lines([(130,390,2350,390)],INK,8)
    # a real ruler down the side, in millimetres
    x0=2170;p.block(x0,440,2400,3440,(244,206,110),6,1.);y=520
    for m in range(0,241):
        yy=y+m*MM
        if yy>3400:break
        p.lines([(x0,yy,x0+(110 if m%10==0 else 76 if m%5==0 else 44),yy)],INK,5 if m%10==0 else 3)
        if m%10==0:p.text(x0+128,yy+16,str(m//10),'Oswald',52,INK,'ls',wt=600)
    H=lambda x,y,t,s=104,k=1,w=None:p.hand(x,y,t,size=s,seed=k,w=w)
    def kid(x,y,c):h=6.3*MM;p.draw(lambda d:(d.ellipse((x-9,y-h,x+9,y-h+18),fill=255),d.rounded_rectangle((x-10,y-h+19,x+10,y-26),6,fill=255),d.line((x-6,y-30,x-7,y),fill=255,width=8),d.line((x+6,y-30,x+7,y),fill=255,width=8)),p.on(c),1.)
    p.text(130,540,'THE KIDS','Oswald',80,G,'ls',wt=600)
    for i,c in enumerate((RED,(40,90,170),(220,120,40),(50,120,60))):kid(190+i*90,700,c)
    p.lines([(130,704,560,704)],PENCIL,4);H(620,690,'a quarter of an inch. all four of them',110,2,1450)
    p.text(130,870,'ONE BLADE OF GRASS','Oswald',80,G,'ls',wt=600);t=np.linspace(0,1,40);X=130+t*1960;Y=1040-60*np.sin(t*2.6);w=46*(1-t)**.6;poly(p,list(zip(X,Y-w))+list(zip(X[::-1],(Y+w)[::-1])),LAWN,1.,6,p.on(LAWN2));path(p,list(zip(X,Y)),p.on((150,196,110)),5);H(620,1180,'a day\'s walk, end to end',104,3)
    p.text(130,1330,'ONE CEREAL RING','Oswald',80,G,'ls',wt=600);ring(p,250,1480,75);H(400,1500,'lunch for the whole crew',110,4,720)
    p.text(1190,1330,'ONE CRUMB','Oswald',80,G,'ls',wt=600);poly(p,[(1480+20*np.cos(a)*(1+.2*np.sin(3*a)),1470+17*np.sin(a)) for a in np.linspace(0,6.2,14)],OAT2,1.,3);H(1540,1500,'dinner',110,5)
    p.text(130,1690,'A PLAY BRICK','Oswald',80,G,'ls',wt=600);bw=31.8*MM
    for j in range(4):p.block(130+j*94+14,1744,130+j*94+80,1772,RED,4,1.,5)
    p.block(130,1770,130+bw,1770+9.6*MM,RED,3,1.);H(580,1860,'sleeps four. bit hard',110,6,540)
    p.text(1190,1690,'YOUR LEFT SHOE','Oswald',80,G,'ls',wt=600);H(1190,1810,'will not fit on this page.',100,7,900);H(1190,1900,'walk accordingly.',100,8,900)
    p.lines([(130,2000,2090,2000)],PENCIL,5)
    # the magnifying glass
    cx,cy,q=760,2640,540
    p.lines([(cx+390,cy+390,cx+680,cy+680)],p.on((120,72,40)),90);p.cut(S('tiny'),(.1,0,.88,1),2*q,2*q,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.12,credit=False);p.draw(lambda d:d.ellipse((cx-q-20,cy-q-20,cx+q+20,cy+q+20),outline=255,width=44),p.on((60,60,70)))
    p.text(1440,2200,'LOST','AlfaSlabOne',170,R,'ls',650)
    for i,t_ in enumerate(('four kids, small.','last seen going out','with the rubbish.','may be riding an ant.')):H(1440,2330+i*110,t_,112,i+9,660)
    p.hand(1440,2860,'found? put them in a',size=100,seed=14,w=660);p.hand(1440,2960,'spoon and ring the bell',size=100,seed=15,w=660)
    p.text(2090,3400,CREDIT,'CourierPrime-Regular',22,INK,'rs');return p.out('show-black' if low else 'show')
def ring(p,x,y,r,n=0):
    """a ring of oat cereal"""
    g=np.random.default_rng(int(x)+3);k=lambda R:[(x+R*(1+.02*np.sin(5*a+x))*np.cos(a),y+R*(1+.02*np.sin(4*a))*np.sin(a)) for a in np.linspace(0,2*np.pi,80)]
    poly(p,k(r),OAT,1.,max(4,int(r/22)),p.on(OAT2))
    if not p.low:
        for _ in range(int(r*.9)):
            a=g.uniform(0,6.28);d=g.uniform(.5,.96)*r;s=g.uniform(1,r/34+1.5);xx,yy=x+d*np.cos(a),y+d*np.sin(a);p.draw(lambda D:D.ellipse((xx-s,yy-s,xx+s,yy+s),fill=255),OAT2,.6)
    if not n:poly(p,k(r*.42),(250,247,234),1.,max(3,int(r/26)),p.on(OAT2))
def front(p,k,c):
    p.block(0,430,CW,F,BOWL,0,1.) if not p.low else None
    if not p.low:p.draw(lambda d:d.line([(x,430+8*np.sin(x/60+k)) for x in range(0,CW+10,10)],fill=255,width=16),p.on((226,238,246)))
    ring(p,300,272,256,1);p.cut(S(c['st']),face(c['f']),322,322,300,272,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.12);p.draw(lambda d:d.ellipse((139,111,461,433),outline=255,width=10),p.on(OAT2))
    p.text(600,140,'FLOATING IN BREAKFAST','AlfaSlabOne',46,p.on(RED),'ls',520);p.block(586,176,1120,352,WHITE,14,1.);p.box(586,176,1120,352,INK,4,14);p.text(600,412,c['n'],'AlfaSlabOne',50,INK,'ls',520)
    p.text(600,498,'Check your spoon','BarlowCondensed-Bold',48,p.on(WHITE),'ls',510)
def back(p,k,c):
    p.block(0,0,CW,F,(250,247,234),0,1.,0);p.text(60,112,'YOUR EXPERIMENT','AlfaSlabOne',64,p.on(RED),'ls',660);p.text(1120,110,c['n'],'Oswald',46,INK,'rs',360,wt=600);p.lines([(60,140,1120,140)],INK,6);job(p,c,60,180,1060,60,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Do not try this near the lawn mower.','BarlowCondensed-Medium',48,p.on(LAWN2),'ls',1060)
def invite(k):
    p=Page(IW,IH,(176,184,186),9540+k,tex='Paper001',amt=.8);p.CREDIT=SHORT;D=(40,46,50)
    p.box(30,30,1050,1890,D,8,24);p.draw(lambda d:[d.ellipse((x-18,y-18,x+18,y+18),outline=255,width=6) for x in(70,1010) for y in(70,1850)],D)
    p.block(110,90,970,200,D,8,1.);p.text(540,172,'SHRINKING MACHINE','VT323',116,(140,240,130),'ms',820)
    p.text(540,280,'NEXT TEST SUBJECT','Oswald',44,D,'ms',wt=600,sp=4);p.block(110,320,970,520,(250,248,236),10,1.);p.box(110,320,970,520,D,6,10)
    # the dial
    cx,cy=330,850;p.text(cx,610,'GUEST SIZE','Oswald',42,D,'ms',wt=600)
    for i,t in enumerate(('NORMAL','SMALL','ANT','OOPS')):
        a=np.radians(-120+i*80);p.lines([(cx+150*np.sin(a),cy-150*np.cos(a),cx+186*np.sin(a),cy-186*np.cos(a))],D,8);p.text(cx+(214 if i not in(1,2) else 210)*np.sin(a),cy-214*np.cos(a)+12,t,'Oswald',32,D,'mm',wt=600)
    p.cut_dot(cx,cy,132,(58,64,70),D,8);a=np.radians(-120+((k%3)+1)*80);p.lines([(cx,cy,cx+118*np.sin(a),cy-118*np.cos(a))],(250,248,236),16)
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'],400/440),590,620,380,418,1.14);p.box(590,620,970,1038,D,10,6);p.text(780,1096,'LAB PARTNER: '+CAST[k]['n'].upper(),'Oswald',36,D,'ms',400,wt=600)
    for i,(t,on) in enumerate((('POWER',1),('DOG OUTSIDE',1),('KIDS OUTSIDE',0),('DINNER ON',1))):
        x=190+i*234;p.cut_dot(x,1230,34,(120,230,100) if on else (230,60,50),D,7);p.text(x,1320,t,'Oswald',34,D,'ms',210,wt=600)
    p.block(110,1370,970,1500,(250,214,70),0,1.);p.draw(lambda d:hazard(d,110,1370,970,1392,30),D);p.draw(lambda d:hazard(d,110,1478,970,1500,30),D);p.text(540,1456,'DO NOT HIT BASEBALLS NEAR THIS','Oswald',50,D,'ms',800,wt=600)
    for y,s in((1630,'HOST'),(1740,'WHEN')):p.text(110,y,s,'Oswald',46,D,'ls',wt=600);p.lines([(350,y+18,970,y+18)],D,3)
    p.text(540,1842,'HONEY, I SHRUNK THE KIDS, AFTER DINNER','Oswald',46,(150,30,26),'ms',820,wt=600);return p
TABLE=(40,64,40);ORDER="rice ring|jelly blocks|burgers and corn|pancakes|s'mores|cream cookie|pink lemonade"
META={'host': 'the inventor in the attic lab', 'door': ('Door sign: keep off the lawn', 'A keep off the lawn sign standing in very tall grass, with a still of the search under the magnifying glass'), 'show': ('The actual size chart', 'A chart printed at true size with a working ruler: the kids at a quarter of an inch, a blade of grass, a cereal ring and a play brick'), 'place': ('Cereal ring place cards', 'Six oat rings floating in milk with the photo in the middle, and an experiment on the back'), 'game': ("Ant's eye view", 'Describe an everyday thing as if you were ant sized and the table guesses, then magnifying glasses for the food'), 'whole': "The Honey, I Shrunk the Kids kit laid out flat: a keep off the lawn sign, the actual size chart, cereal ring place cards, an ant's eye view game card and the shrinking machine's control panel", 'inside': ['The keep off the lawn sign for the door', 'The actual size chart with a working ruler', 'A cereal ring and an experiment for each guest', "An ant's eye view card for the table", "The shrinking machine's control panel for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
