"""Con Air (1997). A paroled Army Ranger catches a ride home on a prison transport plane just as the worst men on board take it over.
Showpiece: the in flight meal card for the Jailbird. Door: the Lerner Airfield sign. Place: a passenger wristband. Game: get the bunny home, a dice race. Invite: a boarding pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Con Air (1997)";KEY='con-air-1997';PRE='ca'
STILLS={
 'poe':(7,),
 'cyrus':(10,),
 'dog':(8,),
 'greene':(12,),
 'plane':(15,),
 'pair':(1,)
}
CREDIT="Con Air (1997), Touchstone Pictures. Still via TMDB.";SHORT='Con Air (1997). Still via TMDB.'
INK=(28,24,20);ORNG=(232,106,28);SAND=(226,200,150);DSAND=(150,116,70);NAVY=(30,40,70);CREAM=(248,242,226);RUST=(160,60,30);STEEL=(190,196,200)
S=lambda i:f'ca-{i}'
CAST=[dict(n='Cameron Poe',st='poe',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You just want to get home. Every time someone gets up from the table, ask them politely to sit back down so dinner can carry on.'),
 dict(n='Cyrus the Virus',st='cyrus',crop=(0.05,0.0,0.5,0.62),g=1.1,job='You think you run this flight. Pick one person tonight and give them a very calm, very long speech about the dessert.'),
 dict(n='Diamond Dog',st='dog',crop=(0.0,0.05,0.45,1.0),g=1.2,job='You read books and you want everyone to know it. Bring up one big word tonight and explain it whether anyone asks or not.'),
 dict(n='Garland Greene',st='greene',crop=(0.25,0.0,0.75,1.0),g=1.2,job='You are the quietest person on the plane. Say nothing until the main course, then say one strange, kind thing about the food.'),
 dict(n='The Bunny',st='cyrus',crop=(0.62,0.05,0.95,0.8),g=1.1,job='You are a present for a little girl and you must arrive safely. Hold on to one small thing all night and give it back to the host at the end.'),
 dict(n='The Jailbird',st='plane',crop=(0.45,0.0,1.0,1.0),g=1.05,job='You are the plane. Every time a new dish lands on the table, announce it like a captain: please return to your seats.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,236,214)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=420,y=600,w=580,s=96,f='felt',rot=-1,col=[28,24,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def jet(p,x,y,s=1.):
    """a little plane, for scores"""
    P=[(x-40*s,y),(x+30*s,y-6*s),(x+42*s,y),(x+30*s,y+6*s)]
    W=[(x-2*s,y-4*s),(x-16*s,y-30*s),(x-6*s,y-30*s),(x+14*s,y-4*s),(x+14*s,y+4*s),(x-6*s,y+30*s),(x-16*s,y+30*s),(x-2*s,y+4*s)]
    T=[(x-40*s,y),(x-46*s,y-16*s),(x-38*s,y-16*s),(x-30*s,y-2*s)]
    for q in(P,W,T):p.draw(lambda d,q=q:d.polygon(q,outline=255,width=3),INK)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (232,222,200),1401,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1000,SAND,10);p.box(120,160,2360,1000,p.on(INK,TONER),8,10)
    p.text(1240,480,'LERNER AIRFIELD','Bevan',230,p.on(RUST,TONER),'ms',2100)
    p.text(1240,700,'NEVADA. ONE RUNWAY. NO TOWER','Oswald',110,INK,'ms',2100,wt=600)
    p.text(1240,880,'PRIVATE LANDINGS ONLY','Oswald',80,p.on(DSAND,TONER),'ms',2100,wt=600)
    p.photo(S('plane'),(.0,.0,1,1),1700,956,1240,1690,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2380,2240,3260,CREAM,6);p.box(240,2380,2240,3260,p.on(ORNG,TONER),6,6)
    p.text(1240,2560,'INBOUND. DINNER ON LANDING','Oswald',120,p.on(ORNG,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Keep your hands where the host can see them.','Seat belts on until the main course.','Con Air tonight, with dinner.')):p.text(1240,2760+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,240,230),1403,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,360,NAVY,0)
    p.text(140,230,'JAILBIRD','Bevan',170,p.on(ORNG,TONER),'ls',1200)
    p.text(2340,230,'FLIGHT 1997','CourierPrime-Bold',90,p.on(CREAM,TONER),'rs',1000)
    p.text(140,500,'IN FLIGHT MEAL SERVICE. ALL PASSENGERS','Oswald',90,INK,'ls',2200,wt=600)
    p.photo(S('dog'),(.0,0,1,1),1000,560,1800,920,3,1.1,border=22,tapes=((0,-1,-4),))
    L=[('1','Jailbird peanuts'),('2','Lerner Airfield smoky beef jerky'),('3','Vegas strip shrimp'),('4','Desert airfield bacon cheeseburger'),('5','Vegas buffet steak'),('6','Bunny cake'),('7','Cyrus the Virus bourbon smash')]
    for i,(a,b) in enumerate(L):
        y=720+i*150;p.text(140,y,a,'CourierPrime-Bold',90,p.on(ORNG,TONER),'ls');p.text(260,y,b,'BarlowCondensed-Medium',72,INK,'ls',1000)
        p.lines([(260,y+30,1240,y+30)],(200,196,186),2)
    p.hand(1300,1540,'Save some cake for the bunny.',font='GochiHand',size=88,col=BIRO,seed=4,rot=-2,w=1040)
    p.block(140,1900,2340,2960,(226,230,236),8);p.box(140,1900,2340,2960,p.on(NAVY,TONER),5,8)
    p.text(200,2020,'CABIN RULES','Oswald',80,p.on(NAVY,TONER),'ls',1800,wt=600)
    for i,t in enumerate(('Stay in your seat until the plates are cleared.','No swapping places with the guards.','One bourbon smash each. Two if you behave.','Whoever finishes last helps with the landing, and the dishes.')):
        y=2190+i*190;p.box(200,y-70,270,y,INK,4,6);p.text(320,y,t,'BarlowCondensed-Medium',72,INK,'ls',1960)
    p.hand(1240,3230,'Next stop, dessert. Please return to your seats.',font='GochiHand',size=96,col=RUST,seed=6,a='m',w=2100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,ORNG,0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'PASSENGER','Oswald',34,INK,'ls',600,wt=600);p.text(CW-70,110,'SEAT '+str(k+1)+'A','CourierPrime-Bold',32,INK,'rs',300)
    p.text(470,410,'FLIGHT 1997. CARSON CITY TO DINNER','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,p.on(NAVY,TONER),'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,NAVY,0)
    p.text(60,86,'Orders from the cockpit','BarlowCondensed-Bold',50,p.on(ORNG,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'For your eyes only. Keep your hands where we can see them.','BarlowCondensed-Medium',34,p.on(RUST,TONER),'ls',1060)
EV={4:'Sandstorm. Back 2',7:'Hitch a ride. On 3',10:'Lost in the bone yard. Miss a go',13:'Tail wind. On 2',16:'Fire truck. On 3',18:'Wrong turn on the Strip. Back 4'}
def card(p,n):
    c1=(ORNG,NAVY)[n];c2=(NAVY,ORNG)[n]
    p.text(90,240,'Get the bunny home','Bevan',104,c1,'ls',1480)
    p.text(90,360,'A RACE FOR THE TABLE. ONE DIE AND A COIN EACH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone starts at the airfield with a coin on square 1. Take turns to roll and move. Land on a square with words, do what it says. First to square 20 gets the bunny home and picks the next film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i in range(20):
        r,cc=divmod(i,5);cc=cc if r%2==0 else 4-cc;x=90+cc*296;y=740+r*230
        p.box(x,y,x+276,y+210,INK,3,10)
        p.text(x+20,y+50,str(i+1),'Oswald',40,c1,'ls',100,wt=600)
        t='Airfield' if i==0 else 'Home' if i==19 else EV.get(i+1,'')
        if t:p.para(x+20,y+90,t,'BarlowCondensed-Medium',34,256,INK,1.15)
    p.text(90,1720,'PLANES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):jet(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Last one home clears the runway, and the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['poe','cyrus','dog','greene','cyrus','plane'];ICR=[(.1,0,.9,1),(0,0,.6,.75),(0,0,.55,1),(.15,0,.85,1),(.55,0,1,.85),(0,0,1,1)];IG=[1.05,1.1,1.2,1.2,1.1,1.05]
def invite(k):
    p=Page(IW,IH,(246,242,232),1440+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,NAVY,0)
    p.text(80,130,'BOARDING PASS','Oswald',70,ORNG,'ls',600,wt=600);p.text(1000,130,'JB 1997','CourierPrime-Bold',56,CREAM,'rs',400)
    p.text(80,330,'FROM','CourierPrime-Bold',38,INK,'ls',300);p.text(400,330,'Carson City','BarlowCondensed-Medium',48,INK,'ls',600)
    p.text(80,430,'PASSENGER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,615,1000,615)],INK,3)
    p.text(80,740,'TO','CourierPrime-Bold',38,INK,'ls',300);p.text(400,740,'Dinner, then a film','BarlowCondensed-Medium',48,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1100,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1400,'Flying with you tonight: '+CAST[k]['n'],'BarlowCondensed-Medium',42,NAVY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Con Air, with dinner. Please return to your seat.','BarlowCondensed-Medium',40,ORNG,'ms',940)
    return p
TABLE=(30,40,70);ORDER="peanuts|jerky|shrimp|cheeseburger|steak|bunny|bourbon"
META={'host':'the pilot who gets everyone home','door':('Door sign: Lerner Airfield','The Lerner Airfield sign from the Nevada desert, with the Jailbird on the runway. Con Air tonight.'),'show':('The Jailbird meal card','The in flight meal card for the Jailbird with the night\'s seven dishes and the cabin rules'),'place':('Passenger wristband place cards','Six passenger wristbands with the photo, a seat number and orders from the cockpit on the back'),'game':('Get the bunny home','A twenty square dice race from the airfield to home, with sandstorms and tail winds, then planes for the food'),'whole':'The Con Air kit laid out flat: a Lerner Airfield door sign, the Jailbird meal card, passenger wristband place cards, a get the bunny home race card and a boarding pass invite','inside':['A Lerner Airfield sign for the door','The Jailbird in flight meal card','A passenger wristband and a secret job for each guest','A get the bunny home race for the table','A boarding pass for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
