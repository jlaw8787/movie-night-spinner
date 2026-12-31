"""The Empire Strikes Back (1980). The rebels flee the ice planet, Luke trains in a swamp, and Han and Leia head for a city in the clouds.
Showpiece: the odds, worked out by a protocol droid and ruined by Han. Door: Echo Base in a blizzard. Place: frozen in carbonite. Game: stack training. Invite: dinner at Cloud City."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Empire Strikes Back (1980)";KEY='the-empire-strikes-back-1980';PRE='es'
STILLS={'luke':(12,),'yoda':(40,),'vader':(28,),'han':(22,),'leia':(22,),'walkers':(33,),'cloud':(41,),'lukeb':(130,),'trio':(27,),'cockpit':(7,)
}
CREDIT="The Empire Strikes Back (1980), Lucasfilm. Still via TMDB.";SHORT='The Empire Strikes Back (1980). Still via TMDB.'
INK=(16,22,34);ICE=(150,190,220);ORANGE=(226,120,50);CREAM=(238,242,246);DARK=(14,22,40);STEEL=(110,124,146)
S=lambda i:f'es-{i}'
CAST=[dict(n='Luke',st='lukeb',f=(.48,.42,.84),job='You are in training tonight. Try every dish, even the one you are not sure about.'),
 dict(n='Yoda',st='yoda',f=(.42,.36,.7),job='You are small and very wise. Give one piece of good advice to each person at the table.'),
 dict(n='Vader',st='vader',f=(.65,.3,.6),job='You breathe loudly and say little. Answer every question tonight with a slow nod.'),
 dict(n='Han',st='han',f=(.62,.33,.64),job='You are sure of yourself. Brag that you could have cooked this faster.'),
 dict(n='Leia',st='leia',f=(.34,.58,.5),job='You are in charge here. Give the orders for who sits where and who serves.'),
 dict(n='The Walkers',st='walkers',f=(.5,.5,.8),job='You are big and slow. Walk to the kitchen with very heavy steps whenever you get up.')]
stock=lambda k:(70,74,80)
NAME=dict(x=640,y=300,w=430,s=112)
GSTOCK=[CREAM,(226,234,242)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1100,w=800,s=130,f='felt',rot=-1,col=[60,30,40],a='m'),host=dict(x=540,y=1420,w=700,s=92,a='m'),day=dict(x=290,y=1580,w=360,s=88),time=dict(x=680,y=1580,w=220,s=88))
def flake(p,x,y,s=1.):
    """a little snowflake, for scores"""
    import math
    L=[]
    for i in range(3):
        a=math.pi*i/3;dx=math.cos(a)*24*s;dy=math.sin(a)*24*s;L.append((x-dx,y-dy,x+dx,y+dy))
    for i in range(6):
        a=math.pi*i/3;cx=x+math.cos(a)*14*s;cy=y+math.sin(a)*14*s
        for b in(a+.7,a-.7):L.append((cx,cy,cx+math.cos(b)*8*s,cy+math.sin(b)*8*s))
    p.lines(L,INK,3)
RULES=['Left hand only','Eyes closed','Stand on one foot','Use two fingers','Hum the whole time','Hand behind your back','Look at the ceiling','Count to five first','Use a spoon to place it','Use your elbow']
def card(p,n):
    c1=(ORANGE,STEEL)[n];c2=(STEEL,ORANGE)[n]
    p.text(90,240,'Stack training','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'BUILD A TOWER. FOLLOW THE TRAINER','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Gather some small, unbreakable things: plastic cups, crackers, coasters, spoons. Take turns adding one thing to a tower in the middle of the table. Before each turn, the trainer reads out a rule below. If the tower falls on your turn, you are out. Last one standing wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'TRAINING RULES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(RULES):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'TOWERS WON','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SNOWFLAKES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,160,172),2)
        for q in range(5):flake(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Whoever knocks the most towers over does the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(222,230,238),3101,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    p.bleed(S('walkers'),(.0,0,1,1),0,0,2480,1395,1.08)
    p.block(0,1395,2480,1425,ORANGE,0,1.,0)
    p.text(1240,1790,'ECHO BASE','Orbitron',300,DARK,'ms',2150,wt=900)
    p.text(1240,1960,'NORTH ENTRANCE. DINNER THIS WAY','Orbitron',88,ORANGE,'ms',2100,wt=700)
    for i,(a,b) in enumerate((('OUTSIDE','Do not'),('SHIELD DOORS','Shut at dark. No exceptions'),('BRING','A coat. Not the smelly one'),('WALKERS','Eat faster'))):
        y=2170+i*190;p.block(200,y,2280,y+160,WHITE,8,1.);p.box(200,y,2280,y+160,p.on(STEEL),4,8);p.text(250,y+108,a,'Orbitron',62,p.on(STEEL),'ls',640,wt=700);p.text(960,y+112,b,'Oswald',92,INK,'ls',1270,wt=500)
    p.text(1240,3130,'THE EMPIRE STRIKES BACK','Orbitron',110,DARK,'ms',2080,wt=800);p.text(1240,3290,'TONIGHT, WITH DINNER','Orbitron',84,ORANGE,'ms',2080,wt=700)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(14,20,34),3103,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT;Y=(255,206,70)
    p.box(80,80,2400,3428,p.on(Y),6,30);p.text(150,280,'THE ODDS','Orbitron',210,p.on(Y),'ls',1500,wt=900);p.text(155,390,'WORKED OUT BY A PROTOCOL DROID. NOBODY ASKED','ShareTechMono',62,p.on(ICE),'ls',2100)
    p.lines([(150,440,2330,440)],p.on(Y),6)
    R=[('Getting through an asteroid field','3,720 to 1',1),('Fixing the hyperdrive the first time','fair',1),('Someone saying they have a bad feeling','certain',0),('Dinner being on time','12 to 1',1),('The small green one stealing your food','1 to 1',0),('Finding out who your father is','please sit down',0)]
    for i,(a,b,s) in enumerate(R):
        y=600+i*190;p.text(150,y,a,'Oswald',82,p.on(WHITE),'ls',1390,wt=500);z=p.text(2330,y,b,'Orbitron',88,p.on(Y),'rs',720,wt=700);p.lines([(150,y+66,2330,y+66)],p.on((70,90,120)),3)
        if s:w=width(b,'Orbitron',z,700);p.strike([(2320-w,y-26),(2330-w/2,y-44),(2340,y-24)],p.on((255,90,70)),14)
    p.hand(1240,1860,'Never tell me the odds!',font='PermanentMarker',size=190,col=p.on((255,90,70)),rot=3,seed=4,a='m',w=2000)
    p.photo(S('cockpit'),(0,0,1,1),1500,844,1000,2480,-1.6,1.1,border=28,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.slip(2030,2560,560,560,4,(255,240,150),lambda q:(q.hand(50,130,'he is fluent in',size=100,seed=3,w=460),q.hand(50,240,'six million forms',size=100,seed=5,w=460),q.hand(50,350,'of not helping',size=100,seed=6,w=460),q.hand(50,490,'Leia',size=120,seed=7,col=RED)),9)
    p.text(1240,3190,'APPROXIMATELY. THE DROID WOULD LIKE THAT NOTED','ShareTechMono',62,p.on(ICE),'ms',2100);p.text(1240,3320,'TABLE FOR EVERYONE. EXCEPT THE BOUNTY HUNTER','ShareTechMono',62,p.on(Y),'ms',2100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    # the slab, with its panels lit down the side
    if not p.low:
        q=noise(F,CW,9,40+k)*.02+noise(F,CW,70,60+k)*.035;p.C*=(1+q)[...,None]
        for a,b in((0,1.45),(8,1.2),(16,.75)):p.C[a:a+8]*=b;p.C[F-a-8:F-a]*=1/b;p.C[:,a:a+8]*=b;p.C[:,CW-a-8:CW-a]*=1/b
    p.block(48,40,150,F-40,(36,38,44),8,1.)
    for j in range(5):y=70+j*86;p.block(66,y,132,y+56,((210,60,46),(70,190,120),(226,120,50))[(j*2+k)%3] if j%2==0 else (60,64,72),6,1.,4)
    m=lambda d,w,h:d.rounded_rectangle((0,0,w-1,h-1),40,fill=255)
    p.cut(S(c['st']),face(c['f'],.86),386,449,390,F//2,m,0,1.08,sat=.55 if c['n'] in('Han',) else .85);p.box(197,F//2-225,583,F//2+224,p.on((150,156,164)),7,20)
    p.block(620,168,1120,352,(232,236,240),8,1.);p.text(620,122,'PERFECT HIBERNATION','ShareTechMono',46,p.on((240,170,90)),'ls',500)
    p.text(620,430,c['n'].upper(),'Orbitron',60,p.on(WHITE),'ls',500,wt=800);p.text(620,490,'THAW BEFORE DESSERT','ShareTechMono',40,p.on(ICE),'ls',500)
def back(p,k,c):
    p.block(0,0,CW,F,(32,52,40),0,1.,0);p.text(CW/2,106,c['n']+', trained you must be','Almendra-Bold',72,p.on((190,226,170)),'ms',1060)
    job(p,c,80,160,1020,62,'Almendra-Regular',p.on((236,244,226)));p.text(CW/2,500,'Tell nobody, you will.','Almendra-Bold',46,p.on((240,190,110)),'ms',1000)
def invite(k):
    p=Page(IW,IH,(252,240,224),3140+k,amt=.35);p.CREDIT=SHORT;W=(150,64,56)
    p.bleed(S('cloud'),(.1,0,1,.95),0,0,1080,760,1.12,credit=False);p.text(1064,814,SHORT,'CourierPrime-Regular',15,(130,90,76),'rs')
    p.draw(lambda d:[d.arc((540-r,760-r,540+r,760+r),180,360,fill=255,width=4) for r in(300,322)],(255,240,220),.9);p.cut(S(CAST[k]['st']),face(CAST[k]['f']),500,500,540,560,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.1);p.draw(lambda d:d.ellipse((290,310,790,810),outline=255,width=10),(255,240,220),1.)
    p.text(540,930,'CLOUD CITY','Righteous',110,W,'ms',900);p.lines([(140,1135,940,1135)],W,3)
    p.text(540,1230,'"We would be honored if you would join us."','DMSerifDisplay',52,(60,30,40),'ms',960)
    p.text(540,1310,'YOUR HOST','Oswald',38,W,'ms',wt=600,sp=8);p.lines([(240,1440,840,1440),(240,1600,840,1600)],W,3);p.text(540,1505,'LANDING','Oswald',38,W,'ms',wt=600,sp=8)
    p.text(540,1710,'Seated with '+CAST[k]['n'].replace('The ','the ')+'. Dinner, then the film.','BarlowCondensed-Medium',50,(60,30,40),'ms',940);p.text(540,1810,'The deal will not be altered further.','BarlowCondensed-Medium',44,W,'ms',900);return p
TABLE=(18,26,44);ORDER="stout pies|swamp dip|rootleaf stew|beef Wellington|ice cream|snow cones|peach fizz"
META={'host': 'the base commander at Echo Base', 'door': ('Door sign: Echo Base', 'The north entrance to Echo Base with the giant walkers in the snow behind it: shield doors shut at dark, bring a coat. The Empire Strikes Back tonight.'), 'show': ('The odds', 'The odds on everything tonight, worked out by a protocol droid, half of them crossed out in red'), 'place': ('Carbonite place cards', 'Six guests frozen in carbonite with the panels lit, and secret training on the back'), 'game': ('Stack training', 'Build a tower in turns while following a training rule, then snowflakes for the food'), 'whole': 'The Empire Strikes Back kit laid out flat: an Echo Base door sign, the odds, carbonite place cards, a stack training game card and an invitation to Cloud City', 'inside': ['An Echo Base sign for the door', 'The odds, worked out by a protocol droid', 'A carbonite slab and secret training for each guest', 'A stack training card for the table', "An invitation to Cloud City for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
