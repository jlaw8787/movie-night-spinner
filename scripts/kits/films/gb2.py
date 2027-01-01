"""Ghostbusters II (1989). Five years on, a river of pink slime runs under New York, it reacts to bad moods, and a painted tyrant in a museum wants Dana's baby.
Showpiece: the Vigo painting in its gold frame, leaking pink, with the restorer's report. Door: a hole in the road with the river of slime below. Place: the dancing toaster with the photo on the toast. Game: good vibes only, say something nice before the slime rises. Invite: a late night ad, two for one."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Ghostbusters II (1989)";KEY='ghostbusters-ii-1989';PRE='g2'
STILLS={
 'peter':(18,),
 'dana':(37,),
 'egon':(45,),
 'winston':(17,),
 'louis':(16,),
 'vigo':(0,),
 'river':(39,)
}
CREDIT="Ghostbusters II (1989), Columbia Pictures. Still via TMDB.";SHORT='Ghostbusters II (1989). Still via TMDB.'
INK=(28,26,34);PINK=(236,84,150);DPINK=(170,40,100);SLIME=(250,150,196);CREAM=(248,244,234);GREY=(214,214,210);GOLD=(196,156,70);DRED=(130,30,30);GRN=(120,200,90)
S=lambda i:f'g2-{i}'
CAST=[dict(n='Peter Venkman',st='peter',f=(.34,.38,.7),g=1.12,job='You charm your way through everything. Flirt shamelessly with the dessert, then claim you were only being polite.'),
 dict(n='Dana Barrett',st='dana',f=(.215,.38,.72),g=1.12,job='You have had a strange week. Whenever anyone tells a spooky story, raise one eyebrow and ask if they have tried turning it off and on.'),
 dict(n='Egon Spengler',st='egon',f=(.46,.34,.64),g=1.06,job='You measure everything. Ask someone to rate the mood at the table out of ten every hour, and write it down.'),
 dict(n='Winston Zeddemore',st='winston',f=(.44,.36,.72),g=1.05,job='You are the steady one. When things get loud, say something calm and reasonable, then pass the bread.'),
 dict(n='Louis Tully',st='louis',f=(.44,.38,.62),g=1.15,job='You are the lawyer tonight, and also the accountant. Offer free advice to anyone who mentions money, whether they want it or not.'),
 dict(n='Vigo',st='vigo',f=(.53,.34,.66),g=1.05,job='You are the painting on the wall. Stare at people across the table very seriously, then smile the moment they notice.')]
stock=lambda k:CREAM
NAME=dict(x=805,y=250,w=520,s=124,a='m')
GSTOCK=[CREAM,(246,240,242)]
DISH=dict(x=110,y=(1920,2010),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1326,w=740,s=112,f='felt',rot=-1,col=[28,26,34],a='m'),host=dict(x=330,y=1456,w=600,s=84),day=dict(x=330,y=1572,w=340,s=84),time=dict(x=720,y=1572,w=210,s=84))
def drop(p,x,y,s=1.):
    """a drop of pink slime, for scores"""
    P=[(x,y-40*s),(x+22*s,y-6*s),(x+26*s,y+14*s),(x+12*s,y+30*s),(x-12*s,y+30*s),(x-26*s,y+14*s),(x-22*s,y-6*s)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),SLIME,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=3),p.on(DPINK,TONER))
def stripes(p,x0,y0,x1,y1,a=(244,120,30),b=(250,248,240),s=110):
    """a road barrier"""
    wipe(p,x0,y0,x1,y1);p.block(x0,y0,x1,y1,b,14,1.,7)
    im=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(im);h=y1-y0
    for x in range(int(x0-h-s*2),int(x1+s),2*s):d.polygon([(x,y1),(x+h,y0),(x+h+s,y0),(x+s,y1)],fill=255)
    m=Image.new('L',(p.W,p.H),0);ImageDraw.Draw(m).rounded_rectangle((x0,y0,x1,y1),14,fill=255);m=np.minimum(np.asarray(im),np.asarray(m)).astype(np.float32)/255;p.paint(blur(m[int(y0):int(y1)].copy(),1.),p.on(a,(150,150,150)),1. if not p.low else .5,0,y0)
    p.box(x0,y0,x1,y1,p.on((60,50,44)),6,14)
def frame(p,x0,y0,x1,y1,w=190):
    """a heavy gold frame: three steps, each side lit on its own"""
    L=((0,(150,104,34)),(.16,(222,176,82)),(.42,(176,126,46)),(.72,(238,200,112)),(.88,(120,80,26)))
    if p.low:[p.box(x0+w*a,y0+w*a,x1-w*a,y1-w*a,TONER,7) for a,_ in L]+[p.box(x0+w,y0+w,x1-w,y1-w,TONER,7)];return
    p.draw(lambda d:d.rectangle((x0+10,y0+30,x1+30,y1+50),fill=255),(0,0,0),.6,34);K=(1.14,.82,.66,.96)     # top, right, bottom, left
    for i,(a,c) in enumerate(L):
        b=(L[i+1][0] if i<len(L)-1 else 1.);A=[(x0+w*a,y0+w*a),(x1-w*a,y0+w*a),(x1-w*a,y1-w*a),(x0+w*a,y1-w*a)];B=[(x0+w*b,y0+w*b),(x1-w*b,y0+w*b),(x1-w*b,y1-w*b),(x0+w*b,y1-w*b)]
        for s in range(4):
            k=K[s] if i%2==0 else K[(s+2)%4];t=(s+1)%4;poly(p,[A[s],A[t],B[t],B[s]],tuple(int(min(255,v*k)) for v in c),1.,0)
    for s in range(4):
        n=int(((x1-x0) if s%2==0 else (y1-y0))/96);e=w*.57
        for q in range(1,n):
            x,y=((x0+(x1-x0)*q/n,y0+e),(x1-e,y0+(y1-y0)*q/n),(x0+(x1-x0)*q/n,y1-e),(x0+e,y0+(y1-y0)*q/n))[s]
            if x0+w<x<x1-w or y0+w<y<y1-w:ball(p,x,y,19,(232,190,98))
WALLP=((178,222,214),(250,222,150),(196,214,240),(226,206,236),(206,230,178),(250,208,186))
def burst(p,x,y,r,col,n=18,k=.8,rot=0,edge=None):
    P=[(x+(r if i%2==0 else r*k)*np.sin(np.pi*i/n+rot),y-(r if i%2==0 else r*k)*np.cos(np.pi*i/n+rot)) for i in range(2*n)];p.draw(lambda d:d.polygon([(a+8,b+12) for a,b in P],fill=255),(20,10,40),.5,8);poly(p,P,col,1.,8,edge or INK)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (66,66,70),1301,low,tex='Paper006',amt=.9);p.CREDIT=CREDIT
    if not low:tone(p,(1+.2*noise(3508,2480,3,5)+.1*noise(3508,2480,9,6)+.06*noise(3508,2480,240,7)).astype(np.float32));p.block(1140,0,1340,760,(240,196,50),0,.55)
    cx,cy,R=1240,1640,930;g=np.random.default_rng(5);P=curve([(cx+R*(1+g.uniform(-.06,.07))*np.cos(a),cy+R*(1+g.uniform(-.06,.07))*np.sin(a)) for a in np.linspace(0,2*np.pi,30,False)],6,True)
    if not low:
        p.draw(lambda d:d.polygon(P,fill=255),(255,60,190),.75,110)
        for _ in range(16):
            a=g.uniform(0,6.28);Q=[(cx+R*np.cos(a),cy+R*np.sin(a))]
            for _ in range(6):a+=g.normal(0,.25);Q.append((Q[-1][0]+80*np.cos(a),Q[-1][1]+80*np.sin(a)))
            path(p,Q,(24,24,28),9)
        poly(p,[((x-cx)*1.045+cx,(y-cy)*1.045+cy) for x,y in P],(34,32,36),1.,4)
    clear(p,P);w=2100;p.cut(S('river'),face((.53,.5,1.),1.),w,w,cx,cy,lambda d,W,H:d.polygon([((x-cx+w/2)*2,(y-cy+w/2)*2) for x,y in P],fill=255),0,1.25);poly(p,P,(0,0,0),0. if not low else 1.,9,(20,16,22))
    stripes(p,90,230,2390,470);[p.block(x,470,x+70,760,(236,232,220),0,1.,6) for x in(200,2210)] if not low else None
    for x in(330,2150):
        p.block(x-70,160,x+70,232,(50,50,54),10,1.,6)
        if not low:p.draw(lambda d,x=x:d.ellipse((x-150,-60,x+150,240),fill=255),(255,170,40),.5,60)
        wipe(p,x-62,36,x+62,162);p.draw(lambda d,x=x:d.ellipse((x-62,36,x+62,160),fill=255),p.on((255,190,60),(190,190,190)),1.)
    wipe(p,600,150,1880,550);p.block(600,150,1880,550,(250,208,40),20,1.,8);p.box(626,176,1854,524,INK,8,12);p.text(1240,328,'WE ARE JUST DIGGING','BarlowCondensed-Bold',150,INK,'ms',1160);p.text(1240,466,'NOTHING STRANGE DOWN THERE','BarlowCondensed-Bold',104,p.on((190,36,40)),'ms',1160)
    wipe(p,170,2640,2310,3390);p.block(170,2640,2310,3390,(244,120,30),26,1.,9);p.box(200,2670,2280,3360,p.on((30,24,24)),10,14)
    p.text(1240,2860,'DINNER BELOW','BarlowCondensed-Bold',236,p.on((28,22,24)),'ms',1900);p.text(1240,3000,'Good moods only. It can tell, and it gets bigger','BarlowCondensed-Bold',106,p.on((28,22,24)),'ms',1940)
    p.block(260,3060,2220,3310,(28,22,26),14,1.,6);p.text(1240,3224,'Ghostbusters II tonight, with dinner','BarlowCondensed-Bold',138,p.on((255,130,200)),'ms',1840)
    p.text(2290,2624,CREDIT,'CourierPrime-Regular',20,p.on((230,226,226)),'rs')
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (74,22,34),1303,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    if not low:
        for y in range(0,3700,300):
            for x in range(0,2700,240):
                X=x+(120 if y//300%2 else 0);[p.draw(lambda d,Q=Q:d.line(Q,fill=255,width=7),(96,34,48),.8,1.6) for Q in(ring(X,y,64,110,0,360,30),ring(X,y,30,60,0,360,20),ring(X,y+150,18,18,0,360,12))]
        yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);tone(p,1.3-.75*np.clip(np.hypot((xx-1240)/1500,(yy-1000)/2000),0,1))
    x0,y0,x1,y1=270,120,2210,2200;frame(p,x0,y0,x1,y1);w=190
    p.bleed(S('vigo'),(.265,.0,.795,1.),x0+w,y0+w,x1-x0-2*w,y1-y0-2*w,1.08)
    if not low:tone(p,(np.linspace(.6,1,60)[:,None]*np.ones((1,x1-x0-2*w))).astype(np.float32),x0+w,y0+w)
    PK=(240,70,156);slime(p,[(x0+30,1990),(x0+250,1950),(x0+430,2030),(x0+700,1980),(x0+880,2090),(x0+900,2180),(x0+800,2250),(x0+760,2420),(x0+690,2430),(x0+650,2290),(x0+540,2260),(x0+470,2390),(x0+430,2640),(x0+350,2660),(x0+310,2450),(x0+240,2300),(x0+110,2280),(x0+70,2470),(x0-20,2480),(x0-50,2250),(x0-40,2080)],PK,3)
    slime(p,[(1940,2050),(2080,2010),(2200,2060),(2260,2190),(2240,2330),(2180,2440),(2120,2330),(2040,2260),(1960,2240),(1900,2140)],PK,6)
    # the plate under it
    X0,Y0,X1,Y1=930,2236,2160,2600
    if not low:p.draw(lambda d:d.rounded_rectangle((X0+8,Y0+14,X1+8,Y1+14),14,fill=255),(0,0,0),.5,14)
    wipe(p,X0,Y0,X1,Y1);p.block(X0,Y0,X1,Y1,(214,172,84),14,1.,8);tube(p,X0,Y0,X1,Y1,.34,90) if not low else None;p.box(X0+18,Y0+18,X1-18,Y1-18,p.on((96,62,20)),5,8);K=(52,32,12);cx=(X0+X1)//2
    p.text(cx,Y0+110,'VIGO THE CARPATHIAN','PlayfairSC-Black',96,K,'ms',1110);p.text(cx,Y0+178,'BORN 1505. DIED 1610, EVENTUALLY','BarlowCondensed-Bold',62,K,'ms',1110);p.text(cx,Y0+252,'Poisoned, stabbed, shot, hung,','IMFell',66,K,'ms',1110);p.text(cx,Y0+322,'stretched and a few more','IMFell',66,K,'ms',1110)
    p.slip(2290,2520,330,160,-5,(250,226,110),lambda q:q.hand(165,112,'"Ouch."','PermanentMarker',96,INK,0,3,300,'m'),1309)
    def rep(q):
        q.text(130,124,'MANHATTAN MUSEUM OF ART','PlayfairSC-Black',70,INK,'ls',1020);q.text(130,216,'RESTORATION REPORT','Oswald',84,q.on((170,40,100)),'ls',1160,wt=600);q.lines([(70,250,1230,250)],INK,5)
        for i,(a,b) in enumerate((('Eyes','follow you about'),('Paint','still wet. Pink'),('Subject','was facing left on Monday'),('Advice','do not hang near the food'))):y=338+i*84;q.text(70,y,a,'CourierPrime-Bold',58,INK,'ls');q.hand(360,y,b,'GochiHand',80,BIRO,0,3+i,860)
    p.slip(1560,3050,1300,660,1.6,(250,248,240),rep,1307);p.tape(926,2744,40,1,170);p.tape(2216,2740,-40,2,170)
    def jan(q):
        q.hand(360,120,'"Everything you are','GochiHand',88,INK,0,3,660,'m');q.hand(360,220,'doing is bad. I want','GochiHand',88,INK,0,4,660,'m');q.hand(360,320,'you to know this."','GochiHand',88,INK,0,5,660,'m');q.text(360,420,'Dr Janosz Poha, to staff','BarlowCondensed-Bold',56,q.on((170,40,100)),'ms',640)
    p.slip(480,3010,720,470,-3,(214,236,214),jan,1311)
    p.text(480,3380,'Ghostbusters II, with dinner','BarlowCondensed-Bold',80,p.on((255,150,206)),'ms',780)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:
        C=WALLP[k];p.block(0,0,CW,F,C,0,1.)
        for x in range(0,CW,118):p.lines([(x,0,x,F)],tuple(int(v*.9) for v in C),5)
        for y in range(40,F,118):p.lines([(0,y,CW,y)],tuple(int(v*.9) for v in C),5)
    # the slice, just popped
    T=curve([(96,440),(84,210),(52,150),(62,70),(140,26),(270,16),(400,26),(478,70),(488,150),(456,210),(444,440)],8,True);clear(p,T)
    if not p.low:p.draw(lambda d:d.polygon([(x+8,y+10) for x,y in T],fill=255),(40,40,50),.4,10)
    poly(p,T,(176,110,52),1.,6);puff(p,T,.25,.05,40+k);I=[((x-270)*.91+270,(y-226)*.93+230) for x,y in T];poly(p,I,(236,196,130),1.,0) if not p.low else None
    p.cut(S(c['st']),crop(c,330/340),330,340,270,226,lambda d,w,h:d.rounded_rectangle((0,0,w,h),70,fill=255),0,c['g'])
    # the toaster along the foot
    X0,Y0,X1,Y1=26,404,CW-26,F+40;wipe(p,X0,Y0,X1,Y1);p.block(X0,Y0,X1,Y1,(206,212,220),54,1.,7)
    if not p.low:
        h,w=F-Y0,X1-X0;yy=np.linspace(0,1,h)[:,None];m=1.1-.36*np.exp(-((yy-.5)/.16)**2)+.12*np.exp(-((yy-.16)/.07)**2)-.2*np.clip(yy-.72,0,1);im=Image.new('L',(w,h+80),0);ImageDraw.Draw(im).rounded_rectangle((0,0,w,h+79),54,fill=255);A=np.asarray(im,np.float32)[:h]/255;tone(p,(1+(m-1)*A).astype(np.float32),X0,Y0);p.box(X0,Y0,X1,Y1,(90,96,106),6,54)
    p.block(70,398,470,414,(40,42,48),8,1.,4)
    p.block(560,430,1000,506,(30,26,34),12,1.,5);p.text(780,488,c['n'].upper(),'BarlowCondensed-Bold',56,p.on((255,150,206)),'ms',410)
    p.cut_dot(1076,468,40,(40,42,48),(90,96,106),5);p.lines([(1076,468,1100,440)],p.on((240,240,240)),7)
    slime(p,[(500,392),(560,384),(700,394),(900,386),(1080,392),(1130,410),(1120,440),(1090,428),(1040,426),(1020,476) if k%2 else (1030,440),(1006,424),(900,424),(700,422),(620,426),(560,426),(548,500),(530,516),(514,496),(508,430)],(240,70,156),9+k)
    wipe(p,530,110,1080,314);p.block(530,110,1080,314,(252,250,244),22,1.,7);p.box(530,110,1080,314,p.on((170,40,100)),7,22);p.text(530,84,'FEELING: GOOD, SO FAR','BarlowCondensed-Bold',40,p.on((120,30,76)),'ls')
    p.text(CW-16,24,SHORT,'CourierPrime-Regular',13,p.on((70,70,80)),'rs')
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,(170,40,100),0)
    p.text(60,90,'Keep this to yourself','BarlowCondensed-Bold',66,p.on((255,224,240)),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',42,p.on((255,224,240)),'rs',360)
    job(p,c,60,215,1060,50,'BarlowCondensed-Medium');p.text(60,505,'Stay positive. The slime is listening','BarlowCondensed-Bold',38,p.on((170,40,100)),'ls',1060)
VIBE=['Cold soup','A parking ticket','Monday mornings','A wet sock','Traffic on a bridge','A haunted painting','The last slice taken','A slow lift','Rain on your birthday','An overdue library book','A toaster that burns everything','A film with no ending']
def card(p,n):
    c1=(DPINK,INK)[n];c2=(INK,DPINK)[n]
    p.text(90,250,'Good vibes only','Oswald',150,c1,'ls',1480,wt=600)
    p.text(90,360,'FOR THE WHOLE TABLE. KEEP THE SLIME DOWN','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,430,'Take turns. The person on your left picks a line and reads it out. You have ten seconds to say something nice about it. Manage it and the table cheers. Freeze, frown or complain, and you shade a drop in your slime jar. First to fill five drops loses. Fewest drops picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(VIBE):
        x=90+(i%2)*740;y=830+(i//2)*110;p.text(x,y,f'{i+1}.','Oswald',44,c1,'ls',wt=600);p.text(x+80,y,t,'BarlowCondensed-Medium',46,INK,'ls',620)
    p.text(90,1560,'SLIME JARS','Oswald',40,c1,'ls',600,wt=600)
    for j in range(6):
        x=150+j*240;p.box(x-70,1600,x+70,1760,INK,4,20)
        for q in range(5):p.lines([(x-60,1740-q*28,x+60,1740-q*28)],(200,200,200),2)
    p.text(90,1830,'SLIME FOR THE FOOD, OUT OF FIVE. MORE IS BETTER, JUST THIS ONCE','Oswald',34,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):drop(p,960+q*130,DISH['y'][i]-8,1.)
    p.text(90,2200,'Write names under the jars. No complaining about the rules.','BarlowCondensed-Medium',40,INK,'ls',1480)
IST=['peter','dana','egon','winston','louis','vigo'];ICR=[(0,0,0.8,0.8),(0,0,0.65,0.65),(0.1,0,0.85,0.75),(0.05,0,1,0.95),(0.1,0.05,0.75,0.7),(0,0,1,1)];IG=[1.1,1.1,1.05,1.05,1.15,1.15]
def invite(k):
    p=Page(IW,IH,(64,40,140),1340+k,tex='Paper001',amt=.35);p.CREDIT=SHORT;st=CAST[k]
    im=Image.new('L',(IW,IH),0);d=ImageDraw.Draw(im)
    for i in range(0,40,2):a,b=i*np.pi/20,(i+1)*np.pi/20;d.polygon([(540,700),(540+2600*np.cos(a),700+2600*np.sin(a)),(540+2600*np.cos(b),700+2600*np.sin(b))],fill=255)
    p.paint(blur(np.asarray(im,np.float32)/255,1.2),(90,60,180),1.)
    for o,c in((9,(20,12,50)),(0,(255,226,60))):p.text(540+o,220+o,"WE'RE BACK",'Bangers',250,c,'ms',960)
    p.text(540,312,'TWO IN ONE SPECIAL. DINNER AND A FILM','BarlowCondensed-Bold',62,(255,255,255),'ms',960)
    p.block(96,356,984,1076,(250,250,244),20,1.);p.bleed(S(st['st']),crop(st,848/680,True),116,376,848,680,st['g'],.95,False);p.text(1000,1838,SHORT,'CourierPrime-Regular',16,(110,100,110),'rs')
    burst(p,880,1060,176,(240,40,110),16,.82);p.text(880,1040,'FREE','Bangers',96,(255,255,255),'ms',rot=8);p.text(886,1116,'BALLOON','Bangers',74,(255,226,60),'ms',240,rot=8)
    burst(p,190,1060,160,(60,200,90),16,.82,.1);p.text(190,1040,'FREE','Bangers',88,(255,255,255),'ms',rot=-8);p.text(196,1108,'MUG','Bangers',88,(20,12,50),'ms',rot=-8)
    p.block(70,1170,1010,1850,(252,250,240),26,1.,8);burst(p,880,1060,176,(240,40,110),16,.82);p.text(880,1040,'FREE','Bangers',96,(255,255,255),'ms',rot=8);p.text(886,1116,'BALLOON','Bangers',74,(255,226,60),'ms',240,rot=8);burst(p,190,1060,160,(60,200,90),16,.82,.1);p.text(190,1040,'FREE','Bangers',88,(255,255,255),'ms',rot=-8);p.text(196,1108,'MUG','Bangers',88,(20,12,50),'ms',rot=-8)
    p.lines([(150,1352,930,1352)],INK,4)
    for y,s in((1456,'HOST'),(1572,'WHEN')):p.text(130,y,s,'BarlowCondensed-Bold',56,INK,'ls',180);p.lines([(320,y+18,950,y+18)],INK,4)
    p.text(540,1690,'CALL NOW AND SIT AS '+the(st['n']).upper(),'BarlowCondensed-Bold',58,(170,40,100),'ms',840);p.text(540,1786,'Ghostbusters II. Offer ends at dessert','BarlowCondensed-Bold',52,INK,'ms',840)
    return p
TABLE=(90,40,70);ORDER="goulash|hot dogs|bagel|slime|crumpets|jell|lemonade"
META={'host':'the one keeping everyone cheerful','door':('Door sign: a hole in the road','A road barrier and a hole in the street with the river of pink slime glowing below. We are just digging, nothing strange down there. Ghostbusters II tonight.'),'show':('The Vigo painting, leaking','Vigo the Carpathian in a heavy gold frame with pink slime running out of it, a brass plate with how he died, and the restoration report: eyes follow you about, paint still wet'),'place':('Dancing toaster place cards','Six chrome toasters dripping pink slime, the photo on the toast that just popped up and a secret job on the back'),'game':('Good vibes only','Ten seconds to say something nice about something awful, or shade a drop in your slime jar, then slime for the food'),'whole':'The Ghostbusters II kit laid out flat: a hole in the road for the door, the Vigo painting, dancing toaster place cards, a good vibes only game card and a late night ad invite','inside':['A hole in the road for the door','The Vigo painting, leaking pink','A dancing toaster and a secret job for each guest','A good vibes only card for the table','A late night ad for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
