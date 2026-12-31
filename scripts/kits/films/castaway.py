"""Cast Away (2000). A courier company troubleshooter survives a plane crash in the Pacific and spends four years alone on an island with a volleyball for a friend.
Showpiece: the island catch of the day menu. Door: the beach camp, population one. Place: washed up parcel labels with a survival job on the back. Game: island time, guess when a set number of seconds has passed with no clock. Invite: a message in a bottle."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Cast Away (2000)";KEY='cast-away-2000';PRE='ca'
STILLS={
 'chuck':(26,),
 'wilson':(10,),
 'tally':(0,),
 'fire':(19,),
 'camp':(20,),
 'rock':(5,)
}
CREDIT="Cast Away (2000), 20th Century Fox and DreamWorks. Still via TMDB.";SHORT='Cast Away (2000). Still via TMDB.'
INK=(26,26,22);SEA=(30,120,140);SAND=(222,196,150);CORAL=(220,90,60);CREAM=(246,240,226);DARK=(20,40,46)
S=lambda i:f'ca-{i}'
CAST=[dict(n='Chuck',st='chuck',crop=(0.5,0.0,0.95,0.7),g=1.05,job='You live by the clock. Keep time for every course and announce how long it took.'),
 dict(n='Wilson',st='wilson',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You never say a word. Stay silent for one whole course and let your face do the talking.'),
 dict(n='The Tally Tree',st='tally',crop=(0.6,0.0,1.0,0.8),g=1.05,job='You keep count. Count how many times someone says the word food tonight.'),
 dict(n='The Fire',st='fire',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You get very excited about small wins. Celebrate loudly when the food arrives.'),
 dict(n='The Beach Camp',st='camp',crop=(0.0,0.0,0.8,1.0),g=1.05,job='You make the best of things. Find something nice to say about every dish.'),
 dict(n='The Long Wait',st='rock',crop=(0.0,0.2,0.55,1.0),g=1.05,job='You are very patient. Be the last to start eating every course.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,232,214)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[26,26,22]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def palm(p,x,y,s=1.):
    """a little palm tree, for scores"""
    p.draw(lambda d:d.arc((x-2*s,y-22*s,x+18*s,y+30*s),150,230,fill=255,width=3),INK,1.)
    p.lines([(x+2*s,y-22*s,x-16*s,y-16*s),(x+2*s,y-22*s,x+20*s,y-16*s),(x+2*s,y-22*s,x-12*s,y-30*s),(x+2*s,y-22*s,x+16*s,y-30*s),(x-14*s,y+26*s,x+22*s,y+26*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,232,226),4901,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(250,244,230),10);p.box(120,160,2360,1040,p.on(SEA,TONER),10,10)
    p.text(1240,460,'THE BEACH CAMP','Oswald',230,INK,'ms',2000,wt=600)
    p.text(1240,700,'POPULATION: ONE, PLUS A VOLLEYBALL','Oswald',92,p.on(SEA,TONER),'ms',2000,wt=600)
    p.text(1240,900,'DINNER IS WHATEVER WASHED UP TODAY','Oswald',80,p.on(CORAL,TONER),'ms',2000,wt=600)
    p.photo(S('camp'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(CORAL,TONER),6,6)
    p.text(1240,2600,'CATCH OF THE DAY','Oswald',120,p.on(CORAL,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Crab, coconut and fish over the coals.','Shoes optional, sand guaranteed.','Cast Away tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,238,224),4903,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE ISLAND MENU','Oswald',190,p.on(SAND,TONER),'ms',2200,wt=600)
    p.text(1240,560,'COOKED ON THE FIRE YOU MADE YOURSELF','Oswald',76,p.on(CORAL,TONER),'ms',2200,wt=600)
    p.photo(S('fire'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('THE ROCKS','Crab claws, garlic butter'),('THE PALMS','Coconut and lime ceviche'),('THE LAGOON','Whole snapper over the coals'),('BACK HOME','Dry rub pork ribs'),('THE PALMS','Meringue, mango and passionfruit'),('THE COOLER','Dr Pepper over ice')]
    for i,(a,b) in enumerate(L):
        y=1540+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(SEA,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(220,212,196),2)
    p.text(1240,2560,'SEAFOOD AS FRESH AS IT GETS','Oswald',74,p.on(CORAL,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Please save the parcels. One of them stays shut.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2100)
    for i in range(6):palm(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,232,230),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'WASHED UP PARCEL','Oswald',34,p.on(SEA,TONER),'ls',700,wt=600);p.text(CW-70,110,'DAY '+str(1+k*200),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'DELIVER TO: THE DINNER TABLE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your island job','BarlowCondensed-Bold',50,p.on(SAND,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Island secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(CORAL,TONER),'ls',1060)
def card(p,n):
    c1=(SEA,CORAL)[n];c2=(CORAL,SEA)[n]
    p.text(90,240,'Island time','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'NO CLOCKS ON THE ISLAND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person keeps time on a phone. Everyone else hides their watches and phones, closes their eyes and stays silent. The timekeeper says go. Each person quietly raises a hand when they think the target time has passed. Closest to the target scores three points, next closest scores one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'ROUNDS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(['Round one: 20 seconds','Round two: 30 seconds','Round three: 45 seconds','Round four: 60 seconds','Round five: 90 seconds']):
        p.text(110,920+i*90,t,'BarlowCondensed-Medium',44,INK,'ls',1200)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PALM TREES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,156,146),2)
        for q in range(5):palm(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points washes up, by hand, in the sea.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['chuck','wilson','tally','fire','camp','rock'];ICR=[(.45,0,1,.75),(.1,0,.9,1),(.55,0,1,.85),(.1,0,.9,1),(0,0,.8,1),(0,.15,.6,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(244,238,224),4940+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'MESSAGE IN A BOTTLE','Oswald',72,SAND,'ms',960,wt=600)
    p.text(80,320,'BOTTLE '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'THE ISLAND','CourierPrime-Bold',40,CORAL,'rs',400)
    p.text(80,450,'TO','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'COME FOR','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the island: '+CAST[k]['n'],'BarlowCondensed-Medium',42,SEA,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Cast Away, with dinner. Rescue arrives at seven.','BarlowCondensed-Medium',40,CORAL,'ms',940)
    return p
TABLE=(30,60,66);ORDER="crab claws|ceviche|snapper|pork ribs|meringue|Dr Pepper"
META={'host':'the only person living on the island','door':('Door sign: the beach camp','A beach camp sign with a still of the shelter under the palms from the film. Population one, plus a volleyball.'),'show':('The island menu','An island menu cooked on a homemade fire, with the night\'s dishes'),'place':('Parcel label place cards','Six washed up parcel labels with a photo, and an island job on the back'),'game':('Island time','Close your eyes and guess when the target time has passed, with no clock, then palm trees for the food'),'whole':'The Cast Away kit laid out flat: a beach camp door sign, the island menu, parcel label place cards, an island time game card and a message in a bottle invite','inside':['A beach camp sign for the door','The island menu','A parcel label and an island job for each guest','An island time card for the table',"A message in a bottle for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
