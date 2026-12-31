"""Cars (2006). A hotshot race car gets stuck in a forgotten Route 66 town and learns to slow down.
Showpiece: the traffic court order to fix the road, with the road being laid down the side. Door: a big neon arrow at night. Place: a racing tyre. Game: pit stop, swap everything with the clock running. Invite: a tow slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Cars (2006)";KEY='cars-2006';PRE='cs'
STILLS={'lightning':(13,),'mater':(7,),'doc':(14,),'sally':(21,),'pit':(12,),'cafe':(29,),'court':(31,),'drive':(2,)
}
CREDIT="Cars (2006), Pixar Animation Studios. Still via TMDB.";SHORT='Cars (2006). Still via TMDB.'
INK=(26,20,20);RED=(206,36,30);TEAL=(30,150,160);SAND=(230,170,100);CREAM=(248,240,228);DARK=(30,20,22)
S=lambda i:f'cs-{i}'
NIGHT=(24,22,50);ORNG=(240,120,36);NPINK=(255,90,130);NTEAL=(80,240,220);NYEL=(255,214,90);TAR=(38,38,42);COURT=(242,234,208);BRN=(96,58,30);TOWY=(250,222,120);RUSTY=(150,78,36);SKY=(150,196,214)
stock=lambda k:((236,206,150),(206,176,140),(178,196,220),(196,214,234),(246,224,140),(170,220,210))[k]
NAME=dict(x=620,y=262,w=480,s=116)
FIELDS=dict(guest=dict(x=330,y=566,w=670,s=136,f='felt',rot=-1,col=[30,26,24]),host=dict(x=330,y=700,w=670,s=100,col=[26,48,142]),day=dict(x=330,y=820,w=380,s=100,col=[26,48,142]),time=dict(x=760,y=820,w=240,s=100,col=[26,48,142]))
CAST=[dict(n='Lightning',st='lightning',f=(.51,.53,.86),job='You are very fast and a bit full of yourself. Try to finish every course first, then slow down for dessert.'),
 dict(n='Mater',st='mater',f=(.24,.52,.8),fi=(.22,.5,.72),job='You are everyone\'s best friend. Tell a tall tale that nobody can quite believe.'),
 dict(n='Doc',st='doc',f=(.2,.58,.74),fi=(.2,.56,.7),job='You have seen it all. Give some quiet advice to whoever is rushing their food.'),
 dict(n='Sally',st='sally',f=(.29,.57,.66),fi=(.28,.56,.6),g=1.35,job='You love the old town. Suggest a slow drive somewhere nice after dinner.'),
 dict(n='Luigi and Guido',st='pit',f=(.56,.52,.98),job='You are the pit crew, and you have waited for this. Clear and reset the plates between courses, fast.'),
 dict(n='The Cafe',st='cafe',f=(.36,.44,.8),g=1.35,job='You serve the best fuel in town. Make sure every glass stays topped up.')]
GSTOCK=[CREAM,(240,232,214)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def flag(p,x,y,s=1.):
    """a little chequered flag, for scores"""
    p.lines([(x-20*s,y-26*s,x-20*s,y+28*s)],INK,3)
    p.draw(lambda d:d.rectangle((x-20*s,y-26*s,x+22*s,y+2*s),outline=255,width=3),INK,1.)
    for i in range(3):
        for j in range(2):
            if (i+j)%2==0:p.draw(lambda d,i=i,j=j:d.rectangle((x-20*s+i*14*s,y-26*s+j*14*s,x-6*s+i*14*s,y-12*s+j*14*s),fill=255),INK,1.)
def card(p,n):
    c1=(RED,TEAL)[n];c2=(TEAL,RED)[n]
    p.text(90,240,'Pit stop','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'FOUR TYRES. ONE CLOCK','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Your four tyres are your fork, knife, spoon and glass. When the pit chief says go, swap all four with the person on your left, then sit back with your hands up. The pit chief times you on a phone. Drop anything and add five seconds. Fastest stop wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'PIT TIMES','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Crew '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',300);p.lines([(400,y+10,900,y+10)],(150,140,130),2);p.text(940,y,'seconds','BarlowCondensed-Medium',40,INK,'ls',300)
    p.text(90,1450,'FASTEST','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'FLAGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,150,140),2)
        for q in range(5):flag(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Slowest pit stop does the dishes, in the slow lane.','BarlowCondensed-Medium',42,INK,'ls',1480)
def tube(p,P,col,w=14):
    if p.low:p.draw(lambda d:d.line(P,fill=255,width=6,joint='curve'),TONER);return
    for a,b,s in((w+16,.45,34),(w+6,.7,10),(w,1.,1)):p.draw(lambda d:d.line(P,fill=255,width=a,joint='curve'),col,b,s)
    p.draw(lambda d:d.line(P,fill=255,width=w//2,joint='curve'),(255,250,245),.9,2)
def bulbs(p,P,gap,r):
    P=np.array(P,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];Q=[(np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])) for t in np.arange(0,s[-1],gap)]
    if not p.low:p.draw(lambda d:[d.ellipse((x-r*1.3,y-r*1.3,x+r*1.3,y+r*1.3),fill=255) for x,y in Q],(255,190,80),.7,14)
    p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),fill=255) if not p.low else d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=4) for x,y in Q],(255,246,206),1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else NIGHT,4951,low,amt=.6);p.CREDIT=CREDIT;W=p.on((255,250,236));r=np.random.default_rng(5)
    if not low:
        p.draw(lambda d:[d.ellipse((x,y,x+q,y+q),fill=255) for x,y,q in zip(r.integers(0,2480,170),r.integers(0,1900,170),r.integers(3,9,170))],(220,216,250),.8)
    for x in(640,760):p.block(x,1500,x+50,2110,(70,64,90),0,1.,5)
    # the arrow: over the top, round the side and down to the door
    A=[(330,1250),(330,560),(480,280),(780,170),(1900,170),(2140,300),(2230,560),(2230,1080),(2390,1080),(2080,1500),(1770,1080),(1930,1080),(1930,640),(1840,500),(1700,450),(860,450),(700,520),(630,640),(630,1250)]
    poly(p,A,RED,1.,10,(255,190,90) if not low else INK);bulbs(p,[(480,1190),(480,600),(590,400),(820,310),(1860,310),(2020,400),(2080,580),(2080,1330)],104,24)
    wipe(p,280,740,1740,1760)
    p.block(280,740,1740,1700,(16,90,96),60,1.,10);p.box(310,770,1710,1670,p.on(NTEAL),8,44)
    p.text(1010,1060,'Slow down.','Lobster',300,W,'ms',1260);p.text(1010,1290,'Eat here.','Lobster',250,p.on(NYEL),'ms',1200)
    p.text(1010,1470,'NO SPEEDING BETWEEN COURSES','Oswald',86,W,'ms',1240,wt=600);p.text(1010,1590,'FRESH OIL, HOT CHIPS, GOOD COMPANY','Oswald',70,p.on(NTEAL),'ms',1240,wt=600)
    p.bleed(S('sally'),(0,0,1,1),0,1860,2480,1395,1.35);tube(p,[(0,1860),(2480,1860)],NPINK,14)
    p.block(0,3255,2480,3508,(16,14,34),0,1.);tube(p,[(0,3255),(2480,3255)],NTEAL,14);p.text(1240,3430,'Cars tonight, with dinner','Lobster',160,p.on(NYEL),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else COURT,4953,low,amt=.9,folds=(1754,));p.CREDIT=CREDIT;K=p.on(BRN);r=np.random.default_rng(8)
    p.box(50,50,1660,3458,K,9);p.box(74,74,1636,3434,K,3)
    p.text(855,270,'TRAFFIC COURT','Bevan',178,K,'ms',1440);p.text(855,360,'RADIATOR SPRINGS. DOC PRESIDING','Oswald',68,INK,'ms',1400,wt=600,sp=4);p.lines([(130,400,1580,400),(130,412,1580,412)],K,4)
    for i,(a,b) in enumerate((('ACCUSED','the red one. loud'),('CHARGE','tore up our road'),('PLEA','do you know who I am?'),('ANSWER','no'))):
        y=530+i*130;p.text(130,y,a,'Oswald',58,K,'ls',wt=600);p.hand(420,y+4,b,size=140,seed=i+2,w=1150);p.lines([(400,y+34,1580,y+34)],K,3)
    p.photo(S('court'),(.02,0,1,1),1270,670,855,1452,-1.2,1.04,border=32,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.text(855,1990,'SENTENCE','Bevan',120,p.on(RED),'ms',900);p.block(130,2030,1580,2240,RED,10,1.);p.text(855,2188,'FIX THE ROAD','Bevan',170,p.on(WHITE),'ms',1360)
    p.hand(855,2345,'all of it. then we will talk about lunch',size=130,a='m',seed=20,w=1420)
    p.photo(S('drive'),(.1,.12,.9,.96),1160,590,855,2812,1.2,1.05,border=32,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.hand(855,3240,'turn right to go left. he will get it',size=116,a='m',seed=21,w=1380,col=(30,40,110));p.hand(1500,3390,'Doc',size=170,a='r',seed=22,w=400,col=(30,40,110));p.text(160,3380,'JUDGE, TOWN DOCTOR, MECHANIC','Oswald',50,K,'ls',900,wt=600)
    # the road
    X0_,X1_=1760,2380;wob=lambda y,a:a+10*np.sin(y/170)+5*np.sin(y/61);Y=np.arange(0,3509,20)
    if not low:
        poly(p,[(wob(y,X0_-34),y) for y in Y]+[(wob(y,X1_+34),y) for y in Y[::-1]],(176,140,96),.75);poly(p,[(wob(y,X0_),y) for y in Y if y<=2640]+[(wob(y,X1_),y) for y in Y[::-1] if y<=2640],TAR)
        old=[(wob(y,X0_+10),y) for y in Y if y>=2640]+[(wob(y,X1_-10),y) for y in Y[::-1] if y>=2640];poly(p,old,(142,134,122))
        for i in range(34):
            x,y=r.uniform(X0_+40,X1_-60),r.uniform(2700,3480);t0=r.uniform(0,6.28);th=t0+np.cumsum(r.normal(0,.45,9));q=np.cumsum(np.c_[np.cos(th),np.sin(th)]*r.uniform(16,46,(9,1)),0)+(x,y);q[:,0]=np.clip(q[:,0],X0_+30,X1_-30);path(p,[tuple(v) for v in q],(84,76,66),int(r.integers(4,9)));a=th[4]+r.choice((-1,1))*.9;b=q[4];path(p,[tuple(b),(np.clip(b[0]+60*np.cos(a),X0_+30,X1_-30),b[1]+60*np.sin(a)),(np.clip(b[0]+110*np.cos(a+.3),X0_+30,X1_-30),b[1]+110*np.sin(a+.3))],(84,76,66),4)
        smudge(p,2070,1300,760,2700,(66,66,72),3,.35)
        n=np.linspace(X0_,X1_,60);poly(p,[(X0_,2560)]+[(x,2640+44*abs(np.sin((x-X0_)/58))+r.uniform(0,14)) for x in n]+[(X1_,2560)],TAR)
    else:path(p,[(wob(y,X0_),y) for y in Y],TONER,7);path(p,[(wob(y,X1_),y) for y in Y],TONER,7);p.lines([(X0_,2640,X1_,2640)],TONER,7)
    p.draw(lambda d:[d.rectangle((2060,y,2082,y+110),fill=255) for y in range(60,2560,210) if not any(abs(y+55-q)<190 for q in(300,860,1420,1980,2420))],p.on(NYEL),.95)
    for i,(d,t) in enumerate((('DAY 1','too fast. dig it up'),('DAY 2','better. still wonky'),('DAY 3','slower is quicker, funny that'),('DAY 4','went for a drive'),('DAY 5','smoothest road in the county'))):
        y=(300,860,1420,1980,2420)[i];wipe(p,1790,y-130,2360,y+120);p.text(2070,y-20,d,'Oswald',130,p.on(NYEL),'ms',500,wt=600);L=wrap(t,'BarlowCondensed-Bold',74,520)
        for j,l in enumerate(L):p.text(2070,y+66+j*72,l,'BarlowCondensed-Bold',74,p.on(WHITE),'ms',540)
    wipe(p,1800,2940,2350,3200);p.block(1800,2900,2340,3180,ORNG,14,1.);p.text(2070,3020,'STILL TO DO','Oswald',84,p.on(WHITE),'ms',480,wt=600);p.text(2070,3120,'after dessert','BarlowCondensed-Bold',80,p.on(WHITE),'ms',480)
    return p.out('show-black' if low else 'show')
def checks(p,x0,y0,x1,y1,s,col=INK):
    p.draw(lambda d:[d.rectangle((x,y,min(x+s,x1)-1,min(y+s,y1)-1),fill=255) for i,x in enumerate(range(x0,x1,s)) for j,y in enumerate(range(y0,y1,s)) if (i+j)%2==0],col,.95)
def front(p,k,c):
    p.block(0,F-64,CW,F,WHITE,0,1.,0);checks(p,0,F-64,CW,F,32)
    if not p.low:
        smudge(p,300,455,460,70,(30,26,24),k+2,.5)
    cx,cy=300,250;p.cut_dot(cx,cy,226,(34,34,38) if not p.low else WHITE,INK,6)
    if not p.low:p.draw(lambda d:[d.line((cx+206*np.cos(a),cy+206*np.sin(a),cx+224*np.cos(a+.05),cy+224*np.sin(a+.05)),fill=255,width=5) for a in np.linspace(0,2*np.pi,60)],(74,74,80))
    p.draw(lambda d:d.ellipse((cx-190,cy-190,cx+190,cy+190),outline=255,width=12),p.on((240,236,226)));p.cut_dot(cx,cy,172,((206,36,30),RUSTY,(40,60,120),(90,130,190),(230,180,40),(30,150,160))[k] if not p.low else WHITE,INK,4)
    p.cut(S(c['st']),face(c['f'],1.),310,310,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06))
    for a in np.linspace(0,2*np.pi,6)[:5]+.3:p.cut_dot(cx+163*np.cos(a),cy+163*np.sin(a),9,(210,210,206),INK,2)
    p.text(860,108,'PIT CREW. NUMBER '+str(11+k*7),'Oswald',50,INK,'ms',520,wt=600);p.block(590,138,1130,322,WHITE,12,1.);p.box(590,138,1130,322,p.on(RED),7,12)
    p.text(860,418,c['n'],'Lobster',86,p.on(RED),'ms',540);p.text(CW-24,F-78,SHORT,'CourierPrime-Regular',14,INK,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,56,WHITE,0,1.,0);checks(p,0,0,CW,56,28);p.text(60,152,'Team orders','Lobster',88,p.on(RED),'ls',640);p.text(CW-60,152,c['n'],'BarlowCondensed-Bold',48,INK,'rs',400);p.lines([(60,180,CW-60,180)],p.on(RED),5);job(p,c,60,212,1060,58,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Radio silence. Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(TEAL),'ls',1060)
def invite(k):
    p=Page(IW,IH,TOWY,4960+k,tex='Paper006',amt=.8);p.CREDIT=SHORT;K=(110,50,20)
    p.box(40,40,IW-40,IH-40,K,7);p.text(540,190,'TOW SLIP','Bevan',170,K,'ms',900);p.text(540,270,'DAY OR NIGHT, FORWARDS OR BACKWARDS','Oswald',50,K,'ms',900,wt=600);p.lines([(70,304,1010,304),(70,316,1010,316)],K,4)
    p.text(80,400,'NO. '+str(6600+k),'CourierPrime-Bold',58,RED,'ls');p.stamp('HOOKED',830,392,4,66,RED)
    for y,s in((572,'WHO'),(706,'TOWED BY'),(826,'PICK UP')):p.text(80,y,s,'Oswald',50,K,'ls',230,wt=600);p.lines([(320,y+26,1000,y+26)],K,3)
    c=CAST[k];p.photo(S(c['st']),face(c.get('fi',c['f']),1.3),640,480,540,1252,(1.4,-1.6,1.2,-1.4,1.6,-1.2)[k],c.get('g',1.06),border=20,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.text(80,1626,'DROP OFF: OUR TABLE. CHARGE: NONE, BRING PIE','Oswald',46,K,'ls',920,wt=600);p.lines([(70,1660,1010,1660)],K,4)
    p.text(540,1762,'Cars, after dinner','Lobster',104,RED,'ms',880);p.text(540,1836,'You were going too fast anyway.','BarlowCondensed-Medium',52,K,'ms',880);smudge(p,980,1560,240,300,(40,30,24),k+3,.35);return p
TABLE=(44,26,24);ORDER="onion rings|curly fries|corn|burgers|chilli|sundae|oil can float";ORDER="onion rings|curly fries|corn|burgers|chilli|sundae|oil can float"
META={'host':'the owner of the town cafe on Route 66','door':('Door sign: slow down, eat here','A great red arrow with bulbs over the neon main street from the film. No speeding between courses.'),'show':('The traffic court order','The court order to fix the road, with the charge, the plea and the answer, and fresh tar going down the side one day at a time'),'place':('Racing tyre place cards','Six racing tyres with the photo in the wheel, on a chequered line, and team orders on the back'),'game':('Pit stop','Swap your fork, knife, spoon and glass with your neighbour against the clock, then flags for the food'),'whole':'The Cars kit laid out flat: a slow down door sign, the traffic court order, racing tyre place cards, a pit stop game card and a tow slip invite','inside':['A slow down, eat here sign for the door','The traffic court order, road included','A racing tyre and team orders for each guest','A pit stop card for the table',"A tow slip for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
