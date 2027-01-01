"""Space Jam (1996). A basketball legend is pulled into a cartoon world to help the Tune Squad win a game against alien invaders.
Showpiece: the last play, drawn on the coach's court board. Door: the golf hole he got pulled down. Place: a basketball with the name on athletic tape. Game: cartoon physics. Invite: an all day pass to the worst theme park in space."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Space Jam (1996)";KEY='space-jam-1996';PRE='sjm'
STILLS={'mj':(19,),'bugs':(11,),'lola':(9,),'monstars':(3,),'bill':(11,),'swack':(8,),'dunk':(18,)
}
CREDIT="Space Jam (1996), Warner Bros. Still via TMDB.";SHORT='Space Jam (1996). Still via TMDB.'
INK=(24,24,40);ORANGE=(240,120,30);BLUE=(30,80,170);RED=(214,40,46);PURPLE=(60,30,96);WHITE=(252,250,246)
S=lambda i:f'sjm-{i}'
CAST=[dict(n='Michael',st='mj',f=(.655,.42,.8),job='You are the star player. Pass the bread to everyone before you take any.'),
 dict(n='Bugs Bunny',st='bugs',f=(.585,.44,.84),job='You are the team captain. Ask the cook what is up, every time food comes out.'),
 dict(n='Lola Bunny',st='lola',f=(.43,.38,.7),job='You are the best shooter in the room. Land a balled-up napkin in an empty cup.'),
 dict(n='The Monstars',st='monstars',f=(.64,.46,.92),g=1.15,job='You are a team of aliens who borrow other people\'s talent. Steal one chip from every plate, then give it back.'),
 dict(n='Bill Murray',st='bill',f=(.27,.44,.78),job='You turned up uninvited and nobody minds. Help yourself to seconds first.'),
 dict(n='Swackhammer',st='swack',f=(.28,.5,.9),job='You own a theme park on another planet. Try to sign the best cook to your side.')]
LEA=(206,104,40)
stock=lambda k:LEA
NAME=dict(x=590,y=316,w=480,s=124)
GSTOCK=[WHITE,(238,242,252)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1262,w=720,s=112,f='felt',rot=-1,col=[24,24,40],a='m'),host=dict(x=400,y=1446,w=500,s=92,col=[26,48,142]),day=dict(x=400,y=1558,w=310,s=92,col=[26,48,142]),time=dict(x=750,y=1558,w=170,s=92,col=[26,48,142]))
def ball(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.ellipse((x-18*s,y-18*s,x+18*s,y+18*s),outline=255,width=3),d.line((x-18*s,y,x+18*s,y),fill=255,width=2),d.line((x,y-18*s,x,y+18*s),fill=255,width=2)),col,1.)
glass=sys.modules['kit'].ball
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (94,160,62),7301,low,tex='Paper006',amt=.9);p.CREDIT=CREDIT
    if not low:                                         # a mown green
        yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);u=xx+.42*yy;st=np.tanh(6*np.sin(u/185));tone(p,(1+.075*st+.05*noise(3508,2480,3,5)+.05*noise(3508,2480,420,6)).astype(np.float32))
    cx,cy,R=1240,1530,800
    if not low:
        p.draw(lambda d:d.ellipse((cx-R-40,cy-R-40,cx+R+40,cy+R+40),fill=255),(30,60,20),.6,20)
        n=2*R+60;yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-n/2;d=np.hypot(xx,yy);I=np.ones((n,n,3),np.float32)*np.array((238,244,246),np.float32)*(.86+.16*np.cos(np.arctan2(yy,xx)+2.2))[...,None];p.place(np.clip(I,0,255),np.clip(R+24-d,0,1),cx,cy,0,0)
    p.cut(S('mj'),face((.66,.46,.92),1),2*R-50,2*R-50,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.06)
    if not low:
        n=2*R;yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-R;d=np.hypot(xx,yy)/(R-25);tone(p,np.where(d<1,1-.7*np.clip((d-.82)/.18,0,1)**1.6,1).astype(np.float32),cx-R,cy-R)
    else:p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=12),TONER)
    # the flag
    p.lines([(2160,1180,2160,150)],p.on((246,246,240)),26)
    if not low:p.lines([(2169,1180,2169,150)],(170,176,170),8);p.draw(lambda d:d.line([(2160,1180),(1900,1330)],fill=255,width=22),(40,76,28),.5,7)
    F0=[(2148,160)]+[(2148-90*i,160+16*np.sin(i*.9)) for i in range(1,11)]+[(1240,170)]+[(1248+90*i,440+18*np.sin(i*.9+.4)) for i in range(0,10)]+[(2148,450)];poly(p,F0,RED,1.,9);puff(p,F0,.3,.02)
    p.text(1700,372,'THIS WAY DOWN','Bungee',124,p.on(WHITE),'ms',830,rot=-1)
    p.text(2380,2400,CREDIT,'CourierPrime-Regular',20,p.on((220,240,200)),'rs')
    p.text(1240,2640,'MIND YOUR HEAD','Bungee',220,p.on(WHITE),'ms',2160);p.text(1240,2800,'THEN THE REST OF YOU','Bungee',124,p.on((255,226,70)),'ms',2000)
    for i,t in enumerate(('If a white glove comes out of the hole, shake it.','Reach in for your golf ball at your own risk.')):p.text(1240,2950+i*112,t,'BarlowCondensed-Medium',96,p.on(WHITE),'ms',2050)
    p.text(1240,3320,'SPACE JAM TONIGHT, WITH DINNER','Bungee',110,p.on(WHITE),'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (36,70,150),7303,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    X0,Y0,X1,Y1=150,420,2330,3010;WD=(222,174,112)
    p.text(1240,210,'THE LAST PLAY','Bungee',210,p.on(WHITE),'ms',2100);p.text(1240,340,'DOWN BY ONE. TEN SECONDS LEFT. NOBODY PANIC','Oswald',84,p.on((255,214,70)),'ms',2080,wt=600)
    wood(p,X0,Y0,X1,Y1,WD,13,True,6,.05)
    ln=p.on(WHITE,(150,150,150));L=14
    p.box(X0+40,Y0+40,X1-40,Y1-40,ln,L)
    cx=1240
    if not low:p.block(cx-330,Y0+46,cx+330,Y0+800,(196,44,50),0,.9)
    p.box(cx-330,Y0+40,cx+330,Y0+800,ln,L);p.draw(lambda d:d.ellipse((cx-240,Y0+560,cx+240,Y0+1040),outline=255,width=L),ln)
    p.draw(lambda d:d.arc((cx-920,Y0-480,cx+920,Y0+1300),15,165,fill=255,width=L),ln)
    p.lines([(cx-110,Y0+130,cx+110,Y0+130)],ln,20);p.draw(lambda d:d.ellipse((cx-52,Y0+140,cx+52,Y0+244),outline=255,width=16),p.on((250,140,30)))
    p.draw(lambda d:d.arc((cx-430,Y1-470,cx+430,Y1+390),180,360,fill=255,width=L),ln)
    pen=p.on((16,20,40));rd_=p.on((190,20,30));bl=p.on((20,50,170))
    def X(x,y,s=58,c=None):sketch(p,[(x-s,y-s),(x+s,y+s)],c or rd_,17,int(x));sketch(p,[(x+s,y-s),(x-s,y+s)],c or rd_,17,int(y))
    def O(x,y,t,s=74):sketch(p,ring(x,y,s,s,20,380,26),bl,15,int(x+y));p.hand(x,y+28,t,'PermanentMarker',66,bl,0,int(x),None,'m')
    def arrow(P,c,dash=0,w=14):
        Q=curve(P,16);path(p,Q,c,w,dash);a=np.arctan2(Q[-1][1]-Q[-8][1],Q[-1][0]-Q[-8][0]);x,y=Q[-1];path(p,[(x+70*np.cos(a+2.6),y+70*np.sin(a+2.6)),(x,y),(x+70*np.cos(a-2.6),y+70*np.sin(a-2.6))],c,w)
    M=lambda x,y,t,s=92,c=None,r=-2,a='m',w=None:p.hand(x,y,t,'PermanentMarker',s,c or pen,r,int(x+y)%89,w,a)
    X(790,980);X(1690,980);X(1010,1320);X(1480,1320);X(1240,1580)
    O(560,1840,'LB');O(420,1290,'DD');O(1960,1290,'BM');O(1760,2200,'BB')
    O(1240,2420,'23',92)
    arrow([(1680,2250),(1520,2340),(1360,2400)],bl,70);arrow([(1190,2320),(980,2060),(1420,1900),(1080,1740),(1000,1520),(1180,1060),(1238,690)],bl,0,20)
    M(1940,1420,'nobody knows',74,bl);M(1940,1500,'how he got here',74,bl)
    M(470,1430,'flaps about,',74,bl);M(470,1510,'useful later',74,bl)
    M(600,2000,'do not call her doll',66,bl,-3)
    M(1850,2360,'hands it over.',74,bl);M(1850,2440,'takes a bow',74,bl)
    M(1700,1610,'the big purple one',74,rd_)
    M(1870,1830,'all five jump on him',80,rd_,-3,'m',760);arrow([(1800,1890),(1660,1940),(1530,1900)],rd_)
    M(1190,2640,'start here, half court',96,bl,-1);M(560,730,'STRETCH',170,pen,-6,'m',640);M(520,850,'more than that',78,pen,-6)
    M(1950,760,'foul? what foul.',84,pen,3,'m',560);M(1950,860,'keep running',84,pen,3,'m',560)
    M(300,2790,'it is a cartoon. anything goes',84,pen,-1,'l',560)
    p.photo(S('dunk'),(.0,.06,1,.9),1150,552,1610,3120,2.2,1.08,border=24,tapes=((-.92,-.9,34),(.92,-.9,-34)))
    p.text(160,3200,'SPACE JAM,','Bungee',118,p.on(WHITE),'ls',780);p.text(160,3320,'WITH DINNER','Bungee',118,p.on((255,214,70)),'ls',780);p.text(160,3410,'Wipe the board after the game','BarlowCondensed-Medium',60,p.on(WHITE),'ls',780)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F)
    if not p.low:                                       # pebbled leather
        yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);q=np.sin(xx*.62+1.3*noise(F,CW,26,k+1))*np.sin(yy*.62+1.3*noise(F,CW,26,k+7));tone(p,(1.05+.085*q+.03*noise(F,CW,200,k)-.28*((xx/CW-.42)**2+(yy/F-.35)**2)).astype(np.float32))
    sm=p.on((28,18,14));w=15
    for a,b in((-560,1180),):
        P=curve([(470,-20),(492,120),(500,272),(492,420),(470,F+20)],14);path(p,P,sm,w)
    path(p,curve([(470,60),(760,92),(1000,60),(CW+30,-10)],14),sm,w);path(p,curve([(470,490),(760,452),(1000,486),(CW+30,F+6)],14),sm,w)
    x,y,r=250,272,206
    if not p.low:p.draw(lambda d:d.ellipse((x-r-16,y-r-16,x+r+16,y+r+16),fill=255),(28,18,14),1.)
    p.cut(S(c['st']),crop(c,1),2*r,2*r,x,y,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06));p.draw(lambda d:d.ellipse((x-r-8,y-r-8,x+r+8,y+r+8),outline=255,width=8),p.on((250,214,150)))
    # athletic tape, torn at both ends
    g=np.random.default_rng(k+3);T=[(560,206),(1100,196)]+[(1100+g.uniform(-9,9),196+i*17) for i in range(1,9)]+[(1098,342),(558,352)]+[(560+g.uniform(-9,9),352-i*17) for i in range(1,9)]
    if not p.low:p.draw(lambda d:d.polygon([(a+5,b+7) for a,b in T],fill=255),(70,26,4),.5,5)
    poly(p,T,(250,248,240),1.,5)
    if not p.low:m,a,b=inside(p,T,1);tone(p,(1+.05*m*np.sin(np.arange(m.shape[1])*.9)[None,:]).astype(np.float32),a,b)
    p.text(830,152,c['n'].upper(),'Bungee',46,p.on((40,18,8)),'ms',500);p.text(830,416,'OFFICIAL SIZE. UNOFFICIAL RULES','Oswald',34,p.on((40,18,8)),'ms',520,wt=600)
    p.text(CW-16,F-12,SHORT,'CourierPrime-Regular',12,p.on((70,30,10)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,WHITE,0,1.,0);p.block(0,0,CW,118,BLUE,0,1.,5);p.text(60,82,"Coach's orders",'Bungee',58,p.on(WHITE),'ls',640);p.text(CW-60,80,c['n'],'Oswald',46,p.on((255,214,70)),'rs',420,wt=600);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,504,'Keep it in the huddle.','Bungee',40,p.on(RED),'ls',1060)
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,240,'Cartoon physics','Bungee',120,c1,'ls',1480)
    p.text(90,360,'ACT OUT THE GAG. THE TABLE GUESSES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a cartoon gag from the list in secret and act it out with no words, the bigger the better. The first person to guess it scores, and so do you. Nobody gets it in a minute and nobody scores.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['Run off a cliff and only fall when you look down','Get flattened by a piano','Stretch your arm across the room','Spin so fast you turn into a whirlwind','Step on a rake','Get your nose tied in a knot']
    for i,t in enumerate(L):p.text(110,840+i*80,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BASKETBALLS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,150,170),2)
        for q in range(5):ball(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points sweeps the court. And the kitchen.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,(64,26,104),7340+k,amt=.35);p.CREDIT=SHORT;c=CAST[k];SL=(150,214,40)
    r=np.random.default_rng(k+40);p.draw(lambda d:[d.ellipse((x-z,y-z,x+z,y+z),fill=255) for x,y,z in zip(r.uniform(0,IW,150),r.uniform(0,IH,150),r.uniform(1,4.5,150))],(240,230,255),.9,1)
    W=IW;P=[(0,0),(W,0),(W,330)];x=W
    for i,h in enumerate((120,250,90,310,150,220,100,260)):P+=curve([(x,330+(i%2)*6),(x-34,330+h*.5),(x-68,330+h),(x-102,330+h*.5),(x-136,330)],6);x-=136
    Q=[(a,b-130) for a,b in P[2:]];Q=[(0,0),(W,0)]+Q;poly(p,Q,SL,1.);puff(p,Q,.3,.01)
    p.text(540,128,'MORON MOUNTAIN','Bungee',100,(44,16,76),'ms',980);p.text(540,196,'THE WORST FUN IN THE GALAXY','Oswald',46,(44,16,76),'ms',900,wt=600)
    def tk(q):
        q.box(20,20,q.W-20,q.H-20,PURPLE,5,20);q.text(q.W//2,98,'ALL DAY PASS','Bungee',76,(230,80,20),'ms',780);q.lines([(70,308,q.W-70,308)],INK,3)
        for y,s in((460,'HOST'),(572,'TIP OFF')):q.text(60,y,s,'Oswald',46,PURPLE,'ls',220,wt=600);q.lines([(290,y+26,q.W-60,y+26)],INK,3)
        q.text(q.W//2,690,'Space Jam, with dinner. Pass is void if you win','BarlowCondensed-Medium',50,INK,'ms',800)
    p.slip(540,1370,900,770,0,(250,246,226),tk,7350+k)
    for y in(985+45,):
        for s in(90,990):p.draw(lambda d:d.ellipse((s-34,1370-34,s+34,1370+34),fill=255),(64,26,104),1.)
    p.photo(S(c['st']),crop(c,720/560,True),720,560,540,640,(1.5,-1.5,1,-1,1.5,-1)[k],c.get('g',1.06),border=20)
    p.text(540,1850,'SWACKHAMMER IS NOT RESPONSIBLE FOR ANYTHING','Oswald',40,SL,'ms',920,wt=500)
    return p
TABLE=(40,24,70);ORDER="carrot sticks|cheese balls|pigs in blankets|meatball subs|tenders and wedges|chocolate pudding|orange cooler"
META={'host':'the coach of a cartoon basketball team','door':('Door sign: this way down','A golf green seen from above with Michael looking up out of the hole, and a flag that points the way in'),'show':('The last play',"The coach's court board with the final play drawn in marker, and a still of the stretch that won it"),'place':('Basketball place cards','Six basketballs in pebbled leather with a photo, and the name on a strip of athletic tape'),'game':('Cartoon physics','Act out a cartoon gag with no words until someone guesses, then basketballs for the food'),'whole':'The Space Jam kit laid out flat: a golf hole door sign, the last play on a court board, basketball place cards, a cartoon physics game card and a theme park pass','inside':['The golf hole for the door','The last play on the court board','A basketball and a play for each guest','A cartoon physics card for the table',"A space theme park pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
