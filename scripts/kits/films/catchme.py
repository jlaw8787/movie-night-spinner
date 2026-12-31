"""Catch Me If You Can (2002). A young con artist poses as an airline pilot, a doctor and a lawyer, writing forged cheques, while a patient FBI agent chases him around the world.
Showpiece: the first class cabin menu. Door: the airport terminal departure board. Place: fake ID cards with a secret on the back. Game: bluff the expert, pretend to be an expert in a job you have never done. Invite: a first class boarding pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Catch Me If You Can (2002)";KEY='catch-me-if-you-can-2002';PRE='cm'
STILLS={
 'frank':(30,),
 'carl':(33,),
 'dad':(11,),
 'pilots':(8,),
 'doctor':(9,),
 'cheque':(39,),
 'terminal':(32,)
}
CREDIT="Catch Me If You Can (2002), DreamWorks Pictures. Still via TMDB.";SHORT='Catch Me If You Can (2002). Still via TMDB.'
INK=(20,24,36);NAVY=(26,50,100);SKY=(90,150,210);GOLD=(200,150,50);CREAM=(246,242,232);DARK=(16,24,44)
S=lambda i:f'cm-{i}'
CAST=[dict(n='Frank',st='frank',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You can talk your way into anything. Convince someone to swap seats with you.'),
 dict(n='Carl',st='carl',crop=(0.12,0.0,0.62,1.0),g=1.05,job='You never give up. Find out one secret about each guest before dessert.'),
 dict(n='Frank\'s Dad',st='dad',crop=(0.3,0.0,0.85,1.0),g=1.05,job='You are a smooth talker with a big story. Tell one tale about how you met somebody famous.'),
 dict(n='The Pilot',st='pilots',crop=(0.3,0.0,0.75,1.0),g=1.05,job='You love a uniform. Announce each course like a flight captain.'),
 dict(n='The Doctor',st='doctor',crop=(0.3,0.0,0.68,1.0),g=1.05,job='You sound very sure of yourself. Give a confident medical opinion about dessert.'),
 dict(n='The Cheque',st='cheque',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You look official. Offer to pay for dinner with an IOU written on a napkin.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(230,236,244)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[20,24,36]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def plane(p,x,y,s=1.):
    """a little plane, for scores"""
    p.lines([(x-26*s,y,x+24*s,y),(x+24*s,y,x+28*s,y-3*s),(x-4*s,y,x-14*s,y-20*s),(x+4*s,y,x-6*s,y-20*s),(x-14*s,y-20*s,x-6*s,y-20*s),(x-4*s,y,x-14*s,y+20*s),(x+4*s,y,x-6*s,y+20*s),(x-14*s,y+20*s,x-6*s,y+20*s),(x-24*s,y,x-28*s,y-10*s),(x-28*s,y-10*s,x-20*s,y)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (222,228,236),5401,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(GOLD,TONER),10,10)
    p.text(1240,420,'DEPARTURES','Oswald',250,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,640,'FLIGHT 1963 TO DINNER. ON TIME','CourierPrime-Bold',96,p.on(GOLD,TONER),'ms',2000)
    p.text(1240,820,'GATE: THE DINING ROOM. FIRST CLASS ONLY','CourierPrime-Bold',72,p.on(SKY,TONER),'ms',2000)
    p.photo(S('terminal'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(NAVY,TONER),6,6)
    p.text(1240,2600,'FIRST CLASS SERVICE TONIGHT','Oswald',120,p.on(NAVY,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Bring your best uniform. Any uniform.','All cheques checked twice at the door.','Catch Me If You Can tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (242,240,232),5403,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'FIRST CLASS','Oswald',210,p.on(GOLD,TONER),'ms',2200,wt=600)
    p.text(1240,560,'CABIN SERVICE. YOUR CAPTAIN RECOMMENDS','Oswald',76,p.on(NAVY,TONER),'ms',2200,wt=600)
    p.photo(S('pilots'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('TAKE OFF','Shrimp cocktail'),('CRUISING','Crab beignets'),('THE AISLE CART','Filet mignon'),('DESCENT','Pots de creme'),('LANDING','Manhattan')]
    for i,(a,b) in enumerate(L):
        y=1560+i*170;p.text(260,y,a,'CourierPrime-Bold',58,p.on(SKY,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',90,INK,'ls',1440)
        p.lines([(260,y+34,2220,y+34)],(214,214,214),2)
    p.text(1240,2560,'ALL MEALS PAID IN FULL. PROBABLY','Oswald',74,p.on(NAVY,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Tray tables up when the captain walks by.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):plane(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,224,240),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'IDENTITY CARD','Oswald',34,p.on(NAVY,TONER),'ls',700,wt=600);p.text(CW-70,110,'NO. '+str(1963+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'OCCUPATION: DINNER GUEST','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your cover story','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Strictly off the record. Tell nobody.','BarlowCondensed-Medium',34,p.on(NAVY,TONER),'ls',1060)
JOBS=['Airline pilot','Brain surgeon','Lawyer','Astronaut','Zookeeper','Chef','Deep sea diver','Wine expert','Detective','Opera singer']
def card(p,n):
    c1=(NAVY,GOLD)[n];c2=(GOLD,NAVY)[n]
    p.text(90,240,'Bluff the expert','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TALK LIKE YOU KNOW WHAT YOU ARE DOING','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. The person on your right picks a job below that you have never done. Everyone else asks you three questions about your work. Answer with total confidence. Then the table votes: hired or caught. If most say hired, you score two points. If most say caught, everyone who voted caught scores one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'JOBS TO FAKE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(JOBS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PLANES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,170),2)
        for q in range(5):plane(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes, for real this time.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['frank','carl','dad','pilots','doctor','cheque'];ICR=[(.2,0,.8,1),(.1,0,.7,1),(.25,0,.9,1),(.25,0,.8,1),(.25,0,.75,1),(.05,0,.95,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(242,240,232),5440+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'BOARDING PASS','Oswald',84,GOLD,'ms',960,wt=600)
    p.text(80,320,'SEAT '+str(1+k)+'A','CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'FIRST CLASS','CourierPrime-Bold',40,NAVY,'rs',400)
    p.text(80,450,'PASSENGER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'FLIGHT','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on board: '+CAST[k]['n'],'BarlowCondensed-Medium',42,NAVY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Catch Me If You Can, with dinner. Boarding at seven.','BarlowCondensed-Medium',38,NAVY,'ms',940)
    return p
TABLE=(18,28,50);ORDER="shrimp cocktail|crab beignets|filet mignon|pots de creme|Manhattan"
META={'host':'the captain of the first class cabin','door':('Door sign: the airport departures board','A dark airport departures sign with a still of the terminal from the film. First class only.'),'show':('The first class cabin menu','A first class airline cabin menu with the night\'s dishes from take off to landing'),'place':('Identity card place cards','Six identity cards with a photo, and a cover story on the back'),'game':('Bluff the expert','Pretend to be an expert in a job you have never done while the table quizzes you, then planes for the food'),'whole':'The Catch Me If You Can kit laid out flat: a departures door sign, the first class cabin menu, identity card place cards, a bluff the expert game card and a boarding pass invite','inside':['A departures sign for the door','The first class cabin menu','An identity card and a cover story for each guest','A bluff the expert card for the table',"A boarding pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
