"""Superman (1978). A baby from a dying planet grows up on a Kansas farm and becomes a hero in Metropolis, hiding behind a pair of glasses at a newspaper.
Showpiece: the Daily Planet canteen menu as front page headlines. Door: the Kent farm in Smallville. Place: press passes with a secret identity on the back. Game: spot the change, someone changes one thing about how they look and the table spots it. Invite: a press call."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Superman (1978)";KEY='superman-1978';PRE='sm'
STILLS={
 'clark':(38,),
 'lois':(37,),
 'lex':(32,),
 'jorel':(26,),
 'hero':(33,),
 'farm':(23,)
}
CREDIT="Superman (1978), Warner Bros. Still via TMDB.";SHORT='Superman (1978). Still via TMDB.'
INK=(20,22,30);BLUE=(30,70,150);RED=(200,40,40);GOLD=(236,190,50);CREAM=(246,242,230);DARK=(18,28,60)
S=lambda i:f'sm-{i}'
CAST=[dict(n='Clark',st='clark',crop=(0.12,0.0,0.5,0.75),g=1.05,job='You are a little clumsy and very polite. Apologise for something tiny at least three times tonight.'),
 dict(n='Lois',st='lois',crop=(0.45,0.0,0.95,0.8),g=1.05,job='You are a top reporter. Interview the cook about how dinner was made.'),
 dict(n='Lex',st='lex',crop=(0.25,0.0,0.85,1.0),g=1.05,job='You think you are the cleverest person here. Brag about a big plan you have for this year.'),
 dict(n='Jor-El',st='jorel',crop=(0.18,0.0,0.56,0.55),g=1.05,job='You are wise and serious. Give a short speech before dessert about why family matters.'),
 dict(n='The Hero',st='hero',crop=(0.22,0.05,0.78,0.8),g=1.05,job='You are always ready to help. Jump up first whenever something needs doing.'),
 dict(n='The Farm',st='farm',crop=(0.2,0.4,0.9,1.0),g=1.05,job='You are down to earth. Tell the table about the best home cooked meal you ever had.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(234,236,226)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[20,22,30]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def specs(p,x,y,s=1.):
    """a little pair of glasses, for scores"""
    p.draw(lambda d:d.rounded_rectangle((x-27*s,y-10*s,x-5*s,y+10*s),5*s,outline=255,width=3),INK,1.)
    p.draw(lambda d:d.rounded_rectangle((x+5*s,y-10*s,x+27*s,y+10*s),5*s,outline=255,width=3),INK,1.)
    p.lines([(x-5*s,y-3*s,x+5*s,y-3*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (236,226,200),4201,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(250,246,234),10);p.box(120,160,2360,1040,p.on(RED,TONER),10,10)
    p.text(1240,460,'THE KENT FARM','Oswald',230,INK,'ms',2000,wt=600)
    p.text(1240,700,'SMALLVILLE, KANSAS. FRESH CORN TODAY','Oswald',92,p.on(BLUE,TONER),'ms',2000,wt=600)
    p.text(1240,900,'WIPE YOUR BOOTS. SUPPER IS ON','Oswald',80,p.on(RED,TONER),'ms',2000,wt=600)
    p.photo(S('farm'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(BLUE,TONER),6,6)
    p.text(1240,2600,'FARM COOKING TONIGHT','Oswald',120,p.on(BLUE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Raised on a farm, fed on good food.','Strangers from far away are welcome here.','Superman tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,238,228),4203,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.text(1240,260,'THE DAILY PLANET','Oswald',180,INK,'ms',2200,wt=600)
    p.lines([(200,360,2280,360),(200,374,2280,374)],INK,4)
    p.text(1240,470,'CANTEEN EDITION. HOT OFF THE GRILL','CourierPrime-Bold',56,p.on(RED,TONER),'ms',2200)
    p.photo(S('clark'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('FARM NEWS','Corn on the cob'),('SCIENCE','Glowing green jelly'),('LOCAL','Ma Kent\'s fried chicken'),('BUSINESS','Lobster thermidor'),('WORLD','Ice fortress meringues'),('NEWSROOM','Glazed doughnuts'),('LATE EDITION','Iced coffee malted')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',54,p.on(BLUE,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(208,206,198),2)
    p.text(1240,2560,'STOP THE PRESSES. DINNER IS SERVED','Oswald',74,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Reporters eat first. Editors pay.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):specs(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,224,240),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'PRESS PASS','Oswald',34,p.on(BLUE,TONER),'ls',700,wt=600);p.text(CW-70,110,'DESK '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'BEAT: DINNER AND A FILM','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your secret identity','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Off the record. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
CHANGES=['Take off your glasses','Roll up one sleeve','Swap a ring to another finger','Untuck your shirt','Change your hair parting','Take off a watch','Turn your collar up','Swap seats with your drink','Put your hair up','Tuck a napkin in your collar']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Spot the change','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'A NEW LOOK CAN FOOL ANYONE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Everyone takes a good look at you. Leave the room for thirty seconds and change one thing about how you look, like the ideas below. Come back in. The first person to spot the change scores a point. Nobody spots it in a minute, and you score two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'CHANGE IDEAS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CHANGES):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'GLASSES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,154,164),2)
        for q in range(5):specs(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the late shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['clark','lois','lex','jorel','hero','farm'];ICR=[(.1,0,.55,.8),(.42,0,.95,.85),(.2,0,.85,1),(.15,0,.6,.6),(.2,.05,.8,.8),(.1,.3,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(240,238,228),4240+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'PRESS CALL','Oswald',84,GOLD,'ms',960,wt=600)
    p.text(80,320,'STORY '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'METROPOLIS','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'REPORTER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'STORY','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the story: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Superman, with dinner. Front page news.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(22,32,64);ORDER="corn on the cob|green jelly|fried chicken|lobster thermidor|meringues|doughnuts|iced coffee malted"
META={'host':'the editor of the Daily Planet','door':('Door sign: the Kent farm in Smallville','A farm sign for the Kent farm in Smallville, Kansas, with a still of the wheat fields from the film. Supper is on.'),'show':('The Daily Planet canteen menu','A newspaper front page menu with the night\'s dishes as news sections'),'place':('Press pass place cards','Six press passes with a photo, and a secret identity on the back'),'game':('Spot the change','Leave the room, change one thing about how you look, and the table spots it, then glasses for the food'),'whole':'The Superman kit laid out flat: a Kent farm door sign, the Daily Planet canteen menu, press pass place cards, a spot the change game card and a press call invite','inside':['A Kent farm sign for the door','The Daily Planet canteen menu','A press pass and a secret identity for each guest','A spot the change card for the table',"A press call for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
