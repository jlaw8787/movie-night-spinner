"""Aliens (1986). Ripley wakes from a very long sleep and heads back to the alien planet with a squad of tough marines.
Showpiece: the ship's mess deck menu. Door: the marines' mess deck. Place: marine dog tags. Game: motion tracker, a hot and cold hunt that speeds up as you get close. Invite: a boarding pass for the ship."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Aliens (1986)";KEY='aliens-1986';PRE='al'
STILLS={
 'ripley':(27,),
 'hicks':(57,),
 'loader':(33,),
 'queen':(46,),
 'sleep':(36,),
 'station':(23,)
}
CREDIT="Aliens (1986), 20th Century Fox. Still via TMDB.";SHORT='Aliens (1986). Still via TMDB.'
INK=(20,22,20);OLIVE=(84,96,60);AMBER=(240,170,40);CREAM=(238,236,226);STEEL=(110,120,120);GREEN=(90,220,120)
S=lambda i:f'al-{i}'
CAST=[dict(n='Ripley',st='ripley',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You are the only one who has done this before. Give the table one piece of very good advice before the film.'),
 dict(n='Hicks',st='hicks',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You are calm under pressure. Whenever there is a small crisis at the table, sort it out quietly.'),
 dict(n='The Power Loader',st='loader',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You do the heavy lifting. Carry the biggest dish to the table, and take the empties back.'),
 dict(n='The Queen',st='queen',crop=(0.15,0.0,0.9,1.0),g=1.05,job='You protect your nest. Guard the dessert until everyone has finished their mains.'),
 dict(n='Hypersleep',st='sleep',crop=(0.1,0.0,0.8,1.0),g=1.05,job='You have been asleep a long time. Ask everyone what you missed since you last saw them.'),
 dict(n='The Space Station',st='station',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You are where everyone meets up. Make sure everyone at the table has talked to everyone else.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(232,232,220)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[20,22,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def radar(p,x,y,s=1.):
    """a little tracker screen, for scores"""
    p.draw(lambda d:d.pieslice((x-24*s,y-18*s,x+24*s,y+30*s),200,340,outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-14*s,y-6*s,x+14*s,y+22*s),200,340,fill=255,width=2),INK,1.)
def stripes(p,y0,y1):
    if p.low:return
    for i in range(-400,2480,120):p.draw(lambda d,i=i:d.polygon([(i,y1),(i+60,y1),(i+60+(y1-y0),y0),(i+(y1-y0),y0)],fill=255),AMBER,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (56,60,56),3301,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(30,32,30) if not p.low else (255,255,255),6);p.box(120,160,2360,1040,p.on(AMBER,TONER),8,6)
    stripes(p,160,260)
    p.text(1240,520,'MESS DECK','Oswald',240,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.text(1240,740,'COLONIAL MARINES. DECK C','Oswald',110,p.on(AMBER,TONER),'ms',2100,wt=600)
    p.text(1240,930,'WAKE UP. WASH UP. EAT UP','Oswald',80,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.photo(S('loader'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(AMBER,TONER),6,6)
    p.text(1240,2600,'CHOW TIME TONIGHT','Oswald',120,p.on(OLIVE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Out of hypersleep and into dinner.','Marines eat first. Guests eat more.','Aliens tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (226,226,214),3303,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,420,OLIVE,0)
    stripes(p,420,480)
    p.text(1240,300,'GALLEY MENU','SpecialElite',170,p.on(CREAM,TONER),'ms',2200)
    p.text(1240,600,'SERVED AFTER HYPERSLEEP. ONE TRAY EACH','Oswald',76,INK,'ms',2200,wt=600)
    p.photo(S('ripley'),(.0,0,1,1),1000,560,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('RATION 01','Cornbread'),('RATION 02','Breadsticks, sharp ones'),('RATION 03','Meatloaf'),('RATION 04','Breakfast burritos'),('RATION 05','Panna cotta, if you dare'),('RATION 06','Iced coffee with condensed milk')]
    for i,(a,b) in enumerate(L):
        y=1520+i*150;p.text(260,y,a,'SpecialElite',62,p.on(OLIVE,TONER),'ls',460);p.text(760,y,b,'BarlowCondensed-Medium',86,INK,'ls',1450)
        p.lines([(260,y+30,2220,y+30)],(200,200,188),2)
    p.text(1240,2530,'NO SECONDS UNTIL THE WHOLE SQUAD HAS EATEN','Oswald',70,p.on(OLIVE,TONER),'ms',2000,wt=600)
    p.hand(1240,2780,'Report anything strange in your food to the galley.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    stripes(p,3200,3300)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(206,210,196),0)
    p.draw(lambda d:d.rounded_rectangle((460,140,CW-60,350),60,fill=255),(226,228,226),1.)
    p.draw(lambda d:d.rounded_rectangle((460,140,CW-60,350),60,outline=255,width=4),INK,1.)
    p.draw(lambda d:d.ellipse((CW-120,58,CW-90,88),outline=255,width=3),INK,1.)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'DOG TAG','SpecialElite',36,p.on(OLIVE,TONER),'ls',600);p.text(CW-140,110,'SERIAL '+str(41700+k*17),'CourierPrime-Bold',26,INK,'rs',360)
    p.text(470,410,'COLONIAL MARINES. BLOOD TYPE: HUNGRY','CourierPrime-Bold',24,INK,'ls',720)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,OLIVE,0)
    p.text(60,86,'Mission orders','BarlowCondensed-Bold',50,p.on(AMBER,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Need to know only. Tell nobody.','BarlowCondensed-Medium',34,p.on(OLIVE,TONER),'ls',1060)
def card(p,n):
    c1=(OLIVE,(180,110,10))[n];c2=((180,110,10),OLIVE)[n]
    p.text(90,240,'Motion tracker','SpecialElite',120,c1,'ls',1480)
    p.text(90,360,'ONE HIDER, ONE HUNTER, EVERYONE ELSE IS THE TRACKER','Oswald',40,INK,'ls',1480,wt=600)
    p.para(90,440,'The hunter leaves the room. The hider hides a small object, like a spoon. The hunter comes back and searches. Everyone else is the tracker: beep slowly when the hunter is far away, faster as they get closer, and very fast when they are right on top of it. Find it in sixty seconds for a point. Swap jobs and go again.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(('Far away: beep ... beep ... beep','Getting close: beep, beep, beep','Right there: beepbeepbeepbeep')):p.text(110,960+i*80,t,'CourierPrime-Bold',40,INK,'ls',1400)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'TRACKERS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):radar(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points takes galley duty: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['ripley','hicks','loader','queen','sleep','station'];ICR=[(.1,0,.9,1),(.1,0,.9,1),(.05,0,.95,1),(.1,0,.95,1),(0,0,.9,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(236,236,226),3340+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,OLIVE,0)
    p.text(540,130,'BOARDING PASS','SpecialElite',74,CREAM,'ms',960)
    p.text(80,320,'BUNK '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'DECK C','CourierPrime-Bold',40,(180,110,10),'rs',400)
    p.text(80,450,'CREW','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'MISSION','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on board: '+CAST[k]['n'],'BarlowCondensed-Medium',42,OLIVE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Aliens, with dinner. Wake up hungry.','BarlowCondensed-Medium',40,(180,110,10),'ms',940)
    return p
TABLE=(40,44,40);ORDER="cornbread|breadsticks|meatloaf|breakfast burritos|panna cotta|iced coffee"
META={'host':'the sergeant who runs the mess deck','door':('Door sign: the mess deck','A dark mess deck sign with hazard stripes, Colonial Marines deck C, with the power loader from the film. Aliens tonight.'),'show':('The galley menu','A stencilled ship\'s galley menu with the night\'s dishes as numbered rations'),'place':('Dog tag place cards','Six marine dog tags with the photo and a serial number, and mission orders on the back'),'game':('Motion tracker','A hunter searches for a hidden spoon while everyone beeps faster as they get close, then trackers for the food'),'whole':'The Aliens kit laid out flat: a mess deck door sign, the galley menu, dog tag place cards, a motion tracker game card and a boarding pass invite','inside':['A mess deck sign for the door','The galley menu','A dog tag and a secret job for each guest','A motion tracker card for the table',"A boarding pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
