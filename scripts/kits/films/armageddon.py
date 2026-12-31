"""Armageddon (1998). A crew of oil drillers is sent into space to drill into an asteroid and stop it hitting Earth.
Showpiece: the launch day galley menu. Door: the oil rig crew sign. Place: crew ID badges with a demand before launch on the back. Game: drill deep, a push your luck dice race to 800 feet. Invite: a launch day crew call."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Armageddon (1998)";KEY='armageddon-1998';PRE='ar'
STILLS={
 'harry':(12,),
 'grace':(12,),
 'aj':(21,),
 'crew':(35,),
 'pad':(32,),
 'space':(22,)
}
CREDIT="Armageddon (1998), Touchstone Pictures. Still via TMDB.";SHORT='Armageddon (1998). Still via TMDB.'
INK=(22,18,16);ORANGE=(232,92,30);NAVY=(22,40,80);CREAM=(242,236,226);DARK=(20,22,34);STEEL=(120,130,150)
S=lambda i:f'ar-{i}'
CAST=[dict(n='Harry',st='harry',crop=(0.55,0.0,1.0,1.0),g=1.05,job='You are the boss of the rig. Give everyone at the table a job before dinner starts.'),
 dict(n='Grace',st='grace',crop=(0.0,0.0,0.5,1.0),g=1.05,job='You know these drillers better than anyone. Keep them in line all night.'),
 dict(n='AJ',st='aj',crop=(0.62,0.0,1.0,1.0),g=1.05,job='You are cocky and you think you know better. Suggest a better way to eat every dish.'),
 dict(n='The Crew',st='crew',crop=(0.05,0.0,0.9,1.0),g=1.05,job='You walk in slow and cool. Make a big entrance when you come back to the table.'),
 dict(n='The Launch Pad',st='pad',crop=(0.3,0.0,0.95,1.0),g=1.05,job='You love a countdown. Count down from ten out loud before the main course.'),
 dict(n='The Space Station',st='space',crop=(0.15,0.0,0.9,1.0),g=1.05,job='You are the fuel stop. Make sure every glass at the table is full.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,226,212)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,18,16]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def bit(p,x,y,s=1.):
    """a little drill bit, for scores"""
    p.lines([(x-12*s,y-24*s,x+12*s,y-24*s),(x-12*s,y-24*s,x,y+26*s),(x+12*s,y-24*s,x,y+26*s)],INK,3)
    p.lines([(x-10*s,y-12*s,x+8*s,y-6*s),(x-7*s,y,x+6*s,y+5*s),(x-4*s,y+12*s,x+3*s,y+15*s)],INK,2)
    p.lines([(x-6*s,y-32*s,x+6*s,y-32*s),(x-6*s,y-32*s,x-6*s,y-24*s),(x+6*s,y-32*s,x+6*s,y-24*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (222,212,200),3701,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(ORANGE,TONER),10,10)
    p.text(1240,460,'RIG CREW ONLY','Oswald',230,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'HARD HATS ON. BOOTS OFF AT THE DOOR','Oswald',96,p.on(STEEL,TONER),'ms',2000,wt=600)
    p.text(1240,900,'TONIGHT: DRILLING FOR DESSERT','Oswald',80,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.photo(S('crew'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(NAVY,TONER),6,6)
    p.text(1240,2600,'LAUNCH AFTER DINNER','Oswald',120,p.on(NAVY,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('The best drillers on the planet eat here.','Big rock incoming, so eat up.','Armageddon tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (238,230,218),3703,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'LAUNCH DAY GALLEY','Oswald',180,p.on(ORANGE,TONER),'ms',2200,wt=600)
    p.text(1240,560,'ONE LAST GOOD FEED BEFORE LIFT OFF','Oswald',76,p.on(NAVY,TONER),'ms',2200,wt=600)
    p.photo(S('pad'),(.1,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('T MINUS 6','Honey animal crackers'),('T MINUS 5','Oil rig jerky'),('T MINUS 4','Chuck chilli with cornbread'),('T MINUS 3','Rib eye, onion gravy, mash'),('T MINUS 2','Animal crackers and cream'),('T MINUS 1','Whiskey ginger highball')]
    for i,(a,b) in enumerate(L):
        y=1540+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(ORANGE,TONER),'ls',420);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(214,204,190),2)
    p.text(1240,2560,'EAT EVERYTHING. SPACE FOOD IS WORSE','Oswald',74,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Leave the last cracker for the pilot.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):bit(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(240,214,192),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'MISSION CREW BADGE','Oswald',34,p.on(NAVY,TONER),'ls',700,wt=600);p.text(CW-70,110,'SEAT '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'JOB: DRILLER','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your mission','BarlowCondensed-Bold',50,p.on(ORANGE,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Top secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(ORANGE,TONER),'ls',1060)
def card(p,n):
    c1=(ORANGE,NAVY)[n];c2=(NAVY,ORANGE)[n]
    p.text(90,240,'Drill deep','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'FIRST TO 800 FEET SAVES THE PLANET','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'On your turn, roll a die as many times as you like. Each roll drills that many hundred feet, so a 4 is 400 feet. Stop whenever you like and bank your depth. But roll a 1 and you hit solid iron: you lose everything you drilled this turn. First driller to bank 800 feet wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'DEPTH TRACKER','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(8):
        y=920+i*60;p.text(110,y+20,str((i+1)*100)+' ft','CourierPrime-Bold',36,INK,'ls',200)
        for q in range(6):p.box(330+q*190,y-10,480+q*190,y+30,INK,2,4)
    p.text(90,1450,'BANKED','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'DRILL BITS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(170,160,150),2)
        for q in range(5):bit(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Shallowest driller does the clean up: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['harry','grace','aj','crew','pad','space'];ICR=[(.5,0,1,1),(0,0,.5,1),(.55,0,1,1),(0,0,.9,1),(.2,0,1,1),(.1,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(238,230,218),3740+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'CREW CALL','Oswald',84,ORANGE,'ms',960,wt=600)
    p.text(80,320,'DRILLER '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'LAUNCH DAY','CourierPrime-Bold',40,NAVY,'rs',400)
    p.text(80,450,'CREW','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'MISSION','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the crew: '+CAST[k]['n'],'BarlowCondensed-Medium',42,NAVY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Armageddon, with dinner. Bring a hard hat.','BarlowCondensed-Medium',40,ORANGE,'ms',940)
    return p
TABLE=(40,30,26);ORDER="animal crackers|jerky|chilli and cornbread|rib eye|crackers and cream|whiskey ginger"
META={'host':'the boss of the oil rig crew','door':('Door sign: rig crew only','A dark oil rig crew sign with a still of the drillers in their orange suits from the film. Drilling for dessert tonight.'),'show':('The launch day galley menu','A launch day galley menu with the night\'s dishes counting down to lift off'),'place':('Crew badge place cards','Six mission crew badges with a photo, and a secret mission on the back'),'game':('Drill deep','A push your luck dice race to 800 feet, where a 1 hits iron, then drill bits for the food'),'whole':'The Armageddon kit laid out flat: a rig crew door sign, the launch day galley menu, crew badge place cards, a drill deep game card and a crew call invite','inside':['A rig crew sign for the door','The launch day galley menu','A crew badge and a secret mission for each guest','A drill deep card for the table',"A crew call for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
