"""Field of Dreams (1989). An Iowa farmer hears a voice in his cornfield, builds a baseball diamond, and old players walk out of the corn to play.
Showpiece: the Kinsella farm picnic menu. Door: the ballpark in the corn. Place: player cards with a dream on the back. Game: cornfield ball, flick a paper ball into cups for singles, doubles, triples and home runs. Invite: a game ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Field of Dreams (1989)";KEY='field-of-dreams-1989';PRE='fd'
STILLS={
 'ray':(26,),
 'annie':(20,),
 'mann':(8,),
 'joe':(18,),
 'doc':(38,),
 'players':(19,),
 'night':(28,),
 'corn':(12,)
}
CREDIT="Field of Dreams (1989), Universal Pictures. Still via TMDB.";SHORT='Field of Dreams (1989). Still via TMDB.'
INK=(24,26,20);CORN=(214,170,50);GRASS=(60,120,60);SKY=(70,120,170);CREAM=(246,242,228);DARK=(16,26,20)
S=lambda i:f'fd-{i}'
CAST=[dict(n='Ray',st='ray',crop=(0.35,0.0,0.82,1.0),g=1.05,job='You follow your gut. Make one bold decision for the table tonight, like what to watch next.'),
 dict(n='Annie',st='annie',crop=(0.0,0.0,0.4,1.0),g=1.05,job='You back your people all the way. Stand up for anyone whose idea gets laughed at.'),
 dict(n='The Writer',st='mann',crop=(0.05,0.0,0.52,1.0),g=1.05,job='You are grumpy but wise. Give one short, deep thought about food before dessert.'),
 dict(n='Shoeless Joe',st='joe',crop=(0.3,0.0,0.82,0.75),g=1.05,job='You just want to play. Ask everyone what game they loved as a kid.'),
 dict(n='The Old Doctor',st='doc',crop=(0.12,0.0,0.62,1.0),g=1.05,job='You are kind and gentle. Check that everyone at the table is feeling alright.'),
 dict(n='The Players',st='players',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You appear out of nowhere. Sneak back to the table so nobody sees you arrive.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,236,218)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[24,26,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def ball(p,x,y,s=1.):
    """a little baseball, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-22*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-34*s,y-16*s,x-6*s,y+16*s),-50,50,fill=255,width=2),INK,1.)
    p.draw(lambda d:d.arc((x+6*s,y-16*s,x+34*s,y+16*s),130,230,fill=255,width=2),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (232,232,214),5201,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(CORN,TONER),10,10)
    p.text(1240,460,'THE BALLPARK','Oswald',250,p.on(CORN,TONER),'ms',2000,wt=600)
    p.text(1240,700,'IN THE CORNFIELD, IOWA. LIGHTS ON TONIGHT','Oswald',88,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,900,'CORN ON THE GRILL, PIE ON THE SILL','Oswald',80,p.on((140,200,140),TONER),'ms',2000,wt=600)
    p.photo(S('night'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(GRASS,TONER),6,6)
    p.text(1240,2600,'A FARM PICNIC AT THE GAME','Oswald',120,p.on(GRASS,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Corn on the cob, apple pie, a seat in the stands.','Mind the cornfield, people come and go.','Field of Dreams tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,240,224),5203,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE FARM PICNIC','Oswald',190,p.on(CORN,TONER),'ms',2200,wt=600)
    p.text(1240,560,'SERVED IN THE STANDS, NINE INNINGS LONG','Oswald',74,p.on(GRASS,TONER),'ms',2200,wt=600)
    p.photo(S('corn'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('FIRST BASE','Corn on the cob'),('SECOND BASE','Sausage and peppers rolls'),('THIRD BASE','Breaded pork tenderloin roll'),('THE DUGOUT','Iowa potato salad'),('HOME RUN','Apple pie'),('SEVENTH INNING','Strawberry lemonade')]
    for i,(a,b) in enumerate(L):
        y=1540+i*150;p.text(260,y,a,'CourierPrime-Bold',54,p.on(SKY,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(218,216,200),2)
    p.text(1240,2560,'GRAB A SEAT IN THE STANDS','Oswald',74,p.on(GRASS,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Seconds are free. So is the view.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):ball(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(226,234,206),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'PLAYER CARD','Oswald',34,p.on(GRASS,TONER),'ls',700,wt=600);p.text(CW-70,110,'NO. '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'POSITION: THE DINNER TABLE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your dream','BarlowCondensed-Bold',50,p.on(CORN,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Whispered from the corn. Tell nobody.','BarlowCondensed-Medium',34,p.on(GRASS,TONER),'ls',1060)
HITS=[('Single','The nearest cup. Move one base.'),('Double','The second cup. Move two bases.'),('Triple','The third cup. Move three bases.'),('Home run','The far cup. Everyone on base scores.'),('Out','Miss every cup. Three outs and the inning is over.')]
def card(p,n):
    c1=(GRASS,SKY)[n];c2=(SKY,GRASS)[n]
    p.text(90,240,'Cornfield ball','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'BASEBALL ON THE DINNER TABLE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Split into two teams. Put four cups in a line down the table, nearest to furthest. Take turns flicking a scrunched up napkin from the table edge. Where it lands is your hit. Keep track of runners with coins on an imaginary diamond. Three innings each. Most runs wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,(t,d) in enumerate(HITS):
        y=800+i*110;p.text(110,y,t,'Oswald',42,c2,'ls',360,wt=600);p.text(420,y,d,'BarlowCondensed-Medium',40,INK,'ls',1100)
    p.text(90,1450,'RUNS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BASEBALLS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(156,160,146),2)
        for q in range(5):ball(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'The losing team clears the field: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['ray','annie','mann','joe','doc','players'];ICR=[(.3,0,.85,1),(0,0,.42,1),(0,0,.55,1),(.25,0,.85,.8),(.05,0,.7,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(244,240,224),5240+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'GAME TICKET','Oswald',84,CORN,'ms',960,wt=600)
    p.text(80,320,'SEAT '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'IOWA','CourierPrime-Bold',40,GRASS,'rs',400)
    p.text(80,450,'FAN','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'GAME','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the game: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GRASS,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Field of Dreams, with dinner. First pitch at seven.','BarlowCondensed-Medium',38,GRASS,'ms',940)
    return p
TABLE=(22,40,26);ORDER="corn on the cob|sausage rolls|pork tenderloin|potato salad|apple pie|strawberry lemonade"
META={'host':'the farmer who built a ballpark in his corn','door':('Door sign: the ballpark in the corn','A dark ballpark sign with a still of the field under the lights at night from the film. Lights on tonight.'),'show':('The farm picnic menu','A farm picnic menu served in the stands, with the night\'s dishes as bases'),'place':('Player card place cards','Six player cards with a photo, and a dream on the back'),'game':('Cornfield ball','Flick a paper ball into cups for singles, doubles, triples and home runs, then baseballs for the food'),'whole':'The Field of Dreams kit laid out flat: a ballpark door sign, the farm picnic menu, player card place cards, a cornfield ball game card and a game ticket invite','inside':['A ballpark sign for the door','The farm picnic menu','A player card and a dream for each guest','A cornfield ball card for the table',"A game ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
