"""Total Recall (1990). A construction worker buys a memory holiday to Mars and finds out he might really be a secret agent.
Showpiece: the Last Resort bar menu in Venusville. Door: the Rekall memory travel office. Place: Rekall memory package cards with a secret identity on the back. Game: real or Rekall, tell a memory and the table guesses if it is real or made up. Invite: a boarding pass to Mars."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Total Recall (1990)";KEY='total-recall-1990';PRE='tr'
STILLS={
 'quaid':(57,),
 'lori':(58,),
 'melina':(3,),
 'chair':(55,),
 'menu':(52,),
 'mars':(37,)
}
CREDIT="Total Recall (1990), TriStar Pictures. Still via TMDB.";SHORT='Total Recall (1990). Still via TMDB.'
INK=(24,18,16);RUST=(186,58,34);TEAL=(30,128,138);CREAM=(244,236,226);DARK=(36,16,12);SAND=(226,170,120)
S=lambda i:f'tr-{i}'
CAST=[dict(n='Quaid',st='quaid',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You are not sure who you really are. Answer every question tonight with a question of your own.'),
 dict(n='Lori',st='lori',crop=(0.15,0.0,0.8,1.0),g=1.05,job='You are the perfect host, maybe. Top up everyone\'s drink with a big smile.'),
 dict(n='Melina',st='melina',crop=(0.45,0.0,0.98,1.0),g=1.05,job='You are tough and you say it straight. Give an honest review of every dish.'),
 dict(n='The Memory Chair',st='chair',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You hand out memories. Tell the table about a holiday nobody here believes you took.'),
 dict(n='The Ego Trip Menu',st='menu',crop=(0.05,0.0,0.95,1.0),g=1.05,job='You love options. Offer three choices every time someone asks you anything.'),
 dict(n='Mars',st='mars',crop=(0.0,0.0,0.75,1.0),g=1.05,job='You are the big red planet. Point out anything red on the table, out loud.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(238,226,212)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[24,18,16]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def planet(p,x,y,s=1.):
    """a little red planet with craters, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-22*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-10*s,y-12*s,x-2*s,y-4*s),outline=255,width=2),INK,1.)
    p.draw(lambda d:d.ellipse((x+4*s,y+2*s,x+14*s,y+12*s),outline=255,width=2),INK,1.)
    p.lines([(x-30*s,y+6*s,x+30*s,y-6*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,214,200),3501,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(TEAL,TONER),10,10)
    p.text(1240,460,'REKALL','Oswald',260,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'MEMORY TRAVEL. NO LUGGAGE NEEDED','Oswald',96,p.on(SAND,TONER),'ms',2000,wt=600)
    p.text(1240,900,'TONIGHT: A HOLIDAY ON MARS','Oswald',80,p.on(RUST,TONER),'ms',2000,wt=600)
    p.photo(S('mars'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(TEAL,TONER),6,6)
    p.text(1240,2600,'DINNER IS INCLUDED','Oswald',120,p.on(TEAL,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Full room service, red planet views.','Please leave your real memories at the door.','Total Recall tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,230,218),3503,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE LAST RESORT','Oswald',190,p.on(SAND,TONER),'ms',2200,wt=600)
    p.text(1240,560,'VENUSVILLE, MARS. OPEN ALL NIGHT','Oswald',76,p.on(RUST,TONER),'ms',2200,wt=600)
    p.photo(S('chair'),(.1,0,.9,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('TO SHARE','Rekall memory chips'),('TO SHARE','Red salsa loaded nachos'),('TO SHARE','Red rock dip'),('MAIN','Smoky red beans and rice'),('MAIN','Mars colony stew'),('SWEET','Raspberry meringue'),('BAR','Blood orange martini')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',58,p.on(TEAL,TONER),'ls',420);p.text(700,y,b,'BarlowCondensed-Medium',84,INK,'ls',1500)
        p.lines([(260,y+30,2220,y+30)],(214,200,186),2)
    p.text(1240,2560,'AIR IS FREE TONIGHT. ASK YOUR SERVER','Oswald',74,p.on(RUST,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Tips are welcome. So are new memories.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):planet(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(232,212,196),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'REKALL MEMORY PACKAGE','Oswald',34,p.on(TEAL,TONER),'ls',700,wt=600);p.text(CW-70,110,'NO. '+str(2084+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'DESTINATION: MARS','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your ego trip','BarlowCondensed-Bold',50,p.on(SAND,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Implanted memory. Tell nobody.','BarlowCondensed-Medium',34,p.on(RUST,TONER),'ls',1060)
IDEAS=['Your first job','A holiday','A time you got lost','Your worst meal','A famous person you met','A school memory','A time you won something','A pet','A wedding you went to','A big storm']
def card(p,n):
    c1=(RUST,TEAL)[n];c2=(TEAL,RUST)[n]
    p.text(90,240,'Real or Rekall?','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TELL A MEMORY. THE TABLE GUESSES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Before you start, secretly flip a coin. Heads, tell a true memory. Tails, make one up and sell it. Keep it short. Everyone else votes: real or Rekall? Each right guess scores a point. You score a point for every person you fool.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,800,'MEMORY IDEAS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(IDEAS):
        x=110+(i%2)*740;y=880+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PLANETS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(170,150,140),2)
        for q in range(5):planet(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points works the late shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['quaid','lori','melina','chair','menu','mars'];ICR=[(.2,0,.85,1),(.1,0,.85,1),(.45,0,.98,1),(.15,0,.85,1),(0,0,1,1),(0,0,.8,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(240,230,218),3540+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'BOARDING PASS','Oswald',84,SAND,'ms',960,wt=600)
    p.text(80,320,'GATE '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'EARTH TO MARS','CourierPrime-Bold',40,RUST,'rs',500)
    p.text(80,450,'PASSENGER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PACKAGE','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on board: '+CAST[k]['n'],'BarlowCondensed-Medium',42,TEAL,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Total Recall, with dinner. Window seat.','BarlowCondensed-Medium',40,RUST,'ms',940)
    return p
TABLE=(46,20,14);ORDER="memory chips|nachos|red rock dip|red beans and rice|colony stew|meringue|blood orange martini"
META={'host':'the travel agent at Rekall','door':('Door sign: the Rekall memory travel office','A dark Rekall memory travel sign with a still of Mars from the film. A holiday on Mars tonight.'),'show':('The Last Resort bar menu','A Venusville bar menu from Mars with the night\'s dishes as numbered items'),'place':('Memory package place cards','Six Rekall memory package cards with a photo, and a secret ego trip on the back'),'game':('Real or Rekall?','Tell a memory, true or made up, and the table guesses which, then planets for the food'),'whole':'The Total Recall kit laid out flat: a Rekall door sign, the Last Resort bar menu, memory package place cards, a real or Rekall game card and a Mars boarding pass invite','inside':['A Rekall sign for the door','The Last Resort bar menu','A memory package and a secret ego trip for each guest','A real or Rekall card for the table',"A boarding pass to Mars for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
