"""Back to the Future Part II (1989). Doc takes Marty and Jennifer to 2015 to save their kids, Biff steals a sports almanac and the time machine, and 1985 goes wrong.
Showpiece: the dinner edition of a sports almanac, every result filled in before it happens. Door: a 2015 hoverboard parking sign. Place: a pink hoverboard with the photo on the deck. Game: what year is it, 1955, 1985 or 2015. Invite: a 2015 fax."""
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
 'car':(19,),
 'rain':(22,),
 'cafe':(2,)
}
CREDIT="Back to the Future Part II (1989), Universal Pictures. Still via TMDB.";SHORT='Back to the Future Part II (1989). Still via TMDB.'
INK=(24,26,40);PINK=(236,72,140);DPINK=(170,36,96);CYAN=(40,180,210);NAVY=(22,34,74);LIME=(196,232,60);SILV=(206,210,216);CREAM=(246,244,236);ORNG=(244,124,32)
S=lambda i:f'b2-{i}'
CAST=[dict(n='Marty McFly',st='marty',crop=(0.28,0.32,0.56,0.82),g=1.05,job='Nobody calls you chicken tonight. If anyone dares you to do anything, count to ten out loud, then say no and smile.'),
 dict(n='Doc Brown',st='doc',crop=(0.43,0.02,0.71,0.52),g=1.1,job='You think in timelines. Draw one on a napkin at some point and explain what the table did wrong. Use the word heavy at least once.'),
 dict(n='Jennifer Parker',st='jen',crop=(0.03,0.12,0.31,0.62),g=1.05,job='You fell asleep for most of the trip. Pretend to nod off once during dinner, then wake up and ask what year it is.'),
 dict(n='Lorraine',st='lorraine',crop=(0.24,0.0,0.5,0.46),g=1.15,job='You are living in the wrong 1985 and you know it. Every time someone mentions money, sigh and look out the window.'),
 dict(n='The Hoverboard',st='board',crop=(0.33,0.36,0.74,0.92),g=1.05,job='You do not work on water. Keep away from every glass and jug on the table all night, and say why if anyone asks.'),
 dict(n='The Sports Almanac',st='book',crop=(0.24,0.34,0.56,0.86),g=1.1,job='You know how tonight ends. Write the winner of the game on a napkin, fold it, and open it after dessert.')]
stock=lambda k:CREAM
NAME=dict(x=620,y=250,w=500,s=104)
GSTOCK=[CREAM,(240,244,248)]
DISH=dict(x=110,y=(1720,1810),w=600,s=40)
FIELDS=dict(guest=dict(x=200,y=338,w=760,s=88,f='felt',rot=-1,col=[24,26,40]),host=dict(x=330,y=1500,w=560,s=70),day=dict(x=330,y=1610,w=320,s=70),time=dict(x=790,y=1610,w=200,s=70))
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
def door(low):
    p=Page(2480,3508,(250,250,250) if low else NAVY,701,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(150,150,2330,3358,SILV,40);p.box(190,190,2290,3318,p.on(INK,TONER),8,30)
    if not p.low:p.block(190,190,2290,620,CYAN,30)
    p.text(1240,420,'HOVERBOARD','Michroma',190,p.on(NAVY,TONER),'ms',1950)
    p.text(1240,570,'PARKING ONLY','Michroma',120,p.on(NAVY,TONER),'ms',1950)
    board(p,340,700,2140,980)
    p.photo(S('car'),(0,.0,1,1),1840,1036,1240,1680,1.2,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.text(1240,2420,'Dinner, a film and 2015','Michroma',84,p.on(DPINK,TONER),'ms',1900)
    for i,t in enumerate(('No boards over water. They do not work on water.','Leave your jacket on dry. It sorts itself out.','Pizza goes in the hydrator. Wait for it.','Back by 1985, or whenever the film ends.')):p.text(1240,2600+i*130,t,'BarlowCondensed-Medium',86,p.on(INK,TONER),'ms',1950)
    p.text(1240,3200,'HILL VALLEY TOWING WILL TAKE YOUR BOARD','Michroma',50,p.on(DPINK,TONER),'ms',1900)
    return p.out('door-black' if low else 'door')
RES=[('BEST DISH','won by the one with sauce'),('FIRST TO SPILL','a drink, early, left side'),('LONGEST STORY','told twice, nobody stops it'),('MOST SECONDS','by a long way'),('LAST TO LEAVE','the one who said early night'),('THE GAME','won on the last question'),('LOUDEST LAUGH','at a line nobody else got'),('BEST SEAT','taken before you arrived')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (234,226,206),703,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    if not p.low:p.block(120,120,2360,760,(196,40,44),12)
    p.box(120,120,2360,760,p.on(INK,TONER),6,12)
    p.text(1240,330,'SPORTS ALMANAC','Bevan',180,p.on((250,232,120),TONER),'ms',2100)
    p.text(1240,500,'THE DINNER EDITION','Oswald',100,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,660,'Every result tonight, written before it happens','BarlowCondensed-Medium',74,p.on(CREAM,TONER),'ms',2000)
    p.photo(S('book'),(.12,.18,.66,.92),900,640,700,1240,-2.5,1.1,border=22,tapes=((0,-1,4),))
    p.hand(1240,960,'Hide this before the film.',font='GochiHand',size=104,col=(30,40,120),seed=3,w=1050,rot=-2)
    p.hand(1260,1120,'Read it after dessert.',font='GochiHand',size=104,col=(30,40,120),seed=5,w=1050,rot=-1)
    p.hand(1300,1300,'If it all comes true,',font='GochiHand',size=92,col=(190,40,44),seed=7,w=1050,rot=-1)
    p.hand(1300,1420,'burn it.',font='GochiHand',size=92,col=(190,40,44),seed=9,w=1050,rot=-1)
    y0=1700;p.lines([(140,y0-30,2340,y0-30)],INK,6)
    p.text(160,y0+40,'EVENT','Oswald',58,INK,'ls',600,wt=600);p.text(900,y0+40,'RESULT','Oswald',58,INK,'ls',600,wt=600);p.text(2320,y0+40,'WINNER','Oswald',58,INK,'rs',600,wt=600)
    for i,(a,b) in enumerate(RES):
        y=y0+170+i*180;p.text(160,y,a,'Oswald',62,p.on((150,30,34),TONER),'ls',700,wt=600);p.text(900,y,b,'BarlowCondensed-Medium',66,INK,'ls',900)
        p.lines([(1880,y+14,2320,y+14)],(120,110,100),3)
        if i<7:p.lines([(140,y+70,2340,y+70)],(190,180,160),2)
    p.text(1240,3360,'Grown in one year, kept for fifty. Not for betting.','BarlowCondensed-Medium',56,INK,'ms',2100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    board(p,40,70,CW-40,F-70,(PINK,CYAN,LIME,ORNG,PINK,CYAN)[k],(DPINK,NAVY,(90,120,20),(150,70,10),DPINK,NAVY)[k],1)
    p.cut(S(c['st']),c['crop'],300,300,275,F//2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((275-152,F//2-152,275+152,F//2+152),outline=255,width=8),p.on(INK,TONER))
    if not p.low:p.block(470,330,CW-110,420,CREAM,12)
    p.text(500,395,c['n'].upper(),'Michroma',36,INK,'ls',CW-650)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,NAVY,0)
    p.text(60,86,'SENT FROM 2015','Michroma',44,p.on(CYAN,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',40,p.on(CREAM,TONER),'rs',420)
    job(p,c,60,210,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Do not tell anyone what year this came from.','BarlowCondensed-Medium',34,p.on(DPINK,TONER),'ls',1060)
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
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,170),2)
        for q in range(5):flux(p,960+q*120,DISH['y'][i]-14,30)
    p.box(90,1880,1570,2300,INK,4,12)
    p.text(130,1950,'ANSWERS, NO PEEKING','Oswald',36,c1,'ls',900,wt=600)
    p.text(1530,2250,'TURN UPSIDE DOWN FOR THE ANSWERS','Oswald',30,(120,120,130),'rs',900,wt=600)
    for i,(t,y) in enumerate(MO):p.text(1530-(i//6)*700,2190-(i%6)*44,f'{i+1}. {y}','CourierPrime-Regular',36,INK,'ls',600,rot=180)
IST=['marty','doc','jen','lorraine','board','book'];ICR=[(0.1,0.3,0.8,1),(0.25,0,1,0.75),(0,0.12,0.55,0.67),(0.1,0,0.55,0.45),(0.2,0.3,0.85,0.95),(0.15,0.1,0.8,0.75)];IG=[1.05,1.1,1.05,1.15,1.05,1.1]
def invite(k):
    p=Page(IW,IH,(238,236,226),740+k,tex='Paper006',amt=.5);p.CREDIT=SHORT
    p.block(60,60,1020,170,NAVY,6);p.text(80,135,'FAX  10/21/2015  4:29 PM','CourierPrime-Bold',40,p.on(CREAM,TONER),'ls',900)
    p.text(80,228,'FROM: THE FUTURE','CourierPrime-Bold',44,INK,'ls',900);p.text(80,340,'TO:','CourierPrime-Bold',44,INK,'ls',200)
    p.lines([(170,352,1000,352)],INK,3)
    p.text(80,430,'PAGES: 1 OF 1. URGENT','CourierPrime-Regular',38,INK,'ls',900)
    p.text(540,560,'Back to the','Michroma',58,DPINK,'ms',900);p.text(540,690,'Future Part II','Michroma',78,DPINK,'ms',940)
    p.text(540,760,'DINNER AND A FILM. YOU ARE INVITED','Oswald',40,INK,'ms',900,wt=600)
    p.photo(S(IST[k]),ICR[k],840,490,540,1070,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1390,'SEAT: '+CAST[k]['n'].upper(),'Oswald',38,NAVY,'ms',900,wt=600)
    for y,s in((1500,'HOST'),(1610,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',220);p.lines([(330,y+14,1000,y+14)],INK,3)
    p.text(540,1750,'Bring a jacket. It dries itself.','CourierPrime-Regular',38,INK,'ms',900)
    p.text(540,1840,'This fax will not self destruct. Wrong film.','CourierPrime-Regular',30,(110,110,120),'ms',900)
    return p
TABLE=(30,40,80);ORDER="pizza|lobster|fries|almanac|hoverboard|jell|milkshake"
META={'host':'the one who knows how tonight ends','door':('Door sign: hoverboard parking','A silver 2015 sign: hoverboard parking only, no boards over water, with the time machine in the rain. Back to the Future Part II tonight.'),'show':('The sports almanac, dinner edition','A sports almanac page with every result of the night filled in before it happens: best dish, first to spill, longest story, last to leave. Read it after dessert.'),'place':('Hoverboard place cards with a message from 2015','Six hoverboards with the photo on the deck and a secret job sent from 2015 on the back'),'game':('What year is it?','Twelve moments from the film. Circle 1955, 1985 or 2015 before it starts, tick them as they happen, then flux capacitors for the food'),'whole':'The Back to the Future Part II kit laid out flat: a hoverboard parking door sign, the sports almanac dinner edition, hoverboard place cards, a what year is it game card and a 2015 fax invite','inside':['A hoverboard parking sign for the door','The sports almanac, dinner edition','A hoverboard and a secret job for each guest','A what year is it card for each guest','A 2015 fax invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
