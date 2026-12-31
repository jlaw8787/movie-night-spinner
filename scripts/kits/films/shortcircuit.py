"""Short Circuit (1986). A military robot is struck by lightning, comes alive, and goes on the run with a kind woman who runs a lunch truck.
Showpiece: the lab status printout. Door: the lunch truck window. Place: riveted robot ID plates. Game: robot moves. Invite: a punch card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Short Circuit (1986)";KEY='short-circuit-1986';PRE='scc'
STILLS={'five':(4,),'steph':(8,),'bandana':(6,),'both':(3,),'dance':(1,),'cliff':(2,),'promo':(0,)
}
CREDIT="Short Circuit (1986), TriStar Pictures. Still via TMDB.";SHORT='Short Circuit (1986). Still via TMDB.'
INK=(30,32,36);STEEL=(150,158,166);ORANGE=(232,120,40);GREEN=(40,150,90);PAPER=(248,248,240);STRIPE=(222,236,222)
S=lambda i:f'scc-{i}'
CAST=[dict(n='Number 5',st='five',f=(.38,.2,.42),job='You want to read everything. Read the label on every bottle on the table out loud.'),
 dict(n='Stephanie',st='steph',f=(.3,.26,.5),job='You take in every stray. Make sure nobody at the table goes without seconds.'),
 dict(n='Number 5, Undercover',st='bandana',f=(.78,.45,.9),job='You are in disguise and not fooling anyone. Wear your napkin as a bandana.'),
 dict(n='Lunch Truck Crew',st='both',f=(.73,.55,.6),job='You run the lunch truck. Take everyone\'s drink order before the food comes.'),
 dict(n='The Dance',st='dance',f=(.67,.32,.55),job='You love an old movie on TV. Teach the table one dance move after dinner.'),
 dict(n='The Lightning',st='cliff',f=(.67,.55,.8),job='You are the spark that started it all. Turn the lights down when the film starts.')]
stock=lambda k:(PAPER,(236,240,244),PAPER,(236,240,244),PAPER,(236,240,244))[k]
NAME=dict(x=590,y=330,w=520,s=118)
GSTOCK=[PAPER,(238,242,246)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=860,w=760,s=110,f='felt',rot=-1,col=[30,32,36],a='m'),host=dict(x=380,y=1490,w=560,s=74),day=dict(x=380,y=1610,w=320,s=74),time=dict(x=800,y=1610,w=180,s=74))
def bolt(p,x,y,s=1.,col=INK):
    p.draw(lambda d:d.polygon([(x+4*s,y-22*s),(x-12*s,y+2*s),(x,y+2*s),(x-6*s,y+22*s),(x+12*s,y-4*s),(x,y-4*s)],outline=255,width=3),col,1.)
def rivets(p,x0,y0,x1,y1,r=10):
    for x,y in((x0+30,y0+30),(x1-30,y0+30),(x0+30,y1-30),(x1-30,y1-30)):p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=4),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (240,236,226),7601,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not low:p.block(0,0,2480,700,(214,226,206),0)
    for i in range(10):
        x=i*248
        if not low:p.block(x,700,x+124,860,ORANGE,0)
        else:p.box(x,700,x+124,860,TONER,4)
    p.text(1240,330,"STEPHANIE'S",'Righteous',150,INK,'ms',2100);p.text(1240,560,'LUNCH TRUCK','Righteous',220,p.on(GREEN,TONER),'ms',2200)
    p.photo(S('both'),(0,0,1,1),1500,844,1240,1520,-1.2,1.05,border=22,tapes=((-.9,-1,-20),(.9,-1,20)))
    p.block(380,2140,2100,2560,(250,250,250) if low else (40,44,48),14)
    p.text(1240,2300,'OPEN','Righteous',150,p.on((250,220,120),TONER),'ms',1600);p.text(1240,2470,'Robots served at the side window','Oswald',80,p.on(PAPER,TONER),'ms',1600,wt=600)
    for i,t in enumerate(('Animals welcome. All of them, apparently.','Short Circuit tonight, with dinner')):p.text(1240,2820+i*180,t,'Oswald',90,INK,'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250),7603,low,tex='Paper001',amt=.2);p.CREDIT=CREDIT
    if not p.low:
        for y in range(0,3508,240):p.block(170,y,2310,y+120,STRIPE,0)
    for y in range(60,3508,120):
        for x in(70,2410):p.draw(lambda d:d.ellipse((x-26,y-26,x+26,y+26),outline=255,width=4),(150,150,150),1.)
    p.lines([(150,0,150,3508),(2330,0,2330,3508)],(170,170,170),2)
    M='ShareTechMono'
    p.text(240,260,'NOVA LABORATORIES  ROBOT STATUS PRINTOUT','ShareTechMono',74,INK,'ls',2000)
    p.text(240,380,'UNIT: NUMBER 5     STATUS: MISSING     MOOD: CURIOUS','ShareTechMono',62,INK,'ls',2000)
    p.text(240,500,'-'*52,M,62,INK,'ls',2000)
    L=['19:00  UNIT FOUND AT A DINNER TABLE','19:06  READING EVERY BOOK IN THE HOUSE','19:12  POPCORN, HOT. SAMPLED 400 PIECES','19:18  EGG ROLLS FROM THE LUNCH TRUCK','19:24  HAZELNUT BRITTLE, CRUNCH LEVEL HIGH','19:30  DOUBLE BURGER, SHORT ORDER','19:36  CHILLI CHEESE DOGS. VERY FUNNY','19:42  BLACKBERRY COBBLER. LIKE IT','19:48  RASPBERRY LEMON CRUSH','19:54  FILM ON TV. UNIT IS DANCING']
    for i,t in enumerate(L):p.text(240,660+i*120,t,M,66,INK,'ls',2000)
    p.photo(S('promo'),(0,0,1,1),900,506,760,2300,-2,1.05,border=16,tapes=((0,-1,-5),))
    p.photo(S('dance'),(0,0,1,1),900,506,1720,2340,2,1.05,border=16,tapes=((0,-1,6),))
    p.text(240,2900,'-'*52,M,62,INK,'ls',2000)
    p.text(240,3040,'NOTE: UNIT IS NOT A MALFUNCTION. UNIT IS ALIVE.','ShareTechMono',66,p.on(ORANGE,TONER),'ls',2000)
    p.text(240,3170,'RECOMMEND SECOND HELPINGS FOR ALL.','ShareTechMono',66,INK,'ls',2000)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(30,30,CW-30,F-30,STEEL,16)
    p.box(30,30,CW-30,F-30,INK,5,16);rivets(p,30,30,CW-30,F-30)
    cx,cy=290,F//2
    p.draw(lambda d:d.ellipse((cx-190,cy-190,cx+190,cy+190),fill=255),(40,40,44),1.)
    p.cut(S(c['st']),face(c['f']),320,320,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.block(560,190,1110,360,PAPER,6)
    p.text(560,140,'UNIT ID PLATE','ShareTechMono',44,p.on(INK,TONER),'ls',520);p.text(1110,140,'NO. '+str(k+1),'ShareTechMono',44,p.on(ORANGE,TONER),'rs',200)
    p.text(560,440,c['n'],'ShareTechMono',38,INK,'ls',560)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,4,10);p.text(CW/2,120,'PROGRAM: '+c['n'].upper(),'ShareTechMono',48,p.on(GREEN,TONER),'ms',1040);job(p,c,80,170,1020,56,'BarlowCondensed-Medium');p.text(CW/2,496,'Classified. Tell nobody.','ShareTechMono',40,INK,'ms',1000)
def card(p,n):
    c1=(ORANGE,GREEN)[n];c2=(GREEN,ORANGE)[n]
    p.text(90,240,'Robot moves','Righteous',130,c1,'ls',1480)
    p.text(90,360,'MOVE LIKE A ROBOT. FREEZE ON COMMAND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the scientist. Read out a robot move from the list and everyone does it, stiff and jerky, until the scientist shouts power off. Then everybody freezes. Anyone who moves, laughs or goes floppy gets a strike. Fewest strikes picks the film.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['Pick up a cup, very slowly','Turn your head all the way left, then right','Wave hello, one joint at a time','Walk on the spot like your battery is low','Dance to a song only you can hear','Read the room. Look at everyone, one by one']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'STRIKES','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BOLTS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,150,150),2)
        for q in range(5):bolt(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Most strikes powers down the dishwasher. By hand.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,(240,226,180),7640+k,amt=.2);p.CREDIT=SHORT
    p.draw(lambda d:d.polygon([(0,0),(120,0),(0,120)],fill=255),(250,250,250),1.)
    for r in range(3):
        for c in range(10):
            if (r*7+c*3+k)%4==0:p.block(80+c*96,1720+r*50,104+c*96,1750+r*50,(250,250,250),2)
    p.text(540,180,'PUNCH CARD','ShareTechMono',100,INK,'ms',960);p.text(540,270,'NOVA LABORATORIES. DO NOT FOLD','ShareTechMono',38,INK,'ms',960)
    p.text(540,420,'DINNER PROGRAM LOADED FOR','ShareTechMono',44,INK,'ms',960);p.lines([(160,880,920,880)],INK,3)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f']),420,420,540,1170,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.draw(lambda d:d.ellipse((330,960,750,1380),outline=255,width=10),(40,40,44),1.)
    for y,s in((1490,'HOST'),(1610,'WHEN')):p.text(110,y,s,'ShareTechMono',40,INK,'ls',220);p.lines([(330,y+14,980,y+14)],INK,3)
    p.text(540,1880,'With '+CAST[k]['n']+'. Short Circuit, after dinner.','BarlowCondensed-Medium',44,INK,'ms',920)
    return p
TABLE=(36,40,44);ORDER="popcorn|egg rolls|hazelnut brittle|double burger|chilli cheese dogs|blackberry cobbler|raspberry crush"
META={'host':'a kind woman who runs a lunch truck and takes in strays','door':('Door sign: the lunch truck window','The lunch truck sign with a still of the robot and Stephanie: open, robots served at the side window.'),'show':('The lab status printout','A dot matrix printout from the lab, with the evening logged line by line and two stills'),'place':('Robot ID plate place cards','Six riveted steel ID plates with a photo in a round lens, and a program on the back'),'game':('Robot moves','Take turns calling robot moves and freeze on command, strikes for anyone who wobbles, then bolts for the food'),'whole':'The Short Circuit kit laid out flat: a lunch truck door sign, the lab printout, robot ID plate place cards, a robot moves game card and a punch card invite','inside':['A lunch truck sign for the door','The lab status printout','A robot ID plate and a program for each guest','A robot moves card for the table',"A punch card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
