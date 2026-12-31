"""The Terminator (1984). A machine is sent back from the future to 1984 Los Angeles, and a soldier follows to protect a young waitress.
Showpiece: the Tech Noir bar menu. Door: the Tech Noir club door. Place: club membership cards. Game: before or after 1984, guess when the gadget arrived. Invite: a club entry ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Terminator (1984)";KEY='the-terminator-1984';PRE='tm'
STILLS={
 'term':(57,),
 'sarah':(13,),
 'kyle':(24,),
 'endo':(11,),
 'dog':(45,),
 'city':(53,)
}
CREDIT="The Terminator (1984), Orion Pictures. Still via TMDB.";SHORT='The Terminator (1984). Still via TMDB.'
INK=(18,20,24);NEON=(236,60,120);CYAN=(60,200,220);CREAM=(242,240,236);STEEL=(120,130,140);DARK=(16,18,26)
S=lambda i:f'tm-{i}'
CAST=[dict(n='The Terminator',st='term',crop=(0.3,0.0,0.85,0.9),g=1.1,job='You never give up. Keep offering seconds to everyone at the table until they finally say yes.'),
 dict(n='Sarah Connor',st='sarah',crop=(0.3,0.0,0.85,1.0),g=1.05,job='You start the night as a waitress. Take everyone\'s drink order and bring it, with a smile.'),
 dict(n='Kyle Reese',st='kyle',crop=(0.25,0.0,0.85,1.0),g=1.1,job='You came a long way to be here. Tell the table about the furthest you have ever travelled for a meal.'),
 dict(n='The Endoskeleton',st='endo',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You are all steel underneath. Talk in a calm robot voice whenever you ask for the salt.'),
 dict(n='The Dog',st='dog',crop=(0.0,0.0,0.5,1.0),g=1.05,job='You can sense trouble. Bark once, politely, whenever someone tries to skip the washing up.'),
 dict(n='Los Angeles at Night',st='city',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You never sleep. Keep the music playing and the lights low all night.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,236,232)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[18,20,24]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def chip(p,x,y,s=1.):
    """a microchip, for scores"""
    p.draw(lambda d:d.rectangle((x-16*s,y-16*s,x+16*s,y+16*s),outline=255,width=3),INK,1.)
    for i in(-8,0,8):
        p.lines([(x+i*s,y-16*s,x+i*s,y-24*s),(x+i*s,y+16*s,x+i*s,y+24*s),(x-16*s,y+i*s,x-24*s,y+i*s),(x+16*s,y+i*s,x+24*s,y+i*s)],INK,2)
def neonline(p,y,col):
    if not p.low:p.block(0,y,2480,y+14,col,0)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (40,42,52),3201,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(NEON,TONER),10,10)
    p.text(1240,500,'TECH NOIR','Bevan',260,p.on(NEON,TONER),'ms',2000)
    p.text(1240,740,'NIGHTCLUB. LIVE MUSIC. LATE KITCHEN','Oswald',100,p.on(CYAN,TONER),'ms',2000,wt=600)
    p.text(1240,930,'NO MACHINES PAST THIS POINT','Oswald',80,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.photo(S('city'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(NEON,TONER),6,6)
    p.text(1240,2600,'TONIGHT ONLY','Oswald',120,p.on(NEON,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Dinner from the late kitchen.','Arrivals from the future welcome.','The Terminator tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (24,26,34),3203,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    W=p.on(CREAM,INK)
    neonline(p,140,NEON);neonline(p,3340,CYAN)
    p.text(1240,400,'TECH NOIR','Bevan',190,p.on(NEON,TONER),'ms',2200)
    p.text(1240,560,'BAR MENU. KITCHEN OPEN TILL LATE','Oswald',80,p.on(CYAN,TONER),'ms',2200,wt=600)
    p.photo(S('sarah'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Fries','1.50'),('Bar nachos','2.95'),('Peanut butter cracker stacks','1.25'),('Late night cheeseburger','3.95'),('Fried chicken bucket','5.95'),('Cherry pie','1.75'),('Rum and cola','2.50')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(300,y,a,'BarlowCondensed-Medium',84,W,'ls',1500);p.text(2180,y,b,'Oswald',80,p.on(NEON,TONER),'rs',300,wt=600)
    p.text(1240,2560,'LAST ORDERS WHEN THE MUSIC STOPS','Oswald',74,p.on(CYAN,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Please leave your leather jacket at the door.',font='GochiHand',size=84,col=p.on(CREAM,BIRO),seed=5,a='m',w=2000)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(30,32,44),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,p.on(NEON,INK),3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,p.on(CYAN,INK),5,0)
    p.text(470,110,'TECH NOIR MEMBER','Oswald',34,p.on(NEON,INK),'ls',600,wt=600);p.text(CW-70,110,'1984','CourierPrime-Bold',30,p.on(CYAN,INK),'rs',300)
    p.text(470,410,'ARRIVED FROM: ____________','CourierPrime-Bold',26,p.on(CREAM,INK),'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,INK),'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Message from the future','BarlowCondensed-Bold',50,p.on(NEON,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Destroy after reading. Tell nobody.','BarlowCondensed-Medium',34,p.on(NEON,TONER),'ls',1060)
GADG=[('The Walkman',0),('The Game Boy',1),('The Rubik\'s Cube',0),('The DVD',1),('The compact disc',0),('The first text message',1),('Pac-Man',0),('The Tamagotchi',1),('Post-it notes',0),('The iPod',1)]
def card(p,n):
    c1=(NEON,CYAN)[n];c2=(CYAN,NEON)[n];c1=p.on(c1,INK) if False else (c1 if not p.low else INK)
    p.text(90,240,'Before or after?','Bevan',120,(200,40,100) if n==0 else (20,130,150),'ls',1480)
    p.text(90,360,'THE MACHINE CAME BACK TO 1984. WHAT HAD ARRIVED YET?','Oswald',40,INK,'ls',1480,wt=600)
    p.para(90,440,'Read each one out. Everyone writes B for before 1984 or A for after, in the boxes. Then check the answers printed upside down at the bottom. One point for each right answer.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(110,700,'NAMES','Oswald',30,INK,'ls',300,wt=600)
    for j in range(4):p.lines([(890+j*140,700,990+j*140,700)],INK,2)
    for i,(t,a) in enumerate(GADG):
        y=760+i*66;p.text(110,y,t,'BarlowCondensed-Medium',44,INK,'ls',800)
        for j in range(4):p.box(900+j*140,y-44,980+j*140,y+6,INK,2,4)
    p.text(90,1450,'TOTALS','Oswald',38,(200,40,100),'ls',600,wt=600)
    for j in range(4):p.box(900+j*140,1400,980+j*140,1460,INK,3,4)
    p.text(90,1790,'MICROCHIPS FOR THE FOOD, OUT OF FIVE','Oswald',36,(20,130,150),'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):chip(p,960+q*120,DISH['y'][i]-6,1.)
    ans='   '.join(t+': '+('after' if a else 'before') for t,a in GADG)
    p.text(800,2160,ans[:len(ans)//2],'BarlowCondensed-Medium',28,(120,120,120),'ms',1500,rot=180)
    p.text(800,2110,ans[len(ans)//2:],'BarlowCondensed-Medium',28,(120,120,120),'ms',1500,rot=180)
IST=['term','sarah','kyle','endo','dog','city'];ICR=[(.25,0,.85,1),(.25,0,.9,1),(.2,0,.9,1),(.1,0,.9,1),(0,0,.6,1),(0,0,1,1)];IG=[1.1,1.05,1.1,1.05,1.05,1.05]
def invite(k):
    p=Page(IW,IH,(242,240,236),3240+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(0,0,IW,200,NEON,0)
    p.text(540,130,'ENTRY TICKET','Bevan',76,CREAM,'ms',960)
    p.text(80,320,'NIGHT OF MAY '+str(12+k)+', 1984','CourierPrime-Bold',40,INK,'ls',700);p.text(1000,320,'ADMIT ONE','CourierPrime-Bold',36,(20,130,150),'rs',360)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PROGRAM','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the guest list: '+CAST[k]['n'],'BarlowCondensed-Medium',42,(20,130,150),'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Terminator, with dinner. Be there.','BarlowCondensed-Medium',40,(200,40,100),'ms',940)
    return p
TABLE=(20,22,30);ORDER="fries|nachos|cracker stacks|cheeseburger|fried chicken|cherry pie|rum and cola"
META={'host':'the doorman at Tech Noir','door':('Door sign: the Tech Noir club','A dark neon Tech Noir nightclub sign with Los Angeles at night from the film. The Terminator tonight.'),'show':('The Tech Noir bar menu','A dark neon bar menu with the night\'s dishes at 1984 prices'),'place':('Club membership card place cards','Six Tech Noir membership cards with the photo, and a message from the future on the back'),'game':('Before or after?','Ten gadgets and games: did each arrive before or after 1984? Then microchips for the food'),'whole':'The Terminator kit laid out flat: a Tech Noir door sign, the bar menu, membership card place cards, a before or after game card and an entry ticket invite','inside':['A Tech Noir sign for the door','The Tech Noir bar menu','A membership card and a secret job for each guest','A before or after card for the table',"An entry ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
