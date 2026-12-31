"""Honey, I Shrunk the Kids (1989). An inventor's shrinking machine accidentally shrinks his kids and the neighbours' kids, who must cross the backyard to get home.
Showpiece: the giant backyard picnic menu. Door: the attic lab, experiment in progress. Place: specimen labels with a secret experiment on the back. Game: ant's eye view, describe a normal thing as if you were tiny and the table guesses. Invite: a lab test sign up slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Honey, I Shrunk the Kids (1989)";KEY='honey-i-shrunk-the-kids-1989';PRE='hk'
STILLS={
 'wayne':(9,),
 'machine':(17,),
 'ant':(16,),
 'yard':(15,),
 'search':(7,),
 'tiny':(4,)
}
CREDIT="Honey, I Shrunk the Kids (1989), Walt Disney Pictures. Still via TMDB.";SHORT='Honey, I Shrunk the Kids (1989). Still via TMDB.'
INK=(22,26,22);GRASS=(70,140,60);RED=(214,58,44);SUN=(240,190,40);CREAM=(246,242,228);DARK=(30,48,30)
S=lambda i:f'hk-{i}'
CAST=[dict(n='The Inventor',st='wayne',crop=(0.25,0.0,0.75,1.0),g=1.05,job='Your ideas never quite work first time. Invent a new way to eat one dish.'),
 dict(n='The Machine',st='machine',crop=(0.0,0.0,0.75,1.0),g=1.05,job='You make things smaller. Cut the next round of food into tiny pieces for everyone.'),
 dict(n='The Ant',st='ant',crop=(0.0,0.05,0.6,1.0),g=1.05,job='You are a friendly helper. Carry plates for anybody who needs a hand.'),
 dict(n='The Backyard',st='yard',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You are a huge jungle. Make a wild animal noise whenever someone gets up from the table.'),
 dict(n='The Search Party',st='search',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You look very closely. Hunt for the last crumb on the table and point it out.'),
 dict(n='The Tiny Crew',st='tiny',crop=(0.64,0.0,0.86,0.72),g=1.05,job='You are very small tonight. Speak in a squeaky little voice for one whole course.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,240,220)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,26,22]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def glass(p,x,y,s=1.):
    """a little magnifying glass, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-24*s,x+12*s,y+8*s),outline=255,width=3),INK,1.)
    p.lines([(x+9*s,y+6*s,x+24*s,y+24*s)],INK,5)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,232,210),3901,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(SUN,TONER),10,10)
    p.text(1240,460,'ATTIC LAB','Oswald',250,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'EXPERIMENT IN PROGRESS. MIND YOUR STEP','Oswald',92,p.on(SUN,TONER),'ms',2000,wt=600)
    p.text(1240,900,'LOOK DOWN BEFORE YOU WALK IN','Oswald',80,p.on(RED,TONER),'ms',2000,wt=600)
    p.photo(S('machine'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(GRASS,TONER),6,6)
    p.text(1240,2600,'GIANT SNACKS INSIDE','Oswald',120,p.on(GRASS,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Tonight the food is huge and so is the fun.','Please do not sweep the floor.','Honey, I Shrunk the Kids tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (238,242,222),3903,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'BACKYARD PICNIC','Oswald',190,p.on(SUN,TONER),'ms',2200,wt=600)
    p.text(1240,560,'ALL SERVINGS SHOWN AT ANT SIZE','Oswald',76,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('yard'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('HUGE','Puffed rice ring'),('HUGE','Toy brick jelly blocks'),('HUGE','Backyard burgers and corn'),('HUGE','Giant pancakes'),('HUGE',"Backyard s'mores"),('HUGE','Giant cream cookie'),('HUGE','Watermelon pink lemonade')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',58,p.on(GRASS,TONER),'ls',420);p.text(700,y,b,'BarlowCondensed-Medium',84,INK,'ls',1500)
        p.lines([(260,y+30,2220,y+30)],(208,214,196),2)
    p.text(1240,2560,'ONE CRUMB FEEDS A WHOLE FAMILY OF ANTS','Oswald',74,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Check your cereal bowl before you take a spoonful.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):glass(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,230,196),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'LAB SPECIMEN','Oswald',34,p.on(GRASS,TONER),'ls',700,wt=600);p.text(CW-70,110,'NO. '+str(101+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'SIZE: ABOUT A QUARTER INCH','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your experiment','BarlowCondensed-Bold',50,p.on(SUN,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Lab notes. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
THINGS=['A fork','A sponge','A toothbrush','A garden hose','A sock','A spoonful of honey','A paper clip','A lawn mower','A cookie','A pair of glasses']
def card(p,n):
    c1=(GRASS,RED)[n];c2=(RED,GRASS)[n]
    p.text(90,240,"Ant's eye view",'Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'DESCRIBE IT LIKE YOU ARE TINY','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a thing below in secret, or think of your own. Describe it as if you were the size of an ant, without saying its name. A fork could be a shiny metal tree with four trunks. The first person to guess it scores a point, and so do you. Nobody gets it in a minute, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'THINGS TO DESCRIBE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(THINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'MAGNIFYING GLASSES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,160,140),2)
        for q in range(5):glass(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does a giant job: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['wayne','machine','ant','yard','search','tiny'];ICR=[(.2,0,.8,1),(0,0,.8,1),(0,0,.7,1),(0,0,1,1),(.1,0,.9,1),(.6,0,.9,.75)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(238,242,222),3940+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'LAB TEST SIGN UP','Oswald',80,SUN,'ms',960,wt=600)
    p.text(80,320,'TEST '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'THE ATTIC','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'VOLUNTEER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'TEST','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in the lab: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GRASS,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Honey, I Shrunk the Kids, with dinner.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(40,64,40);ORDER="rice ring|jelly blocks|burgers and corn|pancakes|s'mores|cream cookie|pink lemonade"
META={'host':'the inventor in the attic lab','door':('Door sign: the attic lab','A dark attic lab sign with a still of the shrinking machine from the film. Experiment in progress, look down before you walk in.'),'show':('The backyard picnic menu','A backyard picnic menu where every dish is giant'),'place':('Specimen label place cards','Six lab specimen labels with a photo, and a secret experiment on the back'),'game':("Ant's eye view",'Describe an everyday thing as if you were ant sized and the table guesses, then magnifying glasses for the food'),'whole':"The Honey, I Shrunk the Kids kit laid out flat: an attic lab door sign, the backyard picnic menu, specimen label place cards, an ant's eye view game card and a lab test invite",'inside':['An attic lab sign for the door','The backyard picnic menu','A specimen label and a secret experiment for each guest',"An ant's eye view card for the table","A lab test sign up for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
