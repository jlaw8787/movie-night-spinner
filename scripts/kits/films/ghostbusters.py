"""Ghostbusters (1984). One hotel, one ghost, one very large bill.
Showpiece: the invoice to the Sedgewick, with the hotel's answer. Door: there is only dinner. Place: containment tags. Game: the ESP test. Invite: a small ad."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Ghostbusters (1984)';KEY='ghostbusters-1984';PRE='ghost'
CREDIT='Ghostbusters (1984), Columbia Pictures. Still via TMDB.';SHORT='Ghostbusters (1984). Still via TMDB.'
RD=(196,30,34);SL=(120,184,56);YE=(250,204,44);NAVY=(24,34,72);INK=(28,28,32);PINK=(252,222,222)
S=lambda i:f'ghost-{i}'
CAST=[dict(n='Venkman',st=89,crop=(.18,.0,.86,1),g=1.15,job='You have no idea what is going on. Answer every question tonight as if you do.'),
 dict(n='Ray',st=87,crop=(.42,.03,.92,.88),g=1.05,job='Everything is amazing. Explain one dish like you have just discovered it. Use your hands.'),
 dict(n='Egon',st=35,crop=(.30,.02,.70,.94),g=1.15,job='Take readings. Hold your phone near three people, look worried and write something down.'),
 dict(n='Winston',st=22,crop=(.68,.02,1,.62),g=1.1,job='If the food is good you will believe anything. Agree with everyone who offers you some.'),
 dict(n='Slimer',st=84,crop=(.12,.08,.72,.98),g=1.35,job='Eat first, talk later. Get the first bite of a dish before anyone can stop you.'),
 dict(n='Stay Puft',st=21,crop=(.14,.0,.82,1),g=1.05,job='Somebody thought of you by accident. Smile. Say nothing. Walk slowly to the kitchen and back.')]
stock=lambda k:(248,246,238)
TAG=[YE,(236,120,44),(110,176,206),(188,196,204),(150,204,84),(246,190,204)]
NAME=dict(x=640,y=286,w=440,s=124)
GSTOCK=[(246,244,234),(220,238,206)]
DISH=dict(x=110,y=(2112,2206),w=870,s=46)
FIELDS=dict(guest=dict(x=250,y=1010,w=720,s=150,f='felt',rot=1,col=[26,25,30]),day=dict(x=250,y=1640,w=380,s=100),time=dict(x=770,y=1640,w=200,s=100),host=dict(x=250,y=1762,w=720,s=100))
def door(low):
    p=Page(2480,3508,(28,28,34),14,low);p.CREDIT=CREDIT;W_=p.on(WHITE)
    p.bleed(S(80),(.0,.0,1,1),0,0,2480,1420,1.25)
    if low:p.lines([(0,1420,2480,1420),(0,1530,2480,1530)],TONER,6)
    else:p.block(0,1420,2480,1530,YE)
    p.draw(lambda d:hazard(d,0,1424,2480,1526,90),INK)
    p.text(1240,1880,'THERE IS NO','Righteous',300,W_,'ms',2000,sp=6);p.text(1240,2180,'HOST','Righteous',330,W_,'ms',2000,sp=10)
    p.text(1240,2560,'ONLY','Righteous',300,p.on((168,226,92)),'ms',2000,sp=10);p.text(1240,2960,'DINNER','Righteous',480,p.on((168,226,92)),'ms',2200,sp=6)
    p.lines([(200,3080,2280,3080)],WHITE,8)
    p.text(1240,3240,'GHOSTBUSTERS TONIGHT, WITH DINNER','Oswald',140,W_,'ms',2080,600,4);p.text(1240,3370,'Please do not check the fridge.','CourierPrime-Regular',76,W_,'ms',2000)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,228,226),26,low,folds=(1754,));p.CREDIT=CREDIT;L,R=190,2290
    p.text(L,330,'GHOSTBUSTERS','Righteous',250,RD,'ls',1380,sp=2);p.text(L,430,'PARANORMAL INVESTIGATIONS AND ELIMINATIONS','Oswald',60,INK,'ls',1500,600,2)
    p.text(R,260,'INVOICE','Righteous',170,INK,'rs',580);p.text(R,350,'No. 00001','CourierPrime-Bold',64,RD,'rs');p.text(R,430,'our first real one','Oswald',48,INK,'rs',wt=500)
    y=500;p.box(L,y,R,y+300,INK,6);p.lines([(1240,y,1240,y+300),(L,y+150,R,y+150)],INK,4)
    for x,yy,a,b in((L,y,'BILL TO','The Sedgewick Hotel'),(1240,y,'JOB','One ghost, twelfth floor'),(L,y+150,'CALLED IN BY','the manager, whispering'),(1240,y+150,'SEEN BY','too many people')):p.text(x+26,yy+36,a,'Oswald',34,INK,'lm',wt=600,sp=2);p.text(x+26,yy+118,b,'SpecialElite',62,INK,'ls',980)
    y=860;p.block(L,y,R,y+90,INK);p.text(L+30,y+48,'WHAT WE DID','Oswald',54,p.on(WHITE),'lm',wt=600,sp=2);p.text(R-30,y+48,'AMOUNT','Oswald',54,p.on(WHITE),'rm',wt=600,sp=2)
    for i,(a,b,c) in enumerate((('Trapping one ghost','Full roaming. Green. Hungry.','$4,000'),('Proton charging, storage of the beast','On special this week.','$1,000'),('One chandelier, one bar, some tables','We like to think of it as opening the room up.','no charge'))):
        yy=y+90+i*170;p.lines([(L,yy+170,R,yy+170)],INK,4);p.text(L+30,yy+72,a,'SpecialElite',70,INK,'ls',1500);p.text(L+30,yy+138,b,'CourierPrime-Regular',46,INK,'ls',1500);p.text(R-30,yy+106,c,'SpecialElite',84,INK,'rs')
    p.box(L,y,R,y+600,INK,6);p.block(1500,1490,R,1660,RD);p.text(1540,1580,'TOTAL','Righteous',84,p.on(WHITE),'lm');p.text(R-40,1580,'$5,000','Righteous',130,p.on(WHITE),'rm',430)
    p.hand(L,1570,'I had no idea it would be so much.',size=112,rot=1,seed=3,w=1220);p.hand(L,1680,'We are not paying this. The Manager',size=112,rot=1,seed=5,w=1220)
    p.photo(S(84),(.0,.0,1,1),1250,720,850,2190,-1.8,1.4,tapes=((-.95,-.95,42),(.95,-.95,-42)))
    p.photo(S(87),(.0,.0,1,1),880,540,1800,2560,2.4,1.05,tapes=((0,-1,88),))
    p.photo(S(31),(.0,.0,1,1),800,480,690,2900,-1.2,1.5,tapes=((0,-1,92),))
    p.slip(1810,2060,860,330,2,(255,240,150),lambda q:(q.hand(50,110,'no problem.','NothingYouCouldDo',92,INK,0,3,760),q.hand(50,205,'we can put it right back','NothingYouCouldDo',92,INK,0,4,760),q.hand(50,290,'P. Venkman','NothingYouCouldDo',80,INK,0,5,760)),8)
    p.stamp('PAID IN FULL',1740,3080,-5,150,(30,112,64));p.hand(1330,3290,'the flowers are still standing. R.S.','WaitingfortheSunrise',92,PENCIL,1,6,950)
    p.lines([(L,3360,R,3360)],INK,5);p.text(1240,3440,'All ghosts leave with us. No refunds on the slime.','CourierPrime-Regular',50,INK,'ms',2100);return p.out('show-black' if low else 'show')
def front(p,k,c):
    if p.low:p.lines([(0,70,CW,70),(0,F-70,CW,F-70)],TONER,5)
    else:p.block(0,0,CW,70,TAG[k]);p.block(0,F-70,CW,F,TAG[k])
    p.draw(lambda d:(hazard(d,0,4,CW,66,56),hazard(d,0,F-66,CW,F-4,56)),INK)
    p.bleed(S(c['st']),c['crop'],0,70,560,F-140,c['g']);p.lines([(560,70,560,F-70)],INK,8)
    p.text(610,122,'CONTAINMENT TAG','Oswald',46,INK,'lm',300,600);p.text(1140,122,f'UNIT {k+1}','CourierPrime-Bold',42,RD,'rm');p.lines([(610,160,1140,160),(610,312,1140,312)],INK,5)
    p.text(1140,190,'INSIDE','Oswald',28,INK,'rm',wt=600,sp=3);p.text(610,344,'CLASS OF THING','Oswald',28,INK,'lm',wt=600,sp=3);p.text(610,446,c['n'].upper(),'Righteous',96,RD,'ls',530)
def back(p,k,c):
    p.block(0,0,CW,130,INK,low=0);p.text(56,68,"TONIGHT YOU'RE",'Oswald',44,p.on(WHITE),'lm',wt=600,sp=2);p.text(CW-56,68,c['n'].upper(),'Righteous',86,p.on(TAG[k]),'rm',640)
    if p.low:p.lines([(56,130,CW-56,130)],TONER,6)
    job(p,c,60,178,1060);p.text(60,506,'Do not open. Do not look at the trap.','Oswald',34,RD,'ls',wt=500)
def shape(d,k,x,y,r,w=7):
    if k==0:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=w)
    elif k==1:d.line([(x-r,y),(x+r,y)],fill=255,width=w);d.line([(x,y-r),(x,y+r)],fill=255,width=w)
    elif k==2:[d.line([(x-r+t*2*r/20,y+j*r*.6+r*.2*np.sin(t*np.pi/5)) for t in range(21)],fill=255,width=w,joint='curve') for j in(-1,0,1)]
    elif k==3:d.rectangle((x-r*.9,y-r*.9,x+r*.9,y+r*.9),outline=255,width=w)
    else:q=[(x+r*1.1*(1 if i%2==0 else .42)*np.sin(i*np.pi/5),y-r*1.1*(1 if i%2==0 else .42)*np.cos(i*np.pi/5)) for i in range(10)];d.line(q+q[:2],fill=255,width=w,joint='curve')
MO=['A card catalogue goes mad','Eggs cook on the bench','Somebody gets slimed','A hotel loses a chandelier','The power gets shut off','A dog that is not a dog','Someone crosses the streams','A giant in a sailor collar']
def card(p,n):
    p.block(0,0,GW,330,INK,low=0);p.text(96,186,'ESP TEST','Righteous',200,p.on((168,226,92)),'ls',1000,sp=4);p.text(100,284,'GHOSTBUSTERS. THIS IS ALL VERY SCIENTIFIC','Oswald',58,p.on(WHITE),'ls',1400,600,2)
    p.draw(lambda d:[shape(d,k,1140+k*104,120,34,6) for k in range(5)],WHITE if not p.low else TONER)
    p.text(96,424,'VOLUNTEER','Oswald',46,INK,'ls',wt=600);p.lines([(330,428,1564,428)],INK)
    p.text(96,520,'1. READ THEIR MIND','Righteous',66,RD,'ls');p.para(96,548,'Take turns. One person thinks of a shape and everyone circles a guess. Then they own up. A point for each one you get.','CourierPrime-Regular',42,1468)
    y=726;h=104
    for i in range(6):
        yy=y+i*h
        if i%2==0:p.block(96,yy,1564,yy+h,(226,226,216) if n==0 else (200,224,184),low=0)
        p.text(136,yy+h/2,str(i+1),'Righteous',58,INK,'lm');p.draw(lambda d:[shape(d,k,360+k*210,yy+h/2,33,6) for k in range(5)],INK);p.box(1450,yy+22,1520,yy+82,INK,5)
    p.lines([(96,y,1564,y),(96,y+6*h,1564,y+6*h)],INK,5)
    p.text(96,1448,'2. WATCH THE FILM','Righteous',66,RD,'ls');p.text(1564,1444,'a point each','CourierPrime-Regular',42,INK,'rs')
    for i,t in enumerate(MO):x=96+(i//4)*745;yy=1484+(i%4)*92;p.box(x+4,yy+12,x+56,yy+64,INK,5);p.text(x+80,yy+40,t,'Oswald',50,INK,'lm',640,500)
    p.text(96,1936,'TOP SCORE picks the next film.   BOTTOM SCORE gets the electric shock, or the dishes.','Oswald',46,RD,'ls',1468,500)
    p.lines([(96,1990,1564,1990)],INK,8);p.text(1564,2024,'NOW TEST THE FOOD','Oswald',34,INK,'rm',wt=600)
    p.lines([(96,2134,1564,2134),(96,2228,1564,2228)],INK,3);rate(p,sys.modules[__name__],1530,128);p.text(GW/2,2316,'Back off. Everyone here is a scientist.','CourierPrime-Regular',40,INK,'ms')
IST=[89,87,74,22,84,21];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.42,.0,1,.9),(.55,.0,1,.62),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.15,1.05,1.25,1.1,1.4,1.05]
INT=['bring a straight face','bring all the equipment','bring something to measure with','steady dinner guaranteed','no need to dress','come exactly as you are']
def invite(k):
    p=Page(IW,IH,(250,246,232),70+k);p.CREDIT=SHORT;p.bleed(S(IST[k]),ICR[k],0,0,IW,620,IG[k]);p.block(0,620,IW,690,YE);p.draw(lambda d:hazard(d,0,624,IW,686,60),INK)
    p.text(540,800,'STRANGE NOISES IN THE KITCHEN?','Righteous',80,INK,'ms',960);p.text(540,866,'THAT IS JUST DINNER. COME ANYWAY','Oswald',46,RD,'ms',960,600,2)
    for y,t in((1012,'NAME'),(1642,'WHEN'),(1764,'ASK FOR')):p.text(70,y,t,'Oswald',36,INK,'ls',160,600);p.lines([(230,y+10,1010,y+10)],INK,3)
    p.text(540,1100,'HAVE YOU EVER BEEN','Oswald',38,INK,'ms',wt=600,sp=4);p.text(540,1212,CAST[k]['n'].upper(),'Righteous',130,RD,'ms',940);p.text(540,1270,'YOU ARE TONIGHT','Oswald',38,INK,'ms',wt=600,sp=4)
    for i,t in enumerate(('Dinner and a movie, fully trained staff','Ready to believe you, ready to feed you',INT[k][0].upper()+INT[k][1:])):p.box(80,1316+i*76,122,1358+i*76,INK,4);p.text(150,1338+i*76,t,'CourierPrime-Bold',36,INK,'lm',860);p.strike([(84,1336+i*76),(100,1352+i*76),(134,1306+i*76)],BIRO,7)
    p.block(0,1840,IW,IH,YE);p.draw(lambda d:hazard(d,0,1844,IW,IH,60),INK);return p
TABLE=(58, 60, 70);ORDER='meatball|fried rice|slime|eggs'
META={'host': 'the front desk', 'door': ('Door sign: there is no host, only dinner', 'There is no host, only dinner. Ghostbusters tonight. Please do not check the fridge.'), 'show': ('The hotel invoice', 'The invoice to the Sedgewick Hotel for one ghost, five thousand dollars, with photos and a note about payment'), 'place': ('Containment tag place cards with a secret job', 'Six containment tags to cut and fold, a photo on the front and a secret job on the back'), 'game': ('ESP test cards', 'An ESP test. Guess the shape, tick the moments, score the food'), 'whole': 'The Ghostbusters kit laid out flat: the door sign, the hotel invoice, containment tags, an ESP test and a phone invite', 'inside': ['A door sign: there is no host, only dinner', 'The Sedgewick invoice, paid in the end', 'A containment tag and a secret job for each guest', 'An ESP test each: read their mind, watch the film', 'A small ad phone invite for each guest']}
if __name__=='__main__':run(sys.modules[__name__])
