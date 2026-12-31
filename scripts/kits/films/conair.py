"""Con Air (1997). A paroled Army Ranger catches a ride home on a prison transport plane just as the worst men on board take it over.
Showpiece: the box with the bunny in it. Door: the side of the plane. Place: a prison shirt pocket. Game: get the bunny home, a dice race. Invite: a pencil letter home."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Con Air (1997)";KEY='con-air-1997';PRE='ca'
STILLS={'poe':(7,),'cyrus':(10,),'dog':(8,),'greene':(12,),'plane':(15,),'run':(9,),'cabin':(14,)
}
CREDIT="Con Air (1997), Touchstone Pictures. Still via TMDB.";SHORT='Con Air (1997). Still via TMDB.'
INK=(28,24,20);ORNG=(232,106,28);SAND=(226,200,150);DSAND=(150,116,70);NAVY=(30,40,70);CREAM=(248,242,226);RUST=(160,60,30);STEEL=(190,196,200)
S=lambda i:f'ca-{i}'
SKIN=(186,192,196);CARD=(200,158,104);DEN=(92,120,156);DDEN=(58,82,116);PINK=(240,150,176);LEGAL=(250,238,150)
stock=lambda k:DEN
NAME=dict(x=610,y=270,w=470,s=104)
FIELDS=dict(guest=dict(x=400,y=246,w=600,s=124,f='felt',rot=-1,col=[60,60,66]),host=dict(x=360,y=1492,w=600,s=92,col=[60,60,66]),day=dict(x=360,y=1588,w=330,s=92,col=[60,60,66]),time=dict(x=730,y=1588,w=230,s=92,col=[60,60,66]))
CAST=[dict(n='Cameron Poe',st='poe',f=(.52,.34,.66),job='You just want to get home. Every time someone gets up from the table, ask them politely to sit back down so dinner can carry on.'),
 dict(n='Cyrus the Virus',st='cyrus',f=(.27,.28,.52),g=1.7,job='You think you run this flight. Pick one person tonight and give them a very calm, very long speech about the dessert.'),
 dict(n='Diamond Dog',st='dog',f=(.21,.42,.7),g=1.7,job='You read books and you want everyone to know it. Bring up one big word tonight and explain it whether anyone asks or not.'),
 dict(n='Garland Greene',st='greene',f=(.49,.46,.9),g=1.4,job='You are the quietest person on the plane. Say nothing until the main course, then say one strange, kind thing about the food.'),
 dict(n='The Bunny',st='cyrus',f=(.71,.62,.62),fi=(.76,.64,.5),job='You are a present for a little girl and you must arrive safely. Hold on to one small thing all night and give it back to the host at the end.'),
 dict(n='The Jailbird',st='plane',f=(.42,.5,.9),job='You are the plane. Every time a new dish lands on the table, announce it like a captain: please return to your seats.')]
GSTOCK=[CREAM,(244,236,214)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def jet(p,x,y,s=1.):
    """a little plane, for scores"""
    P=[(x-40*s,y),(x+30*s,y-6*s),(x+42*s,y),(x+30*s,y+6*s)]
    W=[(x-2*s,y-4*s),(x-16*s,y-30*s),(x-6*s,y-30*s),(x+14*s,y-4*s),(x+14*s,y+4*s),(x-6*s,y+30*s),(x-16*s,y+30*s),(x-2*s,y+4*s)]
    T=[(x-40*s,y),(x-46*s,y-16*s),(x-38*s,y-16*s),(x-30*s,y-2*s)]
    for q in(P,W,T):p.draw(lambda d,q=q:d.polygon(q,outline=255,width=3),INK)
EV={4:'Sandstorm. Back 2',7:'Hitch a ride. On 3',10:'Lost in the bone yard. Miss a go',13:'Tail wind. On 2',16:'Fire truck. On 3',18:'Wrong turn on the Strip. Back 4'}
def card(p,n):
    c1=(ORNG,NAVY)[n];c2=(NAVY,ORNG)[n]
    p.text(90,240,'Get the bunny home','Bevan',104,c1,'ls',1480)
    p.text(90,360,'A RACE FOR THE TABLE. ONE DIE AND A COIN EACH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone starts at the airfield with a coin on square 1. Take turns to roll and move. Land on a square with words, do what it says. First to square 20 gets the bunny home and picks the next film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i in range(20):
        r,cc=divmod(i,5);cc=cc if r%2==0 else 4-cc;x=90+cc*296;y=740+r*230
        p.box(x,y,x+276,y+210,INK,3,10)
        p.text(x+20,y+50,str(i+1),'Oswald',40,c1,'ls',100,wt=600)
        t='Airfield' if i==0 else 'Home' if i==19 else EV.get(i+1,'')
        if t:p.para(x+20,y+90,t,'BarlowCondensed-Medium',34,256,INK,1.15)
    p.text(90,1720,'PLANES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):jet(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Last one home clears the runway, and the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
def rivets(p,L,col):p.draw(lambda d:[d.ellipse((x-9,y-9,x+9,y+9),fill=255) for x,y in L],col)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else SKIN,4601,low,amt=.9,tex='Paper006');p.CREDIT=CREDIT
    D=p.on((120,128,134));p.block(0,1990,2480,2100,NAVY,0,1.);p.block(0,2124,2480,2150,ORNG,0,1.,4)
    for y in(90,1960,2190,3420):p.lines([(0,y,2480,y)],D,4);rivets(p,[(x,y+24) for x in range(40,2480,82)],D)
    for x in(110,2370):p.lines([(x,0,x,3508)],D,4);rivets(p,[(x+24,y) for y in range(60,3508,82)],D)
    None if not low else p.C.__setitem__(np.s_[1990:2150],250);None if not low else p.block(0,1990,2480,2100,NAVY,0,1.);p.block(330,190,2150,1850,(130,138,144),330,1.);p.block(400,260,2080,1780,(40,44,48),280,1.)
    p.cut(S('poe'),(.18,0,.86,1),1600,1440,1240,1020,lambda d,w,h:d.rounded_rectangle((0,0,w,h),480,fill=255),0,1.05)
    p.text(1240,2072,'YOUR CAPTAIN IS IN THE KITCHEN','Oswald',84,p.on(WHITE),'ms',2100,wt=600,sp=8)
    K=INK;p.text(1240,2480,'THIS WAY HOME','SairaStencilOne',250,p.on(NAVY),'ms',2050)
    poly(p,[(620,2590),(1660,2590),(1660,2530),(1880,2650),(1660,2770),(1660,2710),(620,2710)],ORNG)
    for i,t in enumerate(('Please return to your seats for dinner.','Tray tables down. Hands where we can see them.','The bunny does not get checked in.')):p.text(1240,2920+i*130,t,'BarlowCondensed-Bold',108,K,'ms',2100)
    p.text(1240,3370,'CON AIR TONIGHT, WITH DINNER','SairaStencilOne',116,p.on(RUST),'ms',2050)
    p.text(2440,3488,CREDIT,'CourierPrime-Regular',20,INK,'rs')
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else CARD,4603,low,amt=1.3,tex='Paper006');p.CREDIT=CREDIT
    K=p.on((96,62,30));p.lines([(0,40,2480,40),(0,3468,2480,3468)],K,6)
    if not low:
        for y in(0,3150):p.block(0,y,2480,y+330,(214,176,116),0,.6)
        p.block(1080,0,1400,600,(232,206,150),0,.75);p.block(1080,3090,1400,3508,(232,206,150),0,.75)
    else:p.lines([(1080,0,1080,300),(1400,0,1400,300)],K,4)
    p.text(130,250,'PERSONAL PROPERTY','SairaStencilOne',150,K,'ls',900);p.text(130,340,'ONE BOX. GOES HOME WITH OWNER','CourierPrime-Bold',52,K,'ls',900)
    p.stamp('INSPECTED',2000,240,5,130,RED)
    def lab(q):
        q.box(26,26,q.W-26,q.H-26,q.on(PINK),14,20);q.text(90,190,'TO','Oswald',70,INK,'ls',wt=600);q.hand(230,196,'my little girl Casey',size=200,col=PINK if False else (206,60,110),seed=3,w=1450)
        q.text(90,370,'FROM','Oswald',70,INK,'ls',wt=600);q.hand(290,376,'your daddy',size=170,col=BIRO,seed=5,w=1000);q.text(90,520,'WHAT IS IT','Oswald',70,INK,'ls',wt=600);q.hand(460,526,'you will see. happy birthday',size=150,col=BIRO,seed=6,w=1250)
        for i in range(5):q.draw(lambda d,i=i:star(d,1520+i*84,(330,390)[i%2],36,5,.42),q.on(PINK))
    p.slip(1240,790,1960,620,-1.6,WHITE,lab,4)
    def inv(q):
        q.text(60,130,'IN THE BOX','SairaStencilOne',92,INK,'ls');q.lines([(60,164,q.W-60,164)],INK,5)
        for i,(n,t,c) in enumerate((('1','Bunny, pink nose','DO NOT TOUCH'),('8','Years of letters','all from Casey'),('6','Drawings, one of a horse','it is a dog'),('1','Photo, hands off','that is my wife'),('1','Good shirt','for the day I land'),('0','Trouble','not looking for any'))):
            y=290+i*168;q.text(60,y,n,'CourierPrime-Bold',72,INK,'ls');q.text(150,y,t,'CourierPrime-Bold',60,INK,'ls',q.W-210);q.hand(160,y+82,c,size=90,col=(206,60,110) if i==0 else BIRO,seed=i,w=q.W-240)
    p.slip(690,1930,1060,1360,1.4,(250,246,230),inv,6)
    p.photo(S('cyrus'),(.6,.22,.9,1),860,1120,1790,1880,2.5,1.25,border=34,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.text(1790,2590,'WHO OPENED THIS?','PermanentMarker',90,p.on(RED),'ms',960)
    p.block(130,2760,2350,3060,(30,26,24),8,1.);p.text(1240,2965,'"Put the bunny back in the box."','SairaStencilOne',170,p.on(LEGAL),'ms',2080)
    U=lambda x:(poly(p,[(x,3180),(x+70,3290),(x+30,3290),(x+30,3390),(x-30,3390),(x-30,3290),(x-70,3290)],K))
    U(230);U(420);p.text(560,3370,'THIS WAY UP','SairaStencilOne',130,K,'ls',760);p.text(2330,3370,'FRAGILE. SOFT EARS','SairaStencilOne',130,K,'rs',860)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    W=p.on((206,216,230));ST=p.on(WHITE)
    def stitch(P):path(p,P,ST,4,26)
    p.block(0,0,CW,62,DDEN,0,1.,4);stitch([(0,46),(CW,46)])
    p.block(560,110,1130,F-40,DDEN,20,1.);stitch([(578,128),(1112,128),(1112,F-58),(578,F-58),(578,128)])
    p.block(590,160,1100,300,CREAM,4,1.);p.box(590,160,1100,300,INK,3,4)
    p.text(845,404,c['n'].upper(),'SairaStencilOne',62,ST,'ms',490);p.text(845,460,'SEAT '+str(12+k)+'. GOING HOME','BarlowCondensed-Bold',40,W,'ms',490)
    p.photo(S(c['st']),face(c['f'],.98),380,388,280,304,(-3,2.4,-2,3,-2.4,2)[k],c.get('g',1.2),border=22,credit=False)
    p.draw(lambda d:d.rounded_rectangle((250,40,310,126),14,outline=255,width=9),p.on((214,218,222)));p.text(CW-30,F-14,SHORT,'CourierPrime-Regular',14,W,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,LEGAL,0,1.,0);p.lines([(0,y,CW,y) for y in range(160,F,74)],p.on((190,200,196),(210,210,210)),2);p.lines([(44,0,44,F),(52,0,52,F)],p.on((230,120,120),(200,200,200)),2)
    p.text(80,122,'Orders from the cockpit','SairaStencilOne',60,p.on(NAVY),'ls',660);p.text(1130,122,c['n'],'BarlowCondensed-Bold',46,INK,'rs',360);job(p,c,80,184,1050,58,'BarlowCondensed-Medium',lead=1.28);p.text(80,508,'Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(RUST),'ls',1040)
def invite(k):
    p=Page(IW,IH,LEGAL,4640+k,amt=.6);p.CREDIT=SHORT;G=(70,70,76)
    p.lines([(0,y,IW,y) for y in range(256,IH,96)],(176,196,206),3);p.lines([(130,0,130,IH),(140,0,140,IH)],(226,120,120),3)
    p.block(0,0,IW,130,(206,160,60),0,1.);p.lines([(0,130,IW,130)],(150,110,40),5);p.text(540,92,'FROM SEAT '+str(12+k)+', BY AIR MAIL','SairaStencilOne',58,(80,50,20),'ms',940)
    p.hand(170,248,'Dear',size=110,col=G,seed=2)
    p.photo(S(CAST[k]['st']),face(CAST[k].get('fi',CAST[k]['f']),1.3),760,640,570,700,(-2.5,2,-2,2.5,-1.6,2)[k],CAST[k].get('g',1.18),border=22,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    for i,t in enumerate(('I am finally coming home.','Keep a plate warm for me.','I am bringing a small bunny.')):p.hand(170,1210+i*96,t,size=104,col=G,seed=i+4,w=850)
    for y,s in((1496,'Host'),(1592,'When')):p.hand(170,y,s,size=100,col=(190,60,50),seed=y)
    p.text(560,1716,'CON AIR, AFTER DINNER','SairaStencilOne',66,(120,50,24),'ms',800);p.stamp('INSPECTED',800,1822,-4,58,RED);return p
TABLE=(30,40,70);ORDER="peanuts|jerky|shrimp|cheeseburger|steak|bunny|bourbon"
META={'host':'the pilot who gets everyone home','door':('Door sign: this way home','The riveted side of the plane with Poe at the window. This way home, please return to your seats for dinner.'),'show':('The box with the bunny','A cardboard box for a little girl called Casey, a list of what is in it, the bunny in the wrong hands and one very clear instruction'),'place':('Shirt pocket place cards','Six blue prison shirts with the photo clipped on and a seat number over the pocket, and orders from the cockpit on the back'),'game':('Get the bunny home','A twenty square dice race from the airfield to home, with sandstorms and tail winds, then planes for the food'),'whole':'The Con Air kit laid out flat: a plane door sign, the box with the bunny, shirt pocket place cards, a get the bunny home race card and a letter home invite','inside':['The side of the plane for the door','The box with the bunny in it','A shirt pocket and a secret job for each guest','A get the bunny home race for the table',"A pencil letter home for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
