"""Casino (1995). A careful Las Vegas casino boss, his wild best friend and the woman he marries lose their grip on the Tangiers.
Showpiece: the boss's standing orders for the Tangiers kitchen. Door: the count room door. Place: a comp card. Game: over or under, a dice table with paper chips. Invite: a complimentary dinner ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Casino (1995)";KEY='casino-1995';PRE='cn'
STILLS={
 'ace':(42,),
 'ginger':(28,),
 'nicky':(8,),
 'billy':(6,),
 'strip':(12,),
 'desert':(45,)
}
CREDIT="Casino (1995), Universal Pictures. Still via TMDB.";SHORT='Casino (1995). Still via TMDB.'
INK=(26,20,18);RED=(178,24,36);GOLD=(212,170,70);FELT=(22,92,64);CREAM=(248,240,224);BLACK=(24,22,24);PINK=(230,120,150)
S=lambda i:f'cn-{i}'
CAST=[dict(n='Ace Rothstein',st='ace',crop=(0.12,0.0,0.75,0.85),g=1.05,job='You run a tight ship. Check every dish as it comes out, and if two plates look different, ask very politely why.'),
 dict(n='Ginger',st='ginger',crop=(0.05,0.0,0.5,1.0),g=1.05,job='You light up the room. Tell the table about the best night out you ever had, and make it sound even better than it was.'),
 dict(n='Nicky Santoro',st='nicky',crop=(0.38,0.12,0.85,0.95),g=1.1,job='You have a short fuse but a big heart. Insist on serving everyone else before yourself, and do not take no for an answer.'),
 dict(n='Frankie Marino',st='nicky',crop=(0.2,0.0,0.48,0.75),g=1.1,job='You are the loyal one who sees everything. Back up whoever is telling a story tonight, every single time.'),
 dict(n='Billy Sherbert',st='billy',crop=(0.6,0.05,0.97,1.0),g=1.1,job='You are the floor manager with the jokes. Greet every guest by name as they sit down and tell them they look terrific.'),
 dict(n='The Tangiers',st='strip',crop=(0.42,0.0,0.64,0.6),g=1.1,job='You are the house, and the house always wins. Whenever anyone finishes their plate, offer them a little more, on the house.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(242,234,218)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[26,20,18]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def chip(p,x,y,s=1.,col=RED):
    """a casino chip, for scores"""
    if not p.low:p.draw(lambda d:d.ellipse((x-28*s,y-28*s,x+28*s,y+28*s),fill=255),col,1.)
    p.draw(lambda d:d.ellipse((x-28*s,y-28*s,x+28*s,y+28*s),outline=255,width=3),INK)
    p.draw(lambda d:d.ellipse((x-17*s,y-17*s,x+17*s,y+17*s),outline=255,width=2),INK)
    for a in range(0,360,60):
        import math;r=math.radians(a);p.lines([(x+19*s*math.cos(r),y+19*s*math.sin(r),x+27*s*math.cos(r),y+27*s*math.sin(r))],INK,4)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (214,206,196),1601,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1000,BLACK,10);p.box(120,160,2360,1000,p.on(GOLD,TONER),8,10)
    p.text(1240,460,'COUNT ROOM','Oswald',230,p.on(GOLD,TONER),'ms',2100,wt=600)
    p.text(1240,700,'THE TANGIERS. AUTHORISED STAFF ONLY','Oswald',96,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.text(1240,880,'TONIGHT: DINNER, COUNTED TWICE','Oswald',70,p.on(PINK,TONER),'ms',2100,wt=600)
    p.photo(S('ace'),(.0,.0,1,1),1700,956,1240,1690,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2380,2240,3260,CREAM,6);p.box(240,2380,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2560,'THE HOUSE IS OPEN','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('No real money at this table.','Every plate gets the same.','Casino tonight, with dinner.')):p.text(1240,2760+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,242,232),1603,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,360,BLACK,0)
    p.text(140,230,'THE TANGIERS','Oswald',150,p.on(GOLD,TONER),'ls',1500,wt=600)
    p.text(2340,230,'KITCHEN','Oswald',90,p.on(PINK,TONER),'rs',800,wt=600)
    p.text(140,500,'STANDING ORDERS FROM THE BOSS','Oswald',80,INK,'ls',2200,wt=600)
    p.photo(S('desert'),(.4,0,1,1),900,640,1860,1040,3,1.05,border=22,tapes=((0,-1,-4),))
    L=[('1','Clams casino'),('2','Oysters Rockefeller'),('3','Tangiers rib eye'),('4','Ham and eggs'),('5','Equal blueberry muffins'),('6','Dry martini')]
    for i,(a,b) in enumerate(L):
        y=720+i*150;p.text(140,y,a,'Oswald',90,p.on(RED,TONER),'ls',wt=600);p.text(260,y,b,'BarlowCondensed-Medium',74,INK,'ls',1100)
        p.lines([(260,y+30,1300,y+30)],(200,196,186),2)
    p.block(140,1700,2340,2900,(238,232,220),8);p.box(140,1700,2340,2900,p.on(RED,TONER),5,8)
    p.text(200,1820,'THE RULES','Oswald',80,p.on(RED,TONER),'ls',1800,wt=600)
    for i,t in enumerate(('Every muffin gets the same number of blueberries. Count them.','Every plate goes out looking exactly like the last one.','Nobody leaves the table hungry. Nobody.','If something is not right, tell the boss. Quietly.','Clean as you go. The eye in the sky is watching.')):
        y=1990+i*170;p.box(200,y-70,270,y,INK,4,6);p.text(320,y,t,'BarlowCondensed-Medium',70,INK,'ls',1960)
    p.hand(1960,3150,'A.R.',font='PermanentMarker',size=120,col=INK,seed=41,a='r')
    p.hand(300,3150,'Signed by the cook: ____________',font='GochiHand',size=80,col=BIRO,seed=40,w=1500)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,BLACK,0)
    p.block(460,140,CW-60,350,CREAM,8);p.box(460,140,CW-60,350,p.on(GOLD,TONER),3,8)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,p.on(GOLD,TONER),5,0)
    p.text(470,110,'TANGIERS COMP CARD','Oswald',32,p.on(GOLD,TONER),'ls',600,wt=600);p.text(CW-70,110,'VIP','Oswald',32,p.on(PINK,TONER),'rs',200,wt=600)
    p.text(470,410,'DINNER AND DRINKS ON THE HOUSE','Oswald',26,p.on(CREAM,TONER),'ls',660,wt=500)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,p.on(GOLD,TONER),'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,RED,0)
    p.text(60,86,'Orders from upstairs','BarlowCondensed-Bold',50,p.on(CREAM,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(GOLD,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'The eye in the sky is watching. Keep it quiet.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,FELT)[n];c2=(FELT,RED)[n]
    p.text(90,240,'Over or under','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'A DICE TABLE. TWO DICE, PAPER CHIPS, NO REAL MONEY','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone starts with ten chips. Each round, bet one to three chips on OVER 7, UNDER 7 or SEVEN. The host rolls two dice. Over and under pay even money. Seven pays four to one. Wrong bets go to the house. After eight rolls, most chips picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    if not p.low:p.block(90,760,1570,1250,FELT,20)
    p.box(90,760,1570,1250,INK,4,20)
    for x,t,s in((330,'UNDER 7','pays 1 to 1'),(830,'SEVEN','pays 4 to 1'),(1330,'OVER 7','pays 1 to 1')):
        p.box(x-220,800,x+220,1210,p.on(CREAM,INK),4,14);p.text(x,990,t,'Oswald',70,p.on(CREAM,INK),'ms',420,wt=600);p.text(x,1080,s,'BarlowCondensed-Medium',42,p.on(CREAM,INK),'ms',420)
    p.text(90,1350,'CHIP COUNT','Oswald',38,c1,'ls',600,wt=600)
    for i in range(4):
        y=1440+i*70;p.lines([(90,y,500,y)],INK,2)
        for r in range(8):p.box(540+r*120,y-50,640+r*120,y+5,(150,150,150),2,4)
    p.text(540,1360,'ROLLS 1 TO 8','Oswald',30,(120,120,120),'ls',600,wt=500)
    p.text(90,1760,'CHIPS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):chip(p,960+q*120,DISH['y'][i]-6,1.,c1)
    p.text(90,2130,'The house clears the table. The house is whoever finishes last.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['ace','ginger','nicky','nicky','billy','strip'];ICR=[(.1,0,.8,.9),(0,0,.6,1),(.35,.05,.9,1),(.1,0,.55,.85),(.5,0,1,1),(.35,0,.7,.7)];IG=[1.05,1.05,1.1,1.1,1.1,1.1]
def invite(k):
    p=Page(IW,IH,(24,22,24),1640+k,tex='Paper001',amt=.15);p.CREDIT=SHORT
    p.box(40,40,IW-40,IH-40,GOLD,5,14);p.box(64,64,IW-64,IH-64,GOLD,2,10)
    p.text(540,200,'THE TANGIERS','Oswald',100,GOLD,'ms',960,wt=600)
    p.text(540,300,'COMPLIMENTARY. ONE DINNER','Oswald',48,PINK,'ms',960,wt=600)
    p.block(80,380,1000,690,CREAM,8)
    p.text(110,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,960,575)],INK,3)
    p.text(80,720,'TABLE','CourierPrime-Bold',38,CREAM,'ls',300);p.text(400,720,'High stakes, no real money','BarlowCondensed-Medium',46,CREAM,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the table: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GOLD,'ms',940)
    p.block(80,1480,1000,1700,CREAM,8)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(110,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,960,y+14)],INK,3)
    p.text(540,1800,'Casino, with dinner. The house is open.','BarlowCondensed-Medium',40,PINK,'ms',940)
    return p
TABLE=(24,22,24);ORDER="clams|oysters|rib eye|ham|muffin|martini"
META={'host':'the boss who checks every plate','door':('Door sign: the count room','The count room door from the Tangiers, staff only, with the boss at his desk. Casino tonight.'),'show':('The Tangiers kitchen orders','The boss\'s standing orders for the Tangiers kitchen: six dishes and the rules, starting with the same number of blueberries in every muffin'),'place':('Comp card place cards','Six Tangiers comp cards with the photo, and orders from upstairs on the back'),'game':('Over or under','A dice table with paper chips and no real money: bet over, under or seven, eight rolls, then chips for the food'),'whole':'The Casino kit laid out flat: a count room door sign, the Tangiers kitchen orders, comp card place cards, an over or under dice table and a complimentary dinner invite','inside':['A count room sign for the door','The Tangiers kitchen orders','A comp card and a secret job for each guest','An over or under dice table for the game','A complimentary dinner ticket for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
