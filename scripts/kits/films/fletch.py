"""Fletch (1985). An undercover reporter with a disguise for every occasion investigates drug dealing on the beach and gets a very strange offer from a millionaire.
Showpiece: the country club lunch menu. Door: the members only club sign. Place: press passes with a disguise job on the back. Game: alias, draw a disguise and stay in character while the table tries to catch you out. Invite: a guest pass to the club."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Fletch (1985)";KEY='fletch-1985';PRE='fl'
STILLS={
 'fletch':(2,),
 'gail':(0,),
 'patient':(7,),
 'scrubs':(3,),
 'press':(4,)
}
CREDIT="Fletch (1985), Universal Pictures. Still via TMDB.";SHORT='Fletch (1985). Still via TMDB.'
INK=(24,28,34);GREEN=(30,96,64);NAVY=(32,54,104);RED=(190,44,44);CREAM=(246,242,230);DARK=(22,40,32)
S=lambda i:f'fl-{i}'
CAST=[dict(n='Fletch',st='fletch',crop=(0.3,0.0,0.75,1.0),g=1.05,job='You have a fake name for every occasion. Introduce yourself with a different name each time someone speaks to you.'),
 dict(n='Gail',st='gail',crop=(0.35,0.0,0.72,1.0),g=1.05,job='You are sharp and curious. Ask everyone a question they did not see coming.'),
 dict(n='The Patient',st='patient',crop=(0.38,0.0,0.85,1.0),g=1.05,job='You are not really sick, just hungry. Complain about every dish, then finish it.'),
 dict(n='The Surgeon',st='scrubs',crop=(0.5,0.0,0.95,1.0),g=1.05,job='You are very serious about details. Inspect each plate before anyone eats.'),
 dict(n='The Imposter',st='scrubs',crop=(0.1,0.0,0.55,1.0),g=1.05,job='You are pretending to be an expert. Say something confident about the wine.'),
 dict(n='The Reporter',st='press',crop=(0.15,0.0,0.75,1.0),g=1.05,job='You are always on the story. Write down the best thing anyone says tonight.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,234,220)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[24,28,34]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def pad(p,x,y,s=1.):
    """a little reporter's notepad, for scores"""
    p.draw(lambda d:d.rectangle((x-16*s,y-22*s,x+16*s,y+22*s),outline=255,width=3),INK,1.)
    p.lines([(x-10*s,y-8*s,x+10*s,y-8*s),(x-10*s,y+2*s,x+10*s,y+2*s),(x-10*s,y+12*s,x+6*s,y+12*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,236,228),6201,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(CREAM,TONER),10,10)
    p.text(1240,440,'THE COUNTRY CLUB','Oswald',220,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,680,'MEMBERS AND THEIR VERY REAL GUESTS','Oswald',90,p.on((200,180,110),TONER),'ms',2000,wt=600)
    p.text(1240,880,'PLEASE SIGN IN UNDER ANY NAME','Oswald',80,p.on((230,120,110),TONER),'ms',2000,wt=600)
    p.photo(S('press'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(GREEN,TONER),6,6)
    p.text(1240,2600,'CLUB LUNCH','Oswald',120,p.on(GREEN,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Lunch at the club.','Someone else is paying.','Fletch tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,242,230),6203,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'CLUB LUNCH MENU','Oswald',200,p.on(CREAM,TONER),'ms',2200,wt=600)
    p.text(1240,560,'PLEASE CHARGE IT TO SOMEONE ELSE\'S ACCOUNT','Oswald',74,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('gail'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('THE TERRACE','Shrimp cocktail'),('THE BEACH','Fish bites with lime mayo'),('THE GRILL','Steak sandwiches'),('THE GRILL','Cobb salad'),('THE BAR','Hot fudge sundaes'),('THE BAR','Bloody Marys')]
    for i,(a,b) in enumerate(L):
        y=1500+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(GREEN,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(218,214,198),2)
    p.text(1240,2560,'ALL ITEMS SIGNED FOR, BY SOMEBODY','Oswald',76,p.on(NAVY,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Ask the waiter for the member number. Any number.',font='GochiHand',size=80,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):pad(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(220,228,236),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'PRESS PASS','Oswald',34,p.on(NAVY,TONER),'ls',700,wt=600);p.text(CW-70,110,'NO. '+str(85+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'REAL NAME: ON REQUEST','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your cover story','BarlowCondensed-Bold',50,p.on(CREAM,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Off the record. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
COVERS=['A pilot on a day off','A tennis coach','A visiting surgeon','A health inspector','A famous chef','A lost tourist','A golf pro','A plumber','A museum guide','A lifeguard']
def card(p,n):
    c1=(GREEN,NAVY)[n];c2=(NAVY,GREEN)[n]
    p.text(90,240,'Alias','Oswald',150,c1,'ls',1480,wt=600)
    p.text(90,360,'STAY IN CHARACTER OR GET CAUGHT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a cover story from the list without saying it, and make up a fake name to go with it. The table gets five questions to work out who you are pretending to be. If nobody guesses, you score a point. Whoever guesses right scores the point instead.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'COVER STORIES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(COVERS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',700)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'NOTEPADS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,150,140),2)
        for q in range(5):pad(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points signs for the bill. Under their real name.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['fletch','gail','patient','scrubs','scrubs','press'];ICR=[(.25,0,.8,1),(.3,0,.75,1),(.35,0,.9,1),(.5,0,1,1),(.05,0,.55,1),(.1,0,.8,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(246,242,230),6240+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'GUEST PASS','Oswald',90,CREAM,'ms',960,wt=600)
    p.text(80,320,'LOCKER '+str(11+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'MEMBERS ONLY','CourierPrime-Bold',40,RED,'rs',500)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the club: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GREEN,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Fletch, with dinner. Come in disguise.','BarlowCondensed-Medium',40,NAVY,'ms',940)
    return p
TABLE=(24,40,32);ORDER="shrimp cocktail|fish bites|steak sandwiches|cobb salad|sundaes|bloody marys"
META={'host':'the head waiter at a very fancy country club','door':('Door sign: the country club','A members only club sign with a still of the reporter holding up his press passes from the film. Please sign in under any name.'),'show':('Club lunch menu','A country club lunch menu with the night\'s dishes charged to someone else'),'place':('Press pass place cards','Six press passes with a photo, and a cover story job on the back'),'game':('Alias','Pick a secret cover story and a fake name, and the table gets five questions to catch you, then notepads for the food'),'whole':'The Fletch kit laid out flat: a country club door sign, the club lunch menu, press pass place cards, an alias game card and a guest pass invite','inside':['A country club sign for the door','The club lunch menu','A press pass and a cover story for each guest','An alias card for the table',"A club guest pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
