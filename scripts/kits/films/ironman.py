"""Iron Man (2008). A billionaire weapons maker is taken captive, builds a suit of armour to escape, then rebuilds it better in his Malibu workshop.
Showpiece: the workshop menu. Door: the workshop door sign. Place: security passes with a job on the back. Game: workshop build, make an invention from table things and pitch it. Invite: a launch party pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Iron Man (2008)";KEY='iron-man-2008';PRE='im'
STILLS={
 'tony':(35,),
 'pepper':(24,),
 'rhodey':(18,),
 'obadiah':(23,),
 'yinsen':(47,),
 'suit':(4,),
 'workshop':(28,),
 'build':(12,)
}
CREDIT="Iron Man (2008), Paramount Pictures and Marvel Studios. Still via TMDB.";SHORT='Iron Man (2008). Still via TMDB.'
INK=(26,24,26);RED=(176,32,32);GOLD=(226,178,60);ARC=(96,196,236);CREAM=(242,240,236);DARK=(22,20,24)
S=lambda i:f'im-{i}'
CAST=[dict(n='Tony',st='tony',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You are a genius and you know it. Explain how you would improve every dish.'),
 dict(n='Pepper',st='pepper',crop=(0.15,0.0,0.7,1.0),g=1.05,job='You keep everything running. Make sure the night stays on schedule.'),
 dict(n='Rhodey',st='rhodey',crop=(0.08,0.0,0.4,0.85),g=1.05,job='You are the loyal friend. Stick up for whoever is being teased.'),
 dict(n='Obadiah',st='obadiah',crop=(0.55,0.0,0.95,0.8),g=1.05,job='You want to run the whole show. Try to sit at the head of the table.'),
 dict(n='Yinsen',st='yinsen',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You are kind and wise. Ask someone what they would do with a second chance.'),
 dict(n='The Suit',st='suit',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You are shiny and strong. Carry the heaviest dish to the table.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(232,232,236)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[26,24,26]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def arc(p,x,y,s=1.):
    """a little reactor ring, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-22*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-10*s,y-10*s,x+10*s,y+10*s),outline=255,width=3),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,228,232),7501,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(GOLD,TONER),10,10)
    p.text(1240,440,'THE WORKSHOP','Oswald',240,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.text(1240,680,'GENIUSES, FRIENDS AND HUNGRY PEOPLE ONLY','Oswald',88,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,880,'PLEASE DO NOT TOUCH THE PROTOTYPES','Oswald',80,p.on(ARC,TONER),'ms',2000,wt=600)
    p.photo(S('workshop'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'BURGER NIGHT','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Weapons maker. Cheeseburger lover.','Suits optional.','Iron Man tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,240,238),7503,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,RED,0)
    p.text(1240,300,'THE WORKSHOP MENU','Oswald',200,p.on(GOLD,TONER),'ms',2200,wt=600)
    p.text(1240,560,'BUILT IN A CAVE. PERFECTED IN MALIBU','Oswald',78,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('build'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('PROTOTYPE','Mansion canapes'),('PROTOTYPE','Flatbread from the cave'),('MARK ONE','Cheeseburgers, the works'),('MARK TWO','Rib eye, Malibu style'),('MARK THREE','Glowing blue cupcakes'),('THE LAB','Honey ginger whisky sour')]
    for i,(a,b) in enumerate(L):
        y=1500+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(RED,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(214,214,214),2)
    p.text(1240,2560,'CHEESEBURGERS ARE NOT OPTIONAL','Oswald',78,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Every dish tested in the lab. Mostly.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):arc(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(226,226,230),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'SECURITY PASS','Oswald',34,p.on(RED,TONER),'ls',700,wt=600);p.text(CW-70,110,'LEVEL '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'ACCESS: WORKSHOP AND KITCHEN','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your job tonight','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Top secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,GOLD)[n];c2=(GOLD,RED)[n]
    p.text(90,240,'Workshop build','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'SIXTY SECONDS. WHATEVER IS ON THE TABLE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. You have sixty seconds to build an invention out of anything on the table, like napkins, spoons and corks. Then pitch it to the table in one sentence: what it is and what it does. Everyone else scores it out of five. Highest total wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'INVENTIONS','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Inventor '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(150,150,154),2)
    p.text(90,1450,'BEST INVENTION','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'REACTORS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,150,154),2)
        for q in range(5):arc(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score cleans the workshop. And the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['tony','pepper','rhodey','obadiah','yinsen','suit'];ICR=[(.15,0,.8,1),(.1,0,.75,1),(0,0,.5,.6),(.5,0,1,.55),(.15,0,.85,1),(.15,0,.85,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(240,240,238),7540+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,RED,0)
    p.text(540,130,'LAUNCH PARTY','Oswald',90,GOLD,'ms',960,wt=600)
    p.text(80,320,'PASS '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'VIP','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the list: '+CAST[k]['n'],'BarlowCondensed-Medium',42,RED,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Iron Man, with dinner. Black tie optional.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(26,22,24);ORDER="canapes|flatbread|cheeseburgers|rib eye|cupcakes|whisky sour"
META={'host':'a genius inventor with a very good kitchen','door':('Door sign: the workshop','A workshop door sign with a still of the inventor at his crowded workbench from the film. Please do not touch the prototypes.'),'show':('The workshop menu','A workshop menu with the night\'s dishes as prototypes and models'),'place':('Security pass place cards','Six security passes with a photo, and a job for the night on the back'),'game':('Workshop build','Build an invention from table things in sixty seconds and pitch it, then reactors for the food'),'whole':'The Iron Man kit laid out flat: a workshop door sign, the workshop menu, security pass place cards, a workshop build game card and a launch party invite','inside':['A workshop sign for the door','The workshop menu','A security pass and a job for each guest','A workshop build card for the table',"A launch party pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
