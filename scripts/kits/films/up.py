"""Up (2009). A grumpy widower ties thousands of balloons to his house and floats off to South America, with a very keen young explorer stuck on his porch.
Showpiece: the adventure menu. Door: the floating house welcome. Place: explorer sashes with a job on the back. Game: badge hunt, be first to earn each silly table badge. Invite: an explorer membership card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Up (2009)";KEY='up-2009';PRE='up'
STILLS={
 'carl':(13,),
 'russell':(24,),
 'dug':(16,),
 'kevin':(10,),
 'ellie':(3,),
 'home':(36,),
 'flying':(1,),
 'falls':(8,)
}
CREDIT="Up (2009), Pixar Animation Studios. Still via TMDB.";SHORT='Up (2009). Still via TMDB.'
INK=(30,30,36);SKY=(60,150,210);RED=(220,70,60);SUN=(244,190,50);CREAM=(250,246,236);DARK=(34,44,64)
S=lambda i:f'up-{i}'
CAST=[dict(n='Carl',st='carl',crop=(0.25,0.0,0.8,1.0),g=1.05,job='You are grumpy, but secretly soft. Grumble about the noise, then laugh the loudest.'),
 dict(n='Russell',st='russell',crop=(0.1,0.0,0.75,1.0),g=1.05,job='You want every badge going. Offer to help with everything, even things nobody asked for.'),
 dict(n='Dug',st='dug',crop=(0.35,0.0,0.7,1.0),g=1.05,job='You love everyone at once. Tell each person you only just met them and you like them.'),
 dict(n='Kevin',st='kevin',crop=(0.0,0.0,0.5,1.0),g=1.05,job='You love chocolate more than anything. Guard the dessert until it is served.'),
 dict(n='Ellie',st='ellie',crop=(0.15,0.0,0.6,1.0),g=1.05,job='You are the adventurous one. Plan the next movie night before this one ends.'),
 dict(n='The House',st='home',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You hold everyone together. Make sure nobody floats off before dessert.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,244,250)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[30,30,36]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def balloon(p,x,y,s=1.):
    """a little balloon, for scores"""
    p.draw(lambda d:d.ellipse((x-16*s,y-26*s,x+16*s,y+10*s),outline=255,width=3),INK,1.)
    p.lines([(x,y+10*s,x-4*s,y+18*s),(x-4*s,y+18*s,x+2*s,y+26*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (220,236,248),6701,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(252,250,244),10);p.box(120,160,2360,1040,p.on(RED,TONER),10,10)
    p.text(1240,440,'THE EXPLORERS CLUB','Oswald',200,p.on(SKY,TONER),'ms',2000,wt=600)
    p.text(1240,680,'PLEASE TIE YOUR BALLOONS TO THE PORCH','Oswald',90,p.on(RED,TONER),'ms',2000,wt=600)
    p.text(1240,880,'EXPLORERS OF ALL AGES WELCOME','Oswald',80,INK,'ms',2000,wt=600)
    p.photo(S('flying'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(SKY,TONER),6,6)
    p.text(1240,2600,'DINNER TAKES OFF','Oswald',120,p.on(SKY,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Balloons out. Dessert in.','Hold on to your hats.','Up tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (250,246,236),6703,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE ADVENTURE MENU','Oswald',190,p.on(SUN,TONER),'ms',2200,wt=600)
    p.text(1240,560,'FUEL FOR A VERY LONG FLIGHT','Oswald',80,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('falls'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('TAKE OFF','Honey trail mix bars'),('TAKE OFF','Cheddar cheese puffs'),('THE FLIGHT','Roast sirloin dinner'),('THE FLIGHT','Shredded chicken arepas'),('THE FALLS','Chocolate, hidden carefully'),('THE FALLS','Grape soda jellies'),('LANDING','Grape soda floats')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(SKY,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(222,226,230),2)
    p.text(1240,2560,'THE DOG GETS THE SCRAPS','Oswald',78,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Badges awarded for clean plates.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):balloon(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(250,232,196),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'EXPLORER','Oswald',34,p.on(RED,TONER),'ls',700,wt=600);p.text(CW-70,110,'TROOP '+str(50+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'BADGES EARNED: ZERO, SO FAR','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your expedition job','BarlowCondensed-Bold',50,p.on(SUN,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Explorer secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
BADGES=['First to finish a plate','Makes the cook laugh','Names five birds','Balances a spoon on their nose','Tells the best travel story','Spots something blue first','Does the best animal noise','Remembers everyone\'s name','Stacks the most bread rolls','Wins a thumb war']
def card(p,n):
    c1=(SKY,RED)[n];c2=(RED,SKY)[n]
    p.text(90,240,'Badge hunt','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'BE FIRST TO EARN EACH BADGE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Each badge below goes to the first person at the table to earn it. When you think you have earned one, say so, and the table decides. Write your name next to it. Badges can be earned any time during dinner. Most badges by dessert wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'BADGES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(BADGES):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',40,INK,'ls',700)
    p.text(90,1450,'BADGES WON','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BALLOONS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,166),2)
        for q in range(5):balloon(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest badges earns the washing up badge.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['carl','russell','dug','kevin','ellie','home'];ICR=[(.2,0,.85,1),(.05,0,.8,1),(.25,0,.8,1),(0,0,.55,1),(.1,0,.75,1),(.1,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(250,246,236),6740+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'EXPLORER CARD','Oswald',88,SUN,'ms',960,wt=600)
    p.text(80,320,'TROOP '+str(50+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'MEMBER','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'EXPLORER','CourierPrime-Bold',38,INK,'ls',340);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'MISSION','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the trip: '+CAST[k]['n'],'BarlowCondensed-Medium',42,SKY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Up, with dinner. Bring a balloon.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(34,44,64);ORDER="trail mix bars|cheese puffs|sirloin|arepas|chocolate|soda jellies|grape soda floats"
META={'host':'a retired balloon seller with a house that flies','door':('Door sign: the explorers club','A bright welcome sign with a still of the balloon house floating over the city from the film. Please tie your balloons to the porch.'),'show':('The adventure menu','An adventure menu with the night\'s dishes from take off to landing'),'place':('Explorer place cards','Six explorer cards with a photo, and an expedition job on the back'),'game':('Badge hunt','Race to earn silly table badges during dinner, then balloons for the food'),'whole':'The Up kit laid out flat: an explorers club door sign, the adventure menu, explorer place cards, a badge hunt game card and an explorer card invite','inside':['An explorers club sign for the door','The adventure menu','An explorer card and an expedition job for each guest','A badge hunt card for the table',"An explorer card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
