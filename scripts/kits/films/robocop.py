"""RoboCop (1987). A Detroit police officer is rebuilt by a giant company as a part man, part machine cop, and slowly remembers who he was.
Showpiece: the company's executive cafeteria menu. Door: the Metro West precinct. Place: product ID cards with secret directives. Game: twenty seconds to comply, name five things before the countdown ends. Invite: a precinct roll call notice."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="RoboCop (1987)";KEY='robocop-1987';PRE='rc'
STILLS={
 'robo':(53,),
 'lewis':(9,),
 'ed':(8,),
 'tower':(26,),
 'tv':(50,),
 'city':(49,)
}
CREDIT="RoboCop (1987), Orion Pictures. Still via TMDB.";SHORT='RoboCop (1987). Still via TMDB.'
INK=(18,22,28);STEEL=(120,136,150);BLUE=(40,80,140);RED=(210,40,40);CREAM=(238,240,240);DARK=(28,34,44)
S=lambda i:f'rc-{i}'
CAST=[dict(n='RoboCop',st='robo',crop=(0.25,0.0,0.75,0.9),g=1.05,job='You follow your directives exactly. Repeat back every food order at the table, word for word.'),
 dict(n='Lewis',st='lewis',crop=(0.0,0.0,0.6,1.0),g=1.05,job='You are a loyal partner. Pick one person at the table and back them up all night.'),
 dict(n='ED-209',st='ed',crop=(0.1,0.0,0.85,1.0),g=1.05,job='You are big, loud and a bit glitchy. Count down from five out loud before you take your first bite.'),
 dict(n='The Company Tower',st='tower',crop=(0.2,0.0,0.95,1.0),g=1.05,job='You love a business plan. Pitch the table one silly product idea over dessert.'),
 dict(n='The TV Show',st='tv',crop=(0.05,0.0,0.95,1.0),g=1.05,job='You are pure entertainment. Tell the worst joke you know, then laugh at it yourself.'),
 dict(n='Old Detroit',st='city',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You are tough but proud. Stick up for the cook if anybody dares to complain.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(232,234,236)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[18,22,28]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def visor(p,x,y,s=1.):
    """a little visor helmet, for scores"""
    p.draw(lambda d:d.chord((x-22*s,y-24*s,x+22*s,y+26*s),180,360,outline=255,width=3),INK,1.)
    p.draw(lambda d:d.rectangle((x-22*s,y,x+22*s,y+8*s),outline=255,width=3),INK,1.)
    p.lines([(x-14*s,y+8*s,x-14*s,y+22*s),(x+14*s,y+8*s,x+14*s,y+22*s),(x-14*s,y+22*s,x+14*s,y+22*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (214,218,222),3401,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(STEEL,TONER),10,10)
    p.text(1240,460,'METRO WEST','Oswald',230,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'PRECINCT. OLD DETROIT','Oswald',110,p.on(STEEL,TONER),'ms',2000,wt=600)
    p.text(1240,900,'ALL OFFICERS REPORT FOR ROLL CALL','Oswald',80,p.on(RED,TONER),'ms',2000,wt=600)
    p.photo(S('robo'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(BLUE,TONER),6,6)
    p.text(1240,2600,'NIGHT SHIFT: DINNER','Oswald',120,p.on(BLUE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Dessert is under police protection.','Bring your appetite to roll call.','RoboCop tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (236,238,240),3403,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'EXECUTIVE CAFETERIA','Oswald',170,p.on(CREAM,TONER),'ms',2200,wt=600)
    p.text(1240,560,'26TH FLOOR. STAFF AND MACHINES WELCOME','Oswald',76,p.on(BLUE,TONER),'ms',2200,wt=600)
    p.photo(S('tower'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('ITEM 01','Popcorn'),('ITEM 02','Boardroom canapes'),('ITEM 03','Pizza squares'),('ITEM 04','Detroit coney dog'),('ITEM 05','Mushroom soup and grilled cheese'),('ITEM 06','Cupcakes'),('ITEM 07','Cherry cola')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',58,p.on(STEEL,TONER),'ls',420);p.text(700,y,b,'BarlowCondensed-Medium',84,INK,'ls',1500)
        p.lines([(260,y+30,2220,y+30)],(210,214,218),2)
    p.text(1240,2560,'ALL MEALS PROPERTY OF THE COMPANY','Oswald',74,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Please return your tray. The machine is watching.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):visor(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(210,216,224),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'PRODUCT ID','Oswald',34,p.on(BLUE,TONER),'ls',600,wt=600);p.text(CW-70,110,'UNIT '+str(1987+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'STATUS: ONLINE AND HUNGRY','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Secret directive','BarlowCondensed-Bold',50,p.on(RED,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Classified directive. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
CAT=['Breakfast cereals','Things in a police car','Car brands','Things that beep','Pizza toppings','Famous robots','Things in a toolbox','Words that mean big','Things you plug in','Board games']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Twenty seconds','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'NAME FIVE BEFORE THE COUNTDOWN ENDS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. The person on your left picks a category and counts down from twenty, out loud, like a very serious robot. Name five things in the category before they reach zero. Do it and score a point. Run out of time and the counter scores instead.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,800,'CATEGORIES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CAT):
        x=110+(i%2)*740;y=880+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'HELMETS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):visor(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the night shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['robo','lewis','ed','tower','tv','city'];ICR=[(.2,0,.8,1),(0,0,.6,1),(.1,0,.9,1),(.1,0,.95,1),(0,0,1,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(236,238,240),3440+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'ROLL CALL','Oswald',84,CREAM,'ms',960,wt=600)
    p.text(80,320,'SHIFT '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'METRO WEST','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'OFFICER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'DUTY','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on shift: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'RoboCop, with dinner. Report on time.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(30,36,46);ORDER="popcorn|canapes|pizza squares|coney dog|mushroom soup|cupcakes|cherry cola"
META={'host':'the sergeant at Metro West','door':('Door sign: the Metro West precinct','A dark steel Metro West precinct sign, Old Detroit, with RoboCop from the film. RoboCop tonight.'),'show':('The executive cafeteria menu','A company executive cafeteria menu with the night\'s dishes as numbered items'),'place':('Product ID place cards','Six product ID cards with the photo and a unit number, and a secret directive on the back'),'game':('Twenty seconds','Name five things in a category before a robot countdown from twenty runs out, then helmets for the food'),'whole':'The RoboCop kit laid out flat: a precinct door sign, the executive cafeteria menu, product ID place cards, a twenty seconds game card and a roll call invite','inside':['A precinct sign for the door','The executive cafeteria menu','A product ID and a secret directive for each guest','A twenty seconds card for the table',"A roll call notice for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
