"""Commando (1985). A retired special forces colonel has eleven hours to get his kidnapped daughter back from a deposed dictator's island hideout.
Showpiece: the mess tent menu. Door: the drop zone sign. Place: dog tags with a mission job on the back. Game: eleven seconds, name five things in a category before the clock runs out. Invite: mission orders."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Commando (1985)";KEY='commando-1985';PRE='co'
STILLS={
 'matrix':(15,),
 'general':(10,),
 'jungle':(9,),
 'ridge':(16,),
 'rocket':(12,),
 'night':(13,),
 'garden':(3,)
}
CREDIT="Commando (1985), 20th Century Fox. Still via TMDB.";SHORT='Commando (1985). Still via TMDB.'
INK=(28,30,20);OLIVE=(84,100,52);FIRE=(214,104,30);KHAKI=(206,188,140);CREAM=(242,238,226);DARK=(30,34,22)
S=lambda i:f'co-{i}'
CAST=[dict(n='Matrix',st='matrix',crop=(0.3,0.0,0.82,1.0),g=1.1,job='You are on a mission and nothing slows you down. Finish your plate before anyone else, then go back for more.'),
 dict(n='The General',st='general',crop=(0.52,0.0,0.8,0.62),g=1.05,job='You give the orders. Tell everyone when the next course is coming out.'),
 dict(n='The Jungle',st='jungle',crop=(0.2,0.0,0.85,1.0),g=1.1,job='You are all muscle and no small talk. Answer every question with one word only.'),
 dict(n='The Ridge',st='ridge',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You see everything from up high. Spot whose glass is empty and fill it.'),
 dict(n='The Arsenal',st='rocket',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You love supplies. Count how many bread rolls are left and guard them.'),
 dict(n='The Night Shift',st='night',crop=(0.0,0.0,1.0,1.0),g=1.2,job='You work best in the dark. Dim the lights when the film starts.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(234,230,212)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[28,30,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def star(p,x,y,s=1.):
    """a little army star, for scores"""
    import math
    pts=[]
    for i in range(10):
        r=(24 if i%2==0 else 10)*s;a=-math.pi/2+i*math.pi/5;pts.append((x+r*math.cos(a),y+r*math.sin(a)))
    p.draw(lambda d:d.polygon(pts,outline=255,width=3),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (222,216,196),6001,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(FIRE,TONER),10,10)
    p.text(1240,460,'DROP ZONE','Oswald',260,p.on(KHAKI,TONER),'ms',2000,wt=600)
    p.text(1240,700,'ELEVEN HOURS UNTIL DESSERT','Oswald',96,p.on(FIRE,TONER),'ms',2000,wt=600)
    p.text(1240,900,'ALL TROOPS REPORT TO THE TABLE','Oswald',80,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.photo(S('ridge'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(OLIVE,TONER),6,6)
    p.text(1240,2600,'MISSION: DINNER','Oswald',120,p.on(OLIVE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('One very hungry crew.','Camo optional, appetite required.','Commando tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (238,234,220),6003,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE MESS TENT','Oswald',210,p.on(KHAKI,TONER),'ms',2200,wt=600)
    p.text(1240,560,'RATIONS FOR A VERY LONG DAY','Oswald',80,p.on(FIRE,TONER),'ms',2200,wt=600)
    p.photo(S('jungle'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('0600 HOURS','Club sandwiches'),('0600 HOURS','Sticky pork buns'),('1200 HOURS','Island mojo chicken'),('1200 HOURS','Huevos rancheros'),('2300 HOURS','Tres leches cake'),('2300 HOURS','Rum punch')]
    for i,(a,b) in enumerate(L):
        y=1500+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(OLIVE,TONER),'ls',460);p.text(780,y,b,'BarlowCondensed-Medium',84,INK,'ls',1420)
        p.lines([(260,y+30,2220,y+30)],(214,206,186),2)
    p.text(1240,2560,'NO ONE LEAVES THE TABLE HUNGRY','Oswald',76,p.on(FIRE,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Seconds issued on request. Thirds on a good day.',font='GochiHand',size=80,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):star(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(216,212,190),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'DOG TAG','Oswald',34,p.on(OLIVE,TONER),'ls',700,wt=600);p.text(CW-70,110,'UNIT '+str(11+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'BLOOD TYPE: GRAVY','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your mission job','BarlowCondensed-Bold',50,p.on(KHAKI,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Classified. Tell nobody.','BarlowCondensed-Medium',34,p.on(FIRE,TONER),'ls',1060)
CATS=['Things in a toolbox','Islands','Breakfast foods','Things that float','Action films','Things in a backpack','Hot sauces','Things that are green','Boats','Camping gear']
def card(p,n):
    c1=(OLIVE,FIRE)[n];c2=(FIRE,OLIVE)[n]
    p.text(90,240,'Eleven seconds','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'FIVE THINGS BEFORE THE CLOCK RUNS OUT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. The person on your left picks a category from the list and starts a phone timer for eleven seconds. Name five things in that category before it beeps. Five in time scores a star. Fewer than five, the next person can steal it by naming the missing ones.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'CATEGORIES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CATS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',700)
    p.text(90,1450,'STARS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'STARS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,146,126),2)
        for q in range(5):star(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest stars is on dish duty, at double time.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['matrix','general','jungle','ridge','rocket','night'];ICR=[(.3,0,.82,1),(.45,0,.85,.42),(.2,0,.85,1),(.25,0,.75,1),(.2,0,.85,1),(0,0,1,1)];IG=[1.1,1.05,1.1,1.05,1.05,1.2]
def invite(k):
    p=Page(IW,IH,(238,234,220),6040+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'MISSION ORDERS','Oswald',84,KHAKI,'ms',960,wt=600)
    p.text(80,320,'UNIT '+str(11+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'TOP SECRET','CourierPrime-Bold',40,FIRE,'rs',400)
    p.text(80,450,'RECRUIT','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'ORDERS','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the mission: '+CAST[k]['n'],'BarlowCondensed-Medium',42,OLIVE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Commando, with dinner. Report on time.','BarlowCondensed-Medium',40,FIRE,'ms',940)
    return p
TABLE=(34,36,24);ORDER="club sandwiches|pork buns|mojo chicken|huevos rancheros|tres leches|rum punch"
META={'host':'the cook in a jungle mess tent','door':('Door sign: drop zone','A drop zone sign with a still of the hero on the misty ridge from the film. Eleven hours until dessert.'),'show':('The mess tent menu','A mess tent menu with the night\'s dishes as timed rations'),'place':('Dog tag place cards','Six dog tags with a photo, and a mission job on the back'),'game':('Eleven seconds','Name five things in a category before an eleven second timer runs out, then stars for the food'),'whole':'The Commando kit laid out flat: a drop zone door sign, the mess tent menu, dog tag place cards, an eleven seconds game card and mission orders invites','inside':['A drop zone sign for the door','The mess tent menu','A dog tag and a mission job for each guest','An eleven seconds card for the table',"Mission orders for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
