"""Taxi Driver (1976). A lonely night shift cab driver drifts through 1970s New York, from the cab office to the all night coffee shops.
Showpiece: the all night coffee shop menu for cabbies. Door: the cab garage sign for night drivers. Place: a hack licence. Game: where to, the driver asks yes or no questions to find the passenger's destination before the meter runs out. Invite: a fare receipt."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Taxi Driver (1976)";KEY='taxi-driver-1976';PRE='tx'
STILLS={
 'travis':(29,),
 'coffee':(61,),
 'office':(54,),
 'cab':(91,),
 'night':(22,)
}
CREDIT="Taxi Driver (1976), Columbia Pictures. Still via TMDB.";SHORT='Taxi Driver (1976). Still via TMDB.'
INK=(22,20,18);YEL=(246,196,32);CHECK=(28,26,24);RED=(196,40,36);CREAM=(248,242,226);GREEN=(40,90,70);NEON=(236,70,110)
S=lambda i:f'tx-{i}'
CAST=[dict(n='Travis',st='travis',crop=(0.4,0.0,0.85,0.95),g=1.05,job='You work the night shift and you notice everything. Tell the table one small thing you spotted on the way here tonight.'),
 dict(n='Betsy',st='coffee',crop=(0.55,0.0,1.0,1.0),g=1.05,job='You work on a campaign and you love a plan. Before dessert, get the whole table to agree on which film to watch next time.'),
 dict(n='The Cab Office',st='office',crop=(0.1,0.0,0.8,1.0),g=1.05,job='You hand out the shifts. Give each person one job at the table tonight, like water, bread or clearing, and keep a fair roster.'),
 dict(n='The Yellow Cab',st='cab',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You take people where they need to go. Every time someone asks for a dish, carry it to them yourself, door to door.'),
 dict(n='The Night Shift',st='night',crop=(0.2,0.0,0.85,1.0),g=1.1,job='You never sleep. Be the last one eating, the last one talking and the last one to leave the table.'),
 dict(n='The Coffee Shop',st='coffee',crop=(0.2,0.2,0.85,1.0),g=1.05,job='You are always open. Keep everyone\'s cup or glass topped up all night, and never let one sit empty.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,238,220)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,20,18]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def cup(p,x,y,s=1.):
    """a diner coffee cup, for scores"""
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-24*s,y-20*s,x+18*s,y+20*s),6,fill=255),CREAM,1.)
    p.draw(lambda d:d.rounded_rectangle((x-24*s,y-20*s,x+18*s,y+20*s),6,outline=255,width=3),INK)
    p.draw(lambda d:d.ellipse((x+12*s,y-10*s,x+32*s,y+10*s),outline=255,width=3),INK)
    p.lines([(x-34*s,y+24*s,x+28*s,y+24*s)],INK,3)
def checks(p,y,h=40):
    for i in range(0,2480,h):
        for r in(0,1):
            if (i//h+r)%2:p.block(i,y+r*h,i+h,y+r*h+h,CHECK,0)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,222,214),1801,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,YEL,10);p.box(120,160,2360,1040,p.on(INK,TONER),8,10)
    if not p.low:
        for i in range(124,2356,48):
            for r in(0,1):
                if (i//48+r)%2:p.block(i,880+r*48,i+48,928+r*48,CHECK,0)
    p.text(1240,440,'TAXI GARAGE','Oswald',230,INK,'ms',2100,wt=600)
    p.text(1240,700,'NIGHT SHIFT DRIVERS REPORT HERE','Oswald',100,INK,'ms',2100,wt=600)
    p.photo(S('office'),(.0,.0,1,1),1700,956,1240,1730,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'ON DUTY FOR DINNER','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Any part of town, any time.','Meter starts when the food lands.','Taxi Driver tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,242,232),1803,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,380,GREEN,0)
    p.text(1240,250,'ALL NIGHT COFFEE SHOP','Oswald',150,p.on(CREAM,TONER),'ms',2200,wt=600)
    p.text(1240,500,'CABBIES WELCOME. OPEN UNTIL THE SUN COMES UP','Oswald',80,INK,'ms',2200,wt=600)
    p.photo(S('coffee'),(.0,0,1,1),1100,620,1240,980,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Cafeteria fries','.75'),('Saltines, cheddar and pickles','.60'),('3am open roast beef sandwich','1.95'),('Diner breakfast with jam toast','1.50'),('Peach brandy bread pudding','.85'),('Peach brandy coffee','.45')]
    for i,(a,b) in enumerate(L):
        y=1480+i*150;p.text(220,y,a,'BarlowCondensed-Medium',80,INK,'ls',1600);p.text(2260,y,b,'Oswald',80,p.on(RED,TONER),'rs',300,wt=600)
        p.lines([(220,y+30,2260,y+30)],(200,196,186),2)
    p.text(1240,2470,'COFFEE REFILLS FREE FOR DRIVERS','Oswald',80,p.on(GREEN,TONER),'ms',2000,wt=600)
    p.hand(1240,2700,'Sit at the counter. Stay as long as you like.',font='GochiHand',size=90,col=BIRO,seed=5,a='m',w=2000)
    if not p.low:checks(p,3260)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,YEL,0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'HACK LICENCE','Oswald',34,INK,'ls',600,wt=600);p.text(CW-70,110,'NO. '+str(1976+k*41),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'VALID FOR THE NIGHT SHIFT ONLY','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,INK,0)
    p.text(60,86,'Notes from the dispatcher','BarlowCondensed-Bold',50,p.on(YEL,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep this in the glovebox. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
IDEA=['The airport','A beach','A football stadium','A hospital','The zoo','A bakery','A cinema','A wedding','The post office','A mountain','A train station','Your favourite restaurant']
def card(p,n):
    c1=(RED,GREEN)[n];c2=(GREEN,RED)[n]
    p.text(90,240,'Where to?','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TAKE TURNS. ONE DRIVER, ONE PASSENGER','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The passenger secretly picks a place, from the list or anywhere they like. The driver asks yes or no questions to work out where they are going. Tick a box on the meter for each question. Get there in ten or fewer and the driver keeps the fare: a point for each box left. Swap seats and go again.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(IDEA):
        x=110+(i%2)*740;y=880+(i//2)*95
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'THE METER','Oswald',38,c1,'ls',600,wt=600)
    for r in range(2):
        for i in range(10):p.box(90+i*145,1490+r*95,200+i*145,1565+r*95,INK,3,6)
    p.text(90,1790,'COFFEE CUPS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):cup(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points pays the fare: clearing the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['travis','coffee','office','cab','night','coffee'];ICR=[(.3,0,.9,1),(.5,0,1,1),(0,0,.8,1),(.1,0,.9,1),(.1,0,.9,1),(0,0,1,1)];IG=[1.05,1.05,1.05,1.05,1.1,1.05]
def invite(k):
    p=Page(IW,IH,(246,242,230),1840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,YEL,0)
    p.text(540,130,'FARE RECEIPT','Oswald',80,INK,'ms',960,wt=600)
    p.text(80,320,'CAB NO. '+str(1976+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'NIGHT SHIFT','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'PASSENGER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'DROP OFF','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also riding tonight: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GREEN,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Taxi Driver, with dinner. The meter is running.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(30,28,26);ORDER="fries|saltines|roast beef|breakfast|bread pudding|coffee"
META={'host':'the dispatcher who hands out the shifts','door':('Door sign: the taxi garage','The taxi garage sign for night shift drivers, with the cab office from the film. Taxi Driver tonight.'),'show':('The all night coffee shop menu','An all night coffee shop menu for cabbies with the night\'s six dishes at 1970s prices and free coffee refills for drivers'),'place':('Hack licence place cards','Six hack licences with the photo and a licence number, and notes from the dispatcher on the back'),'game':('Where to?','The driver asks yes or no questions to find the passenger\'s secret destination before the ten box meter runs out, then coffee cups for the food'),'whole':'The Taxi Driver kit laid out flat: a taxi garage door sign, the all night coffee shop menu, hack licence place cards, a where to game card and a fare receipt invite','inside':['A taxi garage sign for the door','The all night coffee shop menu','A hack licence and a secret job for each guest','A where to card for the table','A fare receipt for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
