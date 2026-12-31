"""The Empire Strikes Back (1980). The rebels flee the ice planet Hoth, Luke trains in a swamp with an old master, and Han and Leia head to a city in the clouds.
Showpiece: the Cloud City dining room menu. Door: the Echo Base sign on the ice planet. Place: base crew cards with secret training on the back. Game: stack training, build a tower under strange training rules. Invite: an Echo Base crew call."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Empire Strikes Back (1980)";KEY='the-empire-strikes-back-1980';PRE='es'
STILLS={
 'luke':(12,),
 'yoda':(40,),
 'vader':(28,),
 'han':(22,),
 'leia':(22,),
 'walkers':(33,),
 'cloud':(41,)
}
CREDIT="The Empire Strikes Back (1980), Lucasfilm. Still via TMDB.";SHORT='The Empire Strikes Back (1980). Still via TMDB.'
INK=(16,22,34);ICE=(150,190,220);ORANGE=(226,120,50);CREAM=(238,242,246);DARK=(14,22,40);STEEL=(110,124,146)
S=lambda i:f'es-{i}'
CAST=[dict(n='Luke',st='luke',crop=(0.12,0.0,0.55,1.0),g=1.05,job='You are in training tonight. Try every dish, even the one you are not sure about.'),
 dict(n='Yoda',st='yoda',crop=(0.15,0.0,0.75,1.0),g=1.05,job='You are small and very wise. Give one piece of good advice to each person at the table.'),
 dict(n='Vader',st='vader',crop=(0.25,0.0,0.85,1.0),g=1.05,job='You breathe loudly and say little. Answer every question tonight with a slow nod.'),
 dict(n='Han',st='han',crop=(0.52,0.0,1.0,1.0),g=1.05,job='You are sure of yourself. Brag that you could have cooked this faster.'),
 dict(n='Leia',st='leia',crop=(0.25,0.1,0.58,1.0),g=1.05,job='You are in charge here. Give the orders for who sits where and who serves.'),
 dict(n='The Walkers',st='walkers',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You are big and slow. Walk to the kitchen with very heavy steps whenever you get up.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(226,234,242)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[16,22,34]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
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
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (214,224,234),4001,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(ICE,TONER),10,10)
    p.text(1240,460,'ECHO BASE','Oswald',250,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'THE ICE PLANET. SHUT THE DOOR BEHIND YOU','Oswald',88,p.on(ICE,TONER),'ms',2000,wt=600)
    p.text(1240,900,'HEATERS ON. DINNER IN THE HANGAR','Oswald',80,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.photo(S('walkers'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(STEEL,TONER),6,6)
    p.text(1240,2600,'THE DINNER STRIKES BACK','Oswald',120,p.on(INK,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Coats off, it is warm inside.','Big walkers spotted outside, so eat quickly.','The Empire Strikes Back tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,232,222),4003,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'CLOUD CITY','Oswald',200,p.on(ORANGE,TONER),'ms',2200,wt=600)
    p.text(1240,560,'THE DINING ROOM. TABLE FOR ONE MORE GUEST','Oswald',72,p.on(STEEL,TONER),'ms',2200,wt=600)
    p.photo(S('cloud'),(.15,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('ICE PLANET','Beef and stout pies'),('SWAMP','Swamp dip'),('SWAMP','Rootleaf stew'),('CLOUDS','Beef Wellington'),('CLOUDS','Frozen solid ice cream'),('ICE PLANET','Snow cones'),('CLOUDS','Peach fizz')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',54,p.on(STEEL,TONER),'ls',420);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(214,208,200),2)
    p.text(1240,2560,'DESSERT IS SERVED VERY, VERY COLD','Oswald',74,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Check who is behind the doors before you sit down.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):flake(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(204,218,232),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'ECHO BASE CREW','Oswald',34,p.on(STEEL,TONER),'ls',700,wt=600);p.text(CW-70,110,'BAY '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'POST: THE DINNER TABLE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your training','BarlowCondensed-Bold',50,p.on(ORANGE,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Secret orders. Tell nobody.','BarlowCondensed-Medium',34,p.on(ORANGE,TONER),'ls',1060)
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
IST=['luke','yoda','vader','han','leia','walkers'];ICR=[(.1,0,.55,1),(.1,0,.8,1),(.2,0,.85,1),(.5,0,1,1),(.22,.1,.6,1),(.1,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(226,234,242),4040+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'CREW CALL','Oswald',84,ICE,'ms',960,wt=600)
    p.text(80,320,'BAY '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'ECHO BASE','CourierPrime-Bold',40,ORANGE,'rs',400)
    p.text(80,450,'CREW','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'ORDERS','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the base: '+CAST[k]['n'],'BarlowCondensed-Medium',42,STEEL,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Empire Strikes Back, with dinner. Wrap up warm.','BarlowCondensed-Medium',38,ORANGE,'ms',940)
    return p
TABLE=(18,26,44);ORDER="stout pies|swamp dip|rootleaf stew|beef Wellington|ice cream|snow cones|peach fizz"
META={'host':'the base commander at Echo Base','door':('Door sign: Echo Base on the ice planet','A dark Echo Base sign with a still of the giant walkers in the snow from the film. Dinner in the hangar tonight.'),'show':('The Cloud City dining room menu','A city in the clouds dining room menu with the night\'s dishes from the ice planet, the swamp and the clouds'),'place':('Base crew place cards','Six Echo Base crew cards with a photo, and secret training on the back'),'game':('Stack training','Build a tower in turns while following a training rule, then snowflakes for the food'),'whole':'The Empire Strikes Back kit laid out flat: an Echo Base door sign, the Cloud City dining room menu, base crew place cards, a stack training game card and a crew call invite','inside':['An Echo Base sign for the door','The Cloud City dining room menu','A crew card and secret training for each guest','A stack training card for the table',"A crew call for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
