"""Chicken Run (2000). A coop of hens on a grim egg farm plan a great escape before the farmers turn them into pies, helped by a rooster who claims he can fly.
Showpiece: the coop meeting menu. Door: the farm gate, hut 17. Place: coop membership cards with an escape job on the back. Game: escape plan, everyone adds one step to the escape using a random thing. Invite: a secret coop meeting notice."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Chicken Run (2000)";KEY='chicken-run-2000';PRE='ck'
STILLS={
 'ginger':(4,),
 'knitter':(18,),
 'farmers':(2,),
 'coop':(17,),
 'lookouts':(23,),
 'flight':(28,),
 'fence':(12,),
 'hens':(1,)
}
CREDIT="Chicken Run (2000), Aardman Animations. Still via TMDB.";SHORT='Chicken Run (2000). Still via TMDB.'
INK=(30,24,18);ORANGE=(226,110,40);GREEN=(60,110,60);BARN=(150,90,50);CREAM=(246,240,226);DARK=(34,28,22)
S=lambda i:f'ck-{i}'
CAST=[dict(n='Ginger',st='ginger',crop=(0.5,0.0,0.98,1.0),g=1.05,job='You always have a plan. Organise who sits where before anyone else can.'),
 dict(n='The Knitter',st='knitter',crop=(0.0,0.0,0.62,1.0),g=1.05,job='You are sweet and a bit dreamy. Ask everyone what their favourite cosy jumper is.'),
 dict(n='The Farmers',st='farmers',crop=(0.12,0.0,0.62,1.0),g=1.05,job='You are always counting. Keep a count of how many helpings everyone has.'),
 dict(n='The Coop',st='coop',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You are a big chatty crowd. Start a group cheer when the pies come out.'),
 dict(n='The Lookouts',st='lookouts',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You can find anything, for a price. Trade the last bread roll for a favour.'),
 dict(n='The Flight',st='flight',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You believe anything can fly. Flap your arms whenever someone mentions dessert.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,232,214)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[30,24,18]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def egg(p,x,y,s=1.):
    """a little egg, for scores"""
    p.draw(lambda d:d.ellipse((x-17*s,y-24*s,x+17*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-10*s,y-16*s,x+4*s,y),190,260,fill=255,width=2),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,222,206),5701,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(ORANGE,TONER),10,10)
    p.text(1240,460,'HUT 17','Oswald',280,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'SECRET COOP MEETING. KNOCK THREE TIMES','Oswald',90,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.text(1240,900,'NO FARMERS ALLOWED','Oswald',80,p.on((140,200,130),TONER),'ms',2000,wt=600)
    p.photo(S('fence'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(GREEN,TONER),6,6)
    p.text(1240,2600,'TONIGHT WE ESCAPE TO DINNER','Oswald',112,p.on(GREEN,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('No chickens were harmed in the making of this menu.','Bring your best escape idea.','Chicken Run tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,238,224),5703,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE COOP MEETING','Oswald',190,p.on(ORANGE,TONER),'ms',2200,wt=600)
    p.text(1240,560,'SNACKS FOR PLANNING. NO CHICKEN, PROMISE','Oswald',74,p.on(GREEN,TONER),'ms',2200,wt=600)
    p.photo(S('hens'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('ROLL CALL','Curried egg and cress sandwiches'),('ROLL CALL',"Ploughman's board"),('ROLL CALL','Knitted cheese straws'),('THE PLAN','Beef and onion pies'),('THE PLAN','Leek, mushroom and cheddar pie'),('TAKE OFF','Jam roly poly'),('TAKE OFF','Honey malt hot chocolate')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(BARN,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(222,212,196),2)
    p.text(1240,2560,'EVERY PIE ON THIS MENU IS CHICKEN FREE','Oswald',72,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Meeting minutes taken in knitting.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):egg(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(240,220,196),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'COOP MEMBERSHIP','Oswald',34,p.on(ORANGE,TONER),'ls',700,wt=600);p.text(CW-70,110,'HUT '+str(17+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'STATUS: PLANNING AN ESCAPE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your escape job','BarlowCondensed-Bold',50,p.on(ORANGE,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Top secret plan. Tell nobody.','BarlowCondensed-Medium',34,p.on(GREEN,TONER),'ls',1060)
THINGS=['A spoon','A ball of wool','A teapot','A bicycle pump','An umbrella','A roller skate','A trampoline','A bucket','A garden hose','A bed sheet']
def card(p,n):
    c1=(ORANGE,GREEN)[n];c2=(GREEN,ORANGE)[n]
    p.text(90,240,'Escape plan','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'EVERY STEP NEEDS A NEW GADGET','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Build an escape plan together, one step each. On your turn, the person on your left names a thing from the list. Add the next step of the plan using that thing, in one sentence. If the table thinks your step works, you score a point. If the plan falls apart, start a new one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'GADGETS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(THINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'EGGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,150,136),2)
        for q in range(5):egg(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points stays behind and does the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['ginger','knitter','farmers','coop','lookouts','flight'];ICR=[(.45,0,1,1),(0,0,.65,1),(.1,0,.65,1),(0,0,1,1),(.05,0,.95,1),(.15,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(246,238,224),5740+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'COOP MEETING','Oswald',84,ORANGE,'ms',960,wt=600)
    p.text(80,320,'HUT '+str(17+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'TOP SECRET','CourierPrime-Bold',40,GREEN,'rs',400)
    p.text(80,450,'HEN','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'AGENDA','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in the coop: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GREEN,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Chicken Run, with dinner. Knock three times.','BarlowCondensed-Medium',40,ORANGE,'ms',940)
    return p
TABLE=(46,36,26);ORDER="egg sandwiches|ploughman's board|cheese straws|beef pies|leek pie|jam roly poly|hot chocolate"
META={'host':'the hen who runs the coop meetings','door':('Door sign: hut 17','A dark hut 17 sign with a still of the hens at the wire fence from the film. Secret coop meeting, knock three times.'),'show':('The coop meeting menu','A coop meeting menu with chicken free pies and the night\'s dishes'),'place':('Coop membership place cards','Six coop membership cards with a photo, and an escape job on the back'),'game':('Escape plan','Build an escape plan one step at a time, each step using a random gadget, then eggs for the food'),'whole':'The Chicken Run kit laid out flat: a hut 17 door sign, the coop meeting menu, coop membership place cards, an escape plan game card and a coop meeting invite','inside':['A hut 17 sign for the door','The coop meeting menu','A coop membership card and an escape job for each guest','An escape plan card for the table',"A coop meeting notice for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
