"""When Harry Met Sally... (1989). Harry and Sally share a drive from Chicago to New York in 1977, decide men and women can never just be friends, and spend the next twelve years becoming exactly that, and then more.
Showpiece: the deli order docket, with a carbon copy, every item on the side. Door: the deli letterboard. Place: a take a number deli ticket. Game: rank ten foods, then guess your partner's order. Invite: a New Year's Eve party invitation, a little late."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="When Harry Met Sally... (1989)";KEY='when-harry-met-sally-1989';PRE='hs'
STILLS={
 'harry':(30,),
 'sally':(11,),
 'marie':(42,),
 'deli':(18,),
 'tree':(15,),
 'car':(52,),
 'park':(35,),
 'diner':(27,),
 'party':(26,),
 'phone':(9,),
 'hat':(23,),
 'lot':(36,)
}
CREDIT="When Harry Met Sally... (1989), Castle Rock Entertainment and Columbia Pictures. Still via TMDB.";SHORT='When Harry Met Sally... (1989). Still via TMDB.'
INK=(30,24,22);RED=(176,30,34);MUST=(214,164,40);CREAM=(250,244,228);DELI=(64,104,78);RUST=(186,92,40);BROWN=(120,74,40);GUEST=(232,240,226);NAVY=(22,28,52);GOLD=(212,174,92)
S=lambda i:f'hs-{i}'
CAST=[dict(n='Harry Burns',st='harry',crop=(0.6,0.02,0.96,0.66),g=1.05,job='You read the last page of a book first, in case you die before you finish. Ask someone how their story ends before they get there.'),
 dict(n='Sally Albright',st='sally',crop=(0.12,0.0,0.72,1),g=1.0,job='Order everything on the side. Ask for one small change to whatever you are served, very nicely. If anyone says you are high maintenance, deny it.'),
 dict(n='Marie',st='marie',crop=(0.08,0.08,0.44,0.72),g=1.05,job='You keep a card file of every nice single person you know. Try to set up two guests at this table. Ask everyone if they have met anyone.'),
 dict(n='The Deli Table',st='deli',crop=(0.3,0.36,0.76,1.0),g=1.05,job='You are a busy New York deli. Call out a ticket number now and then. When a plate is empty, ask if they want anything else on the side.'),
 dict(n='The Christmas Tree',st='tree',crop=(0.36,0.1,1.0,1.0),g=1.05,job='You were carried home through the snow by two good friends. Sit up very straight. Ask everyone what they are doing on New Year\'s Eve.'),
 dict(n='The Car to New York',st='car',crop=(0.55,0.44,0.95,0.9),g=1.1,job='You drove two people from Chicago to New York who did not get on. Announce how long it is until dessert. Ask if anyone needs to stop.')]
stock=lambda k:CREAM
NAME=dict(x=760,y=300,w=380,s=104)
GSTOCK=[CREAM,(246,240,226)]
DISH=dict(x=120,y=(786,876),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1210,w=640,s=104,f='felt',rot=-1,col=[212,174,92],a='m'),host=dict(x=330,y=1500,w=560,s=74,col=[240,232,210]),day=dict(x=330,y=1610,w=300,s=74,col=[240,232,210]),time=dict(x=780,y=1610,w=180,s=74,col=[240,232,210]))
def pie(p,x,y,r=26):
    """a pecan pie from above: crimped crust, dark filling, pecan halves"""
    if not p.low:
        p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),fill=255),(206,150,80),1.)
        p.draw(lambda d:d.ellipse((x-r*.72,y-r*.72,x+r*.72,y+r*.72),fill=255),(124,66,30),1.)
    p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=4)]+[d.ellipse((x+r*.86*np.cos(a)-3,y+r*.86*np.sin(a)-3,x+r*.86*np.cos(a)+3,y+r*.86*np.sin(a)+3),fill=255) for a in np.linspace(0,2*np.pi,14,endpoint=False)],p.on((150,96,44),TONER))
    p.draw(lambda d:[d.ellipse((x+r*.4*np.cos(a)-r*.2,y+r*.4*np.sin(a)-r*.12,x+r*.4*np.cos(a)+r*.2,y+r*.4*np.sin(a)+r*.12),fill=255) for a in np.linspace(0,2*np.pi,5,endpoint=False)]+[d.ellipse((x-r*.2,y-r*.12,x+r*.2,y+r*.12),fill=255)],p.on((190,130,70),TONER))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,214,192),1001,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    x0,y0,x1,y1=200,150,2280,1500
    if not p.low:
        p.block(x0-40,y0-40,x1+40,y1+40,(150,104,62),6,1.)
        p.block(x0,y0,x1,y1,(28,26,28),0,1.)
        p.lines([(x0,y,x1,y) for y in range(y0+30,y1,58)],(46,44,46),5)
    else:p.box(x0-40,y0-40,x1+40,y1+40,TONER,6,6);p.box(x0,y0,x1,y1,TONER,4)
    W=p.on(WHITE,TONER)
    L=[('NOW SERVING',160,None),('TABLE FOR SIX',230,MUST),('EVERYTHING ON THE SIDE',140,None),('PASTRAMI ON RYE',120,None),('APPLE PIE A LA MODE',120,None),('ASK FOR STRAWBERRY',100,None)]
    y=y0+250
    for t,s,c in L:p.text(1240,y,t,'Oswald',s,p.on(c,TONER) if c else W,'ms',1900,wt=600,sp=s*.12);y+=s*1.06+40
    p.photo(S('park'),(.0,.0,1,1),1900,1068,1240,2260,-1.2,1.02,border=24,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Take a ticket at the door. Do not lose it.','Dressing on the side, always.')):p.text(1240,3010+i*124,t,'DMSerifDisplay',90,INK,'ms',2100)
    p.text(1240,3390,'WHEN HARRY MET SALLY TONIGHT, WITH DINNER','Oswald',76,p.on(RED,TONER),'ms',2200,wt=600,sp=10)
    return p.out('door-black' if low else 'door')
ORD=[('1','Pastrami on rye','mustard. a full sour on the side'),('1','Chef salad','oil and vinegar ON THE SIDE'),('1','Apple pie a la mode','pie heated. ice cream on the side'),('','','strawberry, not vanilla'),('','','no strawberry? whipped cream'),('','','real cream only. canned? nothing'),('2','Egg cream','no egg. no cream. stir hard')]
def check(q,copy=False):
    c=q.on(DELI,TONER)
    q.text(70,120,'GUEST CHECK','AlfaSlabOne',96,c,'ls',900);q.text(1730,120,'No. 1989','CourierPrime-Bold',60,q.on(RED,TONER),'rs')
    q.lines([(60,160,1740,160)],c,5)
    for i,(a,b) in enumerate((('TABLE','12'),('GUESTS','2'),('SERVER','Rose'),('DATE','Tues'))):
        x=60+i*420;q.box(x,190,x+400,320,c,3);q.text(x+20,236,a,'BarlowCondensed-Bold',36,c,'ls');q.hand(x+200,300,b,size=76,col=BIRO,seed=11+i,a='m',w=340)
    y=410;q.lines([(60,y,1740,y)],c,3);q.text(80,y-18,'QTY','BarlowCondensed-Bold',36,c,'ls');q.text(220,y-18,'ORDER','BarlowCondensed-Bold',36,c,'ls')
    for r in range(11):q.lines([(60,y+(r+1)*110,1740,y+(r+1)*110)],q.on((150,190,160),(190,190,190)),2)
    q.lines([(190,y-60,190,y+11*110)],c,2)
    if copy:return
    for r,(n,a,b) in enumerate(ORD):
        yy=y+(r+1)*110-24
        if n:q.hand(120,yy,n,size=84,col=BIRO,seed=40+r,a='m')
        if a:q.hand(230,yy,a,size=84,col=BIRO,seed=50+r,w=700)
        q.hand(980 if a else 330,yy,b,size=70,col=BIRO if a else RED,seed=60+r,w=720 if a else 1380)
    q.hand(230,y+8*110-24,'she wants it the way she wants it.',size=72,col=RED,seed=91,w=1450)
    q.hand(120,y+10*110-24,'1',size=84,col=BIRO,seed=92,a='m');q.hand(230,y+10*110-24,'Pecan pie',size=84,col=BIRO,seed=93,w=700);q.hand(980,y+10*110-24,'two forks',size=70,col=BIRO,seed=94,w=720)
    q.text(900,1840,'THANK YOU. COME AGAIN, BUT ORDER FASTER.','BarlowCondensed-Bold',44,c,'ms',1600)
    q.stamp('ON THE SIDE',1420,1700,-6,80,RED,'Oswald',600)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (62,44,36),1003,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def cp(q):check(q,True)
    p.slip(1330,1100,1800,1880,3.5,(250,236,150),cp,1012)
    p.slip(1180,1060,1800,1880,-2,GUEST,check,1011)
    p.photo(S('deli'),(.0,.0,1,1),1060,596,720,2600,-3,1.04,border=18,tapes=((0,-1,90),))
    p.photo(S('diner'),(.0,.0,1,1),1060,596,1760,2640,3,1.04,border=18,tapes=((0,-1,84),))
    p.hand(720,3020,'the deli. table 12.',size=80,col=p.on((240,230,206),TONER),seed=7,a='m',w=900)
    p.hand(1760,3060,'the drive to New York, 1977.',size=80,col=p.on((240,230,206),TONER),seed=8,a='m',w=950)
    p.text(1240,3360,'Everything on the side. Twelve years and counting.','DMSerifDisplay',70,p.on((240,230,206),TONER),'ms',2100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    R=p.on(RED,TONER)
    if not p.low:p.block(0,0,330,F,RED,0,1.)
    else:p.box(4,4,330,F-4,TONER,4)
    p.text(165,120,'TAKE A','Oswald',44,p.on(CREAM,TONER),'ms',260,wt=600,sp=6);p.text(165,170,'NUMBER','Oswald',44,p.on(CREAM,TONER),'ms',260,wt=600,sp=6)
    p.text(165,380,str(12+k*7),'AlfaSlabOne',190,p.on(CREAM,TONER),'ms',280)
    p.text(165,470,'DO NOT LOSE','Oswald',30,p.on(MUST,TONER),'ms',260,wt=600,sp=4)
    p.draw(lambda d:[d.ellipse((322,y-9,340,y+9),fill=255) for y in range(20,F,40)],p.on(CREAM,(200,200,200)))
    p.photo(S(c['st']),c['crop'],290,290,555,262,(-2,1.5,-1,2,-1.5,1)[k],c['g'],border=10,credit=False)
    p.text(760,150,'NOW SERVING','Oswald',40,R,'ls',380,wt=600,sp=6)
    p.lines([(760,330,CW-60,330)],INK,3)
    p.text(760,392,c['n'].upper(),'Oswald',34,INK,'ls',380,wt=600,sp=3)
    p.text(760,450,'Please wait for your number','DMSerifDisplay',32,INK,'ls',380)
def back(p,k,c):
    p.text(60,128,'Your order, on the side','DMSerifDisplay',62,p.on(DELI,TONER),'ls',760);p.text(CW-60,124,'NO. '+str(12+k*7),'AlfaSlabOne',40,p.on(RED,TONER),'rs',300)
    p.lines([(60,158,CW-60,158)],INK,3)
    job(p,c,60,236,1060,48,'DMSerifDisplay')
    p.text(60,505,'Keep it to yourself until your number is called.','DMSerifDisplay',36,p.on(RED,TONER),'ls',1060)
FOODS=[['Pecan pie','Pastrami on rye','Apple pie','Pickles','Grapes','Chef salad','Pizza','Mashed potato','Cheesecake','Bagels'],['Egg cream','Pecan pie','Rye bread','Ice cream','Popcorn','Coleslaw','Pastrami on rye','Pancakes','Grapes','Chicken soup']]
def card(p,n):
    c1=(RED,DELI)[n];c2=(DELI,RED)[n]
    p.text(90,230,'Ten Foods','AlfaSlabOne',170,c1,'ls',1480)
    p.text(92,300,'RANK THEM YOUR WAY, THEN GUESS YOUR PARTNER\'S. FOR TWO','Oswald',40,INK,'ls',1480,wt=600,sp=3)
    p.para(90,380,'Cover your card. In MINE, rank all ten from 1 for your favourite to 10 for the worst. In THEIRS, guess how your partner ranked them. Swap cards and check. A guess spot on scores two, one away scores one.','DMSerifDisplay',44,1480,INK,1.3)
    p.box(90,660,1570,930,INK,4,14)
    p.text(120,720,'PECAN PIES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',900,wt=600,sp=3)
    for i in(0,1):
        for q in range(5):pie(p,1150+q*80,DISH['y'][i]-12,28)
    y=1050;X=[90,250,940,1160,1380]
    for i,t in enumerate(('NO.','FOOD','MINE','THEIRS','POINTS')):p.text(X[i]+(0 if i<2 else 90),y,t,'Oswald',36,c1,'ls' if i<2 else 'ms',300,wt=600,sp=3)
    p.lines([(90,y+22,1570,y+22)],INK,4)
    for r,f in enumerate(FOODS[n]):
        yy=y+110+r*96;p.text(X[0]+20,yy,str(r+1),'AlfaSlabOne',44,c2,'ls');p.text(X[1],yy,f,'DMSerifDisplay',48,INK,'ls',660)
        for j in(2,3,4):p.box(X[j]+40,yy-54,X[j]+140,yy+14,INK,3,8)
    yy=y+110+10*96;p.text(1360,yy+10,'TOTAL','Oswald',44,c1,'rs',wt=600);p.box(X[4]+40,yy-50,X[4]+140,yy+26,INK,5,8)
    p.text(830,2300,'Most points picks the film. The loser orders dessert for both.','DMSerifDisplay',42,c2,'ms',1480)
IST=['party','phone','park','deli','lot','hat'];ICR=[(.0,.0,1,1),(.1,.1,.9,.95),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.1,1.15,1.0,1.04,1.1,1.0]
INT=['bring a paper hat','call first, then come over','a long walk after dinner','order whatever you like','we still need a star','no need to bring anything']
def invite(k):
    p=Page(IW,IH,(18,22,40),1040+k,tex='Paper001',amt=.25);p.CREDIT=SHORT
    r=np.random.default_rng(k+5)
    cf=[(r.uniform(10,1070),r.uniform(10,1910),r.uniform(5,11),r.integers(3)) for _ in range(420)]
    cf=[(x,y,s,c) for x,y,s,c in cf if not(80<x<1000 and 90<y<1830)]+[(r.uniform(140,940),r.uniform(380,420),r.uniform(4,8),r.integers(3)) for _ in range(0)]
    for col,j in((GOLD,0),((200,70,90),1),((230,226,214),2)):p.draw(lambda d,j=j:[d.ellipse((x-s,y-s,x+s,y+s),fill=255) for x,y,s,c in cf if c==j],col,.9)
    p.box(80,90,1000,1830,GOLD,3,6);p.box(96,106,984,1814,GOLD,1,4)
    p.text(540,240,'New Year\'s Eve','Tangerine',150,GOLD,'ms',860)
    p.text(540,320,'A PARTY, A LITTLE LATE','Oswald',40,(240,232,210),'ms',800,wt=500,sp=10)
    p.photo(S(IST[k]),ICR[k],660,372,540,650,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,960,'Dinner and a film. Come at midnight,','DMSerifDisplay',44,(240,232,210),'ms',820)
    p.text(540,1020,'or come at seven. Either is fine.','DMSerifDisplay',44,(240,232,210),'ms',820)
    p.lines([(230,1250,850,1250)],GOLD,2)
    p.text(540,1320,'COMING AS '+CAST[k]['n'].upper(),'Oswald',36,GOLD,'ms',800,wt=600,sp=4)
    for y,s in((1500,'HOST'),(1610,'WHEN')):p.text(170,y,s,'Oswald',32,GOLD,'ls',140,wt=600);p.lines([(320,y+16,890,y+16)],GOLD,2)
    p.hand(540,1740,INT[k],'WaitingfortheSunrise',48,(200,196,180),.5,k,720,'m')
    return p
TABLE=(70,52,40);ORDER='pastrami|apple pie|chef salad|egg cream|pickle'
META={'host':'the one who orders everything on the side','door':('Door sign: the deli letterboard','A black felt deli letterboard: now serving, table for six, everything on the side, pastrami on rye, apple pie a la mode. Take a ticket at the door and do not lose it. When Harry Met Sally tonight.'),'show':('The deli order docket','A green guest check from table 12 with its yellow carbon copy: pastrami on rye, a chef salad with the dressing on the side, apple pie a la mode the hard way, two egg creams and a pecan pie with two forks'),'place':('Take a number deli tickets with a secret job','Six red take a number deli tickets with a photo and the name now serving, and your order on the back'),'game':('Ten foods','Rank ten foods your way, guess how your partner ranked them, two points for spot on and one for close, with pecan pies for the food'),'whole':'The When Harry Met Sally kit laid out flat: the deli letterboard, the deli order docket, take a number tickets, a ten foods card and a New Year\'s Eve invitation','inside':['A deli letterboard for the door','The deli order docket','A take a number ticket and a secret job for each guest','A ten foods card for every two guests','A New Year\'s Eve invitation for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
