"""Cars (2006). A cocky race car gets stuck in a forgotten Route 66 town on his way to the big race, and finds friends who slow him down in the best way.
Showpiece: Flo's cafe menu. Door: the Radiator Springs town sign. Place: pit crew passes with a race job on the back. Game: pit stop, swap four things at the table as fast as you can while the pit chief times you. Invite: a race day pit pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Cars (2006)";KEY='cars-2006';PRE='cs'
STILLS={
 'lightning':(13,),
 'mater':(7,),
 'doc':(14,),
 'sally':(21,),
 'pit':(12,),
 'cafe':(29,),
 'town':(6,),
 'mesa':(26,)
}
CREDIT="Cars (2006), Pixar Animation Studios. Still via TMDB.";SHORT='Cars (2006). Still via TMDB.'
INK=(26,20,20);RED=(206,36,30);TEAL=(30,150,160);SAND=(230,170,100);CREAM=(248,240,228);DARK=(30,20,22)
S=lambda i:f'cs-{i}'
CAST=[dict(n='Lightning',st='lightning',crop=(0.2,0.05,0.85,1.0),g=1.05,job='You are very fast and a bit full of yourself. Try to finish every course first, then slow down for dessert.'),
 dict(n='Mater',st='mater',crop=(0.0,0.0,0.5,1.0),g=1.05,job='You are everyone\'s best friend. Tell a tall tale that nobody can quite believe.'),
 dict(n='Doc',st='doc',crop=(0.0,0.1,0.5,1.0),g=1.05,job='You have seen it all. Give some quiet advice to whoever is rushing their food.'),
 dict(n='Sally',st='sally',crop=(0.12,0.1,0.52,1.0),g=1.05,job='You love the old town. Suggest a slow drive somewhere nice after dinner.'),
 dict(n='The Pit Crew',st='pit',crop=(0.0,0.0,0.82,1.0),g=1.05,job='You are lightning fast at changing things. Clear and reset the plates between courses.'),
 dict(n='The Cafe',st='cafe',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You serve the best fuel in town. Make sure every glass stays topped up.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,232,214)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[26,20,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def flag(p,x,y,s=1.):
    """a little chequered flag, for scores"""
    p.lines([(x-20*s,y-26*s,x-20*s,y+28*s)],INK,3)
    p.draw(lambda d:d.rectangle((x-20*s,y-26*s,x+22*s,y+2*s),outline=255,width=3),INK,1.)
    for i in range(3):
        for j in range(2):
            if (i+j)%2==0:p.draw(lambda d,i=i,j=j:d.rectangle((x-20*s+i*14*s,y-26*s+j*14*s,x-6*s+i*14*s,y-12*s+j*14*s),fill=255),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (238,222,200),5601,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(250,244,230),10);p.box(120,160,2360,1040,p.on(RED,TONER),10,10)
    p.text(1240,440,'WELCOME TO TOWN','Oswald',220,INK,'ms',2000,wt=600)
    p.text(1240,680,'ON ROUTE 66. POPULATION: FRIENDLY','Oswald',92,p.on(TEAL,TONER),'ms',2000,wt=600)
    p.text(1240,880,'SPEED LIMIT: SLOW DOWN AND EAT','Oswald',80,p.on(RED,TONER),'ms',2000,wt=600)
    p.photo(S('town'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(TEAL,TONER),6,6)
    p.text(1240,2600,'RACE DAY DINNER','Oswald',120,p.on(TEAL,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Burgers, chilli and curly fries.','Park anywhere, just not on the cones.','Cars tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,238,226),5603,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,"FLO'S CAFE",'Oswald',210,p.on(TEAL,TONER),'ms',2200,wt=600)
    p.text(1240,560,'FINEST FUEL ON ROUTE 66','Oswald',80,p.on(SAND,TONER),'ms',2200,wt=600)
    p.photo(S('cafe'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('PIT STOP','Tyre stack onion rings'),('PIT STOP','Traffic cone curly fries'),('PIT STOP','Tractor corn'),('FULL TANK','Cafe burgers'),('FULL TANK','Beef chilli, cornbread'),('VICTORY LAP','Race cup sundae'),('VICTORY LAP','Oil can float')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(RED,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(222,212,196),2)
    p.text(1240,2560,'NO BURNOUTS IN THE CAR PARK','Oswald',74,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Fries come with a free tyre check.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):flag(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(240,214,206),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'PIT CREW PASS','Oswald',34,p.on(RED,TONER),'ls',700,wt=600);p.text(CW-70,110,'CAR '+str(95+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'ACCESS: PIT LANE AND DESSERT','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your race job','BarlowCondensed-Bold',50,p.on(SAND,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Team radio only. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,TEAL)[n];c2=(TEAL,RED)[n]
    p.text(90,240,'Pit stop','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'FOUR TYRES. ONE CLOCK','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Your four tyres are your fork, knife, spoon and glass. When the pit chief says go, swap all four with the person on your left, then sit back with your hands up. The pit chief times you on a phone. Drop anything and add five seconds. Fastest stop wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'PIT TIMES','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Crew '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',300);p.lines([(400,y+10,900,y+10)],(150,140,130),2);p.text(940,y,'seconds','BarlowCondensed-Medium',40,INK,'ls',300)
    p.text(90,1450,'FASTEST','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'FLAGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,150,140),2)
        for q in range(5):flag(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Slowest pit stop does the dishes, in the slow lane.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['lightning','mater','doc','sally','pit','cafe'];ICR=[(.15,0,.9,1),(0,0,.55,1),(0,0,.55,1),(.1,0,.55,1),(0,0,.85,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(246,238,226),5640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'PIT PASS','Oswald',90,SAND,'ms',960,wt=600)
    p.text(80,320,'BAY '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'RACE DAY','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'CREW','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'RACE','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in the pits: '+CAST[k]['n'],'BarlowCondensed-Medium',42,TEAL,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Cars, with dinner. Engines on at seven.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(44,26,24);ORDER="onion rings|curly fries|corn|burgers|chilli|sundae|oil can float"
META={'host':'the owner of the town cafe on Route 66','door':('Door sign: welcome to town on Route 66','A town welcome sign with a still of the townsfolk crowding the road from the film. Speed limit: slow down and eat.'),'show':("Flo's cafe menu","A Route 66 cafe menu with the night's dishes as pit stops and full tanks"),'place':('Pit crew place cards','Six pit crew passes with a photo, and a race job on the back'),'game':('Pit stop','Swap your fork, knife, spoon and glass with your neighbour against the clock, then flags for the food'),'whole':'The Cars kit laid out flat: a town welcome door sign, the cafe menu, pit crew place cards, a pit stop game card and a pit pass invite','inside':['A town welcome sign for the door','The cafe menu','A pit crew pass and a race job for each guest','A pit stop card for the table',"A pit pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
