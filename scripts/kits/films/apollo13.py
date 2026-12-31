"""Apollo 13 (1995). An oxygen tank blows on the way to the Moon and Mission Control has to bring three men home.
Showpiece: the square filter, round hole procedure, drawn up overnight in Houston. Door: Mission Control. Place: a sewn mission patch. Game: mission fix. Invite: the launch tower at sunrise with the go, no go lights."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Apollo 13 (1995)";KEY='apollo-13-1995';PRE='ap'
STILLS={'jim':(10,),'gene':(33,),'marilyn':(23,),'fred':(12,),'jack':(12,),'crew':(12,),'pad':(26,),'table':(32,),'window':(17,),'earth':(28,)
}
CREDIT="Apollo 13 (1995), Universal Pictures. Still via TMDB.";SHORT='Apollo 13 (1995). Still via TMDB.'
INK=(18,22,32);ORANGE=(232,120,40);STEEL=(120,132,150);BLUE=(30,60,120);CREAM=(244,240,230);DARK=(14,18,30)
S=lambda i:f'ap-{i}'
CAST=[dict(n='Jim',st='jim',f=(.5,.36,.8),job='You are the calm commander. Keep everyone at the table on track when the talk drifts.'),
 dict(n='Gene',st='gene',f=(.47,.32,.66),job='You run the room. When something goes wrong at dinner, take charge and fix it.'),
 dict(n='Marilyn',st='marilyn',f=(.63,.32,.5),job='You hold the home front together. Make sure every guest has what they need.'),
 dict(n='Fred',st='fred',f=(.18,.23,.44),job='You are tough and a bit under the weather. Ask for the blanket or the warmest seat.'),
 dict(n='Jack',st='jack',f=(.83,.28,.44),job='You joined at the last minute. Introduce yourself to everyone like it is your first day.'),
 dict(n='The Crew',st='crew',f=(.5,.4,.8),job='You work as a team. Make sure no one finishes a course before everyone has been served.')]
stock=lambda k:(206,222,236)
NAME=dict(x=620,y=290,w=470,s=120)
GSTOCK=[CREAM,(230,232,234)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1230,w=800,s=120,f='felt',rot=-1,col=[18,22,32],a='m'),host=dict(x=330,y=1400,w=600,s=76),day=dict(x=330,y=1510,w=340,s=76),time=dict(x=800,y=1510,w=200,s=76))
def rocket(p,x,y,s=1.):
    """a little rocket, for scores"""
    p.lines([(x,y-28*s,x-8*s,y-14*s),(x,y-28*s,x+8*s,y-14*s),(x-8*s,y-14*s,x-8*s,y+14*s),(x+8*s,y-14*s,x+8*s,y+14*s),(x-8*s,y+14*s,x+8*s,y+14*s),(x-8*s,y+4*s,x-16*s,y+16*s),(x-16*s,y+16*s,x-8*s,y+14*s),(x+8*s,y+4*s,x+16*s,y+16*s),(x+16*s,y+16*s,x+8*s,y+14*s),(x-4*s,y+18*s,x,y+26*s),(x+4*s,y+18*s,x,y+26*s)],INK,3)
THINGS=['A sock','Sticky tape','A shoelace','A spoon','A plastic bag','A book cover','A rubber band','A pencil','A sandwich bag','A torch']
def card(p,n):
    c1=(BLUE,ORANGE)[n];c2=(ORANGE,BLUE)[n]
    p.text(90,240,'Mission fix','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'FIX IT WITH WHAT IS ON BOARD','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. The person on your left names a small disaster, like the dog ate the remote. Pick three things from the list below. You have one minute to explain, with total confidence, how those three things fix it. Then everyone who is convinced raises a hand. Score a point for each hand.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'ON BOARD','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(THINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'ROCKETS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,166),2)
        for q in range(5):rocket(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does splashdown duty: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(226,230,226),3601,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.bleed(S('gene'),(0,0,1,1),0,0,2480,1395,1.05)
    p.block(0,1395,2480,1760,(150,30,34),0);p.text(1240,1640,'MISSION CONTROL','Oswald',240,p.on(WHITE),'ms',2200,wt=700,sp=8)
    p.text(1240,1930,'HOUSTON. APRIL 1970','Oswald',110,BLUE,'ms',2100,wt=600,sp=8)
    p.lines([(200,2000,2280,2000)],BLUE,8)
    for i,t in enumerate(('Nobody goes home until they do.','Coffee is on. It has been on since Saturday.','Know the answer before you open the door.','White vest worn by the cook only.')):p.text(1240,2190+i*150,t,'CourierPrime-Bold',92,INK,'ms',2160)
    for i,t in enumerate(('STARTERS','MAINS','DESSERT','FILM')):
        x=240+i*510;p.block(x,2830,x+470,3090,(44,140,80),14);p.text(x+235,2910,t,'Oswald',72,p.on(WHITE),'mm',420,wt=600);p.text(x+235,3010,'GO','Oswald',84,p.on(WHITE),'mm',wt=700)
    p.text(1240,3300,'APOLLO 13 TONIGHT, WITH DINNER','Oswald',110,(150,30,34),'ms',2100,wt=600,sp=5)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,248,238),3603,low,folds=(1170,2340));p.CREDIT=CREDIT
    if not p.low:p.lines([(x,0,x,3508) for x in range(80,2480,80)]+[(0,y,2480,y) for y in range(80,3508,80)],(196,216,226),2)
    p.block(100,100,2380,430,(250,248,238),0,1.,0);p.box(100,100,2380,430,INK,6)
    p.text(150,205,'PROCEDURE','CourierPrime-Bold',60,INK,'ls');p.text(150,370,'SQUARE FILTER, ROUND HOLE','Oswald',150,INK,'ls',1640,wt=600)
    p.text(2330,240,'READ UP TO THE CREW','CourierPrime-Bold',44,INK,'rs',700);p.text(2330,370,'NO REHEARSAL','CourierPrime-Bold',44,(178,34,40),'rs',700)
    p.para(130,500,'Problem: the air on board is going bad. The good filters are square. The hole is round. Use only what is up there with them.','CourierPrime-Bold',58,2200,INK,1.3)
    # the drawing
    x,y=230,900
    p.block(x,y,x+560,y+560,(226,232,226),0);p.box(x,y,x+560,y+560,BIRO,10);p.box(x+50,y+50,x+510,y+510,BIRO,5)
    p.lines([(x+50+i*46,y+50,x+50+i*46,y+510) for i in range(1,10)]+[(x+50,y+50+i*46,x+510,y+50+i*46) for i in range(1,10)],(120,140,190),3)
    p.hand(x+280,y+660,'this one is square',size=110,seed=2,a='m',w=640)
    p.strike([(860,1180),(960,1150),(1090,1180)],(178,34,40),16);p.strike([(1030,1120),(1096,1182),(1026,1236)],(178,34,40),16)
    for r,w in((280,10),(230,5),(120,5)):p.draw(lambda d,r=r,w=w:d.ellipse((1450-r,1180-r,1450+r,1180+r),outline=255,width=w),BIRO)
    p.hand(1450,1560,'this one is not',size=110,seed=3,a='m',w=640)
    p.photo(S('window'),(0,0,1,1),500,340,2110,1120,3,1.15,border=22,tapes=((0,-1,-5),))
    p.hand(2110,1420,'they are waiting',size=92,seed=4,a='m',rot=2)
    p.text(130,1760,'ON BOARD','Oswald',84,INK,'ls',wt=600);p.text(1270,1760,'STEPS','Oswald',84,INK,'ls',wt=600);p.lines([(130,1790,1130,1790),(1270,1790,2350,1790)],INK,6)
    for i,t in enumerate(('2 square canisters','2 plastic bags','1 flight plan cover','1 suit hose','1 roll of grey tape','1 sock')):
        yy=1920+i*130;p.box(130,yy-58,194,yy+6,INK,5);p.strike([(140,yy-30),(160,yy-8),(210,yy-80)],BIRO,10);p.text(240,yy,t,'CourierPrime-Bold',66,INK,'ls',900)
    yy=1870
    for i,t in enumerate(('Put the bag over the square end.','Make an arch from the cover so the bag stays open.','Push the hose through. Tape it.','Plug the leak with the sock.','Tape everything again.')):
        p.text(1270,yy+56,str(i+1),'Oswald',84,(178,34,40),'ls',wt=600);yy=p.para(1360,yy,t,'CourierPrime-Bold',62,960,INK,1.25)+34
    p.photo(S('table'),(0,0,1,1),900,506,620,3130,-2,1.1,border=22,tapes=((-.9,-1,-30),(.9,-1,30)))
    p.stamp('IT WORKS',1800,2990,-4,170,(44,120,70));p.hand(1240,3230,'ugly. holds. put the coffee on.',size=124,seed=9,w=1120);p.hand(1240,3370,'dinner is next. same rules.',size=124,seed=11,w=1120)
    return p.out('show-black' if low else 'show')
def patch(p,cx,cy,R,edge):
    if not p.low:p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255),edge,1.)
    p.draw(lambda d:[d.line((cx+(R-20)*np.cos(a),cy+(R-20)*np.sin(a),cx+R*np.cos(a+.03),cy+R*np.sin(a+.03)),fill=255,width=3) for a in np.arange(0,6.283,.045)],p.on((255,220,150)),.55)
    p.draw(lambda d:d.ellipse((cx-R+24,cy-R+24,cx+R-24,cy+R-24),outline=255,width=5),p.on(WHITE),.9)
def front(p,k,c):
    patch(p,300,F//2,246,(ORANGE,BLUE,(178,34,40))[k%3])
    p.cut(S(c['st']),face(c['f']),390,390,300,F//2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.1)
    p.block(590,120,1130,340,WHITE,16,1.);p.draw(lambda d:[d.line((x,134,x+14,134),fill=255,width=5) for x in range(606,1110,26)]+[d.line((x,326,x+14,326),fill=255,width=5) for x in range(606,1110,26)],(178,34,40))
    p.text(860,420,c['n'].upper(),'Oswald',76,BLUE,'ms',520,wt=600,sp=4);p.text(860,484,'APOLLO 13. DINNER CREW','CourierPrime-Bold',36,INK,'ms',540)
def back(p,k,c):
    if not p.low:p.lines([(0,y,CW,y) for y in range(60,F,60)],(176,198,218),2)
    p.text(CW/2,100,c['n'].upper()+', YOU ARE GO','Oswald',72,(178,34,40),'ms',1060,wt=600)
    job(p,c,70,160,1040,56,'CourierPrime-Bold');p.text(CW/2,500,'Do not read this out on the open channel.','CourierPrime-Regular',36,INK,'ms',1040)
def invite(k):
    p=Page(IW,IH,(250,246,234),3640+k);p.CREDIT=SHORT
    p.bleed(S('pad'),(.15,0,.85,1),0,0,1080,868,1.1)
    p.text(540,1010,'YOU ARE GO FOR DINNER','Oswald',104,(178,34,40),'ms',960,wt=700)
    p.text(540,1075,'APOLLO 13, THEN SPLASHDOWN','Oswald',44,BLUE,'ms',900,wt=600,sp=4)
    p.lines([(120,1262,960,1262)],INK,4)
    for y,s in((1400,'HOST'),(1510,'LAUNCH')):p.text(90,y,s,'Oswald',46,BLUE,'ls',220,wt=600);p.lines([(330,y+16,1000,y+16)],INK,3)
    for i,(t,s) in enumerate((('STARTERS','GO'),('MAINS','GO'),('DESSERT','GO'))):x=60+i*330;p.block(x,1590,x+300,1780,(44,140,80),12);p.text(x+150,1645,t,'Oswald',46,WHITE,'mm',260,wt=600);p.text(x+150,1720,s,'Oswald',54,WHITE,'mm',wt=700)
    p.text(540,1860,'Your seat: '+CAST[k]['n']+'. Coats on, it gets cold out there.','CourierPrime-Bold',36,INK,'ms',980);return p
TABLE=(20,26,40);ORDER="devilled eggs|square ravioli|smoked brisket|chicken pot pies|baked Alaska|champagne"
META={'host': 'the flight director in Mission Control', 'door': ('Door sign: Mission Control', 'A Mission Control sign, Houston, April 1970, with the flight director leaning in and four green go lights for dinner. Apollo 13 tonight.'), 'show': ('The square filter procedure', 'The square filter, round hole procedure on graph paper: what is on board, the steps, a drawing, and a stamp that says it works'), 'place': ('Mission patch place cards', 'Six sewn mission patches with a photo, and a job on the back'), 'game': ('Mission fix', 'Fix a silly disaster with three random things and win hands from the table, then rockets for the food'), 'whole': 'The Apollo 13 kit laid out flat: a Mission Control door sign, the square filter procedure, mission patch place cards, a mission fix game card and a launch pass', 'inside': ['A Mission Control sign for the door', 'The square filter, round hole procedure', 'A mission patch and a job for each guest', 'A mission fix card for the table', "A launch pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
