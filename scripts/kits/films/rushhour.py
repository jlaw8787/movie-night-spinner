"""Rush Hour (1998). A Hong Kong inspector and a loudmouth LA detective are pushed together to find the consul's kidnapped daughter.
Showpiece: the FBI phone log of the ransom call, with the money counted out to scale. Door: the open top tour bus. Place: an exhibit label in blue and white porcelain. Game: LA or Hong Kong. Invite: a takeaway box from Chinatown."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Rush Hour (1998)";KEY='rush-hour-1998';PRE='rh'
STILLS={'lee':(10,),'carter':(12,),'tania':(8,),'soo':(18,),'bus':(16,),'flight':(14,),'dance':(24,),'pair':(26,)
}
CREDIT="Rush Hour (1998), New Line Cinema. Still via TMDB.";SHORT='Rush Hour (1998). Still via TMDB.'
INK=(22,20,22);RED=(200,32,36);DRED=(130,18,24);GOLD=(232,184,60);JADE=(20,120,100);CREAM=(250,244,228);BOARD=(24,26,30);AMBER=(250,196,60)
S=lambda i:f'rh-{i}'
GSTOCK=[CREAM,(246,240,222)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def dumpling(p,x,y,s=1.):
    """a dumpling, for scores"""
    if not p.low:p.draw(lambda d:d.chord((x-34*s,y-30*s,x+34*s,y+30*s),180,360,fill=255),CREAM,1.)
    p.draw(lambda d:d.chord((x-34*s,y-30*s,x+34*s,y+30*s),180,360,outline=255,width=3),INK)
    p.lines([(x-34*s,y,x+34*s,y)],INK,3)
    p.lines([(x+i*12*s,y-26*s,x+i*12*s+4*s,y-14*s) for i in(-2,-1,0,1,2)],INK,2)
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
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):dumpling(p,960+q*120,DISH['y'][i]-4,1.)
    p.box(90,2060,1570,2300,INK,4,12)
    p.text(130,2120,'ANSWERS, NO PEEKING','Oswald',34,c1,'ls',900,wt=600)
    p.text(1530,2280,'TURN UPSIDE DOWN FOR THE ANSWERS','Oswald',28,(120,120,120),'rs',900,wt=600)
    for i,(t,a) in enumerate(PL):p.text(1530-(i//6)*700,2236-(i%6)*30,f'{i+1}. {a}','CourierPrime-Regular',26,INK,'ls',600,rot=180)
COB=(28,62,150);PORC=(246,249,252);BUSR=(214,34,38);MANI=(232,214,168);BUCK=(92,134,92);SKY=(120,190,226)
stock=lambda k:PORC
NAME=dict(x=640,y=300,w=420,s=114)
FIELDS=dict(guest=dict(x=540,y=1270,w=560,s=116,f='felt',rot=-1,col=[22,20,22],a='m'),host=dict(x=470,y=1406,w=360,s=90,col=[26,48,142]),day=dict(x=470,y=1506,w=230,s=86,col=[26,48,142]),time=dict(x=720,y=1506,w=120,s=86,col=[26,48,142]))
CAST=[dict(n='Inspector Lee',st='lee',f=(.46,.27,.54),job='You are polite to a fault. Thank the cook for every dish with a small nod, and keep your elbows off the table all night.'),
 dict(n='Detective Carter',st='carter',f=(.42,.4,.66),job='You never stop talking. Tell one story tonight that goes on far too long, and do not let anyone hurry you to the end.'),
 dict(n='Tania Johnson',st='tania',f=(.55,.36,.72),job='You are the calm one. When the table argues about anything, settle it in one sentence and go back to your plate.'),
 dict(n='Soo Yung',st='soo',f=(.57,.62,.38),g=1.1,job='You are the reason everyone is here. Pick one person and teach them something tonight, even if it is how to hold chopsticks.'),
 dict(n='The Tour Bus',st='bus',f=(.52,.5,1.),job='You always take the long way round. When someone asks for the salt, pass it round the whole table before it reaches them.'),
 dict(n='The Flight Home',st='flight',f=(.55,.5,1.),g=1.1,job='You are the end of the night. When dessert is done, be the first to stand up and say what a great night it was.')]
def door(low):
    p=Page(2480,3508,(250,250,250) if low else SKY,1301,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    if not low:yy=np.linspace(0,1,3508)[:,None];tone(p,np.repeat((1.0+.22*yy),2480,1).astype(np.float32))
    for i,z in enumerate((250,)):p.text(1240,300,'HOLLYWOOD TOURS','BowlbyOne',z,p.on(BUSR),'ms',2200);p.text(1240,440,'BUY A TICKET. DO NOT JUMP ON','Oswald',104,INK,'ms',2100,wt=600)
    # the bus, back end on: open top rail, sign, window, lights
    if not low:p.draw(lambda d:d.rectangle((150,3270,2330,3400),fill=255),(20,30,40),.5,20)
    for x in(330,1870):p.block(x,3190,x+280,3430,(30,30,34),40,1.,8)
    for y in(560,):
        p.draw(lambda d:d.rounded_rectangle((190,y,2290,900),50,outline=255,width=26),p.on((206,212,218)))
        for x in range(470,2290,300):p.block(x,y+20,x+18,770,(206,212,218),0,1.,4)
    wipe(p,150,760,2330,3260);p.block(150,760,2330,3260,BUSR,70,1.,10)
    p.block(150,760,2330,830,(176,22,28),0,1.,0)
    wipe(p,290,900,2190,1200);p.block(290,900,2190,1200,(22,22,26),20,1.,8);p.text(1240,1095,'50  DINNER, THEN A FILM','BarlowCondensed-Bold',190,p.on((255,190,40)),'ms',1800)
    p.photo(S('bus'),(0,0,1,1),1700,1040,1240,1800,0,1.06,border=36)
    p.text(1240,2610,'RUSH HOUR','BowlbyOne',250,p.on((255,236,190)),'ms',1580);p.text(1240,2760,'TONIGHT. PLEASE STAY IN YOUR SEATS','Oswald',100,p.on((255,236,190)),'ms',1560,wt=600)
    for x in(230,2050):
        for i,c in enumerate(((255,180,40),(240,60,50),(250,250,244))):p.cut_dot(x+100,2560+i*210,74,c,(90,10,14) if not low else TONER,10)
    p.block(780,2900,1700,3120,(250,214,70),16,1.,8);p.text(1240,3060,'LEE N CARTER','BarlowCondensed-Bold',170,INK,'ms',840)
    return p.out('door-black' if low else 'door')
def bill(p,x,y,w,h,n,rot=0):
    def fn(q):
        q.box(7,7,q.W-7,q.H-7,(50,90,56),4);q.draw(lambda d:d.ellipse((q.W*.36,q.H*.14,q.W*.64,q.H*.86),outline=255,width=4),(50,90,56))
        for a,b,al in((.06,.3,'ls'),(.94,.3,'rs'),(.06,.9,'ls'),(.94,.9,'rs')):q.text(q.W*a,q.H*b,n,'Bevan',int(q.H*.22),(50,90,56),al)
        q.text(q.W/2,q.H*.63,n,'Bevan',int(q.H*.36),(50,90,56),'ms')
    p.slip(x,y,w,h,rot,(206,222,196),fn,int(x+y)%90+3)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else MANI,1303,low,tex='Paper001',amt=1.);p.CREDIT=CREDIT
    p.text(160,270,'PHONE LOG','SpecialElite',190,INK,'ls',1200);p.text(2320,190,'FBI. LOS ANGELES','Oswald',64,INK,'rs',800,wt=600);p.text(2320,270,'CONSULATE, LINE 1','Oswald',54,p.on((150,40,40)),'rs',800,wt=500);p.lines([(160,320,2320,320)],INK,9)
    for i,(a,b) in enumerate((('CALL FOR','the consul'),('PICKED UP BY','a detective nobody invited'),('ON THE LINE','Carter. He would not hang up'))):
        y=450+i*130;p.text(160,y,a,'SpecialElite',60,INK,'ls');p.hand(720,y+4,b,'ReenieBeanie',132,BIRO,0,i+2,1560);p.lines([(160,y+34,2320,y+34)],p.on((170,150,110)),3)
    p.text(160,880,'THEY WANT','SpecialElite',70,INK,'ls');p.text(1240,1170,'$50 MILLION','AlfaSlabOne',250,p.on(BUSR),'ms',1900)
    R=(('$20 million in','fifties','400,000 notes','$50',4),('$20 million in','twenties','1,000,000 notes','$20',10),('$10 million in','tens','1,000,000 notes','$10',10))
    for i,(a,b,c,n,k) in enumerate(R):
        y=1390+i*330;p.text(160,y,a,'SpecialElite',66,INK,'ls',620);p.text(160,y+104,b,'SpecialElite',112,p.on(BUSR),'ls',620);p.text(160,y+176,c,'CourierPrime-Bold',50,INK,'ls',620)
        for j in range(k):bill(p,930+j*130,y+30+(j%3-1)*7,300,150,n,(j*7%5-2)*1.3)
        p.lines([(160,y+216,2320,y+216)],p.on((170,150,110)),3)
    p.text(1040+4*130,1390+50,'one note drawn is','SpecialElite',44,INK,'ls',700);p.text(1040+4*130,1390+108,'100,000 to carry','SpecialElite',44,INK,'ls',700)
    p.photo(S('pair'),(.08,0,1,1),960,620,1780,2660,2.2,1.1,border=26,tapes=((-.93,-.95,34),(.93,-.95,-34)))
    p.text(160,2420,'HIS REPLY','SpecialElite',66,INK,'ls');p.hand(160,2570,'"You want any','PermanentMarker',132,INK,-2,20,1040);p.hand(160,2730,'fives with that?"','PermanentMarker',132,INK,-2,21,1040)
    p.hand(160,2920,'2.4 tonnes of cash.','ReenieBeanie',130,BIRO,0,22,1000);p.hand(160,3040,'Who is carrying it? Not me.','ReenieBeanie',130,BIRO,0,23,1050)
    p.lines([(160,3170,2320,3170)],INK,7);p.text(160,3290,'RUSH HOUR, WITH DINNER','Oswald',96,p.on(BUSR),'ls',1300,wt=600);p.text(160,3390,'DO NOT LET HIM ANSWER THE PHONE AGAIN','Oswald',58,INK,'ls',1300,wt=500)
    coffee(p,1960,3260,150,seed=4)
    return p.out('show-black' if low else 'show')
def scroll(p,x,y,s,f=1,col=COB,w=6):
    """a painted vine, the sort on a blue and white vase"""
    t=np.radians(np.linspace(0,540,70));r=np.linspace(56,6,70);path(p,[(x+f*s*a*np.cos(u),y+s*a*np.sin(u)) for u,a in zip(t,r)],col,w)
    for a,b,q in((70,-10,20),(92,26,-30),(64,56,-70)):
        A=np.radians(q);L=46*s;P=[];u=np.linspace(0,1,12)
        for v in u:P.append((v*L,np.sin(np.pi*v)*13*s))
        for v in u[::-1]:P.append((v*L,-np.sin(np.pi*v)*13*s))
        P=[(x+f*(s*a+c*np.cos(A)+d*np.sin(A)),y+s*b-c*np.sin(A)+d*np.cos(A)) for c,d in P];poly(p,P,col,.9,3)
def front(p,k,c):
    wipe(p,0,0,CW,F)
    if not p.low:yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);tone(p,(1.03-.10*((xx-CW*.42)/(CW*.6))**2).astype(np.float32))
    for y in(26,F-42):p.lines([(0,y,CW,y)],COB,9);p.lines([(0,y+16,CW,y+16)],COB,3)
    for i in range(10):scroll(p,76+i*116,92 if i<99 else 0,.56,1 if i%2 else -1,COB,4)
    p.cut(S(c['st']),crop(c,440/320),440,320,300,310,lambda d,w,h:d.rounded_rectangle((0,0,w,h),40,fill=255),0,c.get('g',1.06));p.draw(lambda d:d.rounded_rectangle((74,144,526,476),44,outline=255,width=8),p.on(COB))
    wipe(p,576,150,1120,486);p.block(590,166,1106,336,(255,253,246),4,1.,6);p.box(600,176,1096,326,p.on(COB),3,2)
    p.text(848,402,c['n'],'IMFellSC',62,p.on(COB),'ms',520);p.text(848,458,'PRICELESS. PLEASE DO NOT TOUCH','Oswald',36,p.on(BUSR),'ms',520,wt=600);p.text(CW-16,F-8,SHORT,'CourierPrime-Regular',12,INK,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(255,253,246),0,1.,0);p.block(0,0,CW,118,COB,0,1.,5);p.text(60,84,'About this piece','IMFellSC',72,p.on(WHITE),'ls',640);p.text(CW-60,82,c['n'],'IMFellSC',50,p.on(WHITE),'rs',440);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'The museum has not told anybody else.','IMFellSC',48,p.on(BUSR),'ls',1060)
def invite(k):
    p=Page(IW,IH,(36,30,34),1340+k,tex='Paper006',amt=.8);p.CREDIT=SHORT;c=CAST[k]
    path(p,[(150,420)]+[(x,y) for x,y in zip(np.linspace(150,930,40),420-330*np.sin(np.linspace(0,np.pi,40))**.6)]+[(930,420)],(176,180,186),12)
    p.draw(lambda d:d.polygon([(70,420),(1034,430),(930,1800),(190,1800)],fill=255),(0,0,0),.5,16)
    poly(p,[(150,330),(930,330),(1000,430),(80,430)],(226,220,208),1.);poly(p,[(260,250),(820,250),(930,330),(150,330)],(244,240,230),1.)
    poly(p,[(56,410),(1024,410),(906,1780),(174,1780)],(252,250,244),1.);path(p,[(56,410),(1024,410)],(214,206,190),6)
    p.text(540,312,'FOO CHOW','Bevan',60,RED,'ms',500)
    p.text(540,520,'TAKE OUT. EAT IN. BOTH','Oswald',50,RED,'ms',800,wt=600)
    p.photo(S(c['st']),crop(c,740/540,True),740,540,540,822,(1,-1,.8,-.8,1,-1)[k],c.get('g',1.06),border=18)
    p.text(540,1164,'ORDER FOR','Oswald',38,RED,'ms',wt=600);p.lines([(240,1296,840,1296)],INK,3)
    for y,s in((1404,'CHEF'),(1506,'READY')):p.text(250,y,s,'Oswald',44,RED,'ls',200,wt=600);p.lines([(450,y+18,834,y+18)],INK,3)
    p.text(540,1616,'Rush Hour, with dinner','Bevan',52,RED,'ms',620);p.text(540,1690,'FIVES ACCEPTED','Oswald',44,INK,'ms',560,wt=500);return p
TABLE=(150,28,32);ORDER="dumplings|spring|wings|chow fun|lemon|fortune|martini"
META={'host':'the consul who keeps everyone fed','door':('Door sign: the tour bus','The back of a red open top tour bus, with Lee and Carter on board in a still from the film'),'show':('The ransom phone log','The phone log of the ransom call, with fifty million dollars counted out in fifties, twenties and tens'),'place':('Porcelain exhibit place cards','Six blue and white porcelain labels with the photo, and what the museum knows on the back'),'game':('LA or Hong Kong?','Twelve places read out quick fire, the table shouts LA or Hong Kong, then dumplings for the food'),'whole':"The Rush Hour kit laid out flat: a tour bus door sign, the ransom phone log, porcelain place cards, an LA or Hong Kong game card and a takeaway box invite",'inside':['A tour bus for the door','The ransom phone log','A porcelain label and a secret job for each guest','An LA or Hong Kong card for the table',"A takeaway box for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
