"""Leon: The Professional (1994). A quiet man in a long coat who lives on milk and looks after one houseplant, and orders his meals at Tony's place.
Showpiece: Tony's restaurant menu. Door: Tony's back room, open late. Place: plant care tags. Game: sharp eyes, spot what moved. Invite: a plant delivery card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Léon: The Professional (1994)";KEY='l-on-the-professional-1994';PRE='ln'
STILLS={
 'leon':(42,),
 'street':(17,),
 'plant':(36,),
 'milk':(41,),
 'kitchen':(34,),
 'stans':(64,)
}
CREDIT="Leon: The Professional (1994), Gaumont. Still via TMDB.";SHORT='Leon: The Professional (1994). Still via TMDB.'
INK=(24,22,20);LEAF=(52,104,62);RED=(170,34,38);CREAM=(246,240,226);MILK=(252,250,244);POT=(186,98,58);GREY=(120,116,108)
S=lambda i:f'ln-{i}'
CAST=[dict(n='Leon',st='leon',crop=(0.35,0.0,0.9,1.0),g=1.05,job='You are the quiet one. Say as little as you can all night, and still make everyone laugh at least once.'),
 dict(n='Stansfield',st='stans',crop=(0.3,0.1,0.75,1.0),g=1.05,job='You love a big entrance. Every time you come back to the table, announce yourself with a flourish.'),
 dict(n='The Plant',st='plant',crop=(0.0,0.0,0.33,0.75),g=1.05,job='You need water and sunlight. Keep the water jug full and make sure every glass at the table gets topped up.'),
 dict(n='The Milk',st='milk',crop=(0.15,0.0,0.85,1.0),g=1.0,job='You are the only drink that matters. Order something plain tonight and defend it proudly to the whole table.'),
 dict(n='The Kitchen',st='kitchen',crop=(0.1,0.0,0.75,1.0),g=1.05,job='You keep things clean and tidy. Clear one plate for someone else before dessert, without being asked.'),
 dict(n='The City',st='street',crop=(0.55,0.15,1.0,1.0),g=1.1,job='You are busy and never stop. Start a new topic of conversation whenever the table goes quiet.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,238,222)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[24,22,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def glass(p,x,y,s=1.):
    """a glass of milk, for scores"""
    if not p.low:p.draw(lambda d:d.polygon([(x-20*s,y-24*s),(x+20*s,y-24*s),(x+15*s,y+24*s),(x-15*s,y+24*s)],fill=255),MILK,1.)
    p.draw(lambda d:d.polygon([(x-20*s,y-24*s),(x+20*s,y-24*s),(x+15*s,y+24*s),(x-15*s,y+24*s)],outline=255,width=3),INK)
    p.lines([(x-18*s,y-10*s,x+18*s,y-10*s)],INK,2)
def leaf(p,x,y,s=1.,rot=0):
    import math
    pts=[];a=math.radians(rot)
    for t in range(0,21):
        u=t/20;w=math.sin(u*math.pi)*28*s;pts.append((u*120*s,w))
    for t in range(20,-1,-1):
        u=t/20;w=math.sin(u*math.pi)*28*s;pts.append((u*120*s,-w))
    P=[(x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)) for px,py in pts]
    p.draw(lambda d:d.polygon(P,fill=255),p.on(LEAF,TONER),1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,224,212),2001,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,INK,10)
    p.text(1240,460,"TONY'S",'PlayfairSC-Black',260,p.on(CREAM,TONER),'ms',2000)
    p.text(1240,700,'RESTAURANT, LITTLE ITALY','Oswald',110,p.on(RED,TONER),'ms',2000,wt=600)
    p.text(1240,900,'BACK ROOM OPEN LATE','Oswald',90,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.photo(S('street'),(.05,.0,.95,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(LEAF,TONER),6,6)
    p.text(1240,2600,'TABLE FOR TONIGHT','Oswald',120,p.on(LEAF,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Knock quietly and come in.','Milk is on the house.','Leon tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,240,228),2003,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:
        for i in range(0,2480,80):
            for r in range(3):
                if (i//80+r)%2:p.block(i,r*80,i+80,r*80+80,RED,0)
    p.block(360,300,2120,560,CREAM,6);p.box(360,300,2120,560,INK,4,6)
    p.text(1240,480,"TONY'S MENU",'PlayfairSC-Black',140,p.on(RED,TONER),'ms',1700)
    p.photo(S('kitchen'),(.0,0,1,1),1100,620,1240,1000,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Antipasti','Jambon beurre baguette bites'),('Antipasti','Olives and cornichons'),('Antipasti','Bocconcini with basil oil'),('Secondi','Croque monsieur'),('Secondi',"Tony's spaghetti"),('Dolci','Potted plant dirt cups'),('Bevande','Malted vanilla milkshake')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(220,y,a.upper(),'Oswald',56,p.on(LEAF,TONER),'ls',420,wt=600);p.text(700,y,b,'BarlowCondensed-Medium',80,INK,'ls',1560)
        p.lines([(220,y+30,2260,y+30)],(200,194,180),2)
    p.text(1240,2560,'A GLASS OF MILK WITH EVERY ORDER','Oswald',80,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2780,'Pay at the back. Tony keeps the books.',font='GochiHand',size=90,col=BIRO,seed=5,a='m',w=2000)
    for i in range(7):leaf(p,300+i*320,3280,1.2,(-30,20,-15,25,-25,15,-20)[i])
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,226,204),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'PLANT CARE TAG','Oswald',34,p.on(LEAF,TONER),'ls',600,wt=600);p.text(CW-70,110,'POT NO. '+str(k+1),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'WATER WEEKLY. KEEP BY A WINDOW.','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,LEAF,0)
    p.text(60,86,'Care instructions','BarlowCondensed-Bold',50,p.on(CREAM,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep this to yourself. Quiet is best.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(LEAF,RED)[n];c2=(RED,LEAF)[n]
    p.text(90,240,'Sharp eyes','PlayfairSC-Black',130,c1,'ls',1480)
    p.text(90,360,'TAKE TURNS LEAVING THE ROOM','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person steps out. Everyone else quietly changes one thing at the table: swap two glasses, turn a fork, move the salt, take off a hat. The person comes back and has thirty seconds to spot it. Spot it first try for three points, second try for two, third try for one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,860,'HARD MODE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(('Change two things, not one.','Only ten seconds to look.','Change something on a person, not the table.','No touching, eyes only.')):p.text(110,940+i*85,t,'BarlowCondensed-Medium',44,INK,'ls',1400)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for r in range(2):
        for i in range(6):p.box(90+i*240,1490+r*95,300+i*240,1565+r*95,INK,3,6)
    p.text(90,1790,'GLASSES OF MILK FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):glass(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points waters the plants. Then the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['leon','stans','plant','milk','kitchen','street'];ICR=[(.25,0,.95,1),(.15,0,.85,1),(0,0,.33,.75),(.1,0,.9,1),(0,0,1,1),(.4,0,1,1)];IG=[1.05,1.05,1.05,1.0,1.05,1.1]
def invite(k):
    p=Page(IW,IH,(246,240,228),2040+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,LEAF,0)
    p.text(540,130,'PLANT DELIVERY','Oswald',78,CREAM,'ms',960,wt=600)
    p.text(80,320,'ORDER NO. '+str(1994+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'HANDLE WITH CARE','CourierPrime-Bold',36,RED,'rs',460)
    p.text(80,450,'DELIVER TO','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'NOTE','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also coming tonight: '+CAST[k]['n'],'BarlowCondensed-Medium',42,LEAF,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Leon, with dinner. Bring nothing but an appetite.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(40,36,30);ORDER="baguette bites|olives|bocconcini|croque monsieur|spaghetti|dirt cups|milkshake"
META={'host':'Tony, who keeps the books and the back room','door':("Door sign: Tony's back room","A sign for Tony's restaurant in Little Italy, back room open late, with Leon on a city street. Leon tonight."),'show':("Tony's menu",'An Italian restaurant menu in red check with the night\'s dishes as antipasti, secondi, dolci and a malted milkshake'),'place':('Plant care tag place cards','Six plant care tags with the photo and a pot number, and secret care instructions on the back'),'game':('Sharp eyes','One player steps out, the table changes one thing, and they get thirty seconds to spot it, then glasses of milk for the food'),'whole':'The Leon kit laid out flat: a Tony\'s back room door sign, the red check menu, plant care tag place cards, a sharp eyes game card and a plant delivery invite','inside':["A sign for Tony's back room","Tony's red check menu",'A plant care tag and a secret job for each guest','A sharp eyes card for the table',"A plant delivery card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
