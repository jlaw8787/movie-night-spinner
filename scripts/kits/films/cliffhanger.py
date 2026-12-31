"""Cliffhanger (1993). A mountain rescue climber is pulled back up the Rockies to face a gang of thieves hunting for cases of stolen cash in the snow.
Showpiece: Gabe's route up the mountain, drawn on a photo of the face. Door: the side of the rescue helicopter. Place: a thousand dollar note. Game: rope team. Invite: the ranger station's radio log."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Cliffhanger (1993)";KEY='cliffhanger-1993';PRE='ch'
STILLS={'gabe':(24,),'jessie':(16,),'qualen':(23,),'heli':(26,),'hal':(21,),'peak':(4,),'bill':(13,),'jump':(27,)
}
CREDIT="Cliffhanger (1993), Carolco Pictures. Still via TMDB.";SHORT='Cliffhanger (1993). Still via TMDB.'
INK=(24,30,38);ICE=(70,140,190);ORANGE=(222,92,36);GRANITE=(110,116,124);CREAM=(242,244,246);DARK=(26,34,46)
S=lambda i:f'ch-{i}'
ICE=(70,140,190);ORANGE=(222,92,36);CREAM=(242,244,246);DARK=(26,34,46);NOTE=(214,222,200);GREEN=(46,84,62);FIRE=(204,52,34)
CAST=[dict(n='Gabe',st='gabe',f=(.45,.42,.66),job='You are the rescue climber. Help anyone who is struggling to reach a dish across the table.'),
 dict(n='Jessie',st='jessie',f=(.74,.45,.56),job='You know these mountains best. Tell everyone the best place to go walking near home.'),
 dict(n='Qualen',st='qualen',f=(.49,.3,.62),job='You only care about the loot. Try to collect the most bread rolls on your side of the table.'),
 dict(n='The Rescue Chopper',st='heli',f=(.55,.32,.64),job='You swoop in when needed. Refill any empty glass before anyone asks.'),
 dict(n='The Big Jump',st='jump',f=(.44,.4,.72),job='You never look before you leap. Be first to try every dish, no questions asked.'),
 dict(n='The Peak',st='peak',f=(.5,.35,.7),job='You are very cold and very high up. Ask for an extra blanket or a warm drink.')]
stock=lambda k:NOTE
NAME=dict(x=640,y=316,w=440,s=112)
FIELDS=dict(guest=dict(x=540,y=560,w=820,s=116,f='felt',rot=-1,col=[24,30,38],a='m'),host=dict(x=330,y=1560,w=600,s=78),day=dict(x=330,y=1680,w=340,s=78),time=dict(x=800,y=1680,w=200,s=78))
GSTOCK=[CREAM,(230,236,242)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def peak(p,x,y,s=1.):
    """a little mountain peak, for scores"""
    p.draw(lambda d:d.polygon([(x-24*s,y+18*s),(x-4*s,y-22*s),(x+6*s,y-4*s),(x+12*s,y-12*s),(x+24*s,y+18*s)],outline=255,width=3),INK,1.)
def card(p,n):
    c1=(ICE,ORANGE)[n];c2=(ORANGE,ICE)[n]
    p.text(90,240,'Rope team','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'HESITATE AND YOU DROP OFF','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone is tied to the same rope. The leader says any word. Going round the table, each person says a new word that starts with the last letter of the word before. Take more than three seconds, or repeat a word, and you drop off the rope. Last climber still hanging on wins the round.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'ROUNDS WON','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Climber '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',320);p.lines([(440,y+10,1000,y+10)],(150,154,162),2)
    p.text(90,1450,'BEST WORD OF THE NIGHT','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PEAKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,154,162),2)
        for q in range(5):peak(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'First off the rope carries the dishes down the mountain.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,FIRE,6401,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.block(0,300,2480,1150,WHITE,0,1.);p.block(0,340,2480,372,FIRE,0,1.,0);p.block(0,1078,2480,1110,FIRE,0,1.,0)
    p.text(1240,980,'RESCUE','ArchivoBlack',560,p.on(DARK),'ms',2160)
    p.r=[p.draw(lambda d:d.ellipse((x-16,y-16,x+16,y+16),outline=255,width=5),p.on((120,26,20))) for y in(150,3390) for x in range(120,2480,140)]
    p.bleed(S('heli'),(0,.04,1,.96),0,1300,2480,1290,1.05)
    for i,t in enumerate(('Keep your head down on the way in.','One dinner winched up at a time.')):p.text(1240,2790+i*150,t,'BarlowCondensed-Medium',130,p.on(WHITE),'ms',2150)
    p.text(1240,3190,'CLIFFHANGER TONIGHT, WITH DINNER','Oswald',118,p.on((255,214,120)),'ms',2150,wt=600)
    return p.out('door-black' if low else 'door')
def tag(p,x,y,w,n,a,b,rot,seed):
    def f(q):
        q.text(34,96,n,'ArchivoBlack',74,q.on(FIRE),'ls');q.text(34+width(n,'ArchivoBlack',74)+26,92,a,'Oswald',58,INK,'ls',w-200,wt=600);q.hand(36,186,b,size=92,col=BIRO,seed=seed,w=w-70)
    p.slip(x,y,w,230,rot,(250,248,238),f,seed)
def show(low):
    p=Page(2480,3508,(20,26,34),6403,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.C[:]=p.still(S('peak'),(.19,0,.59,1),2480,3508,1.45,5,.9,True)*(1+p.g*.25)[...,None]
    R=[(560,3080),(700,2800),(620,2560),(900,2330),(1240,2200),(1180,1930),(1420,1700),(1700,1560),(1660,1250),(1500,1010),(1560,760),(1610,520)]
    t=np.linspace(0,len(R)-1,160);Q=np.stack([np.interp(t,range(len(R)),[v[i] for v in R]) for i in(0,1)],1);Q=np.stack([blur(Q[:,i:i+1].astype(np.float32),3)[:,0] for i in(0,1)],1)
    lw=p.low;p.low=False;path(p,Q,(255,255,255),26,70);path(p,Q,(240,84,40),14,70)
    for x,y in(R[2],R[4],R[6],R[8],R[10]):p.draw(lambda d:d.ellipse((x-34,y-34,x+34,y+34),fill=255),(255,255,255),1.);p.draw(lambda d:d.ellipse((x-22,y-22,x+22,y+22),fill=255),(240,84,40),1.)
    p.low=lw
    def ttl(q):
        q.text(60,190,'THE ROUTE','ArchivoBlack',170,INK,'ls',1240);q.text(62,275,'AS CLIMBED. NOT RECOMMENDED','Oswald',66,q.on(FIRE),'ls',1240,wt=600,sp=2);q.lines([(62,310,1290,310)],INK,6)
        q.hand(62,420,'one jacket short, one rope short, on time',size=104,seed=3,w=1220)
    p.slip(860,280+0,1350,470,-1.5,(250,248,238),ttl,4)
    tag(p,1290,2640,1000,'1','The bridge','it was here this morning',2,3);tag(p,1880,2210,980,'2','The chimney','in a T-shirt. they kept my jacket',-2,6);tag(p,700,1660,1000,'3','The ledge','burned some money, stayed warm',2,9);tag(p,900,1230,1000,'4','The ladder','mind the helicopter',-2,12);tag(p,760,800,980,'5','The overhang','do not look down. I looked down',1.5,15)
    p.photo(S('bill'),(.1,.02,.98,.98),720,440,1930,3010,3,1.25,border=26,tapes=((0,-1,4),));
    def end(q):q.hand(560,120,'found the cash. dinner is on me',size=116,seed=5,a='m',w=1040)
    p.slip(690,3290,1120,180,-1,(255,240,150),end,8)
    return p.out('show-black' if low else 'show')
def guil(p,x0,y0,x1,y1,col,n=9,amp=16):
    x=np.linspace(x0,x1,240)
    for i in range(n):path(p,np.c_[x,(y0+y1)/2+(y1-y0)/2*np.sin((x-x0)/(x1-x0)*np.pi*6+i*np.pi/n)],col,2)
def front(p,k,c):
    G=p.on(GREEN);p.box(26,26,CW-26,F-26,G,8);p.box(42,42,CW-42,F-42,G,3)
    guil(p,70,66,CW-70,112,G,7);guil(p,70,F-112,CW-70,F-66,G,7)
    p.cut(S(c['st']),face(c['f'],.82),320,384,350,F//2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.1,sat=.35);p.draw(lambda d:[d.ellipse((190-j,F//2-192-j,510+j,F//2+192+j),outline=255,width=5) for j in(0,14)],G)
    for x,y in((110,F//2-70),(110,F//2+110)):p.text(x,y,'1000','DMSerifDisplay',64,G,'ms',130)
    p.text(850,170,'ONE THOUSAND DINNERS','DMSerifDisplay',52,G,'ms',560);p.block(600,196,1100,356,WHITE,6,1.);p.text(850,424,c['n'],'DMSerifDisplay',56,G,'ms',500)
def back(p,k,c):
    G=p.on(GREEN);p.box(26,26,CW-26,F-26,G,8);p.hand(CW/2,146,'Want to trade?',font='PermanentMarker',size=104,col=FELT,seed=k+3,a='m')
    job(p,c,90,196,1000,58,'BarlowCondensed-Medium',lead=1.22);p.text(CW/2,482,'Not legal tender. Good for one job tonight.','DMSerifDisplay',40,G,'ms',960)
CALL=['Base, this is Gabe. Save me a plate.','Base to Jessie. Kettle is on.','Unknown voice asking about three cases.','Chopper inbound. It smells dinner.','Climber in the air. Set another place.','Snow on the peak. Soup on the stove.']
def invite(k):
    p=Page(IW,IH,(240,240,228),6440+k,tex='Paper001',amt=.45);p.CREDIT=SHORT
    p.text(70,150,'RADIO LOG','ArchivoBlack',116,INK,'ls',800);p.text(1010,150,'CH '+str(9+k),'CourierPrime-Bold',54,p.on(FIRE),'rs');p.text(72,220,'RANGER STATION, ROCKY MOUNTAIN RESCUE','Oswald',42,INK,'ls',930,wt=500,sp=2);p.lines([(70,254,1010,254)],INK,8)
    p.lines([(70,y,1010,y) for y in(400,600,740)],(150,160,170),3);p.lines([(290,254,290,400),(290,640,290,740)],(150,160,170),3)
    p.text(84,346,'WEATHER','Oswald',40,INK,'ls',190,wt=600);p.hand(320,356,'bad, then worse',size=88,seed=k+1)
    p.text(84,452,'CALLING','Oswald',40,INK,'ls',wt=600)
    p.text(84,694,'OVER','Oswald',40,INK,'ls',wt=600);p.hand(320,704,'dinner, then the film',size=88,seed=k+5,w=670)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],760/520),760,520,540,1060,(1.4,-1.6,1.2,-1.4,1.6,-1.2)[k],1.08,border=22)
    p.hand(540,1450,CALL[k],size=88,seed=k+9,a='m',w=950)
    for y,s in((1560,'HOST'),(1680,'WHEN')):p.text(84,y,s,'Oswald',46,INK,'ls',wt=600);p.lines([(320,y+18,1010,y+18)],INK,3)
    p.text(540,1830,'CLIFFHANGER. HOLD ON TIGHT','Oswald',60,p.on(FIRE),'ms',940,wt=600);return p
TABLE=(28,36,48);ORDER="trout pate|pumpkin soup|beef jerky|maple chicken|sirloin|apple strudel|buttered rum"
META={'host':'the ranger keeping the soup warm at the rescue station','door':('Door sign: the rescue helicopter','The red side of the rescue helicopter with a still of it over the mountains. Keep your head down on the way in.'),'show':('The route up the mountain','Gabe\'s route drawn on a photo of the cliff in five stages, from the bridge that is gone to the overhang, with a note about the cash'),'place':('Thousand dollar place cards','Six thousand dollar notes with the photo in the oval, and a job on the back'),'game':('Rope team','A word chain where each word starts with the last letter of the one before, and anyone who hesitates drops off the rope, then peaks for the food'),'whole':'The Cliffhanger kit laid out flat: a rescue helicopter door sign, the route up the mountain, thousand dollar place cards, a rope team game card and a page of the radio log','inside':['The rescue helicopter for the door','The route up the mountain','A thousand dollar note and a job for each guest','A rope team card for the table',"A page of the radio log for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
