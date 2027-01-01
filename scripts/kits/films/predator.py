"""Predator (1987). Dutch and his team go into a Central American jungle on a rescue job and find something that hunts them, unseen, by their heat.
Showpiece: Dutch's trap, drawn in charcoal and mud on a flattened ration box, with a roast chicken for bait. Door: three red dots out of the dark. Place: what it sees, your heat on its screen. Game: heat vision, find the hidden square by hot and cold. Invite: looking in through the jungle."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Predator (1987)";KEY='predator-1987';PRE='pr'
STILLS={
 'dutch':(21,),
 'pred':(45,),
 'shake':(19,),
 'mud':(24,),
 'heat':(29,),
 'team':(36,),
 'dots':(38,)
}
CREDIT="Predator (1987), 20th Century Fox. Still via TMDB.";SHORT='Predator (1987). Still via TMDB.'
INK=(30,32,24);OLIVE=(86,96,52);DOLIVE=(52,60,30);KHAKI=(206,190,140);MANILA=(226,204,150);STEEL=(190,194,196);RED=(190,40,30);ORNG=(236,120,30);HOT=(240,60,40)
S=lambda i:f'pr-{i}'
CAST=[dict(n='Dutch',st='dutch',f=(.36,.42,.84),g=1.08,job='You lead the team and you never panic. If anything goes wrong at the table, say calmly that you have a plan, then take a long time to explain it.'),
 dict(n='The Predator',st='pred',f=(.5,.48,.96),g=1.3,job='You are a hunter and you play fair. Quietly collect one thing from everyone at the table tonight, a napkin, a fork, a crumb. Show them your trophies at dessert.'),
 dict(n='The Handshake',st='shake',f=(.46,.44,.88),g=1.08,job='You are the strongest grip in the room. Greet every new arrival with a long, firm handshake, and never be the first to let go.'),
 dict(n='The Mud',st='mud',f=(.44,.36,.72),g=1.7,job='You hide people. If anyone needs to dodge a question tonight, step in and change the subject for them.'),
 dict(n='Heat Vision',st='heat',f=(.42,.6,.8),g=1.1,job='You see who is warm. Every time someone laughs, point at them and say you have them on screen.'),
 dict(n='The Team',st='team',f=(.55,.42,.84),g=1.5,job='Nobody gets left behind. If someone is left out of a conversation, pull them back in. Count heads before dessert.')]
stock=lambda k:KHAKI
NAME=dict(x=800,y=290,w=540,s=124,a='m')
GSTOCK=[(236,228,206),(228,230,214)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1396,w=740,s=112,f='felt',rot=-1,col=[30,32,24],a='m'),host=dict(x=330,y=1520,w=600,s=84),day=dict(x=330,y=1632,w=340,s=84),time=dict(x=720,y=1632,w=210,s=84))
def stencil(p,x,y,t,size,col,a='ms',w=None):return p.text(x,y,t,'SairaStencilOne',size,col,a,w)
def blob(p,x,y,r=30):
    """a heat blob, for scores"""
    for k,c in enumerate((((40,60,200)),(200,40,160),HOT,(250,220,80))):
        q=r*(1-k*.22);p.draw(lambda d,q=q:d.ellipse((x-q,y-q*.9,x+q,y+q*.9),fill=255),p.on(c,TONER) if not p.low else TONER,1. if not p.low else .25)
    p.draw(lambda d:d.ellipse((x-r,y-r*.9,x+r,y+r*.9),outline=255,width=3),INK)
def heat(p,pts,seed=1,base=.16):
    """the whole card seen by its heat: cold blue up to white hot round each point (x, y, size, strength)"""
    if p.low:return
    h,w=p.H,p.W;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);v=base+.05*noise(h,w,150,seed)+.035*noise(h,w,40,seed+1)
    wx=30*noise(h,w,90,seed+2);wy=30*noise(h,w,90,seed+3)
    for x,y,s,k in pts:v+=k*np.exp(-(((xx+wx-x)/s)**2+((yy+wy-y)/s)**2))
    v=np.clip(v,0,1);A=(0,.16,.34,.5,.66,.82,1);C=np.array(((8,10,60),(26,30,170),(110,30,190),(226,40,120),(250,110,40),(252,214,60),(255,252,226)),np.float32)
    I=np.stack([np.interp(v,A,C[:,i]) for i in(2,1,0)],2);I*=(1-.07*((yy.astype(int)%6)<2))[...,None];p.C[:]=I
def dots(p,x,y,s=1.,glow=True):
    """three in a triangle. Hold still"""
    for a in(-90,30,150):
        X,Y=x+34*s*np.cos(np.radians(a)),y+34*s*np.sin(np.radians(a));r=15*s
        if p.low:p.draw(lambda d:d.ellipse((X-r,Y-r,X+r,Y+r),outline=255,width=6),TONER);continue
        if glow:p.draw(lambda d:d.ellipse((X-r*2.4,Y-r*2.4,X+r*2.4,Y+r*2.4),fill=255),(255,20,40),.5,r)
        p.draw(lambda d:d.ellipse((X-r,Y-r,X+r,Y+r),fill=255),(255,30,50),1.,2);p.draw(lambda d:d.ellipse((X-r*.45,Y-r*.45,X+r*.45,Y+r*.45),fill=255),(255,214,214),1.,1.5)
def frond(p,x,y,L,ang,col,seed=1,n=15,wd=1.):
    """a palm frond: a bent rib with long leaves off both sides"""
    r=np.random.default_rng(seed);a=np.radians(ang);b=r.uniform(-.5,.5);P=[];X,Y=x,y
    for i in range(n+1):P.append((X,Y,a));X+=L/n*np.cos(a);Y+=L/n*np.sin(a);a+=b/n
    lv=[]
    for i,(X,Y,a) in enumerate(P[1:]):
        t=(i+1)/n;q=L*.42*np.sin(np.pi*min(1,t*.9+.12))**.8*r.uniform(.85,1.1)
        for s in(-1,1):
            e=a+s*(1.05-.5*t);tx,ty=X+q*np.cos(e),Y+q*np.sin(e);mx,my=X+q*.45*np.cos(e),Y+q*.45*np.sin(e);w=L*.026*wd;nx,ny=-np.sin(e)*w,np.cos(e)*w;lv.append([(X,Y),(mx+nx,my+ny),(tx,ty),(mx-nx,my-ny)])
    if p.low:[p.draw(lambda d,Q=Q:d.line(Q+Q[:1],fill=255,width=4),TONER,.8) for Q in lv[::2]];return
    p.draw(lambda d:[d.polygon([(u+14,v+20) for u,v in Q],fill=255) for Q in lv],(0,6,2),.5,12)
    g=r.uniform(.85,1.15);c=tuple(int(min(255,v*g)) for v in col);p.draw(lambda d:[d.polygon(Q,fill=255) for Q in lv],c,1.,1.4);p.draw(lambda d:[d.polygon([Q[0],Q[1],Q[2]],fill=255) for Q in lv],tuple(int(v*.74) for v in c),.9,1.2);p.lines([(P[i][0],P[i][1],P[i+1][0],P[i+1][1]) for i in range(n)],tuple(min(255,int(v*1.35)) for v in c),max(4,int(L*.008)))
def trap(q):
    K=(34,30,26);M=(92,62,36);R=(180,40,26);H=lambda x,y,t,s,c=K,w=None,r=0,a='l',f='PermanentMarker':q.hand(x,y,t,f,s,c,r,int(x+y)%97,w,a);L=lambda P,w=9,c=K,z=1:sketch(q,P,c,w,int(P[0][0])+z,False,4.)
    # what was on the box
    q.text(80,120,'MEAL, COMBAT, INDIVIDUAL','SairaStencilOne',70,q.on((120,84,48)),'ls',900);q.text(2080,120,'12 MEALS. ONE SPOON','SairaStencilOne',60,q.on((120,84,48)),'rs',760)
    for y in(980,1980):
        if not q.low:tone(q,(1-.16*np.exp(-((np.arange(40)-20)/7)**2))[:,None].astype(np.float32)*np.ones((1,q.W),np.float32),0,y)
    H(80,330,'THE TRAP',200,K,980);H(1080,330,'by Dutch',96,K,500,0,'l','GochiHand')
    # ground
    g=[(60,1720),(500,1700),(900,1724),(1300,1706),(1700,1726),(2120,1700)];L(g,14);r=np.random.default_rng(3)
    for x in range(90,2110,62):L([(x,1724),(x-34,1760)],6)
    # two trees and a branch across
    def tree(x,w,s):
        L([(x-w,1712),(x-w*.8,1300),(x-w*.9,900),(x-w*.7,470)],13,K,s);L([(x+w,1712),(x+w*.8,1300),(x+w*.7,900),(x+w*.8,470)],13,K,s+1)
        for k in range(9):y=560+k*124;L([(x-w*.4+(k%3)*12,y),(x-w*.2+(k%3)*12,y+70)],6,K,k)
        for a in(-62,-20,18):L([(x+(w if a>0 else -w),1712),(x+a*3.4,1790)],9,K,a)
    tree(300,70,4);tree(1830,80,9)
    for o in(0,52):L([(360,540+o),(800,508+o),(1300,520+o),(1780,540+o)],12,K,o+2)
    for k in range(9):c=curve([(190+k*40+r.uniform(-20,20),470+r.uniform(-60,40)),(150+k*50,420),(210+k*44,450)],6);L(c,7,(56,80,40),k);c=curve([(1680+k*42,470+r.uniform(-50,40)),(1650+k*46,400),(1720+k*40,440)],6);L(c,7,(56,80,40),k+20)
    # the log, hanging
    for x in(900,1290):L([(x,560),(x+6,700),(x,826)],8,M,x)
    lg=[(740,830),(1450,830),(1450,1010),(740,1010)];clear(q,lg);poly(q,lg,(140,98,58),1.,4,K);tone(q,(1+.1*streak(180,710,5,5,30,False)).astype(np.float32),740,830) if not q.low else None
    L(lg+lg[:1],12);e=ring(1450,920,52,90);clear(q,e);poly(q,e,(196,150,96),1.,8,K);L(ring(1450,920,30,54),6);L(ring(1450,920,12,22),6);H(1095,954,'LOG. BIG ONE',104,q.on((250,236,206)),600,0,'m')
    # the vine and the man on the end of it
    L([(1290,560),(1480,640),(1620,900),(1690,1300),(1700,1560)],9,M,7)
    L([(740,1040),(740,1110)],6);[L([(x,1060),(x,1180),(x-22,1146),(x,1180),(x+22,1146)],9,R,x) for x in(860,1095,1330)]
    # the bait
    bx,by=1095,1560;pl=ring(bx,by+100,290,44);clear(q,pl);poly(q,pl,(238,232,214),1.,8,K)
    b=curve([(bx-170,by+70),(bx-190,by-20),(bx-110,by-110),(bx+20,by-130),(bx+140,by-90),(bx+190,by+10),(bx+150,by+80),(bx,by+104)],8,True);clear(q,b);poly(q,b,(196,118,48),1.,9,K);puff(q,b,.5,.04,3)
    for sx in(-1,1):
        d=curve([(bx+sx*90,by-10),(bx+sx*200,by-90),(bx+sx*262,by-150),(bx+sx*286,by-120),(bx+sx*240,by-50),(bx+sx*170,by+40)],8,True);clear(q,d);poly(q,d,(206,130,56),1.,8,K);puff(q,d,.4,.04,5);o=ring(bx+sx*286,by-152,24,20);clear(q,o);poly(q,o,(246,238,220),1.,7,K)
    for k in(-90,0,90):L(curve([(bx+k,by-170),(bx+k+22,by-214),(bx+k-16,by-254),(bx+k+10,by-296)],8),8,R,k)
    # notes
    H(440,1400,'BAIT',96,R,300);L([(590,1420),(780,1510)],8,R);H(392,1484,'roast chicken',76,K,420,0,'l','GochiHand')
    H(1900,1180,'me',110,K,260,0,'m');H(1950,1270,'pull NOW',84,R,360,0,'m','GochiHand');L([(1870,1300),(1740,1440)],8)
    H(520,690,'vine',84,K,220,0,'l','GochiHand');L([(660,664),(880,640)],8)
    L([(70,1600),(330,1590),(420,1600)],10,R);L([(380,1570),(430,1600),(380,1636)],10,R);H(70,1550,'guest walks in',76,K,420,0,'l','GochiHand')
    L(curve([(120,1830),(700,1930),(1400,1930),(2010,1830)],10),10,R);L([(1966,1810),(2016,1828),(1990,1878)],10,R);H(1070,1900,'guest goes ROUND it. They always do',84,K,1300,0,'m','GochiHand')
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (12,16,20),1001,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    p.bleed(S('dots'),(0.05,0,1,1),0,0,2480,1470,1.35)
    if not low:
        t=np.clip(np.linspace(-.1,1,330),0,1)[:,None]**1.4*np.ones((1,2480),np.float32);p.paint(t.astype(np.float32),(12,16,20),1.,0,1100,False);p.C[1430:]=np.array((20,16,12),np.float32)*(1+p.g[1430:]*.5)[...,None]
        yy,xx=np.mgrid[0:2078,0:2480].astype(np.float32);p.paint(np.clip(.5-.5*np.hypot((xx-1240)/1500,(yy-900)/1000),0,1),(30,70,44),.8,0,1430,False)
    p.text(2466,1484,CREDIT,'CourierPrime-Regular',20,p.on((150,160,160)),'rs')
    stencil(p,1240,1880,'HOLD STILL',430,p.on((232,238,226)),'ms',2200)
    dots(p,1240,2120,2.3)
    p.text(1240,2440,'It can see you','BarlowCondensed-Bold',190,p.on((255,92,80)),'ms',2100);p.text(1240,2610,'It can also smell the roast','BarlowCondensed-Bold',170,p.on((232,238,226)),'ms',2100)
    p.lines([(420,2700,2060,2700)],p.on((110,140,90)),7)
    for i,t in enumerate(('Mud off your boots. Leave it on your face','Nobody goes into the kitchen alone')):p.text(1240,2850+i*140,t,'BarlowCondensed-Medium',116,p.on((206,214,190)),'ms',2100)
    stencil(p,1240,3290,'PREDATOR TONIGHT, WITH DINNER',140,p.on((250,206,90)),'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (26,44,26),1003,low,tex='Paper006',amt=1.);p.CREDIT=CREDIT;r=np.random.default_rng(12)
    if not low:
        tone(p,(1+.25*noise(3508,2480,60,3)).astype(np.float32))
        for k in range(16):frond(p,(-60 if k%2 else 2540),r.uniform(0,3500),r.uniform(700,1100),(r.uniform(-50,50) if k%2 else 180+r.uniform(-50,50)),((38,84,40),(54,104,48),(30,70,44))[k%3],k+30)
    p.slip(1240,1180,2200,2060,-.8,(196,152,98),trap,1005)
    if not low:
        for x,y,s,sd in((230,2130,520,1),(2200,300,420,2),(1500,2180,620,3)):
            n=np.clip(noise(s,s,70,sd)*.7+1-2.6*np.hypot(*np.mgrid[-.5:.5:s*1j,-.5:.5:s*1j]),0,1).astype(np.float32);p.paint(n*np.clip(.8+.3*noise(s,s,6,sd+5),0,1),(74,50,30),.66,x-s/2,y-s/2,False)
    p.photo(S('mud'),face((.47,.42,.84),1.18),920,780,620,2790,-2.5,1.75,border=30,tapes=((-.9,-.96,34),(.9,-.96,-34)))
    def nt(q):
        K=(30,32,24);q.hand(560,150,'"If it bleeds,','PermanentMarker',136,K,0,3,1000,'m');q.hand(560,300,'we can kill it."','PermanentMarker',136,K,0,4,1000,'m');q.lines([(80,350,1040,350)],K,5)
        for i,(a,c) in enumerate((('If it is roasted, we can eat it',BIRO),('Plan B: mud. Lots of mud',BIRO),('Plan C: get to the chopper',(180,40,26)))):q.hand(80,460+i*116,a,'GochiHand',98,c,0,5+i,980)
    p.slip(1750,2660,1120,760,1.8,(226,232,206),nt,1007)
    p.photo(S('heat'),(.12,.2,.95,.95),560,330,2050,3270,3,1.1,border=22,tapes=((-.88,-.93,34),))
    stencil(p,1130,3270,'PREDATOR',150,p.on((250,206,90)),'ls',600);p.text(1134,3370,'with dinner. Yours, ideally','BarlowCondensed-Bold',72,p.on((226,232,206)),'ls',600)
    return p.out('show-black' if low else 'show')
def folder(q):
    q.stamp('TOP SECRET',1760,200,-6,120,RED)
    stencil(q,140,300,'MISSION FOLDER',150,INK,'ls',1300)
    q.text(140,420,'OPERATION: DINNER.  CLASSIFICATION: HUNGRY','CourierPrime-Bold',56,INK,'ls',1900)
    q.photo(S('dutch'),(.0,.0,.7,1),720,720,560,980,-3,1.05,border=20,tapes=((0,-1,4),))
    q.photo(S('heat'),(.05,.1,.8,1),700,520,1560,900,4,1.0,border=20,tapes=((0,-1,-5),))
    q.hand(1250,1290,'target is warm. very warm.',font='GochiHand',size=80,col=BIRO,seed=2,rot=2,w=700)
    L=['1. Team arrives by 1900. Boots at the door.','2. Starters on the table. Eat quickly and quietly.','3. Main course. Nobody leaves the clearing.','4. Film. Lights low. Watch the trees.','5. Dessert. Count heads. Everyone home.']
    for i,t in enumerate(L):q.text(140,1560+i*150,t,'CourierPrime-Regular',60,INK,'ls',1900)
    q.lines([(140,2400,2020,2400)],INK,4)
    q.text(140,2500,'INTEL','CourierPrime-Bold',60,RED,'ls')
    q.para(140,2600,'Something has been watching the kitchen. It takes one thing from each person and leaves no trace. Whoever finds out who it is gets first pick of dessert.','CourierPrime-Regular',54,1880,INK,1.35)
    q.text(2020,3080,'Signed: D.','CourierPrime-Bold',60,INK,'rs')
def front(p,k,c):
    heat(p,((270,300,330,.5),(840,270,300,.34),(1100,60,140,.3),(620,520,160,.24)),60+k*7)
    cx,cy=272,F//2;w=p.on((240,255,236));wipe(p,70,70,474,476)
    p.cut(S(c['st']),crop(c,1.),392,392,cx,cy,lambda d,W,H:d.rectangle((0,0,W,H),fill=255),0,c['g'],credit=True)
    for sx in(-1,1):
        for sy in(-1,1):x,y=cx+sx*218,cy+sy*218;p.lines([(x,y,x-sx*92,y),(x,y,x,y-sy*92)],w,11)
    wipe(p,520,170,1080,350);p.block(520,170,1080,350,(255,250,222),4,.96,6)
    stencil(p,800,444,c['n'].upper(),72,w,'ms',560)
    p.text(524,140,'TARGET. WARM','ShareTechMono',46,w,'ls',330);dots(p,1060,112,.72)
    p.lines([(524,478,1080,478)],w,5);[p.lines([(524+i*37,466,524+i*37,490)],w,4) for i in range(16)]
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DOLIVE,0)
    stencil(p,60,90,'YOUR ORDERS',62,p.on((250,206,90),TONER),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',42,p.on((236,228,206),TONER),'rs',360)
    job(p,c,60,215,1060,48,'CourierPrime-Regular');p.text(60,505,'Keep low. Keep quiet. Keep this to yourself','BarlowCondensed-Bold',38,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,DOLIVE)[n];c2=(DOLIVE,RED)[n]
    stencil(p,90,250,'HEAT VISION',170,c1,'ls',1480)
    p.text(90,370,'FOR TWO. A PENCIL EACH. HIDE YOUR CARD','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Secretly circle one square in YOUR HIDE. Take turns calling a square, like C4. The other player answers HOT if you are on it or touching it, WARM if you are two squares away, COLD if further. Mark it in YOUR SCOPE. Name the exact square to win. Winner picks the film.','BarlowCondensed-Medium',44,1480,INK,1.26)
    for gx,t in((110,'YOUR HIDE'),(870,'YOUR SCOPE')):
        p.text(gx+320,920,t,'SairaStencilOne',50,c1,'ms',600)
        if not p.low:p.block(gx+60,960,gx+620,1520,(206,212,242),6,.9)
        for i in range(7):
            p.text(gx+30,1010+i*80,'ABCDEFG'[i],'Oswald',36,INK,'ms',wt=600);p.text(gx+100+i*80,1590,str(i+1),'Oswald',36,INK,'ms',wt=600)
        for i in range(8):p.lines([(gx+60+i*80,960,gx+60+i*80,1520),(gx+60,960+i*80,gx+620,960+i*80)],p.on((120,130,220),TONER),2)
    p.text(90,1660,'H = HOT   W = WARM   C = COLD','CourierPrime-Bold',44,INK,'ls',1480)
    p.text(90,1800,'HEAT READINGS FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):blob(p,960+q*130,DISH['y'][i]-14,32)
    p.text(90,2120,'Loser clears the clearing. That means the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['dutch','pred','shake','mud','heat','team'];ICR=[(0,0,0.9,0.9),(0,0,1,1),(0,0,1,1),(0.1,0,0.9,0.8),(0,0,1,1),(0,0,1,1)];IG=[1.05,1.2,1.05,1.4,1.0,1.3]
def invite(k):
    p=Page(IW,IH,(20,34,22),1040+k,tex='Paper006',amt=.6);p.CREDIT=SHORT;st=CAST[k];r=np.random.default_rng(70+k)
    p.bleed(S(st['st']),crop(st,1000/860,True),40,250,1000,860,st['g'],.95,False)
    G=((40,92,44),(58,116,52),(30,74,48),(72,128,58))
    # leaves in from every side. None of them reach the middle
    for i,(x,y,L,a) in enumerate(((-30,130,430,24),(1110,150,430,156),(-50,1180,420,-28),(1130,1190,420,208),(-60,620,210,8),(1140,640,210,172),(300,1230,260,-62),(790,1230,260,-118),(-20,30,520,8),(1100,20,520,172),(540,-70,330,72),(330,-60,300,110))):frond(p,x,y,L*r.uniform(.94,1.04),a+r.uniform(-5,5),G[(i+k)%4],i+k*13,13)
    for o,c in((8,(6,14,8)),(0,(250,206,90))):stencil(p,540+o,210+o,'PREDATOR',190,c,'ms',940)
    p.block(60,1180,1020,1850,(206,178,128),12,1.)
    tone(p,(1+.05*noise(670,960,40,k)+.03*noise(670,960,5,k+1)).astype(np.float32),60,1180);p.box(60,1180,1020,1850,(60,44,26),8,12)
    p.text(540,1270,'GET TO THE CHOPPER. OR THE TABLE','BarlowCondensed-Bold',62,(170,36,24),'ms',880);p.lines([(150,1422,930,1422)],INK,5)
    for y,s in((1520,'HOST'),(1632,'WHEN')):p.text(120,y,s,'SairaStencilOne',50,INK,'ls',190);p.lines([(320,y+18,960,y+18)],INK,4)
    p.text(540,1736,'Coming as '+the(st['n']),'BarlowCondensed-Bold',56,(52,60,30),'ms',860);p.text(540,1804,'Dinner first. It is hunting for dessert','BarlowCondensed-Medium',50,INK,'ms',860);p.text(1004,1838,SHORT,'CourierPrime-Regular',15,(90,70,46),'rs')
    return p
TABLE=(56,64,36);ORDER="steak|achiote|jerky|bean|plantain|cake|punch"
META={'host':'the one with the plan','door':('Door sign: hold still','Three red dots coming out of the dark and the words hold still. It can see you. It can also smell the roast. Predator tonight.'),'show':("Dutch's trap, on a ration box","Dutch's booby trap drawn in charcoal on a flattened ration box: a big log on a vine, a roast chicken for bait, and mud all over it"),'place':('Heat vision place cards with orders','Six glowing heat maps with the photo in the sights, three red dots, and secret orders on the back'),'game':('Heat vision','A two player hunt: hide one square, find the other by hot, warm and cold, then heat readings for the food'),'whole':"The Predator kit laid out flat: a hold still door sign, Dutch's trap on a ration box, heat vision place cards, a heat vision game card and a jungle invite",'inside':['A hold still sign for the door',"Dutch's trap, drawn on a ration box",'A heat map and secret orders for each guest','A heat vision card for every two guests','A jungle invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
