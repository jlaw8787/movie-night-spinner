"""Tremors (1990). Two handymen in a tiny Nevada town find giant worms hunting under the ground.
Showpiece: Rhonda's seismograph chart, with six quiet stations and one that is not. Door: the Perfection town sign with the population crossed out. Place: a boulder to stand on. Game: feet up. Invite: a job docket from Val and Earl."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Tremors (1990)";KEY='tremors-1990';PRE='tr'
STILLS={'pair':(6,),'rhonda':(7,),'town':(26,),'worm':(18,),'run':(41,),'rock':(16,),'truck':(37,)
}
CREDIT="Tremors (1990), Universal Pictures. Still via TMDB.";SHORT='Tremors (1990). Still via TMDB.'
INK=(30,22,16);DUST=(196,150,96);RUST=(176,70,36);SKY=(60,110,160);CREAM=(244,236,222);DARK=(44,30,20)
S=lambda i:f'tr-{i}'
DUST=(204,164,112);RUST=(176,70,36);SKY=(60,110,160);CREAM=(246,240,226);DARK=(44,30,20);HAZE=(176,204,220);DIRT=(150,104,64)
CAST=[dict(n='Val',st='truck',f=(.6,.34,.66),job='You always have a plan to get out of town. Share one big idea for next weekend.'),
 dict(n='Earl',st='pair',f=(.8,.36,.72),job='You are the steady one. Calm everyone down if the table gets too loud.'),
 dict(n='Rhonda',st='rhonda',f=(.78,.17,.34),job='You are the scientist in town. Explain one dish like it is a big discovery.'),
 dict(n='The Town Sign',st='town',f=(.74,.5,.62),job='You are small but proud. Count how many people are at the table and announce the population.'),
 dict(n='The Worm',st='worm',f=(.5,.5,1),job='You are always hungry. Be the first to reach for seconds.'),
 dict(n='The Big Run',st='run',f=(.32,.42,.8),job='You keep everyone moving. Get the plates cleared fast after each course.')]
stock=lambda k:HAZE
NAME=dict(x=650,y=290,w=430,s=112)
FIELDS=dict(guest=dict(x=300,y=470,w=680,s=112,f='felt',rot=-1,col=[30,22,16]),host=dict(x=300,y=600,w=600,s=78),day=dict(x=300,y=730,w=340,s=78),time=dict(x=790,y=730,w=200,s=78))
GSTOCK=[CREAM,(238,226,206)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def rock(p,x,y,s=1.):
    """a little boulder, for scores"""
    P=[(x-24*s,y+18*s),(x-20*s,y-6*s),(x-6*s,y-20*s),(x+12*s,y-16*s),(x+24*s,y+2*s),(x+20*s,y+18*s)]
    p.lines([P[i]+P[(i+1)%len(P)] for i in range(len(P))],INK,3)
    p.lines([(x-6*s,y-4*s,x+6*s,y+2*s)],INK,2)
SAFE=['A chair','The couch','A footstool','The coffee table rung','Your own lap','A cushion','A bag','The chair legs','A shoe box','A big book']
def card(p,n):
    c1=(RUST,SKY)[n];c2=(SKY,RUST)[n]
    p.text(90,240,'Feet up!','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'WHEN THE GROUND RUMBLES, GET OFF IT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Pick a rumbler. At any moment during dinner, they quietly start drumming on the table. As soon as you notice, lift both feet off the floor and keep them up. The last person to lift their feet loses a point. The rumbler changes after every round, and everyone starts on ten points.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SAFE PLACES FOR YOUR FEET','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(SAFE):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS LEFT','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'ROCKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(170,156,140),2)
        for q in range(5):rock(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points left does the dishes, feet on the floor.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,DUST,3901,low,tex='Paper006',amt=.9);p.CREDIT=CREDIT
    for x in(520,1960):p.block(x-60,1500,x+60,2100,(112,82,56),0,1.)
    p.block(150,170,2330,1640,(250,246,232),16,1.);p.box(190,210,2290,1600,INK,12,8)
    p.draw(lambda d:[d.ellipse((x-24,y-24,x+24,y+24),fill=255) for x,y in((250,270),(2230,270),(250,1540),(2230,1540))],(120,110,96),.9)
    p.text(1240,500,'WELCOME TO','Oswald',150,INK,'ms',1800,wt=600,sp=12);p.text(1240,880,'PERFECTION','ArchivoBlack',330,INK,'ms',1960);p.text(1240,1040,'NEVADA','Oswald',120,INK,'ms',1200,wt=600,sp=40)
    p.text(360,1360,'POP.','ArchivoBlack',190,INK,'ls')
    for x,t in((960,'14'),(1290,'13'),(1620,'11')):p.text(x,1360,t,'ArchivoBlack',190,INK,'ls');p.strike([(x-30,1330),(x+120,1290),(x+290,1240)],RUST,24)
    p.hand(1960,1370,'us',font='PermanentMarker',size=230,col=RUST,rot=5,seed=4);p.hand(1240,1540,'plus dinner guests',font='PermanentMarker',size=130,col=RUST,seed=6,a='m')
    p.bleed(S('town'),(0,.12,1,1),0,2050,2480,1000,1.08)
    p.text(1240,3215,'Walk softly to the table. Something down there is hungry too.','BarlowCondensed-Medium',104,INK,'ms',2250);p.text(1240,3390,'TREMORS TONIGHT, WITH DINNER','Oswald',130,p.on((130,40,16)),'ms',2100,wt=600)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(240,243,228),3903,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT;GR=(172,206,180)
    if not p.low:
        p.lines([(x,430,x,2320) for x in range(120,2361,56)]+[(120,y,2360,y) for y in range(430,2321,54)],GR,2);p.lines([(x,430,x,2320) for x in range(120,2361,280)],GR,5)
    p.text(120,220,'SEISMOGRAPH','ArchivoBlack',170,INK,'ls',1500);p.text(124,310,'PERFECTION VALLEY. SEVEN STATIONS. PLEASE DO NOT TOUCH THE NEEDLES','Oswald',56,INK,'ls',1700,wt=500,sp=2);p.hand(2340,250,'Rhonda',size=170,seed=3,a='r');p.lines([(120,360,2360,360)],INK,8)
    r=np.random.default_rng(14);x=np.linspace(120,2360,2600)
    st=['THE HIGHWAY',"OLD FRED'S PLACE",'THE ROCKS','THE SCHOOL',"BURT'S BASEMENT",'THE ROAD OUT',"CHANG'S MARKET"];ev=[(300,60,70),(700,90,80),(0,1,0),(1130,80,60),(1500,90,96),(1250,60,50),(1980,150,205)]
    for i,(n,(cx,w,a)) in enumerate(zip(st,ev)):
        y=560+i*262;z=r.normal(0,1,2600);z=blur(z.astype(np.float32)[None],1.6)[0]*3.2;q=z*(4+a*np.exp(-((x-cx)/w)**2)*.52)
        p.draw(lambda d:d.line([(u,y+min(max(v,-190),190)) for u,v in zip(x,q)],fill=255,width=4),p.on((40,40,60)))
        tw=width(n,'CourierPrime-Bold',46);p.block(120,y-96,140+tw+20,y-40,(240,243,228),0,1.,0);p.text(130,y-52,n,'CourierPrime-Bold',46,INK,'ls')
    H=lambda x,y,t,s=104,rot=0,k=1,w=None:p.hand(x,y,t,size=s,col=RUST,rot=rot,seed=k,w=w)
    H(560,500,'a truck?',k=2);H(980,760,'not a truck',k=3);H(700,1040,'nothing. ever. stand here',k=4);H(1330,1290,'school is out',k=5);H(610,1560,'wrong basement, pal',k=6);H(1420,1820,'so much for leaving',k=7);H(740,2076,'DINNER TIME',s=150,k=8)
    p.photo(S('worm'),(0,0,1,1),1060,596,690,2790,-2.4,1.06,border=30,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('They hunt by sound.','They cannot get through rock.','They learn. Fast.','They are not on the menu.')):p.text(1370,2560+i*130,str(i+1),'ArchivoBlack',76,p.on(RUST),'ls');p.text(1460,2560+i*130,t,'BarlowCondensed-Medium',96,INK,'ls',880)
    p.hand(1370,3140,'so: feet up, forks quiet',size=138,seed=5,w=960)
    p.text(1240,3350,'IF THE NEEDLE JUMPS, GET ON THE TABLE. LEAVE ROOM FOR THE PLATES','Oswald',72,INK,'ms',2200,wt=600)
    return p.out('show-black' if low else 'show')
ROCK=[(.02,.72),(.0,.44),(.12,.16),(.34,.02),(.62,.0),(.86,.12),(1,.38),(.98,.7),(.84,.95),(.5,1),(.16,.95)]
def front(p,k,c):
    p.block(0,352,CW,F,DIRT,0,1.);r=np.random.default_rng(k)
    if not p.low:
        for _ in range(26):x=r.uniform(20,CW-20);y=r.uniform(380,F-20);poly(p,[(x+r.uniform(8,22)*np.cos(a),y+r.uniform(5,13)*np.sin(a)) for a in np.linspace(0,6,7)],(118,78,46),.8)
    e=lambda s:[(330+(x-.5)*s*1.1,272+(y-.5)*s) for x,y in ROCK]
    poly(p,e(478),(178,166,150),1.,8,INK);p.cut(S(c['st']),face(c['f'],1.1),462,420,330,272,lambda d,w,h:d.polygon([(x*w,y*h) for x,y in ROCK],fill=255),0,1.08);poly_=e(420);p.draw(lambda d:d.line(poly_+poly_[:1],fill=255,width=5,joint='curve'),INK)
    p.text(630,120,'STAY ON THE ROCK','ArchivoBlack',58,INK,'ls',500);p.block(630,160,1130,334,CREAM,8,1.);p.box(630,160,1130,334,INK,4,8);p.text(630,432,c['n'].upper(),'Oswald',62,p.on(CREAM),'ls',500,wt=600);p.text(630,494,'Resident of Perfection','BarlowCondensed-Medium',46,p.on(CREAM),'ls',500)
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.text(60,110,'YOUR TOWN JOB','ArchivoBlack',70,p.on(RUST),'ls',620);p.text(1120,110,c['n'],'Oswald',48,INK,'rs',400,wt=600);p.lines([(60,140,1120,140)],INK,6);job(p,c,60,180,1060,62,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Say it quietly. They hunt by sound.','BarlowCondensed-Medium',48,p.on(RUST),'ls',1060)
JOBS=[('garbage run','done'),('fix the fence','done'),('septic tank','never again'),('leave town for good','tomorrow'),('dinner and a film','tonight')]
def invite(k):
    p=Page(IW,IH,(250,232,150),3940+k,tex='Paper006',amt=.6);p.CREDIT=SHORT;B=(34,54,110)
    p.text(540,150,'VAL AND EARL','ArchivoBlack',124,B,'ms',900);p.text(540,222,'HANDYMEN. PERFECTION, NEVADA','Oswald',46,B,'ms',900,wt=600,sp=3);p.lines([(70,256,1010,256),(70,270,1010,270)],B,4);p.text(70,336,f'JOB {41+k}','CourierPrime-Bold',46,RUST,'ls')
    for y,s in((470,'FOR'),(600,'BOSS'),(730,'WHEN')):p.text(70,y,s,'Oswald',46,B,'ls',wt=600);p.lines([(290,y+18,1010,y+18)],B,3)
    p.lines([(70,y,1010,y) for y in range(800,1221,84)]+[(700,800,700,1220)],B,3)
    for i,(a,b) in enumerate(JOBS):p.hand(96,862+i*84,a,size=86,seed=i+k,w=590);p.hand(726,862+i*84,b,size=86,col=RUST,seed=i+k+7,w=270)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],700/440),700,440,540,1490,(1.4,-1.6,1.3,-1.4,1.5,-1.3)[k],1.08,border=20)
    p.text(540,1790,'Tremors. On the job with '+the(CAST[k]['n']),'BarlowCondensed-Medium',54,B,'ms',940);p.text(540,1862,'WALK SOFTLY','Oswald',52,RUST,'ms',900,wt=600,sp=8);return p
TABLE=(58,42,28);ORDER="spiced nuts|jerky|sirloin and sausages|franks and beans|dirt cups|bourbon iced tea"
META={'host':'the last sensible person in Perfection','door':('Door sign: the Perfection town sign','The painted sign for Perfection, Nevada, with the population crossed out and going down, over a still of the road into town'),'show':('The seismograph chart',"Rhonda's seismograph chart for seven spots around the valley, with her notes in red and the biggest shake at Chang's Market"),'place':('Boulder place cards','Six boulders with the photo in the rock, sitting safely above the dirt, and a town job on the back'),'game':('Feet up!','Lift your feet off the floor when someone starts the rumble, last one loses a point, then rocks for the food'),'whole':'The Tremors kit laid out flat: the Perfection town sign, the seismograph chart, boulder place cards, a feet up game card and a job docket from Val and Earl','inside':['The Perfection town sign for the door','The seismograph chart','A boulder to stand on and a town job for each guest','A feet up card for the table',"A handyman's job docket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
