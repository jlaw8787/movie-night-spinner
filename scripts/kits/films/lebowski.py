"""The Big Lebowski (1998). League night at Hollywood Star Lanes, and one missing rug.
Showpiece: the missing rug notice. Door: league rules. Place: bowling shirt name cards. Game: a ten frame score sheet. Invite: a lane booking."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='The Big Lebowski (1998)';KEY='the-big-lebowski-1998';PRE='leb'
CREDIT='The Big Lebowski (1998), PolyGram and Working Title. Still via TMDB.';SHORT='The Big Lebowski (1998). Still via TMDB.'
TEAL=(16,104,110);ORANGE=(222,92,34);CREAM=(247,234,206);BROWN=(74,40,28);MUST=(236,176,56)
S=lambda i:f'leb-{i}'
CAST=[dict(n='The Dude',st=18,crop=(.10,.0,.86,1),g=1.05,job='Take it easy all night. If anyone rushes you, tell them about your rug. The whole story, from the start.'),
 dict(n='Walter',st=74,crop=(.50,.05,1,1),g=1.1,job='There are rules. Call a foul on three people tonight, foot over the line or otherwise. Nobody gets to argue.'),
 dict(n='Donny',st=69,crop=(.27,.03,.62,.78),g=1.15,job='You always walk in halfway through. Ask what everyone is talking about, four times. Look sorry about it.'),
 dict(n='Maude',st=22,crop=(.20,.0,.80,.95),g=1.2,job='Dinner is art. Pick one dish and say something very serious about it. Do not blink.'),
 dict(n='The Jesus',st=39,crop=(.0,.0,1,1),g=1.15,job='Polish your spoon, slowly, before every course. Look somebody in the eye the whole time.'),
 dict(n='The Stranger',st=33,crop=(.10,.0,.92,1),g=1.0,job='You are telling this story. Stop the table twice and tell everyone what just happened, like it was long ago.')]
SHIRT=[MUST,(120,142,96),(196,72,56),(94,128,104),(128,72,140),(108,136,164)]
stock=lambda k:CREAM
NAME=dict(x=640,y=236,w=430,s=128)
GSTOCK=[(250,238,208),(206,228,224)]
DISH=dict(x=110,y=(2120,2214),w=870,s=46)
FIELDS=dict(guest=dict(x=232,y=1392,w=690,s=150,f='felt',rot=1.5,col=[26,25,30]),day=dict(x=232,y=1522,w=400,s=92),time=dict(x=760,y=1522,w=210,s=92),host=dict(x=232,y=1636,w=690,s=92))
def door(low):
    p=Page(2480,3508,CREAM,11,low);p.CREDIT=CREDIT
    p.bleed(S(13),(.0,.02,1,.98),0,0,2480,1500,1.08)
    p.block(0,1500,2480,2260,ORANGE,low=0);p.block(0,1500,2480,1530,TEAL,low=0);p.block(0,2230,2480,2260,TEAL,low=0)
    if not low:p.draw(lambda d:[star(d,x,y,r) for x,y,r in((250,1690,120),(2250,2070,130),(330,2110,62))],MUST)
    p.text(1240,1930,'League night','Yellowtail',470,p.on(WHITE),'ms',2060)
    p.text(1240,2192,'THE BIG LEBOWSKI TONIGHT, WITH DINNER','Oswald',104,p.on(WHITE),'ms',1700,600,3)
    y=2400;p.text(210,y,'HOUSE RULES','BowlbyOne',104,TEAL)
    R=(('1','Shoes off at the door. We have spares.'),('2','Foot over the line is a zero. No exceptions.'),('3','No rolling on a Saturday if your name is Walter.'),('4','Keep your drink off the rug. If there is a rug.'))
    for i,(n,t) in enumerate(R):
        yy=2570+i*190;p.block(210,yy,350,yy+140,TEAL,70);p.text(280,yy+72,n,'BowlbyOne',84,p.on(WHITE),'mm');p.text(410,yy+72,t,'Oswald',88,BROWN,'lm',1860,500)
    p.hand(1330,2500,'this is not a joke. W.S.',size=120,rot=2,seed=4,w=940)
    p.hand(1830,3440,'very un-Dude','WaitingfortheSunrise',88,PENCIL,3,8)
    p.lines([(210,3390,1700,3390)],TEAL,8);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(252,246,226),23,low,folds=(1740,));p.CREDIT=CREDIT
    p.hand(1240,452,'MISSING RUG','PermanentMarker',400,(24,24,28),1,2,2150,'m',bold=5)
    p.photo(S(70),(.0,.0,1,1),1700,930,1240,1068,-1.2,1.75,tapes=((-.97,-.95,42),(.97,-.95,-43)))
    p.photo(S(24),(.0,.0,1,1),760,430,1960,1880,3,1.5,border=30,tapes=((0,-1,90),))
    y=1680
    for a,t in (('LAST SEEN','On my floor, tying the whole room together.'),('TAKEN BY','One lady, red hair, straight fringe. Two guys. One of them hit me.'),('ALSO GONE','One car, green, some rust. Some tapes. One briefcase, not mine.')):
        p.text(190,y,a,'CourierPrime-Bold',60,TONER);y=p.para(190,y+74,t,'CourierPrime-Regular',56,1300,lead=1.28)+42
    p.text(190,y+16,'REWARD: YOU CAN STAY FOR DINNER','CourierPrime-Bold',66,TONER)
    p.hand(1560,2420,'somebody crossed a line',size=112,col=RED,rot=2,seed=3,w=840);p.hand(1560,2530,'league match still on. W.S.',size=112,col=RED,rot=2,seed=5,w=840)
    p.hand(210,2790,'what rug?','WaitingfortheSunrise',120,PENCIL,2,6);p.hand(800,2790,'Donny please',size=112,col=RED,rot=1,seed=7)
    # tear off tabs, two already gone
    top=2900;n=9;w=2480/n;gone=(3,6);p.lines([(0,top,2480,top)]+[(int(w*i),top,int(w*i),3508) for i in range(1,n)],(110,110,110),4)
    for i in range(n):
        cx=w*(i+.5)
        if i in gone:
            x0,x1=int(w*i)+1,int(w*(i+1));e=(top+22+16*noise(1,x1-x0,40,i)[0]+5*noise(1,x1-x0,6,i+4)[0]).astype(int);yy=np.arange(3508)[:,None];m=(yy>e[None]).astype(np.float32);q=p.C[:,x0:x1];sh=blur(m,5)*(1-m)*.0;q[:]=q*(1-m[...,None])+255*m[...,None]
            ed=((yy>e[None]-9)&(yy<=e[None])).astype(np.float32);q[:]=q*(1-ed[...,None]*(.6 if low else .10));continue
        p.text(cx-28,3484,'ONE RUG','CourierPrime-Bold',62,TONER,'lm',rot=90);p.text(cx+42,3484,'ask for the Dude','CourierPrime-Regular',46,TONER,'lm',rot=90)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.bleed(S(c['st']),c['crop'],0,0,560,F,c['g'])
    p.block(560,0,CW,F,SHIRT[k],low=0);p.block(560,0,574,F,TEAL,low=0)
    if p.low:p.lines([(566,0,566,F)],TONER,6)
    p.block(608,96,CW-48,276,WHITE,20,low=5);p.text(640,60,"TONIGHT'S BOWLER",'Oswald',34,p.on(WHITE),'lm',wt=600,sp=3)
    p.text(870,420,c['n'],'Yellowtail',150,p.on(WHITE),'ms',430)
    if not p.low:p.draw(lambda d:(star(d,1132,318,34),star(d,628,480,26)),WHITE)
    p.text(870,496,'HOLLYWOOD STAR LANES','Oswald',32,p.on(WHITE),'ms',wt=600,sp=4)
def back(p,k,c):
    p.block(0,0,CW,118,TEAL,low=0);p.text(56,62,"Tonight you're",'Yellowtail',72,p.on(WHITE),'lm');p.text(CW-56,64,c['n'].upper(),'BowlbyOne',68,p.on(MUST),'rm',640)
    if p.low:p.lines([(56,118,CW-56,118)],TONER,6)
    job(p,c,60,166,1060);p.text(60,500,'League business. Keep it off the scoreboard.','Oswald',34,ORANGE,'ls',wt=500)
# in no order on purpose, so the sheet never gives away what is next
FR=['A car catches fire','A ball gets licked','The wind changes','There is a marmot in the bath','The rug gets ruined','A small toe turns up','A gun comes out over a foul','The wrong car gets smashed','Somebody has the wrong Lebowski','A dream bowls through some dancers']
def card(p,n):
    p.block(0,0,GW,400,(ORANGE,TEAL)[n],low=0)
    if not p.low:p.draw(lambda d:(star(d,1470,190,130),star(d,1290,90,50),star(d,1310,318,40)),MUST)
    p.text(100,196,'Score sheet','Yellowtail',220,p.on(WHITE),'ls',1100);p.text(104,320,'THE BIG LEBOWSKI, TEN FRAMES','Oswald',66,p.on(WHITE),'ls',wt=600,sp=2)
    p.text(100,486,'BOWLER','Oswald',48,TONER,'ls',wt=600);p.lines([(290,490,1560,490)])
    p.para(100,524,'See one? Yell. First to yell: strike, 10. Yell within a minute: spare, 5. Miss it: gutter, nothing.','CourierPrime-Regular',42,1460)
    y=668;h=118
    for i,t in enumerate(FR):
        yy=y+i*h;p.block(100,yy,200,yy+h-14,TEAL if n==0 else ORANGE,low=5);p.text(150,yy+53,str(i+1),'BowlbyOne',58,p.on(WHITE),'mm');p.box(200,yy,1560,yy+h-14,TONER,4)
        p.text(230,yy+54,t,'Oswald',58,TONER,'lm',930,500);p.lines([(1230,yy,1230,yy+h-14),(1395,yy,1395,yy+h-14)],TONER,4);p.text(1312,yy+20,'MARK',"Oswald",24,TONER,'mm',wt=500);p.text(1477,yy+20,'SCORE',"Oswald",24,TONER,'mm',wt=500)
    y=1886;p.text(100,y+56,'TOTAL','BowlbyOne',72,TONER,'ls');p.box(420,y-20,760,y+84,TONER,6);p.text(800,y+18,'Top score picks the next film.','CourierPrime-Regular',40,TONER,'ls');p.text(800,y+68,'Bottom score rinses the glasses.','CourierPrime-Regular',40,TONER,'ls')
    p.lines([(100,1988,1560,1988)],TONER,8);p.text(1560,2024,'THE FOOD, OUT OF FIVE','Oswald',36,TONER,'rm',wt=600);rate(p,sys.modules[__name__],1530,128)
    p.lines([(100,2142,1560,2142),(100,2236,1560,2236)],TONER,3);p.text(GW/2,2322,'X for a strike, / for a spare. Dead heat? Walter decides.','CourierPrime-Regular',38,TONER,'ms')
IST=[45,40,6,22,43,33];ICR=[(.42,.0,1,1),(.45,.0,1,1),(.28,.0,.72,.9),(.1,0,.9,1),(.35,.0,1,1),(.0,.0,1,1)];IG=[1.35,1.1,1.25,1.2,1.05,1.]
INT=['wear the good dressing gown','watch the line','you will catch up','bring nothing beige','purple is fine','take the long way round']
def invite(k):
    p=Page(IW,IH,CREAM,60+k);p.CREDIT=SHORT;p.bleed(S(IST[k]),ICR[k],0,0,IW,1010,IG[k])
    p.block(0,1010,IW,1250,SHIRT[k]);p.block(0,1000,IW,1016,TEAL);p.draw(lambda d:(star(d,960,1120,80),star(d,870,1200,30)),WHITE)
    p.text(64,1182,"You're bowling",'Yellowtail',170,WHITE,'ls',780)
    for y,t in((1398,'BOWLER'),(1528,'WHEN'),(1642,'HOST')):p.text(64,y,t,'Oswald',34,BROWN,'ls',148,600);p.lines([(220,y+10,1016,y+10)],BROWN,3)
    p.text(64,1746,"TONIGHT YOU'RE",'Oswald',34,BROWN,'ls',wt=600);p.text(1016,1760,c_up(CAST[k]['n']),'BowlbyOne',84,TEAL,'rs',660)
    p.lines([(64,1786,1016,1786)],BROWN,3);p.hand(64,1864,'dinner and a movie. '+INT[k],size=70,rot=.5,seed=k,w=940);return p
c_up=str.upper
TABLE=(96, 58, 40);ORDER='double-double|brisket|wings|taquitos'
META={'host': 'lane one', 'door': ('Door sign: league night house rules', 'League night. Shoes off at the door. The Big Lebowski tonight, with dinner.'), 'show': ('The missing rug notice', 'A missing rug notice with two photos, scribbles in red pen and tear off tabs along the bottom'), 'place': ('Place cards with a secret job', 'Six bowling shirt name cards to cut and fold, a photo on the front and a secret job on the back'), 'game': ('Ten frame score sheets', 'A bowling score sheet for the film. Spot ten moments, add it up, score the food'), 'whole': 'The Big Lebowski kit laid out flat: the league night door sign, the missing rug notice, name cards, a score sheet and a phone invite', 'inside': ['A league night door sign with house rules', 'The missing rug notice, tear off tabs and all', 'A bowling shirt name card and a secret job for each guest', 'A ten frame score sheet each: see it first for a strike', 'A phone invite for each guest']}
if __name__=='__main__':run(sys.modules[__name__])
