"""Back to the Future Part II (1989). Doc takes Marty and Jennifer to 2015 to save their kids, Biff steals a sports almanac and the time machine, and 1985 goes wrong.
Showpiece: a page of the sports almanac, pulled out of the fire just in time. Door: the skyway exit over a flying car in the rain. Place: a hoverboard with the photo on the front pad. Game: what year is it, 1955, 1985 or 2015. Invite: the fax, with better news this time."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Back to the Future Part II (1989)";KEY='back-to-the-future-part-ii-1989';PRE='b2'
STILLS={
 'marty':(23,),
 'doc':(12,),
 'jen':(8,),
 'lorraine':(16,),
 'board':(20,),
 'book':(14,),
 'rain':(22,)
}
CREDIT="Back to the Future Part II (1989), Universal Pictures. Still via TMDB.";SHORT='Back to the Future Part II (1989). Still via TMDB.'
INK=(24,26,40);PINK=(236,72,140);DPINK=(170,36,96);CYAN=(40,180,210);NAVY=(22,34,74);LIME=(196,232,60);SILV=(206,210,216);CREAM=(246,244,236);ORNG=(244,124,32)
S=lambda i:f'b2-{i}'
CAST=[dict(n='Marty McFly',st='marty',f=(.43,.62,.56),g=1.1,job='Nobody calls you chicken tonight. If anyone dares you to do anything, count to ten out loud, then say no and smile.'),
 dict(n='Doc Brown',st='doc',f=(.57,.3,.56),g=1.12,job='You think in timelines. Draw one on a napkin at some point and explain what the table did wrong. Use the word heavy at least once.'),
 dict(n='Jennifer Parker',st='jen',f=(.17,.4,.56),g=1.08,job='You fell asleep for most of the trip. Pretend to nod off once during dinner, then wake up and ask what year it is.'),
 dict(n='Lorraine',st='lorraine',f=(.36,.27,.52),g=1.2,job='You are living in the wrong 1985 and you know it. Every time someone mentions money, sigh and look out the window.'),
 dict(n='The Hoverboard',st='board',f=(.52,.46,.9),g=1.05,job='You do not work on water. Keep away from every glass and jug on the table all night, and say why if anyone asks.'),
 dict(n='The Sports Almanac',st='book',f=(.41,.4,.72),g=1.15,job='You know how tonight ends. Write the winner of the game on a napkin, fold it, and open it after dessert.')]
stock=lambda k:CREAM
NAME=dict(x=720,y=284,w=400,s=118,a='m',rot=-1)
GSTOCK=[CREAM,(240,244,248)]
DISH=dict(x=110,y=(1720,1810),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1370,w=720,s=112,f='felt',rot=-1,col=[24,26,40],a='m'),host=dict(x=350,y=1500,w=560,s=84),day=dict(x=350,y=1610,w=320,s=84),time=dict(x=720,y=1610,w=200,s=84))
def board(p,x0,y0,x1,y1,col=PINK,edge=DPINK,pads=2):
    """a hoverboard from above: a long pink deck, two round pads, a lime stripe"""
    h=y1-y0
    if not p.low:p.block(x0,y0,x1,y1,col,int(h/2))
    p.box(x0,y0,x1,y1,p.on(edge,TONER),6,int(h/2))
    for cx in(x0+h*.75,x1-h*.75)[:pads]:
        r=h*.32
        if not p.low:p.draw(lambda d,cx=cx:d.ellipse((cx-r,y0+h/2-r,cx+r,y0+h/2+r),fill=255),SILV,1.)
        p.draw(lambda d,cx=cx:d.ellipse((cx-r,y0+h/2-r,cx+r,y0+h/2+r),outline=255,width=5),p.on(INK,TONER))
    if not p.low and pads==2:p.block(x0+h*1.25,y0+h*.42,x1-h*1.25,y0+h*.58,LIME,4)
def flux(p,x,y,r=30,col=ORNG):
    """a Y of three glowing tubes, for scores"""
    A=[(x,y),(x-r*.9,y-r*.8),(x,y),(x+r*.9,y-r*.8),(x,y),(x,y+r)]
    p.draw(lambda d:d.ellipse((x-r*1.15,y-r*1.15,x+r*1.15,y+r*1.15),outline=255,width=4),INK)
    p.lines([(x,y,x-r*.75,y-r*.65),(x,y,x+r*.75,y-r*.65),(x,y,x,y+r*.9)],p.on(col,TONER),9)
def lamp(p,x,y):
    """a light over a road sign, and what it throws down"""
    p.block(x-60,y-26,x+60,y+16,(60,64,72),10,1.,5)
    if not p.low:p.draw(lambda d:d.polygon([(x-50,y+16),(x+50,y+16),(x+230,y+380),(x-230,y+380)],fill=255),(255,250,214),.28,46);p.draw(lambda d:d.ellipse((x-46,y+8,x+46,y+26),fill=255),(255,252,230),1.,4)
def sign(p,x0,y0,x1,y1,col):
    wipe(p,x0,y0,x1,y1);p.block(x0,y0,x1,y1,col,46,1.,9);p.box(x0+22,y0+22,x1-22,y1-22,p.on((246,250,246)),12,32)
def burnt(p,cx,cy,w,h,rot,paper,fn,seed=5,bite=()):
    """a page that has been in a fire: the edge eaten away, brown then black, one live ember line. bite: (x, y, r) holes"""
    q=Page(w,h,paper,seed,p.low,tex='Paper006',amt=.6);q.CREDIT=p.CREDIT;fn(q);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);e=np.minimum.reduce([xx,yy,w-1-xx,h-1-yy])
    for x,y,r in bite:e=np.minimum(e,np.hypot(xx-x,yy-y)-r)
    f=e+26*noise(h,w,170,seed)+16*noise(h,w,44,seed+1)+6*noise(h,w,12,seed+2)+2*noise(h,w,4,seed+3);A=np.clip(f-34,0,1)
    if p.low:
        c,_=cv2.findContours((A>.5).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE);I=q.C.copy();cv2.drawContours(I,c,-1,(40,40,40),8);p.place(np.clip(I,0,255),A,cx,cy,rot,0);return
    d=f-34;k=np.clip(d/46,0,1)[...,None];br=np.clip(d/190,0,1)[...,None];I=q.C*(br+(1-br)*np.array((.42,.62,.86),np.float32));I=I*k+(1-k)*np.array((16,16,20),np.float32);g=(np.exp(-((d-7)/5)**2)*np.clip(.6+.7*noise(h,w,60,seed+6),0,1.3))[...,None];I=I*(1-np.clip(g,0,1))+np.clip(g,0,1)*np.array((40,130,255),np.float32)
    p.place(np.clip(I,0,255),A,cx,cy,rot,.6,18)
def almanac(q):
    R=(176,30,34);N=(28,34,80)
    q.text(150,330,'SPORTS ALMANAC','AlfaSlabOne',196,q.on(R),'ls',1620);q.text(154,440,'1950 TO 2000. AND TONIGHT','Oswald',88,N,'ls',1100,wt=600);q.text(154,560,'Every result, printed before it happens','BarlowCondensed-Medium',82,INK,'ls',1150)
    q.photo(S('book'),face((.36,.4,.78),1.02),720,706,1640,830,3,1.18,border=26,tapes=((-.9,-.96,34),(.9,-.96,-34)))
    q.hand(190,730,'Marty. Burn this. Doc','GochiHand',120,N,-2,3,1000);q.hand(190,890,'I did! Then I read it','GochiHand',112,(190,40,30),-1,5,1000);q.hand(190,1020,'we win the trivia','GochiHand',112,(190,40,30),-1,6,1000)
    y0=1270;q.block(150,y0-96,2010,y0+20,N,6,1.);[q.text(x,y0-10,t,'Oswald',66,q.on((250,244,226)),a,wt=600) for x,t,a in((180,'EVENT','ls'),(800,'RESULT','ls'),(1980,'WINNER','rs'))]
    for i,(a,b) in enumerate(RES):
        y=y0+160+i*172
        if i%2 and not q.low:q.block(150,y-110,2010,y+58,(222,206,166),0,.8)
        q.text(180,y,a,'Oswald',66,q.on(R),'ls',590,wt=600);q.text(800,y,b,'BarlowCondensed-Medium',70,INK,'ls',740);q.lines([(1580,y+14,1980,y+14)],INK,4)
DECK=[((240,84,156),(196,232,60),(40,180,210)),((40,178,206),(250,206,40),(240,84,156)),((180,220,50),(240,84,156),(70,60,160)),((246,130,36),(40,180,210),(250,230,60)),((240,84,156),(70,60,160),(250,206,40)),((110,84,190),(196,232,60),(246,130,36))]
def deck(p,x0,y0,x1,y1,c,seed=1):
    """a hoverboard from above: loud graphics cut off at the edge of the deck"""
    r=(y1-y0)/2;w,h=int(x1-x0),int(y1-y0)
    if p.low:p.box(x0,y0,x1,y1,TONER,8,int(r));return
    im=Image.new('RGB',(w,h),c[0]);d=ImageDraw.Draw(im)
    for i,x in enumerate(range(-200,w+200,190)):
        d.polygon([(x,h),(x+h*.7,0),(x+h*.7+44,0),(x+44,h)],fill=c[1]);d.polygon([(x+74,h),(x+74+h*.7,0),(x+94+h*.7,0),(x+94,h)],fill=c[2])
    A=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(A).rounded_rectangle((0,0,w*2-1,h*2-1),int(h),fill=255);A=np.asarray(A.resize((w,h),Image.LANCZOS),np.float32)/255;I=np.asarray(im,np.float32)[...,::-1].copy()
    yy=np.linspace(0,1,h)[:,None,None];I*=1.08-.3*np.abs(yy-.42)**1.3*2;p.place(np.clip(I,0,255),A,(x0+x1)/2,(y0+y1)/2,0,.5,16);p.box(x0+5,y0+5,x1-5,y1-5,(40,30,60),8,int(r-5))
def pad(p,x,y,r):
    if p.low:p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=8),TONER);return
    for q,c in((r+10,(40,30,60)),(r,(214,218,226)),(r-16,(150,156,168))):p.draw(lambda d,q=q:d.ellipse((x-q,y-q,x+q,y+q),fill=255),c,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (26,28,42),701,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.bleed(S('rain'),(.08,.0,.8,1),0,1236,2480,1936,1.22,1.)
    if not low:
        grad(p,0,0,2480,1236,((0,(18,18,32)),(1,(70,70,92))));h=420;t=np.linspace(1,0,h)[:,None]**1.3*np.ones((1,2480),np.float32);p.paint(t.astype(np.float32),(70,70,92),1.,0,1236,False);p.C[3172:]=np.array((20,16,14),np.float32);t=np.linspace(0,1,300)[:,None]**1.5*np.ones((1,2480),np.float32)
        r=np.random.default_rng(3)
        for _ in range(420):x,y,l=r.uniform(0,2480),r.uniform(0,1400),r.uniform(30,130);p.draw(lambda d:d.line((x,y,x-l*.12,y+l),fill=255,width=3),(190,200,226),r.uniform(.12,.4),1)
    # the gantry
    for y in(300,1010):p.block(0,y,2480,y+34,(104,110,122),0,1.,5)
    if not low:[p.lines([(x,334,x+124,1010),(x+124,334,x,1010)],(84,90,102),12) for x in range(0,2480,248)]
    G=(12,104,70);sign(p,130,210,1560,1120,G);sign(p,1620,210,2350,1120,(24,60,130))
    T=(246,250,246);p.text(845,400,'HILL VALLEY SKYWAY','BarlowCondensed-Bold',132,p.on(T),'ms',1260);p.text(845,690,'DINNER','BarlowCondensed-Bold',330,p.on(T),'ms',1240);p.block(200,780,1490,1050,(250,206,40),20,1.,8);p.text(770,970,'NEXT EXIT','BarlowCondensed-Bold',200,INK,'ms',900)
    poly(p,[(1330,830),(1420,930),(1364,930),(1364,1010),(1296,1010),(1296,930),(1240,930)],INK,1.,8)
    p.text(1985,400,'BACK TO 1985','BarlowCondensed-Bold',150,p.on(T),'ms',600);p.text(1985,530,'the good one','BarlowCondensed-Medium',110,p.on(T),'ms',600);p.lines([(1700,590,2270,590)],p.on(T),8);p.text(1985,740,'AFTER','BarlowCondensed-Bold',150,p.on(T),'ms',600);p.text(1985,890,'DESSERT','BarlowCondensed-Bold',170,p.on(T),'ms',600);p.text(1985,1020,'roads not needed','BarlowCondensed-Medium',90,p.on(T),'ms',600)
    for x in(500,1190,1985):lamp(p,x,170)
    if not low:tone(p,np.ones((1,1),np.float32),0,0)
    p.text(1240,3296,'PLEASE FLY SAFELY','Michroma',120,p.on((130,226,240)),'ms',1900);p.text(1240,3430,'Back to the Future Part II tonight, with dinner','BarlowCondensed-Bold',108,p.on((250,206,40)),'ms',2100)
    return p.out('door-black' if low else 'door')
RES=[('BEST DISH','won by the one with sauce'),('FIRST TO SPILL','a drink, early, left side'),('LONGEST STORY','told twice, nobody stops it'),('MOST SECONDS','by a long way'),('LAST TO LEAVE','the one who said early night'),('THE GAME','won on the last question'),('LOUDEST LAUGH','at a line nobody else got'),('BEST SEAT','taken before you arrived')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (34,32,34),703,low,tex='Paper006',amt=1.1);p.CREDIT=CREDIT
    if not low:
        tone(p,(1+.22*noise(3508,2480,120,11)+.12*noise(3508,2480,18,12)).astype(np.float32));r=np.random.default_rng(8)
        p.draw(lambda d:d.ellipse((200,2500,2300,3900),fill=255),(210,70,16),.32,150)
        for _ in range(260):x,y,s=r.uniform(0,2480),r.uniform(0,3508),r.uniform(2,8);p.draw(lambda d:d.ellipse((x-s,y-s,x+s,y+s),fill=255),(255,int(r.uniform(90,190)),40),r.uniform(.4,1),2)
    burnt(p,1240,1500,2180,2860,-1.2,(238,226,196),almanac,705,bite=((2140,2800,260),(60,2860,190),(40,60,120)))
    def rc(q):
        q.text(380,110,'BLAST FROM THE PAST','Oswald',74,INK,'ms',680,wt=600);q.text(380,166,'Antiques. Hill Valley, 2015','CourierPrime-Regular',40,INK,'ms',680);q.lines([(40,196,720,196)],INK,4)
        for i,(a,b) in enumerate((('1 sports almanac','sold'),('1 dust jacket','extra'),('Advice','free'))):q.text(50,266+i*62,a,'CourierPrime-Bold',46,INK,'ls');q.text(710,266+i*62,b,'CourierPrime-Bold',46,INK,'rs')
        q.text(380,480,'No refunds on the past','CourierPrime-Regular',42,q.on((176,30,34)),'ms',680)
    p.slip(1900,3150,760,540,4,(232,240,250),rc,711)
    p.text(130,3290,'Fill in the winners after dessert','BarlowCondensed-Bold',104,p.on((255,190,90)),'ls',1300);p.text(130,3410,'Back to the Future Part II, with dinner','BarlowCondensed-Medium',78,p.on((240,232,214)),'ls',1300)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:grad(p,0,0,CW,F,((0,(120,190,232)),(1,(226,242,250))));[p.draw(lambda d,x=x,y=y,w=w:d.ellipse((x-w,y-w*.22,x+w,y+w*.22),fill=255),(255,255,255),.8,16) for x,y,w in((220,40,190),(960,30,240),(700,520,300))]
    deck(p,30,36,CW-30,F-36,DECK[k]);wipe(p,46,80,464,F-80)
    pad(p,258,F//2,204);p.cut(S(c['st']),crop(c,1.),368,368,258,F//2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    wipe(p,484,144,956,328);p.block(484,144,956,328,(252,250,242),30,1.,7);wipe(p,484,348,956,420);p.block(484,348,956,420,(40,30,60),30,1.,5);p.text(720,402,c['n'].upper(),'Michroma',40,p.on((255,255,255)),'ms',430)
    wipe(p,990,190,1120,360);pad(p,1054,F//2,62);p.draw(lambda d:d.ellipse((1054-22,F//2-22,1054+22,F//2+22),fill=255),p.on((40,30,60)),1.)
    p.text(CW-16,F-10,SHORT,'CourierPrime-Regular',13,p.on((60,80,100)),'rs')
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,(40,30,60),0)
    p.text(60,86,'SENT FROM 2015','Michroma',46,p.on((130,226,240)),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',42,p.on((255,255,255)),'rs',420)
    job(p,c,60,215,1060,50,'BarlowCondensed-Medium');p.text(60,505,'Do not tell anyone what year this came from','BarlowCondensed-Bold',38,p.on(DPINK,TONER),'ls',1060)
MO=[('Marty Junior gets arrested','2015'),('An old man hands a boy a book','1955'),('A tiny pizza grows in a box','2015'),('Biff is married to Lorraine','1985'),('A car chase through a tunnel','1955'),('A jacket dries itself','2015'),('A newspaper says Doc was put away','1985'),('A car hits a manure truck','1955'),('A shark film is on number 19','2015'),('Biff runs a casino','1985'),('A hoverboard chase ends in a pond','2015'),('A telegram arrives in the rain','1955')]
def card(p,n):
    c1=(DPINK,NAVY)[n];c2=(NAVY,DPINK)[n]
    p.text(90,240,'What year is it?','Michroma',112,c1,'ls',1480)
    p.text(90,360,'1955, 1985 OR 2015. FOR ANY NUMBER','Oswald',44,INK,'ls',1480,wt=600)
    p.para(90,440,'Before the film, circle a year for each moment. As it happens, tick it if you were right. A point for each tick. Most ticks picks the next film. Fewest washes up, by hand.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for x,t in zip((1090,1250,1410),('1955','1985','2015')):p.text(x,700,t,'Oswald',40,c1,'ms',150,wt=600)
    for i,(t,_) in enumerate(MO):
        y=780+i*72;p.text(90,y,t,'BarlowCondensed-Medium',40,INK,'ls',940)
        for x in(1090,1250,1410):p.draw(lambda d,x=x,y=y:d.ellipse((x-48,y-38,x+48,y+12),outline=255,width=3),(150,150,160))
        p.box(1500,y-34,1540,y+6,INK,3,4)
    p.text(90,1660,'FLUX CAPACITORS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,170),2)
        for q in range(5):flux(p,960+q*120,DISH['y'][i]-14,30)
    p.box(90,1880,1570,2300,INK,4,12)
    p.text(130,1950,'ANSWERS, NO PEEKING','Oswald',36,c1,'ls',900,wt=600)
    p.text(1530,2250,'TURN UPSIDE DOWN FOR THE ANSWERS','Oswald',30,(120,120,130),'rs',900,wt=600)
    for i,(t,y) in enumerate(MO):p.text(1530-(i//6)*700,2190-(i%6)*44,f'{i+1}. {y}','CourierPrime-Regular',36,INK,'ls',600,rot=180)
IST=['marty','doc','jen','lorraine','board','book'];ICR=[(0.1,0.3,0.8,1),(0.25,0,1,0.75),(0,0.12,0.55,0.67),(0.1,0,0.55,0.45),(0.2,0.3,0.85,0.95),(0.15,0.1,0.8,0.75)];IG=[1.05,1.1,1.05,1.15,1.05,1.1]
def invite(k):
    p=Page(IW,IH,(64,58,92),740+k,tex='Paper006',amt=.5);p.CREDIT=SHORT
    for x in range(-IH,IW,90):p.lines([(x,0,x+IH,IH)],(74,68,106),22)
    p.block(40,40,1040,250,(196,202,212),30,1.);tube(p,40,40,1040,250,.34,90);p.block(80,186,1000,214,(24,24,32),10,1.);p.text(90,128,'McFLY RESIDENCE. KITCHEN FAX','Michroma',34,(40,44,60),'ls',640)
    for i,c in enumerate(((240,70,70),(250,206,40),(70,210,120))):p.draw(lambda d,i=i:d.ellipse((846+i*52,92,878+i*52,124),fill=255),c,1.)
    def fax(q):
        q.text(40,46,'2015. URGENT. PAGE 1 OF 1. SENT TO EVERY FAX IN THE HOUSE','CourierPrime-Bold',30,INK,'ls',800)
        q.text(440,210,"YOU'RE",'ArchivoBlack',190,INK,'ms',800);q.text(440,372,'INVITED!!!','ArchivoBlack',190,INK,'ms',800)
    p.slip(540,1030,900,1640,0,(250,249,244),fax,750+k)
    if not p.low:shade(p,90,210,990,290,.0);tone(p,np.linspace(.62,1,70)[:,None].astype(np.float32)*np.ones((1,900),np.float32),90,214)
    p.block(80,186,1000,214,(24,24,32),10,1.)
    st=CAST[k];p.bleed(S(st['st']),crop(st,820/620,True),130,630,820,620,st['g'])
    p.lines([(130,1396,950,1396)],INK,4)
    for y,s in((1500,'HOST'),(1610,'WHEN')):p.text(130,y,s,'CourierPrime-Bold',50,INK,'ls',220);p.lines([(340,y+18,950,y+18)],INK,4)
    p.text(540,1710,'Seat held for '+the(CAST[k]['n']),'BarlowCondensed-Bold',54,(170,36,96),'ms',820);p.text(540,1786,'Back to the Future Part II, with dinner','BarlowCondensed-Medium',50,INK,'ms',820)
    return p
TABLE=(30,40,80);ORDER="pizza|lobster|fries|almanac|hoverboard|jell|milkshake"
META={'host':'the one who knows how tonight ends','door':('Door sign: the skyway exit','Green skyway signs over a flying car in the rain: dinner, next exit, please fly safely. Back to the Future Part II tonight.'),'show':('The sports almanac, out of the fire','A scorched page of the sports almanac with every result of the night printed before it happens: best dish, first to spill, longest story. Fill in the winners after dessert.'),'place':('Hoverboard place cards with a message from 2015','Six loud hoverboards with the photo on the front pad and a secret job sent from 2015 on the back'),'game':('What year is it?','Twelve moments from the film. Circle 1955, 1985 or 2015 before it starts, tick them as they happen, then flux capacitors for the food'),'whole':'The Back to the Future Part II kit laid out flat: a skyway exit door sign, a burnt page of the sports almanac, hoverboard place cards, a what year is it game card and a kitchen fax invite','inside':['A skyway exit sign for the door','The sports almanac, out of the fire','A hoverboard and a secret job for each guest','A what year is it card for each guest','A fax from 2015 for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
