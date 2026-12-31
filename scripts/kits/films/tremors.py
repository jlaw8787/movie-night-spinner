"""Tremors (1990). Two handymen in a tiny Nevada town find giant worms hunting under the ground.
Showpiece: the Chang's Market menu board. Door: the town sign for Perfection, Nevada. Place: resident cards with a town job on the back. Game: feet up, lift your feet off the floor when the ground rumbles. Invite: a town notice."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Tremors (1990)";KEY='tremors-1990';PRE='tm'
STILLS={
 'val':(6,),
 'earl':(6,),
 'rhonda':(7,),
 'town':(26,),
 'worm':(18,),
 'run':(41,)
}
CREDIT="Tremors (1990), Universal Pictures. Still via TMDB.";SHORT='Tremors (1990). Still via TMDB.'
INK=(30,22,16);DUST=(196,150,96);RUST=(176,70,36);SKY=(60,110,160);CREAM=(244,236,222);DARK=(44,30,20)
S=lambda i:f'tm-{i}'
CAST=[dict(n='Val',st='val',crop=(0.05,0.0,0.6,1.0),g=1.05,job='You always have a plan to get out of town. Share one big idea for next weekend.'),
 dict(n='Earl',st='earl',crop=(0.62,0.0,1.0,1.0),g=1.05,job='You are the steady one. Calm everyone down if the table gets too loud.'),
 dict(n='Rhonda',st='rhonda',crop=(0.66,0.0,1.0,0.8),g=1.05,job='You are the scientist in town. Explain one dish like it is a big discovery.'),
 dict(n='The Town Sign',st='town',crop=(0.55,0.05,0.95,0.75),g=1.05,job='You are small but proud. Count how many people are at the table and announce the population.'),
 dict(n='The Worm',st='worm',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You are always hungry. Be the first to reach for seconds.'),
 dict(n='The Big Run',st='run',crop=(0.05,0.0,0.85,1.0),g=1.05,job='You keep everyone moving. Get the plates cleared fast after each course.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(238,226,206)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[30,22,16]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def rock(p,x,y,s=1.):
    """a little boulder, for scores"""
    P=[(x-24*s,y+18*s),(x-20*s,y-6*s),(x-6*s,y-20*s),(x+12*s,y-16*s),(x+24*s,y+2*s),(x+20*s,y+18*s)]
    p.lines([P[i]+P[(i+1)%len(P)] for i in range(len(P))],INK,3)
    p.lines([(x-6*s,y-4*s,x+6*s,y+2*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,214,190),3801,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(250,248,240),10);p.box(120,160,2360,1040,p.on(INK,TONER),10,10)
    p.text(1240,360,'CITY OF','Oswald',100,INK,'ms',2000,wt=600)
    p.text(1240,620,'PERFECTION','Oswald',250,INK,'ms',2000,wt=600)
    p.text(1240,900,'NEVADA. KEEP OFF THE DIRT','Oswald',90,p.on(RUST,TONER),'ms',2000,wt=600)
    p.photo(S('town'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RUST,TONER),6,6)
    p.text(1240,2600,'POPULATION: DINNER GUESTS','Oswald',120,p.on(RUST,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Something underground is hungry too.','Walk softly to the table.','Tremors tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (238,228,210),3803,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,"CHANG'S MARKET",'Oswald',190,p.on(DUST,TONER),'ms',2200,wt=600)
    p.text(1240,560,'GROCERIES. HARDWARE. HOT FOOD','Oswald',76,p.on(RUST,TONER),'ms',2200,wt=600)
    p.photo(S('rhonda'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('SNACKS','Spiced nuts and crackling'),('SNACKS','Pole vault jerky'),('GRILL','Sirloin, sausages, beans, slaw'),('BUNKER','Franks and beans'),('SWEET','Chocolate dirt cups'),('COOLER','Bourbon iced tea')]
    for i,(a,b) in enumerate(L):
        y=1540+i*150;p.text(260,y,a,'CourierPrime-Bold',58,p.on(SKY,TONER),'ls',420);p.text(700,y,b,'BarlowCondensed-Medium',84,INK,'ls',1500)
        p.lines([(260,y+30,2220,y+30)],(214,200,180),2)
    p.text(1240,2560,'NO CREDIT. NO RUNNING IN THE STORE','Oswald',74,p.on(RUST,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'If the floor shakes, stand on the counter.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):rock(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(236,214,184),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'PERFECTION RESIDENT','Oswald',34,p.on(RUST,TONER),'ls',700,wt=600);p.text(CW-70,110,'POP. '+str(14+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'FEET: OFF THE GROUND','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your town job','BarlowCondensed-Bold',50,p.on(DUST,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Town secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(RUST,TONER),'ls',1060)
SAFE=['A chair','The couch','A footstool','The coffee table rung','Your own lap','A cushion','A bag','The chair legs','A shoe box','A big book']
def card(p,n):
    c1=(RUST,SKY)[n];c2=(SKY,RUST)[n]
    p.text(90,240,'Feet up!','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'WHEN THE GROUND RUMBLES, GET OFF IT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Pick a rumbler. At any moment during dinner, they quietly start drumming on the table. As soon as you notice, lift both feet off the floor and keep them up. The last person to lift their feet loses a point. The rumbler changes after every round, and everyone starts on ten points.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SAFE PLACES FOR YOUR FEET','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(SAFE):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS LEFT','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'ROCKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(170,156,140),2)
        for q in range(5):rock(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points left does the dishes, feet on the floor.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['val','earl','rhonda','town','worm','run'];ICR=[(0,0,.6,1),(.6,0,1,1),(.62,0,1,.8),(.5,0,1,.8),(.2,0,.9,1),(0,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(238,228,210),3840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'TOWN NOTICE','Oswald',84,DUST,'ms',960,wt=600)
    p.text(80,320,'NOTICE '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'PERFECTION','CourierPrime-Bold',40,RUST,'rs',400)
    p.text(80,450,'RESIDENT','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'MEETING','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in town: '+CAST[k]['n'],'BarlowCondensed-Medium',42,SKY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Tremors, with dinner. Walk softly.','BarlowCondensed-Medium',40,RUST,'ms',940)
    return p
TABLE=(58,42,28);ORDER="spiced nuts|jerky|sirloin and sausages|franks and beans|dirt cups|bourbon iced tea"
META={'host':'the owner of the general store in Perfection','door':('Door sign: the city of Perfection, Nevada','A town sign for Perfection, Nevada, with a still of the dusty road into town from the film. Keep off the dirt.'),'show':("The Chang's Market menu board","A small town general store menu board with the night's dishes"),'place':('Resident place cards','Six town resident cards with a photo, and a town job on the back'),'game':('Feet up!','Lift your feet off the floor when someone starts the rumble, last one loses a point, then rocks for the food'),'whole':'The Tremors kit laid out flat: a Perfection town door sign, the Chang\'s Market menu board, resident place cards, a feet up game card and a town notice invite','inside':['A town sign for the door',"The Chang's Market menu board",'A resident card and a town job for each guest','A feet up card for the table',"A town notice for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
