"""WALL-E (2008). A lonely trash compacting robot on an empty Earth falls for a sleek probe robot and follows her into space, changing the fate of humanity.
Showpiece: the earth picnic menu. Door: the junkyard welcome. Place: robot ID tags with a job on the back. Game: beep talk, get a message across with beeps and gestures only. Invite: a cruise ship boarding card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Wall-E (2008)";KEY='wall-e-2008';PRE='wa'
STILLS={
 'walle':(24,),
 'eve':(6,),
 'roach':(12,),
 'plant':(35,),
 'robots':(42,),
 'flight':(43,),
 'city':(46,),
 'shelf':(31,)
}
CREDIT="WALL-E (2008), Pixar Animation Studios. Still via TMDB.";SHORT='WALL-E (2008). Still via TMDB.'
INK=(34,30,26);RUST=(220,156,40);BLUE=(56,138,214);DUST=(196,120,70);CREAM=(248,242,230);DARK=(30,32,46)
S=lambda i:f'wa-{i}'
CAST=[dict(n='WALL-E',st='walle',crop=(0.4,0.0,0.95,1.0),g=1.05,job='You collect little treasures. Keep one small thing from dinner as a souvenir and show it off.'),
 dict(n='EVE',st='eve',crop=(0.15,0.0,0.6,1.0),g=1.05,job='You are on a very important mission. Check that every plate has something green on it.'),
 dict(n='The Cockroach',st='roach',crop=(0.0,0.2,0.4,1.0),g=1.05,job='You survive anything. Finish whatever nobody else wants.'),
 dict(n='The Plant',st='plant',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You are small but very important. Remind everyone to drink some water.'),
 dict(n='The Rogue Robots',st='robots',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You are a bit broken and proud of it. Do everything slightly wrong, on purpose.'),
 dict(n='The Spacewalk',st='flight',crop=(0.2,0.0,0.95,1.0),g=1.05,job='You float about. Swap seats with someone between courses.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,234,222)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[34,30,26]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def cube(p,x,y,s=1.):
    """a little trash cube, for scores"""
    p.draw(lambda d:d.rectangle((x-18*s,y-12*s,x+12*s,y+18*s),outline=255,width=3),INK,1.)
    p.lines([(x-18*s,y-12*s,x-10*s,y-20*s),(x-10*s,y-20*s,x+20*s,y-20*s),(x+20*s,y-20*s,x+12*s,y-12*s),(x+20*s,y-20*s,x+20*s,y+10*s),(x+20*s,y+10*s,x+12*s,y+18*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (238,224,200),7101,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(RUST,TONER),10,10)
    p.text(1240,440,'WELCOME BACK TO EARTH','Oswald',190,p.on(RUST,TONER),'ms',2000,wt=600)
    p.text(1240,680,'PLEASE WIPE YOUR TREADS','Oswald',96,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,880,'ALL ROBOTS AND HUMANS WELCOME','Oswald',80,p.on((120,180,240),TONER),'ms',2000,wt=600)
    p.photo(S('city'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(BLUE,TONER),6,6)
    p.text(1240,2600,'PICNIC NIGHT','Oswald',120,p.on(BLUE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Earth needs a picnic.','Bring a small treasure.','WALL-E tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (248,242,230),7103,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE EARTH PICNIC','Oswald',200,p.on(RUST,TONER),'ms',2200,wt=600)
    p.text(1240,560,'REAL FOOD, GROWN FROM ONE TINY PLANT','Oswald',76,p.on(BLUE,TONER),'ms',2200,wt=600)
    p.photo(S('shelf'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('THE PICNIC','Stuffed pressed loaf'),('THE PICNIC','Pea and mint smash'),('THE PICNIC','Puffed rice cubes'),('THE GARDEN','Pumpkin lentil soup in a mug'),('THE GARDEN','Roast veg and halloumi'),('THE STARS','Golden sponge cakes'),('THE SHIP','Blue raspberry slushie')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(DUST,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(226,216,200),2)
    p.text(1240,2560,'ALL LEFTOVERS WILL BE COMPACTED','Oswald',76,p.on(RUST,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Plants welcome at the table. Please water them.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):cube(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(240,224,196),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'ROBOT ID','Oswald',34,p.on(BLUE,TONER),'ls',700,wt=600);p.text(CW-70,110,'UNIT '+str(700+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'DIRECTIVE: ENJOY DINNER','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your directive','BarlowCondensed-Bold',50,p.on(RUST,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Classified. Tell nobody.','BarlowCondensed-Medium',34,p.on(BLUE,TONER),'ls',1060)
MSGS=['Pass the salt','I love this song','The oven is on fire','Can I have seconds','Where is the remote','I need a hug','Look, a shooting star','My shoe is untied','The cat ate my homework','Time for bed']
def card(p,n):
    c1=(BLUE,RUST)[n];c2=(RUST,BLUE)[n]
    p.text(90,240,'Beep talk','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'NO WORDS. BEEPS AND GESTURES ONLY','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the robot. The person on your left points to a message from the list without saying it. Get it across to the table using only beeps, whistles, whirs and gestures. No words at all. Whoever guesses it first scores a point, and so do you.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'MESSAGES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(MSGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',700)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'CUBES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,150,136),2)
        for q in range(5):cube(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points compacts the rubbish.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['walle','eve','roach','plant','robots','flight'];ICR=[(.35,0,1,1),(.05,0,.65,1),(0,.4,.55,1),(.2,0,.8,1),(.05,0,.95,1),(.15,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(248,242,230),7140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'BOARDING CARD','Oswald',88,RUST,'ms',960,wt=600)
    p.text(80,320,'DECK '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'SPACE CRUISE','CourierPrime-Bold',40,BLUE,'rs',500)
    p.text(80,450,'PASSENGER','CourierPrime-Bold',38,INK,'ls',340);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on board: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'WALL-E, with dinner. Bring a small treasure.','BarlowCondensed-Medium',40,DUST,'ms',940)
    return p
TABLE=(34,36,50);ORDER="pressed loaf|pea smash|rice cubes|pumpkin soup|roast veg|sponge cakes|slushie"
META={'host':'a little robot who has been tidying the planet for years','door':('Door sign: welcome back to Earth','A welcome back to Earth sign with a still of the dusty junk city from the film. Please wipe your treads.'),'show':('The Earth picnic menu','A picnic menu of real food, from the garden to the stars'),'place':('Robot ID place cards','Six robot ID tags with a photo, and a directive on the back'),'game':('Beep talk','Get a message across using only beeps and gestures, then cubes for the food'),'whole':'The WALL-E kit laid out flat: a welcome back to Earth door sign, the picnic menu, robot ID place cards, a beep talk game card and a boarding card invite','inside':['A welcome back to Earth sign for the door','The Earth picnic menu','A robot ID and a directive for each guest','A beep talk card for the table',"A boarding card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
