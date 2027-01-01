"""The Godfather Part II (1974). Michael tightens his grip on the family in 1958, while young Vito rises in New York decades earlier.
Showpiece: the ship's passenger list, with one name crossed out and a town written in its place. Door: the lit arch at the street feast. Place: an olive oil tin. Game: then or now. Invite: New Year's Eve in Havana."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Godfather Part II (1974)";KEY='the-godfather-part-ii-1974';PRE='g2'
STILLS={'michael':(46,),'vito':(32,),'fredo':(153,),'roth':(64,),'fanucci':(95,),'frank':(117,),'ship':(47,),'hall':(66,),'boy':(55,),'feast':(96,)
}
CREDIT="The Godfather Part II (1974), Paramount Pictures. Still via TMDB.";SHORT='The Godfather Part II (1974). Still via TMDB.'
INK=(30,22,16);SEPIA=(120,84,48);GOLD=(196,156,72);WINE=(120,24,30);CREAM=(246,238,220);OLIVE=(98,104,48);DARK=(34,26,20)
S=lambda i:f'g2-{i}'
DUSK=(40,26,38);LEDGER=(238,224,190);QUILL=(44,34,60);TEAL=(12,84,92);PINK=(232,96,110)
stock=lambda k:((226,206,170),(206,190,160),(232,214,180),(214,196,160),(222,200,160),(206,186,150))[k]
NAME=dict(x=600,y=298,w=490,s=116)
FIELDS=dict(guest=dict(x=540,y=1284,w=820,s=112,f='felt',rot=-1,col=[30,22,16],a='m'),host=dict(x=410,y=1418,w=560,s=98,col=[26,48,142]),day=dict(x=410,y=1538,w=330,s=98,col=[26,48,142]),time=dict(x=790,y=1538,w=190,s=98,col=[26,48,142]))
CAST=[dict(n='Michael',st='michael',f=(.49,.33,.64),g=1.1,job='You are calm and you see everything. Say very little tonight, and when you do speak, lean in close and keep it short.'),
 dict(n='Young Vito',st='vito',f=(.52,.29,.58),g=1.1,job='You are new in town and you look after your neighbours. Do one small favour for each person before dessert.'),
 dict(n='Fredo',st='fredo',f=(.36,.44,.76),g=1.3,job='You want to be taken seriously. Ask for one important job tonight, like carving, and do it with great care.'),
 dict(n='Hyman Roth',st='roth',f=(.2,.42,.68),job='You are a businessman with a sweet tooth. Talk about dessert as if it were a very big deal, then share it out.'),
 dict(n='Don Fanucci',st='fanucci',f=(.6,.28,.54),g=1.15,job='You think you own the street. Ask everyone for a little taste of their plate, just to wet your beak.'),
 dict(n='Frank Pentangeli',st='frank',f=(.67,.47,.82),job='You think the food was better in the old days. Ask for something that is not on the table, twice.')]
GSTOCK=[CREAM,(238,226,200)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def orange(p,x,y,s=1.):
    """an orange with a leaf, for scores"""
    if not p.low:p.draw(lambda d:d.ellipse((x-26*s,y-26*s,x+26*s,y+26*s),fill=255),(236,150,40),1.)
    p.draw(lambda d:d.ellipse((x-26*s,y-26*s,x+26*s,y+26*s),outline=255,width=3),INK)
    p.draw(lambda d:d.polygon([(x+2*s,y-24*s),(x+20*s,y-40*s),(x+12*s,y-22*s)],outline=255,width=3),INK)
MO=[('A boy is kept in quarantine at Ellis Island','THEN'),('A first communion party by a lake','NOW'),('A man in a white suit runs the street','THEN'),('A hearing in front of a row of senators','NOW'),('A birthday cake with an island drawn on it','NOW'),('A rug is carried home over a shoulder','THEN'),('Bullets come through a bedroom window','NOW'),('A street parade for a saint','THEN'),('A New Year\'s Eve party turns to chaos','NOW'),('A widow asks to keep her flat','THEN'),('An olive oil company opens','THEN'),('A train leaves a station in Sicily','THEN')]
def card(p,n):
    c1=(WINE,OLIVE)[n];c2=(OLIVE,WINE)[n]
    p.text(90,240,'Then or now?','Cinzel',120,c1,'ls',1480)
    p.text(90,360,'BEFORE THE FILM. A PENCIL EACH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The film jumps between young Vito in the early 1900s and Michael in the late 1950s. Before you press play, tick THEN for Vito\'s story or NOW for Michael\'s. Tick it again when it happens. Most right picks the next film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for x,t in zip((1250,1410),('THEN','NOW')):p.text(x,700,t,'Oswald',36,c1,'ms',150,wt=600)
    for i,(t,_) in enumerate(MO):
        y=780+i*72;p.text(90,y,f'{i+1}. {t}','BarlowCondensed-Medium',40,INK,'ls',1080)
        for x in(1250,1410):p.draw(lambda d,x=x,y=y:d.ellipse((x-40,y-38,x+40,y+10),outline=255,width=3),(150,150,150))
    p.text(90,1690,'ORANGES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):orange(p,960+q*120,DISH['y'][i]-6,1.)
    p.box(90,2060,1570,2300,INK,4,12)
    p.text(130,2120,'ANSWERS, NO PEEKING','Oswald',34,c1,'ls',900,wt=600)
    p.text(1530,2280,'TURN UPSIDE DOWN FOR THE ANSWERS','Oswald',28,(120,120,120),'rs',900,wt=600)
    for i,(t,a) in enumerate(MO):p.text(1530-(i//6)*700,2236-(i%6)*30,f'{i+1}. {a}','CourierPrime-Regular',26,INK,'ls',600,rot=180)
def bulbs(p,P,gap,r):
    P=np.array(P,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];Q=[(np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])) for t in np.arange(0,s[-1],gap)]
    if not p.low:p.draw(lambda d:[d.ellipse((x-r*1.5,y-r*1.5,x+r*1.5,y+r*1.5),fill=255) for x,y in Q],(255,180,80),.7,14)
    p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),fill=255) if not p.low else d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=4) for x,y in Q],(255,244,206),1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else DUSK,7001,low,tex='Paper006',amt=.9);p.CREDIT=CREDIT;G=p.on(GOLD);I=p.on((250,236,206))
    if not low:
        yy=np.linspace(0,1,3508)[:,None,None];p.C=p.C*(1-.35*yy)+np.array((30,60,120),np.float32)*.28*yy
        r=np.random.default_rng(4);p.draw(lambda d:[d.ellipse((x,y,x+q,y+q),fill=255) for x,y,q in zip(r.integers(0,2480,70),r.integers(0,700,70),r.integers(3,8,70))],(250,230,200),.7)
    arch=lambda cx,w,y0,spring,y1:[(cx-w,y1),(cx-w,spring)]+[(cx-w*np.cos(a),spring-(spring-y0)*np.sin(a)) for a in np.linspace(0,np.pi,50)]+[(cx+w,spring),(cx+w,y1)]
    for s in(-1,1):
        x=1240+s*1040;poly(p,[(x-130,2960),(x-130,640),(x,430),(x+130,640),(x+130,2960)],(206,168,106),1.,7,(120,80,40) if not low else INK);poly(p,[(x-84,2900),(x-84,700),(x,560),(x+84,700),(x+84,2900)],WINE,1.,5);bulbs(p,[(x-107,2930),(x-107,660),(x,490),(x+107,660),(x+107,2930)],92,17)
    A=arch(1240,930,150,1100,2960);wipe(p,310,170,2170,2960);poly(p,A,(226,190,126),1.,9,(120,80,40) if not low else INK);bulbs(p,arch(1240,868,216,1100,2950),98,22)
    B=arch(1240,800,284,1100,2960);poly(p,B,WINE,1.,7);p.text(1240,660,'THE FEAST','Limelight',230,I,'ms',1060);p.text(1240,810,'IS ON. FOLLOW THE GARLIC','Limelight',110,G,'ms',1180)
    C=arch(1240,700,930,1500,2560);x0,y0,w,h=540,930,1400,1630;p.cut(S('feast'),(.16,0,.84,1),w,h,1240,y0+h//2,lambda d,W,H:d.polygon([((a-x0)/w*W,(b-y0)/h*H) for a,b in C],fill=255),0,1.12,.95,True);p.draw(lambda d:d.line(C+C[:1],fill=255,width=16,joint='curve'),G);bulbs(p,arch(1240,742,886,1500,2600),92,16)
    p.text(1240,2740,'Bring a favour. Leave with two.','Limelight',110,I,'ms',1400);p.text(1240,2880,'PLEASE DO NOT WET YOUR BEAK BEFORE DINNER','Limelight',62,G,'ms',1420)
    wipe(p,0,2980,2480,3508);p.block(0,2990,2480,3508,(28,18,24),0,1.);p.lines([(0,2990,2480,2990)],G,12)
    p.text(1240,3190,'The Godfather Part II','Limelight',180,I,'ms',2200);p.text(1240,3350,'TONIGHT, WITH DINNER','Limelight',120,G,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else LEDGER,7003,low,tex='Paper006',amt=1.1,folds=(1180,2330));p.CREDIT=CREDIT;Q=p.on(QUILL);B=p.on(SEPIA)
    if not low:
        yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);d=np.minimum.reduce([xx,yy,2480-xx,3508-yy]);p.C*=(1-.26*np.exp(-d/150)+.03*noise(3508,2480,260,6))[...,None]
    p.bleed(S('ship'),(0,.06,1,.86),120,120,2240,980,1.02,.7);p.box(120,120,2360,1100,B,9)
    p.text(1240,1260,'LIST OF PASSENGERS','PlayfairSC-Black',180,Q,'ms',2100);p.text(1240,1350,'Arriving at New York, 1901. Write clearly. Nobody will check','IMFell',76,Q,'ms',2100)
    X=(120,260,980,1620,2360);p.lines([(120,1400,2360,1400),(120,1412,2360,1412),(120,1510,2360,1510)],B,5)
    for x,t in zip(X,('No.','Name in full','Carrying','Remarks of the clerk')):p.text(x+24,1484,t,'IMFell',62,B,'ls')
    R=(('4','a lady in black','a recipe','will not tell us what for'),('5','two brothers','two cheeses','one cheese. we were hungry'),('6','a man with a mandolin','a mandolin','played it. asked him to stop'),('7','Vito Andolini','one hat, one tag','has not said a word'),('8','a baker','flour, yeast','let him in at once'),('9','nine cousins','each other','lost count twice'))
    for i,(n,a,b,c) in enumerate(R):
        y=1650+i*146+(66 if i>=3 else 0)+(30 if i>3 else 0);p.hand(190,y,n,'NothingYouCouldDo',92,QUILL,0,i+3,None,'m');p.hand(284,y,a,'NothingYouCouldDo',92,QUILL,0,i+13,660);p.hand(1004,y,b,'NothingYouCouldDo',84,QUILL,0,i+23,590);p.hand(1644,y,c,'NothingYouCouldDo',84,QUILL,0,i+33,540 if i==3 else 690);p.lines([(120,y+42,2360,y+42)],B,3)
        if i==3:
            p.strike([(660,y-30),(800,y-36),(960,y-26)],(150,24,30),11);p.hand(560,y-104,'Corleone','NothingYouCouldDo',100,(150,24,30),1,50,390);Y=y
    p.lines([(x,1400,x,Y+42+146*2+30) for x in X],B,4)
    p.draw(lambda d:(d.ellipse((2236,Y-96,2346,Y+14),outline=255,width=11),d.line((2264,Y-68,2318,Y-14),fill=255,width=11),d.line((2318,Y-68,2264,Y-14),fill=255,width=11)),p.on((60,90,150)),.85,2.4)
    p.photo(S('boy'),(.42,0,1,1),720,660,560,2990,-2,1.12,border=26,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.photo(S('hall'),(.1,0,.9,1),640,480,1960,2900,2,1.05,border=26,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.hand(1250,2860,'the clerk wrote','NothingYouCouldDo',92,(150,24,30),-1,60,560,'m');p.hand(1250,2980,'down his town.','NothingYouCouldDo',92,(150,24,30),-1,61,560,'m');p.hand(1250,3100,'he kept it.','NothingYouCouldDo',92,(150,24,30),-1,62,560,'m')
    p.hand(1960,3250,'three months, then the city','NothingYouCouldDo',80,QUILL,-1,63,800,'m');p.text(1960,3380,'Number seven to sit nearest the food','IMFell',60,B,'ms',800)
    return p.out('show-black' if low else 'show')
TIN=((54,92,58),(150,38,34),(196,146,54),(40,78,104),(120,60,84),(86,98,44))
def leaf(d,x,y,a,l):
    P=[(x+l*t*np.cos(a)-s*l*.2*np.sin(np.pi*t)*np.sin(a),y+l*t*np.sin(a)+s*l*.2*np.sin(np.pi*t)*np.cos(a)) for s,T in((1,np.linspace(0,1,9)),(-1,np.linspace(1,0,9))) for t in T];d.polygon(P,fill=255)
def front(p,k,c):
    T=TIN[k];G=p.on((238,206,120))
    if not p.low:p.draw(lambda d:d.rounded_rectangle((40,58,CW-24,F-14),18,fill=255),(70,50,30),.5,10)
    # the cap and the handle
    p.block(150,14,270,62,(190,180,160),8,1.,5);p.draw(lambda d:d.arc((780,10,1040,110),180,360,fill=255,width=14),p.on((170,160,140)))
    wipe(p,30,48,CW-36,F-22);p.block(30,48,CW-36,F-22,T,14,1.,8);p.box(48,66,CW-54,F-40,G,5,8)
    if not p.low:p.draw(lambda d:d.rectangle((30,48,70,F-22),fill=255),(255,240,210),.16,10)
    p.cut_dot(300,F//2+13,206,(246,230,190),G if not p.low else INK,8)
    p.cut(S(c['st']),face(c['f'],1.),376,376,300,F//2+13,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06))
    for s in(-1,1):
        x,y=830,120;p.lines([(x+s*190,y,x+s*260,y)],G,4);p.draw(lambda d:[leaf(d,x+s*(196+i*18),y,(-.9 if j else .9)*(1)+(0 if s>0 else np.pi),30) for i in range(3) for j in(0,1)],G)
    p.text(830,140,'OLIVE OIL','Limelight',62,G,'ms',350);p.block(576,178,1100,340,(250,240,214),8,1.);p.box(576,178,1100,340,G if not p.low else INK,6,8)
    p.text(838,418,c['n'],'Limelight',68,p.on(CREAM),'ms',520);p.text(838,472,'FIRST PRESSING. LAST WARNING','Oswald',36,G,'ms',500,wt=600);p.text(838,F-48,SHORT,'CourierPrime-Regular',13,p.on(CREAM),'ms')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,126,TIN[k],0,1.,5);p.text(60,92,'A small favour','Limelight',76,p.on((246,222,150)),'ls',640);p.text(CW-60,88,c['n'],'BarlowCondensed-Bold',48,p.on(CREAM),'rs',400);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'This stays in the family. Tell nobody.','BarlowCondensed-Bold',46,p.on(WINE),'ls',1060)
def invite(k):
    p=Page(IW,IH,TEAL,7040+k,tex='Paper006',amt=.8);p.CREDIT=SHORT;c=CAST[k];r=np.random.default_rng(k+3);P=(250,206,110)
    for i in range(18):
        x=r.uniform(-50,IW+50);a=r.uniform(20,60);f=r.uniform(24,50);y=np.arange(-20,r.uniform(200,420),8);path(p,[(x+a*np.sin(v/f+i)*min(1,v/90+.2),v) for v in y],(PINK,P,(250,240,220),(90,190,180))[i%4],9)
    for i in range(110):x,y=r.uniform(0,IW),r.uniform(0,IH);p.cut_dot(x,y,r.uniform(5,11),(PINK,P,(250,240,220))[i%3],(PINK,P,(250,240,220))[i%3],2)
    p.block(70,110,1010,420,TEAL,20,.94);p.text(540,250,'FELIZ AÑO NUEVO','Limelight',130,P,'ms',900);p.text(540,350,'HAVANA, NEW YEAR\'S EVE, 1958','Limelight',60,(250,240,220),'ms',860)
    p.photo(S(c['st']),face(c.get('fi',c['f']),860/620),860,620,540,770,0,c.get('g',1.06),border=20)
    p.block(70,1126,1010,1640,CREAM,12,1.);p.box(88,1144,992,1622,PINK,5,6);p.text(540,1188,'TABLE RESERVED FOR','Limelight',34,TEAL,'ms',700);p.lines([(120,1314,960,1314)],TEAL,4)
    for y,s in((1414,'HOST'),(1534,'BE THERE')):p.text(120,y,s,'Limelight',46,TEAL,'ls',270);p.lines([(400,y+24,960,y+24)],TEAL,3)
    p.block(0,1690,IW,IH,(8,56,62),0,1.);p.text(540,1780,'The Godfather Part II, with dinner','Limelight',66,P,'ms',960);p.text(540,1852,'Be careful who kisses you at midnight.','BarlowCondensed-Medium',52,(250,240,220),'ms',940);return p
TABLE=(96,22,28);ORDER="arancini|sandwich|trout|ziti|pork|cake|daiquiri"
META={'host':'the head of the family','door':('Door sign: the feast is on','The lit up arch from the street feast, bulbs and all, round the crowded street from the film'),'show':("The ship's passenger list",'The 1901 passenger list, with one surname crossed out and his home town written in instead, and the boy with tag number seven'),'place':('Olive oil tin place cards','Six painted olive oil tins with the photo on the label, and a small favour to do on the back'),'game':('Then or now?','Twelve moments, ticked before the film as young Vito\'s story or Michael\'s, then checked as they happen, with oranges for the food'),'whole':"The Godfather Part II kit laid out flat: a street feast door sign, the ship's passenger list, olive oil tin place cards, a then or now game card and a Havana New Year invite",'inside':['A street feast arch for the door',"The ship's passenger list",'An olive oil tin and a small favour for each guest','A then or now card for the table',"A Havana New Year's Eve card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
