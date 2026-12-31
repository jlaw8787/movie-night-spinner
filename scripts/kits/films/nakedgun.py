"""The Naked Gun (1988). A clumsy but very serious police lieutenant tries to stop a plot at a big baseball game, and never once cracks a smile.
Showpiece: the ballpark concession stand menu. Door: Police Squad headquarters. Place: Police Squad badge IDs. Game: straight face, keep a deadpan while others try to make you laugh. Invite: a ballpark ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Naked Gun: From the Files of Police Squad! (1988)";KEY='the-naked-gun-from-the-files-of-police-squad-1988';PRE='ng'
STILLS={
 'frank':(26,),
 'jane':(48,),
 'pair':(27,),
 'ludwig':(44,),
 'park':(22,),
 'stake':(8,)
}
CREDIT="The Naked Gun (1988), Paramount Pictures. Still via TMDB.";SHORT='The Naked Gun (1988). Still via TMDB.'
INK=(22,22,26);RED=(196,30,40);BLUE=(24,60,130);CREAM=(248,244,232);GRASS=(60,130,60);GOLD=(220,170,50)
S=lambda i:f'ng-{i}'
CAST=[dict(n='Frank Drebin',st='frank',crop=(0.2,0.0,0.85,0.9),g=1.05,job='You are very serious. Say everything tonight with a totally straight face, even the silly stuff.'),
 dict(n='Jane',st='jane',crop=(0.4,0.0,0.95,1.0),g=1.05,job='You are a great host. Make sure every guest gets a proper welcome and a drink in hand.'),
 dict(n='Ed Hocken',st='pair',crop=(0.15,0.05,0.55,1.0),g=1.05,job='You are the steady partner. Back up every story someone tells tonight, even the ones you were not there for.'),
 dict(n='Vincent Ludwig',st='ludwig',crop=(0.22,0.05,0.62,1.0),g=1.05,job='You are polished and charming. Make one very grand toast tonight, the longer the better.'),
 dict(n='The Ballpark',st='park',crop=(0.15,0.0,0.95,1.0),g=1.05,job='You love a crowd. Lead a stretch at the table halfway through dinner, everyone on their feet.'),
 dict(n='The Stakeout',st='stake',crop=(0.15,0.0,0.85,1.0),g=1.1,job='You watch and wait. Quietly keep track of who eats the most, and announce it at the end.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,240,226)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,22,26]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def ball(p,x,y,s=1.):
    """a baseball, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-20*s,x+20*s,y+20*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-30*s,y-18*s,x-2*s,y+18*s),-60,60,fill=255,width=2),INK,1.)
    p.draw(lambda d:d.arc((x+2*s,y-18*s,x+30*s,y+18*s),120,240,fill=255,width=2),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (232,230,224),2901,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,BLUE,10);p.box(150,190,2330,1010,p.on(GOLD,TONER),6,8)
    p.text(1240,440,'POLICE SQUAD','Bevan',220,p.on(CREAM,TONER),'ms',2000)
    p.text(1240,680,'HEADQUARTERS, SECOND FLOOR','Oswald',100,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.text(1240,880,'PLEASE WIPE YOUR FEET. AND YOUR FACE','Oswald',76,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.photo(S('pair'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'GAME NIGHT TONIGHT','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Ballpark food. Straight faces only.','Please make your way to the table.','The Naked Gun tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,242,230),2903,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:
        p.block(0,0,2480,420,BLUE,0)
        for i in range(0,2480,120):p.block(i,420,i+60,470,RED,0);p.block(i+60,420,i+120,470,CREAM,0)
    p.text(1240,300,'CONCESSION STAND','Bevan',150,p.on(CREAM,TONER),'ms',2200)
    p.text(1240,580,'HOT FOOD BETWEEN EVERY INNING','Oswald',80,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('park'),(.0,0,1,1),1060,600,1240,1050,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Roasted peanuts','.50'),('Hot dogs','1.25'),('Chilli dogs','1.75'),('Roast beef and popovers','4.95'),('Malt and fudge ice cream cups','.95'),('Frozen lemonade','.75')]
    for i,(a,b) in enumerate(L):
        y=1520+i*150;p.text(260,y,a,'BarlowCondensed-Medium',86,INK,'ls',1600);p.text(2220,y,b,'Oswald',86,p.on(BLUE,TONER),'rs',300,wt=600)
        p.lines([(260,y+30,2220,y+30)],(220,214,200),2)
    p.text(1240,2530,'PLEASE STAND FOR THE ANTHEM. SIT FOR THE HOT DOGS','Oswald',66,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2780,'Peanuts thrown at the umpire will not be refunded.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(7):ball(p,520+i*240,3150,2.2)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,224,240),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'POLICE SQUAD ID','Oswald',34,p.on(BLUE,TONER),'ls',600,wt=600);p.text(CW-70,110,'BADGE '+str(88+k*11),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'ON DUTY TONIGHT','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,BLUE,0)
    p.text(60,86,'Your assignment','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep a straight face. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
LINES=['Read a recipe like it is breaking news','Describe your shoes like a crime scene','Announce the weather like a royal visit','Explain how to boil an egg like a heist','Give a speech about the salt shaker','Read the back of a cereal box as a love letter','Report a missing sock to the police','Commentate someone eating like a sports match']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Straight face','Bevan',140,c1,'ls',1480)
    p.text(90,360,'ONE SPEAKER. EVERYONE ELSE TRIES NOT TO LAUGH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns as the speaker. Pick a line from the list and perform it for thirty seconds with a totally straight, serious face. Everyone who laughs gives the speaker a point. If the speaker laughs first, everyone else gets a point instead.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,800,'PICK ONE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(LINES):p.text(110,880+i*68,t,'BarlowCondensed-Medium',42,INK,'ls',1400)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BASEBALLS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):ball(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points clears the stands: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['frank','jane','pair','ludwig','park','stake'];ICR=[(.15,0,.9,1),(.35,0,1,1),(.1,0,.9,1),(.2,0,.95,1),(.05,0,.95,1),(.1,0,.9,1)];IG=[1.05,1.05,1.05,1.05,1.05,1.1]
def invite(k):
    p=Page(IW,IH,(248,244,232),2940+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,BLUE,0)
    p.text(540,130,'BALLPARK TICKET','Bevan',72,CREAM,'ms',960)
    p.text(80,320,'SECTION '+str(12+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'ADMIT ONE','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'FAN','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'GAME','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in the stands: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Naked Gun, with dinner. Straight faces please.','BarlowCondensed-Medium',38,RED,'ms',940)
    return p
TABLE=(28,40,80);ORDER="peanuts|hot dogs|chilli dogs|roast beef|ice cream cups|lemonade"
META={'host':'the captain at Police Squad headquarters','door':('Door sign: Police Squad headquarters','A navy and gold Police Squad headquarters sign with Ed and Frank at the ballgame from the film. The Naked Gun tonight.'),'show':('The concession stand menu','A ballpark concession stand menu with the night\'s dishes at 1980s prices'),'place':('Police Squad ID place cards','Six Police Squad IDs with the photo and a badge number, and an assignment on the back'),'game':('Straight face','Perform a silly line with a totally serious face while the table tries not to laugh, then baseballs for the food'),'whole':'The Naked Gun kit laid out flat: a Police Squad door sign, the concession stand menu, ID place cards, a straight face game card and a ballpark ticket invite','inside':['A Police Squad sign for the door','The concession stand menu','A Police Squad ID and a secret job for each guest','A straight face card for the table',"A ballpark ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
