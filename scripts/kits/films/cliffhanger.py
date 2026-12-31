"""Cliffhanger (1993). A mountain rescue climber is pulled back up the Rockies to face a gang of thieves hunting for cases of stolen cash in the snow.
Showpiece: the ranger hut menu. Door: the rescue station sign. Place: climbing permits with a rescue job on the back. Game: rope team, a word chain where anyone who hesitates drops off the rope. Invite: a rescue callout."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Cliffhanger (1993)";KEY='cliffhanger-1993';PRE='cl'
STILLS={
 'gabe':(6,),
 'jessie':(16,),
 'qualen':(21,),
 'heli':(26,),
 'gang':(23,),
 'peak':(4,),
 'night':(14,)
}
CREDIT="Cliffhanger (1993), Carolco Pictures. Still via TMDB.";SHORT='Cliffhanger (1993). Still via TMDB.'
INK=(24,30,38);ICE=(70,140,190);ORANGE=(222,92,36);GRANITE=(110,116,124);CREAM=(242,244,246);DARK=(26,34,46)
S=lambda i:f'cl-{i}'
CAST=[dict(n='Gabe',st='gabe',crop=(0.25,0.0,0.8,1.0),g=1.05,job='You are the rescue climber. Help anyone who is struggling to reach a dish across the table.'),
 dict(n='Jessie',st='jessie',crop=(0.62,0.0,0.98,1.0),g=1.05,job='You know these mountains best. Tell everyone the best place to go walking near home.'),
 dict(n='Qualen',st='qualen',crop=(0.5,0.0,0.98,1.0),g=1.05,job='You only care about the loot. Try to collect the most bread rolls on your side of the table.'),
 dict(n='The Rescue Chopper',st='heli',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You swoop in when needed. Refill any empty glass before anyone asks.'),
 dict(n='The Gang',st='gang',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You are a crowd of bad planners. Argue about which film to watch next time.'),
 dict(n='The Peak',st='peak',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You are very cold and very high up. Ask for an extra blanket or a warm drink.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(230,236,242)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[24,30,38]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def peak(p,x,y,s=1.):
    """a little mountain peak, for scores"""
    p.draw(lambda d:d.polygon([(x-24*s,y+18*s),(x-4*s,y-22*s),(x+6*s,y-4*s),(x+12*s,y-12*s),(x+24*s,y+18*s)],outline=255,width=3),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,232,238),6301,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(ORANGE,TONER),10,10)
    p.text(1240,440,'RESCUE STATION','Oswald',230,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,680,'ROCKY MOUNTAIN RANGER HUT','Oswald',96,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.text(1240,880,'CLIP IN, BOOTS OFF, COME AND EAT','Oswald',80,p.on((170,200,225),TONER),'ms',2000,wt=600)
    p.photo(S('peak'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.1,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(ICE,TONER),6,6)
    p.text(1240,2600,'SUMMIT SUPPER','Oswald',120,p.on(ICE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Mountain air. Hearty grub.','Hold on tight to your plate.','Cliffhanger tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (238,242,246),6303,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE RANGER HUT','Oswald',200,p.on(ORANGE,TONER),'ms',2200,wt=600)
    p.text(1240,560,'HOT FOOD FOR COLD CLIMBERS','Oswald',80,p.on(ICE,TONER),'ms',2200,wt=600)
    p.photo(S('heli'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('BASE CAMP','Smoked trout pate'),('BASE CAMP','Roast pumpkin soup'),('BASE CAMP','Peppered beef jerky'),('THE CLIMB','Maple mustard chicken, charred corn'),('THE CLIMB','Sirloin steak, foil baked potatoes'),('THE SUMMIT','Apple strudel'),('THE SUMMIT','Hot buttered rum')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(ICE,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',80,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(212,218,226),2)
    p.text(1240,2560,'NOBODY GETS LEFT ON THE MOUNTAIN','Oswald',76,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Strudel delivered by rope, if needed.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):peak(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(216,226,236),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'CLIMBING PERMIT','Oswald',34,p.on(ORANGE,TONER),'ls',700,wt=600);p.text(CW-70,110,'ROPE '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'GRADE: VERY HUNGRY','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your rescue job','BarlowCondensed-Bold',50,p.on(ORANGE,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Radio silence. Tell nobody.','BarlowCondensed-Medium',34,p.on(ICE,TONER),'ls',1060)
def card(p,n):
    c1=(ICE,ORANGE)[n];c2=(ORANGE,ICE)[n]
    p.text(90,240,'Rope team','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'HESITATE AND YOU DROP OFF','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone is tied to the same rope. The leader says any word. Going round the table, each person says a new word that starts with the last letter of the word before. Take more than three seconds, or repeat a word, and you drop off the rope. Last climber still hanging on wins the round.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'ROUNDS WON','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Climber '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',320);p.lines([(440,y+10,1000,y+10)],(150,154,162),2)
    p.text(90,1450,'BEST WORD OF THE NIGHT','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PEAKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,154,162),2)
        for q in range(5):peak(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'First off the rope carries the dishes down the mountain.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['gabe','jessie','qualen','heli','gang','peak'];ICR=[(.2,0,.85,1),(.55,0,1,1),(.45,0,1,1),(.15,0,.8,1),(.1,0,.9,1),(.15,0,.85,1)];IG=[1.05,1.05,1.05,1.05,1.05,1.1]
def invite(k):
    p=Page(IW,IH,(238,242,246),6340+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'RESCUE CALLOUT','Oswald',84,ORANGE,'ms',960,wt=600)
    p.text(80,320,'TEAM '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'URGENT','CourierPrime-Bold',40,ICE,'rs',400)
    p.text(80,450,'CLIMBER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'TASK','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the team: '+CAST[k]['n'],'BarlowCondensed-Medium',42,ICE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Cliffhanger, with dinner. Bring a warm jacket.','BarlowCondensed-Medium',40,ORANGE,'ms',940)
    return p
TABLE=(28,36,48);ORDER="trout pate|pumpkin soup|beef jerky|maple chicken|sirloin|apple strudel|buttered rum"
META={'host':'the cook at a mountain rescue ranger hut','door':('Door sign: rescue station','A mountain rescue station sign with a still of a climber high on the rocky peaks from the film. Clip in, boots off, come and eat.'),'show':('The ranger hut menu','A ranger hut menu with the night\'s dishes from base camp to the summit'),'place':('Climbing permit place cards','Six climbing permits with a photo, and a rescue job on the back'),'game':('Rope team','A word chain where each word starts with the last letter of the one before, and anyone who hesitates drops off the rope, then peaks for the food'),'whole':'The Cliffhanger kit laid out flat: a rescue station door sign, the ranger hut menu, climbing permit place cards, a rope team game card and a rescue callout invite','inside':['A rescue station sign for the door','The ranger hut menu','A climbing permit and a rescue job for each guest','A rope team card for the table',"A rescue callout for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
