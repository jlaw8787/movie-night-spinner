"""Rush Hour (1998). A Hong Kong inspector and a loudmouth LA detective are pushed together to find the consul's kidnapped daughter.
Showpiece: a Chinatown takeaway menu with the night's dishes. Door: a flight arrivals board. Place: a fortune slip. Game: LA or Hong Kong, twelve places, quick fire. Invite: a restaurant reservation card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Rush Hour (1998)";KEY='rush-hour-1998';PRE='rh'
STILLS={
 'pair':(26,),
 'talk':(13,),
 'tania':(17,),
 'car':(18,),
 'bus':(16,),
 'plane':(12,)
}
CREDIT="Rush Hour (1998), New Line Cinema. Still via TMDB.";SHORT='Rush Hour (1998). Still via TMDB.'
INK=(22,20,22);RED=(200,32,36);DRED=(130,18,24);GOLD=(232,184,60);JADE=(20,120,100);CREAM=(250,244,228);BOARD=(24,26,30);AMBER=(250,196,60)
S=lambda i:f'rh-{i}'
CAST=[dict(n='Inspector Lee',st='pair',crop=(0.56,0.0,0.98,1.0),g=1.05,job='You are polite to a fault. Thank the cook for every dish with a small nod, and keep your elbows off the table all night.'),
 dict(n='Detective Carter',st='talk',crop=(0.08,0.0,0.52,1.0),g=1.05,job='You never stop talking. Tell one story tonight that goes on far too long, and do not let anyone hurry you to the end.'),
 dict(n='Tania Johnson',st='tania',crop=(0.3,0.0,0.9,1.0),g=1.05,job='You are the calm one. When the table argues about anything, settle it in one sentence and go back to your plate.'),
 dict(n='Soo Yung',st='car',crop=(0.38,0.3,0.66,1.0),g=1.1,job='You are the reason everyone is here. Pick one person and teach them something tonight, even if it is how to hold chopsticks.'),
 dict(n='The Tour Bus',st='bus',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You always take the long way round. When someone asks for the salt, pass it round the whole table before it reaches them.'),
 dict(n='The Flight Home',st='plane',crop=(0.3,0.0,1.0,1.0),g=1.05,job='You are the end of the night. When dessert is done, be the first to stand up and say what a great night it was.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(246,240,222)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,20,22]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def dumpling(p,x,y,s=1.):
    """a dumpling, for scores"""
    if not p.low:p.draw(lambda d:d.chord((x-34*s,y-30*s,x+34*s,y+30*s),180,360,fill=255),CREAM,1.)
    p.draw(lambda d:d.chord((x-34*s,y-30*s,x+34*s,y+30*s),180,360,outline=255,width=3),INK)
    p.lines([(x-34*s,y,x+34*s,y)],INK,3)
    p.lines([(x+i*12*s,y-26*s,x+i*12*s+4*s,y-14*s) for i in(-2,-1,0,1,2)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,224,220),1301,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.block(120,160,2360,1460,BOARD,14);p.box(120,160,2360,1460,p.on(INK,TONER),8,14)
    p.text(1240,360,'ARRIVALS','Oswald',170,p.on(AMBER,TONER),'ms',2100,wt=600)
    p.lines([(200,440,2280,440)],p.on(AMBER,TONER),4)
    R=[('HONG KONG','RD 1998','LANDED'),('LOS ANGELES','RD 0718','ON TIME'),('CHINATOWN','TABLE 1','SEATING NOW'),('DESSERT','GATE 7','LATER')]
    for i,(a,b,c) in enumerate(R):
        y=600+i*220
        if not p.low:p.block(200,y-130,2280,y+50,(40,42,48),6)
        p.text(240,y,a,'CourierPrime-Bold',96,p.on(AMBER,TONER),'ls',1000);p.text(1020,y,b,'CourierPrime-Bold',96,p.on(CREAM,TONER),'ls',500);p.text(2240,y,c,'CourierPrime-Bold',76,p.on((120,220,140) if i<3 else CREAM,TONER),'rs',700)
    p.photo(S('plane'),(.0,.0,1,1),1500,960,1240,2120,1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2700,2240,3300,CREAM,6);p.box(240,2700,2240,3300,p.on(RED,TONER),6,6)
    p.text(1240,2860,'NOW BOARDING FOR DINNER','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Take your seat. Mind the chopsticks.','Rush Hour tonight, with dinner.')):p.text(1240,3030+i*140,t,'BarlowCondensed-Medium',96,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (250,242,226),1303,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,380,RED,0)
    p.text(1240,250,'FOO CHOW','Bevan',190,p.on(GOLD,TONER),'ms',2200)
    p.text(1240,500,'CHINATOWN, LOS ANGELES. TAKEAWAY AND DINE IN','Oswald',80,INK,'ms',2200,wt=600)
    p.lines([(140,560,2340,560)],p.on(RED,TONER),5)
    p.photo(S('pair'),(.2,0,1,1),1000,680,1780,1000,3,1.05,border=22,tapes=((0,-1,-4),))
    L=[('1','Shrimp and bamboo shoot dumplings'),('2','Consulate spring rolls'),('3','Five spice chicken wings'),('4','Beef chow fun'),('5','Lemon chicken'),('6','Ransom fortune cookies'),('7','Lychee and jasmine martini')]
    for i,(a,b) in enumerate(L):
        y=720+i*150;p.text(140,y,a,'Bevan',90,p.on(RED,TONER),'ls');p.text(260,y,b,'BarlowCondensed-Medium',72,INK,'ls',1000)
        p.lines([(260,y+30,1240,y+30)],(210,196,170),2)
    p.hand(1260,1720,'Ask for extra chilli oil. Trust me.',font='GochiHand',size=88,col=BIRO,seed=4,rot=-2,w=1080)
    p.block(140,1900,2340,2960,(240,232,214),8);p.box(140,1900,2340,2960,p.on(JADE,TONER),5,8)
    p.text(200,2020,'HOUSE RULES','Oswald',80,p.on(JADE,TONER),'ls',1800,wt=600)
    for i,t in enumerate(('Share everything. Nobody orders just for themselves.','Spin the lazy Susan slowly, please.','Last dumpling goes to whoever asks nicely.','Read your fortune out loud before you eat the cookie.')):
        y=2190+i*190;p.box(200,y-70,270,y,INK,4,6);p.text(320,y,t,'BarlowCondensed-Medium',72,INK,'ls',1960)
    p.hand(1240,3230,'Two cops, one table. Order up.',font='GochiHand',size=100,col=RED,seed=6,a='m',w=2100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,CREAM,0)
    p.box(26,26,CW-26,F-26,p.on(RED,TONER),5,4);p.box(42,42,CW-42,F-42,p.on(RED,TONER),2,2)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,120,'YOUR FORTUNE','Oswald',32,p.on(RED,TONER),'ls',600,wt=600)
    p.text(470,400,'LUCKY NUMBERS  '+'  '.join(str((k*7+i*11)%40+1) for i in range(5)),'CourierPrime-Bold',28,INK,'ls',660)
    p.text(470,450,c['n'],'BarlowCondensed-Bold',38,p.on(JADE,TONER),'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,RED,0)
    p.text(60,86,'Inside the cookie','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep it folded. Nobody else reads this.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
PL=[('The Star Ferry','HK'),('The Hollywood sign','LA'),('Victoria Peak','HK'),('Santa Monica Pier','LA'),('Venice Beach','LA'),('The Big Buddha on Lantau','HK'),('Dodger Stadium','LA'),('Temple Street Night Market','HK'),('Griffith Observatory','LA'),('Tsim Sha Tsui waterfront','HK'),('Rodeo Drive','LA'),('Ocean Park','HK')]
def card(p,n):
    c1=(RED,JADE)[n];c2=(JADE,RED)[n]
    p.text(90,240,'LA or Hong Kong?','Bevan',120,c1,'ls',1480)
    p.text(90,360,'QUICK FIRE. ONE PERSON READS, EVERYONE ELSE ANSWERS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Read each place out loud. Everyone shouts LA or Hong Kong straight away. First right answer gets a point. Wrong shouts lose one. Most points picks the next film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for x,t in zip((1250,1410),('LA','HK')):p.text(x,700,t,'Oswald',40,c1,'ms',150,wt=600)
    for i,(t,_) in enumerate(PL):
        y=780+i*72;p.text(90,y,f'{i+1}. {t}','BarlowCondensed-Medium',42,INK,'ls',1080)
        for x in(1250,1410):p.draw(lambda d,x=x,y=y:d.ellipse((x-40,y-38,x+40,y+10),outline=255,width=3),(150,150,150))
    p.text(90,1690,'DUMPLINGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):dumpling(p,960+q*120,DISH['y'][i]-4,1.)
    p.box(90,2060,1570,2300,INK,4,12)
    p.text(130,2120,'ANSWERS, NO PEEKING','Oswald',34,c1,'ls',900,wt=600)
    p.text(1530,2280,'TURN UPSIDE DOWN FOR THE ANSWERS','Oswald',28,(120,120,120),'rs',900,wt=600)
    for i,(t,a) in enumerate(PL):p.text(1530-(i//6)*700,2236-(i%6)*30,f'{i+1}. {a}','CourierPrime-Regular',26,INK,'ls',600,rot=180)
IST=['pair','talk','tania','car','bus','plane'];ICR=[(.5,0,1,1),(0,0,.6,1),(.25,0,.95,1),(.3,.25,.75,1),(.1,0,.9,1),(.2,0,1,1)];IG=[1.05,1.05,1.05,1.1,1.05,1.05]
def invite(k):
    p=Page(IW,IH,(248,242,226),1340+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,RED,0)
    p.text(540,130,'FOO CHOW','Bevan',90,GOLD,'ms',960)
    p.text(80,320,'RESERVATION','Oswald',64,INK,'ls',800,wt=600);p.text(1000,320,'NO. '+str(880+k),'CourierPrime-Bold',40,RED,'rs',300)
    p.text(80,460,'TABLE FOR','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'ORDER','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dumplings, chow fun and a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Seated with you tonight: '+CAST[k]['n'],'BarlowCondensed-Medium',42,JADE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Rush Hour, with dinner. Bring an appetite.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(150,28,32);ORDER="dumplings|spring|wings|chow fun|lemon|fortune|martini"
META={'host':'the consul who keeps everyone fed','door':('Door sign: flight arrivals','A flight arrivals board with Hong Kong landed and dinner seating now, over a still of Lee and Carter on the plane. Rush Hour tonight.'),'show':('The Foo Chow takeaway menu','A Chinatown takeaway menu with the night\'s seven dishes and the house rules for the table'),'place':('Fortune slip place cards','Six fortune slips with the photo, lucky numbers and a secret job inside the cookie on the back'),'game':('LA or Hong Kong?','Twelve places read out quick fire, the table shouts LA or Hong Kong, then dumplings for the food'),'whole':'The Rush Hour kit laid out flat: a flight arrivals door sign, the Foo Chow takeaway menu, fortune slip place cards, an LA or Hong Kong game card and a reservation card invite','inside':['A flight arrivals board for the door','The Foo Chow takeaway menu','A fortune slip and a secret job for each guest','An LA or Hong Kong card for the table','A reservation card for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
