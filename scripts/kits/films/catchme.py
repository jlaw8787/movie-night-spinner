"""Catch Me If You Can (2002). A teenager poses as a pilot, a doctor and a lawyer, writing cheques as he goes, with one patient FBI man behind him.
Showpiece: three cheques for dinner, bagged as evidence and marked up by Carl. Door: the departures board. Place: a business card with the last few jobs crossed out. Game: bluff the expert. Invite: an airline ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Catch Me If You Can (2002)";KEY='catch-me-if-you-can-2002';PRE='cm'
STILLS={'frank':(30,),'carl':(33,),'dad':(11,),'pilot':(22,),'doctor':(9,),'cheque':(39,),'terminal':(32,),'crew':(0,),'chase':(53,)
}
CREDIT="Catch Me If You Can (2002), DreamWorks Pictures. Still via TMDB.";SHORT='Catch Me If You Can (2002). Still via TMDB.'
INK=(20,24,36);NAVY=(26,50,100);SKY=(90,150,210);GOLD=(200,150,50);CREAM=(246,242,232);DARK=(16,24,44)
S=lambda i:f'cm-{i}'
CAST=[dict(n='Frank',st='frank',f=(.48,.36,.76),was=('Pilot',),now='Substitute teacher',job='You can talk your way into anything. Convince someone to swap seats with you.'),
 dict(n='Carl',st='carl',f=(.45,.27,.58),was=(),now='FBI, cheque fraud',job='You never give up. Find out one secret about each guest before dessert.'),
 dict(n="Frank's Dad",st='dad',f=(.53,.32,.68),was=('Shopkeeper',),now='Guest of honour',job='You are a smooth talker with a big story. Tell one tale about how you met somebody famous.'),
 dict(n='The Pilot',st='pilot',f=(.48,.38,.76),was=('Teacher',),now='Co-pilot',job='You love a uniform. Announce each course like a flight captain.'),
 dict(n='The Doctor',st='doctor',f=(.44,.27,.56),was=('Pilot',),now='Chief of the night shift',job='You sound very sure of yourself. Give a confident medical opinion about dessert.'),
 dict(n='The Cheque',st='cheque',f=(.64,.6,.78),was=('Toy plane sticker',),now='Good as gold',job='You look official. Offer to pay for dinner with an IOU written on a napkin.')]
stock=lambda k:(250,247,238)
NAME=dict(x=560,y=215,w=560,s=124)
GSTOCK=[CREAM,(230,236,244)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=560,w=820,s=124,f='felt',rot=-1,col=[20,24,36],a='m'),host=dict(x=110,y=750,w=400,s=74),day=dict(x=570,y=750,w=260,s=74),time=dict(x=860,y=750,w=140,s=74))
def plane(p,x,y,s=1.):
    """a little plane, for scores"""
    p.lines([(x-26*s,y,x+24*s,y),(x+24*s,y,x+28*s,y-3*s),(x-4*s,y,x-14*s,y-20*s),(x+4*s,y,x-6*s,y-20*s),(x-14*s,y-20*s,x-6*s,y-20*s),(x-4*s,y,x-14*s,y+20*s),(x+4*s,y,x-6*s,y+20*s),(x-14*s,y+20*s,x-6*s,y+20*s),(x-24*s,y,x-28*s,y-10*s),(x-28*s,y-10*s,x-20*s,y)],INK,3)
JOBS=['Airline pilot','Brain surgeon','Lawyer','Astronaut','Zookeeper','Chef','Deep sea diver','Wine expert','Detective','Opera singer']
def card(p,n):
    c1=(NAVY,GOLD)[n];c2=(GOLD,NAVY)[n]
    p.text(90,240,'Bluff the expert','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TALK LIKE YOU KNOW WHAT YOU ARE DOING','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. The person on your right picks a job below that you have never done. Everyone else asks you three questions about your work. Answer with total confidence. Then the table votes: hired or caught. If most say hired, you score two points. If most say caught, everyone who voted caught scores one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'JOBS TO FAKE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(JOBS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PLANES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,170),2)
        for q in range(5):plane(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes, for real this time.','BarlowCondensed-Medium',42,INK,'ls',1480)
TEAL=(30,120,140);RD=(196,44,40)
def flap(p,x,y,t,n,z,col):
    """a row of split flaps"""
    t=t.ljust(n)[:n]
    for i,c in enumerate(t):
        x0=x+i*z*.74
        if not p.low:p.draw(lambda d:d.rounded_rectangle((x0,y,x0+z*.68,y+z),8,fill=255),(38,40,46),1.)
        else:p.draw(lambda d:d.rounded_rectangle((x0,y,x0+z*.68,y+z),8,outline=255,width=3),TONER)
        if c!=' ':p.text(x0+z*.34,y+z*.5,c,'BarlowCondensed-Bold',z*.92,p.on(col),'mm')
        if not p.low:p.draw(lambda d:d.line((x0,y+z*.5,x0+z*.68,y+z*.5),fill=255,width=4),(12,14,18),1.)
def door(low):
    p=Page(2480,3508,(14,16,22),3401,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    p.text(120,300,'DEPARTURES','Oswald',240,p.on((255,206,70)),'ls',1700,wt=700);p.text(2360,300,'1964','Oswald',150,p.on(WHITE),'rs',wt=500)
    for x,t in((120,'TIME'),(620,'GOING TO'),(1750,'REMARKS')):p.text(x,460,t,'Oswald',58,p.on((150,170,190)),'ls',wt=600,sp=4)
    for i,(a,b,c) in enumerate((('6 30','STARTERS','ON TIME'),('7 00','MAINS','BOARDING'),('7 45','DESSERT','ON TIME'),('8 00','THE FILM','BE SEATED'),('8 01','CARL','JUST LEFT'))):
        y=520+i*180;flap(p,120,y,a,4,140,WHITE);flap(p,620,y,b,10,140,(255,206,70));flap(p,1700,y+21,c,9,98,WHITE)
    p.bleed(S('terminal'),(0,0,1,1),0,1480,2480,1395,1.08)
    p.text(1240,3090,'All pilots welcome. No, we will not check.','BarlowCondensed-Medium',110,p.on(WHITE),'ms',2200)
    p.text(1240,3300,'CATCH ME IF YOU CAN TONIGHT, WITH DINNER','Oswald',100,p.on((255,206,70)),'ms',2200,wt=600,sp=3)
    return p.out('door-black' if low else 'door')
def cheque(q,bank,col,no,pay,amt,words,memo,sign,seed):
    r=np.random.default_rng(seed);x=np.arange(0,q.W,4)
    if not q.low:q.draw(lambda d:[d.line(list(zip(x,y0+14*np.sin(x/60+y0/40))),fill=255,width=2) for y0 in range(0,q.H,18)],tuple(int(v+(255-v)*.62) for v in col),.7)
    q.box(18,18,q.W-18,q.H-18,q.on(col),6);q.text(70,120,bank,'DMSerifDisplay',84,q.on(col),'ls',1050);q.text(q.W-70,110,no,'CourierPrime-Bold',58,INK,'rs')
    q.text(70,260,'PAY TO THE ORDER OF','Oswald',34,INK,'ls',wt=600);q.lines([(400,268,1330,268)],INK,3);q.hand(420,254,pay,size=120,seed=seed,w=880)
    q.box(1370,180,q.W-70,280,INK,4);q.hand(1390,260,amt,size=100,seed=seed+1,w=380)
    q.lines([(70,400,q.W-300,400)],INK,3);q.hand(90,386,words,size=116,seed=seed+2,w=1370);q.text(q.W-280,398,'DOLLARS','Oswald',44,INK,'ls',wt=600)
    q.text(70,530,'MEMO','Oswald',34,INK,'ls',wt=600);q.lines([(180,538,800,538),(1000,538,q.W-70,538)],INK,3);q.hand(190,526,memo,size=96,seed=seed+3,w=600);q.hand(1040,526,sign,font='Yellowtail',size=112,seed=seed+4,w=700,rot=2)
def show(low):
    p=Page(2480,3508,(196,170,128),3403,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    p.text(120,220,'EVIDENCE','Oswald',190,INK,'ls',1200,wt=700);p.text(120,320,'CHEQUE FRAUD. AGENT HANRATTY. CHRISTMAS EVE, AT HIS DESK','CourierPrime-Bold',56,INK,'ls',2200)
    for i,(cy,rot,a) in enumerate(((700,-1.4,('Bank of the Front Room',TEAL,'0001','The Cook','2.00','Two dollars, and a very good story','starters','F. Taylor, co-pilot',21)),(1470,1.1,('First Class Trust and Loan',(150,60,50),'0002','The Cook','200.00','Two hundred, and nobody has called the bank','mains','Dr F. Conners',31)),(2240,-.8,('Riverbend Mutual, Probably',(60,90,60),'0003','The Cook','2,500,000','Two and a half million. Keep the change','dessert','F. Abagnale, lawyer',41)))):
        p.slip(1160,cy,1840,620,rot,(252,250,242),lambda q,a=a:cheque(q,*a),50+i)
        p.slip(2210,cy-150,300,190,5-3*i,(255,240,150),lambda q,i=i:(q.text(150,80,'EXHIBIT','Oswald',50,RD,'ms',wt=600),q.text(150,164,'ABC'[i],'Oswald',90,RD,'ms',wt=700)),60+i)
    p.hand(300,1110,'ink comes off on your thumb. so does the airline.',size=110,col=RD,seed=5,w=1500,rot=1);p.hand(300,1880,'he told them he was a doctor. they gave him a car park.',size=110,col=RD,seed=6,w=1700,rot=-.5);p.hand(300,2650,'three sides of the plate were licked clean',size=110,col=RD,seed=7,w=1500)
    p.photo(S('chase'),(0,0,1,1),900,506,640,3090,-2.5,1.05,border=24,tapes=((-.9,-1,-30),(.9,-1,30)))
    p.stamp('NOT REAL',1760,2900,-6,210);p.hand(1230,3180,'dinner was real. I had seconds.',size=130,seed=9,w=1130);p.hand(1230,3330,'C. Hanratty',font='Yellowtail',size=130,seed=11,w=800)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(24,24,CW-24,F-24,p.on((206,190,150)),4);p.cut(S(c['st']),face(c['f'],.82),370,450,250,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,1.08,credit=True)
    p.lines([(540,245,1120,245)],INK,3);p.text(560,312,c['n'],'DMSerifDisplay',62,NAVY,'ls',560)
    x=560
    for j,t in enumerate(c['was']):s=p.text(560,366+j*50,t,'CourierPrime-Regular',40,(110,110,116),'ls',540);w=width(t,'CourierPrime-Regular',s);p.strike([(550,356+j*50),(560+w*.5,350+j*50),(572+w,358+j*50)],RD,7)
    p.hand(560,376+len(c['was'])*50+30,c['now'],size=74,col=BIRO,seed=k+4,w=560);
def back(p,k,c):
    p.block(0,0,26,F,p.on(TEAL),0,1.,0);p.text(70,104,'If anyone asks, you are',"CourierPrime-Regular",40,INK,'ls');p.text(70,174,c['n'],'DMSerifDisplay',78,NAVY,'ls',1040)
    job(p,c,70,210,1040,56,'CourierPrime-Bold');p.hand(70,500,'say it like you mean it',size=78,col=RD,seed=k,w=800)
def invite(k):
    p=Page(IW,IH,(246,242,230),3440+k,amt=.4);p.CREDIT=SHORT
    p.block(0,0,IW,330,(30,96,170),0);p.text(70,150,'PASSENGER TICKET','Oswald',104,WHITE,'ls',940,wt=700);p.text(70,220,'AND BAGGAGE CHECK','Oswald',54,WHITE,'ls',900,wt=500,sp=4);p.text(1010,290,f'0 026 196{4+k}','CourierPrime-Bold',46,(255,206,70),'rs')
    for x0,y0,x1,y1,t in((60,370,1020,610,'NAME OF PASSENGER'),(60,630,530,790,'HOST'),(550,630,1020,790,'DEPARTS'),(60,810,530,960,'FROM'),(550,810,1020,960,'TO')):p.box(x0,y0,x1,y1,(30,96,170),4,6);p.text(x0+20,y0+44,t,'Oswald',32,(30,96,170),'ls',wt=600)
    p.text(90,930,'Your place','CourierPrime-Bold',54,INK,'ls',420);p.text(580,930,'Dinner, then the film','CourierPrime-Bold',54,INK,'ls',420)
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'][:2]+(min(1,CAST[k]['f'][2]*1.25),),960/600),60,1010,960,600,1.08)
    p.text(540,1700,'SEATED NEXT TO '+c_the(CAST[k]['n']).upper(),'Oswald',52,(30,96,170),'ms',940,wt=600)
    p.lines([(x,1740,x+16,1740) for x in range(0,1080,32)],INK,3);p.text(540,1810,'CATCH ME IF YOU CAN','Oswald',66,RD,'ms',900,wt=700,sp=4);p.text(540,1870,'Not good for cash. Neither is the cheque.','CourierPrime-Regular',38,INK,'ms',940);return p
c_the=lambda n:n.replace('The ','the ')
TABLE=(18,28,50);ORDER="shrimp cocktail|crab beignets|filet mignon|pots de creme|Manhattan"
META={'host': 'the captain of the first class cabin', 'door': ('Door sign: the departures board', 'A split flap departures board for the night, starters to film, with Carl just left, over a still of the airport terminal. Catch Me If You Can tonight.'), 'show': ('The three cheques', 'Three made up cheques paying the cook for dinner, taped down as evidence and marked up in red by the man chasing them'), 'place': ('Business card place cards', 'Six business cards with a photo, the old jobs crossed out, and a cover story on the back'), 'game': ('Bluff the expert', 'Pretend to be an expert in a job you have never done while the table quizzes you, then planes for the food'), 'whole': 'The Catch Me If You Can kit laid out flat: a departures board, three cheques in evidence, business card place cards, a bluff the expert game card and an airline ticket', 'inside': ['A departures board for the door', 'Three cheques for dinner, in evidence', 'A business card and a cover story for each guest', 'A bluff the expert card for the table', "An airline ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
