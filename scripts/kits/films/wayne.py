"""Wayne's World (1992). Two friends host a cable access show from a basement in Aurora, Illinois, until a slick producer buys it.
Showpiece: the show's running sheet. Door: the basement studio door, on air. Place: a VHS tape label. Game: categories with one letter. Invite: a TV listings page."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Wayne's World (1992)";KEY='wayne-s-world-1992';PRE='ww'
STILLS={
 'wayne':(10,),
 'garth':(14,),
 'cass':(13,),
 'glen':(26,),
 'car':(29,),
 'basement':(12,),
 'hockey':(23,),
 'cam':(28,),
 'close':(35,)
}
CREDIT="Wayne's World (1992), Paramount Pictures. Still via TMDB.";SHORT="Wayne's World (1992). Still via TMDB."
INK=(22,22,26);ORG=(238,118,32);RED=(206,36,40);BLUE=(40,80,170);NEWS=(240,236,224);HI=(252,232,90)
BARS=[(196,196,196),(206,196,30),(30,190,196),(40,176,60),(190,40,180),(206,36,40),(36,50,190)]
S=lambda i:f'ww-{i}'
CAST=[dict(n='Wayne Campbell',st='wayne',crop=(0.6,0.05,0.92,0.75),g=1.1,job='You host the show from a basement. Turn everything into a segment. Once tonight, say something nice, pause, then add the word not.'),
 dict(n='Garth Algar',st='garth',crop=(0.3,0.05,0.6,0.6),g=1.15,job='You are the shy one and you play drums. Drum on the table with two spoons when you are nervous. Agree with whatever the host says.'),
 dict(n='Cassandra Wong',st='cass',crop=(0.5,0.12,0.82,0.75),g=1.0,job='You sing and play bass in Crucial Taunt, and you are better than everyone here. Rate each guest\'s taste in music out of ten.'),
 dict(n='Benjamin Kane',st='cass',crop=(0.06,0.08,0.4,0.62),g=1.0,job='You are a slick TV producer. Offer to buy something from a guest, anything at all. Keep your sunglasses on inside, if you have them.'),
 dict(n='Glen',st='glen',crop=(0.24,0.08,0.46,0.5),g=1.0,job='You manage the donut shop and you take it very seriously. Hand out the dessert like a warning. Stare at anyone who takes two.'),
 dict(n='The Mirthmobile',st='car',crop=(0.0,0.1,1,0.95),g=1.25,job='You are a powder blue car with flames. When music comes on, you start headbanging, and the people either side of you have to join in.')]
stock=lambda k:(250,250,248)
NAME=dict(x=430,y=310,w=470,s=100)
GSTOCK=[(250,250,246),(244,246,250)]
DISH=dict(x=150,y=(960,1040),w=560,s=40)
FIELDS=dict(guest=dict(x=560,y=1412,w=640,s=92,f='felt',rot=-1,col=[22,22,26],a='m'),host=dict(x=330,y=1690,w=560,s=70),day=dict(x=330,y=1785,w=330,s=70),time=dict(x=790,y=1785,w=200,s=70))
def bars(p,x0,y0,x1,y1):
    w=(x1-x0)/7
    for i,c in enumerate(BARS):p.block(x0+i*w,y0,x0+(i+1)*w+1,y1,c,0,low=0)
    if p.low:p.box(x0,y0,x1,y1,TONER,4);p.lines([(x0+i*w,y0,x0+i*w,y1) for i in range(1,7)],TONER,3)
def donut(p,x,y,r):
    if not p.low:
        p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),fill=255),(214,160,92),1.)
        p.draw(lambda d:d.ellipse((x-r*.82,y-r*.82,x+r*.82,y+r*.82),fill=255),(232,120,166),1.)
        p.draw(lambda d:[d.line((x+r*.6*np.cos(a),y+r*.6*np.sin(a),x+r*.6*np.cos(a)+6,y+r*.6*np.sin(a)+3),fill=255,width=4) for a in np.linspace(0,6.2,9)],(250,250,250),1.)
    p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=4),d.ellipse((x-r*.3,y-r*.3,x+r*.3,y+r*.3),outline=255,width=4)],p.on((120,80,40),TONER))
    if not p.low:p.draw(lambda d:d.ellipse((x-r*.27,y-r*.27,x+r*.27,y+r*.27),fill=255),(250,250,246),1.)
def door(low):
    p=Page(2480,3508,(70,52,38) if not low else (250,250,250),711,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    if not p.low:
        for x in range(0,2480,124):p.lines([(x,0,x,3508)],(52,38,28),6)
    p.block(540,180,1940,620,(40,10,12),30);p.box(570,210,1910,590,p.on(RED,TONER),10,20)
    p.text(1240,500,'ON AIR','Bungee',260,p.on((255,70,60),TONER),'ms',1200,sp=16)
    p.block(160,720,2320,1080,(246,242,232),10);p.text(1240,880,'LIVE FROM THE BASEMENT','Bungee',112,INK,'ms',2000)
    p.text(1240,1010,'CABLE 10, AURORA, ILLINOIS. DINNER AND A FILM','BarlowCondensed-Bold',70,RED,'ms',2000)
    p.photo(S('basement'),(.0,.0,1,1),1800,1012,1240,1700,1.2,1.15,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.block(160,2340,2320,3100,(246,242,232),10)
    for i,t in enumerate(('Quiet on the stairs, we are taping.','Guitars welcome. No Stairway.','Snacks from the donut shop. Be nice to Glen.','Party on.')):p.text(1240,2490+i*160,t,'BarlowCondensed-Medium',100,INK,'ms',2000)
    bars(p,160,3180,2320,3300)
    p.text(1240,3440,'WAYNE\'S WORLD TONIGHT, WITH DINNER','Bungee',84,p.on((246,242,232),TONER),'ms',2160)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(42,46,56) if not low else (250,250,250),713,low,tex='Paper006',amt=.45);p.CREDIT=CREDIT
    def sheet(q):
        bars(q,0,0,2100,70)
        q.text(70,210,'RUNNING SHEET','Bungee',120,INK,'ls',1300);q.text(2030,210,'EP. 1','Bungee',90,RED,'rs',400)
        q.text(70,290,'WAYNE\'S WORLD. CABLE 10, AURORA, ILLINOIS. LIVE FROM THE BASEMENT. TAPE AT 7.','BarlowCondensed-Bold',48,INK,'ls',1960)
        X=[70,300,1000,1440];q.lines([(60,330,2040,330),(60,410,2040,410)],INK,5)
        for x,t in zip(X,('TIME','SEGMENT','WHO','NOTES')):q.text(x,385,t,'BarlowCondensed-Bold',46,RED,'ls')
        R=[('00:00','Opening','Wayne and Garth','big smiles. excellent.'),('00:02','Theme','everyone, air guitar','no real guitars yet'),('00:05','Get a load of this guy cam','Garth on camera','find a guy'),('00:09','Extreme close-up','Wayne','do not sneeze'),('00:12','Sponsor interview','Noah Vanderhoff','be nice. seriously.'),('00:16','Drum solo','Garth','short one'),('00:20','Viewer phone-ins','the phone','if it rings'),('00:24','Sign off','Wayne and Garth','party on')]
        for i,(a,b,c,dn) in enumerate(R):
            y=410+(i+1)*118;q.lines([(60,y,2040,y)],(170,170,170),3)
            q.text(X[0],y-38,a,'VT323',62,INK,'ls');q.text(X[1],y-38,b,'BarlowCondensed-Bold',52,INK,'ls',680);q.text(X[2],y-38,c,'BarlowCondensed-Medium',50,INK,'ls',420)
            q.hand(X[3],y-30,dn,font='PermanentMarker',size=54,col=BIRO,seed=i,w=580,rot=(-1,1,-1.5,.5,-1,1,-.5,1)[i])
        q.lines([(x,330,x,410+8*118) for x in(285,985,1425)],(170,170,170),3)
        q.hand(70,1520,'mum says keep it down after ten.',font='PermanentMarker',size=60,col=RED,seed=20,w=1100,rot=-1)
        q.hand(70,1620,'crucial taunt at the gasworks, friday.',font='PermanentMarker',size=60,col=BIRO,seed=21,w=1100,rot=.5)
        q.hand(70,1720,'snacks: donuts. ask glen nicely.',font='PermanentMarker',size=60,col=BIRO,seed=22,w=1100,rot=-.5)
        q.stamp('ON AIR',1720,1640,-6,110,RED)
    p.slip(1240,1140,2100,1820,-1.2,(250,250,246),sheet,71)
    p.photo(S('cam'),(.15,.1,.75,.85),900,700,700,2700,-3,1.1,border=20,tapes=((0,-1,90),))
    p.photo(S('close'),(.3,.05,1,.95),900,700,1760,2760,2.5,1.05,border=20,tapes=((0,-1,85),))
    p.hand(1240,3360,'extreme close-up. extreme.',font='PermanentMarker',size=80,col=p.on((246,242,232),TONER),seed=9,w=1600,a='m',rot=-1)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.block(40,60,CW-40,F-60,(28,28,32),18)
    if p.low:p.box(40,60,CW-40,F-60,TONER,5,18)
    p.block(100,100,CW-100,F-100,(250,250,246),6,low=0)
    if p.low:p.box(100,100,CW-100,F-100,TONER,3,6)
    bars(p,100,100,CW-100,150)
    p.photo(S(c['st']),c['crop'],230,230,240,290,-2,c['g'],border=8,credit=False)
    p.lines([(430,340,CW-200,340)],INK,3)
    p.text(430,395,'EP. '+str(k+1)+'. '+c['n'].upper(),'Bungee',30,RED,'ls',480)
    p.text(CW-130,240,'SP','Bungee',44,INK,'rs');p.text(CW-130,300,'T-120','VT323',48,INK,'rs');p.text(CW-130,410,'VHS','Bungee',36,(120,120,120),'rs')
def back(p,k,c):
    bars(p,60,40,CW-60,70)
    p.text(60,150,'TONIGHT\'S SEGMENT','Bungee',54,RED,'ls',700);p.text(CW-60,145,c['n'],'BarlowCondensed-Bold',42,INK,'rs',380)
    p.lines([(60,175,CW-60,175)],INK,4)
    job(p,c,60,245,1060,48,'BarlowCondensed-Medium');p.text(60,510,'Keep it secret. Be kind, rewind.','BarlowCondensed-Bold',34,BLUE,'ls',1060)
CATS=['A band','A snack','Something in a basement','A car','A word for excellent','Something on TV']
LET=['BCS','MPD']
def card(p,n):
    c1=(RED,BLUE)[n]
    bars(p,90,60,1570,130)
    p.block(90,130,1570,370,(22,22,26),0)
    p.text(830,290,'CATEGORIES','Bungee',150,p.on((250,250,246),TONER),'ms',1400,sp=6)
    p.text(830,350,'CABLE 10. LIVE FROM THE BASEMENT','VT323',52,p.on(HI,TONER),'ms',1400)
    p.para(90,450,'Three rounds, one letter a round. Set a timer for two minutes and write one answer for each category starting with that letter. Read them out. Any answer someone else also wrote gets crossed out. One point for each one left. Most points picks the film.','BarlowCondensed-Medium',46,1480,INK,1.3)
    p.box(90,820,1570,1090,INK,4,0)
    p.block(90,820,120,1090,c1,0,low=0)
    p.text(150,885,'COMMERCIAL BREAK. DONUTS FOR THE FOOD, OUT OF FIVE','Bungee',34,c1,'ls',1380)
    for i in(0,1):
        for q in range(5):donut(p,900+q*130,DISH['y'][i]-14,32)
    gx,gy,LW,C,RH=90,1170,560,306,138
    for j,l in enumerate(LET[n%2]):
        x=gx+LW+j*C;p.block(x+8,gy,x+C-8,gy+90,c1,10);p.text(x+C/2,gy+72,'ROUND '+str(j+1)+'. '+l,'Bungee',40,p.on((250,250,246),TONER),'ms',C-30)
    for i,t in enumerate(CATS):
        y=gy+110+i*RH;p.text(gx,y+85,t,'BarlowCondensed-Bold',46,INK,'ls',LW-30)
        for j in range(3):x=gx+LW+j*C;p.box(x+8,y+8,x+C-8,y+RH-8,INK,3,6)
    y=gy+110+6*RH+10;p.text(gx,y+80,'POINTS','Bungee',44,c1,'ls')
    for j in range(3):x=gx+LW+j*C;p.box(x+8,y+8,x+C-8,y+RH-8,INK,6,6)
    p.text(830,2330,'Same answer as someone else? Not.','BarlowCondensed-Medium',40,(110,110,110),'ms',1480)
IST=['basement','hockey','car','cass','glen','cam'];ICR=[(.0,.0,1,1)]*6;IG=[1.15,1.0,1.3,1.0,1.0,1.05]
INT=['live from the basement','game on','bring something to headbang to','music by crucial taunt','donuts provided','smile for the camera']
L=[('6.00','News','Local news and the weather.'),('6.30','Bowling','Highlights from the lanes.')]
def invite(k):
    p=Page(IW,IH,NEWS,740+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    p.text(80,200,'TV LISTINGS','Bungee',104,INK,'ls',920);p.lines([(80,240,1000,240)],INK,8);p.text(80,300,'SATURDAY NIGHT. CABLE AND LOCAL','BarlowCondensed-Bold',40,RED,'ls',920);p.lines([(80,330,1000,330)],INK,3)
    for i,(t,a,b) in enumerate(L):y=430+i*150;p.text(80,y,t,'Bungee',48,INK,'ls');p.text(250,y,a,'BarlowCondensed-Bold',48,INK,'ls',740);p.text(250,y+52,b,'BarlowCondensed-Medium',38,(90,90,90),'ls',740)
    p.block(50,690,1030,1850,HI,8,low=0)
    if p.low:p.box(50,690,1030,1850,TONER,5,8)
    p.text(80,770,'7.00','Bungee',56,INK,'ls');p.text(250,770,'WAYNE\'S WORLD','Bungee',62,RED,'ls',740);p.text(250,830,'CABLE 10. LIVE FROM THE BASEMENT.','BarlowCondensed-Bold',38,INK,'ls',740)
    p.photo(S(IST[k]),ICR[k],640,360,560,1040,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(560,1300,'Dinner and a film. Special guest:','BarlowCondensed-Medium',42,INK,'ms',800)
    p.lines([(230,1430,890,1430)],INK,3)
    p.text(560,1495,'APPEARING AS '+CAST[k]['n'].upper(),'Bungee',30,RED,'ms',800)
    p.hand(560,1585,INT[k],'WaitingfortheSunrise',48,PENCIL,.5,k,700,'m')
    for yy,s_ in((1690,'HOST'),(1785,'WHEN')):p.text(150,yy,s_,'Bungee',30,INK,'ls',150);p.lines([(320,yy+16,900,yy+16)],INK,3)
    return p
TABLE=(30,32,40);ORDER='crullers|pizza squares|doughnut|chilli dog|popcorn|pizza bites|cola'
META={'host':'the host from the basement','door':('Door sign: on air, live from the basement','The basement studio door: on air, quiet on the stairs, guitars welcome, no Stairway, be nice to Glen. Wayne\'s World tonight.'),'show':('The show\'s running sheet','The running sheet for the show, segment by segment: the opening, get a load of this guy cam, extreme close-up, the sponsor interview, sign off, with notes in marker'),'place':('VHS tape label place cards with a secret job','Six VHS tapes with a handwritten label, a photo and a secret job on the back'),'game':('Categories','Categories with one letter a round: a band, a snack, something in a basement, a word for excellent, then donuts for the food'),'whole':'The Wayne\'s World kit laid out flat: the on air basement door sign, the show\'s running sheet, VHS tape place cards, a categories card and a TV listings invite','inside':['An on air sign for the basement door','The show\'s running sheet','A VHS tape label and a secret job for each guest','A categories card for every two guests','A TV listings invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
