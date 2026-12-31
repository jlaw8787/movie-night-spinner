"""Bad Boys (1995). Two Miami detectives, one careful family man and one smooth talker, have to swap lives to protect a witness.
Showpiece: the notepad on how to be Mike, with what Marcus really did. Door: the apartment buzzer with the names swapped. Place: a carton of fries that should not be in the Porsche. Game: the swap, impersonate another guest. Invite: a while you were out phone slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Bad Boys (1995)";KEY='bad-boys-1995';PRE='bb'
STILLS={'room':(10,),'pair':(24,),'julie':(17,),'lockup':(3,),'badge':(20,)
}
CREDIT="Bad Boys (1995), Columbia Pictures. Still via TMDB.";SHORT='Bad Boys (1995). Still via TMDB.'
INK=(22,22,24);SUN=(246,170,40);ORANGE=(232,96,40);CREAM=(250,244,230);TEAL=(22,140,140);LIME=(140,190,60)
S=lambda i:f'bb-{i}'
STEEL=(186,192,196);MINT=(150,214,204);PINK=(244,168,184);SLIP=(250,206,212);PAD=(232,240,220);PADL=(150,190,170);HOT=(214,44,90);FRY=(248,204,84);CART=(206,40,36);DTEAL=(12,84,88)
stock=lambda k:(MINT,PINK)[(k//2+k)%2]
NAME=dict(x=600,y=270,w=480,s=116)
FIELDS=dict(guest=dict(x=250,y=452,w=740,s=136,f='felt',rot=-1,col=[26,48,142]),host=dict(x=250,y=590,w=740,s=100,col=[26,48,142]),day=dict(x=250,y=714,w=430,s=100,col=[26,48,142]),time=dict(x=740,y=714,w=250,s=100,col=[26,48,142]))
CAST=[dict(n='Mike',st='pair',f=(.7,.27,.54),job='You are smooth. Compliment everyone\'s outfit tonight, and mean it every time.'),
 dict(n='Marcus',st='pair',f=(.355,.5,.54),job='You are a family man who worries. Check on everyone\'s plate tonight and make sure nobody goes hungry.'),
 dict(n='Julie',st='julie',f=(.42,.46,.58),g=1.4,job='You are the witness and you miss nothing. If two people swap seats or stories tonight, call it out.'),
 dict(n='The Porsche',st='julie',f=(.645,.79,.4),fi=(.64,.72,.5),g=1.25,job='You are very clean and very fast. Nobody eats near you without a napkin. Hand them out.'),
 dict(n='The Badge',st='badge',f=(.6,.45,.5),fi=(.68,.45,.52),g=2.4,job='You are proof of who you are. Ask everyone to tell one true fact about themselves nobody knows.'),
 dict(n='The Squad Room',st='room',f=(.47,.5,1.),job='You are loud and busy. Start a debate at the table about the best dish tonight.')]
GSTOCK=[CREAM,(246,240,222)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def lime(p,x,y,s=1.):
    """a lime slice, for scores"""
    import math
    p.draw(lambda d:d.ellipse((x-22*s,y-22*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-16*s,y-16*s,x+16*s,y+16*s),outline=255,width=2),INK,1.)
    p.lines([(x,y,x+16*s*math.cos(math.radians(a)),y+16*s*math.sin(math.radians(a))) for a in range(0,360,60)],INK,2)
def card(p,n):
    c1=(TEAL,ORANGE)[n];c2=(ORANGE,TEAL)[n]
    p.text(90,240,'The swap','Bevan',140,c1,'ls',1480)
    p.text(90,360,'EVERYONE PLAYS SOMEONE ELSE AT THE TABLE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Write everyone\'s name on a scrap of paper, fold them and pull one each. If you pull your own, swap. That is who you are tonight. Take turns: do a short impression of your person, how they sit, talk or order food. Keep it kind. The table guesses who it is. You score a point if someone guesses right, and so does the first guesser.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,900,'IDEAS FOR YOUR IMPRESSION','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(('How they order a coffee','How they answer the phone','How they laugh at a joke','How they walk into a room','Their favourite thing to say','How they react to a surprise')):
        x=110+(i%2)*740;y=980+(i//2)*95;p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',650)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'LIME SLICES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):lime(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points takes the night shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def screw(p,x,y):p.cut_dot(x,y,26,(150,156,160),(96,100,104),5);p.lines([(x-14,y-10,x+14,y+10)],(80,84,88) if not p.low else INK,7)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else MINT,4701,low,amt=1.1,tex='Paper006');p.CREDIT=CREDIT
    if not low:p.block(0,0,150,3508,PINK,0,1.,0);p.block(2330,0,2480,3508,PINK,0,1.,0);p.block(150,0,176,3508,WHITE,0,1.,0);p.block(2304,0,2330,3508,WHITE,0,1.,0)
    if not low:p.block(266,146,2254,2966,DTEAL,60,.5)
    p.block(240,120,2240,2940,STEEL,60,1.,10);p.box(270,150,2210,2910,p.on((226,230,232)),6,44)
    for x in(330,2150):
        for y in(210,2850):screw(p,x,y)
    p.block(380,300,2100,1310,(24,26,28),40,1.,8);p.bleed(S('room'),(0,0,1,1),420,340,1640,922,1.04);p.block(1840,1272,1880,1296,SUN,6,1.)
    p.draw(lambda d:[d.ellipse((x-13,y-13,x+13,y+13),fill=255) for x in range(420,2100,64) for y in(1390,1446,1502)],p.on((70,74,78)))
    N=(('LOWREY, M.','Marcus. for now'),('BURNETT, M.','Mike. do not ask'),('THE WITNESS','no visitors'),('DINNER','press and hold'))
    for i,(a,b) in enumerate(N):
        y=1610+i*316;p.block(400,y,1700,y+240,CREAM,12,1.);p.box(400,y,1700,y+240,(110,114,118) if not low else INK,6,12);p.text(450,y+(172 if i>1 else 96),a,'Oswald',(130 if i>1 else 84),INK if i<3 else p.on(ORANGE),'ls',700 if i>1 else 1100,wt=600)
        if i<2:
            p.lines([(440,y+66,440+p_w(a,84),y+60)],p.on(HOT),12);p.hand(450,y+212,b,'covered-by-your-grace',130,p.on(HOT) if not low else TONER,seed=i,w=1180,bold=3)
        else:p.hand(1190,y+168,b,'covered-by-your-grace',120,(26,48,142),seed=i,w=480,bold=3)
        p.cut_dot(1910,y+120,96,(150,156,160),(90,94,98),6);p.cut_dot(1910,y+120,66,(ORANGE if i==3 else (228,232,234)),(90,94,98),5)
    p.block(0,3040,2480,3508,DTEAL,0,1.);p.block(0,3040,2480,3064,SUN,0,1.,0);p.text(1240,3220,'WHOEVER YOU SAY YOU ARE, COME UP','BarlowCondensed-Bold',118,p.on(CREAM),'ms',2200);p.text(1240,3410,'BAD BOYS TONIGHT, WITH DINNER','Bevan',130,p.on(SUN),'ms',2220)
    return p.out('door-black' if low else 'door')
def p_w(t,s):return width(t,'Oswald',s,600)+10
def show(low):
    p=Page(2480,3508,(250,250,250) if low else PAD,4703,low,amt=.7);p.CREDIT=CREDIT;L=p.on(PADL,(200,200,200))
    p.block(0,0,2480,150,DTEAL,0,1.,5)
    for x in range(110,2440,142):p.cut_dot(x,190,26,(70,74,78) if not low else WHITE,(40,40,44),4);p.draw(lambda d,x=x:d.arc((x-30,20,x+30,200),100,440,fill=255,width=12),(150,154,160))
    p.lines([(0,y,2480,y) for y in range(700,3300,132)],L,3);p.lines([(1236,560,1236,2090),(1246,560,1246,2090)],p.on((226,110,110),(170,170,170)),4)
    p.hand(130,420,'How to be me, by Mike','PermanentMarker',190,p.on((26,48,142)) if not low else TONER,seed=1,w=1500);p.hand(1700,420,'(easy. Marcus)','ReenieBeanie',150,(190,40,60),seed=2,w=680)
    p.text(130,640,'WHAT I SAID','Bevan',96,p.on(DTEAL),'ls',1050);p.text(1300,640,'WHAT HE DID','Bevan',96,p.on(HOT),'ls',1050)
    R=(('be smooth','knocked over a lamp'),('do not touch my things','touched all the things'),('hide the photos of me','so many photos of you, man'),('never mention the wife','mentioned the wife'),('no eating in the car','there may be one fry'),('it is only one night','send clean socks'))
    for i,(a,b) in enumerate(R):
        y=832+i*236;p.text(130,y-14,str(i+1),'Bevan',90,p.on(DTEAL),'ls');p.hand(240,y,a,'NothingYouCouldDo',92,(26,48,142),seed=i+3,w=950);p.hand(1300,y,b,size=150,col=(190,40,60),seed=i+13,w=1050,rot=(-.6,.5,-.4,.6,-.5,.4)[i])
    p.photo(S('pair'),(0,0,1,1),1160,652,740,2560,-2,1.04,border=34,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.photo(S('julie'),(.3,.12,.755,1),760,820,1900,2590,2.4,1.35,border=34,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.hand(740,3040,'which one is Mike? exactly',size=130,a='m',seed=30,col=(26,48,142),w=1000);p.hand(1900,3150,'the car. it was clean',size=116,a='m',seed=31,col=(26,48,142),w=760)
    p.block(110,3230,2370,3420,HOT,10,1.);p.text(1240,3368,'YOU ARE MIKE. NO, YOU ARE MIKE.','Bevan',128,p.on(WHITE),'ms',2140)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    r=np.random.default_rng(k+2);O=(196,142,40)
    if not p.low:
        for i in range(0,CW+F,120):p.draw(lambda d,i=i:d.polygon([(i,0),(i+50,0),(i+50-F,F),(i-F,F)],fill=255),WHITE,.35)
    for i in range(9):
        x=112+i*42;h=r.uniform(20,96);l=r.uniform(-14,14);poly(p,[(x+l,h),(x+38+l,h-6),(x+44,250),(x+4,250)],FRY,1.,4,O)
    poly(p,[(70,150),(300,196),(530,150),(486,F-22),(114,F-22)],CART if not p.low else WHITE,1.,7,(130,20,20))
    p.cut(S(c['st']),face(c['f'],1.06),286,270,300,348,lambda d,w,h:d.rounded_rectangle((0,0,w,h),24,fill=255),0,c.get('g',1.08));p.box(157,213,443,483,p.on(FRY),8,14)
    p.text(840,122,'NOT IN THE PORSCHE','Bevan',50,p.on(HOT),'ms',540);p.block(570,150,1120,330,CREAM,10,1.);p.box(570,150,1120,330,p.on(DTEAL),7,10)
    p.text(845,424,c['n'],'Bevan',66,p.on(DTEAL),'ms',540);p.text(845,480,'Or so they say','BarlowCondensed-Bold',44,INK,'ms',500);p.text(CW-24,F-16,SHORT,'CourierPrime-Regular',14,INK,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,150,DTEAL,0,1.,4);p.block(0,150,CW,164,SUN,0,1.,0);p.text(60,104,'Your cover story','Bevan',62,p.on(SUN),'ls',660);p.text(CW-60,104,c['n'],'BarlowCondensed-Bold',48,p.on(CREAM),'rs',360);job(p,c,60,204,1060,58,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Tell nobody at the table who you really are.','BarlowCondensed-Medium',46,p.on(HOT),'ls',1060)
def invite(k):
    p=Page(IW,IH,SLIP,4740+k,amt=.6);p.CREDIT=SHORT;K=(120,24,50)
    p.box(30,30,IW-30,IH-30,K,6);p.block(30,30,IW-30,250,K,0,1.);p.text(540,180,'WHILE YOU WERE OUT','Oswald',118,SLIP,'ms',940,wt=600)
    for y,s in((458,'FOR'),(596,'FROM'),(720,'WHEN')):p.text(70,y,s,'Oswald',56,K,'ls',wt=600);p.lines([(230,y+24,1010,y+24)],K,4)
    for i,(t,x) in enumerate((('TELEPHONED',1),('WANTS TO SEE YOU',1),('URGENT',1),('WILL CALL BACK',0))):
        X=70+(i%2)*490;y=790+(i//2)*82;p.box(X,y,X+50,y+50,K,5);p.text(X+70,y+44,t,'Oswald',46,K,'ls',380,wt=600)
        if x:p.strike([(X+4,y+26),(X+22,y+46),(X+62,y-10)],BIRO,9)
    c=CAST[k];p.photo(S(c['st']),face(c.get('fi',c['f']),1.55),690,410,540,1284,(1.6,-1.4,1.2,-1.6,1.4,-1.2)[k],c.get('g',1.08),border=20,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.text(70,1610,'MESSAGE','Oswald',46,K,'ls',wt=600);p.hand(280,1616,'come to dinner tonight.',size=108,seed=2,w=730);p.hand(280,1710,'say you are Mike.',size=108,seed=3,w=600)
    p.text(540,1840,'BAD BOYS, AFTER DINNER','Bevan',64,K,'ms',940);return p
TABLE=(24,60,64);ORDER="croquetas|shrimp fritters|plantains|cuban sandwich|jerk chicken|key lime pie|mint crush";ORDER="croquetas|shrimp fritters|plantains|cuban sandwich|jerk chicken|key lime pie|mint crush"
META={'host':'the captain who runs the squad room','door':('Door sign: the buzzer','A steel apartment buzzer with the squad room on its screen from the film and the names on the wrong buttons. Whoever you say you are, come up.'),'show':('How to be me, by Mike','A page from a notepad with six rules for being Mike on one side and what Marcus did on the other'),'place':('Carton of fries place cards','Six red cartons of fries with the photo on the front, none of them allowed in the Porsche, and a cover story on the back'),'game':('The swap','Everyone secretly plays someone else at the table and the rest guess who, then lime slices for the food'),'whole':'The Bad Boys kit laid out flat: a buzzer door sign, the how to be me notepad, carton of fries place cards, a swap game card and a phone message invite','inside':['The apartment buzzer for the door','How to be me, by Mike','A carton of fries and a cover story for each guest','A swap card for the table',"A phone message for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
