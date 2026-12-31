"""Babe (1995). A piglet raised by a sheepdog on a quiet farm learns to herd sheep by asking them nicely, and enters the big sheepdog trials.
Showpiece: the farmhouse kitchen supper menu. Door: the Hoggett farm gate. Place: farmyard name tags with a farm job on the back. Game: ask nicely, the flock only moves when the shepherd says please. Invite: a sheepdog trials entry."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Babe (1995)";KEY='babe-1995';PRE='bb'
STILLS={
 'babe':(5,),
 'farmer':(13,),
 'fly':(0,),
 'flock':(20,),
 'goose':(18,),
 'pen':(14,),
 'hills':(10,),
 'kitchen':(21,)
}
CREDIT="Babe (1995), Universal Pictures and Kennedy Miller. Still via TMDB.";SHORT='Babe (1995). Still via TMDB.'
INK=(30,26,20);GRASS=(80,130,60);ROSE=(220,130,140);BARN=(170,60,40);CREAM=(248,242,230);DARK=(36,46,30)
S=lambda i:f'bb-{i}'
CAST=[dict(n='Babe',st='babe',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You are polite to everyone. Say please and thank you more than anyone else tonight.'),
 dict(n='The Farmer',st='farmer',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You say very little. Answer every question with as few words as possible.'),
 dict(n='Fly',st='fly',crop=(0.6,0.0,0.95,1.0),g=1.05,job='You look after the little ones. Make sure the youngest guest gets served first.'),
 dict(n='The Flock',st='flock',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You stick together. Copy whatever the person next to you orders.'),
 dict(n='The Barnyard',st='goose',crop=(0.55,0.0,1.0,1.0),g=1.05,job='You are always on the lookout. Warn everyone when the food is coming.'),
 dict(n='The Pen',st='pen',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You like order. Gently round everyone back to the table after dessert.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(238,240,222)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[30,26,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def sheep(p,x,y,s=1.):
    """a little sheep, for scores"""
    for dx,dy in((-12,-6),(0,-12),(12,-6),(-14,6),(0,8),(14,6)):p.draw(lambda d,dx=dx,dy=dy:d.ellipse((x+dx*s-9*s,y+dy*s-9*s,x+dx*s+9*s,y+dy*s+9*s),outline=255,width=2),INK,1.)
    p.draw(lambda d:d.ellipse((x+20*s,y-8*s,x+32*s,y+4*s),outline=255,width=3),INK,1.)
    p.lines([(x-10*s,y+14*s,x-10*s,y+24*s),(x+8*s,y+14*s,x+8*s,y+24*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (228,234,216),5501,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(250,244,232),10);p.box(120,160,2360,1040,p.on(BARN,TONER),10,10)
    p.text(1240,460,'THE FARM GATE','Oswald',240,INK,'ms',2000,wt=600)
    p.text(1240,700,'SHEEP, DUCKS AND ONE VERY POLITE PIG','Oswald',92,p.on(GRASS,TONER),'ms',2000,wt=600)
    p.text(1240,900,'PLEASE SHUT THE GATE BEHIND YOU','Oswald',80,p.on(BARN,TONER),'ms',2000,wt=600)
    p.photo(S('hills'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(GRASS,TONER),6,6)
    p.text(1240,2600,'FARMHOUSE SUPPER','Oswald',120,p.on(GRASS,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Strictly no pork on the table tonight.','Good manners get you seconds.','Babe tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,240,226),5503,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE FARMHOUSE KITCHEN','Oswald',170,p.on(CREAM,TONER),'ms',2200,wt=600)
    p.text(1240,560,'SUPPER AT THE BIG TABLE. NO PIG ON THE MENU','Oswald',72,p.on(ROSE,TONER),'ms',2200,wt=600)
    p.photo(S('kitchen'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('THE COOP','Egg sandwiches'),('THE DAIRY','Sheepdog trial cheese'),('THE GARDEN','Crudites, green goddess'),('THE OVEN','Leek, mushroom and cheddar pie'),('THE OVEN','Cottage pie'),('THE ORCHARD','Apple crumble'),('THE DAIRY','Vanilla malted shake')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(GRASS,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(220,216,200),2)
    p.text(1240,2560,'ASK NICELY FOR SECONDS','Oswald',74,p.on(BARN,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'The ducks will wake you at dawn.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):sheep(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(240,222,222),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'FARMYARD NAME TAG','Oswald',34,p.on(BARN,TONER),'ls',700,wt=600);p.text(CW-70,110,'PEN '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'MANNERS: EXCELLENT','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your farm job','BarlowCondensed-Bold',50,p.on(ROSE,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Barnyard secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(BARN,TONER),'ls',1060)
CMDS=['Please stand up','Sit down','Please clap twice','Turn around','Please touch your nose','Wave','Please say baa','Hands on your head','Please wink','Stamp your feet']
def card(p,n):
    c1=(GRASS,BARN)[n];c2=(BARN,GRASS)[n]
    p.text(90,240,'Ask nicely','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'THE FLOCK ONLY MOVES FOR PLEASE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person is the shepherd. Everyone else is the flock. The shepherd calls out quick commands. Only do it if the shepherd says please. Move without a please, or miss a please, and you are out. The last sheep standing becomes the next shepherd.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'COMMANDS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CMDS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'ROUNDS WON','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SHEEP FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,146),2)
        for q in range(5):sheep(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'First one out does the dishes. Nicely.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['babe','farmer','fly','flock','goose','pen'];ICR=[(.15,0,.9,1),(.15,0,.85,1),(.55,0,1,1),(0,0,1,1),(.5,0,1,1),(.05,0,.95,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(246,240,226),5540+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'TRIALS ENTRY','Oswald',84,ROSE,'ms',960,wt=600)
    p.text(80,320,'ENTRY '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'THE FARM','CourierPrime-Bold',40,GRASS,'rs',400)
    p.text(80,450,'HANDLER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'EVENT','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the farm: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GRASS,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Babe, with dinner. Wipe your boots.','BarlowCondensed-Medium',40,BARN,'ms',940)
    return p
TABLE=(40,54,34);ORDER="egg sandwiches|cheese|crudites|leek pie|cottage pie|apple crumble|malted shake"
META={'host':'the farmer at the Hoggett farm','door':('Door sign: the farm gate','A farm gate sign with a still of the green hills and sheep from the film. Please shut the gate behind you.'),'show':('The farmhouse kitchen menu','A farmhouse supper menu with the night\'s dishes and no pork in sight'),'place':('Farmyard name tag place cards','Six farmyard name tags with a photo, and a farm job on the back'),'game':('Ask nicely','The flock only moves when the shepherd says please, last sheep standing wins, then sheep for the food'),'whole':'The Babe kit laid out flat: a farm gate door sign, the farmhouse kitchen menu, farmyard name tag place cards, an ask nicely game card and a trials entry invite','inside':['A farm gate sign for the door','The farmhouse kitchen menu','A farmyard name tag and a farm job for each guest','An ask nicely card for the table',"A trials entry for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
