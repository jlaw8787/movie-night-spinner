"""Beverly Hills Cop II (1987). A Detroit detective comes back to Beverly Hills and talks his way into every party, office and club in town.
Showpiece: the builders' blueprint, after Axel tells them the house has no right angles. Door: work stopped, inspection in progress. Place: a hi-vis site visitor vest. Game: talk your way in. Invite: a letter from the Alphabet Bandit."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Beverly Hills Cop II (1987)";KEY='beverly-hills-cop-ii-1987';PRE='bh'
STILLS={'axel':(10,),'trio':(22,),'pool':(37,),'car':(17,),'club':(9,)
}
CREDIT="Beverly Hills Cop II (1987), Paramount Pictures. Still via TMDB.";SHORT='Beverly Hills Cop II (1987). Still via TMDB.'
INK=(22,20,24);SUN=(240,110,40);PINK=(232,80,120);CREAM=(250,244,230);TEAL=(30,150,160);NAVY=(26,34,64)
S=lambda i:f'bh-{i}'
LIME=(208,228,62);PRINT=(26,66,132);CHALK=(236,243,250);MARK=(255,92,76);YELLOW=(248,196,40);GREY=(206,210,212)
CAST=[dict(n='Axel',st='axel',f=(.46,.36,.72),job='You can talk your way into anything. Once tonight, convince someone to swap their dessert with yours.'),
 dict(n='Billy Rosewood',st='trio',f=(.63,.29,.5),job='You are keen and a bit too excited. Cheer loudly for every dish that comes out of the kitchen.'),
 dict(n='Taggart',st='trio',f=(.85,.3,.5),job='You have seen it all and you are tired. Sigh at every bad joke tonight, then laugh anyway.'),
 dict(n='The Pool',st='pool',f=(.5,.45,.8),job='You are pure relaxation. Remind the table to slow down, sit back and enjoy the meal.'),
 dict(n='The Convertible',st='car',f=(.27,.62,.74),job='You love a quick getaway. Be first to offer someone a lift home tonight.'),
 dict(n='The Nightclub',st='club',f=(.77,.42,.84),job='You keep the night going. Choose the music for dinner and change the song once, for the better.')]
stock=lambda k:LIME
NAME=dict(x=80,y=320,w=560,s=118)
FIELDS=dict(guest=dict(x=540,y=1300,w=800,s=116,f='felt',rot=-1,col=[22,20,24],a='m'),host=dict(x=330,y=1470,w=600,s=78),day=dict(x=330,y=1590,w=340,s=78),time=dict(x=800,y=1590,w=200,s=78))
GSTOCK=[CREAM,(248,238,222)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def palm(p,x,y,s=1.):
    """a little sun, for scores"""
    import math
    p.draw(lambda d:d.ellipse((x-14*s,y-14*s,x+14*s,y+14*s),outline=255,width=3),INK,1.)
    p.lines([(x+20*s*math.cos(math.radians(a)),y+20*s*math.sin(math.radians(a)),x+28*s*math.cos(math.radians(a)),y+28*s*math.sin(math.radians(a))) for a in range(0,360,45)],INK,3)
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
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):palm(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points works the door: clearing the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,YELLOW,2601,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.draw(lambda d:(hazard(d,0,0,2480,190,150),hazard(d,0,3318,2480,3508,150)),INK,1.)
    p.text(1240,640,'WORK STOPPED','SairaStencilOne',330,INK,'ms',2200);p.text(1240,830,'INSPECTION IN PROGRESS','Oswald',150,INK,'ms',2100,wt=600,sp=6)
    p.photo(S('pool'),(0,.03,1,.97),2040,1090,1240,1550,-1.2,1.05,border=46,tapes=((-.92,-1,-28),(.92,-1,26)))
    p.hand(1240,2310,'the inspector, inspecting',size=150,col=BIRO,seed=4,a='m')
    for i,t in enumerate(('Crew: take the week off, full pay.','Guests: straight through to the kitchen.','Owners: he said you said it was fine.')):p.text(1240,2540+i*160,t,'BarlowCondensed-Medium',128,INK,'ms',2100)
    p.text(1240,3160,'BEVERLY HILLS COP II TONIGHT, WITH DINNER','Oswald',104,INK,'ms',2150,wt=600)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,PRINT,2603,low,tex='Paper006',amt=.9,folds=(1170,2340));p.CREDIT=CREDIT;W=p.on(CHALK)
    if not p.low:p.lines([(x,0,x,3508) for x in range(80,2480,80)]+[(0,y,2480,y) for y in range(80,3508,80)],(48,90,158),2)
    p.box(100,100,2380,3408,W,8);p.text(170,270,'PRIVATE RESIDENCE, BEVERLY HILLS','Oswald',104,W,'ls',1700,wt=500,sp=4);p.text(170,350,'GROUND FLOOR. SQUARE, AS DRAWN','ShareTechMono',54,W,'ls',1500);p.text(2310,270,'A-1','Oswald',150,W,'rs',wt=600)
    X0_,Y0_,X1_,Y1_=260,520,2220,2330
    walls=[(X0_,Y0_,X1_,Y0_),(X1_,Y0_,X1_,Y1_),(X0_,Y1_,X1_,Y1_),(X0_,Y0_,X0_,Y1_),(1240,Y0_,1240,860),(1240,1080,1240,Y1_),(X0_,1360,560,1360),(780,1360,1240,1360),(1240,1240,1700,1240),(1920,1240,X1_,1240)]
    p.lines(walls,W,26);
    if not p.low:p.lines(walls,PRINT,12)
    for x,y,a,b in((1240,860,90,180),(560,1360,270,360)):p.draw(lambda d:d.arc((x-220,y-220 if (x,y)!=(1240,860) else y,x+220,y+220 if (x,y)!=(1240,860) else y+440),a,b,fill=255,width=4),W)
    for x,y,t,s in((750,900,'LIVING ROOM','for the party'),(1740,850,'KITCHEN','busy, stay out'),(1740,1390,'DINING ROOM','you are here'),(750,1800,'MASTER SUITE','his, for the week')):p.text(x,y,t,'ShareTechMono',74,W,'ms');p.text(x,y+66,s,'ShareTechMono',46,W,'ms')
    p.box(1420,1600,2060,2160,W,6);p.box(1444,1624,2036,2136,W,3);p.text(1740,1850,'POOL','ShareTechMono',96,W,'ms');p.text(1740,1920,'heated','ShareTechMono',46,W,'ms')
    p.lines([(X0_,2420,X1_,2420),(X0_,2395,X0_,2445),(X1_,2395,X1_,2445)],W,4);
    p.text(1240,2476,"98'-0\"",'ShareTechMono',50,W,'ms')
    # what the inspector did to it, in marker
    R=lambda x,y,r,k:p.draw(lambda d:[d.ellipse((x-r+j*6,y-r*.86+j*4,x+r-j*5,y+r*.9-j*6),outline=255,width=12) for j in(0,1)],MARK)
    for k,(x,y) in enumerate(((X0_,Y0_),(X1_,Y0_),(X1_,Y1_),(X0_,Y1_),(1240,1240),(1240,1360))):R(x,y,96,k)
    t=np.linspace(0,2*np.pi,140);path(p,np.c_[1240+1010*np.cos(t)*(1+.045*np.sin(5*t)),1425+930*np.sin(t)*(1+.05*np.cos(4*t))],MARK,16)
    p.hand(1240,1160,'no right angles!',font='PermanentMarker',size=250,col=MARK,rot=6,seed=5,a='m',w=1760)
    [p.hand(975,y,t,font='PermanentMarker',size=94,col=MARK,rot=3,seed=8,a='m') for y,t in((2050,'make it'),(2150,'all round'))]
    p.photo(S('trio'),(0,0,1,.95),980,520,690,2930,-2,1.08,border=30,tapes=((0,-1,3),))
    p.box(1320,2590,2300,3330,W,6);p.lines([(1320,y,2300,y) for y in(2740,2900,3060,3200)],W,3)
    for y,a,b in((2690,'CHANGES','every single corner'),(2850,'SIGNED','A. Foley, inspector'),(3010,'BADGE','left it in the car'),(3150,'OWNER TOLD','not yet')):p.text(1350,y,a,'ShareTechMono',42,W,'ls');p.hand(1610,y+12,b,size=116,col=W,seed=y,w=670)
    p.text(1810,3285,'Dinner is not affected.','BarlowCondensed-Medium',66,W,'ms',900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.block(0,34,CW,84,GREY,0,1.);p.block(0,F-84,CW,F-34,GREY,0,1.)
    p.cut(S(c['st']),face(c['f']),370,370,930,F//2,lambda d,w,h:d.rounded_rectangle((0,0,w,h),30,fill=255),0,1.08);p.box(745,F//2-185,1115,F//2+185,INK,8,18)
    p.text(76,168,'SITE VISITOR','SairaStencilOne',78,INK,'ls',620);p.block(64,196,690,362,WHITE,10,1.);p.box(64,196,690,362,INK,4,10)
    p.text(76,436,c['n'].upper(),'Oswald',60,INK,'ls',610,wt=600)
def back(p,k,c):
    p.block(0,0,CW,F,WHITE,0,1.,0);p.block(0,0,CW,120,(236,104,40),0);p.text(60,90,'Your cover story','SairaStencilOne',72,p.on(WHITE),'ls',700);p.text(1120,90,c['n'],'Oswald',46,p.on(WHITE),'rs',380,wt=600)
    job(p,c,60,170,1060,62,'BarlowCondensed-Medium',lead=1.24);p.text(60,505,'Act like you own the place.','Oswald',44,p.on((200,70,20)),'ls',1060,wt=500)
CODE='A1 9K 44 QX 07 B7 2M 81 ZC 30 5T 66 LL 18 R4 93'.split()
MEAN=['arrive hungry','bring an excuse','come as you are','dinner, then the film','eat first','film after dessert']
def invite(k):
    p=Page(IW,IH,(247,242,228),2640+k,tex='Paper006',amt=.6);p.CREDIT=SHORT;L='ABCDEF'[k];C=(200,40,34)
    p.lines([(0,640,IW,644)],(214,206,188),4)
    p.text(540,140,'ANOTHER LETTER FROM THE ALPHABET BANDIT','Oswald',44,INK,'ms',960,wt=600)
    p.text(270,870,L,'SairaStencilOne',860,C,'ms',480)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],470/560),470,560,775,560,(2,-2,1.6,-1.8,2.2,-1.5)[k],1.08,border=20,tapes=((.84,-.98,38),))
    r=np.random.default_rng(k+3);p.text(540,975,'  '.join(r.permutation(CODE)[:8]),'CourierPrime-Bold',44,INK,'ms',960);p.text(540,1032,'  '.join(r.permutation(CODE)[:8]),'CourierPrime-Bold',44,INK,'ms',960)
    p.hand(540,1160,f'{L} is for {MEAN[k]}',size=108,col=C,seed=k+2,a='m',w=940)
    p.lines([(120,1326,960,1326)],INK,3)
    for y,s in((1470,'HOST'),(1590,'WHEN')):p.text(90,y,s,'Oswald',48,INK,'ls',wt=600);p.lines([(330,y+18,1000,y+18)],INK,3)
    p.text(540,1735,'Beverly Hills Cop II, with dinner','Oswald',56,C,'ms',940,wt=600);p.text(540,1820,'In on it with '+the(c_['n']) if (c_:=CAST[k]) else '','BarlowCondensed-Medium',50,INK,'ms',940);return p
TABLE=(60,30,40);ORDER="quiches|crudites|pierogi|rib eye|club sandwich|banana split|tequila sunrise"
META={'host':'the building inspector who changed the plans','door':('Door sign: work stopped','A yellow building site sign, work stopped for an inspection, over a still of Axel floating in the pool. Beverly Hills Cop II tonight.'),'show':('The blueprint with no right angles','The builders\' blueprint for the Beverly Hills house, with every corner circled in red marker and a note that says no right angles'),'place':('Site visitor place cards','Six hi-vis site visitor vests with a photo, and a cover story on the back'),'game':('Talk your way in','Each player picks a fake identity and has thirty seconds to talk past the doorman, then suns for the food'),'whole':'The Beverly Hills Cop II kit laid out flat: a work stopped door sign, a blueprint covered in red marker, hi-vis site visitor place cards, a talk your way in game card and a letter from the Alphabet Bandit','inside':['A work stopped sign for the door','The blueprint with no right angles','A site visitor vest and a cover story for each guest','A talk your way in card for the table',"An Alphabet Bandit letter for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
