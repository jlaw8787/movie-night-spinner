"""Toy Story (1995). Andy's favourite toy, a pull string cowboy called Woody, is put out by the arrival of a space ranger called Buzz Lightyear, a week before moving day.
Showpiece: a Pizza Planet kids' placemat. Door: a staff meeting sign on Andy's cloud wallpaper. Place: a boot sole with the guest's name written on it. Game: moving day, study the boxes, fold, list them. Invite: a birthday party invite."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Toy Story (1995)";KEY='toy-story-1995';PRE='ts'
STILLS={
 'woody':(66,),
 'buzz':(24,),
 'bo':(70,),
 'potato':(6,),
 'group':(72,),
 'aliens':(12,),
 'planet':(17,),
 'claw':(34,),
 'window':(13,),
 'cards':(54,),
 'army':(29,),
 'room':(42,)
}
CREDIT="Toy Story (1995), Pixar, Walt Disney Pictures. Still via TMDB.";SHORT='Toy Story (1995). Still via TMDB.'
INK=(28,30,42);SKY=(110,160,206);CLOUD=(250,242,212);YEL=(242,190,48);RED=(204,46,40);GRN=(92,160,52);ALIEN=(156,212,72);NAVY=(32,34,90);PURP=(108,70,160)
BROWN=(122,76,42);TAN=(226,190,136);KRAFT=(200,164,116);CREAM=(252,248,238);ORG=(236,120,40)
S=lambda i:f'ts-{i}'
CAST=[dict(n='Woody',st='woody',crop=(0.14,0.04,0.42,0.54),g=1.0,job='You are the sheriff in this room and you call the staff meetings. Ask everyone if they have picked a dinner buddy. Act very calm when someone new gets more attention.'),
 dict(n='Buzz Lightyear',st='buzz',crop=(0.5,0.0,0.78,0.5),g=1.0,job='You are a space ranger and you do not believe you are a toy. Check the room for danger when you sit down. Offer to fly anyone anywhere.'),
 dict(n='Bo Peep',st='bo',crop=(0.4,0.03,0.68,0.53),g=1.0,job='You are the calmest toy in the room and you are fond of the sheriff. Keep the peace if two guests argue. Ask after your sheep.'),
 dict(n='Mr. Potato Head',st='potato',crop=(0.17,0.24,0.47,0.78),g=1.0,job='You are grumpy and you say what you think. Complain about something small at least twice. Take your ears off for no reason, then put them back.'),
 dict(n='Rex',st='group',crop=(0.72,0.12,1.0,0.62),g=1.0,job='You are a dinosaur and you worry you are not scary enough. Practise a roar on the person next to you. Ask them if it worked.'),
 dict(n='The Aliens',st='aliens',crop=(0.3,0.26,0.78,0.98),g=1.0,job='You live in the claw machine at Pizza Planet. Say ooh whenever anything is lifted off the table. Be very grateful to whoever passes you the salt.')]
stock=lambda k:CREAM
NAME=dict(x=830,y=305,w=360,s=108,rot=-3,a='m')
GSTOCK=[CREAM,(246,240,226)]
DISH=dict(x=150,y=(535,610),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1215,w=620,s=104,f='felt',rot=-1,col=[28,30,42],a='m'),host=dict(x=330,y=1440,w=560,s=74),day=dict(x=330,y=1550,w=330,s=74),time=dict(x=790,y=1550,w=200,s=74))
def cloud(d,x,y,s):
    """a flat wallpaper cloud, x,y the middle of its flat bottom"""
    for a,b,r in((-.55,-.28,.34),(-.12,-.52,.44),(.36,-.38,.36),(.68,-.16,.24),(-.86,-.1,.2)):d.ellipse((x+(a-r)*s,y+(b-r)*s,x+(a+r)*s,y+(b+r)*s),fill=255)
    d.rounded_rectangle((x-1.02*s,y-.3*s,x+.9*s,y),int(.14*s),fill=255)
def wallpaper(p,x0,y0,x1,y1,s=120,seed=3):
    if p.low:return
    import random;r=random.Random(seed);P=[]
    for j,y in enumerate(range(int(y0)+s,int(y1)+s,int(s*2.1))):
        for x in range(int(x0)+(s if j%2 else int(s*2.2)),int(x1)+s,int(s*3.6)):P.append((x+r.uniform(-30,30),y+r.uniform(-20,20),s*r.uniform(.8,1.1)))
    p.draw(lambda d:[cloud(d,x,y,z) for x,y,z in P],CLOUD,.95)
def alien(p,x,y,r,face=True):
    """a squeeze toy alien head: three eyes and an antenna"""
    q=lambda d:[d.ellipse((x-r,y-r*.82,x+r,y+r*.9),fill=255),d.polygon([(x-r*.95,y-r*.2),(x-r*1.35,y-r*.75),(x-r*.7,y-r*.5)],fill=255),d.polygon([(x+r*.95,y-r*.2),(x+r*1.35,y-r*.75),(x+r*.7,y-r*.5)],fill=255)]
    if not p.low:p.draw(q,ALIEN,1.)
    p.draw(lambda d:[d.line((x,y-r*.8,x,y-r*1.35),fill=255,width=max(3,int(r*.09))),d.ellipse((x-r*.13,y-r*1.48,x+r*.13,y-r*1.22),fill=255)],p.on((90,150,40),TONER))
    w=max(3,int(r*.07));p.draw(lambda d:d.ellipse((x-r,y-r*.82,x+r,y+r*.9),outline=255,width=w),p.on((70,120,30),TONER))
    if face:
        E=[(x-r*.5,y-r*.12,.26),(x,y-r*.3,.3),(x+r*.5,y-r*.12,.26)]
        p.draw(lambda d:[d.ellipse((a-r*z,b-r*z,a+r*z,b+r*z),outline=255,width=max(2,w-1)) for a,b,z in E],TONER)
        p.draw(lambda d:[d.ellipse((a-r*z*.35,b-r*z*.2,a+r*z*.35,b+r*z*.5),fill=255) for a,b,z in E],TONER)
        p.draw(lambda d:d.arc((x-r*.4,y+r*.05,x+r*.4,y+r*.55),20,160,fill=255,width=max(2,w-1)),TONER)
def door(low):
    p=Page(2480,3508,SKY if not low else (250,250,250),611,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    wallpaper(p,0,0,2480,3508,150,4)
    p.block(170,170,2310,930,RED,40);p.box(205,205,2275,895,p.on(YEL,TONER),8,30)
    p.text(1240,560,'STAFF MEETING','LuckiestGuy',300,p.on(CREAM,TONER),'ms',1960,sp=6)
    p.text(1240,780,'TONIGHT. EVERYBODY. BRING A BUDDY.','Sniglet-ExtraBold',100,p.on(YEL,TONER),'ms',1960)
    p.photo(S('room'),(.0,.0,1,1),1800,1012,1240,1620,-1.5,1.0,border=28,tapes=((-.9,-1,-28),(.9,-1,28)))
    def ag(q):
        q.lines([(0,y,1900,y) for y in range(250,1000,110)],q.on((150,190,225),(205,205,205)),3);q.lines([(150,0,150,1000)],q.on((226,120,120),(190,190,190)),3)
        q.text(190,170,'AGENDA','LuckiestGuy',110,INK,'ls',800,sp=4)
        for i,t in enumerate(('1. Has everyone picked a dinner buddy?','2. If a human walks in, drop where you stand.','3. Nobody gets left behind at the table.','4. Plastic cutlery only. Yes, you, Mr Potato Head.')):q.hand(190,345+i*165,t,'Schoolbell',86,BIRO,(-.6,.4,-.3,.5)[i],10+i,1660)
    p.slip(1240,2770,1900,1000,1.2,(252,252,246),ag,31)
    p.text(1240,3410,'TOY STORY TONIGHT, WITH DINNER','LuckiestGuy',110,p.on(INK,TONER),'ms',2200,sp=4)
    return p.out('door-black' if low else 'door')
def maze(n,m,seed):
    import random;r=random.Random(seed);V=[[0]*m for _ in range(n)];E=set();st=[(0,0)];V[0][0]=1
    while st:
        i,j=st[-1];N=[(i+a,j+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if 0<=i+a<n and 0<=j+b<m and not V[i+a][j+b]]
        if not N:st.pop();continue
        a=r.choice(N);V[a[0]][a[1]]=1;E.add(frozenset([(i,j),a]));st.append(a)
    from collections import deque
    pr={(0,0):None};q=deque([(0,0)])
    while q:
        c=q.popleft()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            d=(c[0]+a,c[1]+b)
            if d not in pr and frozenset([c,d]) in E:pr[d]=c;q.append(d)
    path=[(n-1,m-1)]
    while pr[path[-1]]:path.append(pr[path[-1]])
    return E,path[::-1]
ROCKET=[(0,-360),(62,-290),(102,-190),(120,-60),(120,190),(220,290),(226,380),(120,330),(70,380),(-70,380),(-120,330),(-226,380),(-220,290),(-120,190),(-120,-60),(-102,-190),(-62,-290)]
def show(low):
    p=Page(2480,3508,CREAM,613,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(60,60,2420,3448,NAVY,50);p.block(130,130,2350,3378,CREAM,30,low=0)
    if not p.low:p.draw(lambda d:[star(d,x,y,z,4,.3) for x,y,z in((110,400,22),(95,1300,16),(110,2200,20),(95,3000,16),(2370,700,18),(2385,1700,22),(2370,2600,16),(2385,3250,20))],YEL)
    p.block(130,130,2350,560,PURP,30,low=0)
    if not p.low:p.draw(lambda d:[star(d,x,y,z,4,.3) for x,y,z in((260,230,24),(2200,250,20),(420,480,14),(2050,470,16),(1900,190,12),(600,190,12))],CREAM)
    p.text(1240,370,'PIZZA PLANET','Bungee',230,p.on(ALIEN,TONER),'ms',2000,sp=6)
    p.text(1240,490,"KIDS' PLACEMAT. CRAYONS FROM THE COUNTER.",'Sniglet-ExtraBold',72,p.on(YEL,TONER),'ms',2000)
    def panel(x0,y0,x1,y1,t,col):
        w=width(t,'LuckiestGuy',60,sp=3)+70
        if p.low:p.lines([(x0,y0+30,x0,y1),(x1,y0,x1,y1),(x0,y1,x1,y1),(x0+40+w,y0,x1,y0)],TONER,6)
        else:p.box(x0,y0,x1,y1,col,8,30)
        p.block(x0+40,y0-46,x0+40+w,y0+46,col,46);p.text(x0+40+w/2,y0+24,t,'LuckiestGuy',60,p.on(CREAM,TONER),'ms',sp=3)
    panel(180,680,1200,1540,'SPACEPORT ENTRY',RED)
    p.photo(S('planet'),(.0,.0,1,1),880,495,690,1060,-1.5,1.0,border=14,credit=True)
    p.para(230,1400,'Rocket out the front. Claw at the back. Mind the airlock on the way in.','Sniglet-Regular',46,940,INK,1.25)
    panel(1280,680,2300,1540,'HELP HIM TO THE CLAW',GRN)
    n,m=9,10;E,path=maze(n,m,7);mx,my,cs=1350,790,88
    P=lambda i,j:(mx+j*cs+cs/2,my+i*cs+cs/2);L=[]
    for i in range(n):
        for j in range(m):
            x,y=mx+j*cs,my+i*cs
            if j+1<m and frozenset([(i,j),(i,j+1)]) not in E:L.append((x+cs,y,x+cs,y+cs))
            if i+1<n and frozenset([(i,j),(i+1,j)]) not in E:L.append((x,y+cs,x+cs,y+cs))
    L+=[(mx,my,mx+m*cs,my),(mx,my+n*cs,mx+m*cs,my+n*cs),(mx,my+cs,mx,my+n*cs),(mx+m*cs,my,mx+m*cs,my+(n-1)*cs)]
    p.lines(L,INK,7)
    alien(p,mx-10,my+cs/2+6,34,False)
    cx,cy=mx+m*cs+20,my+(n-1)*cs+cs/2
    p.lines([(cx,cy-60,cx,cy-20),(cx,cy-20,cx-26,cy+20),(cx,cy-20,cx+26,cy+20),(cx-26,cy+20,cx-12,cy+40),(cx+26,cy+20,cx+12,cy+40)],INK,8)
    k=int(len(path)*.62);Q=[P(*c) for c in path[:k]];p.draw(lambda d:d.line(Q,fill=255,width=13,joint='curve'),RED,.85)
    p.hand(1330,1640,'nearly. the claw chooses.','CaveatBrush',70,RED,-2,4,900)
    panel(180,1760,1200,2620,'HOW MANY ALIENS?',PURP)
    import random;r=random.Random(11);A=[]
    while len(A)<13:
        x,y=r.uniform(290,1090),r.uniform(1880,2400)
        if all(np.hypot(x-a,y-b)>150 for a,b in A):A.append((x,y))
    for x,y in A:alien(p,x,y,52)
    p.hand(240,2540,'13. all of them say ooh.','CaveatBrush',72,GRN,-1,5,900)
    panel(1280,1760,2300,2620,'JOIN THE DOTS',ORG)
    ox,oy=1800,2165;R=[(ox+a*.82,oy+b*.82) for a,b in ROCKET];k=11
    p.strike(R[:k],BIRO,10)
    for i,(x,y) in enumerate(R):
        p.draw(lambda d,x=x,y=y:d.ellipse((x-11,y-11,x+11,y+11),fill=255),INK)
        a=np.arctan2(y-oy,x-ox);p.text(x+44*np.cos(a),y+44*np.sin(a)+14,str(i+1),'Sniglet-ExtraBold',40,INK,'ms')
    p.hand(1330,2595,'it is a rocket. i can tell.','CaveatBrush',58,BIRO,-1,7,520)
    panel(180,2740,1480,3300,"KIDS' MENU",RED)
    M=[('Moon crater pepperoni pizza','with olive craters'),('Garlic knots','tied by hand, not by claw'),('Alien punch','green, with grape aliens'),('Birthday cake','one slice, no peeking')]
    for i,(a,b) in enumerate(M):y=2880+i*104;p.text(240,y,a,'Sniglet-ExtraBold',52,INK,'ls',700);p.text(1420,y,b,'Sniglet-Regular',42,INK,'rs',540);p.lines([(240,y+26,1420,y+26)],(200,196,186),3)
    p.text(240,3270,'Every kids\' meal comes with a go on the claw.','Sniglet-Regular',40,PURP,'ls',1180)
    gx,gy,gs=1660,2770,140
    p.lines([(gx+gs,gy,gx+gs,gy+3*gs),(gx+2*gs,gy,gx+2*gs,gy+3*gs),(gx,gy+gs,gx+3*gs,gy+gs),(gx,gy+2*gs,gx+3*gs,gy+2*gs)],INK,7)
    for i,j,t in((0,0,'X'),(1,1,'O'),(2,0,'X'),(0,2,'O'),(1,0,'X')):p.hand(gx+j*gs+gs/2,gy+i*gs+gs*.78,t,'CaveatBrush',120,(RED if t=='X' else BIRO),0,i*3+j,a='m')
    p.strike([(gx+gs/2-50,gy+gs/2-30),(gx+gs/2-50,gy+2.5*gs+30)],RED,14)
    p.text(gx+1.5*gs,gy+3*gs+90,'I WIN','LuckiestGuy',60,RED,'ms',sp=3)
    return p.out('show-black' if low else 'show')
def sole(d,x0,y0,x1,y1,g=0,part=3,fill=255):
    """a cowboy boot sole lying on its side: heel on the left, pointed toe on the right. g grows it for an edge. part 1 heel, 2 front, 3 both"""
    h=y1-y0;w=x1-x0;c=(y0+y1)/2
    if part&1:d.rounded_rectangle((x0-g,c-h*.36-g,x0+w*.24+g,c+h*.36+g),int(h*.2),fill=fill)
    if part&2:
        xa=x0+w*.29;T=np.linspace(0,1,60);hp=lambda t:h*(.3+.2*np.sin(np.pi*min(t/.55,1)/2)) if t<.55 else h*.5*max(0,1-((t-.55)/.45)**2.4)**.6
        top=[(xa+t*(x1-xa),c-hp(t)-g) for t in T];bot=[(xa+t*(x1-xa),c+hp(t)+g) for t in T[::-1]]
        d.polygon([(xa-g,c-h*.3-g)]+top+[(x1+g*.6,c)]+bot+[(xa-g,c+h*.3+g)],fill=fill)
def front(p,k,c):
    p.box(36,36,CW-36,F-36,SKY,5,12)
    if not p.low:p.draw(lambda d:[cloud(d,x,y,z) for x,y,z in((1060,140,60),(980,515,46),(110,520,40))],(214,228,240),1.)
    x0,y0,x1,y1=410,105,1112,475
    if not p.low:p.draw(lambda d:sole(d,x0,y0,x1,y1,12),BROWN);p.draw(lambda d:sole(d,x0,y0,x1,y1,0,1),(176,124,74),1.);p.draw(lambda d:sole(d,x0,y0,x1,y1,0,2),TAN,1.)
    else:p.draw(lambda d:[sole(d,x0,y0,x1,y1,8),sole(d,x0,y0,x1,y1,0,3,0)],TONER)
    hx=x0+(x1-x0)*.12;p.draw(lambda d:[d.ellipse((hx+a-7,(y0+y1)/2+b-7,hx+a+7,(y0+y1)/2+b+7),fill=255) for a in(-40,0,40) for b in(-70,0,70)],p.on((120,80,44),TONER))
    p.text(x0+(x1-x0)*.56,y0+105,'THIS BOOT BELONGS TO','Sniglet-ExtraBold',30,INK,'ms',380)
    p.text(x0+(x1-x0)*.6,y1-56,c['n'].upper(),'LuckiestGuy',38,RED,'ms',320,sp=2)
    p.block(60,90,370,420,RED,20,.95,0)
    if p.low:p.box(60,90,370,420,TONER,6,20)
    p.photo(S(c['st']),c['crop'],270,270,215,255,-3,c['g'],border=10,credit=False)
    p.text(215,480,'No. '+str(k+1)+' OF 6','LuckiestGuy',32,INK,'ms',300,sp=2)
def back(p,k,c):
    wallpaper(p,0,0,CW,150,40,7+k)
    p.text(60,125,'YOUR SECRET ORDERS','LuckiestGuy',60,RED,'ls',660,sp=2);p.text(CW-60,120,c['n'],'Sniglet-ExtraBold',40,INK,'rs',400)
    p.lines([(60,152,CW-60,152)],INK,4)
    job(p,c,60,225,1060,46,'Sniglet-Regular');p.text(60,505,'Keep it quiet. If a human looks, freeze.','Sniglet-ExtraBold',32,SKY,'ls',1060)
BOX=[['Woody','Buzz Lightyear','Bo Peep\'s sheep','Slinky','Rex','Hamm','Mr Potato Head\'s ears','Etch','Troll','Barrel of Monkeys','Magic 8 Ball','RC','Lenny','Bucket of army men','Baby monitor'],
 ['Mr Spell','Rocky','Snake','Robot','Hockey puck','Space Rangers poster','Andy\'s crayons','Birthday cake','Lunchbox','Bed sheets','Battleship','Combat Carl','Babyface','The Big One','Woody\'s hat']]
def card(p,n):
    c1=(RED,(40,96,170))[n]
    p.block(0,0,GW,300,KRAFT,0,.95,0)
    if not p.low:p.block(GW*.62,0,GW*.62+150,300,(214,196,160),0,.95,0)
    p.text(90,190,'MOVING DAY','SairaStencilOne',160,p.on(INK,TONER),'ls',1000)
    p.text(90,260,'A MEMORY GAME FOR TWO','Sniglet-ExtraBold',44,p.on(c1,TONER),'ls',1000)
    p.stamp('THIS WAY UP',1320,150,6,54,c1)
    p.box(90,370,1570,660,INK,5,14);p.text(130,440,'LITTLE GREEN ALIENS FOR THE FOOD, OUT OF FIVE','LuckiestGuy',40,c1,'ls',1000,sp=2)
    for i in(0,1):
        for q in range(5):alien(p,1100+q*100,DISH['y'][i]-14,28)
    p.para(90,750,'Andy\'s room goes into boxes tomorrow. Study your fifteen boxes for one minute. Fold the card back on the line so the boxes are out of sight, then list every box you can in two minutes. Swap cards with your moving buddy and check. A point a box. Most points picks the film.','Sniglet-Regular',44,1480,INK,1.3)
    B=BOX[n];bw,bh=270,170
    for i,t in enumerate(B):
        r_,c_=divmod(i,5);x=90+c_*(bw+32)+(r_%2)*14;y=1020+r_*(bh+40)
        if not p.low:p.block(x,y,x+bw,y+bh,(212,176,128),6,.95,0)
        p.box(x,y,x+bw,y+bh,p.on((130,96,60),TONER),4,6)
        if not p.low:p.block(x+bw/2-26,y,x+bw/2+26,y+bh,(228,212,178),0,.9,0)
        L=wrap(t,'PermanentMarker',44,bw-36);sz=44 if len(L)<=2 else 36;L=wrap(t,'PermanentMarker',sz,bw-36)
        for j,l in enumerate(L):p.text(x+bw/2,y+bh/2+sz*.36+(j-(len(L)-1)/2)*sz*1.05,l,'PermanentMarker',sz,INK,'ms',bw-30)
    y=1670;p.lines([(x,y,x+22,y) for x in range(40,GW-40,40)],INK,4)
    p.text(GW/2,y-24,'FOLD BACK HERE','Sniglet-ExtraBold',34,c1,'ms')
    p.text(90,y+100,'WHAT DID YOU PACK?','LuckiestGuy',56,c1,'ls',900,sp=2)
    for i in range(15):
        col,row=divmod(i,5);x=90+col*500;yy=y+200+row*86
        p.text(x,yy,str(i+1)+'.','Sniglet-ExtraBold',40,INK,'ls');p.lines([(x+74,yy+8,x+440,yy+8)],(150,150,150),3)
    yy=y+200+4*86+110;p.text(1290,yy,'SCORE','LuckiestGuy',48,c1,'rs',300,sp=2);p.box(1320,yy-62,1570,yy+20,INK,5,8)
    p.text(90,yy,'Spell it close enough. Rex counts as Rex.','Sniglet-Regular',38,INK,'ls',1000)
IST=['group','claw','window','cards','army','woody'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['the sheriff will see you there','presents are being watched','bring a moving buddy','no peeking at the presents','recon reports a cake','wear your best boots']
def invite(k):
    p=Page(IW,IH,SKY,640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    wallpaper(p,0,0,IW,IH,80,20+k)
    p.block(90,110,990,1810,CREAM,30);p.box(120,140,960,1780,RED,6,20)
    B=[RED,YEL,GRN,(40,96,170),ORG,PURP]
    p.lines([(120,190,960,190)],INK,3)
    for i,x in enumerate(range(150,960,90)):p.draw(lambda d,x=x:d.polygon([(x,192),(x+80,192),(x+40,262)],fill=255),B[i%6],1.)
    p.text(540,380,"YOU'RE INVITED",'LuckiestGuy',104,RED,'ms',780,sp=3)
    p.text(540,455,'TO A BIRTHDAY PARTY, MOVED UP A WEEK','Sniglet-ExtraBold',38,INK,'ms',780)
    p.photo(S(IST[k]),ICR[k],640,360,540,700,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.hand(540,975,INT[k],'CaveatBrush',56,GRN,.5,k,720,'m')
    p.text(540,1075,'Dinner and a film, for','Sniglet-Regular',44,INK,'ms',760)
    p.lines([(220,1240,860,1240)],INK,3)
    p.text(540,1310,'COMING AS '+CAST[k]['n'].upper(),'LuckiestGuy',40,(40,96,170),'ms',760,sp=2)
    for y,s in((1440,'HOST'),(1550,'WHEN')):p.text(190,y,s,'LuckiestGuy',32,INK,'ls',140,sp=2);p.lines([(330,y+16,880,y+16)],INK,3)
    p.text(540,1690,'RSVP to the army men, by baby monitor.','Sniglet-Regular',36,INK,'ms',620)
    for x,c in((178,RED),(902,YEL)):
        p.draw(lambda d,x=x:d.ellipse((x-34,1600,x+34,1684),fill=255),c,1.);p.lines([(x,1684,x+6,1740)],INK,3)
    return p
TABLE=(70,120,176);ORDER='pepperoni|punch|knot|potato|cake|sandwich'
META={'host':'the sheriff of the toy box','door':('Door sign: staff meeting tonight','A staff meeting sign on Andy\'s cloud wallpaper with the agenda: pick a dinner buddy, freeze if a human walks in. Toy Story tonight.'),'show':('A Pizza Planet kids\' placemat','A Pizza Planet kids\' placemat with the crayon still on it: a maze to the claw, count the aliens, join the dots rocket and the kids\' menu'),'place':('Boot sole place cards with a secret job','Six boot soles with the guest\'s name written on them, a photo of their toy and secret orders on the back'),'game':('Moving day','A memory game for two: study fifteen moving boxes for a minute, fold them away, list what you packed, then little green aliens for the food'),'whole':'The Toy Story kit laid out flat: the staff meeting door sign, the Pizza Planet placemat, boot sole place cards, a moving day card and a birthday party invite','inside':['A staff meeting sign for the door','A Pizza Planet kids\' placemat','A boot sole and secret orders for each guest','A moving day card for every two guests','A birthday party invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
