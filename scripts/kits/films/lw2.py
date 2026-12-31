"""Lethal Weapon 2 (1989). Two mismatched police partners take on diplomats hiding behind immunity, while guarding a fast talking witness.
Showpiece: the drive-thru menu board. Door: the squad room. Place: witness protection ID cards. Game: partners, describe it before the clock runs out. Invite: a drive-thru receipt."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Lethal Weapon 2 (1989)";KEY='lethal-weapon-2-1989';PRE='lw'
STILLS={
 'riggs':(12,),
 'roger':(13,),
 'leo':(4,),
 'rika':(22,),
 'dog':(9,),
 'house':(14,),
 'car':(16,)
}
CREDIT="Lethal Weapon 2 (1989), Warner Bros. Still via TMDB.";SHORT='Lethal Weapon 2 (1989). Still via TMDB.'
INK=(22,22,26);BLUE=(24,46,96);RED=(204,36,36);CREAM=(246,242,232);YEL=(250,206,40);SKY=(200,218,236)
S=lambda i:f'lw-{i}'
CAST=[dict(n='Riggs',st='riggs',crop=(0.25,0.0,0.9,1.0),g=1.1,job='You do things your own way. Eat one course tonight in the strangest order you can, and say it is better.'),
 dict(n='Murtaugh',st='roger',crop=(0.15,0.0,0.85,1.0),g=1.15,job='You are getting too old for this. Every time someone suggests something lively, groan, then join in.'),
 dict(n='Leo',st='leo',crop=(0.68,0.0,0.96,1.0),g=1.05,job='You talk a lot. Tell the table everything you know about one topic, until someone kindly stops you.'),
 dict(n='Rika',st='rika',crop=(0.0,0.0,0.42,1.0),g=1.05,job='You are new in town. Ask everyone at the table for one local tip, and remember the best one.'),
 dict(n='The Dog',st='dog',crop=(0.08,0.38,0.38,1.0),g=1.1,job='You are loyal and always hungry. Hover near the kitchen and be the first to try every dish.'),
 dict(n='The Stilt House',st='house',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You stand tall over everything. Keep an eye on the whole table and point out who has not had seconds.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,238,230)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,22,26]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def star(p,x,y,s=1.):
    """a badge star, for scores"""
    import math
    P=[]
    for i in range(10):
        r=(26 if i%2==0 else 11)*s;a=math.radians(-90+i*36);P.append((x+r*math.cos(a),y+r*math.sin(a)))
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),CREAM,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=3),INK)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (222,226,232),2401,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,BLUE,10);p.box(120,160,2360,1040,p.on(INK,TONER),8,10)
    star(p,1240,330,4.2)
    p.text(1240,640,'HOMICIDE SQUAD ROOM','Oswald',170,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.text(1240,880,'PARTNERS ONLY. KNOCK FIRST','Oswald',100,p.on(YEL,TONER),'ms',2100,wt=600)
    p.photo(S('car'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'CASE TONIGHT: DINNER','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Bring your partner. Bring your appetite.','No immunity at this table.','Lethal Weapon 2 tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (238,236,230),2403,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.block(160,140,2320,3360,RED if not p.low else (255,255,255),30);p.box(160,140,2320,3360,p.on(INK,TONER),8,30)
    p.block(260,240,2220,560,YEL if not p.low else (255,255,255),20);p.box(260,240,2220,560,INK,4,20)
    p.text(1240,460,'DRIVE THRU','Bevan',190,INK,'ms',1900)
    W=p.on(CREAM,INK)
    p.photo(S('leo'),(.45,0,1,1),1000,560,1240,1000,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Drive thru fries','.89'),('Beef biltong strips','1.49'),('Double smash cheeseburger','2.99'),('Sausage roll in a bun','2.49'),('Cupcakes, any flavour','.99'),('Ginger and lime shandy','1.29')]
    for i,(a,b) in enumerate(L):
        y=1480+i*150;p.text(300,y,a,'Oswald',86,W,'ls',1500,wt=600);p.text(2180,y,b,p.on('Oswald','Oswald'),86,p.on(YEL,TONER),'rs',300,wt=600)
    p.text(1240,2470,'PLEASE PULL FORWARD TO THE NEXT WINDOW','Oswald',70,W,'ms',1900,wt=600)
    p.hand(1240,2720,'Your order is ready at the next window.',font='GochiHand',size=88,col=p.on(YEL,BIRO),seed=5,a='m',w=1900)
    for i in range(5):star(p,640+i*300,3100,2.0)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,SKY,0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'NEW IDENTITY','Oswald',34,p.on(BLUE,TONER),'ls',600,wt=600);p.text(CW-70,110,'FILE '+str(89+k*13),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'WITNESS PROTECTION. TOP SECRET','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,'Formerly known as '+c['n'],'BarlowCondensed-Bold',36,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,BLUE,0)
    p.text(60,86,'Your cover story','BarlowCondensed-Bold',50,p.on(YEL,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Stay in character. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
WORDS=['Cheeseburger','Toilet','Surfboard','Fishing boat','Moving van','Swimming pool','Nail gun','Cupcake','Pickup truck','Golden retriever','Motorbike','Car wash','Diplomat','Shoelace','Tow truck','Hot tub']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Partners','Bevan',140,c1,'ls',1480)
    p.text(90,360,'PAIR UP. THIRTY SECONDS EACH ROUND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One partner describes words from the list without saying them, rhyming or pointing. The other guesses as many as they can in thirty seconds. One point a word. Swap jobs, then the next pair goes. Cross off each word once it is used.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(WORDS):
        x=110+(i%4)*370;y=840+(i//4)*90
        p.box(x,y-44,x+34,y-10,INK,3,4);p.text(x+50,y,t,'BarlowCondensed-Medium',44,INK,'ls',300)
    p.text(90,1450,'TEAM POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(3):p.box(90+i*480,1490,500+i*480,1600,INK,3,6)
    p.text(90,1790,'BADGE STARS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):star(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest team does the washing up, together.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['riggs','roger','leo','rika','dog','house'];ICR=[(.2,0,.95,1),(.1,0,.9,1),(.6,0,1,1),(0,0,.5,1),(.05,.3,.45,1),(0,0,1,1)];IG=[1.1,1.15,1.05,1.05,1.1,1.05]
def invite(k):
    p=Page(IW,IH,(246,244,236),2440+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,RED,0)
    p.text(540,130,'DRIVE THRU RECEIPT','Oswald',74,CREAM,'ms',960,wt=600)
    p.text(80,320,'ORDER NO. '+str(89+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'TO GO','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'CUSTOMER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'ORDER','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also pulling up: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Lethal Weapon 2, with dinner. Please drive through.','BarlowCondensed-Medium',38,RED,'ms',940)
    return p
TABLE=(24,36,70);ORDER="fries|biltong|cheeseburger|boerewors|cupcakes|shandy"
META={'host':'the sergeant who runs the squad room','door':('Door sign: the homicide squad room','A blue squad room sign with a badge star, partners only, with Riggs and Murtaugh in the car from the film. Lethal Weapon 2 tonight.'),'show':('The drive-thru menu board','A red and yellow drive-thru menu board with the night\'s dishes at 1980s prices'),'place':('Witness protection ID place cards','Six new identity cards with the photo and a file number, and a cover story on the back'),'game':('Partners','Pairs take turns describing words for thirty seconds while their partner guesses, then badge stars for the food'),'whole':'The Lethal Weapon 2 kit laid out flat: a squad room door sign, the drive-thru menu board, witness protection place cards, a partners game card and a drive-thru receipt invite','inside':['A squad room sign for the door','The drive-thru menu board','A new identity and a secret job for each guest','A partners card for the table',"A drive-thru receipt for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
