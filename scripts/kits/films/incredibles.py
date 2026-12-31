"""The Incredibles (2004). A family of superheroes in hiding is pulled back into action when the dad takes a secret job on a faraway island.
Showpiece: the Parr family dinner menu. Door: the Parr house, dinner at six. Place: suit fitting cards with a secret power on the back. Game: grab it, a reaction race for the salt shaker. Invite: a call to action card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Incredibles (2004)";KEY='the-incredibles-2004';PRE='in'
STILLS={
 'bob':(21,),
 'helen':(19,),
 'vi':(50,),
 'dash':(18,),
 'edna':(27,),
 'family':(17,),
 'park':(19,)
}
CREDIT="The Incredibles (2004), Pixar Animation Studios. Still via TMDB.";SHORT='The Incredibles (2004). Still via TMDB.'
INK=(24,20,20);RED=(206,40,34);ORANGE=(240,140,30);TEAL=(40,120,130);CREAM=(246,240,228);DARK=(36,18,18)
S=lambda i:f'in-{i}'
CAST=[dict(n='Bob',st='bob',crop=(0.2,0.0,0.85,0.85),g=1.05,job='You are very strong and a bit stuck in the past. Tell one story about the good old days.'),
 dict(n='Helen',st='helen',crop=(0.62,0.4,0.9,1.0),g=1.05,job='You keep the family together. Stretch to pass whatever anyone asks for.'),
 dict(n='Violet',st='vi',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You are quiet but tough. Say nothing for a whole course, then say something brilliant.'),
 dict(n='Dash',st='dash',crop=(0.6,0.25,0.95,0.8),g=1.05,job='You are super fast. Try to finish every course first, but no cheating.'),
 dict(n='Edna',st='edna',crop=(0.58,0.35,0.9,1.0),g=1.05,job='You design for heroes. Give everyone at the table a quick style review.'),
 dict(n='The Family',st='family',crop=(0.3,0.3,0.72,0.8),g=1.05,job='You work as a team. Get everyone to raise a glass together.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,230,216)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[24,20,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def bolt(p,x,y,s=1.):
    """a little lightning bolt, for scores"""
    P=[(x+6*s,y-26*s),(x-14*s,y+2*s),(x-1*s,y+2*s),(x-8*s,y+26*s),(x+14*s,y-4*s),(x+1*s,y-4*s)]
    p.lines([P[i]+P[(i+1)%len(P)] for i in range(len(P))],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (238,222,206),4401,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(ORANGE,TONER),10,10)
    p.text(1240,460,'THE PARR HOUSE','Oswald',230,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'METROVILLE. DINNER IS AT SIX','Oswald',96,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.text(1240,900,'NO SUPER POWERS AT THE TABLE','Oswald',80,p.on(RED,TONER),'ms',2000,wt=600)
    p.photo(S('family'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'SUPER FAMILY DINNER','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Expect a little chaos at the table.','Secret identities welcome.','The Incredibles tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,236,224),4403,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'FAMILY DINNER','Oswald',200,p.on(ORANGE,TONER),'ms',2200,wt=600)
    p.text(1240,560,'EVERYONE SITS DOWN. EVERYONE TALKS. NOBODY FLIES','Oswald',68,p.on(TEAL,TONER),'ms',2200,wt=600)
    p.photo(S('park'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('STARTER','Flaming cheese corn puffs'),('STARTER','Frozen grapes'),('STARTER','Island coconut shrimp'),('MAIN','Family meatloaf'),('MAIN','Island steak dinner'),('DESSERT','Chocolate cake'),('DRINK','Frozen mint lemonade slush')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',58,p.on(RED,TONER),'ls',420);p.text(700,y,b,'BarlowCondensed-Medium',84,INK,'ls',1500)
        p.lines([(260,y+30,2220,y+30)],(216,206,194),2)
    p.text(1240,2560,'NO RUNNING FROM THE TABLE. YES, YOU','Oswald',74,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Whoever breaks the table buys the next one.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):bolt(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(244,214,190),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'SUIT FITTING','Oswald',34,p.on(RED,TONER),'ls',700,wt=600);p.text(CW-70,110,'NO. '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'SUIT: READY BY DESSERT','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your secret power','BarlowCondensed-Bold',50,p.on(ORANGE,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Secret identity. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
CALLS=['Go','Grab','Now','Super','Dinner','Gravy','Grapes','Garlic','Goal','Gone']
def card(p,n):
    c1=(RED,TEAL)[n];c2=(TEAL,RED)[n]
    p.text(90,240,'Grab it!','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'SUPER SPEED, SUPER REFLEXES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Put the salt shaker, or anything soft and safe, in the middle of the table. Everyone puts both hands flat on the table. The caller says random words from the list below. When they say GO, grab it. First one to grab it scores. Grab on any other word and you lose a point. The winner becomes the caller.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,"CALLER'S WORDS",'Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CALLS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BOLTS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(164,154,146),2)
        for q in range(5):bolt(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Slowest hands do the dishes, at normal speed.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['bob','helen','vi','dash','edna','family'];ICR=[(.15,0,.9,.9),(.58,.35,.95,1),(.15,0,.8,1),(.55,.2,1,.85),(.55,.3,.95,1),(.2,.2,.8,.9)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(244,236,224),4440+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'CALL TO ACTION','Oswald',84,ORANGE,'ms',960,wt=600)
    p.text(80,320,'HERO '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'METROVILLE','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'HERO','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'MISSION','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the mission: '+CAST[k]['n'],'BarlowCondensed-Medium',42,TEAL,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Incredibles, with dinner. Suits optional.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(48,24,22);ORDER="corn puffs|frozen grapes|coconut shrimp|meatloaf|steak dinner|chocolate cake|mint lemonade slush"
META={'host':'the parents at the Parr house','door':('Door sign: the Parr house','A dark Parr house sign with a still of the super family on a city street from the film. Dinner is at six.'),'show':('The family dinner menu','A family dinner menu with the night\'s dishes, and a rule that nobody flies'),'place':('Suit fitting place cards','Six suit fitting cards with a photo, and a secret power on the back'),'game':('Grab it!','A reaction race to grab the salt shaker when the caller says go, then bolts for the food'),'whole':'The Incredibles kit laid out flat: a Parr house door sign, the family dinner menu, suit fitting place cards, a grab it game card and a call to action invite','inside':['A Parr house sign for the door','The family dinner menu','A suit fitting card and a secret power for each guest','A grab it card for the table',"A call to action card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
