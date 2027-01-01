"""The Incredibles (2004). A family of superheroes in hiding is pulled back into action when the dad takes a secret job on a faraway island.
Showpiece: the sewing pattern for a cape, cut none, with the reason pinned on five times. Door: dinner at six, over the family having a normal meal. Place: a fabric swatch with a sewn on name label. Game: grab it. Invite: an insurance claim, quietly approved."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Incredibles (2004)";KEY='the-incredibles-2004';PRE='in'
STILLS={'bob':(23,),'helen':(84,),'vi':(50,),'dash':(18,),'edna':(27,),'frozone':(88,),'table':(40,),'suits':(26,)
}
CREDIT="The Incredibles (2004), Pixar Animation Studios. Still via TMDB.";SHORT='The Incredibles (2004). Still via TMDB.'
INK=(24,20,20);RED=(206,40,34);ORANGE=(240,140,30);TEAL=(40,120,130);CREAM=(246,240,228);DARK=(36,18,18)
S=lambda i:f'in-{i}'
TISSUE=(226,204,164);MUST=(228,172,52);PALE=(168,206,204);OFFICE=(214,222,230);OBLU=(44,72,116)
CLOTH=((196,40,34),(226,110,34),(70,60,110),(206,54,40),(44,42,48),(110,180,206))
stock=lambda k:CLOTH[k]
NAME=dict(x=626,y=286,w=450,s=116)
FIELDS=dict(guest=dict(x=540,y=1162,w=840,s=134,f='felt',rot=-1,col=[24,20,20],a='m'),host=dict(x=420,y=1322,w=550,s=98,col=[26,48,142]),day=dict(x=420,y=1442,w=330,s=98,col=[26,48,142]),time=dict(x=790,y=1442,w=190,s=98,col=[26,48,142]))
CAST=[dict(n='Bob',st='bob',f=(.55,.37,.72),job='You are very strong and a bit stuck in the past. Tell one story about the good old days.'),
 dict(n='Helen',st='helen',f=(.78,.42,.58),fi=(.8,.42,.54),job='You keep the family together. Stretch to pass whatever anyone asks for.'),
 dict(n='Violet',st='vi',f=(.55,.46,.9),job='You are quiet but tough. Say nothing for a whole course, then say something brilliant.'),
 dict(n='Dash',st='dash',f=(.74,.56,.46),fi=(.77,.56,.48),job='You are super fast. Try to finish every course first, and swear you did not cheat.'),
 dict(n='Edna',st='edna',f=(.74,.66,.62),job='You design for heroes. Give everyone at the table a quick and honest style review.'),
 dict(n='Frozone',st='frozone',f=(.2,.3,.58),job='You are the coolest one here. Look after the ice, and ask where your suit is at least once.')]
GSTOCK=[CREAM,(240,230,216)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def bolt(p,x,y,s=1.):
    """a little lightning bolt, for scores"""
    P=[(x+6*s,y-26*s),(x-14*s,y+2*s),(x-1*s,y+2*s),(x-8*s,y+26*s),(x+14*s,y-4*s),(x+1*s,y-4*s)]
    p.lines([P[i]+P[(i+1)%len(P)] for i in range(len(P))],INK,3)
CALLS=['Go','Grab','Now','Super','Dinner','Gravy','Grapes','Garlic','Goal','Gone']
def card(p,n):
    c1=(RED,TEAL)[n];c2=(TEAL,RED)[n]
    p.text(90,240,'Grab it!','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'SUPER SPEED, SUPER REFLEXES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Put the salt shaker, or anything soft and safe, in the middle of the table. Everyone puts both hands flat on the table. The caller says random words from the list below. When they say GO, grab it. First one to grab it scores. Grab on any other word and you lose a point. The winner becomes the caller.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,"CALLER'S WORDS",'Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CALLS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BOLTS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(164,154,146),2)
        for q in range(5):bolt(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Slowest hands do the dishes, at normal speed.','BarlowCondensed-Medium',42,INK,'ls',1480)
def burst(p,x,y,r,col,n=8,w=7):
    L=[(x+r*.16*np.cos(a),y+r*.16*np.sin(a),x+(r if i%2==0 else r*.6)*np.cos(a),y+(r if i%2==0 else r*.6)*np.sin(a)) for i,a in enumerate(np.linspace(0,2*np.pi,2*n+1)[:-1]-np.pi/2)];p.lines(L,col,w)
    p.draw(lambda d:[d.ellipse((c-w*1.5,e-w*1.5,c+w*1.5,e+w*1.5),fill=255) for a,b,c,e in L[::2]],col)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else CREAM,4401,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT;K=p.on(INK)
    p.block(0,0,1560,1040,RED,0,1.,0);p.block(1560,0,2480,520,MUST,0,1.,0);p.block(1560,520,2480,1040,TEAL,0,1.,0)
    if low:p.lines([(1560,0,1560,1040),(1560,520,2480,520),(0,1040,2480,1040)],TONER,7)
    p.text(780,480,'DINNER','LilitaOne',400,p.on(CREAM),'ms',1380);p.text(780,880,'IS AT SIX','LilitaOne',330,p.on(MUST),'ms',1380)
    burst(p,1810,262,200,p.on(RED));burst(p,2230,262,140,p.on(CREAM));burst(p,2020,420,70,p.on(TEAL),6,5)
    p.text(2020,740,'BE ON TIME','LilitaOne',130,p.on(CREAM),'ms',800);p.text(2020,900,'(DASH, THIS MEANS YOU)','LilitaOne',70,p.on(MUST),'ms',800)
    p.bleed(S('table'),(0,0,1,1),0,1040,2480,1395,1.3)
    for i,(t,c) in enumerate((('NO RUNNING',RED),('NO STRETCHING',ORANGE),('NO FORCE FIELDS',(92,76,150)),('NO LIFTING THE TABLE',TEAL))):
        x0=90+(i%2)*1170;y0=2520+(i//2)*300;p.block(x0,y0,x0+1130,y0+260,c,130,1.,8);p.text(x0+565,y0+172,t,'LilitaOne',120,p.on(CREAM),'ms',980)
    p.text(1240,3270,'THE INCREDIBLES TONIGHT, WITH DINNER','LilitaOne',116,K,'ms',2240);p.text(1240,3400,'WE ARE A PERFECTLY NORMAL FAMILY','Oswald',80,p.on(RED),'ms',2000,wt=600)
    return p.out('door-black' if low else 'door')
def pin(p,x,y,c):
    p.lines([(x+4,y+4,x+74,y+52)],p.on((120,120,126)),5);p.cut_dot(x,y,20,c,p.on((90,20,20)),3)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else TISSUE,4403,low,tex='Paper006',amt=1.2,folds=(880,1754,2630));p.CREDIT=CREDIT;K=p.on((60,44,36))
    if not low:
        for x in(620,1240,1860):p.draw(lambda d:d.line([(x+4*np.sin(y/90),y) for y in range(0,3520,20)],fill=255,width=6),(190,164,120),.55,3)
    # the tape measure
    p.block(0,0,150,3508,(244,206,70),0,1.,6);p.lines([(150,y,104 if (y//59)%5 else 70,y) for y in range(30,3508,59)],INK,4)
    for i,y in enumerate(range(325,3508,295)):p.text(40,y+16,str((i+1)*5),'Oswald',44,INK,'ls',wt=600)
    p.text(230,220,'THE CAPE','LilitaOne',230,K,'ls',1000);p.text(230,320,'PATTERN NUMBER NOTHING. CUT NONE','Oswald',74,p.on(RED),'ls',1000,wt=600)
    p.para(230,370,'One size fits nobody. Keep this on the wall and point at it.','BarlowCondensed-Medium',66,800,K,1.12)
    # three sizes of cape, one inside the other
    def cape(g):
        L=[(1240-190-g*.3-(700+g)*t**1.5,760-g*.4+(1900+g)*t) for t in np.linspace(0,1,40)];H=[(x,2660+g*.6+70*np.cos((x-1240)/(700+g)*np.pi*.5)) for x in np.linspace(L[-1][0],2480-L[-1][0],60)];return L+H+[(2480-a,b) for a,b in L[::-1]]+[(1240+x,760-g*.4+90*np.sqrt(max(0,1-(x/(190+g*.3))**2))) for x in np.linspace(190+g*.3,-190-g*.3,24)]
    if not low:poly(p,cape(0),(250,236,206),.7,3)
    for g,w,d in((0,9,0),(44,5,46),(88,5,22)):path(p,cape(g)+cape(g)[:1],K,w,d)
    p.lines([(1240,960,1240,1210),(1240,960,1212,1000),(1240,960,1268,1000),(1240,1210,1212,1170),(1240,1210,1268,1170)],K,6);p.text(1240,1270,'THIS WAY UP','Oswald',44,K,'ms',300,wt=600)
    for s in(-1,1):
        x,y=1240+s*352,1310;poly(p,[(x-26,y),(x+26,y),(x,y-46)],K,1.,4)
    for i,(a,b,c,x,y) in enumerate((('Thunderhead','snagged on a missile fin','15 November 1958',560,1960),('Stratogale','caught in a jet turbine','23 April 1957',1560,1960),('Meta Man','express elevator','going down',450,2290),('Dynaguy','snagged on takeoff','did not take off',1090,2290),('Splashdown','sucked into a vortex','the vortex won',1690,2290))):
        W_=560 if i<2 else 470;wipe(p,x-30,y-84,x+W_,y+150);p.block(x-30,y-84,x+W_,y+150,WHITE,4,1.,5);p.text(x,y,a,'LilitaOne',80,p.on(RED),'ls',W_-50);p.text(x,y+62,b,'BarlowCondensed-Bold',56,K,'ls',W_-50);p.text(x,y+122,c,'BarlowCondensed-Medium',52,K,'ls',W_-50);pin(p,x+W_-60,y-64,(206,40,34))
    p.hand(1290,1760,'"No capes!"','PermanentMarker',620,RED,5,7,2060,'m',.96,bold=9)
    p.photo(S('edna'),(.12,.0,1,1),880,560,1900,390,2.4,1.06,border=28,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.photo(S('suits'),(0,0,1,1),880,500,660,3110,-1.8,1.1,border=28,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.text(1230,2920,'MAKE THIS INSTEAD','LilitaOne',110,K,'ls',1130)
    for i,t in enumerate(('Stretches as far as you can.','Fits a boy at any speed.','Goes invisible when she does.','Bulletproof. Machine washable, darling.')):y=3020+i*94;burst(p,1262,y-22,30,p.on(RED),4,5);p.text(1320,y,t,'BarlowCondensed-Medium',80,K,'ls',1040)
    p.hand(2340,3470,'E','PinyonScript',170,p.on(RED),0,9,None,'r');return p.out('show-black' if low else 'show')
def pinked(x0,y0,x1,y1,s=22):
    nx=int(round((x1-x0)/s));ny=int(round((y1-y0)/s));sx=(x1-x0)/nx;sy=(y1-y0)/ny;t=s*.55
    return [(x0+i*sx,y0+(t if i%2 else 0)) for i in range(nx)]+[(x1-(t if i%2 else 0),y0+i*sy) for i in range(ny)]+[(x1-i*sx,y1-(t if i%2 else 0)) for i in range(nx)]+[(x0+(t if i%2 else 0),y1-i*sy) for i in range(ny)]
def front(p,k,c):
    if not p.low:
        yy,xx=np.mgrid[0:F,0:CW];w=1+.07*np.sin((xx+yy)*.9)+.05*np.sin(xx*1.1)*np.sin(yy*1.1)+.05*noise(F,CW,120,k+3);p.C*=w[...,None]
        p.draw(lambda d:d.polygon([(a+7,b+10) for a,b in pinked(40,36,500,F-36)],fill=255),(20,10,10),.45,8);p.draw(lambda d:d.rounded_rectangle((567,110,CW-37,F-62),8,fill=255),(20,10,10),.4,8)
    P=pinked(40,36,500,F-36);poly(p,P,CREAM,1.,5);p.cut(S(c['st']),face(c['f'],400/412),400,412,270,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c.get('g',1.06))
    wipe(p,560,100,CW-44,F-70);p.block(560,100,CW-44,F-70,(250,246,236),6,1.,5);X0_,X1_,Y0_,Y1_=576,CW-60,116,F-86
    p.lines([(x,y,x+18,y) for y in(Y0_,Y1_) for x in range(X0_,X1_-10,34)]+[(x,y,x,y+18) for x in(X0_,X1_) for y in range(Y0_,Y1_-10,34)],p.on(CLOTH[k]),5)
    p.text(848,172,'MADE FOR','LilitaOne',52,p.on(RED),'ms',460);p.lines([(620,314,1080,314)],(170,160,150),3);p.text(848,378,c['n'].upper(),'LilitaOne',62,INK,'ms',460);p.text(848,434,'BULLETPROOF. MACHINE WASHABLE','BarlowCondensed-Bold',38,p.on(TEAL),'ms',460)
    p.text(CW-44,F-32,SHORT,'CourierPrime-Regular',14,p.on(CREAM),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,126,CLOTH[k],0,1.,5);p.text(60,94,'Your secret power','LilitaOne',80,p.on(CREAM),'ls',660);p.text(CW-60,90,c['n'],'BarlowCondensed-Bold',48,p.on(CREAM),'rs',400);job(p,c,60,162,1060,59,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Your identity is your secret. Keep it that way.','BarlowCondensed-Bold',46,p.on(RED),'ls',1060)
def invite(k):
    p=Page(IW,IH,OFFICE,4440+k,tex='Paper001',amt=.5);p.CREDIT=SHORT;c=CAST[k];B=OBLU
    p.block(0,0,IW,200,B,0,1.);p.text(60,120,'CLAIM FORM','Oswald',110,WHITE,'ls',640,wt=700);p.text(1020,90,'FORM 27B','CourierPrime-Bold',40,WHITE,'rs',260);p.text(1020,140,'PART 1 OF 94','CourierPrime-Bold',40,WHITE,'rs',280);p.text(60,172,'Please use black ink and lower your hopes','BarlowCondensed-Medium',42,(190,210,232),'ls',800)
    p.photo(S(c['st']),face(c.get('fi',c['f']),880/680),880,680,540,590,0,c.get('g',1.06),border=20)
    p.text(70,1020,'1. CLAIMANT','Oswald',46,B,'ls',wt=600);p.lines([(70,1190,1010,1190)],B,4)
    for y,s in((1316,'2. AGENT'),(1436,'3. DATE OF EVENT')):p.text(70,y,s,'Oswald',46,B,'ls',310,wt=600);p.lines([(410,y+26,1010,y+26)],B,3)
    p.text(70,1550,'4. WHAT HAPPENED','Oswald',46,B,'ls',wt=600);p.text(1010,1550,'dinner, then a film','CourierPrime-Bold',46,INK,'rs',560)
    p.stamp('APPROVED',540,1646,-3,104,(30,130,70));p.hand(540,1800,'go to the third floor. do not tell my boss','ReenieBeanie',92,BIRO,-1,5,900,'m')
    p.text(540,1876,'THE INCREDIBLES, WITH DINNER','LilitaOne',60,RED,'ms',940);return p
TABLE=(48,24,22);ORDER="corn puffs|frozen grapes|coconut shrimp|meatloaf|steak dinner|chocolate cake|mint lemonade slush"
META={'host':'the parents at the Parr house','door':('Door sign: dinner is at six','Bright sixties colour blocks over the whole family having a perfectly normal dinner in the film. No running, no stretching, no lifting the table'),'show':("Edna's cape pattern",'The sewing pattern for a cape, cut none, with five good reasons pinned to it and two words across the front'),'place':('Fabric swatch place cards','Six swatches of super suit cloth with the photo and a sewn on name label, and a secret power on the back'),'game':('Grab it!','A reaction race to grab the salt shaker when the caller says go, then bolts for the food'),'whole':"The Incredibles kit laid out flat: a dinner at six door sign, Edna's cape pattern, fabric swatch place cards, a grab it game card and an insurance claim invite",'inside':['A dinner at six sign for the door',"Edna's cape pattern",'A fabric swatch and a secret power for each guest','A grab it card for the table',"An approved insurance claim for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
