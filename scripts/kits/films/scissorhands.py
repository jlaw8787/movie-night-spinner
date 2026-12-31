"""Edward Scissorhands (1990). A gentle, unfinished man with scissors for hands is taken from his hilltop castle to a pastel suburb, where he trims hedges into animals and cuts the neighbours' hair.
Showpiece: the welcome barbecue menu in the cul de sac. Door: the pastel suburb welcome sign. Place: neighbourhood appointment cards with a secret on the back. Game: tear it, shape a paper napkin into something with no scissors and the table guesses. Invite: a welcome barbecue card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Edward Scissorhands (1990)";KEY='edward-scissorhands-1990';PRE='eh'
STILLS={
 'edward':(23,),
 'topiary':(26,),
 'ice':(30,),
 'suburb':(17,),
 'castle':(24,),
 'haircut':(47,),
 'hedges':(4,),
 'houses':(16,)
}
CREDIT="Edward Scissorhands (1990), 20th Century Fox. Still via TMDB.";SHORT='Edward Scissorhands (1990). Still via TMDB.'
INK=(26,24,30);MINT=(70,150,130);PINK=(206,96,126);SKY=(60,120,170);CREAM=(246,242,236);DARK=(24,22,32)
S=lambda i:f'eh-{i}'
CAST=[dict(n='Edward',st='edward',crop=(0.15,0.0,0.62,1.0),g=1.05,job='You are shy and very gentle. Compliment every dish quietly, and help cut anyone\'s food who asks.'),
 dict(n='The Hedge Dancer',st='topiary',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You are a work of art. Strike a pose whenever someone takes a photo.'),
 dict(n='The Ice Angel',st='ice',crop=(0.15,0.0,0.65,1.0),g=1.05,job='You make everything sparkle. Add a little decoration to the table before dessert.'),
 dict(n='The Cul de Sac',st='suburb',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You know all the gossip. Share one harmless rumour about the cook.'),
 dict(n='The Castle',st='castle',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You are a bit spooky and very old. Tell a short ghost story between courses.'),
 dict(n='The New Haircut',st='haircut',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You love a makeover. Give everyone at the table a new nickname.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,240,240)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[26,24,30]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def snip(p,x,y,s=1.):
    """a little pair of scissors, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y+6*s,x-6*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x+6*s,y+6*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.lines([(x-10*s,y+8*s,x+12*s,y-26*s),(x+10*s,y+8*s,x-12*s,y-26*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (232,232,240),5301,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(252,246,248),10);p.box(120,160,2360,1040,p.on(PINK,TONER),10,10)
    p.text(1240,460,'WELCOME TO THE STREET','Oswald',200,INK,'ms',2000,wt=600)
    p.text(1240,700,'PASTEL HOUSES. PERFECT LAWNS. NEW NEIGHBOUR','Oswald',84,p.on(SKY,TONER),'ms',2000,wt=600)
    p.text(1240,900,'HEDGES TRIMMED FOR FREE TODAY','Oswald',80,p.on(PINK,TONER),'ms',2000,wt=600)
    p.photo(S('houses'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(MINT,TONER),6,6)
    p.text(1240,2600,'A WELCOME BARBECUE','Oswald',120,p.on(INK,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Bring a plate and a kind word.','Our new neighbour is very good with hedges.','Edward Scissorhands tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,240,240),5303,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE BACKYARD BARBECUE','Oswald',170,p.on(PINK,TONER),'ms',2200,wt=600)
    p.text(1240,560,'EVERYONE ON THE STREET IS INVITED','Oswald',76,p.on(MINT,TONER),'ms',2200,wt=600)
    p.photo(S('hedges'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('THE GRILL','Barbecue chicken skewers'),('THE GARDEN','Green goddess platter'),('THE KITCHEN','Glazed meatloaf'),('THE ATTIC','Glazed ham, served cold'),('THE PANTRY','Cherry pie'),('THE PORCH','Pink lemonade')]
    for i,(a,b) in enumerate(L):
        y=1540+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(SKY,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(220,214,218),2)
    p.text(1240,2560,'PLEASE KEEP OFF THE SCULPTED HEDGES','Oswald',74,p.on(PINK,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Salad is hand cut. Very finely.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):snip(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(220,236,232),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'SALON APPOINTMENT','Oswald',34,p.on(PINK,TONER),'ls',700,wt=600);p.text(CW-70,110,'CHAIR '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'STYLE: A LITTLE OFF THE TOP','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your neighbourly secret','BarlowCondensed-Bold',50,p.on(PINK,TONER),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Street gossip. Tell nobody.','BarlowCondensed-Medium',34,p.on(PINK,TONER),'ls',1060)
SHAPES=['A dog','A fish','A crown','A swan','A tree','A heart','A star','A rabbit','A hat','A boat']
def card(p,n):
    c1=(SKY,PINK)[n];c2=(PINK,SKY)[n]
    p.text(90,240,'Tear it','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'SHAPE IT WITH NO SCISSORS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a shape below in secret. You have one minute to tear and fold a paper napkin into that shape, with no scissors and no words. The first person to guess it scores a point, and so do you. Nobody gets it, and the napkin goes on show anyway.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SHAPES TO MAKE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(SHAPES):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SCISSORS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(156,152,160),2)
        for q in range(5):snip(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points sweeps up the napkin bits and does the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['edward','topiary','ice','suburb','castle','haircut'];ICR=[(.1,0,.65,1),(.15,0,.8,1),(.1,0,.7,1),(0,0,1,1),(0,0,1,1),(.15,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(244,240,240),5340+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'WELCOME BARBECUE','Oswald',80,PINK,'ms',960,wt=600)
    p.text(80,320,'HOUSE '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'THE STREET','CourierPrime-Bold',40,SKY,'rs',400)
    p.text(80,450,'NEIGHBOUR','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'EVENT','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the street: '+CAST[k]['n'],'BarlowCondensed-Medium',42,SKY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Edward Scissorhands, with dinner. Bring a plate.','BarlowCondensed-Medium',40,PINK,'ms',940)
    return p
TABLE=(30,28,40);ORDER="chicken skewers|green goddess platter|meatloaf|glazed ham|cherry pie|pink lemonade"
META={'host':'the neighbour throwing the welcome barbecue','door':('Door sign: welcome to the street','A pastel street welcome sign with a still of the bright suburban houses from the film. Hedges trimmed for free today.'),'show':('The backyard barbecue menu','A suburban backyard barbecue menu with the night\'s dishes'),'place':('Salon appointment place cards','Six salon appointment cards with a photo, and a neighbourly secret on the back'),'game':('Tear it','Tear a paper napkin into a secret shape with no scissors while the table guesses, then scissors for the food'),'whole':'The Edward Scissorhands kit laid out flat: a street welcome door sign, the backyard barbecue menu, salon appointment place cards, a tear it game card and a welcome barbecue invite','inside':['A street welcome sign for the door','The backyard barbecue menu','A salon appointment and a secret for each guest','A tear it card for the table',"A welcome barbecue card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
