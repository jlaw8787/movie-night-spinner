"""Demolition Man (1993). A tough cop frozen in 1996 is thawed out in a spotless, polite future city to catch an old enemy who escaped the freezer before him.
Showpiece: the fine dining menu of the future. Door: the city welcome screen. Place: citizen ID cards with a job on the back. Game: fine machine, everyone has a banned word and earns a ticket for saying it. Invite: a thaw notice."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Demolition Man (1993)";KEY='demolition-man-1993';PRE='dm'
STILLS={
 'spartan':(12,),
 'phoenix':(14,),
 'cocteau':(19,),
 'friendly':(42,),
 'pod':(32,),
 'city':(33,),
 'plate':(37,)
}
CREDIT="Demolition Man (1993), Warner Bros. Still via TMDB.";SHORT='Demolition Man (1993). Still via TMDB.'
INK=(20,22,30);CYAN=(40,170,200);PINK=(210,60,140);SILVER=(200,206,214);CREAM=(242,244,246);DARK=(18,22,34)
S=lambda i:f'dm-{i}'
CAST=[dict(n='Spartan',st='spartan',crop=(0.0,0.0,0.55,1.0),g=1.05,job='You were frozen for years and you are starving. Ask for a proper plate of food, loudly.'),
 dict(n='Huxley',st='spartan',crop=(0.56,0.0,1.0,1.0),g=1.05,job='You love anything old fashioned. Ask the table about the oldest film they still love.'),
 dict(n='Phoenix',st='phoenix',crop=(0.35,0.0,0.85,1.0),g=1.05,job='You are trouble in a good shirt. Swap two people\'s drinks when nobody is looking.'),
 dict(n='Cocteau',st='cocteau',crop=(0.28,0.1,0.66,1.0),g=1.05,job='You run the city and like things tidy. Make sure nobody puts elbows on the table.'),
 dict(n='Friendly',st='friendly',crop=(0.22,0.0,0.75,1.0),g=1.05,job='You live underground and love real food. Complain that the salad is too healthy.'),
 dict(n='The Freezer',st='pod',crop=(0.18,0.0,0.82,1.0),g=1.05,job='You keep things cold. Keep the drinks topped up with ice all night.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(230,236,242)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[20,22,30]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def snow(p,x,y,s=1.):
    """a little snowflake, for scores"""
    import math
    L=[]
    for a in range(3):
        t=a*math.pi/3;dx=math.cos(t)*22*s;dy=math.sin(t)*22*s;L.append((x-dx,y-dy,x+dx,y+dy))
    p.lines(L,INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,232,240),5901,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(CYAN,TONER),10,10)
    p.text(1240,440,'WELCOME, CITIZEN','Oswald',220,p.on(CYAN,TONER),'ms',2000,wt=600)
    p.text(1240,680,'THE YEAR IS 2032. DINNER IS NOW','Oswald',90,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,880,'PLEASE WIPE YOUR FEET POLITELY','Oswald',80,p.on(PINK,TONER),'ms',2000,wt=600)
    p.photo(S('city'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(PINK,TONER),6,6)
    p.text(1240,2600,'DEFROST DINNER','Oswald',120,p.on(PINK,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Thawed out and still wants a proper feed.','Fines apply for bad table manners.','Demolition Man tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (238,240,244),5903,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'FINE DINING, 2032','Oswald',200,p.on(CYAN,TONER),'ms',2200,wt=600)
    p.text(1240,560,'EVERY DISH APPROVED BY THE CITY','Oswald',80,p.on(PINK,TONER),'ms',2200,wt=600)
    p.photo(S('plate'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('ARRIVAL','Chips and salsa'),('ARRIVAL','Seaweed rice crackers'),('MAIN COURSE','Fish tacos, pico de gallo'),('UNDERGROUND','Proper beef burger'),('DESSERT','Layered jelly cubes'),('REFRESHMENT','Cucumber elderflower spritz')]
    for i,(a,b) in enumerate(L):
        y=1500+i*150;p.text(260,y,a,'CourierPrime-Bold',56,p.on(PINK,TONER),'ls',480);p.text(800,y,b,'BarlowCondensed-Medium',84,INK,'ls',1400)
        p.lines([(260,y+30,2220,y+30)],(210,214,222),2)
    p.text(1240,2560,'ALL DISHES ARE NOW TACOS. MOSTLY','Oswald',74,p.on(CYAN,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Underground burger served with no questions asked.',font='GochiHand',size=80,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):snow(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,224,236),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'CITIZEN ID','Oswald',34,p.on(PINK,TONER),'ls',700,wt=600);p.text(CW-70,110,'NO. '+str(2032+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'STATUS: THAWED AND HUNGRY','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your city job','BarlowCondensed-Bold',50,p.on(CYAN,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Classified. Tell nobody.','BarlowCondensed-Medium',34,p.on(PINK,TONER),'ls',1060)
WORDS=['Yes','No','Dinner','Food','Like','Really','Okay','Mine','Please','Good']
def card(p,n):
    c1=(CYAN,PINK)[n];c2=(PINK,CYAN)[n]
    p.text(90,240,'Fine machine','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'ONE BANNED WORD EACH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Before the food comes out, everyone picks a word from the list below and tells the table. That word is now banned for everyone. Anyone who says a banned word gets a ticket from the person whose word it was. Keep your tickets in front of you. Fewest tickets at dessert wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'BANNED WORDS TO PICK FROM','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(WORDS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',46,INK,'ls',600)
    p.text(90,1450,'TICKETS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SNOWFLAKES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,166),2)
        for q in range(5):snow(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Most tickets clears the table. Politely.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['spartan','spartan','phoenix','cocteau','friendly','pod'];ICR=[(0,0,.55,1),(.55,0,1,1),(.3,0,.85,1),(.25,.1,.68,1),(.2,0,.78,1),(.15,0,.85,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(238,240,244),5940+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'THAW NOTICE','Oswald',90,CYAN,'ms',960,wt=600)
    p.text(80,320,'POD '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'RELEASED','CourierPrime-Bold',40,PINK,'rs',400)
    p.text(80,450,'CITIZEN','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also thawed tonight: '+CAST[k]['n'],'BarlowCondensed-Medium',42,PINK,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Demolition Man, with dinner. Come hungry.','BarlowCondensed-Medium',40,CYAN,'ms',940)
    return p
TABLE=(24,28,40);ORDER="chips and salsa|rice crackers|fish tacos|burger|jelly cubes|spritz"
META={'host':'a polite citizen of a spotless future city','door':('Door sign: welcome, citizen','A future city welcome sign with a still of the gleaming city from the film. Please wipe your feet politely.'),'show':('Fine dining, 2032','A future fine dining menu with the night\'s dishes and an underground burger'),'place':('Citizen ID place cards','Six citizen ID cards with a photo, and a city job on the back'),'game':('Fine machine','Everyone bans a word, then hands out tickets to anyone who says one, then snowflakes for the food'),'whole':'The Demolition Man kit laid out flat: a welcome citizen door sign, the fine dining menu, citizen ID place cards, a fine machine game card and a thaw notice invite','inside':['A welcome citizen sign for the door','The fine dining menu','A citizen ID and a city job for each guest','A fine machine card for the table',"A thaw notice for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
