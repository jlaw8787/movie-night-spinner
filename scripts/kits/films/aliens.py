"""Aliens (1986). Ripley wakes after 57 years, nobody believes her, and she goes back with a squad of marines.
Showpiece: the inquiry into the loss of the ship, with the cat as the only other survivor. Door: the colony's town sign. Place: a motion tracker screen with the guest as the blip. Game: motion tracker. Invite: drop orders over a full still."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Aliens (1986)";KEY='aliens-1986';PRE='al'
STILLS={'ripley':(28,),'hicks':(57,),'loader':(33,),'queen':(32,),'newt':(31,),'station':(23,),'file':(60,),'desk':(29,)
}
CREDIT="Aliens (1986), 20th Century Fox. Still via TMDB.";SHORT='Aliens (1986). Still via TMDB.'
INK=(20,22,20);OLIVE=(84,96,60);AMBER=(240,170,40);CREAM=(238,236,226);STEEL=(110,120,120);GREEN=(90,220,120)
S=lambda i:f'al-{i}'
CAST=[dict(n='Ripley',st='ripley',f=(.62,.4,.8),job='You are the only one who has done this before. Give the table one piece of very good advice before the film.'),
 dict(n='Hicks',st='hicks',f=(.58,.42,1),job='You are calm under pressure. Whenever there is a small crisis at the table, sort it out quietly.'),
 dict(n='Newt',st='newt',f=(.27,.42,.62),job='You know every hiding place. Slip away once tonight and time how long it takes anyone to notice.'),
 dict(n='The Power Loader',st='loader',f=(.5,.5,1),job='You do the heavy lifting. Carry the biggest dish to the table, and take the empties back.'),
 dict(n='The Queen',st='queen',f=(.62,.42,.8),job='You protect your nest. Guard the dessert until everyone has finished their mains.'),
 dict(n='The Space Station',st='station',f=(.5,.5,1),job='You are where everyone meets up. Make sure everyone at the table has talked to everyone else.')]
stock=lambda k:(14,24,18)
NAME=dict(x=640,y=372,w=440,s=112)
GSTOCK=[CREAM,(232,232,220)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1290,w=760,s=116,f='felt',rot=-1,col=[20,22,20],a='m'),host=dict(x=330,y=1560,w=560,s=74),day=dict(x=330,y=1680,w=320,s=74),time=dict(x=790,y=1680,w=200,s=74))
def radar(p,x,y,s=1.):
    """a little tracker screen, for scores"""
    p.draw(lambda d:d.pieslice((x-24*s,y-18*s,x+24*s,y+30*s),200,340,outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-14*s,y-6*s,x+14*s,y+22*s),200,340,fill=255,width=2),INK,1.)
def stripes(p,y0,y1):
    if p.low:return
    for i in range(-400,2480,120):p.draw(lambda d,i=i:d.polygon([(i,y1),(i+60,y1),(i+60+(y1-y0),y0),(i+(y1-y0),y0)],fill=255),AMBER,1.)
def card(p,n):
    c1=(OLIVE,(180,110,10))[n];c2=((180,110,10),OLIVE)[n]
    p.text(90,240,'Motion tracker','SpecialElite',120,c1,'ls',1480)
    p.text(90,360,'ONE HIDER, ONE HUNTER, EVERYONE ELSE IS THE TRACKER','Oswald',40,INK,'ls',1480,wt=600)
    p.para(90,440,'The hunter leaves the room. The hider hides a small object, like a spoon. The hunter comes back and searches. Everyone else is the tracker: beep slowly when the hunter is far away, faster as they get closer, and very fast when they are right on top of it. Find it in sixty seconds for a point. Swap jobs and go again.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(('Far away: beep ... beep ... beep','Getting close: beep, beep, beep','Right there: beepbeepbeepbeep')):p.text(110,960+i*80,t,'CourierPrime-Bold',40,INK,'ls',1400)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'TRACKERS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):radar(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points takes galley duty: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
GRN=(110,230,130);DG=(22,38,28)
def door(low):
    p=Page(2480,3508,(120,126,122),3301,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    p.bleed(S('loader'),(0,0,1,1),0,2060,2480,1448,1.1)
    p.block(110,150,2370,1980,(226,222,206),30,1.);p.box(150,190,2330,1940,INK,14,20)
    for x in(230,2250):
        for y in(270,1860):p.draw(lambda d,x=x,y=y:d.ellipse((x-24,y-24,x+24,y+24),outline=255,width=8),(90,90,84))
    p.text(1240,620,"HADLEY'S HOPE",'SairaStencilOne',300,INK,'ms',1960)
    p.lines([(330,720,2150,720)],INK,10)
    p.text(1240,960,'POP. 158','SairaStencilOne',190,INK,'ms',1700)
    p.hand(1240,1240,'plus dinner guests',font='PermanentMarker',size=190,col=(190,40,34),rot=3,seed=4,a='m',w=1700)
    p.text(1240,1530,'ALL VISITORS REPORT TO THE MESS','Oswald',92,INK,'ms',1900,wt=600,sp=4)
    p.text(1240,1720,'ALIENS TONIGHT, WITH DINNER','Oswald',92,(150,90,10),'ms',1900,wt=600,sp=4)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(232,234,226),3303,low,tex='Paper006',amt=.4);p.CREDIT=CREDIT
    p.block(0,0,2480,210,DG,0);p.text(120,140,'BOARD OF INQUIRY','ShareTechMono',100,p.on(GRN),'ls',1300);p.text(2360,140,'CLOSED SESSION','ShareTechMono',70,p.on(GRN),'rs',800)
    p.text(120,400,'LOSS OF THE COMMERCIAL TOWING VESSEL','Oswald',84,INK,'ls',2200,wt=600);p.text(120,610,'NOSTROMO','Orbitron',210,INK,'ls',1800,wt=800)
    p.photo(S('file'),(0,0,1,1),1060,600,1750,960,1.6,1.15,border=22,tapes=((0,-1,4),))
    L=[('WITNESS','Ellen Ripley'),('RANK','Warrant officer'),('ALSO ABOARD','Jones, a cat'),('TIME ADRIFT','57 years'),('SHIP','Blown up by the witness')]
    for i,(a,b) in enumerate(L):y=800+i*124;p.text(120,y,a,'ShareTechMono',46,OLIVE,'ls');p.text(430,y,b,'CourierPrime-Bold',58,INK,'ls',680);p.lines([(120,y+28,1130,y+28)],(150,154,144),2)
    p.block(120,1450,2360,1540,OLIVE,0);p.text(150,1514,'THE STATEMENT','Oswald',56,p.on(WHITE),'ls',1000,wt=600,sp=3);p.text(1330,1514,'WHAT THE BOARD THINKS','Oswald',56,p.on(WHITE),'ls',1000,wt=600,sp=3)
    R=[('It got on board with one of the crew.','A likely story.'),('It has acid for blood.','No physical evidence.'),('It hides in the air ducts.','So does the cat.'),('There were thousands of eggs.','There is a colony there now. They have not complained.')]
    y=1640
    for a,b in R:
        q=p.para(150,y,a,'CourierPrime-Bold',58,1080,INK,1.25);r=p.para(1330,y,b,'CourierPrime-Regular',58,1000,INK,1.25);y=max(q,r)+34;p.lines([(120,y-14,2360,y-14)],(150,154,144),2);y+=24
    p.lines([(1290,1540,1290,y-38)],(150,154,144),3)
    p.text(120,y+90,'FINDING','Oswald',70,INK,'ls',wt=600)
    p.para(120,y+140,'Flight licence suspended. Psychiatric check every month. The witness may keep the cat.','CourierPrime-Bold',60,2100,INK,1.3)
    p.stamp('LICENCE SUSPENDED',690,y+440,-4,120);p.photo(S('desk'),(0,0,1,1),1000,562,1760,y+650,2,1.15,border=22,tapes=((0,-1,4),))
    p.hand(150,y+740,'I told you so.',font='CaveatBrush',size=190,col=BIRO,rot=3,seed=3,w=1000);p.hand(180,y+870,'Ripley, on the way back out',size=96,col=BIRO,seed=8,w=1000)
    return p.out('show-black' if low else 'show')
def screen(p,cx,cy,R):
    for r in(.34,.67,1.):p.draw(lambda d,r=r:d.arc((cx-R*r,cy-R*r,cx+R*r,cy+R*r),180,360,fill=255,width=5),p.on(GRN),.85)
    p.draw(lambda d:[d.line((cx,cy,cx+R*np.cos(np.radians(t)),cy-R*np.sin(np.radians(t))),fill=255,width=3) for t in(0,30,60,90,120,150,180)],p.on(GRN),.6)
def front(p,k,c):
    screen(p,300,500,288)
    p.cut(S(c['st']),face(c['f']),330,330,300,290,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.2)
    p.draw(lambda d:d.ellipse((130,120,470,460),outline=255,width=10),p.on(GRN),1.)
    p.block(610,230,1130,410,(226,236,222),10,1.)
    p.text(610,110,'CONTACT','ShareTechMono',52,p.on(GRN),'ls');p.text(1130,110,f'{6+k*3}.{k}M','ShareTechMono',72,p.on(AMBER),'rs')
    p.text(610,190,'MOVING TOWARDS THE FOOD','ShareTechMono',36,p.on(GRN),'ls',520)
    p.text(610,486,c['n'].upper(),'Oswald',56,p.on(WHITE),'ls',520,wt=600)
def back(p,k,c):
    p.box(30,30,CW-30,F-30,p.on(GRN),4,16);p.text(70,110,'> '+c['n'].upper(),'ShareTechMono',62,p.on(GRN),'ls',1040)
    job(p,c,70,165,1040,50,'ShareTechMono',p.on((214,240,214)));p.text(70,485,'END OF MESSAGE. TELL NOBODY','ShareTechMono',36,p.on(AMBER),'ls',1040)
def invite(k):
    p=Page(IW,IH,(226,222,206),3340+k,tex='Paper001',amt=.4);p.CREDIT=SHORT
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'][:2]+(1,),1080/900),0,0,1080,900,1.15)
    p.draw(lambda d:hazard(d,0,900,1080,960,44),AMBER);p.draw(lambda d:d.line((0,900,1080,900),fill=255,width=6),INK)
    p.text(540,1090,'DROP ORDERS','SairaStencilOne',130,INK,'ms',960)
    p.lines([(120,1320,960,1320)],INK,4);p.text(540,1390,'You drop with '+c_the(CAST[k]['n']),'Oswald',42,OLIVE,'ms',900,wt=600)
    for y,s in((1560,'HOST'),(1680,'DROP')):p.text(90,y,s,'SairaStencilOne',44,INK,'ls',220);p.lines([(330,y+16,1000,y+16)],INK,3)
    p.text(540,1830,'Aliens, with dinner. Eat before the drop.','Oswald',42,(150,90,10),'ms',920,wt=600);return p
c_the=lambda n:n.replace('The ','the ')
TABLE=(40,44,40);ORDER="cornbread|breadsticks|meatloaf|breakfast burritos|panna cotta|iced coffee"
META={'host': 'the sergeant who runs the mess deck', 'door': ("Door sign: the colony's town sign", "The Hadley's Hope town sign, population 158, with plus dinner guests painted on in red, over a still of the power loader. Aliens tonight."), 'show': ('The inquiry report', 'The inquiry into the loss of the Nostromo: what Ripley said, what the board thinks, and the cat'), 'place': ('Motion tracker place cards', 'Six motion tracker screens with the guest as the blip, and a secret job on the back'), 'game': ('Motion tracker', 'A hunter searches for a hidden spoon while everyone beeps faster as they get close, then trackers for the food'), 'whole': "The Aliens kit laid out flat: the colony's town sign, the inquiry report, motion tracker place cards, a motion tracker game card and drop orders for each phone", 'inside': ["The colony's town sign for the door", 'The inquiry report on the lost ship', 'A motion tracker and a secret job for each guest', 'A motion tracker card for the table', "Drop orders for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
