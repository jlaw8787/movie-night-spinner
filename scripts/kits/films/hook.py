"""Hook (1991). A grown-up Peter Pan returns to Neverland to rescue his children from Captain Hook.
Showpiece: the Neverland feast menu. Door: the island welcome. Place: treasure map place cards with a pirate or Lost Boy job on the back. Game: imaginary feast, describe a pretend dish and the table guesses it. Invite: a message in a bottle."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Hook (1991)";KEY='hook-1991';PRE='hok'
STILLS={
 'peter':(20,),
 'hook':(11,),
 'tink':(2,),
 'smee':(12,),
 'rufio':(6,),
 'wendy':(22,),
 'island':(23,),
 'crew':(24,)
}
CREDIT="Hook (1991), TriStar Pictures. Still via TMDB.";SHORT='Hook (1991). Still via TMDB.'
INK=(30,28,30);GOLD=(222,170,40);RED=(176,34,40);GREEN=(40,104,64);CREAM=(248,240,220);DARK=(24,36,40)
S=lambda i:f'hok-{i}'
CAST=[dict(n='Peter',st='peter',crop=(0.3,0.0,0.7,0.75),g=1.05,job='You forgot how to play. Spend dinner remembering. Start one silly game before dessert.'),
 dict(n='Captain Hook',st='hook',crop=(0.45,0.0,0.98,1.0),g=1.05,job='You are the grandest person at the table. Demand to be served first, very politely.'),
 dict(n='Tinkerbell',st='tink',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You keep everyone believing. Clap loudly whenever someone looks bored.'),
 dict(n='Smee',st='smee',crop=(0.15,0.0,0.65,1.0),g=1.05,job='You look after the captain. Top up drinks before anyone asks.'),
 dict(n='Rufio',st='rufio',crop=(0.0,0.0,0.45,1.0),g=1.05,job='You lead the Lost Boys. Challenge someone to a staring contest over the food.'),
 dict(n='Granny Wendy',st='wendy',crop=(0.15,0.0,0.75,1.0),g=1.05,job='You tell the stories. Tuck everyone in with a short bedtime tale after dinner.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,230,206)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[30,28,30]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def star(p,x,y,s=1.):
    """a small star, for scores"""
    pts=[]
    import math
    for i in range(10):
        r=(22 if i%2==0 else 9)*s;a=-math.pi/2+i*math.pi/5;pts.append((x+r*math.cos(a),y+r*math.sin(a)))
    p.draw(lambda d:d.polygon(pts,outline=255,width=3),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (236,226,196),6501,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(250,244,226),10);p.box(120,160,2360,1040,p.on(GOLD,TONER),10,10)
    p.text(1240,440,'WELCOME TO NEVERLAND','Oswald',190,p.on(GREEN,TONER),'ms',2000,wt=600)
    p.text(1240,680,'PAST THE LAGOON, THEN THE DINING ROOM','Oswald',74,p.on(RED,TONER),'ms',2100,wt=600)
    p.text(1240,880,'PIRATES WIPE THEIR BOOTS','Oswald',80,INK,'ms',2000,wt=600)
    p.photo(S('island'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'A NEVERLAND FEAST','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Grown-ups are welcome.','Leave your work at the door.','Hook tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (248,240,220),6503,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,(28,58,64),0)
    p.text(1240,300,'THE NEVERLAND FEAST','Oswald',190,p.on(GOLD,TONER),'ms',2200,wt=600)
    p.text(1240,560,'FOR LOST BOYS, PIRATES AND GROWN-UPS','Oswald',80,p.on(GREEN,TONER),'ms',2200,wt=600)
    p.photo(S('crew'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('TO START','Neverland rainbow fruit'),('TO START','Rainbow dips'),('TO START','Sprinkle toast'),('THE FEAST','Roast chicken, potatoes and corn'),('THE GALLEY','Jolly Roger beef stew'),('DESSERT','Crocodile cake'),('TO DRINK','Pixie dust lemonade')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(RED,TONER),'ls',460);p.text(780,y,b,'BarlowCondensed-Medium',84,INK,'ls',1420)
        p.lines([(260,y+30,2220,y+30)],(224,214,190),2)
    p.text(1240,2560,'THE TABLE LOOKS EMPTY. LOOK AGAIN','Oswald',74,p.on(GREEN,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Use your imagination for the first bite. The real food is right behind it.',font='GochiHand',size=76,col=BIRO,seed=5,a='m',w=2100)
    for i in range(6):star(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(232,214,170),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'TREASURE MAP','Oswald',34,p.on(RED,TONER),'ls',700,wt=600);p.text(CW-70,110,'X '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'MARKS THE SPOT FOR','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,(28,58,64),0)
    p.text(60,86,'Your part tonight','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'A secret, for now. Tell nobody.','BarlowCondensed-Medium',34,p.on(GREEN,TONER),'ls',1060)
def card(p,n):
    c1=(RED,GREEN)[n];c2=(GREEN,RED)[n]
    p.text(90,240,'Imaginary feast','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'EAT IT, DESCRIBE IT, GUESS IT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Think of a food in secret. Pretend to eat it from an empty plate, then describe how it tastes, smells and feels without ever saying its name. The first person to guess it scores, and so do you. Nobody gets it in a minute and nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'POINTS','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Player '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,150,130),2)
    p.text(90,1450,'BEST PRETEND BITE','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'STARS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,150,130),2)
        for q in range(5):star(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score walks the plank to the sink.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['peter','hook','tink','smee','rufio','wendy'];ICR=[(.3,0,.7,.8),(.4,0,1,1),(.15,0,.8,1),(.1,0,.7,1),(0,0,.5,1),(.1,0,.8,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(240,232,210),6540+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,(28,58,64),0)
    p.text(540,130,'MESSAGE IN A BOTTLE','Oswald',80,GOLD,'ms',960,wt=600)
    p.text(80,320,'BOTTLE '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'NEVERLAND','CourierPrime-Bold',40,RED,'rs',500)
    p.text(80,450,'TO','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the feast: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GREEN,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Hook, with dinner. Bring your imagination.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(28,40,40);ORDER="rainbow fruit|rainbow dips|sprinkle toast|roast chicken|beef stew|crocodile cake|pixie lemonade"
META={'host':'the captain of a pirate ship moored off Neverland','door':('Door sign: welcome to Neverland','An island welcome sign with a still of Neverland from the film. Pirates wipe their boots.'),'show':('The Neverland feast menu','A feast menu for Lost Boys, pirates and grown-ups, with a still of Hook and Smee'),'place':('Treasure map place cards','Six treasure map cards with a photo, and a pirate or Lost Boy part on the back'),'game':('Imaginary feast','Pretend to eat a secret food from an empty plate and describe it until someone guesses, then rate the real food in stars'),'whole':'The Hook kit laid out flat: a Neverland door sign, the Neverland feast menu, treasure map place cards, an imaginary feast game card and a message in a bottle invite','inside':['A Neverland welcome sign for the door','The Neverland feast menu','A treasure map and a part for each guest','An imaginary feast card for the table',"A message in a bottle for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
