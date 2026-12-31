"""Cast Away (2000). A courier company troubleshooter survives a plane crash and spends four years alone on an island with a volleyball.
Showpiece: the lost parcels report, with what each thing got used for. Door: the beach camp. Place: the volleyball. Game: island time. Invite: a waybill."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Cast Away (2000)";KEY='cast-away-2000';PRE='ca'
STILLS={'chuck':(26,),'wilson':(10,),'tally':(0,),'fire':(19,),'camp':(20,),'rock':(5,),'skates':(7,),'ball':(6,)
}
CREDIT="Cast Away (2000), 20th Century Fox and DreamWorks. Still via TMDB.";SHORT='Cast Away (2000). Still via TMDB.'
INK=(26,26,22);SEA=(30,120,140);SAND=(222,196,150);CORAL=(220,90,60);CREAM=(246,240,226);DARK=(20,40,46)
S=lambda i:f'ca-{i}'
CAST=[dict(n='Chuck',st='chuck',f=(.76,.2,.4),job='You live by the clock. Keep time for every course and announce how long it took.'),
 dict(n='Wilson',st='wilson',f=(.5,.48,.95),job='You never say a word. Stay silent for one whole course and let your face do the talking.'),
 dict(n='The Tally Tree',st='tally',f=(.83,.38,.66),job='You keep count. Count how many times someone says the word food tonight.'),
 dict(n='The Fire',st='fire',f=(.47,.38,.76),job='You get very excited about small wins. Celebrate loudly when the food arrives.'),
 dict(n='The Beach Camp',st='camp',f=(.45,.5,1),job='You make the best of things. Find something nice to say about every dish.'),
 dict(n='The Long Wait',st='rock',f=(.3,.45,.75),job='You are very patient. Be the last to start eating every course.')]
stock=lambda k:((226,206,164),(206,226,226))[k%2]
NAME=dict(x=650,y=280,w=450,s=120)
GSTOCK=[CREAM,(240,232,214)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=560,w=820,s=124,f='felt',rot=-1,col=[26,26,22],a='m'),host=dict(x=130,y=400,w=380,s=72),day=dict(x=570,y=400,w=260,s=72),time=dict(x=860,y=400,w=140,s=72))
def palm(p,x,y,s=1.):
    """a little palm tree, for scores"""
    p.draw(lambda d:d.arc((x-2*s,y-22*s,x+18*s,y+30*s),150,230,fill=255,width=3),INK,1.)
    p.lines([(x+2*s,y-22*s,x-16*s,y-16*s),(x+2*s,y-22*s,x+20*s,y-16*s),(x+2*s,y-22*s,x-12*s,y-30*s),(x+2*s,y-22*s,x+16*s,y-30*s),(x-14*s,y+26*s,x+22*s,y+26*s)],INK,3)
def card(p,n):
    c1=(SEA,CORAL)[n];c2=(CORAL,SEA)[n]
    p.text(90,240,'Island time','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'NO CLOCKS ON THE ISLAND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person keeps time on a phone. Everyone else hides their watches and phones, closes their eyes and stays silent. The timekeeper says go. Each person quietly raises a hand when they think the target time has passed. Closest to the target scores three points, next closest scores one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'ROUNDS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(['Round one: 20 seconds','Round two: 30 seconds','Round three: 45 seconds','Round four: 60 seconds','Round five: 90 seconds']):
        p.text(110,920+i*90,t,'BarlowCondensed-Medium',44,INK,'ls',1200)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PALM TREES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,156,146),2)
        for q in range(5):palm(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points washes up, by hand, in the sea.','BarlowCondensed-Medium',42,INK,'ls',1480)
BOX=(206,164,112)
def door(low):
    p=Page(2480,3508,(214,186,138),3801,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    p.bleed(S('camp'),(0,0,1,1),0,0,2480,1395,1.15)
    p.hand(1240,1830,'WILSON AND I',font='PermanentMarker',size=330,col=(150,36,28),rot=1.5,seed=4,a='m',w=2150)
    p.hand(1240,2130,'ARE AT HOME',font='PermanentMarker',size=330,col=(150,36,28),rot=-1,seed=6,a='m',w=2100)
    for g in range(5):
        x=310+g*390;[p.strike([(x+i*62,2290),(x+i*62+8,2400),(x+i*62-4,2510)],INK,14) for i in range(4)];p.strike([(x-40,2480),(x+100,2400),(x+240,2300)],INK,14)
    for i,t in enumerate(('Population: one, plus a volleyball.','Shoes are optional. So was the boat.','Dinner is whatever I caught today.')):p.text(1240,2740+i*150,t,'SpecialElite',104,INK,'ms',2100)
    p.text(1240,3300,'CAST AWAY TONIGHT, WITH DINNER','Oswald',120,p.on((20,90,110)),'ms',2100,wt=600,sp=5)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(248,246,238),3803,low,folds=(1170,2340));p.CREDIT=CREDIT
    p.block(0,0,2480,300,(30,60,110),0);p.text(120,205,'LOST PARCELS REPORT','Oswald',160,p.on(WHITE),'ls',1700,wt=700);p.text(2360,140,'ONE FLIGHT','CourierPrime-Bold',56,p.on(WHITE),'rs');p.text(2360,220,'FOUR YEARS LATE','CourierPrime-Bold',56,p.on(SAND),'rs')
    p.text(120,420,'FILLED IN BY','Oswald',50,(30,60,110),'ls',wt=600);p.hand(440,430,'Chuck Noland, systems man',size=120,seed=3,w=1100);p.text(1640,420,'DEPOT','Oswald',50,(30,60,110),'ls',wt=600);p.hand(1820,430,'the beach',size=120,seed=5)
    X=(120,900,2360);p.block(120,500,2360,600,CORAL,0);p.text(150,574,'IN THE BOX','Oswald',62,p.on(WHITE),'ls',wt=600);p.text(930,574,'WHAT IT IS NOW','Oswald',62,p.on(WHITE),'ls',wt=600)
    R=[('Ice skates','Axe, knife, mirror. And the dentist. Do not ask.'),('Video tapes','Rope. The best rope on the island, and I have tried it all.'),('A party dress','Fishing net. It has never looked better.'),('A volleyball','My friend Wilson. He disagrees with most of this form.'),('Divorce papers','Kept dry. None of my business.'),('A box with wings on it','NOT OPENED. This one is getting delivered.')]
    y=600
    for i,(a,b) in enumerate(R):
        p.text(150,y+110,a,'CourierPrime-Bold',70,INK,'ls',710);L=wrap(b,'ReenieBeanie',116,1330);[p.hand(930,y+104+j*96,l,size=116,seed=10+i*3+j) for j,l in enumerate(L)];y+=76+max(1,len(L))*100;p.lines([(120,y,2360,y)],(150,150,146),3)
    p.lines([(120,600,120,y),(890,600,890,y),(2360,600,2360,y)],(150,150,146),3)
    p.photo(S('skates'),(0,0,1,1),940,530,640,y+410,-2.5,1.15,border=24,tapes=((-.9,-1,-30),(.9,-1,30)));p.photo(S('ball'),(.25,0,1,.75),940,530,1800,y+440,2.2,1.1,border=24,tapes=((0,-1,3),))
    p.hand(640,y+810,'one, being useful',size=110,seed=4,a='m');p.hand(1800,y+830,'the day we met',size=110,seed=6,a='m')
    p.text(1240,3320,'Delivery is late. The company is sorry. Tonight it comes with dinner.','CourierPrime-Bold',58,INK,'ms',2200)
    p.stamp('BETTER LATE',1240,3165,-3,84,(30,60,110))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    cx,cy,R=310,F//2,250
    if not p.low:p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255),(250,248,240),1.)
    im=Image.new('L',(CW,F),0);d=ImageDraw.Draw(im)
    for q in range(3):
        a=np.radians(q*120-90);u=np.array([np.cos(a),np.sin(a)]);v=np.array([-np.sin(a),np.cos(a)])
        for o in(0,.31,.6):
            P=[]
            for t in np.linspace(-.6,1.1,80):
                w=u*t+v*(o+.16*t*t*(1 if o else .6))
                if np.hypot(*w)<1 and (o==0 and t>0 or o>0 and np.degrees(np.arctan2(w@v,w@u))<120):P.append((cx+R*w[0],cy+R*w[1]))
            if len(P)>1:d.line(P,fill=255,width=5)
    p.paint(blur(np.asarray(im,np.float32)/255,.8),p.c((150,146,136)),.8)
    p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=6),INK)
    p.cut(S(c['st']),face(c['f']),350,350,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.12)
    p.draw(lambda d:d.ellipse((cx-178,cy-178,cx+178,cy+178),outline=255,width=8),(176,36,30))
    p.hand(640,430,c['n'],font='PermanentMarker',size=84,col=(176,36,30),rot=1,seed=k+3,w=470);p.lines([(640,316,1130,316)],INK,4);p.text(640,500,'FOUND ON THE BEACH','CourierPrime-Bold',38,INK,'ls',480)
def back(p,k,c):
    for g in range(3):
        x=800+g*110;p.lines([(x+i*20,50,x+i*20,120) for i in range(4)]+[(x-10,112,x+74,56)],INK,5)
    p.hand(60,120,c['n'],font='PermanentMarker',size=88,col=(176,36,30),seed=k,w=700);job(p,c,60,170,1060,60,'SpecialElite');p.text(60,506,'Talk it over with the volleyball. Nobody else.','SpecialElite',38,(20,90,110),'ls',1060)
def invite(k):
    p=Page(IW,IH,BOX,3840+k,tex='Paper006',amt=.8);p.CREDIT=SHORT;p.block(50,60,1030,1010,WHITE,6,1.);p.box(50,60,1030,1010,INK,5,6)
    p.block(50,60,1030,200,(30,60,110),6,1.,0);p.text(90,160,'OVERNIGHT. MOSTLY','Oswald',72,WHITE,'ls',620,wt=700);p.text(990,160,'ISLAND POST','Oswald',50,(255,190,110),'rs',300,wt=600)
    for x,t in((90,'FROM'),(550,'WHEN')):p.text(x,270,t,'Oswald',38,(30,60,110),'ls',wt=600)
    p.lines([(50,440,1030,440),(530,200,530,440),(50,620,1030,620)],INK,4);p.text(90,486,'TO','Oswald',38,(30,60,110),'ls',wt=600)
    p.text(90,700,'CONTENTS','Oswald',38,(30,60,110),'ls',wt=600);p.text(300,704,'One dinner. Cast Away after','CourierPrime-Bold',48,INK,'ls',690)
    r=np.random.default_rng(12+k);x=100
    L=[]
    while x<980:w=int(r.choice([4,8,14]));L.append((x,740,x+w,900));x+=w+int(r.choice([5,9,14]))
    p.draw(lambda d:[d.rectangle(b,fill=255) for b in L],INK,1.);p.text(540,960,'SHARE WITH '+CAST[k]['n'].upper(),'CourierPrime-Bold',42,INK,'ms',900)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'][:2]+(min(1,CAST[k]['f'][2]*1.25),),860/560),860,560,540,1380,(1.4,-1.6,1.2,-1.4,1.6,-1.2)[k],1.1,border=22,tapes=((-.9,-1,-30),(.9,-1,30)))
    p.stamp('KEEP DRY',800,1800,-6,90);p.hand(80,1820,'no rush. four years max',size=96,seed=5,w=520);return p
TABLE=(30,60,66);ORDER="crab claws|ceviche|snapper|pork ribs|meringue|Dr Pepper"
META={'host': 'the only person living on the island', 'door': ('Door sign: the beach camp', 'A still of the beach camp over a sandy sign in red paint: Wilson and I are at home, with the days tallied up. Cast Away tonight.'), 'show': ('The lost parcels report', 'The lost parcels report: what was in each box and what it is used for now, from ice skates to a volleyball, with one box never opened'), 'place': ('Volleyball place cards', 'Six volleyballs with a photo in the middle, and an island job on the back'), 'game': ('Island time', 'Close your eyes and guess when the target time has passed, with no clock, then palm trees for the food'), 'whole': 'The Cast Away kit laid out flat: a beach camp door sign, the lost parcels report, volleyball place cards, an island time game card and a parcel waybill', 'inside': ['A beach camp sign for the door', 'The lost parcels report', 'A volleyball and an island job for each guest', 'An island time card for the table', "A parcel waybill for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
