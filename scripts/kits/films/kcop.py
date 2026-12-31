"""Kindergarten Cop (1990). A tough city detective goes undercover as a kindergarten teacher in a small Oregon town, and the class runs rings around him.
Showpiece: the class lunch menu chalkboard. Door: the kindergarten classroom door. Place: gold star cubby labels. Game: teacher says, the classroom version of follow the leader. Invite: a permission slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Kindergarten Cop (1990)";KEY='kindergarten-cop-1990';PRE='kc'
STILLS={
 'kimble':(7,),
 'joyce':(9,),
 'principal':(6,),
 'crisp':(11,),
 'room':(16,),
 'city':(5,)
}
CREDIT="Kindergarten Cop (1990), Universal Pictures. Still via TMDB.";SHORT='Kindergarten Cop (1990). Still via TMDB.'
INK=(28,26,24);RED=(210,50,46);BLUE=(40,96,180);YEL=(250,206,60);GREEN=(40,110,70);CREAM=(250,246,234);BOARD=(34,64,48)
S=lambda i:f'kc-{i}'
CAST=[dict(n='Mr Kimble',st='kimble',crop=(0.25,0.0,0.85,1.0),g=1.05,job='You are strict but you care. Make up one class rule for dinner, then give everyone a gold star for keeping it.'),
 dict(n='Joyce',st='joyce',crop=(0.3,0.0,0.85,1.0),g=1.05,job='You are kind and patient. Help anyone at the table who is struggling with their food or their chair.'),
 dict(n='Miss Schlowski',st='principal',crop=(0.0,0.1,0.4,1.0),g=1.05,job='You run the school. Ring the bell, in any way you like, when it is time for each course.'),
 dict(n='Cullen Crisp',st='crisp',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You are always up to something. Try to sneak an extra dessert without anybody noticing.'),
 dict(n='The Classroom',st='room',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You are noisy and happy. Make sure the table is never too quiet for too long.'),
 dict(n='The Detective',st='city',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You notice everything. At dessert, tell the table one thing you spotted that nobody else did.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(246,242,228)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[28,26,24]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def star(p,x,y,s=1.,fill=None):
    """a gold star, for scores"""
    import math
    P=[]
    for i in range(10):
        r=(24 if i%2==0 else 10)*s;a=math.radians(-90+i*36);P.append((x+r*math.cos(a),y+r*math.sin(a)))
    if fill and not p.low:p.draw(lambda d:d.polygon(P,fill=255),fill,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=3),INK,1.)
def letters(p,y):
    cols=[RED,BLUE,YEL,GREEN]
    for i,ch in enumerate('ABCDEFGHIJ'):
        x=170+i*215;p.block(x,y,x+170,y+170,cols[i%4] if not p.low else (255,255,255),14);p.box(x,y,x+170,y+170,INK,3,14)
        p.text(x+85,y+130,ch,'Bevan',110,p.on(CREAM,INK),'ms',160)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (240,236,224),3101,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    letters(p,120)
    p.block(160,380,2320,1100,CREAM,10);p.box(160,380,2320,1100,p.on(BLUE,TONER),6,10)
    p.text(1240,620,'KINDERGARTEN','Bevan',210,p.on(RED,TONER),'ms',2000)
    p.text(1240,840,'ROOM 4. PLEASE WALK, DO NOT RUN','Oswald',100,p.on(BLUE,TONER),'ms',2000,wt=600)
    p.text(1240,1010,'GROWN UPS WELCOME TONIGHT','Oswald',80,INK,'ms',2000,wt=600)
    p.photo(S('room'),(.0,.0,1,1),1700,956,1240,1800,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2480,2240,3300,CREAM,6);p.box(240,2480,2240,3300,p.on(GREEN,TONER),6,6)
    p.text(1240,2660,'TODAY\'S LESSON: DINNER','Oswald',120,p.on(GREEN,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Hang your coat on a hook.','Wash your hands. Sit in a circle.','Kindergarten Cop tonight, with dinner.')):p.text(1240,2860+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (224,206,170),3103,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.block(160,140,2320,3360,BOARD if not p.low else (255,255,255),10);p.box(160,140,2320,3360,p.on((150,100,50),TONER),24,10)
    W=p.on(CREAM,INK)
    p.hand(1240,380,'Class lunch menu',font='GochiHand',size=170,col=W,seed=2,a='m',w=2000)
    p.hand(1240,560,'Eat your crusts. Say thank you.',font='GochiHand',size=84,col=p.on(YEL,INK),seed=3,a='m',w=2000)
    p.photo(S('kimble'),(.0,0,1,1),960,540,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=['Crackers and cheese','Fruit cups','Smoked salmon dip and rye crackers','Fish sticks','Sirloin steak and loaded potatoes','Class cupcakes','Chocolate malt milkshake']
    for i,t in enumerate(L):
        y=1440+i*140;star(p,330,y-24,1.6,fill=YEL);p.hand(420,y,t,font='GochiHand',size=82,col=W,seed=10+i,a='l',w=1800)
    p.hand(1240,2520,'Gold star for clean plates',font='GochiHand',size=96,col=p.on(YEL,INK),seed=20,a='m',w=2000)
    for i,ch in enumerate('ABC'):p.hand(500+i*120,3150,ch,font='GochiHand',size=110,col=W,seed=30+i,a='m',w=200)
    p.hand(1640,3150,'1 2 3',font='GochiHand',size=110,col=W,seed=40,a='m',w=600)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,[(252,224,222),(220,232,250),(252,240,200),(214,236,220),(252,224,222),(220,232,250)][k],0)
    p.block(460,140,CW-60,350,CREAM,14);p.box(460,140,CW-60,350,INK,3,14)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    star(p,CW-110,90,1.4,fill=YEL)
    p.text(470,110,'MY CUBBY','Oswald',34,p.on(RED,TONER),'ls',600,wt=600)
    p.text(470,410,'ROOM 4. HANG YOUR COAT HERE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,BLUE,0)
    p.text(60,86,'Note from the teacher','BarlowCondensed-Bold',50,p.on(YEL,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'This is our secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
CMD=['Touch your nose','Pat your head','Wave at the host','Stand up','Sit down','Clap twice','Hands on your shoulders','Point at the ceiling','Hop on one foot','Touch your toes','Make a silly face','Say your name backwards']
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,240,'Teacher says','Bevan',140,c1,'ls',1480)
    p.text(90,360,'ONE TEACHER. EVERYONE ELSE IS THE CLASS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The teacher calls out actions, fast. Only do it if the teacher starts with: teacher says. If the teacher just says clap twice and you clap, you are out. Last one standing scores a point and becomes the next teacher.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,780,'ACTIONS TO CALL','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CMD):
        x=110+(i%2)*740;y=860+(i//2)*85
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'GOLD STARS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):star(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points packs away the toys: clearing the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['kimble','joyce','principal','crisp','room','city'];ICR=[(.2,0,.9,1),(.2,0,.9,1),(0,0,.45,1),(.1,0,.9,1),(0,0,1,1),(.15,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(250,246,234),3140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,RED,0)
    p.text(540,130,'PERMISSION SLIP','Bevan',70,CREAM,'ms',960)
    p.text(80,320,'ROOM 4','CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'PLEASE SIGN','CourierPrime-Bold',40,BLUE,'rs',400)
    p.text(80,450,'STUDENT','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'EXCURSION','CourierPrime-Bold',36,INK,'ls',320);p.text(420,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',580)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in our class: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Kindergarten Cop, with dinner. Bring a snack.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(60,40,30);ORDER="crackers and cheese|fruit cups|salmon dip|fish sticks|sirloin|cupcakes|milkshake"
META={'host':'the teacher in charge of Room 4','door':('Door sign: the kindergarten classroom','A bright kindergarten Room 4 door sign with alphabet blocks and the classroom from the film. Kindergarten Cop tonight.'),'show':('The class lunch menu chalkboard','A chalkboard class lunch menu with the night\'s dishes and gold stars for clean plates'),'place':('Gold star cubby label place cards','Six cubby labels with the photo and a gold star, and a note from the teacher on the back'),'game':('Teacher says','The teacher calls actions fast and you only do them after teacher says, then gold stars for the food'),'whole':'The Kindergarten Cop kit laid out flat: a classroom door sign, the chalkboard lunch menu, cubby label place cards, a teacher says game card and a permission slip invite','inside':['A classroom sign for the door','The chalkboard lunch menu','A cubby label and a secret job for each guest','A teacher says card for the table',"A permission slip for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
