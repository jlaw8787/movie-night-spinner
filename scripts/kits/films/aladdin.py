"""Aladdin (1992). A street kid in Agrabah finds a magic lamp with a genie inside who grants him three wishes.
Showpiece: the Agrabah market stall menu. Door: the palace gates of Agrabah. Place: wish cards with a secret wish on the back. Game: carpet ride, a memory chain of everything you saw from the magic carpet. Invite: a palace invitation."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Aladdin (1992)";KEY='aladdin-1992';PRE='al'
STILLS={
 'aladdin':(20,),
 'jasmine':(22,),
 'genie':(30,),
 'jafar':(21,),
 'sultan':(36,),
 'carpet':(34,),
 'palace':(6,),
 'market':(18,)
}
CREDIT="Aladdin (1992), Walt Disney Pictures. Still via TMDB.";SHORT='Aladdin (1992). Still via TMDB.'
INK=(30,20,40);GOLD=(226,170,50);PLUM=(110,40,110);TEAL=(30,130,150);CREAM=(248,240,224);DARK=(36,20,56)
S=lambda i:f'al-{i}'
CAST=[dict(n='Aladdin',st='aladdin',crop=(0.15,0.0,0.7,1.0),g=1.05,job='You are quick on your feet. Be the first to offer to fetch anything from the kitchen.'),
 dict(n='Jasmine',st='jasmine',crop=(0.2,0.0,0.62,1.0),g=1.05,job='You make your own choices. Pick which dish everyone tries next.'),
 dict(n='Genie',st='genie',crop=(0.05,0.0,0.65,1.0),g=1.05,job='You are the life of the party. Grant one small wish at the table tonight, like topping up a drink.'),
 dict(n='Jafar',st='jafar',crop=(0.1,0.0,0.55,1.0),g=1.05,job='You love a scheme. Try to swap your plate for a bigger one without anyone noticing.'),
 dict(n='The Sultan',st='sultan',crop=(0.4,0.0,0.82,0.8),g=1.05,job='You love a treat. Declare one dish the royal favourite of the night.'),
 dict(n='The Carpet',st='carpet',crop=(0.1,0.1,0.9,1.0),g=1.05,job='You never speak, only point. Communicate one thing tonight with gestures only.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,230,214)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[30,20,40]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def lamp(p,x,y,s=1.):
    """a little oil lamp, for scores"""
    p.draw(lambda d:d.chord((x-22*s,y-10*s,x+14*s,y+18*s),0,180,outline=255,width=3),INK,1.)
    p.lines([(x-22*s,y+4*s,x+14*s,y+4*s),(x+14*s,y+4*s,x+30*s,y-6*s),(x-22*s,y+4*s,x-30*s,y-4*s),(x-8*s,y+18*s,x-8*s,y+24*s),(x-16*s,y+24*s,x,y+24*s)],INK,3)
    p.draw(lambda d:d.ellipse((x-10*s,y-14*s,x-2*s,y-6*s),outline=255,width=2),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (238,222,210),4501,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(GOLD,TONER),10,10)
    p.text(1240,460,'AGRABAH','Oswald',260,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.text(1240,700,'THE PALACE GATES. ALL ARE WELCOME TONIGHT','Oswald',88,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,900,'NO MONKEY BUSINESS IN THE MARKET','Oswald',80,p.on(TEAL,TONER),'ms',2000,wt=600)
    p.photo(S('palace'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(PLUM,TONER),6,6)
    p.text(1240,2600,'A FEAST FIT FOR A SULTAN','Oswald',120,p.on(PLUM,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Market bread, swiped fresh. Ours is paid for.','Rub the lamp gently on your way in.','Aladdin tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,234,218),4503,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE MARKET','Oswald',200,p.on(GOLD,TONER),'ms',2200,wt=600)
    p.text(1240,560,'STALLS OF AGRABAH. FRESH EVERY MORNING','Oswald',76,p.on(PLUM,TONER),'ms',2200,wt=600)
    p.photo(S('market'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('BREAD STALL',"Za'atar yoghurt flatbread"),('DIP STALL','Hummus and smoky baba'),('FRUIT STALL','Dates'),('PALACE','Chicken, palace style'),('GRILL STALL','Lamb kofta'),('SWEET STALL','Magic carpet baklava'),('DRINKS','Mint lemonade')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',52,p.on(TEAL,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(220,208,192),2)
    p.text(1240,2560,'PLEASE PAY FOR YOUR BREAD','Oswald',74,p.on(PLUM,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Three helpings each. That is the rule.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):lamp(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(236,214,236),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'WISH CARD','Oswald',34,p.on(PLUM,TONER),'ls',700,wt=600);p.text(CW-70,110,'WISH '+str(1+k%3),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'WISHES LEFT: THREE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your wish tonight','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Lamp secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(PLUM,TONER),'ls',1060)
SEEN=['A camel','A palace','A tiger','A monkey','A market stall','A rooftop','A sand dune','A parrot','A gold coin','A shooting star']
def card(p,n):
    c1=(PLUM,TEAL)[n];c2=(TEAL,PLUM)[n]
    p.text(90,240,'Carpet ride','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'REMEMBER EVERYTHING YOU SAW','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The first person says: on my carpet ride I saw a camel. The next person repeats the whole list in order and adds one more thing. Keep going round the table. Forget something or get the order wrong and you are out. Last one flying wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'IDEAS FROM THE SKY','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(SEEN):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'LONGEST LIST','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'LAMPS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(170,156,150),2)
        for q in range(5):lamp(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'First one out does the dishes. No wishes allowed.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['aladdin','jasmine','genie','jafar','sultan','carpet'];ICR=[(.1,0,.75,1),(.15,0,.65,1),(0,0,.7,1),(.05,0,.6,1),(.35,0,.85,.85),(.05,.05,.95,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(244,234,218),4540+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'PALACE INVITATION','Oswald',76,GOLD,'ms',960,wt=600)
    p.text(80,320,'GUEST '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'AGRABAH','CourierPrime-Bold',40,PLUM,'rs',400)
    p.text(80,450,'HONOURED','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'BANQUET','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the palace: '+CAST[k]['n'],'BarlowCondensed-Medium',42,TEAL,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Aladdin, with dinner. Carpet parking out front.','BarlowCondensed-Medium',40,PLUM,'ms',940)
    return p
TABLE=(48,26,66);ORDER="flatbread|hummus and baba|dates|palace chicken|lamb kofta|baklava|mint lemonade"
META={'host':'the Sultan of Agrabah','door':('Door sign: the palace gates of Agrabah','A dark Agrabah palace sign with a still of the palace at dusk from the film. A feast fit for a Sultan.'),'show':('The market stall menu','An Agrabah market menu with the night\'s dishes by stall'),'place':('Wish card place cards','Six wish cards with a photo, and a secret wish on the back'),'game':('Carpet ride','A memory chain of everything you saw from the magic carpet, then lamps for the food'),'whole':'The Aladdin kit laid out flat: a palace gates door sign, the market stall menu, wish card place cards, a carpet ride game card and a palace invitation','inside':['A palace gates sign for the door','The market stall menu','A wish card and a secret wish for each guest','A carpet ride card for the table',"A palace invitation for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
