"""The Sandlot (1993). Summer 1962: new kid Scotty Smalls joins the neighbourhood team, then knocks his stepdad's Babe Ruth ball over the fence into the yard of the Beast.
Showpiece: the boys' plan to get the ball back, drawn on a brown paper bag. Door: the sandlot fence with a painted sign. Place: a baseball glove with the photo in the pocket. Game: dice baseball, nine innings. Invite: a night game ticket with its stub."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Sandlot (1993)";KEY='the-sandlot-1993';PRE='sl'
STILLS={
 'benny':(19,),
 'huddle':(2,),
 'beast':(9,),
 'ball':(3,),
 'night':(17,),
 'lot':(4,),
 'bat':(8,),
 'catch':(7,),
 'plate':(14,)
}
CREDIT="The Sandlot (1993), 20th Century Fox. Still via TMDB.";SHORT='The Sandlot (1993). Still via TMDB.'
INK=(28,30,40);BLUE=(30,58,132);RED=(184,38,40);SAND=(226,200,152);KRAFT=(196,158,110);FENCE=(44,112,104);DFENCE=(30,80,74);CREAM=(248,242,226);LEATH=(156,94,48);DLEATH=(92,52,26);WOOD=(214,186,140)
S=lambda i:f'sl-{i}'
CAST=[dict(n='Benny Rodriguez',st='benny',crop=(0.28,0.04,0.76,0.9),g=1.0,job='You are the best player on the lot and the kindest. Find the person who looks most left out and bring them into the game. Never brag about it.'),
 dict(n='Squints Palledorous',st='huddle',crop=(0.22,0.6,0.4,0.96),g=1.05,job='You have thick glasses and big plans. Fall for someone across the table, out loud, then grin like it was all part of the plan.'),
 dict(n='Hercules, the Beast',st='beast',crop=(0.18,0.02,0.46,0.54),g=1.0,job='Everyone is scared of you and nobody has met you. Guard one thing on the table all night. Give it back the moment someone asks nicely.'),
 dict(n='The Ball',st='catch',crop=(0.38,0.3,0.72,0.97),g=1.15,job='You were signed by Babe Ruth, and nobody here knows what that means. Tell one person quietly what you are worth. Stay away from fences.'),
 dict(n='The Sandlot',st='lot',crop=(0.12,0.3,0.86,1.0),g=1.0,job='You are the field and everything happens on you. If the talk stops, start a new game. Nobody goes home before dark.'),
 dict(n='The Fourth of July',st='night',crop=(0.2,0.0,0.76,0.98),g=1.15,job='You only come once a year, and you light up the sky. When the best dish arrives, lead the table in a long ooh and a longer aah.')]
stock=lambda k:CREAM
NAME=dict(x=540,y=300,w=580,s=112)
GSTOCK=[CREAM,(240,240,230)]
DISH=dict(x=130,y=(1610,1700),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1215,w=640,s=104,f='felt',rot=-1,col=[28,30,40],a='m'),host=dict(x=330,y=1600,w=560,s=74),day=dict(x=330,y=1710,w=330,s=74),time=dict(x=780,y=1710,w=200,s=74))
def fence(p,x0,y0,x1,y1,w=90,seed=3):
    """green corrugated fence, flat stripes"""
    if p.low:return
    r=np.random.default_rng(seed);p.block(x0,y0,x1,y1,FENCE,0)
    for x in range(x0,x1,w):p.block(x+w*.55,y0,x+w*.8,y1,DFENCE,0,.5)
    for i in range(3):x=int(r.uniform(x0,x1-300));p.block(x,y0,x+3*w,y1,(int(150*r.uniform(.8,1)),104,64),0,.55)
def glove(p,cx,cy,s=1.,col=LEATH,edge=DLEATH):
    """a fielder's glove, palm up, drawn flat: fanned fingers laced at the tips, a webbed thumb, a wrist strap"""
    im=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(im);z=lambda a,b:(cx+a*s,cy+b*s)
    F=[(-112,-236,-14),(-38,-262,-5),(38,-262,5),(112,-236,14)]
    for a,b,r in F:
        f=Image.new('L',(int(86*s),int(320*s)),0);ImageDraw.Draw(f).rounded_rectangle((0,0,int(86*s)-1,int(320*s)-1),int(43*s),fill=255);f=f.rotate(-r,expand=True,resample=Image.BICUBIC)
        im.paste(255,(int(cx+a*s-f.width/2),int(cy+b*s)),f)
    d.ellipse(z(-170,-120)+z(170,200),fill=255);d.rounded_rectangle(z(-120,150)+z(120,250),int(30*s),fill=255)
    th=Image.new('L',(int(150*s),int(300*s)),0);ImageDraw.Draw(th).ellipse((0,0,int(150*s)-1,int(300*s)-1),fill=255);th=th.rotate(34,expand=True,resample=Image.BICUBIC);im.paste(255,(int(cx-290*s),int(cy-190*s)),th)
    m=np.asarray(im,np.float32)/255;k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9));e=np.clip(cv2.dilate(m,k)-cv2.erode(m,k),0,1)
    if not p.low:p.paint(blur(m,.8),col,.97,wear=False)
    p.paint(blur(e,.8),p.c(edge),.9)
    E=p.on(edge,TONER);L=p.on((238,224,196),TONER)
    p.lines([(*z(-160,-120+i*34),*z(-200,-100+i*34)) for i in range(3)],L,5)
    for (a,b,r),(c,dd,_) in zip(F,F[1:]):
        x=(a+c)/2;p.lines([(*z(x-18,b+40),*z(x+18,b+80)),(*z(x+18,b+40),*z(x-18,b+80))],L,5)
    p.lines([(*z(a,b+70),*z(a+r*2.5,b+200)) for a,b,r in F],E,4)
    if not p.low:p.block(*z(-120,180),*z(120,250),edge,int(20*s),.9)
    p.box(*z(-120,180),*z(120,250),E,4,int(20*s));p.box(*z(70,196),*z(102,234),L,4,4)
def smore(p,x,y,r=34):
    """a s'more side on: biscuit, chocolate, marshmallow, biscuit"""
    for a,b,c in((-r*.95,-r*.55,(204,156,96)),(r*.55,r*.95,(204,156,96))):
        if not p.low:p.block(x-r,y+a,x+r,y+b,c,6)
        p.box(x-r,y+a,x+r,y+b,p.on((120,80,40),TONER),3,6)
    if not p.low:p.block(x-r*.8,y-r*.55,x+r*.8,y-r*.25,(86,50,30),3)
    p.draw(lambda d:d.rounded_rectangle((x-r*.9,y-r*.3,x+r*.9,y+r*.55),int(r*.3),outline=255,width=3),p.on((150,140,130),TONER))
def dense(P,k=24):
    """more points along each side, so a hand line keeps its corners"""
    Q=[]
    for (a,b),(c,d) in zip(P,P[1:]):Q+=[(a+(c-a)*t,b+(d-b)*t) for t in np.linspace(0,1,k,endpoint=False)]
    return Q+[P[-1]]
def door(low):
    p=Page(2480,3508,(250,250,250) if low else FENCE,601,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    fence(p,0,0,2480,3508,110,7)
    p.block(160,170,2320,1000,WOOD,10);p.box(190,200,2290,970,p.on(DLEATH,TONER),6,6)
    for x,y in((220,230),(2260,230),(220,940),(2260,940)):p.draw(lambda d,x=x,y=y:d.ellipse((x-14,y-14,x+14,y+14),fill=255),INK)
    p.text(1240,560,'The Sandlot','Yellowtail',330,p.on(BLUE,TONER),'ms',1900)
    p.hand(1240,800,'dinner, a film and a ball game',font='PermanentMarker',size=110,col=p.on(RED,TONER),seed=3,a='m',w=1900)
    p.photo(S('huddle'),(.0,.0,1,1),1880,1058,1240,1700,-1.2,1.05,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.block(240,2380,2240,3260,CREAM,8);p.box(270,2410,2210,3230,p.on(BLUE,TONER),4,6)
    p.text(1240,2540,'HOUSE RULES','Bungee',110,p.on(RED,TONER),'ms',1800)
    for i,t in enumerate(('Wipe your feet. The sand gets everywhere.','Anything over the fence stays over the fence.','Nobody goes home until it is too dark to see.','Grown ups welcome, if they can catch.')):p.text(1240,2700+i*120,t,'BarlowCondensed-Medium',84,INK,'ms',1800)
    p.text(1240,3170,'THE SANDLOT TONIGHT, WITH DINNER','Bungee',70,p.on(BLUE,TONER),'ms',1800)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else KRAFT,603,low,tex='Paper006',amt=.7,folds=(1754,));p.CREDIT=CREDIT
    MK=p.on((34,30,30),TONER);RD=p.on(RED,TONER);BL=p.on(BLUE,TONER)
    p.hand(170,330,'THE PLAN',font='PermanentMarker',size=230,col=MK,seed=1,rot=-1,w=1500)
    p.hand(180,470,'to get the Babe Ruth ball back from the Beast',font='GochiHand',size=96,col=BL,seed=2,w=1900,rot=-.5)
    p.hand(2280,300,'TOP SECRET',font='PermanentMarker',size=90,col=RD,seed=4,a='r',rot=4,w=640)
    # the map
    r=np.random.default_rng(3);Q=[(x+r.normal(0,2.5),y+r.normal(0,2.5)) for x,y in dense([(140,560),(2340,560),(2340,1720),(140,1720),(140,560)],30)];p.lines([(*a,*b) for a,b in zip(Q,Q[1:])],MK,6)
    hx,hy=520,1420;B=[(hx,hy),(hx+260,hy-260),(hx,hy-520),(hx-260,hy-260)]
    p.strike(dense(B+[B[0]]),MK,8)
    for x,y in B:p.box(x-26,y-26,x+26,y+26,MK,5)
    p.hand(hx,1660,'THE SANDLOT',font='PermanentMarker',size=80,col=MK,seed=5,a='m',w=600)
    fx=1220;p.lines([(fx,600,fx,1700),(fx+16,600,fx+16,1700)],MK,7);p.lines([(fx-14,y,fx+30,y) for y in range(620,1700,46)],MK,3)
    p.hand(fx+60,1590,'THE FENCE',font='PermanentMarker',size=64,col=MK,seed=6,w=520)
    p.hand(fx+60,1666,'too high to climb',font='GochiHand',size=56,col=BL,seed=7,w=520)
    p.box(fx-6,1240,fx+22,1300,RD,6);p.strike([(fx+40,1290),(fx+200,1370)],RD,6);p.hand(fx+60,1440,'hole. look here',font='GochiHand',size=60,col=RD,seed=8,w=520)
    p.strike(dense([(1880,700),(2260,700),(2260,960),(1880,960),(1880,706)]),MK,6);p.lines([(1860,700,2070,610),(2070,610,2280,700)],MK,6)
    p.hand(2070,820,"MR. MERTLE'S",font='GochiHand',size=60,col=MK,seed=9,a='m',w=340);p.hand(2070,900,'HOUSE',font='GochiHand',size=60,col=MK,seed=19,a='m',w=340)
    p.strike([(1880+150*np.cos(t)*(1+.08*np.sin(5*t)),1330+110*np.sin(t)) for t in np.linspace(0,7.4,70)],MK,8)
    p.hand(1880,1365,'THE BEAST',font='PermanentMarker',size=64,col=RD,seed=10,a='m',w=270,rot=-2)
    p.lines([(1880+x*.6,1220-x,1898+x*.6,1232-x) for x in range(0,150,26)],MK,5);p.hand(1990,1160,'chain (we hope)',font='GochiHand',size=52,col=BL,seed=11,w=380,rot=-3)
    bx,by=1520,1000;p.strike([(bx-46,by-46),(bx+46,by+46)],RD,12);p.strike([(bx+46,by-46),(bx-46,by+46)],RD,12)
    p.hand(bx+80,by+30,'THE BALL!!',font='PermanentMarker',size=70,col=RD,seed=12,w=360,rot=-3)
    arc=[(hx+np.cos(t)*0+(bx-hx)*u,hy-u*(hy-by)-np.sin(np.pi*u)*420) for u,t in zip(np.linspace(0,1,40),np.zeros(40))]
    for i in range(0,38,3):p.strike(arc[i:i+2],BL,9)
    p.hand(560,800,'Smalls hit it here',font='GochiHand',size=62,col=BL,seed=13,w=500,rot=-4)
    # the plans
    L=[('PLAN A.','two vacuums and a long pipe through the fence.',True),('PLAN B.','lower somebody over on a rope. pull him up fast.',True),('PLAN C.','science against nature. the erector set grabber.',True),('PLAN D.','Benny goes over in new P.F. Flyers. then RUN.',False)]
    for i,(a,b,x) in enumerate(L):
        y=1930+i*190;p.hand(170,y,a,font='PermanentMarker',size=80,col=MK,seed=20+i,w=330)
        s=p.hand(500,y,b,font='GochiHand',size=76,col=BL,seed=30+i,w=1300)
        if x:p.strike([(490,y-26),(1000,y-34),(1500,y-22),(1800,y-30)],RD,7);p.hand(1820,y+4,'NO',font='PermanentMarker',size=74,col=RD,seed=40+i,rot=-6)
    p.strike([(1000+900*np.cos(t),2500+110*np.sin(t)) for t in np.linspace(-.3,6.1,80)],RD,6);p.hand(1910,2600,'this one',font='GochiHand',size=70,col=RD,seed=50,rot=-4,w=500)
    p.hand(170,2790,'meanwhile: new ball, write the name on it ourselves.',font='GochiHand',size=70,col=BL,seed=51,w=1440)
    p.hand(170,2890,"hide it from Smalls's stepdad. do NOT tell him.",font='GochiHand',size=70,col=BL,seed=52,w=1440)
    p.photo(S('beast'),(.06,.0,.62,1),760,546,1980,3080,4,1.0,border=18,tapes=((0,-1,88),))
    p.hand(1980,3430,'this is him. for real.',font='GochiHand',size=60,col=MK,seed=53,a='m',w=700)
    p.photo(S('bat'),(.0,.0,1,1),700,394,620,3170,-4,1.0,border=16,tapes=((0,-1,92),))
    p.hand(1040,3300,'Benny. fastest kid',font='GochiHand',size=58,col=MK,seed=54,w=640,rot=-2);p.hand(1040,3384,'on the sandlot',font='GochiHand',size=58,col=MK,seed=55,w=640,rot=-2)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,p.on(BLUE,TONER),4,10)
    glove(p,275,292,.86)
    p.cut(S(c['st']),c['crop'],210,210,276,322,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((276-108,322-108,276+108,322+108),outline=255,width=6),p.on((240,236,226),TONER))
    p.lines([(540,380,CW-80,380)],INK,3)
    p.text(540,440,'BATTING '+('1ST','2ND','3RD','4TH','5TH','6TH')[k]+'. '+c['n'].upper(),'BarlowCondensed-Bold',40,p.on(RED,TONER),'ls',570)
    p.text(540,490,'The Sandlot, summer 1962','BarlowCondensed-Medium',34,INK,'ls',570)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,BLUE,0)
    p.text(60,90,'Your signal from the coach','Yellowtail',62,p.on(CREAM,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(SAND,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep it under your cap until the last out.','BarlowCondensed-Medium',34,p.on(BLUE,TONER),'ls',1060)
DICE=[('2','Over the fence. Home run, ball gone'),('3','Triple'),('4','Strike out'),('5','Single'),('6','Ground out'),('7','Fly out'),('8','Single'),('9','Pop up. Out'),('10','Double'),('11','Walk'),('12','Home run')]
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,250,'Dice baseball','Yellowtail',190,c1,'ls',1300)
    p.strike([(110,300),(600,290),(1100,300),(1400,282)],c2,9)
    p.draw(lambda d:d.ellipse((1420,110,1580,270),outline=255,width=6),INK);p.draw(lambda d:[d.arc((1330,120,1470,260),-50,50,fill=255,width=5),d.arc((1530,120,1670,260),130,230,fill=255,width=5)],c2)
    p.lines([(1462,150+i*22,1478,146+i*22) for i in range(4)]+[(1538,150+i*22,1522,146+i*22) for i in range(4)],c2,3)
    p.text(90,380,'NINE INNINGS. FOR TWO. BRING TWO DICE','Bungee',40,INK,'ls',1480)
    p.para(90,460,'Take turns at bat, three outs an inning. Roll both dice and read the chart. Keep a coin on the diamond for each runner. Runners move as many bases as the batter. Every run home goes in the box. Most runs after nine innings picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    # the diamond
    cx,cy=420,1110;D=[(cx,cy+300),(cx+300,cy),(cx,cy-300),(cx-300,cy)]
    if not p.low:p.draw(lambda d:d.polygon(D,fill=255),SAND,.9)
    p.draw(lambda d:d.polygon(D,outline=255,width=6),INK)
    for i,(x,y) in enumerate(D):
        if i:
            if not p.low:p.draw(lambda d,x=x,y=y:d.polygon([(x,y-40),(x+40,y),(x,y+40),(x-40,y)],fill=255),(252,250,244))
            p.draw(lambda d,x=x,y=y:d.polygon([(x,y-40),(x+40,y),(x,y+40),(x-40,y)],outline=255,width=4),INK)
        else:p.draw(lambda d,x=x,y=y:d.polygon([(x-36,y-30),(x+36,y-30),(x+36,y),(x,y+30),(x-36,y)],outline=255,width=4),INK)
    for t,(x,y) in zip(('HOME','1ST','2ND','3RD'),((cx,cy+390),(cx+300,cy+86),(cx,cy-350),(cx-300,cy+86))):p.text(x,y,t,'Bungee',34,c1,'ms')
    p.text(cx,cy+20,'coins here','BarlowCondensed-Medium',38,(120,110,100),'ms')
    # the chart
    x0=820;p.text(x0,720,'ROLL','Bungee',36,c1,'ls');p.text(x0+150,720,'WHAT HAPPENS','Bungee',36,c1,'ls');p.lines([(x0,740,1570,740)],INK,4)
    for i,(a,b) in enumerate(DICE):
        y=800+i*62;p.text(x0+40,y,a,'Bungee',40,INK,'ms');p.text(x0+150,y,b,'BarlowCondensed-Medium',40,c2 if a in('2','12') else INK,'ls',600)
        p.lines([(x0,y+16,1570,y+16)],(190,184,170),2)
    # food
    p.box(90,1500,1570,1760,INK,4,14)
    p.text(130,1555,"S'MORES FOR THE FOOD, OUT OF FIVE",'Bungee',34,c2,'ls',1300)
    for i in(0,1):
        for q in range(5):smore(p,940+q*130,DISH['y'][i]-14,34)
    # the line score
    y=1860;cw=100;X=[90+260+i*cw for i in range(11)]
    if not p.low:p.block(90,y,1570,y+80,c1,6)
    p.text(130,y+56,'INNING','Bungee',32,p.on(CREAM,TONER),'ls',220)
    for i in range(10):p.text(X[i]+cw//2,y+58,str(i+1) if i<9 else 'R','Bungee',38,p.on(CREAM,TONER),'ms')
    for r,t in enumerate(('YOU','THEM')):
        yy=y+80+r*110;p.text(130,yy+74,t,'Bungee',40,INK,'ls',200)
        for i in range(10):p.box(X[i]+6,yy+12,X[i]+cw-6,yy+100,INK,3 if i<9 else 6,6)
    p.text(90,2300,'Rained out? It never rains on the sandlot. Ties go to extra innings.','BarlowCondensed-Medium',40,INK,'ls',1480)
IST=['night','ball','bat','lot','plate','catch'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.05,.0,.95,1)];IG=[1.15,1.0,1.0,1.0,1.0,1.0]
SEAT=['on the fence','the bleachers','behind home plate','left field','the dugout bench','by the hole in the fence']
def invite(k):
    p=Page(IW,IH,FENCE,640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    fence(p,0,0,IW,IH,80,60+k)
    T=(100,110,980,1830);p.block(*T,CREAM,10)
    for x,y in((100,1440),(980,1440)):p.draw(lambda d,x=x,y=y:d.ellipse((x-34,y-34,x+34,y+34),fill=255),FENCE,1.)
    p.lines([(x,1440,x+14,1440) for x in range(150,940,28)],(120,120,120),3)
    p.block(100,110,980,250,BLUE,10);p.text(540,215,'ADMIT ONE','Bungee',84,CREAM,'ms',800)
    p.text(540,400,'The Sandlot','Yellowtail',120,RED,'ms',800)
    p.text(540,470,'THE NIGHT GAME. DINNER AND A FILM','BarlowCondensed-Bold',40,INK,'ms',780)
    p.photo(S(IST[k]),ICR[k],720,405,540,740,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,1020,'SEAT: '+SEAT[k].upper(),'Bungee',40,BLUE,'ms',780)
    p.lines([(220,1240,860,1240)],INK,3)
    p.text(540,1320,'PLAYING AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',40,RED,'ms',780)
    p.text(540,1400,'No refunds if it goes over the fence.','BarlowCondensed-Medium',36,INK,'ms',780)
    p.text(540,1520,'STUB. KEEP THIS','Bungee',36,RED,'ms',780)
    for y,s in((1600,'HOST'),(1710,'WHEN')):p.text(170,y,s,'Bungee',30,INK,'ls',150);p.lines([(330,y+16,880,y+16)],INK,3)
    p.text(540,1790,'Summer 1962. Bring a glove.','BarlowCondensed-Medium',34,BLUE,'ms',780)
    return p
TABLE=(40,92,86);ORDER="s'mores|hot dog|lemonade|peanuts|cheeseburger|cotton candy"
META={'host':'the kid who said it was just a ball','door':('Door sign: the sandlot fence','The green sandlot fence with a painted sign and the house rules: wipe your feet, anything over the fence stays over the fence. The Sandlot tonight.'),'show':('The plan to get the ball back','The boys\' plan to get the Babe Ruth ball back from the Beast, drawn on a brown paper bag: the map over the fence, plans A to C crossed out, and Benny in new P.F. Flyers'),'place':('Baseball glove place cards with a secret job','Six baseball gloves with a photo in the pocket and a secret signal from the coach on the back'),'game':('Dice baseball','Nine innings of dice baseball for two, with a diamond for runners and a line score, then s\'mores for the food'),'whole':'The Sandlot kit laid out flat: the sandlot fence door sign, the plan to get the ball back, baseball glove place cards, a dice baseball card and a night game ticket invite','inside':['A sandlot fence sign for the door','The plan to get the ball back from the Beast','A baseball glove and a secret signal for each guest','A dice baseball card for every two guests','A night game ticket invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
