"""Fargo (1996). A car salesman's plan to have his wife kidnapped goes horribly wrong in snowy Minnesota, and a very pregnant, very polite police chief follows the trail.
Showpiece: the lunch buffet menu. Door: the giant lumberjack welcome. Place: police notebook pages with a job on the back. Game: police notebook, one detective, twenty yes or no questions to find the thing. Invite: a buffet lunch ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Fargo (1996)";KEY='fargo-1996';PRE='fa'
STILLS={
 'marge':(3,),
 'jerry':(17,),
 'carl':(23,),
 'wade':(16,),
 'buffet':(32,),
 'quiet':(26,),
 'statue':(11,),
 'road':(6,)
}
CREDIT="Fargo (1996), Gramercy Pictures. Still via TMDB.";SHORT='Fargo (1996). Still via TMDB.'
INK=(28,30,38);RED=(176,40,40);NAVY=(40,54,80);BROWN=(120,86,52);SNOW=(238,242,246);CREAM=(244,242,238);DARK=(30,34,46)
S=lambda i:f'fa-{i}'
CAST=[dict(n='Marge',st='marge',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You are polite, patient and never miss a thing. Ask friendly questions until someone confesses who ate the last bite.'),
 dict(n='Jerry',st='jerry',crop=(0.3,0.0,0.75,1.0),g=1.05,job='You are always selling something. Talk up the side dishes like they are a great deal.'),
 dict(n='Carl',st='carl',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You never stop talking. Keep the conversation going, even when nobody asks.'),
 dict(n='Wade',st='wade',crop=(0.22,0.0,0.75,1.0),g=1.05,job='You like to be in charge of the money. Insist on paying for dessert, then make a big deal of it.'),
 dict(n='Norm',st='buffet',crop=(0.12,0.0,0.48,1.0),g=1.05,job='You are quiet and kind. Make sure everyone got their favourite dish from the buffet.'),
 dict(n='The Quiet One',st='quiet',crop=(0.3,0.0,0.8,1.0),g=1.05,job='You say nothing at all. Communicate only by nodding until dessert.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(232,236,240)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[28,30,38]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def pine(p,x,y,s=1.):
    """a little pine tree, for scores"""
    p.draw(lambda d:d.polygon([(x,y-26*s),(x-18*s,y+8*s),(x+18*s,y+8*s)],outline=255,width=3),INK,1.)
    p.lines([(x,y+8*s,x,y+22*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,234,240),6101,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(250,250,252),10);p.box(120,160,2360,1040,p.on(NAVY,TONER),10,10)
    p.text(1240,440,'WELCOME TO TOWN','Oswald',220,p.on(NAVY,TONER),'ms',2000,wt=600)
    p.text(1240,680,'HOME OF THE GIANT LUMBERJACK','Oswald',96,p.on(RED,TONER),'ms',2000,wt=600)
    p.text(1240,880,'PLEASE STAMP THE SNOW OFF YOUR BOOTS','Oswald',80,INK,'ms',2000,wt=600)
    p.photo(S('statue'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.1,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'HOT BUFFET TONIGHT','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Snowy outside. Warm inside.','Coats on the bed, boots by the door.','Fargo tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,242,238),6103,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE LUNCH BUFFET','Oswald',200,p.on(SNOW,TONER),'ms',2200,wt=600)
    p.text(1240,560,'ALL YOU CAN EAT. PLEASE TAKE A CLEAN PLATE','Oswald',74,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('buffet'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('TO START','Fried cheese curds'),('TO START','Tater tot hotdish bites'),('TO START','Relish tray'),('CARVERY','Roast beef'),('CARVERY','Fried walleye'),('DESSERT','Apple lattice pie'),('THERMOS','Hot mocha')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(NAVY,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(220,220,224),2)
    p.text(1240,2560,'SECONDS ARE ENCOURAGED. THIRDS ARE EXPECTED','Oswald',70,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Hotdish ran out early, sorry about that.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):pine(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(222,228,236),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'POLICE NOTEBOOK','Oswald',34,p.on(NAVY,TONER),'ls',700,wt=600);p.text(CW-70,110,'PAGE '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'NOTE: SEEMS NICE ENOUGH','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your job tonight','BarlowCondensed-Bold',50,p.on(SNOW,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Off the record. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(NAVY,RED)[n];c2=(RED,NAVY)[n]
    p.text(90,240,'Police notebook','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TWENTY QUESTIONS TO CRACK THE CASE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the detective. The detective leaves the room while the table picks one thing on the table, like a fork or the salt. The detective comes back and asks yes or no questions, politely, and tallies them below. Crack it in ten or fewer for two points, twenty or fewer for one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'QUESTIONS ASKED','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Detective '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',320);p.lines([(440,y+10,1000,y+10)],(150,150,160),2)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PINE TREES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,150,160),2)
        for q in range(5):pine(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points shovels the dishes. Nicely.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['marge','jerry','carl','wade','buffet','quiet'];ICR=[(.2,0,.8,1),(.25,0,.8,1),(.2,0,.8,1),(.2,0,.8,1),(.05,0,.55,1),(.25,0,.85,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(244,242,238),6140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'BUFFET TICKET','Oswald',88,SNOW,'ms',960,wt=600)
    p.text(80,320,'TABLE '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'ALL YOU CAN EAT','CourierPrime-Bold',36,RED,'rs',500)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the buffet: '+CAST[k]['n'],'BarlowCondensed-Medium',42,NAVY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Fargo, with dinner. Rug up.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(30,36,50);ORDER="cheese curds|hotdish bites|relish tray|roast beef|walleye|apple pie|mocha"
META={'host':'the friendly cook at a small town lunch buffet','door':('Door sign: welcome to town','A snowy town welcome sign with a still of the giant lumberjack statue in the fog from the film. Please stamp the snow off your boots.'),'show':('The lunch buffet menu','A small town buffet menu with the night\'s dishes from cheese curds to apple pie'),'place':('Police notebook place cards','Six police notebook pages with a photo, and a job for the night on the back'),'game':('Police notebook','One detective asks twenty polite yes or no questions to find the thing the table picked, then pine trees for the food'),'whole':'The Fargo kit laid out flat: a snowy town welcome door sign, the lunch buffet menu, police notebook place cards, a police notebook game card and a buffet ticket invite','inside':['A snowy town welcome sign for the door','The lunch buffet menu','A police notebook page and a job for each guest','A police notebook card for the table',"A buffet ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
