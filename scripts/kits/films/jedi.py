"""Return of the Jedi (1983). Luke faces his father and the Emperor while the rebels and the forest Ewoks fight to bring down a new battle station.
Showpiece: the Ewok village treetop feast menu. Door: the forest moon picnic sign. Place: strike team cards with a part in the plan on the back. Game: forest talk, describe a thing in made up words and the table guesses. Invite: a strike team briefing."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Return of the Jedi (1983)";KEY='return-of-the-jedi-1983';PRE='rj'
STILLS={
 'luke':(30,),
 'leia':(20,),
 'han':(20,),
 'chewie':(20,),
 'emperor':(54,),
 'party':(37,),
 'village':(36,)
}
CREDIT="Return of the Jedi (1983), Lucasfilm. Still via TMDB.";SHORT='Return of the Jedi (1983). Still via TMDB.'
INK=(20,26,18);PINE=(46,92,52);BARK=(132,84,46);FIRE=(232,140,40);CREAM=(242,238,224);DARK=(18,30,22)
S=lambda i:f'rj-{i}'
CAST=[dict(n='Luke',st='luke',crop=(0.42,0.0,0.95,1.0),g=1.05,job='You stay calm under pressure. Keep smiling, even if someone tries to wind you up tonight.'),
 dict(n='Leia',st='leia',crop=(0.48,0.15,0.75,0.62),g=1.05,job='You make friends fast. Learn one new thing about the person next to you.'),
 dict(n='Han',st='han',crop=(0.55,0.48,0.85,1.0),g=1.05,job='You always say you have a plan. Make up a plan for who does the washing up.'),
 dict(n='Chewbacca',st='chewie',crop=(0.62,0.0,0.92,0.5),g=1.05,job='You are big and loyal. Give a loud happy roar when the main course arrives.'),
 dict(n='The Emperor',st='emperor',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You love a scheme. Quietly try to get the last piece of dessert without anyone noticing.'),
 dict(n='The Party',st='party',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You love a celebration. Start a round of applause for the cook.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(230,234,216)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[20,26,18]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def pine(p,x,y,s=1.):
    """a little pine tree, for scores"""
    p.lines([(x,y-26*s,x-14*s,y-6*s),(x,y-26*s,x+14*s,y-6*s),(x-14*s,y-6*s,x-6*s,y-6*s),(x+14*s,y-6*s,x+6*s,y-6*s),(x-6*s,y-6*s,x-20*s,y+14*s),(x+6*s,y-6*s,x+20*s,y+14*s),(x-20*s,y+14*s,x+20*s,y+14*s),(x,y+14*s,x,y+26*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (220,226,206),4101,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(FIRE,TONER),10,10)
    p.text(1240,460,'THE FOREST MOON','Oswald',220,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'PICNIC TONIGHT. FOLLOW THE CAMPFIRES','Oswald',92,p.on(FIRE,TONER),'ms',2000,wt=600)
    p.text(1240,900,'MIND THE NETS IN THE TREES','Oswald',80,p.on(BARK,TONER),'ms',2000,wt=600)
    p.photo(S('party'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(PINE,TONER),6,6)
    p.text(1240,2600,'A FEAST IN THE TREES','Oswald',120,p.on(PINE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Rebels, droids and small furry friends welcome.','Bring a big appetite and dancing feet.','Return of the Jedi tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (236,232,214),4103,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'TREETOP FEAST','Oswald',200,p.on(FIRE,TONER),'ms',2200,wt=600)
    p.text(1240,560,'THE EWOK VILLAGE. SERVED BY CAMPFIRE','Oswald',76,p.on(PINE,TONER),'ms',2200,wt=600)
    p.photo(S('village'),(.05,0,.95,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('PALACE','Crispy chicken bites'),('PALACE','Crumbed prawn bites'),('FOREST','Forest berries'),('FOREST','Honey roast chicken'),('PALACE','Smoked brisket'),('FOREST','Berry crumble'),('FARM','Blue pineapple lime milk')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',58,p.on(BARK,TONER),'ls',420);p.text(700,y,b,'BarlowCondensed-Medium',84,INK,'ls',1500)
        p.lines([(260,y+30,2220,y+30)],(210,206,190),2)
    p.text(1240,2560,'GUESTS OF HONOUR EAT FIRST','Oswald',74,p.on(FIRE,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'No one goes in the cooking pot tonight. Promise.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):pine(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(212,224,200),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'STRIKE TEAM','Oswald',34,p.on(PINE,TONER),'ls',700,wt=600);p.text(CW-70,110,'TEAM '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'LANDING: THE FOREST MOON','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your part in the plan','BarlowCondensed-Bold',50,p.on(FIRE,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Secret mission. Tell nobody.','BarlowCondensed-Medium',34,p.on(FIRE,TONER),'ls',1060)
THINGS=['A toothbrush','An umbrella','A birthday cake','A bicycle','A pizza','A snowman','A haircut','A rubbish bin','A selfie','A swimming pool']
def card(p,n):
    c1=(PINE,FIRE)[n];c2=(FIRE,PINE)[n]
    p.text(90,240,'Forest talk','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'NO REAL WORDS ALLOWED','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a thing below in secret. Get the table to guess it using only made up words, sounds, pointing and acting. No real words at all, in any language. The first person to guess it scores a point, and so do you. Nobody gets it in a minute, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'THINGS TO EXPLAIN','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(THINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PINE TREES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,140),2)
        for q in range(5):pine(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points cleans up the village: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['luke','leia','han','chewie','emperor','party'];ICR=[(.4,0,.95,1),(.45,.1,.78,.65),(.52,.45,.88,1),(.6,0,.95,.55),(.15,0,.85,1),(.05,0,.95,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(236,232,214),4140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'BRIEFING','Oswald',84,FIRE,'ms',960,wt=600)
    p.text(80,320,'TEAM '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'FOREST MOON','CourierPrime-Bold',40,PINE,'rs',400)
    p.text(80,450,'RECRUIT','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'MISSION','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the team: '+CAST[k]['n'],'BarlowCondensed-Medium',42,PINE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Return of the Jedi, with dinner. Picnic in the trees.','BarlowCondensed-Medium',38,FIRE,'ms',940)
    return p
TABLE=(24,40,28);ORDER="chicken bites|prawn bites|forest berries|honey roast chicken|smoked brisket|berry crumble|blue milk"
META={'host':'the chief of the Ewok village','door':('Door sign: the forest moon picnic','A dark forest moon picnic sign with a still of the heroes celebrating in the Ewok village from the film. Follow the campfires.'),'show':('The treetop feast menu','An Ewok village treetop feast menu with the night\'s dishes'),'place':('Strike team place cards','Six strike team cards with a photo, and a part in the plan on the back'),'game':('Forest talk','Explain a thing using only made up words and acting while the table guesses, then pine trees for the food'),'whole':'The Return of the Jedi kit laid out flat: a forest moon door sign, the treetop feast menu, strike team place cards, a forest talk game card and a briefing invite','inside':['A forest moon sign for the door','The treetop feast menu','A strike team card and a secret part in the plan for each guest','A forest talk card for the table',"A briefing for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
