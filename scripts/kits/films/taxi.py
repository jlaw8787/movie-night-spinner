"""Taxi Driver (1976). A lonely night shift cab driver drifts through 1970s New York, from the cab office to the all night coffee shops.
Showpiece: the trip sheet from one long night. Door: the roof light over a wet street. Place: a campaign bumper sticker. Game: where to, the driver asks yes or no questions to find the passenger's destination before the meter runs out. Invite: the rear view mirror and the meter."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Taxi Driver (1976)";KEY='taxi-driver-1976';PRE='tx'
STILLS={'travis':(40,),'betsy':(61,),'office':(54,),'cab':(90,),'night':(22,),'bar':(32,),'coffee':(56,),'window':(91,)
}
CREDIT="Taxi Driver (1976), Columbia Pictures. Still via TMDB.";SHORT='Taxi Driver (1976). Still via TMDB.'
INK=(22,20,18);YEL=(246,196,32);CHECK=(28,26,24);RED=(196,40,36);CREAM=(248,242,226);GREEN=(40,90,70);NEON=(236,70,110)
S=lambda i:f'tx-{i}'
FORM=(250,240,196);FL=(150,140,96);CRED=(206,40,46);CBL=(28,52,120)
stock=lambda k:WHITE
NAME=dict(x=480,y=236,w=640,s=150)
FIELDS=dict(guest=dict(x=540,y=1090,w=820,s=128,f='felt',rot=-1,col=[22,20,18],a='m'),host=dict(x=370,y=1440,w=590,s=90),day=dict(x=370,y=1560,w=320,s=90),time=dict(x=740,y=1560,w=220,s=90))
CAST=[dict(n='Travis',st='travis',f=(.36,.42,.82),job='You work the night shift and you notice everything. Tell the table one small thing you spotted on the way here tonight.'),
 dict(n='Betsy',st='betsy',f=(.8,.36,.68),job='You work on a campaign and you love a plan. Before dessert, get the whole table to agree on which film to watch next time.'),
 dict(n='The Cab Office',st='office',f=(.42,.5,.95),job='You hand out the shifts. Give each person one job at the table tonight, like water, bread or clearing, and keep a fair roster.'),
 dict(n='The Yellow Cab',st='cab',f=(.58,.36,.7),job='You take people where they need to go. Every time someone asks for a dish, carry it to them yourself, door to door.'),
 dict(n='The Night Shift',st='night',f=(.5,.5,.8),job='You never sleep. Be the last one eating, the last one talking and the last one to leave the table.'),
 dict(n='The Coffee Shop',st='betsy',f=(.47,.74,.5),job="You are always open. Keep everyone's cup or glass topped up all night, and never let one sit empty.")]
GSTOCK=[CREAM,(244,238,220)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def cup(p,x,y,s=1.):
    """a diner coffee cup, for scores"""
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-24*s,y-20*s,x+18*s,y+20*s),6,fill=255),CREAM,1.)
    p.draw(lambda d:d.rounded_rectangle((x-24*s,y-20*s,x+18*s,y+20*s),6,outline=255,width=3),INK)
    p.draw(lambda d:d.ellipse((x+12*s,y-10*s,x+32*s,y+10*s),outline=255,width=3),INK)
    p.lines([(x-34*s,y+24*s,x+28*s,y+24*s)],INK,3)
def checks(p,y,h=40):
    for i in range(0,2480,h):
        for r in(0,1):
            if (i//h+r)%2:p.block(i,y+r*h,i+h,y+r*h+h,CHECK,0)
IDEA=['The airport','A beach','A football stadium','A hospital','The zoo','A bakery','A cinema','A wedding','The post office','A mountain','A train station','Your favourite restaurant']
def card(p,n):
    c1=(RED,GREEN)[n];c2=(GREEN,RED)[n]
    p.text(90,240,'Where to?','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TAKE TURNS. ONE DRIVER, ONE PASSENGER','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The passenger secretly picks a place, from the list or anywhere they like. The driver asks yes or no questions to work out where they are going. Tick a box on the meter for each question. Get there in ten or fewer and the driver keeps the fare: a point for each box left. Swap seats and go again.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(IDEA):
        x=110+(i%2)*740;y=880+(i//2)*95
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'THE METER','Oswald',38,c1,'ls',600,wt=600)
    for r in range(2):
        for i in range(10):p.box(90+i*145,1490+r*95,200+i*145,1565+r*95,INK,3,6)
    p.text(90,1790,'COFFEE CUPS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):cup(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points pays the fare: clearing the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(12,12,16),4501,low,amt=.2);p.CREDIT=CREDIT
    p.bleed(S('bar'),(.42,0,.82,1),0,0,2480,3508,1.25)
    lw=p.low;p.low=False
    q=p.C[0:1700];q[:]=q*(np.r_[np.full(1300,.3),np.linspace(.3,1,400)][:,None,None])
    if not low:
        g=np.zeros((1700,2480),np.float32);g[420:1080,300:2180]=1;g=blur(g,150);p.C[0:1700]+=g[...,None]*np.array((40,130,190),np.float32)*.75
    p.block(230,1130,2250,1230,(40,38,36),18,1.);poly(p,[(330,1140),(2150,1140),(2040,430),(440,430)],(252,222,120),1.,10,(90,70,20))
    p.lines([(760,434,700,1138),(1720,434,1780,1138)],(90,70,20),14)
    p.text(1240,900,'ON DUTY','ArchivoBlack',300,(30,26,20),'ms',960);p.text(590,860,'OFF','ArchivoBlack',110,(150,120,50),'ms',240);p.text(1890,860,'OFF','ArchivoBlack',110,(150,120,50),'ms',240)
    for i in range(0,2480,80):
        for r in(0,1):p.block(i,2680+r*80,i+80,2760+r*80,(250,206,40) if (i//80+r)%2 else (24,22,20),0,1.)
    p.block(0,2840,2480,3340,YEL,0,1.);D=(24,22,20)
    p.text(1240,3020,'ANY TIME. ANY PLACE. ANY COURSE.','ArchivoBlack',130,D,'ms',2240);p.text(1240,3160,'Please do not slam the door. We just got the soup right.','BarlowCondensed-Bold',96,D,'ms',2200);p.text(1240,3290,'TAXI DRIVER TONIGHT, WITH DINNER','Oswald',100,(176,30,30),'ms',2200,wt=700);p.low=lw
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else FORM,4503,low,folds=(1754,),amt=.6);p.CREDIT=CREDIT
    p.text(130,270,'TRIP SHEET','AlfaSlabOne',190,INK,'ls',1300);p.text(130,360,'NIGHT LINE. SIX TO SIX. HAND IN WITH YOUR KEYS','Oswald',62,INK,'ls',1500,wt=600)
    p.text(2350,180,'No 1976','CourierPrime-Bold',84,p.on(RED),'rs')
    for x,w,s,t in((130,1050,'DRIVER','T. Bickle'),(1240,1110,'SLEEP LAST NIGHT','no')):p.text(x,500,s,'Oswald',46,INK,'ls',wt=600);q=width(s,'Oswald',46,600)+30;p.hand(x+q,500,t,size=125,col=BIRO,w=w-q,seed=len(t));p.lines([(x+q,520,x+w,520)],FL,4)
    C=[130,420,1010,1620,1890,2350]
    p.block(130,590,2350,690,INK,0,1.)
    for x,t in zip(C,('TIME','PICKED UP','DROPPED','FARE','NOTES')):p.text(x+20,664,t,'Oswald',58,p.on(FORM),'ls',wt=600)
    R=[('6.10','the garage','Times Square','2.35','rain'),('7.40','a man, a cello','Lincoln Center','3.10','cello paid'),('9.05','campaign HQ','the coffee shop','1.90','pie. she smiled'),('11.30','two sailors','the Bronx','8.75','sang all of it'),('1.15','nobody','nowhere','0.00','drove anyway'),('2.50','a senator','his hotel','3.45','talked a lot'),('4.20','a wedding','a second wedding','5.60','left the cake'),('5.55','me','home','0.00','not tired')]
    for i,r in enumerate(R):
        y=820+i*146;p.lines([(130,y+36,2350,y+36)],FL,3)
        for j,(x,t) in enumerate(zip(C,r)):p.hand(x+20,y,t,size=108,col=BIRO,seed=i*5+j,w=C[j+1]-x-40)
    p.lines([(x,690,x,2024) for x in C],FL,3);p.text(1590,2140,'TOTAL','Oswald',64,INK,'rs',wt=600);p.hand(1650,2140,'$25.15',size=140,col=BIRO,w=360,seed=9);p.box(1620,2040,2080,2170,INK,6)
    p.photo(S('window'),(.12,0,.86,1),1060,800,720,2760,-2.5,1.05,border=30,tapes=((-.9,-.97,-38),(.9,-.97,38)))
    p.hand(720,3300,'works every night. never says much',size=108,col=BIRO,a='m',seed=6,w=1100)
    def org(q):
        q.text(q.W/2,130,"ONE OF THESE DAYS",'ArchivoBlack',64,INK,'ms',820);q.text(q.W/2,220,"I'M GONNA GET",'ArchivoBlack',64,INK,'ms',820);q.text(q.W/2,370,'ORGANIZIZED','ArchivoBlack',110,q.on(RED),'ms',820)
    p.slip(1840,2520,920,470,3,WHITE,org,8)
    p.stamp('PAID',1590,3010,-8,170,RED);[p.strike([(2090+(112+j*7+7*np.sin(3*a+j))*np.cos(a),3020+(112+j*7+7*np.cos(2*a+j))*np.sin(a)) for a in np.linspace(j,j+5.7-j*.8,50)],(158,108,56),11-j*3) for j in(0,1,2)]
    p.text(1840,3260,'Coffee ring: the dispatcher.','CourierPrime-Bold',50,INK,'ms',900);p.text(1840,3330,'Everything else: the city.','CourierPrime-Bold',50,INK,'ms',900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    B=p.on(CBL);R=p.on(CRED)
    p.block(0,0,CW,56,CBL,0,1.,4);p.block(0,F-56,CW,F,CRED,0,1.,4)
    for i in range(20):p.draw(lambda d,i=i:star(d,40+i*58,28,20,5,.42),p.on(WHITE),1.)
    p.cut(S(c['st']),face(c['f'],.86),372,F-112,186,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,1.18);p.block(372,56,390,F-56,CRED,0,1.,3)
    p.lines([(470,262,1120,262)],B,6);p.text(795,402,'FOR DINNER','ArchivoBlack',120,B,'ms',650);p.text(470,458,c['n'],'BarlowCondensed-Bold',46,R,'ls',640)
    p.text(CW-20,F-66,SHORT,'CourierPrime-Regular',14,INK,'rs')
def back(p,k,c):
    B=p.on(CBL);p.block(0,0,CW,20,CRED,0,1.,3);p.text(60,122,'Your campaign promise','ArchivoBlack',54,B,'ls',700);p.text(1120,122,c['n'],'BarlowCondensed-Bold',46,INK,'rs',330);p.lines([(60,152,1120,152)],p.on(CRED),6);job(p,c,60,192,1060,58,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Off the record. Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(CRED),'ls',1060)
def invite(k):
    p=Page(IW,IH,(18,18,20),4540+k,amt=.25);p.CREDIT=SHORT
    a=p.still(S('night'),(.1,0,.75,.8),IW,900,1.35,3,.95,False);p.C[0:900]=blur(a.astype(np.float32),5)
    p.block(505,0,575,150,(34,34,36),0,1.);p.block(80,120,1000,740,(34,34,36),90,1.)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f'],1.58),856,556,540,430,lambda d,w,h:d.rounded_rectangle((0,0,w,h),130,fill=255),0,1.2)
    p.text(1000,790,CREDIT.replace(', Columbia Pictures',''),'CourierPrime-Regular',17,(220,220,214),'rs')
    p.block(0,850,IW,IH,(38,34,32),0,1.);p.block(70,920,1010,1190,FORM,10,1.);p.text(540,970,'PICK UP','Oswald',40,INK,'ms',wt=600,sp=6);p.lines([(120,1130,960,1130)],FL,4)
    for i in range(18):p.block(i*60,1230,i*60+60,1260,YEL if i%2 else (20,18,16),0,1.);p.block(i*60,1260,i*60+60,1290,(20,18,16) if i%2 else YEL,0,1.)
    p.block(70,1330,1010,1610,FORM,10,1.)
    for y,s in((1440,'HOST'),(1560,'WHEN')):p.text(110,y,s,'Oswald',58,INK,'ls',wt=600);p.lines([(350,y+22,970,y+22)],FL,4)
    p.block(70,1650,1010,1770,(8,8,8),10,1.);p.text(110,1740,'HIRED','Oswald',76,YEL,'ls',wt=600);p.text(970,1746,'$0.00','VT323',120,(255,90,60),'rs')
    p.text(540,1850,'TAXI DRIVER, AFTER DINNER','ArchivoBlack',56,YEL,'ms',940);return p
TABLE=(30,28,26);ORDER="fries|roast beef|breakfast|bread pudding|saltines|coffee"
META={'host':'the dispatcher who hands out the shifts','door':('Door sign: on duty','A glowing taxi roof light over a wet neon street from the film. Any time, any place, any course.'),'show':('The trip sheet','One long night on a trip sheet, eight fares in blue pen, with the driver at the window of his cab'),'place':('Campaign sticker place cards','Six red, white and blue bumper stickers with the photo, each guest running for dinner, and a campaign promise on the back'),'game':('Where to?',"The driver asks yes or no questions to find the passenger's secret destination before the ten box meter runs out, then coffee cups for the food"),'whole':'The Taxi Driver kit laid out flat: an on duty door sign, the trip sheet, campaign sticker place cards, a where to game card and a rear view mirror invite','inside':['A glowing roof light for the door','The trip sheet from one long night','A campaign sticker and a secret job for each guest','A where to card for the table',"The rear view mirror and the meter for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
