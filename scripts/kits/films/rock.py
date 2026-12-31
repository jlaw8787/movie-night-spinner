"""The Rock (1996). An FBI chemist and the only man ever to escape Alcatraz have to break back in to save San Francisco.
Showpiece: the hotel room service menu. Door: the Alcatraz tour boat pier. Place: cell block tags. Game: find the green pea, a cup shell game. Invite: a tour boat ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Rock (1996)";KEY='the-rock-1996';PRE='rk'
STILLS={
 'trio':(0,),
 'stan':(16,),
 'beads':(2,),
 'island':(4,),
 'flares':(7,)
}
CREDIT="The Rock (1996), Hollywood Pictures. Still via TMDB.";SHORT='The Rock (1996). Still via TMDB.'
INK=(20,22,24);RUST=(170,60,34);CREAM=(246,242,232);GREEN=(70,170,60);NAVY=(28,40,60);STONE=(150,146,136)
S=lambda i:f'rk-{i}'
CAST=[dict(n='Mason',st='trio',crop=(0.3,0.0,0.7,0.8),g=1.05,job='You are the only one who ever got out. Once tonight, find a clever way out of a job nobody wants.'),
 dict(n='Goodspeed',st='stan',crop=(0.42,0.0,0.85,0.75),g=1.1,job='You are a nervous expert. Explain one dish tonight in far too much detail, then apologise.'),
 dict(n='General Hummel',st='trio',crop=(0.0,0.0,0.34,0.8),g=1.05,job='You love a plan with demands. Make one polite demand of the table tonight, and get it met.'),
 dict(n='The Green Beads',st='beads',crop=(0.6,0.0,0.92,1.0),g=1.1,job='You are fragile. Hand every dish around the table very, very carefully.'),
 dict(n='The Island',st='island',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You keep everyone in. Make sure nobody leaves the table before dessert.'),
 dict(n='The Green Flares',st='flares',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You are the all clear signal. Raise both arms when the food is ready, and lead the cheer.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,236,224)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[20,22,24]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def pea(p,x,y,s=1.):
    """a green bead, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-20*s,x+20*s,y+20*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-12*s,y-12*s,x+12*s,y+12*s),200,260,fill=255,width=3),INK,1.)
def cup(p,x,y,s=1.):
    P=[(x-60*s,y+70*s),(x+60*s,y+70*s),(x+42*s,y-60*s),(x-42*s,y-60*s)]
    p.draw(lambda d:d.polygon(P,fill=255),p.on(RUST,TONER),1.)
    p.lines([(x-64*s,y+70*s,x+64*s,y+70*s)],INK,4)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (228,230,228),2701,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,NAVY,10);p.box(150,190,2330,1010,p.on(STONE,TONER),4,8)
    p.text(1240,440,'ALCATRAZ ISLAND','Oswald',200,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.text(1240,680,'TOUR BOAT DEPARTS THIS PIER','Oswald',100,p.on(GREEN,TONER),'ms',2100,wt=600)
    p.text(1240,890,'NO GUESTS LEFT BEHIND','Oswald',80,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.photo(S('island'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RUST,TONER),6,6)
    p.text(1240,2600,'TONIGHT\'S CROSSING','Oswald',120,p.on(RUST,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Dinner first, then the island.','Watch for the green flares.','The Rock tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,242,232),2703,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.box(140,140,2340,3368,p.on(NAVY,TONER),6,4);p.box(170,170,2310,3338,p.on(NAVY,TONER),2,4)
    p.text(1240,380,'ROOM SERVICE','PlayfairSC-Black',150,p.on(NAVY,TONER),'ms',2000)
    p.text(1240,540,'THE PRESIDENTIAL SUITE, SAN FRANCISCO','Oswald',70,p.on(RUST,TONER),'ms',2000,wt=600)
    p.photo(S('trio'),(.0,0,1,1),1060,600,1240,1020,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Starter','Sourdough with salted butter'),('Starter','Green pea arancini'),('Starter','Fisherman\'s Wharf shrimp'),('Main','Cioppino and garlic toast'),('Main','The suite\'s room service platter'),('Dessert','Dark chocolate brownie squares'),('Bar','Single malt Rob Roy')]
    for i,(a,b) in enumerate(L):
        y=1460+i*140;p.text(300,y,a.upper(),'Oswald',54,p.on(GREEN,TONER),'ls',420,wt=600);p.text(760,y,b,'IMFell',80,INK,'ls',1450)
        p.lines([(300,y+30,2180,y+30)],(214,210,200),2)
    p.text(1240,2540,'ORDERS TAKEN DAY AND NIGHT. PLEASE KNOCK TWICE','Oswald',62,p.on(RUST,TONER),'ms',1900,wt=600)
    p.hand(1240,2780,'Charge it to the room. The government is paying.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=1900)
    for i in range(3):cup(p,840+i*400,3120,1.1)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,216,214),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'CELL BLOCK D','Oswald',34,p.on(RUST,TONER),'ls',600,wt=600);p.text(CW-70,110,'CELL '+str(10+k*3),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'ALCATRAZ. LIGHTS OUT AFTER THE FILM','CourierPrime-Bold',24,INK,'ls',700)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,NAVY,0)
    p.text(60,86,'Your orders','BarlowCondensed-Bold',50,p.on(GREEN,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Classified. Tell nobody.','BarlowCondensed-Medium',34,p.on(RUST,TONER),'ls',1060)
def card(p,n):
    c1=(GREEN,RUST)[n];c2=(RUST,GREEN)[n]
    p.text(90,240,'Find the green pea','PlayfairSC-Black',110,c1,'ls',1480)
    p.text(90,360,'YOU NEED THREE CUPS AND ONE PEA FROM YOUR PLATE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The hider puts a pea under one of three upside down cups, then slides them around, slowly at first. Everyone else points at the cup they think hides the pea. Lift it. Everyone who was right scores a point. If nobody was right, the hider scores two. Pass the cups on.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i in range(3):cup(p,330+i*420,1020,1.3)
    p.draw(lambda d:d.ellipse((730,1110,770,1150),outline=255,width=3),INK,1.)
    p.text(90,1260,'HARDER: five swaps, then seven, then ten','BarlowCondensed-Medium',44,INK,'ls',1400)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'GREEN BEADS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):pea(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points rows the dishes back across the bay.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['trio','stan','trio','beads','island','flares'];ICR=[(.25,0,.75,.9),(.35,0,.9,.85),(0,0,.4,.9),(.55,0,.95,1),(0,0,1,1),(.1,0,.9,1)];IG=[1.05,1.1,1.05,1.1,1.05,1.05]
def invite(k):
    p=Page(IW,IH,(244,242,234),2740+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,NAVY,0)
    p.text(540,130,'TOUR BOAT TICKET','Oswald',76,CREAM,'ms',960,wt=600)
    p.text(80,320,'SEAT '+str(1+k)+'A','CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'ALCATRAZ','CourierPrime-Bold',40,RUST,'rs',400)
    p.text(80,450,'PASSENGER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'TOUR','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on board: '+CAST[k]['n'],'BarlowCondensed-Medium',42,NAVY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Rock, with dinner. Return trip included.','BarlowCondensed-Medium',40,RUST,'ms',940)
    return p
TABLE=(30,36,44);ORDER="sourdough|arancini|shrimp|cioppino|room service|brownies|rob roy"
META={'host':'the tour guide with the only map','door':('Door sign: the Alcatraz tour boat pier','A navy Alcatraz Island sign, tour boat departs this pier, with the island from the film. The Rock tonight.'),'show':('The room service menu','A grand hotel room service menu with the night\'s dishes, from sourdough to a single malt Rob Roy'),'place':('Cell block tag place cards','Six cell block tags with the photo and a cell number, and classified orders on the back'),'game':('Find the green pea','A three cup shell game with a pea from your plate, then green beads for the food'),'whole':'The Rock kit laid out flat: an Alcatraz pier door sign, the room service menu, cell block place cards, a find the green pea game card and a tour boat ticket invite','inside':['An Alcatraz pier sign for the door','The room service menu','A cell block tag and a secret job for each guest','A find the green pea card for the table',"A tour boat ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
