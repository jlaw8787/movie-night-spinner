"""The Shining (1980). Closed for the winter. Kitchen fully stocked.
Showpiece: a winter's worth of typing. Door: closed for the season, from the front desk. Place: room keys. Game: out of the maze. Invite: a registration card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='The Shining (1980)';KEY='the-shining-1980';PRE='shining'
STILLS={
 'lifts':(13,),
 'type':(106,),
 'bath':(96,),
 'maze':(108,),
 'rug':(35, 0.55, 0, 1, 1),
 'lake':(127,),
 'johnny':(54,),
 'axe':(74,),
 'kitchen':(59,),
 'trike':(73,)
}
CREDIT='The Shining (1980), Warner Bros. Still via TMDB.';SHORT='The Shining (1980). Still via TMDB.'
INK=(30,26,26);RD=(176,30,30);OR=(214,92,34);BRN=(78,40,24);CREAM=(246,238,220);GRN=(60,122,92);GOLD=(204,158,76);SNOW=(226,234,240)
S=lambda i:f'shining-{i}'
CAST=[dict(n='Jack',st='johnny',crop=(0.33,0.0,0.73,1.0),g=1.0,rm='THE LOUNGE',job='You are working. Tell anyone who talks to you that they are breaking your concentration. Then ask what is for dinner.'),
 dict(n='Wendy',st='axe',crop=(0.52,0.08,0.92,0.95),g=1.0,rm='CARETAKER',job='You are keeping everybody cheerful. Say something nice about the weather every time it goes quiet.'),
 dict(n='Danny',st='kitchen',crop=(0.64,0.15,0.98,0.85),g=1.0,rm='THE HALLWAY',job='You know what happens next. Whisper one prediction about dinner to somebody. Use your finger to talk.'),
 dict(n='Dick Hallorann',st='kitchen',crop=(0.06,0.02,0.46,0.8),g=1.0,rm='THE KITCHEN',job='You know somebody needs something before they ask. Look into the distance, then pass it to them.'),
 dict(n='The Woman in 237',st='bath',crop=(.12,.0,.88,1),g=1.1,rm='237',job='Leave the table for a while. When you come back, sit a little closer to someone than they expect.'),
 dict(n='The Maze',st='maze',crop=(.1,.0,.9,1),g=1.7,rm='OUTSIDE',job='Nobody gets a straight answer out of you. If you are asked where anything is, give very long directions.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=292,w=540,s=128)
GSTOCK=[CREAM,SNOW]
DISH=dict(x=110,y=(2112,2208),w=640,s=44)
FIELDS=dict(guest=dict(x=90,y=970,w=900,s=150,f='felt',rot=.6,col=[26,25,30]),day=dict(x=90,y=1172,w=500,s=108),time=dict(x=690,y=1172,w=300,s=108),host=dict(x=90,y=1362,w=900,s=108))
def door(low):
    p=Page(2480,3508,CREAM,91,low);p.CREDIT=CREDIT
    p.bleed(S('rug'),(.05,.0,.95,.42),0,0,2480,940,1.35,credit=False)
    p.block(300,300,2180,1180,CREAM,low=0)
    if low:p.C[300:1180,300:2180]=250
    p.box(300,300,2180,1180,BRN,14);p.box(340,340,2140,1140,BRN,5)
    p.text(1240,620,'The Overlook','Limelight',250,RD,'ms',1700);p.text(1240,770,'MOUNTAIN HOTEL','JosefinSans',110,BRN,'ms',1500,700,26);p.lines([(700,840,1780,840)],BRN,5);p.text(1240,1010,'CLOSED FOR THE WINTER','JosefinSans',130,INK,'ms',1640,700,6)
    p.bleed(S('lifts'),(.0,.02,1,.98),240,1290,2000,1080,1.0);p.box(240,1290,2240,2370,BRN,10)
    p.text(1240,2590,'Dinner guests excepted','Limelight',190,INK,'ms',2060)
    for i,t in enumerate(('Please take the stairs. The lifts are being cleaned.','Room 237 is not available. Please stop asking.','The bar is open. Your money is no good here.')):p.text(1240,2760+i*124,t,'JosefinSans',86,BRN,'ms',2060,600)
    p.lines([(240,3080,2240,3080)],BRN,6);p.text(1240,3230,'THE SHINING TONIGHT, WITH DINNER','JosefinSans',118,RD,'ms',2060,700,6);p.hand(1240,3410,'come and play. bring a coat',size=150,rot=1,seed=4,a='m',w=1700);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(248,244,230),93,low,amt=.8);p.CREDIT=CREDIT;r=np.random.default_rng(12);f='SpecialElite'
    def ty(x,y,t,s=58,c=INK):
        for ch in t:
            if ch!=' ':p.text(x+r.normal(0,1),y+r.normal(0,1.6),ch,f,s,c,op=.95 if r.random()>.2 else .7)
            x+=34.5
    L='All cooking and no eating makes us a dull table.'
    n=len(L);bad={4:'All cooking and no eatnig makes us a dull table.',9:'All cooking and no eating makes us a dull tabel.',21:'All cooing and no eating makes us a dull table.',28:'All cooking and no eating makes us adult table.'}
    for i in range(6):ty(240 if i else 420,250+i*92,bad.get(i,L)[:n])
    # a paragraph shaped like a staircase, then one like the maze
    W=L.split()
    for i in range(9):ty(240+i*62,860+i*84,' '.join(W[:max(2,10-i if i<8 else 2)]))
    y=1700
    for i in range(6):ty(240+(5-i)*110,y+i*84,bad.get(i+20,L)[:max(8,int(n*(.34+.13*i)))])
    p.photo(S('type'),(.0,.05,1,.98),900,520,1800,1240,2.4,1.5,border=34,tapes=((0,-1,88),))
    y=2330;half='All cooking and no eating'
    for i in range(6):ty(240,y+i*84,half);ty(1290,y+i*84,'makes us a dull table.')
    p.hand(1240,3010,'how is it going, love?',size=130,rot=2,seed=3);p.hand(1240,3140,'dinner is ready when you are. W.',size=130,rot=2,seed=5,w=1050)
    ty(240,3040,'CHAPTER TWO');ty(240,3130,L[:26]);p.hand(240,3380,'PRODIGIOUS. NEEDS A SECOND DRAFT','WaitingfortheSunrise',92,PENCIL,1,6,1300);p.text(2290,3400,'page 412','SpecialElite',58,INK,'rs');return p.out('show-black' if low else 'show')
def arch(d,w,h):d.rectangle((0,w/2,w,h),fill=255);d.ellipse((0,0,w,w),fill=255)
def front(p,k,c):
    C_=(RD,GRN,OR,(44,70,108),GRN,BRN)[k]
    if not p.low:p.block(0,0,CW,F,C_,low=0);p.block(24,24,CW-24,F-24,CREAM,30,low=0)
    else:p.box(24,24,CW-24,F-24,TONER,7,30)
    w,h=400,450;p.draw(lambda d:(d.rectangle((60,35+w/2+12,60+w+24,F-35),fill=255),d.ellipse((60,35,60+w+24,35+w+24),fill=255)),C_ if not p.low else TONER);p.cut(S(c['st']),c['crop'],w,h,72+w/2,47+h/2,arch,gain=c['g'],credit=True)
    p.text(828,120,'THE OVERLOOK','Limelight',66,C_,'ms',520);p.text(828,164,'KEEP THIS KEY. SOMEONE HAS TO','JosefinSans',30,INK,'ms',520,600,2)
    p.lines([(560,322,1100,322)],INK,5);p.text(828,412,c['n'],'Limelight',84,INK,'ms',540);p.text(828,478,c['rm'],'JosefinSans',46,C_,'ms',540,700,4)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,BRN,7);p.box(40,40,CW-40,F-40,BRN,3);p.text(72,126,"Tonight you're",'JosefinSans',52,INK,'ls',wt=600);p.text(CW-72,130,c['n'],'Limelight',82,RD,'rs',620);job(p,c,72,168,1036,51)
    p.text(72,480,'You have always had this job.','JosefinSans',38,RD,'ls',wt=600)
def maze(nx,ny,seed):
    """a proper maze: every square can be reached and there is one way through"""
    r=np.random.default_rng(seed);E=set();seen={(0,0)};st=[(0,0)]
    while st:
        x,y=st[-1];N=[(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+a<nx and 0<=y+b<ny and (x+a,y+b) not in seen]
        if N:q=N[r.integers(len(N))];E.add(frozenset(((x,y),q)));seen.add(q);st.append(q)
        else:st.pop()
    return E
SP=['Helicopter shadow, first scene','Somebody rides the hallway','A lift nobody ordered','237 on a door','The barman pours one','A very long tennis ball game']
def card(p,n):
    c1=(RD,(44,70,108))[n];p.text(110,220,'Out of the maze','Limelight',170,c1,'ls',1120);p.text(110,296,'THE SHINING. ONE GOES IN, ONE COMES OUT','JosefinSans',46,INK,'ls',1120,700,2)
    p.cut(S('rug'),(.0,.0,.62,.5),280,280,1410,190,lambda d,w,h:d.polygon([(w*.5,0),(w,h*.25),(w,h*.75),(w*.5,h),(0,h*.75),(0,h*.25)],fill=255),gain=1.3)
    p.text(1550,344,SHORT,'CourierPrime-Regular',13,(90,90,90),'rs');p.text(110,378,'GUEST','JosefinSans',46,INK,'ls',wt=700);p.lines([(280,382,1230,382)],INK,4);p.para(110,406,'Pencils down until somebody on screen says the hotel is built on an old burial ground. Then go. In at the top, out at the bottom.','CourierPrime-Regular',40,1440)
    nx,ny,s=16,13,90;x0,y0=110,590;E=maze(nx,ny,5+n)
    L=[]
    for y in range(ny):
        for x in range(nx):
            if x+1<nx and frozenset(((x,y),(x+1,y))) not in E:L.append((x0+(x+1)*s,y0+y*s,x0+(x+1)*s,y0+(y+1)*s))
            if y+1<ny and frozenset(((x,y),(x,y+1))) not in E:L.append((x0+x*s,y0+(y+1)*s,x0+(x+1)*s,y0+(y+1)*s))
    X1,Y1=x0+nx*s,y0+ny*s;L+=[(x0+s,y0,X1,y0),(x0,y0,x0,Y1),(X1,y0,X1,Y1),(x0,Y1,X1-s,Y1)]
    p.draw(lambda d:[(d.line(l,fill=255,width=17),[d.ellipse((a-8,b-8,a+8,b+8),fill=255) for a,b in(l[:2],l[2:])]) for l in L],(40,84,60) if not p.low else TONER)
    p.text(x0+s/2,y0+56,'IN','JosefinSans',44,c1,'mm',wt=700);p.text(X1-s/2,Y1-38,'OUT','JosefinSans',32,c1,'mm',wt=700)
    p.text(110,1838,'First out picks the next film. Last one out is on dishes for ever, and ever.','JosefinSans',46,c1,'ls',1440,700)
    for i,t in enumerate(SP):x=110+i%2*740;y=1866+i//2*58;p.box(x,y+6,x+40,y+46,INK,5);p.text(x+58,y+30,t,'JosefinSans',40,INK,'lm',640,600)
    p.lines([(110,2040,1550,2040)],INK,6)
    for i in(0,1):
        for q in range(5):
            x=850+q*166;yy=DISH['y'][i]-14;r=43;p.draw(lambda d:d.line([(x+r*np.sin(a),yy-r*np.cos(a)) for a in np.arange(0,6.9,np.pi/3)],fill=255,width=6,joint='curve'),INK);p.text(x,yy+4,str(q+1),'JosefinSans',50,INK,'mm',wt=700)
    p.text(110,2290,"The food, out of five. Here's to it.",'JosefinSans',44,INK,'ls',wt=600)
IST=['johnny', 'axe', 'trike', 'kitchen', 'bath', 'lake'];ICR=[(0.1,0,0.9,0.9),(0.15,0.1,1,0.95),(0,0.25,1,1),(0,0.05,1,0.85),(0,0,1,1),(0,0,1,1)];IG=[1.0, 1.0, 1.0, 1.0, 1.1, 1.05]
INT=['bring your typewriter','bring snow boots','ride round the back','bring chocolate ice cream','one key per room','allow extra time to leave']
def invite(k):
    p=Page(IW,IH,(RD,BRN)[k%2],140+k);p.CREDIT=SHORT;p.block(36,36,IW-36,IH-36,CREAM,low=0);p.box(56,56,IW-56,IH-56,BRN,4);p.text(540,190,'The Overlook','Limelight',130,RD,'ms',900);p.text(540,264,'GUEST REGISTRATION','JosefinSans',52,BRN,'ms',900,700,10)
    p.bleed(S(IST[k]),ICR[k],90,310,900,500,IG[k]);p.box(90,310,990,810,BRN,6)
    for y,t in((986,'NAME OF GUEST'),(1190,'ARRIVING'),(1380,'YOUR CARETAKER')):p.lines([(90,y+6,990,y+6)],INK,3);p.text(90,y+46,t,'JosefinSans',30,BRN,'ls',wt=700,sp=3)
    p.text(540,1540,'DINNER, A FILM, AND NO WAY DOWN UNTIL SPRING','JosefinSans',42,INK,'ms',880,600,1);p.lines([(90,1576,990,1576)],BRN,4)
    p.text(540,1632,'YOU HAVE ALWAYS BEEN','JosefinSans',34,BRN,'ms',wt=700,sp=4);p.text(540,1740,CAST[k]['n'],'Limelight',104,RD,'ms',860);p.hand(540,1826,INT[k],size=80,rot=.6,seed=k,w=800,a='m');return p
TABLE=(96,58,40);ORDER='lamb|breakfast|antipasto|cracker'
META={'host':'the caretaker','door':('Door sign: closed for the winter','The Overlook is closed for the winter, dinner guests excepted. The Shining tonight.'),'show':('A winter of typing','A typed page with the same line about dinner over and over, in odd shapes, with a photo and a kind note'),'place':('Room key place cards with a secret job','Six hotel key cards to cut and fold, a photo in an arch on the front and a secret job on the back'),'game':('Out of the maze','A real hedge maze to race through, six things to spot, then score the food'),'whole':'The Shining kit laid out flat: the closed for the winter sign, a page of typing, room key cards, a maze to race and a phone invite','inside':['A closed for the winter sign, dinner guests excepted','A typed page. The same line, all winter','A room key and a secret job for each guest','A maze each. First one out wins','A registration card for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
