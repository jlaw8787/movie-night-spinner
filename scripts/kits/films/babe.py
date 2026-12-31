"""Babe (1995). A piglet raised by a sheepdog on a quiet farm learns to herd sheep by asking them nicely, and enters the big sheepdog trials.
Showpiece: the official trials score sheet with the course drawn on it. Door: the farmhouse window with everyone looking in. Place: the alarm clock. Game: ask nicely, the flock only moves when the shepherd says please. Invite: a fax from the new machine."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Babe (1995)";KEY='babe-1995';PRE='bb'
STILLS={'babe':(5,),'farmer':(13,),'fly':(0,),'flock':(20,),'goose':(18,),'pen':(14,),'finish':(23,),'post':(17,)
}
CREDIT="Babe (1995), Universal Pictures and Kennedy Miller. Still via TMDB.";SHORT='Babe (1995). Still via TMDB.'
INK=(30,26,20);GRASS=(80,130,60);ROSE=(220,130,140);BARN=(170,60,40);CREAM=(248,242,230);DARK=(36,46,30)
S=lambda i:f'bb-{i}'
WALL=(226,214,184);SKY=(150,190,204);TIN=(250,246,232);FIELD=(150,184,112);DFIELD=(104,146,78);OAK=(120,84,50);SHEET=(246,242,224);REDL=(196,50,40)
stock=lambda k:((150,190,204),(214,190,120),(170,196,150),(222,170,150),(180,176,206),(206,200,176))[k]
NAME=dict(x=610,y=270,w=480,s=116)
FIELDS=dict(guest=dict(x=330,y=464,w=680,s=140,f='felt',rot=-1,col=[30,26,20]),host=dict(x=330,y=610,w=640,s=96,col=[26,48,142]),day=dict(x=330,y=730,w=360,s=96,col=[26,48,142]),time=dict(x=740,y=730,w=250,s=96,col=[26,48,142]))
CAST=[dict(n='Babe',st='babe',f=(.5,.5,1.),job='You are polite to everyone. Say please and thank you more than anyone else tonight.'),
 dict(n='The Farmer',st='farmer',f=(.5,.46,.92),job='You say very little. Answer every question with as few words as possible.'),
 dict(n='Fly',st='fly',f=(.82,.32,.62),fi=(.85,.32,.56),job='You look after the little ones. Make sure the youngest guest gets served first.'),
 dict(n='The Flock',st='flock',f=(.66,.45,.62),job='You stick together. Copy whatever the person next to you orders.'),
 dict(n='The Barnyard',st='goose',f=(.76,.55,.86),job='You are always on the lookout. Warn everyone when the food is coming.'),
 dict(n='The Pen',st='pen',f=(.52,.5,.98),job='You like order. Gently round everyone back to the table after dessert.')]
GSTOCK=[CREAM,(238,240,222)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def sheep(p,x,y,s=1.):
    """a little sheep, for scores"""
    for dx,dy in((-12,-6),(0,-12),(12,-6),(-14,6),(0,8),(14,6)):p.draw(lambda d,dx=dx,dy=dy:d.ellipse((x+dx*s-9*s,y+dy*s-9*s,x+dx*s+9*s,y+dy*s+9*s),outline=255,width=2),INK,1.)
    p.draw(lambda d:d.ellipse((x+20*s,y-8*s,x+32*s,y+4*s),outline=255,width=3),INK,1.)
    p.lines([(x-10*s,y+14*s,x-10*s,y+24*s),(x+8*s,y+14*s,x+8*s,y+24*s)],INK,3)
CMDS=['Please stand up','Sit down','Please clap twice','Turn around','Please touch your nose','Wave','Please say baa','Hands on your head','Please wink','Stamp your feet']
def card(p,n):
    c1=(GRASS,BARN)[n];c2=(BARN,GRASS)[n]
    p.text(90,240,'Ask nicely','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'THE FLOCK ONLY MOVES FOR PLEASE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person is the shepherd. Everyone else is the flock. The shepherd calls out quick commands. Only do it if the shepherd says please. Move without a please, or miss a please, and you are out. The last sheep standing becomes the next shepherd.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'COMMANDS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CMDS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'ROUNDS WON','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SHEEP FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,146),2)
        for q in range(5):sheep(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'First one out does the dishes. Nicely.','BarlowCondensed-Medium',42,INK,'ls',1480)
def gingham(p,x0,y0,x1,y1,s,col):
    if p.low:return
    for i,x in enumerate(range(int(x0),int(x1),s)):
        if i%2==0:p.block(x,y0,min(x+s,x1),y1,col,0,.45,0)
    for i,y in enumerate(range(int(y0),int(y1),s)):
        if i%2==0:p.block(x0,y,x1,min(y+s,y1),col,0,.45,0)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else WALL,4601,low,amt=1.4,tex='Paper006');p.CREDIT=CREDIT;K=p.on(OAK)
    r=np.random.default_rng(4)
    if not low:
        for i in range(12):x=r.uniform(0,2480);y=r.uniform(0,3400);smudge(p,x,y,600,400,(170,150,110),i,.25)
    p.block(110,150,2370,1700,OAK,10,1.);wipe(p,180,220,2300,1430)
    p.bleed(S('goose'),(.04,0,1,1),190,230,2100,1240,1.08);p.box(190,230,2290,1470,K,16)
    p.block(60,1480,2420,1580,(146,104,64),6,1.);p.block(60,1580,2420,1620,(96,66,38),0,1.,4)
    def sign(q):
        q.box(34,34,q.W-34,q.H-34,q.on(BARN),12,30)
        for x in(80,q.W-80):
            for y in(80,q.H-80):q.cut_dot(x,y,16,(150,150,146),INK,4)
        q.text(q.W/2,250,'THE WAY THINGS ARE','Bevan',170,q.on(BARN),'ms',1900)
        for i,(a,b) in enumerate((('DOGS','Inside. Good dogs.'),('CATS','Inside. She insists.'),('DUCKS','Absolutely not. He knows why.'),('SHEEP','Only if asked nicely.'),('PIGS','Just this once.'))):
            y=430+i*172;q.text(150,y,a,'Bevan',110,q.on(DARK),'ls',520);q.text(700,y,b,'CoveredByYourGrace' if False else 'covered-by-your-grace',150,INK,'ls',1240);q.lines([(150,y+44,q.W-150,y+44)],q.on((196,186,156)),4)
    p.draw(lambda d:d.line([(700,1620),(700,1790)],fill=255,width=9),K);p.draw(lambda d:d.line([(1780,1620),(1780,1790)],fill=255,width=9),K)
    p.slip(1240,2380,2140,1270,-.8,TIN,sign,5)
    gingham(p,0,3120,2480,3508,76,BARN);p.block(200,3170,2280,3440,TIN,14,1.);p.box(200,3170,2280,3440,p.on(BARN),7,14);p.text(1240,3350,'BABE TONIGHT, WITH DINNER','Bevan',130,p.on(BARN),'ms',1960)
    return p.out('door-black' if low else 'door')
def woolly(p,x,y,s,flip=1):
    W=(250,248,238)
    for dx,dy,q in((-26,-6,24),(-8,-18,26),(14,-14,25),(26,2,22),(-18,12,24),(6,12,26)):p.cut_dot(x+dx*s*flip,y+dy*s,int(q*s),W,INK if p.low else (170,164,144),max(2,int(3*s)))
    if not p.low:p.draw(lambda d:d.ellipse((x-28*s,y-24*s,x+28*s,y+24*s),fill=255),W,1.)
    hx=x+44*s*flip;p.draw(lambda d:d.ellipse((hx-13*s,y-20*s,hx+13*s,y+8*s),fill=255),(54,48,42),1.);p.lines([(x-14*s,y+30*s,x-14*s,y+50*s),(x+14*s,y+30*s,x+14*s,y+50*s)],(54,48,42),max(3,int(7*s)))
def fence(p,x,y,w=150,h=90):
    W=p.on(WHITE);p.lines([(x,y+j*h/3,x+w,y+j*h/3) for j in range(1,4)]+[(x+i*w/3,y,x+i*w/3,y+h+16) for i in range(4)],W,9)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else SHEET,4603,low,amt=.7,folds=(1754,));p.CREDIT=CREDIT;G=p.on((50,92,44));R=p.on(REDL)
    p.box(60,60,2420,3448,G,10);p.box(84,84,2396,3424,G,3)
    p.text(1240,280,'GRAND CHALLENGE SHEEPDOG TRIALS','Bevan',140,G,'ms',2160);p.text(1240,370,'OFFICIAL SCORE SHEET. ONE DOG PER HANDLER, AS A RULE','Oswald',62,INK,'ms',2100,wt=600,sp=3)
    for i,(x,a,b,w) in enumerate(((140,'HANDLER','Mr Hoggett',760),(1010,'NAME OF DOG','Pig',420),(1690,'BREED','pig',560))):
        p.text(x,500,a,'Oswald',46,G,'ls',wt=600);p.hand(x+(260 if i==0 else 330 if i==1 else 180),506,b,size=150,seed=i+2,w=w-(330 if i==0 else 150 if i==1 else 220));p.lines([(x,536,x+w,536)],G,3)
    p.block(140,620,1500,2340,FIELD,26,1.,7)
    if not low:
        for i in range(9):
            if i%2:p.block(140,620+i*191,1500,min(2340,811+i*191),(162,194,122),0,.6,0)
        p.box(140,620,1500,2340,DFIELD,8,26)
    W=p.on(WHITE)
    T=[(1240,2180),(1330,1700),(1290,1380),(1255,1060),(1040,850),(640,800),(450,960),(572,1180),(604,1350),(780,1480),(980,1600),(760,1770),(500,1820),(395,1990),(405,2140)]
    t=np.linspace(0,len(T)-1,260);A=np.array(T,float);C=np.stack([blur(np.interp(t,range(len(T)),A[:,i]).astype(np.float32)[:,None],9)[:,0] for i in(0,1)],1);path(p,C,R,11,46)
    poly(p,[(1224,2090),(1258,2090),(1258,2250),(1224,2250)],REDL);p.draw(lambda d:d.ellipse((790,1560,1150,1840),outline=255,width=9),W)
    fence(p,400,1130,130);fence(p,640,1230,130);fence(p,1050,1010,130);fence(p,1330,1010,130);fence(p,250,2080,120);fence(p,440,2080,120)
    for i,(x,y) in enumerate(((560,730),(690,760),(470,800),(800,740),(620,850))):woolly(p,x,y,1.05,1 if i%2 else -1)
    f=lambda x,y,s,a='ls':p.text(x,y,s,'BarlowCondensed-Bold',58,p.on((30,56,24)),a)
    f(1200,2310,'POST','ms');f(900,710,'THE FLOCK');f(260,1290,'GATE 1');f(1200,960,'GATE 2');f(970,1720,'RING','ms');f(600,2170,'THE PEN')
    p.hand(790,2300,'no barking. not once',size=100,col=(170,30,30) if not low else TONER,a='m',seed=9,w=560)
    p.text(1960,700,'JUDGES','Bevan',90,G,'ms');J=('THE GATHER','THE GATES','THE RING','THE PEN','MANNERS')
    for i,t in enumerate(J):
        y=770+i*250;p.block(1580,y,2340,y+220,WHITE,10,1.,5);p.box(1580,y,2340,y+220,G,4,10);p.text(1610,y+130,t,'Oswald',54,INK,'ls',340,wt=600);p.text(2320,y+178,'100','AlfaSlabOne',170,R,'rs',360)
    p.stamp('PERFECT',1960,2170,-5,150,REDL)
    p.photo(S('finish'),(0,.02,1,1),1040,580,730,2790,-1.8,1.12,border=30,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.photo(S('post'),(.18,0,.94,1),740,550,1870,2750,2.2,1.05,border=30,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.hand(1860,3170,'rule book checked. nothing says no pigs',size=104,a='m',seed=14,w=980)
    p.block(110,3230,2370,3400,(50,92,44),0,1.);p.text(1240,3354,'"That\'ll do, pig. That\'ll do."','Bevan',118,p.on(CREAM),'ms',2100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    E=(70,60,50);M=((60,110,130),(170,110,30),(70,120,60),(176,76,56),(90,80,150),(120,100,60))[k]
    for s in(-1,1):
        x=300+s*128;p.draw(lambda d:d.pieslice((x-86,26,x+86,190),180+s*24,360+s*24,fill=255) if not p.low else d.arc((x-86,26,x+86,190),180+s*24,360+s*24,fill=255,width=6),M,1.);p.lines([(300+s*120,470,300+s*170,F-8)],p.on(E),22)
    p.lines([(300,40,300,96)],p.on(E),16);p.cut_dot(300,44,20,(200,196,186),INK,4)
    p.cut_dot(300,300,216,M if not p.low else WHITE,INK,7);p.cut_dot(300,300,190,CREAM,INK,4)
    p.lines([(300+186*np.sin(a),300-186*np.cos(a),300+168*np.sin(a),300-168*np.cos(a)) for a in np.linspace(0,2*np.pi,13)[:12]],INK,8)
    p.cut(S(c['st']),face(c['f'],1.),322,322,300,300,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.08))
    p.text(850,116,'RINGS FOR DINNER','Bevan',46,p.on(E),'ms',540);p.block(580,150,1120,330,TIN,16,1.);p.box(580,150,1120,330,p.on(M),7,16)
    p.text(850,418,c['n'],'Bevan',66,p.on((44,36,28)),'ms',540);p.text(850,474,'Do not let the duck near this clock','BarlowCondensed-Medium',42,p.on((44,36,28)),'ms',540);p.text(CW-24,F-16,SHORT,'CourierPrime-Regular',14,INK,'rs')
def back(p,k,c):
    gingham(p,0,0,CW,F,60,BARN) if not p.low else None;p.block(44,40,CW-44,F-40,TIN,10,1.,4);p.text(84,138,'Your job on the farm','Bevan',56,p.on(BARN),'ls',680);p.text(CW-84,138,c['n'],'BarlowCondensed-Bold',46,INK,'rs',320);p.lines([(84,166,CW-84,166)],p.on(BARN),5);job(p,c,84,200,1010,58,'BarlowCondensed-Medium',lead=1.24);p.text(84,472,'Tell nobody at the table, please.','BarlowCondensed-Medium',46,p.on((50,92,44)),'ls',1000)
def invite(k):
    p=Page(IW,IH,(246,244,238),4640+k,amt=.35);p.CREDIT=SHORT;K=(50,50,56)
    p.text(30,50,'01 JAN  07:0'+str(k+1)+'  FROM: THE FARM KITCHEN  PAGE 01 OF 01','CourierPrime-Bold',30,K,'ls',1020);p.lines([(0,74,IW,74)],K,3)
    p.block(60,130,1020,320,(40,40,46),0,1.);p.text(540,292,'FAX','ArchivoBlack',190,(246,244,238),'ms',900,sp=40)
    for y,s in((476,'TO'),(616,'FROM'),(736,'WHEN')):p.text(70,y,s,'CourierPrime-Bold',58,K,'ls');p.lines([(310,y+22,1010,y+22)],K,3)
    c=CAST[k];p.photo(S(c['st']),face(c.get('fi',c['f']),1.15),620,540,540,1150,(-1.6,1.4,-1.2,1.8,-1.5,1.2)[k],c.get('g',1.06),border=22,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    for i,t in enumerate(('PLEASE COME TO DINNER.','PLEASE BRING THE FLOCK.','THANK YOU. THAT WILL BE ALL.')):p.text(70,1520+i*76,t,'CourierPrime-Bold',58,K,'ls',940)
    p.lines([(0,1720,IW,1720)],K,3);p.text(540,1810,'BABE, AFTER DINNER','ArchivoBlack',66,K,'ms',940);p.text(540,1880,'We got a machine for Christmas. We are using it.','CourierPrime-Bold',36,K,'ms',960)
    if not p.low:p.lines([(0,y,IW,y) for y in(398,1392,1700)],(214,212,206),2)
    return p
TABLE=(40,54,34);ORDER="egg sandwiches|cheese|crudites|leek pie|cottage pie|apple crumble|malted shake";ORDER="egg sandwiches|cheese|crudites|leek pie|cottage pie|apple crumble|malted shake"
META={'host':'the farmer at the Hoggett farm','door':('Door sign: the way things are','The whole barnyard looking in through the farmhouse window from the film, over a tin sign saying who is allowed inside. Pigs, just this once.'),'show':('The trials score sheet','The official sheepdog trials score sheet with the course drawn on it, five perfect scores and a pig written in as the dog'),'place':('Alarm clock place cards','Six old alarm clocks with the photo in the dial, and a farm job on the back'),'game':('Ask nicely','The flock only moves when the shepherd says please, last sheep standing wins, then sheep for the food'),'whole':'The Babe kit laid out flat: a farmhouse window door sign, the trials score sheet, alarm clock place cards, an ask nicely game card and a fax invite','inside':['The farmhouse window for the door','The trials score sheet, five perfect scores','An alarm clock and a farm job for each guest','An ask nicely card for the table',"A very polite fax for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
