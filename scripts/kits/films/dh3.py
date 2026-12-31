"""Die Hard with a Vengeance (1995). A detective and a Harlem shopkeeper race around New York on one very long hot day, answering riddles at payphones.
Showpiece: the corner bodega menu board. Door: a city payphone, calls taken here. Place: a phone message slip. Game: riddles against the clock, plus a water jug puzzle. Invite: a while you were out message."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Die Hard with a Vengeance (1995)";KEY='die-hard-with-a-vengeance-1995';PRE='dv'
STILLS={
 'john':(11,),
 'zeus':(6,),
 'phone':(2,),
 'traffic':(22,),
 'harbour':(23,),
 'park':(25,)
}
CREDIT="Die Hard with a Vengeance (1995), 20th Century Fox. Still via TMDB.";SHORT='Die Hard with a Vengeance (1995). Still via TMDB.'
INK=(22,22,24);BLUE=(30,80,150);RED=(204,52,36);CREAM=(246,242,230);YEL=(244,200,40);STEEL=(110,120,130)
S=lambda i:f'dv-{i}'
CAST=[dict(n='John McClane',st='john',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You are having a very long day. Sigh loudly once during dinner, then carry on like a hero.'),
 dict(n='Zeus',st='zeus',crop=(0.3,0.0,0.85,1.0),g=1.05,job='You did not ask to be here. Question every plan at the table tonight, then help anyway.'),
 dict(n='The Payphone',st='phone',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You always ring at the worst time. Ask someone a riddle just as they take a big bite.'),
 dict(n='The Traffic',st='traffic',crop=(0.2,0.0,0.85,1.0),g=1.1,job='You slow everyone down. Whenever food is passed around, make it stop at you first.'),
 dict(n='The Harbour',st='harbour',crop=(0.2,0.0,0.85,1.0),g=1.1,job='You are calm and cool. When the table gets loud, bring the volume back down with a quiet word.'),
 dict(n='The Park',st='park',crop=(0.15,0.0,0.75,1.0),g=1.1,job='You are where people catch their breath. Make sure everyone gets a break between courses.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,238,222)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,22,24]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def jug(p,x,y,s=1.):
    """a water jug, for scores"""
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-20*s,y-18*s,x+20*s,y+24*s),6,fill=255),CREAM,1.)
    p.draw(lambda d:d.rounded_rectangle((x-20*s,y-18*s,x+20*s,y+24*s),6,outline=255,width=3),INK)
    p.draw(lambda d:d.rectangle((x-8*s,y-28*s,x+8*s,y-18*s),outline=255,width=3),INK)
    p.draw(lambda d:d.arc((x+12*s,y-12*s,x+32*s,y+12*s),-90,90,fill=255,width=3),INK)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,228,230),2101,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,BLUE,10);p.box(120,160,2360,1040,p.on(INK,TONER),8,10)
    p.text(1240,460,'PAYPHONE','Oswald',260,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.text(1240,700,'CALLS TAKEN HERE ALL DAY','Oswald',100,p.on(YEL,TONER),'ms',2100,wt=600)
    p.text(1240,900,'PLEASE ANSWER WHEN IT RINGS','Oswald',80,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.photo(S('zeus'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'DINNER IS UPTOWN','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('One long day, one big meal.','Bring your brain. There are riddles.','Die Hard with a Vengeance tonight.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,236,226),2103,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.block(160,140,2320,3360,(34,34,36) if not p.low else (255,255,255),14);p.box(160,140,2320,3360,p.on(STEEL,TONER),10,14)
    W=p.on(CREAM,INK)
    p.text(1240,360,'CORNER BODEGA','Oswald',170,p.on(YEL,TONER),'ms',2000,wt=600)
    p.text(1240,520,'HOT FOOD, COLD DRINKS, OPEN ALL DAY','Oswald',76,W,'ms',2000,wt=600)
    p.photo(S('phone'),(.0,0,1,1),1060,600,1240,1040,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Beef patties','2.00'),('Bacon egg and cheese on a roll','2.50'),('Chicken and waffles','6.95'),('Gyro platter','5.95'),('Salted peanut caramel slab','1.25'),('Crumb cake','1.00'),('Lemonade by the jug','1.50')]
    for i,(a,b) in enumerate(L):
        y=1460+i*140;p.text(300,y,a,'BarlowCondensed-Medium',80,W,'ls',1500);p.text(2180,y,b,'Oswald',80,p.on(YEL,TONER),'rs',300,wt=600)
    p.text(1240,2540,'NO CHANGE GIVEN FOR THE PAYPHONE','Oswald',72,p.on(RED,TONER),'ms',1900,wt=600)
    p.hand(1240,2800,'Grab it to go. You will not have time to sit.',font='GochiHand',size=84,col=p.on(CREAM,BIRO),seed=5,a='m',w=1900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(250,230,150),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'PHONE MESSAGE','Oswald',34,p.on(RED,TONER),'ls',600,wt=600);p.text(CW-70,110,'URGENT','CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'CALLED: YES.  WILL CALL AGAIN: YES.','CourierPrime-Bold',26,INK,'ls',700)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,BLUE,0)
    p.text(60,86,'The caller says','BarlowCondensed-Bold',50,p.on(CREAM,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Do not tell anyone. Do not call the police.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
RID=[('What has keys but cannot open a lock?','A piano'),('What gets wetter the more it dries?','A towel'),('What has hands but cannot clap?','A clock'),('What can you catch but not throw?','A cold'),('The more you take, the more you leave behind.','Footsteps'),('What has a neck but no head?','A bottle'),('What goes up and never comes down?','Your age'),('What has one eye but cannot see?','A needle')]
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Answer the phone','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'ONE CALLER, EVERYONE ELSE RACES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The caller reads out a riddle and counts slowly to ten. First to shout the right answer scores a point and becomes the next caller. Nobody gets it by ten? The caller scores. Answers are printed upside down at the bottom, so no peeking.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,(q,a) in enumerate(RID):p.text(110,790+i*72,str(i+1)+'.  '+q,'BarlowCondensed-Medium',44,INK,'ls',1400)
    p.text(90,1400,'BONUS: WITH A 5 LITRE JUG AND A 3 LITRE JUG, MEASURE EXACTLY 4 LITRES.','Oswald',34,c2,'ls',1480,wt=600)
    p.text(90,1490,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1530,300+i*240,1640,INK,3,6)
    p.text(90,1790,'WATER JUGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):jug(p,960+q*120,DISH['y'][i]-6,1.)
    ans='  '.join(str(i+1)+'. '+a for i,(q,a) in enumerate(RID))
    p.text(800,2150,ans,'BarlowCondensed-Medium',32,(120,120,120),'ms',1500,rot=180)
    p.text(800,2090,'Jug: fill the 5, pour into the 3, empty the 3, pour the 2 left into the 3, fill the 5, top up the 3. 4 left.','BarlowCondensed-Medium',30,(120,120,120),'ms',1500,rot=180)
IST=['john','zeus','phone','traffic','harbour','park'];ICR=[(.1,0,.9,1),(.2,0,.9,1),(0,0,1,1),(.1,0,.9,1),(.1,0,.9,1),(.05,0,.85,1)];IG=[1.05,1.05,1.05,1.1,1.1,1.1]
def invite(k):
    p=Page(IW,IH,(246,242,232),2140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,RED,0)
    p.text(540,130,'WHILE YOU WERE OUT','Oswald',72,CREAM,'ms',960,wt=600)
    p.text(80,320,'TIME: ALL DAY','CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'URGENT','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'FOR','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'MESSAGE','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the line: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Die Hard with a Vengeance, with dinner. Please call back.','BarlowCondensed-Medium',38,RED,'ms',940)
    return p
TABLE=(34,34,36);ORDER="beef patties|bacon egg and cheese|chicken and waffles|gyro|caramel slab|crumb cake|lemonade"
META={'host':'the caller with all the riddles','door':('Door sign: the payphone','A city payphone sign, calls taken here all day, with Zeus at the payphone from the film. Die Hard with a Vengeance tonight.'),'show':('The corner bodega menu board','A bodega menu board with the night\'s dishes at 1990s prices and lemonade by the jug'),'place':('Phone message slip place cards','Six urgent phone message slips with the photo, and what the caller says on the back'),'game':('Answer the phone','A caller reads riddles and counts to ten while everyone races to answer, plus a water jug puzzle, then water jugs for the food'),'whole':'The Die Hard with a Vengeance kit laid out flat: a payphone door sign, the bodega menu board, phone message place cards, an answer the phone riddle card and a while you were out invite','inside':['A payphone sign for the door','The corner bodega menu board','A phone message and a secret job for each guest','A riddle card for the table',"A while you were out note for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
