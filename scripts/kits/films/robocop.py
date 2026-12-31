"""RoboCop (1987). A Detroit police officer is rebuilt by a giant company as a part man, part machine cop, and slowly remembers who he was.
Showpiece: what RoboCop sees, his directives and a scan of Lewis's coffee. Door: the Delta City billboard. Place: a precinct locker. Game: twenty seconds, name five things. Invite: a three minute news bulletin."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="RoboCop (1987)";KEY='robocop-1987';PRE='rc'
STILLS={'robo':(53,),'lewis':(9,),'ed':(8,),'tower':(26,),'tv':(50,),'city':(49,)
}
CREDIT="RoboCop (1987), Orion Pictures. Still via TMDB.";SHORT='RoboCop (1987). Still via TMDB.'
INK=(18,22,28);STEEL=(120,136,150);BLUE=(40,80,140);RED=(210,40,40);CREAM=(238,240,240);DARK=(28,34,44)
S=lambda i:f'rc-{i}'
HUD=(150,255,190);STEELB=(74,98,126);NIGHT=(20,26,44);NEWS=(24,58,130)
stock=lambda k:STEELB
NAME=dict(x=600,y=356,w=480,s=112)
FIELDS=dict(guest=dict(x=540,y=1080,w=880,s=132,f='felt',rot=-.6,col=[250,250,250],a='m'),host=dict(x=350,y=1420,w=620,s=88,col=[24,40,90]),day=dict(x=350,y=1550,w=340,s=88,col=[24,40,90]),time=dict(x=740,y=1550,w=240,s=88,col=[24,40,90]))
CAST=[dict(n='RoboCop',st='robo',f=(0.45, 0.42, 0.8),job='You follow your directives exactly. Repeat back every food order at the table, word for word.'),
 dict(n='Lewis',st='lewis',f=(0.24, 0.36, 0.68),job='You are a loyal partner. Pick one person at the table and back them up all night.'),
 dict(n='ED-209',st='ed',f=(0.5, 0.52, 0.92),job='You are big, loud and a bit glitchy. Count down from five out loud before you take your first bite.'),
 dict(n='The Company Tower',st='tower',f=(0.56, 0.45, 0.9),job='You love a business plan. Pitch the table one silly product idea over dessert.'),
 dict(n='The TV Show',st='tv',f=(0.45, 0.45, 0.9),job='You are pure entertainment. Tell the worst joke you know, then laugh at it yourself.'),
 dict(n='Old Detroit',st='city',f=(0.42, 0.5, 0.95),job='You are tough but proud. Stick up for the cook if anybody dares to complain.')]
GSTOCK=[CREAM,(232,234,236)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def visor(p,x,y,s=1.):
    """a little visor helmet, for scores"""
    p.draw(lambda d:d.chord((x-22*s,y-24*s,x+22*s,y+26*s),180,360,outline=255,width=3),INK,1.)
    p.draw(lambda d:d.rectangle((x-22*s,y,x+22*s,y+8*s),outline=255,width=3),INK,1.)
    p.lines([(x-14*s,y+8*s,x-14*s,y+22*s),(x+14*s,y+8*s,x+14*s,y+22*s),(x-14*s,y+22*s,x+14*s,y+22*s)],INK,3)
CAT=['Breakfast cereals','Things in a police car','Car brands','Things that beep','Pizza toppings','Famous robots','Things in a toolbox','Words that mean big','Things you plug in','Board games']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Twenty seconds','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'NAME FIVE BEFORE THE COUNTDOWN ENDS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. The person on your left picks a category and counts down from twenty, out loud, like a very serious robot. Name five things in the category before they reach zero. Do it and score a point. Run out of time and the counter scores instead.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,800,'CATEGORIES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CAT):
        x=110+(i%2)*740;y=880+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'HELMETS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):visor(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the night shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,NIGHT,9001,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    p.bleed(S('city'),(.0,.0,.42,1),0,0,2480,3508,1.7)
    lw=p.low;p.low=False
    for x in(620,1860):p.block(x-44,2300,x+44,3508,(38,42,52),0,1.)
    p.block(130,760,2350,2360,(196,202,210),10,1.);p.block(170,800,2310,2320,(34,40,92),0,1.)
    if 1:
        for i in range(7):p.block(170,1420+i*22,2310,1430+i*22,(120-i*6,136-i*6,190),0,1.)
    p.text(1240,1290,'DELTA CITY','FugazOne',400,(238,240,246),'ms',1980);p.text(1240,1800,'THE FUTURE HAS','FugazOne',220,(238,240,246),'ms',1900);p.text(1240,2050,'A SILVER LINING','FugazOne',220,(200,208,222),'ms',1900)
    p.text(1240,2240,'STAGE ONE NOW OPEN: ONE DINING ROOM','Oswald',84,(240,200,90),'ms',1950,wt=600,sp=3)
    for x in(480,980,1500,2000):p.lines([(x,2360,x,2470)],(38,42,52),18);p.block(x-70,2450,x+70,2510,(230,232,220),10,1.)
    p.slip(1240,2790,1500,400,-1.5,(250,246,232),lambda q:(q.para(750,56,['Stay out of trouble.','Wipe your boots.'],'SairaStencilOne',118,1400,INK,1.25,'m'),q),6)
    p.text(1240,3230,'ROBOCOP TONIGHT, WITH DINNER','Oswald',130,(250,250,250),'ms',2100,wt=600);p.low=lw
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(8,18,20),9003,low,tex='Paper001',amt=.2);p.CREDIT=CREDIT
    a=p.still(S('lewis'),(0,0,.4,1),2480,3508,1.12,5,.35,True);g=a.mean(2,keepdims=True)
    p.C[:]=(a*.35+g*np.array([.72,.86,.60],np.float32)*.78) if not low else g*.4+150
    if not low:p.C[::9]*=.72;p.C[1::9]*=.8
    lw=p.low;p.low=False;H=HUD if not low else (10,10,14);T='ShareTechMono'
    p.C[90:1010,90:1130]=p.C[90:1010,90:1130]*(.32 if not low else 1)+(0 if not low else 0)
    if low:p.block(90,90,1130,1010,(250,250,250),0,1.)
    p.text(140,200,'PRIME DIRECTIVES','Michroma',76,H,'ls',930)
    p.lines([(140,240,1080,240)],H,5)
    for i,t in enumerate(('SERVE THE PUBLIC TRUST','PROTECT THE INNOCENT','UPHOLD THE LAW')):p.text(140,350+i*104,str(i+1)+'. '+t,T,72,H,'ls',930)
    p.block(140,600,1080,694,H,0,.95);p.text(160,670,'4. CLASSIFIED',T,72,(8,18,20) if not low else (250,250,250),'ls');p.text(140,800,'5. FINISH YOUR GREENS',T,72,H,'ls',930)
    p.text(140,900,'ADDED BY THE COOK. NO OVERRIDE',T,50,H,'ls',930)
    def br(x0,y0,x1,y1,L=130,w=12):
        p.lines([(x0,y0,x0+L,y0),(x0,y0,x0,y0+L),(x1,y0,x1-L,y0),(x1,y0,x1,y0+L),(x0,y1,x0+L,y1),(x0,y1,x0,y1-L),(x1,y1,x1-L,y1),(x1,y1,x1,y1-L)],H,w)
    def lab(x,y,L,w):
        if low:p.block(x-20,y-60,x+w,y+len(L)*66-40,(250,250,250),0,1.)
        else:p.C[y-60:y+len(L)*66-30,x-20:x+w]*=.38
        for i,t in enumerate(L):p.text(x,y+i*66,t,T,54,H,'ls',w-40)
    br(1180,260,2240,1400);lab(130,1230,['FACE MATCH: LEWIS','STATUS: PARTNER','THREAT: NONE'],760)
    br(1000,2540,1640,3260);lab(140,2700,['OBJECT: PAPER CUP','CONTENTS: COFFEE','TEMP: HOT','SMELL: GOOD'],780)
    p.lines([(920,2790,1000,2790),(910,1310,1180,1310)],H,6)
    p.block(1240-0,3330,2400,3430,H,0,.95);p.text(1820,3404,'DINNER: YOU HAVE 20 SECONDS TO SIT',T,58,(8,18,20) if not low else (250,250,250),'ms',1120);p.low=lw
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    L=p.on((44,62,84));p.box(22,22,CW-22,F-22,L,9,10)
    for i in range(4):p.block(640,54+i*30,1060,68+i*30,(38,52,72),7,1.,3)
    p.photo(S(c['st']),face(c['f'],.9),330,366,290,276,(-2,2,-1.5,1.8,-2.2,1.6)[k],1.12,border=20,credit=False)
    p.cut_dot(290,82,17,(200,50,44),INK,4);p.block(570,206,1110,390,(244,242,230),8,1.);p.box(570,206,1110,390,INK,4,8)
    p.text(574,450,c['n'].upper(),'SairaStencilOne',58,p.on(WHITE),'ls',430);p.text(574,500,'METRO WEST. LOCKER '+str(41+k),'BarlowCondensed-Bold',42,p.on((206,216,228)),'ls',430)
    p.draw(lambda d:[d.ellipse((1048-r,456-r,1048+r,456+r),outline=255,width=6) for r in(44,16)],p.on(WHITE))
def back(p,k,c):
    p.block(0,0,CW,F,(236,238,236),0,1.,0);p.text(60,112,'DIRECTIVE 4','SairaStencilOne',80,p.on(RED),'ls',640);p.text(1120,112,c['n'],'Oswald',48,INK,'rs',430,wt=600);p.block(60,138,1120,152,INK,0,1.,3);job(p,c,60,186,1060,60,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Classified. Tell nobody at the table.','BarlowCondensed-Medium',48,p.on(RED),'ls',1060)
SAY=['Robot asks for seconds, politely.','Officer brings coffee for everyone.','Large robot stuck at top of stairs.','Company buys the leftovers too.','Local man will buy it for a dollar.','City smells great for once.']
def invite(k):
    p=Page(IW,IH,(236,240,246),9040+k,tex='Paper001',amt=.25);p.CREDIT=SHORT
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'],1080/780),0,0,1080,780,1.12)
    p.block(0,780,IW,880,RED,0,1.);p.text(50,854,'BREAKING NEWS','ArchivoBlack',68,WHITE,'ls',720);p.text(1030,850,'LIVE','ArchivoBlack',52,WHITE,'rs')
    p.block(0,880,IW,1200,NEWS,0,1.);p.text(540,950,'EXPECTED FOR DINNER','Oswald',48,(180,206,250),'ms',900,wt=600,sp=5);p.lines([(100,1108,980,1108)],(180,206,250),3);p.text(540,1172,SAY[k],'BarlowCondensed-Medium',54,WHITE,'ms',960)
    for y,s in((1420,'HOST'),(1550,'WHEN')):p.text(80,y,s,'ArchivoBlack',52,NEWS,'ls');p.lines([(330,y+20,1000,y+20)],NEWS,4)
    p.text(540,1690,'ROBOCOP, AFTER DINNER','ArchivoBlack',72,INK,'ms',940);p.block(0,1760,IW,IH,NEWS,0,1.);p.text(540,1862,'WEATHER: DARK, WITH A CHANCE OF METAL FOOTSTEPS','BarlowCondensed-Bold',48,WHITE,'ms',1000);return p
TABLE=(30,36,46);ORDER="popcorn|canapes|pizza squares|coney dog|mushroom soup|cupcakes|cherry cola"
META={'host': 'the sergeant at Metro West', 'door': ('Door sign: the Delta City billboard', 'The Delta City billboard over a still of Old Detroit at dusk. The future has a silver lining, and stage one is your dining room.'), 'show': ('What RoboCop sees', 'The view from inside the helmet: his directives, one of them classified, and a scan of Lewis and her coffee'), 'place': ('Precinct locker place cards', 'Six lockers from Metro West with a photo taped to the door, and a classified directive on the back'), 'game': ('Twenty seconds', 'Name five things in a category before a robot countdown from twenty runs out, then helmets for the food'), 'whole': 'The RoboCop kit laid out flat: a Delta City billboard, the view from inside the helmet, precinct locker place cards, a twenty seconds game card and a news bulletin', 'inside': ['The Delta City billboard for the door', 'What RoboCop sees, directives and all', 'A precinct locker and a classified directive for each guest', 'A twenty seconds card for the table', "A breaking news bulletin for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
