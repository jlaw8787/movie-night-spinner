"""Beverly Hills Cop (1984). A Detroit cop goes to Beverly Hills to find out who killed his friend, and leaves the local police a long list of complaints.
Showpiece: a Beverly Hills police complaint form about Axel Foley. Door: you are now in Beverly Hills. Place: an open badge wallet. Game: spot the difference, Detroit and Beverly Hills. Invite: a parking ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Beverly Hills Cop (1984)";KEY='beverly-hills-cop-1984';PRE='bh'
STILLS={
 'axel':(28,),
 'pool':(21,),
 'stake':(29,),
 'jenny':(22,0,0,.4,1),
 'walk':(5,),
 'cell':(17,),
 'ware':(20,),
 'drive':(24,)
}
CREDIT="Beverly Hills Cop (1984), Paramount Pictures. Still via TMDB.";SHORT='Beverly Hills Cop (1984). Still via TMDB.'
INK=(26,28,36);NAVY=(24,40,86);TEAL=(22,140,150);PINK=(226,70,120);SUN=(250,196,60);LEATH=(110,66,40);DLEATH=(70,40,24);BADGE=(214,170,60);CREAM=(250,246,236);GRN=(214,232,214)
S=lambda i:f'bh-{i}'
CAST=[dict(n='Axel Foley',st='axel',crop=(0.495,0.1,0.73,0.62),g=1.0,r='Detective, Detroit',job='You are a Detroit cop a long way from home. Talk your way into the best seat at the table. Laugh out loud at anyone dressed better than you.'),
 dict(n='Billy Rosewood',st='pool',crop=(0.49,0.06,0.735,0.6),g=1.0,r='Detective, Beverly Hills',job='You are a Beverly Hills detective and secretly impressed by Axel. Show your badge to anyone who asks, and to anyone who does not.'),
 dict(n='Sergeant Taggart',st='stake',crop=(0.03,0.3,0.255,0.8),g=1.0,r='Sergeant, Beverly Hills',job='You go by the book and you are already tired of Axel. Sigh loudly whenever someone breaks a rule. Check your tailpipe before you leave.'),
 dict(n='Jenny Summers',st='jenny',crop=(0.2,0.15,0.93,0.8),g=1.0,r='Art gallery, Beverly Hills',job='You are an old friend of Axel\'s and you work in an art gallery. Describe the food like a work of art. Cover for Axel whenever he gets into trouble.'),
 dict(n='The Mumford Sweatshirt',st='walk',crop=(0.2,0.31,0.45,0.86),g=1.0,r='Phys. Ed. Dept.',job='You are Axel\'s grey Mumford Phys. Ed. Dept. sweatshirt. You go everywhere, even the fanciest hotel. Refuse to be dressed up for dinner.'),
 dict(n='The Leather Jackets',st='walk',crop=(0.57,0.18,0.83,0.76),g=1.0,r='Seen on the footpath',job='You are two matching red and black leather jackets. Walk slowly past the table without a word. Someone will laugh, and that is the point.')]
stock=lambda k:CREAM
NAME=dict(x=600,y=500,w=760,s=94,a='m')
GSTOCK=[CREAM,(240,244,246)]
DISH=dict(x=230,y=(2232,2306),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1028,w=640,s=96,f='felt',rot=-1,col=[26,28,36],a='m'),host=dict(x=370,y=1318,w=520,s=76),day=dict(x=370,y=1428,w=300,s=76),time=dict(x=790,y=1428,w=170,s=76))
def palm(p,x,y,h,col,s=1,lean=60):
    """a flat palm tree: curved trunk, eight fronds"""
    t=np.linspace(0,1,40);X=x+lean*t**2*s;Y=y-h*t
    p.draw(lambda d:d.line([(a,b) for a,b in zip(X,Y)],fill=255,width=int(h*.05)),col)
    tx,ty=X[-1],Y[-1];F=[]
    for a in np.linspace(-2.6,2.6,8):
        L=h*.42;P=[(tx+np.sin(a)*L*u,ty-np.cos(a)*L*u+ (L*.5*u*u if abs(a)>1 else L*.2*u*u)) for u in np.linspace(0,1,12)]
        F.append(P)
    p.draw(lambda d:[d.line(P,fill=255,width=int(h*.035)) for P in F],col)
def door(low):
    p=Page(2480,3508,(250,232,222) if not low else (250,250,250),611,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,520,TEAL,0)
    p.text(1240,250,'YOU ARE NOW IN','Righteous',150,p.on(CREAM,TONER),'ms',2100,sp=10)
    p.text(1240,430,'Beverly Hills','Righteous',200,p.on(SUN,TONER),'ms',2200)
    p.text(1240,720,'POPULATION: SMALL. PARKING: VALET ONLY','Oswald',84,NAVY,'ms',2100,wt=600)
    p.photo(S('walk'),(.0,.0,1,1),1800,1012,1240,1440,-1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Visitors from Detroit, please sign in at the desk.','Bananas stay out of the tailpipes.','Nobody goes through a window tonight.')):p.text(1240,2300+i*170,t,'Oswald',100,INK,'ms',2100,wt=400)
    if not p.low:p.block(0,3000,2480,3508,PINK,0)
    p.lines([(0,2990,2480,2990)],p.on(SUN,TONER),14)
    p.text(1240,3250,'BEVERLY HILLS COP','Righteous',170,p.on(CREAM,TONER),'ms',2200)
    p.text(1240,3400,'TONIGHT, WITH DINNER','Righteous',90,p.on(SUN,TONER),'ms',2200,sp=6)
    return p.out('door-black' if low else 'door')
CPL=['Took a hotel suite by saying he was a Rolling Stone reporter interviewing Michael Jackson.','Sent a lavish room service dinner out to two officers on surveillance.','Put bananas in the tailpipe of an unmarked police car. The car stalled.','Went out through a window at Mr Maitland\'s office. Says he was thrown.','Got into a private club by saying he was somebody else.','Took two officers on duty into a bar. Stopped a robbery there.','Was seen in a warehouse, at night, without a warrant.']
def show(low):
    p=Page(2480,3508,(40,52,82) if not low else (250,250,250),613,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def form(q):
        if not q.low:q.block(0,0,2140,250,NAVY,0)
        q.text(80,120,'BEVERLY HILLS POLICE DEPARTMENT','Oswald',76,q.on(CREAM,TONER),'ls',1900,wt=700)
        q.text(80,200,'CITIZEN AND OFFICER COMPLAINT. FORM 12-B. PLEASE PRINT','Oswald',42,q.on((190,210,240),TONER),'ls',1900,wt=400)
        R=[('SUBJECT','FOLEY, AXEL'),('DEPARTMENT','DETROIT POLICE. NOT OURS'),('STAYING AT','BEVERLY PALMS HOTEL, A SUITE'),('REPORTED BY','SGT J. TAGGART')]
        for i,(a,b) in enumerate(R):
            y=370+i*100;q.text(80,y,a,'Oswald',38,INK,'ls',300,wt=500);q.lines([(400,y+12,1380,y+12)],INK,3);q.text(420,y,b,'SpecialElite',48,INK,'ls',940)
        q.text(80,830,'NATURE OF COMPLAINT. TICK ALL THAT APPLY','Oswald',44,NAVY,'ls',1300,wt=700)
        y=920
        for i,t in enumerate(CPL):
            q.box(80,y-46,132,y+6,INK,4,4);q.hand(84,y+4,'x',size=90,col=BIRO,seed=i,w=60)
            y=q.para(170,y-44,t,'SpecialElite',46,1220,INK,1.25)+56
        q.lines([(80,y,2060,y)],INK,4)
        q.text(80,y+80,'STATEMENT','Oswald',44,NAVY,'ls',600,wt=700)
        for j,t in enumerate(('He sent us dinner. It was very good.','Then he put bananas in our tailpipe.','Request he goes back to Detroit.')):q.lines([(80,y+200+j*110,2060,y+200+j*110)],(160,170,190),2);q.hand(90,y+186+j*110,t,size=86,col=BIRO,seed=20+j,w=1900)
        y2=y+600;q.text(80,y2,'SUPERVISOR','Oswald',44,NAVY,'ls',600,wt=700);q.hand(420,y2+6,'See me. Both of you.',size=84,col=RED,seed=31,w=800);q.hand(420,y2+110,'Lt. Bogomil',size=84,col=RED,seed=33,w=800)
        q.text(80,y2+240,'WITNESS','Oswald',44,NAVY,'ls',600,wt=700);q.hand(420,y2+246,'Det. Rosewood.',size=80,col=PENCIL,seed=32,w=800);q.hand(420,y2+350,'I think he is great, actually.',size=80,col=PENCIL,seed=34,w=900)
        q.stamp('RECEIVED',1700,y+70,-7,80,RED)
    p.slip(1240,1800,2140,3200,-1,GRN,form,21)
    p.photo(S('cell'),(.08,.0,.92,1),720,405,1920,640,4,1.0,border=16,tapes=((0,-1,88),))
    p.stamp('IN CUSTODY, AGAIN',1920,960,4,64,RED)
    p.photo(S('stake'),(.0,.0,1,1),760,428,1840,2990,-3,1.0,border=16,tapes=((-.8,-1,-30),(.8,-1,30)))
    p.hand(1840,3290,'exhibit B: the car, before the bananas',size=58,col=BIRO,seed=40,a='m',rot=-2,w=820)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(40,36,CW-40,404,LEATH,28)
    p.box(40,36,CW-40,404,p.on(DLEATH,TONER),5,28)
    p.lines([(x,54,x+16,54) for x in range(70,CW-70,30)]+[(x,386,x+16,386) for x in range(70,CW-70,30)],p.on((200,160,110),TONER),3)
    p.lines([(CW//2,46,CW//2,394)],p.on(DLEATH,TONER),5)
    cx,cy=315,220;P=[(cx,cy-150),(cx+115,cy-110),(cx+135,cy-20),(cx+95,cy+95),(cx,cy+150),(cx-95,cy+95),(cx-135,cy-20),(cx-115,cy-110)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),BADGE,1.)
    p.draw(lambda d:d.line(P+P[:1],fill=255,width=7),p.on((150,110,30),TONER))
    p.draw(lambda d:star(d,cx,cy-10,62,5,.45),p.on((170,128,36),TONER))
    p.text(cx,cy-82,'DINNER','Oswald',34,p.on(INK,TONER),'ms',200,wt=700);p.text(cx,cy+92,'DETAIL No. '+str(k+1),'Oswald',30,p.on(INK,TONER),'ms',220,wt=600)
    if not p.low:p.block(650,72,1105,370,CREAM,10)
    p.box(650,72,1105,370,INK,3,10)
    if not p.low:p.block(650,72,1105,122,NAVY,10)
    p.text(878,110,'IDENTIFICATION','Oswald',30,p.on(CREAM,TONER),'ms',420,wt=600)
    p.cut(S(c['st']),c['crop'],160,200,764,246,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(684,146,844,346,INK,3)
    L=wrap(c['n'].upper(),'Oswald',30,220,700)
    for i,t in enumerate(L[:3]):p.text(866,180+i*40,t,'Oswald',30,INK,'ls',225,wt=700)
    for i,t in enumerate(wrap(c['r'],'BarlowCondensed-Medium',30,225)[:3]):p.text(866,300+i*34,t,'BarlowCondensed-Medium',30,INK,'ls',225)
    p.text(60,505,'PROPERTY OF','Oswald',28,(120,90,60),'ls',200,wt=500)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,24,PINK);p.block(0,24,CW,48,TEAL)
    p.text(60,140,'Your assignment','Righteous',64,NAVY,'ls',640);p.text(CW-60,140,c['n'],'Oswald',40,PINK,'rs',440,wt=600)
    p.lines([(60,170,CW-60,170)],INK,4)
    job(p,c,60,235,1060,46,'BarlowCondensed-Medium');p.text(60,510,'Keep it under your badge. Taggart is watching.','BarlowCondensed-Medium',32,TEAL,'ls',1060)
def scene(p,x0,y0,bh):
    """the same street twice: bh=False is Detroit, True is Beverly Hills. Eight things change"""
    W,H=1440,620;X=lambda v:x0+v;Y=lambda v:y0+v
    p.box(X(0),Y(0),X(W),Y(H),INK,5,6)
    if not p.low:p.block(X(4),Y(4),X(W-4),Y(470),(214,232,240) if bh else (206,212,220),2);p.block(X(4),Y(540),X(W-4),Y(H-4),(150,150,156),2)
    p.lines([(X(4),Y(470),X(W-4),Y(470)),(X(4),Y(540),X(W-4),Y(540))],INK,5)
    if bh:p.draw(lambda d:d.ellipse((X(140),Y(60),X(250),Y(170)),fill=255),SUN,1.);p.lines([(X(195)+np.cos(a)*70,Y(115)+np.sin(a)*70,X(195)+np.cos(a)*100,Y(115)+np.sin(a)*100) for a in np.linspace(0,2*np.pi,13)[:-1]],p.on((220,150,30),TONER),5)
    else:p.draw(lambda d:[d.ellipse((X(120),Y(80),X(230),Y(160)),fill=255),d.ellipse((X(180),Y(60),X(300),Y(160)),fill=255),d.ellipse((X(250),Y(90),X(330),Y(160)),fill=255)],p.on((150,154,164),(120,120,120)),.9)
    if not p.low:p.block(X(600),Y(130),X(1380),Y(470),(226,206,180),0)
    p.box(X(600),Y(130),X(1380),Y(470),INK,4)
    for r in range(2):
        for c in range(4):
            if c in(2,) and r==1:continue
            wx=X(640+c*190);wy=Y(160+r*130)
            if not p.low:p.block(wx,wy,wx+110,wy+90,(120,150,180),0)
            p.box(wx,wy,wx+110,wy+90,INK,4)
            if bh and r==0 and c==1:p.lines([(wx+10,wy+12,wx+60,wy+50),(wx+60,wy+50,wx+40,wy+86),(wx+60,wy+50,wx+104,wy+40),(wx+60,wy+50,wx+90,wy+88)],INK,4)
    if not p.low:p.block(X(1000),Y(360),X(1140),Y(470),(90,60,40),0)
    p.box(X(1000),Y(360),X(1140),Y(470),INK,4)
    if not p.low:p.block(X(960),Y(300),X(1180),Y(350),PINK if bh else (60,90,70),0)
    p.box(X(960),Y(300),X(1180),Y(350),INK,4)
    if bh:p.lines([(X(x),Y(302),X(x),Y(348)) for x in range(990,1180,30)],p.on(CREAM,TONER),10)
    if bh:palm(p,X(360),Y(470),330,p.on((40,110,60),TONER),1,40)
    else:
        p.lines([(X(360),Y(470),X(360),Y(230)),(X(360),Y(320),X(300),Y(250)),(X(360),Y(290),X(420),Y(220)),(X(300),Y(250),X(270),Y(230)),(X(420),Y(220),X(450),Y(200)),(X(360),Y(260),X(350),Y(190))],p.on((90,70,50),TONER),12)
    p.lines([(X(500),Y(470),X(500),Y(230))],INK,8)
    if not p.low:p.block(X(430),Y(190),X(570),Y(260),CREAM,4)
    p.box(X(430),Y(190),X(570),Y(260),INK,4,4)
    p.text(X(500),Y(218),'VALET' if bh else 'NO','Oswald',26,INK,'ms',130,wt=700);p.text(X(500),Y(250),'ONLY' if bh else 'PARKING','Oswald',26,INK,'ms',130,wt=700)
    if not bh:
        p.draw(lambda d:[d.rectangle((X(745),Y(430),X(775),Y(470)),fill=255),d.ellipse((X(740),Y(415),X(780),Y(445)),fill=255)],p.on(RED,TONER),1.)
    if bh:
        if not p.low:p.block(X(1270),Y(420),X(1340),Y(470),(180,90,60),4)
        p.box(X(1270),Y(420),X(1340),Y(470),INK,3,4);p.draw(lambda d:[d.ellipse((X(1265+i*25),Y(370),X(1300+i*25),Y(425)),fill=255) for i in range(3)],p.on((40,120,60),TONER),1.)
    else:
        p.box(X(1270),Y(400),X(1340),Y(470),INK,4,4);p.lines([(X(1265),Y(400),X(1300),Y(380)),(X(1300),Y(380),X(1345),Y(395)),(X(1290),Y(390),X(1320),Y(370))],INK,4)
    if p.low:
        for a in((120,420,760,560,24),(230,360,620,440,20)):im=Image.new('L',(p.W,p.H),0);ImageDraw.Draw(im).rounded_rectangle((X(a[0]),Y(a[1]),X(a[2]),Y(a[3])),a[4],fill=255);b=im.getbbox();p.paint(np.asarray(im.crop(b),np.float32)/255,(250,250,250),1.,b[0],b[1],False)
    if not p.low:p.block(X(120),Y(420),X(760),Y(560),(70,100,160),24);p.block(X(230),Y(360),X(620),Y(440),(70,100,160),20)
    p.box(X(120),Y(420),X(760),Y(560),INK,5,24);p.box(X(230),Y(360),X(620),Y(440),INK,5,20)
    if not p.low:p.block(X(260),Y(375),X(420),Y(430),(200,220,236),8);p.block(X(440),Y(375),X(590),Y(430),(200,220,236),8)
    p.box(X(260),Y(375),X(420),Y(430),INK,3,8);p.box(X(440),Y(375),X(590),Y(430),INK,3,8)
    for wx in(250,640):p.draw(lambda d,wx=wx:d.ellipse((X(wx-55),Y(500),X(wx+55),Y(610)),fill=255),p.on((30,30,34),TONER),1.);p.draw(lambda d,wx=wx:d.ellipse((X(wx-22),Y(533),X(wx+22),Y(577)),fill=255),(190,190,196),1.)
    p.lines([(X(90),Y(535),X(125),Y(535))],INK,10)
    if bh:p.draw(lambda d:d.arc((X(40),Y(490),X(110),Y(560)),200,340,fill=255,width=18),p.on(SUN,TONER),1.)
    p.text(X(0),Y(-16),'BEVERLY HILLS' if bh else 'DETROIT','Righteous',44,p.on(PINK if bh else NAVY,TONER),'ls',600)
ANS='Sun, not cloud. Palm, not bare tree. Valet only sign. No fire hydrant. Pot plant, not a rubbish bin. Broken window. Striped awning. Banana in the tailpipe.'
def card(p,n):
    c1=(PINK,TEAL)[n]
    p.text(90,190,'Detroit','Righteous',120,NAVY,'ls',700);p.text(90+width('Detroit ','Righteous',120),190,'or Beverly Hills?','Righteous',120,c1,'ls',1480-width('Detroit ','Righteous',120))
    p.text(92,260,'SPOT THE DIFFERENCE. FOR TWO, RACE THE PERSON NEXT TO YOU','Oswald',40,INK,'ls',1480,wt=600)
    p.para(92,320,'Same street, same car. Axel has been to one of them. Find the eight differences and circle them on the bottom picture. First to find all eight wins. Answers upside down at the bottom.','BarlowCondensed-Medium',46,1480,INK,1.28)
    scene(p,110,520,False);scene(p,110,1190,True)
    p.text(110,1910,'FOUND','Oswald',40,c1,'ls',200,wt=700)
    for i in range(8):p.box(280+i*100,1868,350+i*100,1924,INK,4,6)
    p.text(1550,1910,'First to eight picks the film.','BarlowCondensed-Medium',42,INK,'rs',640)
    for i,t in enumerate(wrap('Answers: '+ANS,'BarlowCondensed-Medium',30,1460)):p.text(GW-100,2070-i*42,t,'BarlowCondensed-Medium',30,(110,110,110),'la',rot=180)
    if not p.low:p.block(90,2130,1570,2350,(248,238,200),8)
    p.box(90,2130,1570,2350,INK,4,8)
    p.lines([(90+x,2130,90+x+40,2130) for x in range(0,1480,80)],p.on(SUN,TONER),10)
    p.text(1530,2190,'BANANAS FOR THE FOOD, OUT OF FIVE','Righteous',30,c1,'rs',700)
    for i in(0,1):
        for q in range(5):
            x=950+q*120;y=DISH['y'][i]-14
            p.draw(lambda d,x=x,y=y:d.arc((x-50,y-50,x+50,y+30),25,155,fill=255,width=22),p.on(SUN,TONER),1.)
            p.draw(lambda d,x=x,y=y:d.arc((x-50,y-50,x+50,y+30),25,155,fill=255,width=4),p.on((120,90,20),TONER),1.)
IST=['walk','pool','stake','ware','cell','drive'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['bring your own bananas','badge optional','valet parking only','the gallery closes at six','bail not included','leave the car running']
def invite(k):
    p=Page(IW,IH,(36,52,78),640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    def tk(q):
        q.lines([(x,0,x+10,0) for x in range(0,900,22)],(150,150,150),6)
        if not q.low:q.block(0,20,900,170,PINK,0)
        q.text(450,95,'NOTICE OF','Oswald',44,q.on(CREAM,TONER),'ms',800,wt=500);q.text(450,155,'PARKING VIOLATION','Oswald',62,q.on(CREAM,TONER),'ms',840,wt=700)
        q.text(40,230,'CITY OF BEVERLY HILLS. KEEP THIS NOTICE','Oswald',30,INK,'ls',820,wt=500)
        q.photo(S(IST[k]),ICR[k],620,350,450,450,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
        q.text(40,700,'REGISTERED OWNER','Oswald',30,INK,'ls',400,wt=600);q.lines([(40,800,860,800)],INK,3)
        q.text(40,860,'VIOLATION','Oswald',30,INK,'ls',300,wt=600);q.text(250,860,'Dinner and a film, as '+CAST[k]['n'],'SpecialElite',32,INK,'ls',610)
        q.text(40,915,'VEHICLE','Oswald',30,INK,'ls',300,wt=600);q.text(250,915,'Blue Chevy Nova, from Detroit','SpecialElite',32,INK,'ls',610)
        q.hand(250,1000,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,600)
        for y,s in((1070,'OFFICER'),(1180,'DATE')):q.text(40,y,s,'Oswald',30,INK,'ls',180,wt=600);q.lines([(260,y+16,860,y+16)],INK,3)
        for i in range(60):
            x=60+i*13;w=(3,6,2,4,8,3)[i%6];q.lines([(x,1300,x,1390)],INK,w)
        q.text(450,1440,'FINE: ONE SLICE OF BANANA BREAD','Oswald',34,PINK,'ms',820,wt=700)
    p.slip(540,980,900,1480,-.6,(250,248,236),tk,660+k)
    return p
TABLE=(30,44,70);ORDER='banana in|colada|chili|room service|caesar|split|trout'
META={'host':'the detective from Detroit','door':('Door sign: you are now in Beverly Hills','You are now in Beverly Hills: valet parking only, visitors from Detroit sign in at the desk, bananas stay out of the tailpipes. Beverly Hills Cop tonight.'),'show':('The complaint form about Axel Foley','A Beverly Hills police complaint form about Axel Foley, ticked all the way down: the Rolling Stone story, the room service, the bananas in the tailpipe, the window, the warehouse'),'place':('Badge wallet place cards with a secret job','Six open badge wallets with a dinner detail badge, a photo ID card and a secret assignment on the back'),'game':('Detroit or Beverly Hills?','Spot the difference: the same street and the same car in Detroit and in Beverly Hills, eight things changed, then bananas for the food'),'whole':'The Beverly Hills Cop kit laid out flat: the you are now in Beverly Hills door sign, the complaint form about Axel Foley, badge wallet place cards, a spot the difference card and a parking ticket invite','inside':['A you are now in Beverly Hills sign for the door','The complaint form about Axel Foley','A badge wallet and a secret assignment for each guest','A spot the difference card for every two guests','A parking ticket invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
