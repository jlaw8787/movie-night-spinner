"""The Princess Bride (1987). A story with fencing, fighting, giants and a decent dinner.
Showpiece: the grandfather's page, with interruptions. Door: a royal proclamation. Place: shields. Game: a battle of wits. Invite: a sealed letter."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='The Princess Bride (1987)';KEY='the-princess-bride-1987';PRE='bride'
STILLS={
 'castle':(46,),
 'castle2':(67, 0, 0, 0.56, 1),
 'cliffs':(64,),
 'forest':(71,),
 'field':(18,),
 'sword':(75, 0.58, 0.43, 1, 0.89),
 'hilt':(38, 0.65, 0, 1, 0.62),
 'fezzik':(26, 0, 0.22, 0.45, 1),
 'gate':(8, 0, 0.36, 0.5, 0.91)
}
CREDIT='The Princess Bride (1987), 20th Century Fox. Still via TMDB.';SHORT='The Princess Bride (1987). Still via TMDB.'
INK=(44,30,26);RD=(150,28,36);GOLD=(186,136,48);PAPER=(248,238,214);VEL=(238,222,190);GRN=(48,84,58);BLUE=(40,62,104);PUR=(92,48,92)
S=lambda i:f'bride-{i}'
CAST=[dict(n='Westley',st='gate',crop=(.0,.0,.92,1),g=1.0,job='Answer every request tonight with as you wish. Mean something else entirely by it. Let one person work it out.'),
 dict(n='Buttercup',st='castle2',crop=(.1,.0,1,.7),g=1.05,job='Ask for things that are already within your reach. A jug, a fork, the salt. Look like you are testing somebody.'),
 dict(n='Inigo',st='sword',crop=(.0,.0,1,1),g=1.6,job='Introduce yourself properly to three people. Name, family, what you are after. Very good manners.'),
 dict(n='Fezzik',st='fezzik',crop=(.0,.0,1,1),g=1.15,job='You like a rhyme. End four sentences with one tonight. Carry something heavy for somebody.'),
 dict(n='Vizzini',st='cliffs',crop=(.1,.1,.9,1),g=1.5,job='You are the smartest one here and you will say so. Call three ordinary things inconceivable.'),
 dict(n='Miracle Max',st='forest',crop=(.0,.0,.8,1),g=1.1,job='Everyone is only mostly full. Get one person to have another serve. Chocolate makes it go down easier.')]
stock=lambda k:PAPER
NAME=dict(x=56,y=262,w=480,s=122)
GSTOCK=[PAPER,(232,236,220)]
DISH=dict(x=120,y=(1964,2082),w=640,s=46)
FIELDS=dict(guest=dict(x=540,y=1000,w=720,s=150,f='felt',rot=1,col=[44,30,26],a='m'),day=dict(x=370,y=1204,w=420,s=104,a='m'),time=dict(x=780,y=1204,w=220,s=104,a='m'),host=dict(x=540,y=1396,w=640,s=104,a='m'))
def frame(p,m,col=GOLD):
    """a double rule with a knot in each corner"""
    x1,y1=p.W-m,p.H-m;p.box(m,m,x1,y1,col,9);p.box(m+26,m+26,x1-26,y1-26,col,4)
    def k(d):
        for x,y in((m+13,m+13),(x1-13,m+13),(m+13,y1-13),(x1-13,y1-13)):
            for r in(66,44):d.polygon([(x,y-r),(x+r,y),(x,y+r),(x-r,y)],outline=255,width=9)
    p.draw(k,col)
def door(low):
    p=Page(2480,3508,PAPER,111,low,amt=.8);p.CREDIT=CREDIT;frame(p,90)
    p.text(1240,420,'Hear Ye, Florin','UncialAntiqua',260,RD,'ms',2000);p.text(1240,560,'BY ORDER OF THE PRINCE, WHO IS SWAMPED','IMFellSC',92,INK,'ms',1960)
    p.cut(S('castle'),(.08,.0,.92,1),2040,1150,1240,1230,lambda d,w,h:(d.rectangle((0,h*.42,w,h),fill=255),d.ellipse((0,0,w,h*.84),fill=255)),gain=1.25,credit=True)
    p.text(1240,2050,'There Will Be Dinner','UncialAntiqua',200,INK,'ms',2000)
    for i,t in enumerate(('All those storming the castle, please eat first.','Leave swords, giants and white horses at the gate.','Beware the fire swamp. It is just past the laundry.','No iocane at the table. We can tell. We cannot smell it.')):p.text(1240,2230+i*138,t,'IMFell',104,INK,'ms',1980)
    p.lines([(400,2720,2080,2720)],GOLD,7);p.text(1240,2890,'The Princess Bride tonight','UncialAntiqua',170,RD,'ms',2000);p.text(1240,3020,'WITH DINNER, AND PROBABLY SOME KISSING','IMFellSC',92,INK,'ms',1980);p.hand(1240,3230,'have fun storming the kitchen!',size=170,rot=1,seed=4,a='m',w=1900);return p.out('door-black' if low else 'door')
TXT=['nce there was a table in the country of Florin, and it was the best table in the land, and nobody had ever once been late to it. Until tonight.','The farm boy brought the bread. He was asked for it in a tone that would have annoyed anybody else. He only smiled, and passed it, and it was very good bread.','Then came three strangers: a small one who talked, a large one who rhymed and a thin one who was looking for somebody. They had walked a long way and climbed something frightful, and they could smell the gravy.','There was a swamp to get through first, with bursts of flame, and sand you could lose a guest in, and rats of a size that nobody believed in until dessert.','But they came through it all, and the door was open, and there were enough chairs. It is very rare, a dinner like that. They say there have only been five.']
def show(low):
    p=Page(2480,3508,PAPER,113,low,amt=1.);p.CREDIT=CREDIT
    if not low:q=np.minimum.reduce([*np.meshgrid(np.arange(2480),np.arange(3508))]+[2479-np.arange(2480)[None]+0*np.arange(3508)[:,None],3507-np.arange(3508)[:,None]+0*np.arange(2480)[None]]).astype(np.float32);m=.20*np.exp(-q/170)[...,None];p.C[:]=p.C*(1-m)+np.array((70,120,170),np.float32)*m
    p.text(1240,230,'S. MORGENSTERN, THE GOOD PARTS ONLY','IMFellSC',64,INK,'ms',1500);p.lines([(500,270,1980,270)],GOLD,5)
    p.text(1240,490,'Chapter One','UncialAntiqua',190,RD,'ms');p.text(1240,610,'in which everybody sits down','IMFell',92,INK,'ms')
    # the big first letter, in a square with a vine
    x,y,s=330,700,470
    if not low:p.block(x,y,x+s,y+s,RD,low=0)
    p.box(x,y,x+s,y+s,GOLD,12);p.box(x+22,y+22,x+s-22,y+s-22,p.on(GOLD),4)
    def vine(d):
        for u,v in((0,0),(1,0),(0,1),(1,1)):
            a,b=x+48+u*(s-96),y+48+v*(s-96)
            for r in(16,32):d.arc((a-r,b-r,a+r,b+r),0,320,fill=255,width=6)
    p.draw(vine,p.on(GOLD));p.text(x+s/2,y+s*.76,'O','UncialAntiqua',400,p.on(PAPER),'ms')
    yy=p.para(850,712,TXT[0],'IMFell',74,1320,INK,1.32);yy=max(yy,1210)
    p.photo(S('castle2'),(.0,.0,1,.7),800,560,1760,1560,2,1.05,border=30,tapes=((0,-1,88),))
    yy=p.para(330,1260,TXT[1],'IMFell',74,900,INK,1.32)
    yy=p.para(330,max(yy,1990)+34,TXT[2],'IMFell',74,1820,INK,1.32);yy=p.para(330,yy+34,TXT[3],'IMFell',74,1820,INK,1.32);yy=p.para(330,yy+34,TXT[4],'IMFell',74,1820,INK,1.32)
    h=lambda x,y,t,w,rot,s_,c=PENCIL:p.hand(x,y,t,'WaitingfortheSunrise' if c==PENCIL else 'ReenieBeanie',s_,c,rot,int(x+y),w)
    h(1480,1975,'is this a kissing dinner??',700,3,90);h(330,3250,'does she get eaten',640,1,90);h(330,3370,'no. she does not get eaten at this time',1200,1,120,BIRO);h(1350,3240,'skip to the sword fight. GO ON',800,2,90)
    p.text(2150,3400,'1','IMFell',64,INK,'rs');return p.out('show-black' if low else 'show')
SH=lambda d,w,h:d.polygon([(0,0),(w,0),(w,h*.52),(w*.93,h*.70),(w*.76,h*.87),(w*.5,h),(w*.24,h*.87),(w*.07,h*.70),(0,h*.52)],fill=255)
def front(p,k,c):
    C_=(GRN,BLUE,RD,INK,PUR,GOLD)[k];p.box(22,22,CW-22,F-22,C_,8);p.box(38,38,CW-38,F-38,C_,3)
    w,h=430,470;cx=CW-60-w/2-20;p.cut(S(c['st']),c['crop'],w,h,cx,54+h/2-16,SH,gain=c['g']);b=[(0,0),(w,0),(w,h*.52),(w*.93,h*.70),(w*.76,h*.87),(w*.5,h),(w*.24,h*.87),(w*.07,h*.70),(0,h*.52),(0,0)];p.draw(lambda d:d.line([(cx-w/2+u,38+v) for u,v in b],fill=255,width=14,joint='curve'),C_)
    p.text(60,112,'A PLACE OF HONOUR FOR','IMFellSC',46,INK,'ls',540);p.lines([(60,300,560,300)],INK,5);p.text(60,384,'known to all as','IMFell',46,INK,'ls');p.text(60,476,c['n'],'UncialAntiqua',84,C_,'ls',540)
    p.text(CW-52,F-46,SHORT,'CourierPrime-Regular',12,(90,90,90),'rs')
def back(p,k,c):
    C_=(GRN,BLUE,RD,INK,PUR,GOLD)[k];p.text(64,118,"Tonight you're",'IMFell',68,INK,'ls');p.text(CW-64,122,c['n'],'UncialAntiqua',88,C_,'rs',620);p.lines([(64,146,CW-64,146)],GOLD,5);job(p,c,64,178,1052,51);p.text(64,502,'Reveal it to no one. Unless they say please.','IMFell',46,RD,'ls')
def goblet(d,x,y,s,w=8):d.line([(x-s*.42,y-s*.6),(x-s*.36,y-s*.1),(x-s*.12,y+s*.08),(x-s*.08,y+s*.42),(x-s*.34,y+s*.56),(x+s*.34,y+s*.56),(x+s*.08,y+s*.42),(x+s*.12,y+s*.08),(x+s*.36,y-s*.1),(x+s*.42,y-s*.6),(x-s*.42,y-s*.6)],fill=255,width=w,joint='curve')
RO=['the soup','the bread','the good chair','the last chip','honour']
def card(p,n):
    c1=(RD,GRN)[n];frame(p,44);p.text(GW/2,270,'A Battle of Wits','UncialAntiqua',170,c1,'ms',1360);p.text(GW/2,358,'FOR TWO PLAYERS AND TWO CUPS','IMFellSC',58,INK,'ms')
    p.text(120,440,'CHALLENGER','IMFellSC',52,INK,'ls');p.lines([(530,444,1540,444)],INK,4)
    p.para(120,464,'Sit opposite somebody. Hide a coin under one of two cups. Talk as much as you like about which one a clever person would pick. They choose. Then swap. Tick who got it right.','CourierPrime-Regular',42,1420)
    y=760;h=148;p.text(850,738,'I GOT IT','IMFellSC',36,c1,'ms');p.text(1150,738,'THEY GOT IT','IMFellSC',36,c1,'ms');p.text(1440,738,'WHICH CUP','IMFellSC',36,c1,'ms')
    for i,t in enumerate(RO):
        yy=y+i*h;p.lines([(120,yy+h,1540,yy+h)],GOLD,3);p.text(120,yy+66,f'Round {i+1}','UncialAntiqua',60,INK,'ls');p.text(120,yy+122,'for '+t,'IMFell',50,INK,'ls',560)
        [p.box(x-38,yy+38,x+38,yy+114,INK,5,10) for x in(850,1150)];p.draw(lambda d:[goblet(d,x,yy+76,96,6) for x in(1380,1500)],INK)
    p.text(120,1586,'Best of five picks the next film.','UncialAntiqua',56,c1,'ls',1420);p.text(120,1656,'The loser has fallen for a classic blunder and does the washing up.','IMFell',54,INK,'ls',1420)
    p.text(120,1740,'WHILE THE STORY IS ON, LISTEN OUT FOR','IMFellSC',50,INK,'ls',1420)
    for i,t in enumerate(('Inconceivable','As you wish','A very long hello','Mawwiage')):p.box(120+i*372,1770,164+i*372,1814,INK,5);p.text(178+i*372,1794,t,'IMFell',46,INK,'lm',300)
    p.lines([(120,1858,1540,1858)],GOLD,6)
    for i in(0,1):
        for q in range(5):
            x=870+q*156;yy=DISH['y'][i]-14;p.draw(lambda d:SHO(d,x-46,yy-52,92,104),INK);p.text(x,yy-6,str(q+1),'UncialAntiqua',54,INK,'mm')
    p.text(GW/2,2210,'The food, in shields. Five is true love. Three is mostly alive.','IMFell',56,INK,'ms',1420)
def SHO(d,x,y,w,h):b=[(0,0),(w,0),(w,h*.52),(w*.93,h*.70),(w*.76,h*.87),(w*.5,h),(w*.24,h*.87),(w*.07,h*.70),(0,h*.52),(0,0),(w*.1,0)];d.line([(x+u,y+v) for u,v in b],fill=255,width=6,joint='curve')
IST=['field','castle2','hilt','fezzik','cliffs','forest'];ICR=[(.0,.0,1,1),(.0,.0,1,.75),(.0,.1,1,.95),(.0,.0,1,1),(.0,.05,1,1),(.0,.0,1,1)];IG=[1.05,1.05,1.7,1.15,1.35,1.1]
INT=['wear the black mask','bring your own horse','bring your left hand','bring a rhyme, if you have the time','bring a clean cup. two','bring a chocolate coating']
def invite(k):
    p=Page(IW,IH,VEL,160+k,amt=1.);p.CREDIT=SHORT;frame(p,34);p.bleed(S(IST[k]),ICR[k],90,90,900,560,IG[k]);p.box(90,90,990,650,GOLD,8)
    p.text(540,770,'You Are Summoned','UncialAntiqua',92,RD,'ms',860);p.text(540,836,'TO DINNER AND A STORY','IMFellSC',50,INK,'ms');p.lines([(150,1024,930,1024),(150,1230,930,1230),(190,1420,890,1420)],INK,3)
    p.text(540,1090,'UPON THE DAY AND HOUR','IMFellSC',38,INK,'ms');p.text(540,1290,'BY COMMAND OF','IMFellSC',38,INK,'ms');p.text(540,1500,'You shall be known as','IMFell',52,INK,'ms');p.text(540,1606,CAST[k]['n'],'UncialAntiqua',104,RD,'ms',800)
    p.hand(540,1716,INT[k],size=84,rot=.6,seed=k,w=780,a='m')
    a=np.linspace(0,2*np.pi,80);r=np.random.default_rng(k);R=66+4*np.sin(5*a+k)+3*np.sin(9*a+2*k);p.draw(lambda d:d.polygon([(540+q*np.cos(t),1800+q*np.sin(t)) for q,t in zip(R,a)],fill=255),RD);p.draw(lambda d:(d.ellipse((492,1752,588,1848),outline=255,width=4)),(112,16,24));p.text(540,1804,'F','UncialAntiqua',70,(112,16,24),'mm');return p
TABLE=(92,76,62);ORDER='rib roast|giant pie|chorizo|sandwich'
META={'host':'the kingdom','door':('Door sign: a royal proclamation','Hear ye, Florin. There will be dinner. The Princess Bride tonight, and probably some kissing.'),'show':('Grandfather\'s page, with interruptions','A storybook page about tonight\'s dinner, with a photo and pencil notes from somebody who is meant to be sick'),'place':('Shield place cards with a secret job','Six cards with a shield shaped photo to cut and fold, and a secret job on the back'),'game':('A battle of wits','Five rounds of which cup is it, four lines to listen for, then score the food'),'whole':'The Princess Bride kit laid out flat: the proclamation, a storybook page, shield cards, a battle of wits and a phone invite','inside':['A royal proclamation for the door','A page of the book, with interruptions','A shield and a secret job for each guest','A battle of wits each: two cups, one coin','A sealed letter for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
