"""Inception (2010). A thief who steals secrets from people's dreams is hired to do the opposite and plant an idea, several dreams deep.
Showpiece: the dream levels menu. Door: the folding city sign. Place: team dossiers with a job on the back. Game: keep it spinning, name things while a coin spins on the table. Invite: a flight booking for a long sleep."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Inception (2010)";KEY='inception-2010';PRE='in'
STILLS={
 'cobb':(10,),
 'arthur':(33,),
 'ariadne':(28,),
 'fischer':(21,),
 'eames':(45,),
 'mal':(43,),
 'city':(3,),
 'paris':(35,)
}
CREDIT="Inception (2010), Warner Bros. Still via TMDB.";SHORT='Inception (2010). Still via TMDB.'
INK=(24,28,34);STEEL=(70,110,150);AMBER=(214,150,60);CREAM=(242,240,234);DARK=(20,26,34)
S=lambda i:f'in-{i}'
CAST=[dict(n='Cobb',st='cobb',crop=(0.3,0.0,0.7,0.62),g=1.05,job='You lead the team. Make sure everyone knows the plan for the night, then change it.'),
 dict(n='Arthur',st='arthur',crop=(0.06,0.0,0.42,0.62),g=1.05,job='You do all the research. Know where every dish came from and tell people.'),
 dict(n='Ariadne',st='ariadne',crop=(0.5,0.0,0.92,1.0),g=1.05,job='You design the world. Rearrange the table decorations once during dinner.'),
 dict(n='Fischer',st='fischer',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You do not trust anyone. Ask the cook what is really in the sauce.'),
 dict(n='Eames',st='eames',crop=(0.25,0.0,0.85,1.0),g=1.05,job='You are a master of disguise. Do an impression of someone at the table.'),
 dict(n='Mal',st='mal',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You keep showing up when least expected. Appear behind someone and ask if they are enjoying dinner.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(230,234,238)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[24,28,34]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def top(p,x,y,s=1.):
    """a little spinning top, for scores"""
    p.draw(lambda d:d.polygon([(x-20*s,y-4*s),(x+20*s,y-4*s),(x,y+24*s)],outline=255,width=3),INK,1.)
    p.lines([(x,y-4*s,x,y-24*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (222,228,236),6801,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(AMBER,TONER),10,10)
    p.text(1240,440,'LEVEL ONE: DINNER','Oswald',210,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,680,'THE STREETS MAY FOLD. DO NOT PANIC','Oswald',90,p.on(AMBER,TONER),'ms',2000,wt=600)
    p.text(1240,880,'PLEASE KEEP YOUR TOTEM ON YOU','Oswald',80,p.on((150,190,220),TONER),'ms',2000,wt=600)
    p.photo(S('city'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(STEEL,TONER),6,6)
    p.text(1240,2600,'DREAM DINNER','Oswald',120,p.on(STEEL,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Dream deeper. Eat deeper.','Three courses, three levels.','Inception tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,238,232),6803,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE DREAM LEVELS','Oswald',200,p.on(AMBER,TONER),'ms',2200,wt=600)
    p.text(1240,560,'EACH COURSE GOES ONE LEVEL DEEPER','Oswald',80,p.on(STEEL,TONER),'ms',2200,wt=600)
    p.photo(S('paris'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('LEVEL ONE','Ham and chocolate croissants'),('LEVEL ONE','Meatballs'),('LEVEL ONE','Street samosas, chutney'),('LEVEL TWO','Teriyaki salmon bento'),('LEVEL THREE','Red wine beef stew'),('LIMBO','Layer cake'),('THE KICK','Espresso martini')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(STEEL,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(214,214,210),2)
    p.text(1240,2560,'TIME RUNS SLOWER WITH EVERY COURSE','Oswald',74,p.on(AMBER,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'If dessert feels like an hour, it might be.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):top(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(218,226,236),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'TEAM DOSSIER','Oswald',34,p.on(AMBER,TONER),'ls',700,wt=600);p.text(CW-70,110,'LEVEL '+str(1+k%3),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'STATUS: AWAKE, PROBABLY','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your part of the job','BarlowCondensed-Bold',50,p.on(AMBER,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Dream secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(STEEL,TONER),'ls',1060)
CATS=['Things in a hotel','Cities','Things that spin','Breakfast foods','Things with keys','Desserts','Things in a suitcase','Types of weather','Board games','Sports']
def card(p,n):
    c1=(STEEL,AMBER)[n];c2=(AMBER,STEEL)[n]
    p.text(90,240,'Keep it spinning','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TALK FAST BEFORE IT FALLS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. The person on your left picks a category from the list. Spin a coin on its edge on the table. Name as many things in the category as you can before the coin stops and falls flat. Each thing named scores a point. If the coin rolls off the table, spin again.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'CATEGORIES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CATS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',700)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'TOPS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,150,150),2)
        for q in range(5):top(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes. Or dreams they did.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['cobb','arthur','ariadne','fischer','eames','mal'];ICR=[(.22,0,.78,.45),(.02,0,.5,.42),(.45,0,.95,1),(.2,0,.8,1),(.2,0,.9,1),(.15,0,.8,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(240,238,232),6840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'BOARDING PASS','Oswald',88,AMBER,'ms',960,wt=600)
    p.text(80,320,'SEAT '+str(1+k)+'A','CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'LONG HAUL','CourierPrime-Bold',40,STEEL,'rs',400)
    p.text(80,450,'PASSENGER','CourierPrime-Bold',38,INK,'ls',340);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the flight: '+CAST[k]['n'],'BarlowCondensed-Medium',42,STEEL,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Inception, with dinner. Bring a pillow.','BarlowCondensed-Medium',40,AMBER,'ms',940)
    return p
TABLE=(24,30,40);ORDER="croissants|meatballs|samosas|salmon bento|beef stew|layer cake|espresso martini"
META={'host':'the architect who designs the dream','door':('Door sign: level one, dinner','A dream level sign with a still of the city folding over itself from the film. Please keep your totem on you.'),'show':('The dream levels menu','A menu that goes one dream level deeper with every course'),'place':('Team dossier place cards','Six team dossiers with a photo, and a part of the job on the back'),'game':('Keep it spinning','Name things in a category while a coin spins on the table, then tops for the food'),'whole':'The Inception kit laid out flat: a level one door sign, the dream levels menu, team dossier place cards, a keep it spinning game card and a boarding pass invite','inside':['A level one sign for the door','The dream levels menu','A team dossier and a job for each guest','A keep it spinning card for the table',"A boarding pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
