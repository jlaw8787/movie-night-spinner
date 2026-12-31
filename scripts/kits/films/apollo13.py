"""Apollo 13 (1995). An oxygen tank blows on the way to the Moon, the landing is off, and three astronauts ride a freezing lunar module home while Mission Control works the problem.
Showpiece: the moon landing party menu at the Lovell house. Door: launch day at the Cape. Place: flight crew badges with a job in Mission Control on the back. Game: mission fix, fix a disaster with three random things from around the house. Invite: a launch viewing pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Apollo 13 (1995)";KEY='apollo-13-1995';PRE='ap'
STILLS={
 'jim':(10,),
 'gene':(33,),
 'marilyn':(23,),
 'fred':(12,),
 'jack':(12,),
 'crew':(12,),
 'pad':(26,),
 'party':(23,)
}
CREDIT="Apollo 13 (1995), Universal Pictures. Still via TMDB.";SHORT='Apollo 13 (1995). Still via TMDB.'
INK=(18,22,32);ORANGE=(232,120,40);STEEL=(120,132,150);BLUE=(30,60,120);CREAM=(244,240,230);DARK=(14,18,30)
S=lambda i:f'ap-{i}'
CAST=[dict(n='Jim',st='jim',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You are the calm commander. Keep everyone at the table on track when the talk drifts.'),
 dict(n='Gene',st='gene',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You run the room. When something goes wrong at dinner, take charge and fix it.'),
 dict(n='Marilyn',st='marilyn',crop=(0.52,0.05,0.86,1.0),g=1.05,job='You hold the home front together. Make sure every guest has what they need.'),
 dict(n='Fred',st='fred',crop=(0.02,0.12,0.34,0.72),g=1.05,job='You are tough and a bit under the weather. Ask for the blanket or the warmest seat.'),
 dict(n='Jack',st='jack',crop=(0.68,0.12,1.0,0.72),g=1.05,job='You joined at the last minute. Introduce yourself to everyone like it is your first day.'),
 dict(n='The Crew',st='crew',crop=(0.0,0.05,1.0,0.8),g=1.05,job='You work as a team. Make sure no one finishes a course before everyone has been served.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(230,232,234)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[18,22,32]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def rocket(p,x,y,s=1.):
    """a little rocket, for scores"""
    p.lines([(x,y-28*s,x-8*s,y-14*s),(x,y-28*s,x+8*s,y-14*s),(x-8*s,y-14*s,x-8*s,y+14*s),(x+8*s,y-14*s,x+8*s,y+14*s),(x-8*s,y+14*s,x+8*s,y+14*s),(x-8*s,y+4*s,x-16*s,y+16*s),(x-16*s,y+16*s,x-8*s,y+14*s),(x+8*s,y+4*s,x+16*s,y+16*s),(x+16*s,y+16*s,x+8*s,y+14*s),(x-4*s,y+18*s,x,y+26*s),(x+4*s,y+18*s,x,y+26*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,228,232),4701,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(ORANGE,TONER),10,10)
    p.text(1240,460,'LAUNCH DAY','Oswald',250,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'THE CAPE, APRIL 1970. ALL SYSTEMS GO','Oswald',92,p.on(STEEL,TONER),'ms',2000,wt=600)
    p.text(1240,900,'NEXT STOP: THE MOON. THEN DINNER','Oswald',80,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.photo(S('pad'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(BLUE,TONER),6,6)
    p.text(1240,2600,'MISSION: DINNER AND A FILM','Oswald',120,p.on(BLUE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('If anything goes wrong, we fix it together.','Coats welcome, it gets cold out here.','Apollo 13 tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (242,238,228),4703,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'MOON LANDING PARTY','Oswald',170,p.on(ORANGE,TONER),'ms',2200,wt=600)
    p.text(1240,560,'AT THE LOVELL HOUSE. EVERYONE ON THE LAWN','Oswald',74,p.on(STEEL,TONER),'ms',2200,wt=600)
    p.photo(S('party'),(.15,0,.95,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('T MINUS 5','Devilled eggs'),('T MINUS 4','Square ravioli in a round bowl'),('T MINUS 3','Smoked brisket'),('T MINUS 2','Chicken pot pies'),('T MINUS 1','Heat shield baked Alaska'),('SPLASHDOWN','Moon night champagne')]
    for i,(a,b) in enumerate(L):
        y=1540+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(BLUE,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(214,212,206),2)
    p.text(1240,2560,'NO LEFTOVERS. WE BRING EVERYONE HOME','Oswald',74,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Dessert is served hot on the outside, cold in the middle.',font='GochiHand',size=80,col=BIRO,seed=5,a='m',w=2100)
    for i in range(6):rocket(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,222,236),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'FLIGHT CREW','Oswald',34,p.on(BLUE,TONER),'ls',700,wt=600);p.text(CW-70,110,'CONSOLE '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'STATUS: GO FOR DINNER','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your job in the room','BarlowCondensed-Bold',50,p.on(ORANGE,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Flight notes. Tell nobody.','BarlowCondensed-Medium',34,p.on(ORANGE,TONER),'ls',1060)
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
IST=['jim','gene','marilyn','fred','jack','crew'];ICR=[(.15,0,.8,1),(.15,0,.85,1),(.5,0,.9,1),(0,.1,.36,.75),(.65,.1,1,.75),(0,0,1,.85)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(242,238,228),4740+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'LAUNCH VIEWING PASS','Oswald',72,ORANGE,'ms',960,wt=600)
    p.text(80,320,'PASS '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'THE CAPE','CourierPrime-Bold',40,BLUE,'rs',400)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'MISSION','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the mission: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Apollo 13, with dinner. Lift off on time.','BarlowCondensed-Medium',40,ORANGE,'ms',940)
    return p
TABLE=(20,26,40);ORDER="devilled eggs|square ravioli|smoked brisket|chicken pot pies|baked Alaska|champagne"
META={'host':'the flight director in Mission Control','door':('Door sign: launch day at the Cape','A dark launch day sign with a still of the rocket on the pad at sunset from the film. All systems go.'),'show':('The moon landing party menu','A moon landing party menu with the night\'s dishes counting down to splashdown'),'place':('Flight crew place cards','Six flight crew badges with a photo, and a job in the room on the back'),'game':('Mission fix','Fix a silly disaster with three random things and win hands from the table, then rockets for the food'),'whole':'The Apollo 13 kit laid out flat: a launch day door sign, the moon landing party menu, flight crew place cards, a mission fix game card and a launch viewing pass invite','inside':['A launch day sign for the door','The moon landing party menu','A flight crew badge and a job for each guest','A mission fix card for the table',"A launch viewing pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
