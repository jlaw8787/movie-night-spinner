"""The Truman Show (1998). An insurance man in a perfect seaside town slowly works out that his whole life is a television show and the town is a giant set.
Showpiece: the sponsored dinner menu, every course brought to you by someone. Door: the town gate. Place: cast lists with a secret job on the back. Game: product placement, slip your secret product into conversation without being caught. Invite: a studio audience ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Truman Show (1998)";KEY='the-truman-show-1998';PRE='ts'
STILLS={
 'truman':(14,),
 'sylvia':(35,),
 'christof':(11,),
 'marlon':(46,),
 'control':(45,),
 'sky':(36,),
 'gate':(3,),
 'town':(17,)
}
CREDIT="The Truman Show (1998), Paramount Pictures. Still via TMDB.";SHORT='The Truman Show (1998). Still via TMDB.'
INK=(28,32,44);SKY=(70,140,200);PINK=(226,112,128);NAVY=(30,44,80);CREAM=(248,244,234);DARK=(20,28,48)
S=lambda i:f'ts-{i}'
CAST=[dict(n='Truman',st='truman',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You are starting to notice odd things. Point out anything at the table that seems too perfect.'),
 dict(n='Sylvia',st='sylvia',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You want to tell the truth. Whisper one honest opinion about the food to the person next to you.'),
 dict(n='Christof',st='christof',crop=(0.35,0.0,0.85,1.0),g=1.05,job='You direct everything. Tell people where to sit and when to laugh.'),
 dict(n='Marlon',st='marlon',crop=(0.0,0.0,0.48,1.0),g=1.05,job='You are everyone\'s best mate. Bring the drinks round and say something reassuring.'),
 dict(n='The Control Room',st='control',crop=(0.1,0.0,0.85,1.0),g=1.05,job='You watch every move. Report anything interesting that happens at the other end of the table.'),
 dict(n='The Sky',st='sky',crop=(0.0,0.0,0.7,1.0),g=1.05,job='You are not quite what you seem. Change the topic every time someone gets close to a secret.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,242,248)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[28,32,44]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def cam(p,x,y,s=1.):
    """a little camera, for scores"""
    p.draw(lambda d:d.rectangle((x-22*s,y-14*s,x+16*s,y+16*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-12*s,y-6*s,x+6*s,y+12*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.polygon([(x+16*s,y-4*s),(x+26*s,y-12*s),(x+26*s,y+12*s),(x+16*s,y+6*s)],outline=255,width=2),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (228,238,246),6501,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(252,250,244),10);p.box(120,160,2360,1040,p.on(SKY,TONER),10,10)
    p.text(1240,440,'WELCOME TO SEAHAVEN','Oswald',200,p.on(NAVY,TONER),'ms',2000,wt=600)
    p.text(1240,680,'A LOVELY TOWN. NOTHING TO SEE HERE','Oswald',96,p.on(PINK,TONER),'ms',2000,wt=600)
    p.text(1240,880,'PLEASE SMILE, JUST IN CASE','Oswald',80,INK,'ms',2000,wt=600)
    p.photo(S('gate'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(PINK,TONER),6,6)
    p.text(1240,2600,'DINNER IS LIVE','Oswald',120,p.on(PINK,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Everyone in their places.','The cameras love a full plate.','The Truman Show tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,244,238),6503,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,"TONIGHT'S EPISODE",'Oswald',200,p.on(CREAM,TONER),'ms',2200,wt=600)
    p.text(1240,560,'EVERY COURSE BROUGHT TO YOU BY THE COOK','Oswald',76,p.on(SKY,TONER),'ms',2200,wt=600)
    p.photo(S('town'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('OPENING SCENE','Pepperoni pizza squares'),('OPENING SCENE','Kokoda cups, coconut and lime'),('MAIN EPISODE','Macaroni bake'),('MAIN EPISODE',"Sailor's fish pie"),('THE FINALE','Chocolate cocoa pots'),('AD BREAK','Cold lager')]
    for i,(a,b) in enumerate(L):
        y=1500+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(PINK,TONER),'ls',480);p.text(800,y,b,'BarlowCondensed-Medium',84,INK,'ls',1400)
        p.lines([(260,y+30,2220,y+30)],(214,220,230),2)
    p.text(1240,2560,'PLEASE HOLD YOUR FORK TOWARDS THE CAMERA','Oswald',72,p.on(NAVY,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Ask about tonight\'s product. Then ask again.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):cam(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(220,234,246),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'CAST LIST','Oswald',34,p.on(PINK,TONER),'ls',700,wt=600);p.text(CW-70,110,'CAMERA '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'ROLE: PLAYING YOURSELF','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your direction','BarlowCondensed-Bold',50,p.on(SKY,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Off camera. Tell nobody.','BarlowCondensed-Medium',34,p.on(PINK,TONER),'ls',1060)
def card(p,n):
    c1=(SKY,PINK)[n];c2=(PINK,SKY)[n]
    p.text(90,240,'Product placement','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'SLIP IT IN WITHOUT GETTING CAUGHT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone secretly writes down one everyday product, like toothpaste or a lawnmower, and keeps it hidden. During dinner, slip it into conversation naturally, like it is just chat. If someone calls you out by naming your product, they score. If you get to dessert without being caught, you score two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SECRET PRODUCTS','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Cast member '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',360);p.lines([(480,y+10,1000,y+10)],(150,156,166),2)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'CAMERAS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,166),2)
        for q in range(5):cam(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points washes up, live on air.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['truman','sylvia','christof','marlon','control','sky'];ICR=[(.2,0,.8,1),(.15,0,.8,1),(.3,0,.9,1),(0,0,.5,1),(.05,0,.9,1),(0,0,.75,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(246,244,238),6540+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'STUDIO AUDIENCE','Oswald',80,SKY,'ms',960,wt=600)
    p.text(80,320,'SEAT '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'LIVE TONIGHT','CourierPrime-Bold',40,PINK,'rs',500)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'SHOW','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in the cast: '+CAST[k]['n'],'BarlowCondensed-Medium',42,SKY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Truman Show, with dinner. Smile for the camera.','BarlowCondensed-Medium',40,PINK,'ms',940)
    return p
TABLE=(24,32,52);ORDER="pizza squares|kokoda cups|macaroni bake|fish pie|cocoa pots|lager"
META={'host':'the director of a very big television show','door':('Door sign: welcome to Seahaven','A perfect seaside town welcome sign with a still of the hero waving at the town gate from the film. Please smile, just in case.'),'show':("Tonight's episode menu","A television episode menu with every course brought to you by the cook"),'place':('Cast list place cards','Six cast list cards with a photo, and a secret direction on the back'),'game':('Product placement','Slip a secret everyday product into dinner chat without being caught, then cameras for the food'),'whole':'The Truman Show kit laid out flat: a welcome to Seahaven door sign, the episode menu, cast list place cards, a product placement game card and a studio audience invite','inside':['A welcome to Seahaven sign for the door',"Tonight's episode menu",'A cast list card and a secret direction for each guest','A product placement card for the table',"A studio audience ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
