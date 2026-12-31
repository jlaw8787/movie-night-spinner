"""Big Trouble in Little China (1986). A loudmouth truck driver follows his friend into a magical underworld under San Francisco's Chinatown.
Showpiece: Wang's Chinatown takeout menu. Door: Wang's restaurant, back door for drivers. Place: fortune slips. Game: thunder, lightning, rain, a three way hand duel. Invite: a takeout order ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Big Trouble in Little China (1986)";KEY='big-trouble-in-little-china-1986';PRE='bt'
STILLS={
 'jack':(22,),
 'group':(8,),
 'lopan':(11,),
 'thunder':(12,),
 'lair':(16,)
}
CREDIT="Big Trouble in Little China (1986), 20th Century Fox. Still via TMDB.";SHORT='Big Trouble in Little China (1986). Still via TMDB.'
INK=(24,20,22);RED=(196,30,36);GOLD=(222,170,40);CREAM=(248,240,222);JADE=(30,130,110);NEON=(60,200,190)
S=lambda i:f'bt-{i}'
CAST=[dict(n='Jack Burton',st='jack',crop=(0.15,0.0,0.75,1.0),g=1.05,job='You talk big. Tell one tall story tonight about your own bravery, then admit the true version at dessert.'),
 dict(n='Gracie',st='group',crop=(0.05,0.0,0.34,0.75),g=1.05,job='You ask all the hard questions. Ask the host one question about tonight\'s film nobody else knows the answer to.'),
 dict(n='Wang Chi',st='group',crop=(0.6,0.15,0.84,0.85),g=1.1,job='You are the real hero. Quietly do the useful jobs tonight while someone else takes the credit.'),
 dict(n='Lo Pan',st='lopan',crop=(0.35,0.0,0.9,1.0),g=1.05,job='You have waited a long time for this meal. Be dramatic every time a new dish arrives at the table.'),
 dict(n='Thunder',st='thunder',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You arrive with a bang. Start a toast at the table tonight and get everyone to raise a glass.'),
 dict(n='The Lair',st='lair',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You are full of hidden rooms. Keep one secret about tonight and reveal it after the film.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,234,214)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[24,20,22]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def bolt(p,x,y,s=1.):
    """a small lightning bolt, for scores"""
    P=[(x+4*s,y-28*s),(x-14*s,y+4*s),(x-1*s,y+4*s),(x-6*s,y+28*s),(x+14*s,y-6*s),(x+1*s,y-6*s)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),CREAM,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=3),INK)
def lantern(p,x,y,s=1.):
    p.draw(lambda d:d.ellipse((x-60*s,y-46*s,x+60*s,y+46*s),fill=255),p.on(RED,TONER),1.)
    p.block(x-34*s,y-56*s,x+34*s,y-44*s,p.on(GOLD,TONER),2);p.block(x-34*s,y+44*s,x+34*s,y+56*s,p.on(GOLD,TONER),2)
    p.lines([(x,y-80*s,x,y-56*s)],INK,3);p.lines([(x,y+56*s,x,y+90*s)],p.on(GOLD,TONER),4)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,222,208),2301,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,RED,10);p.box(150,190,2330,1010,p.on(GOLD,TONER),6,8)
    p.text(1240,460,"WANG'S",'Bevan',230,p.on(GOLD,TONER),'ms',2000)
    p.text(1240,700,'CHINATOWN, SAN FRANCISCO','Oswald',100,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,900,'BACK DOOR FOR DRIVERS','Oswald',90,p.on(CREAM,TONER),'ms',2000,wt=600)
    for x in(330,2150):lantern(p,x,1300,1.6)
    p.photo(S('group'),(.0,.0,1,1),1500,844,1240,1760,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(JADE,TONER),6,6)
    p.text(1240,2600,'TABLE FOR TONIGHT','Oswald',120,p.on(JADE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Park the truck out the back.','Bring an appetite and a bit of nerve.','Big Trouble in Little China tonight.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,238,222),2303,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,420,RED,0)
    p.text(1240,290,'TAKEOUT MENU','Bevan',170,p.on(GOLD,TONER),'ms',2200)
    p.text(1240,540,'OPEN LATE. NO ORDER TOO BIG','Oswald',80,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('lopan'),(.0,0,1,1),1060,600,1240,1010,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('1','Pork and chive dumplings'),('2','Salt and pepper squid'),('3','Spring rolls'),('4','Pork chop ribs'),('5','Beef ho fun'),('6','Fried rice'),('7','Garlic gai lan'),('8','Fortune cookies'),('9','Magic potion')]
    for i,(a,b) in enumerate(L):
        y=1430+i*118;p.draw(lambda d,y=y:d.ellipse((230,y-56,300,y+14),outline=255,width=3),p.on(RED,TONER));p.text(265,y-6,a,'Oswald',46,p.on(RED,TONER),'ms',60,wt=600);p.text(360,y,b,'BarlowCondensed-Medium',74,INK,'ls',1800)
    p.text(1240,2560,'FREE FORTUNE COOKIE WITH EVERY ORDER','Oswald',74,p.on(JADE,TONER),'ms',2000,wt=600)
    p.hand(1240,2780,'Big orders welcome. Bigger trouble too.',font='GochiHand',size=88,col=BIRO,seed=5,a='m',w=2000)
    for i in range(4):lantern(p,500+i*490,3160,1.2)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(248,226,210),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'YOUR FORTUNE','Oswald',34,p.on(RED,TONER),'ls',600,wt=600);p.text(CW-70,110,'LUCKY '+' '.join(str((k*7+j*11)%49+1) for j in range(3)),'CourierPrime-Bold',28,INK,'rs',420)
    p.text(470,410,'BIG THINGS ARE COMING TONIGHT','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,RED,0)
    p.text(60,86,'Inside the cookie','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'A fortune told is a fortune lost. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,JADE)[n];c2=(JADE,RED)[n]
    p.text(90,240,'Thunder, lightning, rain','Bevan',100,c1,'ls',1480)
    p.text(90,360,'A HAND DUEL FOR TWO. EVERYONE TAKES A TURN','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Two players face off, count to three and throw a hand. Best of five wins the duel and a point. Then the next pair steps up, until everyone has duelled everyone once.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,(a,b) in enumerate((('THUNDER','A closed fist. Thunder beats lightning.'),('LIGHTNING','Two fingers in a zigzag. Lightning beats rain.'),('RAIN','Fingers wiggling down. Rain beats thunder.'))):
        y=760+i*110;p.text(110,y,a,'Oswald',52,c2,'ls',360,wt=600);p.text(480,y,b,'BarlowCondensed-Medium',46,INK,'ls',1100)
    p.text(110,1110,'Same hand? Both players shout the name of a dish on tonight\'s menu. First one wins the throw.','BarlowCondensed-Medium',42,INK,'ls',1420)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'LIGHTNING BOLTS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):bolt(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points clears the takeout boxes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['jack','group','group','lopan','thunder','lair'];ICR=[(.1,0,.8,1),(0,0,.4,.85),(.55,0,.9,.9),(.3,0,.95,1),(.05,0,.95,1),(.15,0,.85,1)];IG=[1.05,1.05,1.1,1.05,1.05,1.05]
def invite(k):
    p=Page(IW,IH,(248,240,224),2340+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,RED,0)
    p.text(540,130,'ORDER TICKET','Bevan',72,GOLD,'ms',960)
    p.text(80,320,'TABLE NO. '+str(k+1),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'DINE IN','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'NAME','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'ORDER','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the table: '+CAST[k]['n'],'BarlowCondensed-Medium',42,JADE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Big Trouble in Little China, with dinner.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(60,20,24);ORDER="dumplings|squid|spring rolls|ribs|ho fun|fried rice|gai lan|fortune cookies|potion"
META={'host':'Wang, who runs the restaurant','door':("Door sign: Wang's back door","A red and gold sign for Wang's in Chinatown, back door for drivers, with paper lanterns and the gang from the film. Big Trouble in Little China tonight."),'show':('The Chinatown takeout menu','A numbered takeout menu with all nine of the night\'s dishes and a free fortune cookie'),'place':('Fortune slip place cards','Six fortune slips with the photo and lucky numbers, and what is inside the cookie on the back'),'game':('Thunder, lightning, rain','A three way hand duel, best of five, with everyone taking a turn, then lightning bolts for the food'),'whole':'The Big Trouble in Little China kit laid out flat: a Wang\'s door sign, the takeout menu, fortune slip place cards, a hand duel game card and an order ticket invite','inside':["A sign for Wang's back door",'The Chinatown takeout menu','A fortune slip and a secret job for each guest','A hand duel card for the table',"An order ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
