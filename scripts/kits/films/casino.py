"""Casino (1995). A careful Las Vegas casino boss, his wild best friend and the woman he marries lose their grip on the Tangiers.
Showpiece: the blueberry memo, with the two muffins drawn as evidence. Door: the Tangiers marquee, all bulbs. Place: a playing card. Game: over or under. Invite: a keno ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Casino (1995)";KEY='casino-1995';PRE='cn'
STILLS={'ace':(42,),'ginger':(28,),'nicky':(8,),'billy':(6,),'strip':(12,),'desert':(45,)
}
CREDIT="Casino (1995), Universal Pictures. Still via TMDB.";SHORT='Casino (1995). Still via TMDB.'
INK=(26,20,18);RED=(178,24,36);GOLD=(212,170,70);FELT=(22,92,64);CREAM=(248,240,224);BLACK=(24,22,24);PINK=(230,120,150)
S=lambda i:f'cn-{i}'
CAST=[dict(n='Ace Rothstein',st='ace',f=(.41,.32,.6),r='A',s='S',job='You run a tight ship. Check every dish as it comes out, and if two plates look different, ask very politely why.'),
 dict(n='Ginger',st='ginger',f=(.25,.22,.44),r='Q',s='H',job='You light up the room. Tell the table about the best night out you ever had, and make it sound even better than it was.'),
 dict(n='Nicky Santoro',st='nicky',f=(.56,.3,.48),r='J',s='C',job='You have a short fuse but a big heart. Insist on serving everyone else before yourself, and do not take no for an answer.'),
 dict(n='Frankie Marino',st='nicky',f=(.34,.18,.36),r='10',s='S',job='You are the loyal one who sees everything. Back up whoever is telling a story tonight, every single time.'),
 dict(n='Billy Sherbert',st='billy',f=(.65,.33,.54),r='9',s='D',job='You are the floor manager with the jokes. Greet every guest by name as they sit down and tell them they look terrific.'),
 dict(n='The Tangiers',st='strip',f=(.5,.36,.74),r='K',s='D',job='You are the house, and the house always wins. Whenever anyone finishes their plate, offer them a little more, on the house.')]
stock=lambda k:(20,84,60)
NAME=dict(x=640,y=300,w=440,s=112)
GSTOCK=[CREAM,(242,234,218)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=470,w=800,s=120,f='felt',rot=-1,col=[26,20,18],a='m'),host=dict(x=330,y=1630,w=600,s=76),day=dict(x=330,y=1740,w=340,s=76),time=dict(x=800,y=1740,w=200,s=76))
def chip(p,x,y,s=1.,col=RED):
    """a casino chip, for scores"""
    if not p.low:p.draw(lambda d:d.ellipse((x-28*s,y-28*s,x+28*s,y+28*s),fill=255),col,1.)
    p.draw(lambda d:d.ellipse((x-28*s,y-28*s,x+28*s,y+28*s),outline=255,width=3),INK)
    p.draw(lambda d:d.ellipse((x-17*s,y-17*s,x+17*s,y+17*s),outline=255,width=2),INK)
    for a in range(0,360,60):
        import math;r=math.radians(a);p.lines([(x+19*s*math.cos(r),y+19*s*math.sin(r),x+27*s*math.cos(r),y+27*s*math.sin(r))],INK,4)
def card(p,n):
    c1=(RED,FELT)[n];c2=(FELT,RED)[n]
    p.text(90,240,'Over or under','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'A DICE TABLE. TWO DICE, PAPER CHIPS, NO REAL MONEY','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone starts with ten chips. Each round, bet one to three chips on OVER 7, UNDER 7 or SEVEN. The host rolls two dice. Over and under pay even money. Seven pays four to one. Wrong bets go to the house. After eight rolls, most chips picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    if not p.low:p.block(90,760,1570,1250,FELT,20)
    p.box(90,760,1570,1250,INK,4,20)
    for x,t,s in((330,'UNDER 7','pays 1 to 1'),(830,'SEVEN','pays 4 to 1'),(1330,'OVER 7','pays 1 to 1')):
        p.box(x-220,800,x+220,1210,p.on(CREAM,INK),4,14);p.text(x,990,t,'Oswald',70,p.on(CREAM,INK),'ms',420,wt=600);p.text(x,1080,s,'BarlowCondensed-Medium',42,p.on(CREAM,INK),'ms',420)
    p.text(90,1350,'CHIP COUNT','Oswald',38,c1,'ls',600,wt=600)
    for i in range(4):
        y=1440+i*70;p.lines([(90,y,500,y)],INK,2)
        for r in range(8):p.box(540+r*120,y-50,640+r*120,y+5,(150,150,150),2,4)
    p.text(540,1360,'ROLLS 1 TO 8','Oswald',30,(120,120,120),'ls',600,wt=500)
    p.text(90,1760,'CHIPS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):chip(p,960+q*120,DISH['y'][i]-6,1.,c1)
    p.text(90,2130,'The house clears the table. The house is whoever finishes last.','BarlowCondensed-Medium',42,INK,'ls',1480)
def suit(p,x,y,s,t,col):
    def f(d):
        if t=='D':d.polygon([(x,y-s),(x+s*.72,y),(x,y+s),(x-s*.72,y)],fill=255);return
        if t=='C':
            for u,v in((0,-.45),(-.48,.2),(.48,.2)):d.ellipse((x+(u-.42)*s,y+(v-.42)*s,x+(u+.42)*s,y+(v+.42)*s),fill=255)
        else:
            q=1 if t=='S' else -1
            for u in(-.38,.38):d.ellipse((x+(u-.42)*s,y+(.2*q-.42)*s,x+(u+.42)*s,y+(.2*q+.42)*s),fill=255)
            d.polygon([(x-s*.76,y+s*.36*q),(x+s*.76,y+s*.36*q),(x,y-s*q)] if q==1 else [(x-s*.76,y-s*.0),(x+s*.76,y-s*.0),(x,y+s)],fill=255)
        if t in 'SC':d.polygon([(x-s*.34,y+s),(x+s*.34,y+s),(x,y+s*.1)],fill=255)
    p.draw(f,col,1.)
def bulbs(p,x0,y0,x1,y1,s=78,r=18):
    P=[(x,y) for x in np.arange(x0,x1+1,(x1-x0)/round((x1-x0)/s)) for y in(y0,y1)]+[(x,y) for y in np.arange(y0,y1+1,(y1-y0)/round((y1-y0)/s))[1:-1] for x in(x0,x1)]
    if p.low:p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=4) for x,y in P],TONER);return
    m=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(m);[d.ellipse((x-r,y-r,x+r,y+r),fill=255) for x,y in P];a=np.asarray(m,np.float32)/255;p.paint(np.clip(blur(a,22)*1.4,0,.7),(255,170,60),1.,0,0,False);p.paint(blur(a,1.5),(255,246,214),1.,0,0,False)
def door(low):
    p=Page(2480,3508,(120,16,28),1601,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    bulbs(p,90,90,2390,3418)
    p.text(1240,590,'TANGIERS','Limelight',420,p.on((255,226,150)),'ms',2050)
    p.text(1240,760,'LAS VEGAS','Oswald',120,p.on(WHITE),'ms',1500,wt=600,sp=40)
    p.bleed(S('strip'),(0,0,1,1),190,880,2100,1181,1.12);bulbs(p,190,880,2290,2061,70,15)
    p.block(190,2190,2290,3290,CREAM,10,1.);p.box(220,2220,2260,3260,INK,6,6)
    p.text(1240,2430,'NOW APPEARING','Oswald',84,RED,'ms',1900,wt=600,sp=14);p.text(1240,2670,'DINNER','Limelight',250,INK,'ms',1900)
    for i,t in enumerate(('One show nightly. Same as every other plate.','No real money at this table.','The eye in the sky is having seconds.')):p.text(1240,2830+i*110,t,'BarlowCondensed-Medium',82,INK,'ms',1900)
    p.text(1240,3205,'CASINO TONIGHT','Oswald',100,RED,'ms',1900,wt=600,sp=8)
    return p.out('door-black' if low else 'door')
def muffin(p,cx,cy,s,n,seed):
    """a muffin, drawn in biro by a man with a point to make"""
    r=np.random.default_rng(seed);wob=lambda P,q=5:[(x+r.normal(0,q),y+r.normal(0,q)) for x,y in P]
    top=[(cx+s*1.12*np.cos(a)*(1+.05*np.sin(5*a+seed)),cy-s*.78*np.sin(a)*(1+.03*np.sin(9*a))) for a in np.linspace(-.12,np.pi+.12,16)]
    for q in range(2):p.strike(wob(top,6),BIRO,8)
    for A,B in(((-.95,.05),(-.66,1.1)),((-.66,1.1),(.66,1.08)),((.66,1.08),(.95,.05)),((.98,.03),(-.98,.06))):
        for q in range(2):p.strike(wob([(cx+s*(A[0]+(B[0]-A[0])*t),cy+s*(A[1]+(B[1]-A[1])*t)) for t in(0,.35,.7,1)],4),BIRO,8)
    for i in range(1,9):p.strike(wob([(cx+s*(-.95+i*.211),cy+s*.12),(cx+s*(-.8+i*.178),cy+s*.6),(cx+s*(-.66+i*.147),cy+s*1.06)],3),BIRO,5)
    P=[];k=0
    while len(P)<n and k<4000:
        k+=1;a=r.uniform(.15,3.0);q=r.uniform(0,.8);x=cx+s*q*np.cos(a);y=cy-s*.66*q*np.sin(a)-s*.05
        if all(np.hypot(x-u,y-v)>s*.2 for u,v in P):P.append((x,y))
    for x,y in P:t=np.linspace(0,7*np.pi,44);R=np.linspace(3,s*.085,44);p.strike([(x+R[i]*np.cos(t[i])+r.normal(0,1.5),y+R[i]*np.sin(t[i])+r.normal(0,1.5)) for i in range(44)],BIRO,7)
def show(low):
    p=Page(2480,3508,(250,247,238),1603,low,folds=(1170,2340));p.CREDIT=CREDIT
    p.text(1240,280,'THE TANGIERS','Limelight',190,RED,'ms',1900);p.text(1240,370,'FROM THE DESK UPSTAIRS','Oswald',56,INK,'ms',1600,wt=500,sp=14);p.lines([(140,420,2340,420),(140,436,2340,436)],INK,5)
    for i,(a,b) in enumerate((('TO','The kitchen. All of it'),('FROM','Rothstein'),('ABOUT','Blueberries'))):p.text(160,560+i*100,a,'CourierPrime-Bold',58,INK,'ls');p.text(480,560+i*100,b,'SpecialElite',74,INK,'ls',1100)
    p.photo(S('ace'),(.05,0,.95,.9),700,394,1940,650,2,1.08,border=20,tapes=((0,-1,4),))
    p.para(160,910,'I had a muffin this morning. So did the man across from me. Please look at the two muffins.','SpecialElite',74,2150,INK,1.35)
    muffin(p,680,1530,330,3,3);muffin(p,1800,1530,330,15,5)
    p.text(680,2020,'EXHIBIT A. MINE','CourierPrime-Bold',60,INK,'ms');p.text(1800,2020,'EXHIBIT B. HIS','CourierPrime-Bold',60,INK,'ms')
    p.hand(1000,1330,'three!',size=170,col=RED,rot=8,seed=5,bold=3);p.strike([(1000,1370),(940,1410),(880,1440)],RED,10)
    y=2140
    for i,t in enumerate(('From now on, every muffin gets the same number of blueberries.','I do not care how long it takes.','This goes for clams, oysters, rib eyes and olives.','If two plates look different, somebody has to explain it to me.')):
        p.text(160,y+66,str(i+1)+'.','SpecialElite',74,RED,'ls');y=p.para(270,y,t,'SpecialElite',74,2050,INK,1.3)+34
    p.hand(1500,y+160,'A. Rothstein',font='Yellowtail',size=200,col=BIRO,rot=3,seed=3,w=800)
    p.slip(760,y+230,1120,290,-2,(255,240,150),lambda q:(q.hand(50,120,'you know how long that will take?',size=100,seed=4,w=1020),q.hand(50,235,'the baker',size=100,seed=6)),7)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    col=RED if c['s'] in 'HD' else INK
    p.block(50,30,540,F-30,WHITE,26,1.);p.box(50,30,540,F-30,p.on((200,196,186),TONER),4,26)
    p.cut(S(c['st']),face(c['f'],.86),330,384,295,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,1.12);p.box(130,F//2-192,460,F//2+192,p.on(col),5)
    p.text(92,100,c['r'],'DMSerifDisplay',72 if len(c['r'])<2 else 54,col,'ms');suit(p,92,146,25,c['s'],col)
    p.text(498,F-74,c['r'],'DMSerifDisplay',72 if len(c['r'])<2 else 54,col,'ms');suit(p,498,F-160,25,c['s'],col)
    p.block(600,170,1130,350,CREAM,10,1.);p.text(600,130,'DEALT IN','Oswald',56,p.on(GOLD),'ls',500,wt=600,sp=8)
    p.text(600,430,c['n'].upper(),'Limelight',64,p.on(CREAM),'ls',530);p.text(600,490,'The house is buying.','BarlowCondensed-Medium',42,p.on(GOLD),'ls',520)
def back(p,k,c):
    p.box(28,28,CW-28,F-28,p.on(GOLD),6,24)
    for x,y in((90,90),(CW-90,90),(90,F-90),(CW-90,F-90)):suit(p,x,y,30,c['s'],p.on((230,70,70) if c['s'] in 'HD' else CREAM))
    p.text(CW/2,116,c['n'],'Limelight',64,p.on(GOLD),'ms',850);job(p,c,110,165,960,52,'BarlowCondensed-Medium',p.on(CREAM));p.text(CW/2,474,'Play it close to your chest.','BarlowCondensed-Medium',42,p.on(GOLD),'ms',820)
def invite(k):
    p=Page(IW,IH,(250,244,226),1640+k,amt=.4);p.CREDIT=SHORT
    p.block(0,0,IW,250,RED,0);p.text(540,150,'TANGIERS KENO','Limelight',110,WHITE,'ms',980);p.text(540,215,'GOOD FOR ONE DINNER AND CASINO AFTER','Oswald',38,(255,226,150),'ms',960,wt=600,sp=2)
    p.text(80,330,'PLAYER','Oswald',38,RED,'ls',wt=600);p.lines([(120,500,960,500)],INK,4)
    r=np.random.default_rng(90+k);pick=set(r.choice(80,8,False)+1)
    for i in range(80):
        x=70+i%10*94;y=550+i//10*68;p.box(x,y,x+94,y+68,RED,2);p.text(x+47,y+35,str(i+1),'Oswald',34,INK,'mm',wt=500)
        if i+1 in pick:p.strike([(x+16,y+14),(x+48,y+40),(x+82,y+58)],BIRO,8);p.strike([(x+78,y+12),(x+46,y+36),(x+14,y+58)],BIRO,8)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'][:2]+(min(1,CAST[k]['f'][2]*1.2),),620/340),620,340,540,1310,(1.,-1.2,.8,-1,1.2,-.8)[k],1.1,border=14)
    for y,s in((1630,'HOST'),(1740,'DRAW')):p.text(90,y,s,'Oswald',46,RED,'ls',220,wt=600);p.lines([(330,y+16,1000,y+16)],INK,3)
    p.text(540,1860,'You are holding '+c_the(CAST[k]['n'])+'. Eight picks, all winners.','BarlowCondensed-Medium',42,INK,'ms',960);return p
c_the=lambda n:n.replace('The ','the ')
TABLE=(24,22,24);ORDER="clams|oysters|rib eye|ham|muffin|martini"
META={'host': 'the boss who checks every plate', 'door': ('Door sign: the Tangiers marquee', 'The Tangiers marquee in lights, with a still of the strip at night: now appearing, dinner. Casino tonight.'), 'show': ('The blueberry memo', 'A memo from the boss to the kitchen about two muffins, one with three blueberries and one with far too many, both drawn as evidence'), 'place': ('Playing card place cards', 'Six playing cards with the photo in the middle, and a secret job on the back'), 'game': ('Over or under', 'A dice table with paper chips and no real money: bet over, under or seven, eight rolls, then chips for the food'), 'whole': 'The Casino kit laid out flat: the Tangiers marquee, the blueberry memo, playing card place cards, an over or under dice table and a keno ticket', 'inside': ['The Tangiers marquee for the door', 'The blueberry memo', 'A playing card and a secret job for each guest', 'An over or under dice table for the game', "A keno ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
