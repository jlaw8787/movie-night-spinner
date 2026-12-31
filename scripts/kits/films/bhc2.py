"""Beverly Hills Cop II (1987). A Detroit detective comes back to Beverly Hills and talks his way into every party, office and club in town.
Showpiece: the mansion party menu. Door: the mansion guest list gate. Place: fake business cards. Game: talk your way in. Invite: a party wristband pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Beverly Hills Cop II (1987)";KEY='beverly-hills-cop-ii-1987';PRE='bc'
STILLS={
 'axel':(10,),
 'trio':(3,),
 'pool':(37,),
 'car':(21,),
 'club':(9,)
}
CREDIT="Beverly Hills Cop II (1987), Paramount Pictures. Still via TMDB.";SHORT='Beverly Hills Cop II (1987). Still via TMDB.'
INK=(22,20,24);SUN=(240,110,40);PINK=(232,80,120);CREAM=(250,244,230);TEAL=(30,150,160);NAVY=(26,34,64)
S=lambda i:f'bc-{i}'
CAST=[dict(n='Axel',st='axel',crop=(0.22,0.0,0.78,0.72),g=1.05,job='You can talk your way into anything. Once tonight, convince someone to swap their dessert with yours.'),
 dict(n='Billy Rosewood',st='trio',crop=(0.06,0.0,0.4,0.9),g=1.05,job='You are keen and a bit too excited. Cheer loudly for every dish that comes out of the kitchen.'),
 dict(n='Taggart',st='trio',crop=(0.35,0.0,0.62,0.9),g=1.05,job='You have seen it all and you are tired. Sigh at every bad joke tonight, then laugh anyway.'),
 dict(n='The Pool',st='pool',crop=(0.15,0.0,0.9,1.0),g=1.05,job='You are pure relaxation. Remind the table to slow down, sit back and enjoy the meal.'),
 dict(n='The Convertible',st='car',crop=(0.1,0.0,0.75,1.0),g=1.05,job='You love a quick getaway. Be first to offer someone a lift home tonight.'),
 dict(n='The Nightclub',st='club',crop=(0.0,0.0,0.6,1.0),g=1.05,job='You keep the night going. Choose the music for dinner and change the song once, for the better.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(248,238,222)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,20,24]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def palm(p,x,y,s=1.):
    """a little sun, for scores"""
    import math
    p.draw(lambda d:d.ellipse((x-14*s,y-14*s,x+14*s,y+14*s),outline=255,width=3),INK,1.)
    p.lines([(x+20*s*math.cos(math.radians(a)),y+20*s*math.sin(math.radians(a)),x+28*s*math.cos(math.radians(a)),y+28*s*math.sin(math.radians(a))) for a in range(0,360,45)],INK,3)
def sunset(p,y0,y1):
    if p.low:return
    cols=[(250,190,70),(246,150,60),(240,110,60),(228,80,90),(190,60,110)]
    h=(y1-y0)/len(cols)
    for i,c in enumerate(cols):p.block(0,int(y0+i*h),2480,int(y0+(i+1)*h)+1,c,0)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (246,236,220),2501,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    sunset(p,0,1100)
    p.block(260,180,2220,980,CREAM,30);p.box(260,180,2220,980,p.on(NAVY,TONER),6,30)
    p.text(1240,420,'PRIVATE PARTY','PlayfairSC-Black',170,p.on(NAVY,TONER),'ms',1800)
    p.text(1240,640,'GUEST LIST ONLY','Oswald',110,p.on(PINK,TONER),'ms',1800,wt=600)
    p.text(1240,840,'NAMES CHECKED AT THE GATE','Oswald',80,INK,'ms',1800,wt=600)
    p.photo(S('trio'),(.0,.0,1,1),1700,956,1240,1760,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(TEAL,TONER),6,6)
    p.text(1240,2600,'NOT ON THE LIST?','Oswald',120,p.on(TEAL,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Try talking your way in.','Dress code: anything with sleeves.','Beverly Hills Cop II tonight.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (250,244,232),2503,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    sunset(p,0,420)
    p.text(1240,280,'THE MANSION PARTY','PlayfairSC-Black',140,p.on(CREAM,TONER),'ms',2200)
    p.text(1240,540,'POOLSIDE MENU, SERVED ALL NIGHT','Oswald',80,p.on(PINK,TONER),'ms',2200,wt=600)
    p.photo(S('pool'),(.0,0,1,1),1060,600,1240,1020,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Canapes','Bacon and gruyere quiches'),('Canapes','Beverly Hills crudites'),('From Detroit','Pierogi'),('Mains','Rib eye with peppercorn sauce and corn'),('Mains','Club sandwich and fries'),('Dessert','The big banana split'),('Bar','Tequila sunrise')]
    for i,(a,b) in enumerate(L):
        y=1460+i*140;p.text(260,y,a.upper(),'Oswald',54,p.on(TEAL,TONER),'ls',480,wt=600);p.text(760,y,b,'BarlowCondensed-Medium',80,INK,'ls',1500)
        p.lines([(260,y+30,2220,y+30)],(220,210,196),2)
    p.text(1240,2540,'GUESTS ONLY. GATECRASHERS WILL BE FED ANYWAY','Oswald',70,p.on(PINK,TONER),'ms',2000,wt=600)
    p.hand(1240,2780,'Ask for the house special. Nobody knows what it is.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):palm(p,520+i*290,3150,3.0)
    return p.out('show-black' if low else 'show')
JOB=['Pool cleaner','Pizza inspector','Celebrity hairdresser','Tennis coach','Movie producer','Health inspector']
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(252,226,206),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'BUSINESS CARD','Oswald',34,p.on(PINK,TONER),'ls',600,wt=600);p.text(CW-70,110,'TOTALLY REAL','CourierPrime-Bold',26,INK,'rs',300)
    p.text(470,410,JOB[k].upper()+', BEVERLY HILLS','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,NAVY,0)
    p.text(60,86,'Your cover','BarlowCondensed-Bold',50,p.on(SUN,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep a straight face. Tell nobody.','BarlowCondensed-Medium',34,p.on(PINK,TONER),'ls',1060)
WHO=['A famous chef','A pool cleaner','A lost tourist','A building inspector','A long lost cousin','A movie producer','A pizza delivery driver','A celebrity hairdresser','A new neighbour','A tennis coach']
def card(p,n):
    c1=(PINK,TEAL)[n];c2=(TEAL,PINK)[n]
    p.text(90,240,'Talk your way in','PlayfairSC-Black',110,c1,'ls',1480)
    p.text(90,360,'ONE DOORMAN. EVERYONE ELSE IS NOT ON THE LIST','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick an identity from the list and tell the doorman why you have to be let in, in thirty seconds. The doorman says IN or OUT. Then the table votes on the best story. One point for getting in, one point for each vote. Swap doorman and go again.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'WHO ARE YOU TONIGHT?','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(WHO):
        x=110+(i%2)*740;y=920+(i//2)*95
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SUNS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):palm(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points works the door: clearing the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['axel','trio','trio','pool','car','club'];ICR=[(.15,0,.85,.85),(0,0,.45,1),(.3,0,.7,1),(.1,0,.9,1),(0,0,.8,1),(0,0,.8,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(250,244,232),2540+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,PINK,0)
    p.text(540,130,'GUEST PASS','PlayfairSC-Black',80,CREAM,'ms',960)
    p.text(80,320,'PASS NO. '+str(87+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'ALL AREAS','CourierPrime-Bold',40,TEAL,'rs',400)
    p.text(80,450,'NAME','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PARTY','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the list: '+CAST[k]['n'],'BarlowCondensed-Medium',42,TEAL,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Beverly Hills Cop II, with dinner. You are on the list.','BarlowCondensed-Medium',38,PINK,'ms',940)
    return p
TABLE=(60,30,40);ORDER="quiches|crudites|pierogi|rib eye|club sandwich|banana split|tequila sunrise"
META={'host':'the doorman with the guest list','door':('Door sign: the private party gate','A sunset private party sign, guest list only, with Rosewood, Taggart and Axel from the film. Beverly Hills Cop II tonight.'),'show':('The mansion party menu','A sunset poolside party menu with the night\'s dishes, from quiches to a tequila sunrise'),'place':('Fake business card place cards','Six totally real business cards with the photo and a made up Beverly Hills job, and a cover story on the back'),'game':('Talk your way in','Each player picks a fake identity and has thirty seconds to talk past the doorman, then suns for the food'),'whole':'The Beverly Hills Cop II kit laid out flat: a private party door sign, the mansion party menu, fake business card place cards, a talk your way in game card and a guest pass invite','inside':['A private party sign for the door','The mansion party menu','A fake business card and a secret job for each guest','A talk your way in card for the table',"A guest pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
