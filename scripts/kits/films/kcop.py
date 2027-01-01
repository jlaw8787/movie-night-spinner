"""Kindergarten Cop (1990). A tough city detective goes undercover as a kindergarten teacher, and the class runs rings around him.
Showpiece: the class's crayon drawings of what their dads do, marked by the teacher. Door: cut paper letters over the classroom in full chaos. Place: a tin lunch box. Game: teacher says. Invite: a wooden hall pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Kindergarten Cop (1990)";KEY='kindergarten-cop-1990';PRE='kc'
STILLS={'kimble':(7,),'joyce':(9,),'crisp':(11,),'detective':(5,),'class':(8,),'song':(1,),'room':(16,)
}
CREDIT="Kindergarten Cop (1990), Universal Pictures. Still via TMDB.";SHORT='Kindergarten Cop (1990). Still via TMDB.'
INK=(28,26,24);RED=(210,50,46);BLUE=(40,96,180);YEL=(250,206,60);GREEN=(40,110,70);CREAM=(250,246,234);BOARD=(34,64,48)
S=lambda i:f'kc-{i}'
ORNG=(236,128,40);PURP=(120,80,160);LIME=(120,176,70);SUGAR=(252,249,240);WOOD=(206,158,98);BROWN=(122,76,44)
TIN=(RED,BLUE,GREEN,ORNG,PURP,(40,140,150))
stock=lambda k:((238,226,196),(246,214,180),(244,226,170),(206,226,232),(226,232,190),(246,216,210))[k]
NAME=dict(x=610,y=328,w=450,s=116)
FIELDS=dict(guest=dict(x=540,y=1342,w=780,s=112,f='felt',rot=-1,col=[28,26,24],a='m'),host=dict(x=420,y=1490,w=520,s=98,col=[26,48,142]),day=dict(x=420,y=1606,w=320,s=98,col=[26,48,142]),time=dict(x=780,y=1606,w=170,s=98,col=[26,48,142]))
CAST=[dict(n='Mr Kimble',st='kimble',f=(.57,.43,.84),job='You are strict but you care. Make up one class rule for dinner, then reward everyone for keeping it.'),
 dict(n='Joyce',st='joyce',f=(.6,.39,.76),job='You are kind and patient. Help anyone at the table who is struggling with their food or their chair.'),
 dict(n='Cullen Crisp',st='crisp',f=(.4,.43,.82),job='You are always up to something. Try to sneak an extra dessert without anybody noticing.'),
 dict(n='The Detective',st='detective',f=(.53,.43,.86),job='You notice everything. At dessert, tell the table one thing you spotted that nobody else did.'),
 dict(n='The Class',st='class',f=(.5,.5,1.),job='You ask questions nobody wants to answer. Ask three of them tonight, loudly.'),
 dict(n='The Singalong',st='song',f=(.5,.36,.72),job='You believe every gap needs a song. Hum one until somebody joins in.')]
GSTOCK=[CREAM,(246,242,228)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def star(p,x,y,s=1.,fill=None):
    """a gold star, for scores"""
    import math
    P=[]
    for i in range(10):
        r=(24 if i%2==0 else 10)*s;a=math.radians(-90+i*36);P.append((x+r*math.cos(a),y+r*math.sin(a)))
    if fill and not p.low:p.draw(lambda d:d.polygon(P,fill=255),fill,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=3),INK,1.)
CMD=['Touch your nose','Pat your head','Wave at the host','Stand up','Sit down','Clap twice','Hands on your shoulders','Point at the ceiling','Hop on one foot','Touch your toes','Make a silly face','Say your name backwards']
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,240,'Teacher says','Bevan',140,c1,'ls',1480)
    p.text(90,360,'ONE TEACHER. EVERYONE ELSE IS THE CLASS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The teacher calls out actions, fast. Only do it if the teacher starts with: teacher says. If the teacher just says clap twice and you clap, you are out. Last one standing scores a point and becomes the next teacher.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,780,'ACTIONS TO CALL','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CMD):
        x=110+(i%2)*740;y=860+(i//2)*85
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'GOLD STARS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):star(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points packs away the toys: clearing the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
def cray(p,P,col,w=13,seed=1,close=False):
    """a wax crayon line: wobbly, with the paper showing through"""
    P=[tuple(q) for q in P]+([tuple(P[0])] if close else []);P=np.array(P,np.float32);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(4,int(s[-1]/14));t=np.linspace(0,s[-1],n);r=np.random.default_rng(seed);m=max(3,n//6)
    j=np.stack([np.interp(t,s,P[:,i])+np.interp(t,np.linspace(0,s[-1],m),r.normal(0,4,m)) for i in(0,1)],1);a=j.min(0)-w*2;b=j.max(0)+w*2;W,H=int(b[0]-a[0])+2,int(b[1]-a[1])+2;im=Image.new('L',(W,H),0);ImageDraw.Draw(im).line([tuple(q-a) for q in j],fill=255,width=w,joint='curve')
    k=np.clip(.86+.42*noise(H,W,2.6,seed+3),.12,1);p.paint(blur(np.asarray(im,np.float32)/255,1.)*k,p.c(col),.94,a[0],a[1],False)
def scrib(p,x0,y0,x1,y1,col,seed=1,gap=26,w=12):
    """filled in by somebody who does not stay inside the lines"""
    r=np.random.default_rng(seed);P=[];y=y0
    while y<y1:P+=[(x0+r.uniform(-14,14),y),(x1+r.uniform(-14,14),y+gap/2)];y+=gap
    cray(p,P,col,w,seed)
def words(p,x,y,t,z,col,seed,w=None,a='m'):p.hand(x,y,t,'Schoolbell',z,col if not p.low else TONER,0,seed,w,a,bold=5)
def man(p,x,y,s,col,seed,smile=1):
    O=lambda L:[(x+a*s,y+b*s) for a,b in L]
    cray(p,ring(x,y,62*s,66*s),INK,11,seed,True);cray(p,O([(0,66),(0,230)]),col,15,seed+1);cray(p,O([(-96,90),(0,130),(96,80)]),col,15,seed+2);cray(p,O([(0,230),(-62,340),(-92,340)]),col,15,seed+3);cray(p,O([(0,230),(62,340),(92,340)]),col,15,seed+4)
    cray(p,O([(-26,-14),(-25,-8)]),INK,15,seed+5);cray(p,O([(26,-14),(25,-8)]),INK,15,seed+6);cray(p,O([(-28,24),(0,24+18*smile),(28,24)]),RED,10,seed+7)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (244,206,90),3101,low,tex='Paper006',amt=1.);p.CREDIT=CREDIT;r=np.random.default_rng(5);C=(RED,BLUE,GREEN,ORNG,PURP)
    def tiles(t,y,s,x0,x1,o):
        n=len(t);g=(x1-x0)/n
        for i,ch in enumerate(t):
            if ch==' ':continue
            x=x0+g*(i+.5);a=float(r.uniform(-6,6));c=C[(i+o)%5]
            def fn(q,ch=ch,c=c):
                q.text(q.W//2,int(q.H*.79),ch,'BowlbyOne',int(q.H*.78),q.on(SUGAR),'ms',q.W-26)
            p.slip(x,y+r.uniform(-10,10),int(g*.93),s,a,c,fn,i+o+3)
    tiles('KINDERGARTEN',300,300,110,2370,0);tiles('WALK IN',650,300,600,1880,3)
    p.text(1240,930,'Do not run in. Yes, grown ups too.','BowlbyOne',112,INK,'ms',2100)
    p.photo(S('room'),(.0,0,1,1),2080,1170,1240,1690,-.8,1.06,border=34,tapes=((-.92,-.97,-34),(.92,-.97,34)))
    p.hand(1240,2450,'day one. going well','GochiHand',130,INK,-1,4,1400,'m')
    p.slip(1240,2830,2100,580,1,SUGAR,lambda q:([q.lines([(60,y,q.W-60,y)],(90,140,210),4) for y in(130,290,450)],[q.lines([(x,210+k*160,x+30,210+k*160) for x in range(60,q.W-60,58)],(226,130,126),3) for k in(0,1)],q.hand(q.W//2,272,'There is a bathroom. Ask nicely.','Schoolbell',150,BLUE,0,6,1900,'m',bold=5),q.hand(q.W//2,434,'Nap time is after dessert.','Schoolbell',150,RED,0,7,1900,'m',bold=5)),9)
    p.text(1240,3300,'Kindergarten Cop tonight, with dinner','BowlbyOne',120,INK,'ms',2200);p.text(1240,3420,'PLEASE HANG UP YOUR COAT AND YOUR BADGE','BowlbyOne',66,p.on(RED),'ms',2000)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else SUGAR,3103,low,tex='Paper001',amt=1.2);p.CREDIT=CREDIT
    words(p,1240,230,'"Who is my daddy',210,RED,1,2100);words(p,1240,450,'and what does he do?"',210,BLUE,2,2100)
    X=(110,1270);Y=(560,1420,2280);W,H=1100,800
    for i in range(6):x,y=X[i%2],Y[i//2];cray(p,[(x,y),(x+W,y+6),(x+W-4,y+H),(x+4,y+H-6)],(RED,GREEN,ORNG,BLUE,PURP,LIME)[i],15,i+40,True)
    T=(('He fixes trucks.',BLUE),('He is a chef. He burns things.',ORNG),('He sits down.',GREEN),('He has a headache.',RED),('This is not a dog.',BROWN),('He is a cop. Shhhh.',PURP))
    for i,(t,c) in enumerate(T):words(p,X[i%2]+W//2,Y[i//2]+740,t,104,c,i+10,1000)
    # 1 the truck
    x,y=110,560;scrib(p,x+190,y+250,x+560,y+420,RED,3,30);cray(p,[(x+170,y+230),(x+580,y+230),(x+590,y+440),(x+160,y+440)],RED,15,5,True);cray(p,[(x+590,y+300),(x+720,y+310),(x+760,y+380),(x+770,y+440),(x+590,y+440)],BLUE,15,6,True)
    for a in(270,660):cray(p,ring(x+a,y+480,66),INK,16,a,True);cray(p,ring(x+a,y+480,20),INK,12,a+1,True)
    man(p,x+930,y+210,1.,BLUE,20);cray(p,[(x+20,y+560),(x+1080,y+566)],GREEN,18,8);cray(p,ring(x+120,y+110,54),YEL,18,9,True);[cray(p,[(x+120+74*np.cos(a),y+110+74*np.sin(a)),(x+120+112*np.cos(a),y+110+112*np.sin(a))],YEL,13,int(a*9)+2) for a in np.linspace(0,6.28,9)[:8]]
    # 2 the chef
    x,y=1270,560;man(p,x+300,y+260,1.,ORNG,30);cray(p,[(x+232,y+190),(x+226,y+120),(x+250,y+70),(x+300,y+54),(x+350,y+70),(x+374,y+120),(x+368,y+190)],INK,12,31,True)
    cray(p,[(x+560,y+560),(x+560,y+380),(x+980,y+380),(x+980,y+560)],INK,15,32);cray(p,[(x+640,y+370),(x+660,y+320),(x+860,y+320),(x+880,y+370)],BLUE,15,33,True);cray(p,[(x+390,y+336),(x+640,y+340)],BLUE,15,35)
    for q in(690,760,830):cray(p,[(x+q-26,y+310),(x+q-34,y+220),(x+q,y+130),(x+q+30,y+220),(x+q+24,y+310)],RED,14,q);cray(p,[(x+q-10,y+300),(x+q,y+220),(x+q+10,y+300)],YEL,14,q+1)
    # 3 the couch
    x,y=110,1420;cray(p,[(x+110,y+560),(x+110,y+300),(x+190,y+290),(x+190,y+220),(x+570,y+220),(x+570,y+290),(x+650,y+300),(x+650,y+560)],GREEN,17,50,True);scrib(p,x+210,y+250,x+550,y+290,GREEN,51,30)
    man(p,x+380,y+200,.8,PURP,52,0);cray(p,[(x+790,y+250),(x+1010,y+250),(x+1010,y+430),(x+790,y+430)],INK,15,53,True);cray(p,[(x+850,y+430),(x+830,y+540)],INK,13,54);cray(p,[(x+950,y+430),(x+970,y+540)],INK,13,55);cray(p,[(x+850,y+230),(x+800,y+150)],INK,10,56);cray(p,[(x+930,y+230),(x+980,y+150)],INK,10,57);scrib(p,x+815,y+280,x+985,y+400,BLUE,58,30)
    # 4 the headache
    x,y=1270,1420;man(p,x+320,y+250,1.05,RED,60,-1);[cray(p,[(x+320+110*np.cos(a),y+250+110*np.sin(a)),(x+320+150*np.cos(a+.1),y+250+150*np.sin(a+.1)),(x+320+150*np.cos(a-.08),y+250+150*np.sin(a-.08)),(x+320+200*np.cos(a),y+250+200*np.sin(a))],ORNG,13,int(a*10)+70) for a in np.linspace(3.5,5.95,6)]
    p.hand(x+800,y+330,'"It\'s not','GochiHand',150,RED if not low else TONER,-4,71,480,'m',bold=4);p.hand(x+800,y+480,'a tumor!"','GochiHand',150,RED if not low else TONER,-4,72,480,'m',bold=4);p.hand(x+800,y+590,'Mr K','GochiHand',90,RED if not low else TONER,-4,73,None,'m')
    # 5 the ferret
    x,y=110,2280;B=[(x+150,y+420),(x+190,y+300),(x+330,y+250),(x+600,y+260),(x+740,y+220),(x+800,y+160),(x+880,y+150),(x+960,y+200),(x+990,y+240),(x+900,y+270),(x+830,y+310),(x+780,y+400),(x+640,y+440),(x+320,y+440)];scrib(p,x+260,y+290,x+740,y+420,(190,140,90),80,32);cray(p,B,BROWN,16,81,True)
    for q in(260,340,640,720):cray(p,[(x+q,y+440),(x+q-6,y+510)],BROWN,16,q)
    cray(p,[(x+150,y+420),(x+70,y+380),(x+50,y+280)],BROWN,18,82);cray(p,ring(x+888,y+205,9),INK,13,83,True);cray(p,ring(x+985,y+238,9),INK,15,84,True);cray(p,ring(x+836,y+142,24),BROWN,13,85,True);cray(p,[(x+40,y+530),(x+1060,y+524)],LIME,18,86)
    words(p,x+500,y+130,'FERRET',100,INK,87,420)
    # 6 the secret
    x,y=1270,2280;man(p,x+330,y+240,1.15,BLUE,90);cray(p,[(x+242,y+232),(x+318,y+232),(x+318,y+262),(x+242,y+262)],INK,22,91,True);cray(p,[(x+342,y+232),(x+418,y+232),(x+418,y+262),(x+342,y+262)],INK,22,92,True);star(p,x+352,y+430,1.6,fill=YEL)
    cray(p,[(x+650,y+240),(x+1000,y+230),(x+1010,y+520),(x+640,y+520)],BOARD,16,93,True);words(p,x+826,y+360,'A B C',110,BOARD,94,300);words(p,x+826,y+470,'OR ELSE',100,RED,95,300)
    for i,(x,y) in enumerate(((1090,640),(2250,1380+120),(1090,2360))):star(p,x,y,2.6,fill=YEL)
    p.hand(1240,3240,'Gold stars all round. Sit down. Eat your lunch.','GochiHand',140,RED if not low else TONER,-.6,120,2100,'m',bold=3);p.hand(2300,3410,'Mr Kimble, Room 4','GochiHand',120,RED if not low else TONER,-.6,121,1100,'r',bold=3);p.text(130,3410,'PLEASE PUT THE CRAYONS BACK','BowlbyOne',60,INK,'ls',900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    T=TIN[k];dk=tuple(int(v*.66) for v in T);lt=tuple(min(255,int(v*.6+110)) for v in T)
    if not p.low:p.draw(lambda d:d.rounded_rectangle((42,92,CW-22,F-10),40,fill=255),(60,44,30),.45,10)
    p.draw(lambda d:d.arc((430,8,750,190),180,360,fill=255,width=24),p.on(dk));p.block(400,74,460,104,(180,180,176),6,1.,5);p.block(720,74,780,104,(180,180,176),6,1.,5)
    wipe(p,32,88,CW-34,F-18);p.block(32,88,CW-34,F-18,T,40,1.,8);p.box(50,106,CW-52,F-36,p.on(lt),5,28)
    if not p.low:p.draw(lambda d:d.line((70,116,CW-90,116),fill=255,width=10),WHITE,.35,5)
    p.block(84,128,516,F-56,SUGAR,20,1.,5);p.cut(S(c['st']),face(c['f'],400/326),400,326,300,308,lambda d,w,h:d.rounded_rectangle((0,0,w,h),16,fill=255),0,c.get('g',1.06))
    p.text(840,194,'PACKED LUNCH','BowlbyOne',62,p.on(SUGAR),'ms',520)
    p.block(576,222,1094,368,(250,240,206),4,1.);p.box(576,222,1094,368,p.on((200,180,130)),4,4);p.text(840,438,c['n'],'BowlbyOne',62,p.on(YEL),'ms',520);star(p,592,182,.9,fill=YEL) if 0 else None
    p.text(840,478,'NO TRADING UNTIL RECESS','BowlbyOne',32,p.on(SUGAR),'ms',500);p.text(300,F-60,SHORT,'CourierPrime-Regular',12,INK,'ms')
def back(p,k,c):
    p.block(0,0,CW,F,SUGAR,0,1.,0);p.block(0,0,CW,126,TIN[k],0,1.,5);p.text(60,92,'Note from the teacher','BowlbyOne',72,p.on(SUGAR),'ls',680);p.text(CW-60,90,c['n'],'BarlowCondensed-Bold',48,p.on(SUGAR),'rs',380);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'This is our secret. No telling.','BowlbyOne',44,p.on(RED),'ls',1060)
def invite(k):
    p=Page(IW,IH,WOOD,3140+k,tex='Paper006',amt=.8);p.CREDIT=SHORT;c=CAST[k]
    yy,xx=np.mgrid[0:IH,0:IW].astype(np.float32);w=xx+26*noise(IH,IW,260,k+3)+34*np.sin(yy/420+k);g=.05*np.sin(w/9)+.035*np.sin(w/3.7+1)+.03*noise(IH,IW,3,k+5);p.C*=(1+g)[...,None]
    p.draw(lambda d:d.ellipse((470,40,610,180),fill=255),(70,44,26),1.,3);p.draw(lambda d:d.arc((470,40,610,180),20,200,fill=255,width=8),(236,196,140),.9,2)
    p.draw(lambda d:d.line([(540,110),(520,60),(530,0)],fill=255,width=16,joint='curve'),RED,1.);p.draw(lambda d:d.line([(540,110),(566,60),(560,0)],fill=255,width=16,joint='curve'),RED,1.)
    for i,ch in enumerate('HALL PASS'):
        if ch!=' ':p.text(118+i*106,400,ch,'BowlbyOne',200,(RED,BLUE,GREEN,ORNG,RED,PURP,BLUE,GREEN,RED)[i],'ms')
    p.photo(S(c['st']),face(c.get('fi',c['f']),860/660),860,660,540,790,(1,-1,.8,-.8,1,-1)[k],c.get('g',1.06),border=22)
    p.block(90,1176,990,1664,SUGAR,20,1.);p.text(130,1222,'MAY LEAVE HOME','BowlbyOne',34,BLUE,'ls');p.lines([(130,1362,950,1362)],BLUE,4)
    for y,s in((1484,'TEACHER'),(1600,'BE BACK BY')):p.text(130,y,s,'BowlbyOne',44,BLUE,'ls',270);p.lines([(410,y+24,950,y+24)],BLUE,3)
    p.text(540,1772,'Kindergarten Cop, with dinner','BowlbyOne',72,(90,50,24),'ms',920);p.text(540,1850,'Walk. Do not run. Bring a snack.','BowlbyOne',50,RED,'ms',900);return p
TABLE=(60,40,30);ORDER="crackers and cheese|fruit cups|salmon dip|fish sticks|sirloin|cupcakes|milkshake"
META={'host':'the teacher in charge of Room 4','door':('Door sign: kindergarten, walk in','Cut paper letters over the classroom in full chaos from the film. Day one, going well'),'show':("The class's crayon drawings",'Six crayon drawings of what everybody\'s dad does, one ferret included, marked by a teacher with a headache'),'place':('Lunch box place cards','Six painted tin lunch boxes with the photo on the lid, and a note from the teacher on the back'),'game':('Teacher says','The teacher calls actions fast and you only do them after teacher says, then gold stars for the food'),'whole':"The Kindergarten Cop kit laid out flat: a cut paper door sign, the class's crayon drawings, lunch box place cards, a teacher says game card and a hall pass invite",'inside':['A cut paper sign for the door',"The class's crayon drawings",'A lunch box and a note from the teacher for each guest','A teacher says card for the table',"A wooden hall pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
