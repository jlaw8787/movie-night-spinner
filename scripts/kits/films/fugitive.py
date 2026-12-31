"""The Fugitive (1993). A Chicago surgeon wrongly convicted of his wife's murder escapes custody to find the real killer, with a tireless US Marshal one step behind.
Showpiece: the Chicago diner menu. Door: the green river welcome. Place: wanted posters with a job on the back. Game: search the area, hot and cold hide and seek for a coin. Invite: a parade day pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Fugitive (1993)";KEY='the-fugitive-1993';PRE='fu'
STILLS={
 'kimble':(5,),
 'gerard':(25,),
 'eastman':(14,),
 'marshals':(26,),
 'parade':(20,),
 'station':(28,),
 'river':(31,)
}
CREDIT="The Fugitive (1993), Warner Bros. Still via TMDB.";SHORT='The Fugitive (1993). Still via TMDB.'
INK=(26,30,36);NAVY=(32,48,80);GREEN=(40,140,72);SLATE=(110,118,128);CREAM=(242,240,232);DARK=(24,30,40)
S=lambda i:f'fu-{i}'
CAST=[dict(n='Kimble',st='kimble',crop=(0.15,0.0,0.75,1.0),g=1.05,job='You are always one step ahead. Get to the food first without anyone noticing.'),
 dict(n='Gerard',st='gerard',crop=(0.15,0.0,0.65,1.0),g=1.05,job='You never stop chasing. Track down whoever took the last bread roll.'),
 dict(n='Dr Eastman',st='eastman',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You notice everything. Check everyone has had enough to drink.'),
 dict(n='The Marshals',st='marshals',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You work as a team. Search the house for anything that is missing from the table.'),
 dict(n='The Parade',st='parade',crop=(0.3,0.0,0.78,1.0),g=1.05,job='You love a crowd. Start a cheer every time a new dish arrives.'),
 dict(n='The Station',st='station',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You keep things on schedule. Tell everyone how long until the film starts.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(232,236,232)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[26,30,36]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def glass(p,x,y,s=1.):
    """a little magnifying glass, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-22*s,x+8*s,y+6*s),outline=255,width=3),INK,1.)
    p.lines([(x+4*s,y+2*s,x+22*s,y+22*s)],INK,4)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,232,228),7001,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(GREEN,TONER),10,10)
    p.text(1240,440,'CHICAGO DINNER','Oswald',220,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,680,'PARADE DAY. THE RIVER IS GREEN','Oswald',96,p.on((110,210,130),TONER),'ms',2000,wt=600)
    p.text(1240,880,'ALL GUESTS WILL BE SEARCHED FOR SNACKS','Oswald',78,p.on((180,190,200),TONER),'ms',2000,wt=600)
    p.photo(S('river'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(NAVY,TONER),6,6)
    p.text(1240,2600,'ON THE RUN TONIGHT','Oswald',120,p.on(NAVY,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Come in quietly.','Nobody leaves before dessert.','The Fugitive tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (242,240,232),7003,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,NAVY,0)
    p.text(1240,300,'THE CHICAGO DINER','Oswald',200,p.on(CREAM,TONER),'ms',2200,wt=600)
    p.text(1240,560,'OPEN ALL HOURS FOR PEOPLE IN A HURRY','Oswald',76,p.on(GREEN,TONER),'ms',2200,wt=600)
    p.photo(S('parade'),(.2,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('GRAB AND GO','Chicago hot dogs'),('GRAB AND GO','Chicken liver pate, toast'),('SIT DOWN','Italian beef, hot giardiniera'),('SIT DOWN','Corned beef, buttered cabbage'),('ON THE RUN','Chocolate sprinkle donuts'),('PARADE DAY','Green lime soda')]
    for i,(a,b) in enumerate(L):
        y=1500+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(GREEN,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(214,216,212),2)
    p.text(1240,2560,'PAY AT THE COUNTER. NO RUNNING OFF','Oswald',74,p.on(NAVY,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Donuts go fast. Like, really fast.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):glass(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(226,232,228),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'WANTED','Oswald',34,p.on(NAVY,TONER),'ls',700,wt=600);p.text(CW-70,110,'FILE '+str(93+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'LAST SEEN: NEAR THE SNACKS','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your job tonight','BarlowCondensed-Bold',50,p.on((120,210,140),TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'On the run. Tell nobody.','BarlowCondensed-Medium',34,p.on(GREEN,TONER),'ls',1060)
def card(p,n):
    c1=(NAVY,GREEN)[n];c2=(GREEN,NAVY)[n]
    p.text(90,240,'Search the area','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'HOT AND COLD, ONE HIDING PLACE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the one on the run. Everyone else steps out while you hide a coin somewhere in the room. Then the searchers come back in. You can only say hot or cold as they get closer or further away. Whoever finds it scores a point and hides it next. Not found in two minutes, and the hider scores two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'FOUND IT','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Searcher '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(150,156,156),2)
    p.text(90,1450,'BEST HIDING PLACE','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'MAGNIFIERS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,156),2)
        for q in range(5):glass(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes. No escaping.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['kimble','gerard','eastman','marshals','parade','station'];ICR=[(.1,0,.75,1),(.1,0,.7,1),(.15,0,.8,1),(.1,0,.9,1),(.3,0,.8,.75),(.15,0,.85,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(242,240,232),7040+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,NAVY,0)
    p.text(540,130,'PARADE DAY PASS','Oswald',84,CREAM,'ms',960,wt=600)
    p.text(80,320,'BLOCK '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'CHICAGO','CourierPrime-Bold',40,GREEN,'rs',400)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in the crowd: '+CAST[k]['n'],'BarlowCondensed-Medium',42,NAVY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Fugitive, with dinner. Wear something green.','BarlowCondensed-Medium',40,GREEN,'ms',940)
    return p
TABLE=(26,34,46);ORDER="hot dogs|liver pate|italian beef|corned beef|donuts|lime soda"
META={'host':'the night cook at a Chicago diner','door':('Door sign: Chicago dinner','A Chicago parade day welcome sign with a still of the river dyed green from the film. All guests will be searched for snacks.'),'show':('The Chicago diner menu','A Chicago diner menu for people in a hurry, with a parade day soda'),'place':('Wanted poster place cards','Six wanted posters with a photo, and a job for the night on the back'),'game':('Search the area','Hide a coin in the room and guide the searchers with hot and cold, then magnifiers for the food'),'whole':'The Fugitive kit laid out flat: a Chicago dinner door sign, the diner menu, wanted poster place cards, a search the area game card and a parade day pass invite','inside':['A Chicago dinner sign for the door','The Chicago diner menu','A wanted poster and a job for each guest','A search the area card for the table',"A parade day pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
