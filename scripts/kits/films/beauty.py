"""Beauty and the Beast (1991). A bookish young woman is held in an enchanted castle and sees past the Beast to the man inside, helped by a staff of talking household objects.
Showpiece: the castle dining room menu, served by the cutlery. Door: the enchanted castle. Place: castle staff cards with a secret on the back. Game: what am I?, the table asks yes or no questions to find out which household object you are. Invite: a castle dinner invitation."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Beauty and the Beast (1991)";KEY='beauty-and-the-beast-1991';PRE='bb'
STILLS={
 'belle':(39,),
 'beast':(52,),
 'lumiere':(11,),
 'cogsworth':(11,),
 'potts':(36,),
 'gaston':(42,),
 'ballroom':(7,),
 'guest':(32,)
}
CREDIT="Beauty and the Beast (1991), Walt Disney Pictures. Still via TMDB.";SHORT='Beauty and the Beast (1991). Still via TMDB.'
INK=(30,22,40);GOLD=(222,170,50);ROSE=(196,40,60);NAVY=(30,40,96);CREAM=(248,242,228);DARK=(24,22,52)
S=lambda i:f'bb-{i}'
CAST=[dict(n='Belle',st='belle',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You love a good story. Recommend a book or film to every person at the table.'),
 dict(n='The Beast',st='beast',crop=(0.45,0.0,0.95,0.9),g=1.05,job='You are grumpy at first but soft inside. Start dinner gruff and end it as the nicest person here.'),
 dict(n='Lumiere',st='lumiere',crop=(0.35,0.0,0.62,0.92),g=1.05,job='You are a charming host. Present every dish with a big flourish.'),
 dict(n='Cogsworth',st='cogsworth',crop=(0.55,0.15,0.82,0.95),g=1.05,job='You keep everything on time. Announce when each course is ready, to the minute.'),
 dict(n='Mrs Potts',st='potts',crop=(0.3,0.0,0.75,0.9),g=1.05,job='You look after everyone. Offer tea, or a top up, to anyone who looks tired.'),
 dict(n='Gaston',st='gaston',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You think you are the best at everything. Challenge someone to eat their dessert faster than you.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(238,232,220)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[30,22,40]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def rose(p,x,y,s=1.):
    """a little rose, for scores"""
    p.draw(lambda d:d.ellipse((x-13*s,y-26*s,x+13*s,y),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-7*s,y-20*s,x+7*s,y-6*s),200,520,fill=255,width=2),INK,1.)
    p.lines([(x,y,x,y+28*s),(x,y+14*s,x+12*s,y+8*s),(x,y+18*s,x-10*s,y+12*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (224,222,236),4601,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(GOLD,TONER),10,10)
    p.text(1240,460,'THE CASTLE','Oswald',250,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.text(1240,700,'DINNER IS SERVED IN THE GRAND BALLROOM','Oswald',90,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,900,'PLEASE DO NOT TOUCH THE ROSE','Oswald',80,p.on(ROSE,TONER),'ms',2000,wt=600)
    p.photo(S('ballroom'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(NAVY,TONER),6,6)
    p.text(1240,2600,'THE CUTLERY WILL SERVE YOU','Oswald',120,p.on(NAVY,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('An enchanted castle, a very big dinner.','Be kind to the candlestick and the clock.','Beauty and the Beast tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,238,224),4603,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE DINING ROOM','Oswald',190,p.on(GOLD,TONER),'ms',2200,wt=600)
    p.text(1240,560,'TONIGHT THE KITCHEN STAFF PUT ON A SHOW','Oswald',76,p.on(ROSE,TONER),'ms',2200,wt=600)
    p.photo(S('guest'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('THE TAVERN','Eggs, plenty of them'),('FIRST COURSE','Brie, pear and honey toasts'),('MAIN COURSE','Beef bourguignon'),('THE TAVERN','Roast chicken'),('DESSERT','Rose panna cotta'),('DESSERT','Cookies and cream mousse'),('TO DRINK','Apple slush')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',52,p.on(NAVY,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(220,212,200),2)
    p.text(1240,2560,'NAPKIN AROUND YOUR NECK. THE SHOW BEGINS','Oswald',72,p.on(ROSE,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Please do not wind up the clock.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):rose(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(222,222,242),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'CASTLE STAFF','Oswald',34,p.on(NAVY,TONER),'ls',700,wt=600);p.text(CW-70,110,'ROOM '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'DUTY: DINNER SERVICE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your enchantment','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Castle secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(ROSE,TONER),'ls',1060)
THINGS=['A teapot','A clock','A candlestick','A wardrobe','A feather duster','A footstool','A mirror','A piano','A hairbrush','A fork']
def card(p,n):
    c1=(NAVY,ROSE)[n];c2=(ROSE,NAVY)[n]
    p.text(90,240,'What am I?','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'EVERYONE IN THE CASTLE IS SOMETHING','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Secretly pick a household object, like the ideas below. The table asks you yes or no questions to work out what you are. Answer in character. The first person to guess it scores a point, and so do you. Nobody gets it in twenty questions, and you score two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'OBJECT IDEAS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(THINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'ROSES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,156,170),2)
        for q in range(5):rose(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the washing up, by hand.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['belle','beast','lumiere','cogsworth','potts','gaston'];ICR=[(.2,0,.8,1),(.4,0,1,.95),(.3,0,.65,.95),(.5,.1,.85,1),(.25,0,.8,.95),(.15,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(246,238,224),4640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'YOU ARE INVITED','Oswald',80,GOLD,'ms',960,wt=600)
    p.text(80,320,'SEAT '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'THE CASTLE','CourierPrime-Bold',40,ROSE,'rs',400)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'EVENING','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the castle: '+CAST[k]['n'],'BarlowCondensed-Medium',42,NAVY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Beauty and the Beast, with dinner.','BarlowCondensed-Medium',40,ROSE,'ms',940)
    return p
TABLE=(36,32,72);ORDER="eggs|brie toasts|beef bourguignon|roast chicken|panna cotta|mousse|apple slush"
META={'host':'the candlestick who runs the castle kitchen','door':('Door sign: the enchanted castle','A dark castle sign with a still of the grand ballroom from the film. Dinner is served in the ballroom.'),'show':('The castle dining room menu','A castle dining room menu where the kitchen staff put on a show'),'place':('Castle staff place cards','Six castle staff cards with a photo, and a secret on the back'),'game':('What am I?','Pick a secret household object and the table asks yes or no questions to guess it, then roses for the food'),'whole':'The Beauty and the Beast kit laid out flat: a castle door sign, the dining room menu, castle staff place cards, a what am I game card and a castle dinner invitation','inside':['A castle sign for the door','The dining room menu','A castle staff card and a secret for each guest','A what am I card for the table',"A castle invitation for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
