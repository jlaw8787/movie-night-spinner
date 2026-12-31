"""City Slickers (1991). Three city friends in a midlife slump sign up for a cattle drive holiday and find more than they bargained for on the trail.
Showpiece: the chuckwagon menu board. Door: the ranch gate, trail drive check in. Place: trail hand tags with a ranch job on the back. Game: best day, worst day, guess whose story it is. Invite: a cattle drive booking slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="City Slickers (1991)";KEY='city-slickers-1991';PRE='sl'
STILLS={
 'mitch':(10,),
 'curly':(9,),
 'friends':(1,),
 'ride':(2,),
 'camp':(7,),
 'wagon':(6,)
}
CREDIT="City Slickers (1991), Castle Rock Entertainment. Still via TMDB.";SHORT='City Slickers (1991). Still via TMDB.'
INK=(36,26,18);BLUE=(40,78,128);RUST=(176,78,38);SAND=(232,196,140);CREAM=(246,238,222);DARK=(44,30,20)
S=lambda i:f'sl-{i}'
CAST=[dict(n='Mitch',st='mitch',crop=(0.35,0.0,0.75,1.0),g=1.05,job='You are not sure what you want from life yet. Ask the table what their best day ever was.'),
 dict(n='Curly',st='curly',crop=(0.0,0.0,0.48,1.0),g=1.05,job='You are the tough old trail boss. Say very little, then say something wise about the food.'),
 dict(n='Phil',st='friends',crop=(0.0,0.0,0.4,1.0),g=1.05,job='You have had a rough year. Let everyone else go first at the food, then take the biggest bit.'),
 dict(n='Ed',st='friends',crop=(0.68,0.0,1.0,1.0),g=1.05,job='You love a challenge. Dare someone to try the hottest dish on the table.'),
 dict(n='The Drive',st='ride',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You keep everyone moving. Round up the plates between courses.'),
 dict(n='The Camp',st='camp',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You love a campfire story. Tell the table about a holiday that went wrong.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,230,212)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[36,26,18]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def shoe(p,x,y,s=1.):
    """a little horseshoe, for scores"""
    p.draw(lambda d:d.arc((x-20*s,y-24*s,x+20*s,y+22*s),150,390,fill=255,width=int(7*s)),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (232,216,190),5801,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(RUST,TONER),10,10)
    p.text(1240,440,'TRAIL DRIVE CHECK IN','Oswald',190,p.on(SAND,TONER),'ms',2000,wt=600)
    p.text(1240,680,'TWO WEEKS ON THE TRAIL. ONE NIGHT AT THE TABLE','Oswald',80,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,880,'CITY SHOES AT THE DOOR','Oswald',80,p.on(RUST,TONER),'ms',2000,wt=600)
    p.photo(S('ride'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(BLUE,TONER),6,6)
    p.text(1240,2600,'COWBOY DINNER','Oswald',120,p.on(BLUE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Sore backside, big appetite.','Find the chuckwagon.','City Slickers tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,236,220),5803,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE CHUCKWAGON','Oswald',200,p.on(SAND,TONER),'ms',2200,wt=600)
    p.text(1240,560,'COOKED OVER THE FIRE, EATEN ON A HAY BALE','Oswald',74,p.on(RUST,TONER),'ms',2200,wt=600)
    p.photo(S('camp'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('SADDLE UP','Brisket rolls with slaw'),('SADDLE UP','Pan cornbread, honey butter'),('SADDLE UP','New York bagel bites'),('ON THE TRAIL','Chuckwagon chilli'),('ON THE TRAIL','Rib eye with ranch beans'),('CAMPFIRE',"S'mores"),('CAMPFIRE','Coffee with cinnamon cream')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(RUST,TONER),'ls',460);p.text(780,y,b,'BarlowCondensed-Medium',84,INK,'ls',1420)
        p.lines([(260,y+30,2220,y+30)],(222,210,190),2)
    p.text(1240,2560,'SECONDS FOR WHOEVER BRINGS IN THE HERD','Oswald',72,p.on(BLUE,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Beans served with a side of beans.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):shoe(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(226,214,196),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'TRAIL HAND','Oswald',34,p.on(RUST,TONER),'ls',700,wt=600);p.text(CW-70,110,'TAG '+str(11+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'HORSE: WHATEVER IS LEFT','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your ranch job','BarlowCondensed-Bold',50,p.on(SAND,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Trail secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(RUST,TONER),'ls',1060)
def card(p,n):
    c1=(RUST,BLUE)[n];c2=(BLUE,RUST)[n]
    p.text(90,240,'Best day, worst day','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'GUESS WHOSE STORY IT IS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone writes their best day ever and their worst day ever on two scraps of paper, no names. Drop them all in a hat. The trail boss pulls one out and reads it aloud. Everyone guesses whose day it was. One point for each right guess. Owner gets a point for each person they fooled.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SCORES','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Trail hand '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(150,140,126),2)
    p.text(90,1450,'BEST STORY OF THE NIGHT','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'HORSESHOES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,148,130),2)
        for q in range(5):shoe(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score washes the camp pots.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['mitch','curly','friends','friends','ride','camp'];ICR=[(.3,0,.8,1),(0,0,.5,1),(0,0,.42,1),(.65,0,1,1),(0,0,1,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(244,236,220),5840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'CATTLE DRIVE','Oswald',90,SAND,'ms',960,wt=600)
    p.text(80,320,'BOOKING '+str(11+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'CONFIRMED','CourierPrime-Bold',40,RUST,'rs',400)
    p.text(80,450,'RIDER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the drive: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'City Slickers, with dinner. No experience needed.','BarlowCondensed-Medium',40,RUST,'ms',940)
    return p
TABLE=(50,34,22);ORDER="brisket rolls|cornbread|bagel bites|chilli|rib eye|s'mores|coffee"
META={'host':'the cook on a two week cattle drive holiday','door':('Door sign: trail drive check in','A trail drive check in sign with a still of the friends on horseback from the film. City shoes at the door.'),'show':('The chuckwagon menu','A campfire chuckwagon menu with the night\'s dishes on the trail'),'place':('Trail hand place cards','Six trail hand tags with a photo, and a ranch job on the back'),'game':('Best day, worst day','Write your best and worst day on scraps, then guess whose story is whose, then horseshoes for the food'),'whole':'The City Slickers kit laid out flat: a trail drive door sign, the chuckwagon menu, trail hand place cards, a best day worst day game card and a cattle drive invite','inside':['A trail drive sign for the door','The chuckwagon menu','A trail hand tag and a ranch job for each guest','A best day, worst day card for the table',"A cattle drive booking for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
