"""Austin Powers: International Man of Mystery (1997). A swinging London spy, frozen in 1967 and thawed in 1997, chases Dr. Evil and his cat with help from Vanessa Kensington.
Showpiece: the lair's shark chart, laser beam and all, with the sea bass memo pinned over it. Door: Austin in the ice, thaw in progress. Place: a sixties single sliding out of its sleeve. Game: freeze, musical statues. Invite: a giant daisy on a swirl."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Austin Powers: International Man of Mystery (1997)";KEY='austin-powers-international-man-of-mystery-1997';PRE='ap'
STILLS={
 'austin':(26,),
 'ice':(37,),
 'vanessa':(23,),
 'evil':(16,),
 'lair':(14,),
 'two':(13,),
 'cat':(43,),
 'dance':(6,)
}
CREDIT="Austin Powers: International Man of Mystery (1997), New Line Cinema. Still via TMDB.";SHORT='Austin Powers (1997). Still via TMDB.'
INK=(28,24,40);PINK=(236,60,150);ORNG=(246,130,30);YEL=(250,214,40);BLUE=(30,70,170);RED=(206,34,48);PURP=(120,50,160);CREAM=(250,244,230);STEEL=(196,204,210);DSTEEL=(120,128,140)
S=lambda i:f'ap-{i}'
CAST=[dict(n='Austin Powers',st='austin',f=(.5,.44,.88),g=1.05,job='You have been frozen since 1967. Be amazed by one ordinary thing at the table tonight, a phone, a fork, the salad, and say so loudly.'),
 dict(n='Vanessa Kensington',st='vanessa',f=(.755,.29,.56),g=1.05,job='You are the professional in the room. Every time someone gets silly, sigh fondly and check your watch.'),
 dict(n='Dr. Evil',st='evil',f=(.49,.265,.4),g=1.25,job='You have a plan for everything. Before dessert, announce your demands to the table. Ask for something very small, like one more spoon.'),
 dict(n='Number Two',st='two',f=(.4,.19,.38),g=1.2,job='You run the business side. Quietly suggest a sensible way to share dessert, and be ignored.'),
 dict(n='Mr. Bigglesworth',st='cat',f=(.6,.6,.8),g=1.05,job='You are the boss\'s cat and you know it. Sit in the best chair if it is free, and look unimpressed by everything.'),
 dict(n='The Street Dance',st='dance',f=(.54,.44,.88),g=1.05,job='You start the party. At some point tonight, get at least two people to do a little dance with you. Ten seconds is enough.')]
stock=lambda k:CREAM
NAME=dict(x=835,y=300,w=500,s=124,a='m')
GSTOCK=[CREAM,(244,240,250)]
DISH=dict(x=110,y=(1900,1990),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1420,w=760,s=116,f='felt',rot=-1.5,col=[28,24,40],a='m'),host=dict(x=330,y=1556,w=600,s=84),day=dict(x=330,y=1672,w=340,s=84),time=dict(x=720,y=1672,w=210,s=84))
def daisy(p,x,y,r=30,col=PINK,mid=YEL):
    """a sixties flower, for scores and corners"""
    for a in range(0,360,60):
        e=np.radians(a);q=(x+r*.62*np.cos(e),y+r*.62*np.sin(e));p.draw(lambda d,q=q:d.ellipse((q[0]-r*.42,q[1]-r*.42,q[0]+r*.42,q[1]+r*.42),fill=255),p.on(col,TONER) if not p.low else TONER,1. if not p.low else .3)
    p.draw(lambda d:d.ellipse((x-r*.36,y-r*.36,x+r*.36,y+r*.36),fill=255),p.on(mid,TONER),1.)
def rivet(p,x,y,r=26):
    if p.low:p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=5),TONER)
    else:ball(p,x,y,r,(176,184,192))
SHARK=[(300,700),(470,560),(760,470),(1010,430),(1130,300),(1230,190),(1262,200),(1262,330),(1300,436),(1560,480),(1800,560),(1930,610),(2020,480),(2110,370),(2140,392),(2096,560),(2070,660),(2110,800),(2120,900),(2080,890),(1980,760),(1900,720),(1640,780),(1400,830),(1290,850),(1250,1010),(1190,1090),(1160,1060),(1140,860),(900,860),(640,830),(430,780)]
def sharkchart(q):
    TE=(38,120,132);OR=(238,112,40);BL=(30,42,52)
    q.text(1060,290,'KNOW YOUR SHARK','Righteous',216,q.on(OR),'ms',1820);q.text(1060,394,'LAIR STAFF TRAINING CHART NO. 4. PLEASE DO NOT FEED THE CHART','Oswald',56,BL,'ms',1820,wt=600,sp=4)
    q.lines([(150,440,1970,440)],q.on(OR),12)
    # rings behind, the way charts looked then
    if not q.low:
        for r,c in((860,(250,222,170)),(690,(248,200,130)),(520,(246,178,96))):q.draw(lambda d,r=r:d.ellipse((1060-r,1130-r*.62,1060+r,1130+r*.62),fill=255),c,1.)
    f=lambda P:[((x-1200)*.9+1060,(y-650)*.95+1150) for x,y in P];P=curve(f(SHARK),8,True);clear(q,P);poly(q,P,(112,134,148),1.,9);puff(q,P,.45,.015,5)
    B=curve(f([(330,712),(520,740),(900,790),(1180,810),(1420,780),(1880,690),(1640,780),(1400,830),(1140,860),(900,860),(640,830),(430,780)]),6,True)
    if not q.low:poly(q,B,(226,230,226),.95,4)
    q.draw(lambda d:d.line(P,fill=255,width=9,joint='curve'),BL)
    M=f([(360,742),(470,728),(600,690)]);path(q,curve(M,10),BL,9);T=curve(M,10)
    for i in range(3,len(T)-3,4):x,y=T[i];poly(q,[(x-13,y),(x+13,y-3),(x+2,y+30)],(255,255,255),1.,4,BL)
    ex,ey=f([(520,640)])[0];q.draw(lambda d:d.ellipse((ex-20,ey-20,ex+20,ey+20),fill=255),BL,1.);q.draw(lambda d:d.ellipse((ex-12,ey-14,ex-2,ey-4),fill=255),(250,250,250),1.) if not q.low else None
    for k in range(4):x,y=f([(860+k*46,600)])[0];path(q,curve([(x,y-50),(x-20,y+10),(x,y+78)],8),BL,8)
    # the laser, strapped on
    a=f([(640,520)])[0];sx,sy=a[0],a[1]-62
    q.block(sx-60,sy-8,sx-8,sy+150,(70,52,40),8,1.,6);q.block(sx+62,sy-14,sx+114,sy+130,(70,52,40),8,1.,6)
    wipe(q,sx-206,sy-100,sx+170,sy+14);q.block(sx-170,sy-100,sx+170,sy+14,(196,204,212),30,1.,7);tube(q,sx-170,sy-100,sx+170,sy+14,.5,90);q.block(sx-214,sy-76,sx-164,sy-10,RED,8,1.,7);[q.block(sx-20+i*52,sy-84,sx+4+i*52,sy-2,(70,80,90),6,1.,5) for i in range(3)]
    if q.low:q.lines([(150,sy-43,sx-216,sy-43)],TONER,10)
    else:
        q.draw(lambda d:d.line((110,sy-43,sx-214,sy-43),fill=255,width=44),(255,90,90),.45,16);q.draw(lambda d:d.line((110,sy-43,sx-214,sy-43),fill=255,width=16),RED,1.,2);q.draw(lambda d:d.line((110,sy-43,sx-214,sy-43),fill=255,width=5),(255,226,220),1.)
    def tag(n,t,x,y,px,py,al='l'):
        q.lines([(x,y,px,py)],BL,5);q.cut_dot(x,y,44,OR,BL,5);q.text(x,y+20,str(n),'Oswald',58,q.on((255,255,255),TONER),'ms',wt=600)
        q.text(x+(64 if al=='l' else -64),y+20,t,'BarlowCondensed-Bold',62,BL,al+'s')
    tag(1,'LASER BEAM. STRAPPED TO HEAD',250,540,sx+60,sy-104);tag(2,'STRAP. ONE SIZE FITS ALL',1180,540,sx+96,sy+20);tag(3,'TEETH. PLENTY',220,1470,f([(440,752)])[0][0],f([(440,752)])[0][1]);tag(4,'MOOD. BAD, WHICH IS GOOD',560,1650,f([(1000,700)])[0][0],f([(1000,700)])[0][1]);tag(5,'TAIL. FOR LEAVING',1880,1660,f([(2060,700)])[0][0],f([(2060,700)])[0][1],'r')
    q.block(150,1740,1970,1900,TE,10);q.text(1060,1848,'"sharks with frickin\' laser beams attached to their heads"','BarlowCondensed-Bold',84,q.on((250,246,230)),'ms',1740)
def bass(q):
    q.text(110,130,'MEMO. TO DR. EVIL','CourierPrime-Bold',62,INK,'ls');q.text(110,196,'From Number Two. Re: sharks','CourierPrime-Regular',50,INK,'ls');q.lines([(60,226,1000,226)],INK,4)
    q.para(60,300,'They were put on the endangered list while you were frozen. It would take months to clear the red tape. We do have these.','CourierPrime-Regular',50,940,INK,1.3)
    f=lambda P:[(x*1.02+170,y*1.02+640) for x,y in P];P=curve(f([(0,150),(110,60),(250,26),(330,-20),(420,26),(560,90),(620,110),(720,30),(706,140),(726,250),(620,186),(500,236),(360,262),(300,310),(250,262),(110,240)]),8,True);poly(q,P,(120,140,96),1.,7);puff(q,P,.5,.03,8);q.draw(lambda d:d.line(P,fill=255,width=7,joint='curve'),INK)
    x,y=f([(100,126)])[0];q.draw(lambda d:d.ellipse((x-18,y-18,x+18,y+18),fill=255),(250,240,120) if not q.low else TONER,1.);q.draw(lambda d:d.ellipse((x-8,y-8,x+8,y+8),fill=255),INK,1.);q.lines([(x-34,y-46,x+26,y-22)],INK,10);path(q,curve(f([(20,178),(70,176),(112,200)]),8),INK,8)
    q.text(530,1060,'SEA BASS. MUTATED','Oswald',74,q.on(RED),'ms',940,wt=600)
COL=[((236,60,150),(250,150,40),(250,214,40)),((246,130,30),(250,214,40),(206,40,90)),((60,90,190),(120,200,220),(236,60,150)),((120,50,160),(236,60,150),(250,170,60)),((206,34,70),(250,150,40),(250,230,190)),((20,150,140),(250,214,40),(236,90,60))]
def swirl(p,cx,cy,c,step=64,wob=.09,lobes=7,mx=1500):
    """wavy rings, the way posters looked in 1967"""
    if p.low:return
    yy,xx=np.mgrid[0:p.H,0:p.W].astype(np.float32);d=np.hypot(xx-cx,yy-cy);a=np.arctan2(yy-cy,xx-cx);r=d*(1+wob*np.sin(lobes*a+d/220))/step;k=np.floor(r)%len(c);e=np.clip(np.abs(r-np.round(r))*step/1.4,0,1)
    C=np.array([v[::-1] for v in c],np.float32);p.C[:]=C[k.astype(int)]*(1+p.g*.3)[...,None]*(.55+.45*e)[...,None]
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (158,168,178),1401,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not low:tone(p,(1+.045*streak(3508,2480,5,3,60)).astype(np.float32));shade(p,0,0,2480,3508,.22)
    for y in(90,1754,3418):
        for x in(90,2390):rivet(p,x,y)
    p.block(300,130,2180,500,(20,22,28),16);p.text(1240,348,'AUSTIN POWERS','Michroma',170,p.on((240,244,248)),'ms',1700);p.text(1240,452,'FROZEN 1967. THAWED TONIGHT','Oswald',84,p.on((130,206,240)),'ms',1700,wt=600,sp=8)
    # the window in the capsule, frost growing in from the rim only
    x0,y0,x1,y1=330,600,2150,2480
    if not low:
        p.block(x0-90,y0-90,x1+90,y1+90,(96,104,114),150,1.);tube(p,x0-90,y0-90,x1+90,y1+90,.16,90);p.block(x0-34,y0-34,x1+34,y1+34,(34,40,48),110,1.)
    p.cut(S('ice'),face((.515,.5,1.),(x1-x0)/(y1-y0)),x1-x0,y1-y0,(x0+x1)//2,(y0+y1)//2,lambda d,w,h:d.rounded_rectangle((0,0,w,h),170,fill=255),0,1.22)
    if not low:
        h,w=y1-y0,x1-x0;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);e=np.minimum.reduce([xx,yy,w-xx,h-yy]);n=noise(h,w,90,3)*46+noise(h,w,16,4)*26+noise(h,w,4,5)*12;m=np.clip((190+n*1.3-e)/120,0,1);im=Image.new('L',(w,h),0);ImageDraw.Draw(im).rounded_rectangle((0,0,w,h),88,fill=255);p.paint(m*np.asarray(im,np.float32)/255,(226,242,250),.94,x0,y0,False)
    p.box(x0,y0,x1,y1,p.on((20,24,30)),12,88)
    for a,b in((x0-50,y0+420),(x1+50,y0+420),(x0-50,y1-420),(x1+50,y1-420)):rivet(p,a,b,30)
    # how far along he is
    X0,X1=300,2180;Y=2700;C=((120,190,230),(150,120,200),(240,100,170),(250,150,40))
    for i,(t,c) in enumerate(zip(('ICE BLOCK','WARM GOO','GROOVY','DINNER'),C)):
        a=X0+i*(X1-X0)//4;p.block(a+8,Y,a+(X1-X0)//4-8,Y+150,c,14,1.);p.text(a+(X1-X0)//8,Y+104,t,'Oswald',84,p.on((255,255,255)),'ms',(X1-X0)//4-50,wt=600)
    q=X0+int((X1-X0)*.62);poly(p,[(q-56,Y-96),(q+56,Y-96),(q,Y-6)],RED,1.,7)
    p.text(1240,3024,'THAW IN PROGRESS','Michroma',150,p.on((20,22,28)),'ms',1950);p.text(2070,2507,CREDIT,'CourierPrime-Regular',20,p.on((190,200,210)),'rs')
    p.text(1240,3130,'Mind the puddle. He wakes up hungry and a bit loud.','BarlowCondensed-Medium',96,INK,'ms',2050)
    p.text(1240,3330,'Austin Powers tonight, with dinner','Shrikhand',130,p.on((196,24,110)),'ms',1950)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (54,62,74),1403,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    if not low:
        tone(p,(1+.05*noise(3508,2480,300,7)).astype(np.float32));yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);tone(p,1.25-.55*np.clip(np.hypot((xx-1240)/1500,(yy-1000)/2100),0,1))
    for a,b in((240,1240),(2240,1240)):p.lines([(a,190,b,50)],p.on((210,200,180)),9)
    p.cut_dot(1240,52,24,(206,170,80))
    p.slip(1240,1160,2120,1980,0,(250,238,208),sharkchart,1405)
    for y in(182,2140):wipe(p,140,y-38,2340,y+38);p.block(140,y-38,2340,y+38,(116,74,44),38,1.,7);tube(p,140,y-38,2340,y+38,.7,90);[p.cut_dot(x,y,30,(190,150,70)) for x in(150,2330)]
    p.photo(S('lair'),face((.55,.45,.88),1.28),1000,780,1750,2640,3,1.05,border=30,tapes=((-.88,-.97,34),(.88,-.97,-34)))
    p.slip(700,2740,1060,1120,-2.6,(252,250,242),bass,1409);p.tape(190,2260,46,1,190);p.tape(1216,2200,-42,2,190)
    p.slip(1740,3240,1180,330,-1.2,(250,222,96),lambda q:(q.text(590,128,'"Are they ill-tempered?"','BarlowCondensed-Bold',108,INK,'ms',1100),q.text(590,262,'"Absolutely."','BarlowCondensed-Bold',130,q.on(RED),'ms',1100)),1411)
    p.text(700,3440,'Austin Powers, with dinner','Shrikhand',78,p.on((250,150,200)),'ms',1040)
    return p.out('show-black' if low else 'show')
def plan(q):
    q.text(1060,230,'THE EVIL PLAN','Michroma',150,INK,'ms',1900);q.text(1060,340,'FOR DINNER. EYES ONLY. EXCEPT THE CAT','Oswald',60,RED,'ms',1900,wt=600)
    q.photo(S('evil'),(.1,.0,.9,1),700,560,560,820,-3,1.05,border=20,tapes=((0,-1,4),))
    q.photo(S('cat'),(.15,.1,.95,1),620,430,1520,760,4,1.05,border=18,tapes=((0,-1,-5),))
    q.hand(1520,1080,'the cat approves',font='GochiHand',size=78,col=BIRO,seed=2,a='m')
    L=[('STEP ONE','Lure the guests to the lair with the promise of food.'),('STEP TWO','Serve the starters before anyone asks questions.'),('STEP THREE','Hold the dessert to ransom.'),('THE DEMAND','One extra spoon. And maybe a napkin.')]
    for i,(a,b) in enumerate(L):
        y=1350+i*310;q.text(110,y,a,'Oswald',72,RED,'ls',500,wt=600);q.para(560,y-58,b,'BarlowCondensed-Medium',70,1400,INK,1.2)
    q.hand(1060,2730,'Number Two says this is not enough. Overruled.',font='GochiHand',size=82,col=BIRO,seed=5,a='m',w=1900)
    q.stamp('CLASSIFIED',1060,3000,-4,120,RED)
def front(p,k,c):
    swirl(p,520,272,COL[k],58)
    R=236;cx,cy=560,F//2
    if p.low:p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=5),TONER)
    else:
        p.draw(lambda d:d.ellipse((cx-R+6,cy-R+12,cx+R+10,cy+R+14),fill=255),(0,0,0),.4,10);p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255),(22,20,24),1.)
        for r in range(96,R-8,13):p.draw(lambda d,r=r:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=2),(72,70,78),.8)
    p.slip(290,F//2,470,470,-2,(252,246,232),lambda q:(q.cut(S(c['st']),crop(c,1.),410,410,235,235,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'],credit=True)),30+k)
    wipe(p,560,140,1120,350);p.block(560,140,1120,350,(252,248,236),105,1.,6);p.box(560,140,1120,350,p.on((28,24,40)),7,105)
    wipe(p,590,392,1120,486);p.block(590,392,1120,486,(28,24,40),47,1.,5);p.text(855,458,c['n'],'Shrikhand',54,p.on((252,236,200)),'ms',470)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,COL[k][0],0)
    p.text(60,86,'Top secret, baby','Shrikhand',64,p.on((255,250,236)),'ls',720);p.text(CW-60,82,c['n'],'BarlowCondensed-Bold',42,p.on((255,250,236)),'rs',380)
    job(p,c,60,215,1060,50,'BarlowCondensed-Medium');p.text(60,505,'Tell nobody. Smile like a spy.','Shrikhand',36,p.on(COL[k][0] if k!=5 else (20,120,110)),'ls',1060)
POSE=['A spy with a pistol hand','A cat in a lap','Pinky to your lip','Frozen in a block of ice','A sixties dancer mid twist','Number Two adjusting an eye patch','A model on a runway','Someone asleep for thirty years','A golf cart driver','A secret agent behind a newspaper']
def card(p,n):
    c1=(PINK,BLUE)[n];c2=(BLUE,PINK)[n]
    p.text(90,250,'Freeze!','Michroma',170,c1,'ls',1300)
    for x in(1300,1420,1540):daisy(p,x,190,44,(PINK,ORNG,YEL)[(x//120)%3],YEL if x!=1540 else PINK)
    p.text(90,370,'MUSICAL STATUES, SPY STYLE. FOR THE WHOLE TABLE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person runs the music and calls a pose from the list. Everyone else dances, then strikes the pose the moment the music stops. Whoever moves after that is out, and frozen until the next round. Last one dancing wins the round. Most rounds won picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(POSE):
        x=90+(i%2)*740;y=830+(i//2)*120;daisy(p,x+30,y-14,26,(PINK,ORNG,BLUE,PURP)[i%4]);p.text(x+80,y,t,'BarlowCondensed-Medium',46,INK,'ls',640)
    p.text(90,1500,'ROUNDS WON','Oswald',40,c1,'ls',600,wt=600)
    for j in range(6):x=90+j*245;p.lines([(x,1640,x+210,1640)],INK,3);p.box(x,1560,x+210,1620,(170,170,170),2,6)
    p.text(90,1820,'DAISIES FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):daisy(p,960+q*130,DISH['y'][i]-12,30,(PINK,ORNG)[n])
    p.text(90,2160,'Names over the lines. Moving while frozen is very bad form.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['austin','vanessa','evil','two','cat','dance'];ICR=[(0.05,0,1,0.95),(0.35,0.1,1,0.75),(0.02,0,1,0.98),(0.1,0,0.65,0.55),(0.2,0.2,1,1),(0.1,0,1,0.9)];IG=[1.05,1.05,1.05,1.05,1.05,1.05]
def invite(k):
    p=Page(IW,IH,(250,180,40),1440+k,tex='Paper001',amt=.35);p.CREDIT=SHORT;c=COL[k];swirl(p,540,760,c,92,.1,8)
    R=300;cx,cy=540,790;pet=(255,250,238)
    for s,(col,g) in enumerate((((28,24,40),16),(pet,0))):
        for a in range(0,360,45):
            e=np.radians(a+22.5);x,y=cx+345*np.cos(e),cy+345*np.sin(e);p.draw(lambda d,x=x,y=y,g=g:d.ellipse((x-152-g,y-152-g,x+152+g,y+152+g),fill=255),col,1.)
        p.draw(lambda d:d.ellipse((cx-340,cy-340,cx+340,cy+340),fill=255),pet,1.)
    st=CAST[k];p.cut(S(st['st']),crop(st,1.,True),2*(R+40),2*(R+40),cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,st['g']);p.draw(lambda d:d.ellipse((cx-R-46,cy-R-46,cx+R+46,cy+R+46),outline=255,width=14),INK)
    p.block(60,60,1020,262,INK,100,1.);p.text(540,205,'Austin Powers','Shrikhand',126,(255,222,90),'ms',860)
    p.block(70,1216,1010,1850,(255,250,238),70,1.);p.box(70,1216,1010,1850,INK,9,70)
    p.text(540,1302,'You are on the list, baby','Shrikhand',58,(200,26,112),'ms',840);p.lines([(150,1446,930,1446)],INK,4)
    for y,s in((1556,'HOST'),(1672,'WHEN')):p.text(140,y,s,'Oswald',46,INK,'ls',200,wt=600);p.lines([(320,y+18,940,y+18)],INK,4)
    p.text(540,1764,'Come as '+CAST[k]['n'].replace('The ','the ')+'. Velvet is fine','BarlowCondensed-Bold',46,INK,'ms',820);p.text(940,1826,SHORT,'CourierPrime-Regular',17,(110,100,100),'rs')
    return p
TABLE=(110,50,150);ORDER="steak|eggs|hedgehog|trifle|martini"
META={'host':'the one with the evil plan for dessert','door':('Door sign: Austin in the ice','The window of a steel capsule with Austin Powers still frozen inside, frost round the glass, and a dial that goes from ice block to warm goo to groovy to dinner'),'show':('The shark chart from the lair',"A pull down training chart of a shark with a laser beam strapped to its head, and Number Two's memo pinned over it: sea bass instead"),'place':('Sixties singles with secret orders','Six records sliding out of their sleeves on wild sixties swirls, the photo on the sleeve and top secret orders on the back'),'game':('Freeze!','Musical statues, spy style: dance, then strike the called pose when the music stops, then daisies for the food'),'whole':'The Austin Powers kit laid out flat: Austin in the ice for the door, the shark chart, sixties record place cards, a freeze game card and a giant daisy invite','inside':['Austin in the ice for the door','The shark chart from the lair','A sixties single and secret orders for each guest','A freeze card for the table','A giant daisy invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
