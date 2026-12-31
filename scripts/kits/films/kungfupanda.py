"""Kung Fu Panda (2008). A noodle shop panda who loves kung fu is unexpectedly chosen as the Dragon Warrior and has to protect the Valley of Peace.
Showpiece: the noodle shop menu. Door: the Jade Palace steps. Place: training scrolls with a job on the back. Game: chopstick challenge, move as many peanuts as you can in thirty seconds. Invite: a training hall pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Kung Fu Panda (2008)";KEY='kung-fu-panda-2008';PRE='kp'
STILLS={
 'po':(33,),
 'shifu':(23,),
 'tigress':(31,),
 'oogway':(34,),
 'tailung':(26,),
 'five':(27,),
 'tree':(14,),
 'shop':(7,)
}
CREDIT="Kung Fu Panda (2008), DreamWorks Animation. Still via TMDB.";SHORT='Kung Fu Panda (2008). Still via TMDB.'
INK=(36,24,18);GOLD=(230,168,40);RED=(186,40,30);JADE=(40,128,98);CREAM=(250,242,224);DARK=(48,22,16)
S=lambda i:f'kp-{i}'
CAST=[dict(n='Po',st='po',crop=(0.15,0.0,0.65,1.0),g=1.05,job='You are always hungry and always cheerful. Get excited about every dish like it is the best you have ever had.'),
 dict(n='Shifu',st='shifu',crop=(0.5,0.0,0.98,1.0),g=1.05,job='You are a strict teacher. Correct everyone\'s chopstick technique.'),
 dict(n='Tigress',st='tigress',crop=(0.3,0.0,0.65,0.7),g=1.05,job='You are tough and focused. Do not smile until dessert, no matter what.'),
 dict(n='Oogway',st='oogway',crop=(0.45,0.0,0.95,1.0),g=1.05,job='You are very old and very calm. Say something wise and slightly confusing once during dinner.'),
 dict(n='Tai Lung',st='tailung',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You want what everyone else has. Try to swap your plate for a better one.'),
 dict(n='The Furious Five',st='five',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You are a team of five. Get the whole table to do a group pose for a photo.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(246,234,206)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[36,24,18]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def dumpling(p,x,y,s=1.):
    """a little dumpling, for scores"""
    p.draw(lambda d:d.chord((x-24*s,y-20*s,x+24*s,y+26*s),180,360,outline=255,width=3),INK,1.)
    p.lines([(x-24*s,y+3*s,x+24*s,y+3*s),(x-8*s,y-14*s,x-6*s,y-4*s),(x,y-17*s,x,y-6*s),(x+8*s,y-14*s,x+6*s,y-4*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (244,226,196),7201,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(150,30,24) if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(GOLD,TONER),10,10)
    p.text(1240,440,'THE TRAINING HALL','Oswald',210,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.text(1240,680,'SHOES OFF. BOW ON ENTRY','Oswald',96,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,880,'ONE THOUSAND STEPS TO THE TABLE','Oswald',80,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.photo(S('tree'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.1,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(JADE,TONER),6,6)
    p.text(1240,2600,'DUMPLING NIGHT','Oswald',120,p.on(JADE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Dragon Warrior. Dumpling lover.','Bring your appetite and your best pose.','Kung Fu Panda tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (250,242,224),7203,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,(150,30,24),0)
    p.text(1240,300,'THE NOODLE SHOP','Oswald',210,p.on(GOLD,TONER),'ms',2200,wt=600)
    p.text(1240,560,'FAMILY RECIPES, VALLEY FAMOUS','Oswald',80,p.on(JADE,TONER),'ms',2200,wt=600)
    p.photo(S('shop'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('WARM UP','Steamed dumplings'),('WARM UP','Fresh peaches'),('WARM UP','Red bean buns'),('TRAINING','House noodle soup'),('TRAINING','Kung pao chicken'),('MASTERY','Almond cookies'),('MASTERY','Iced peach jasmine tea')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(RED,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(230,214,186),2)
    p.text(1240,2560,'ALL DUMPLINGS MUST BE SHARED. EVEN THE LAST ONE','Oswald',68,p.on(RED,TONER),'ms',2100,wt=600)
    p.hand(1240,2800,'Eat slowly. Chew like a master.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):dumpling(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(246,226,190),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'TRAINING SCROLL','Oswald',34,p.on(RED,TONER),'ls',700,wt=600);p.text(CW-70,110,'STUDENT '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'LEVEL: STILL LEARNING','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your training','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Secret technique. Tell nobody.','BarlowCondensed-Medium',34,p.on(JADE,TONER),'ls',1060)
def card(p,n):
    c1=(RED,JADE)[n];c2=(JADE,RED)[n]
    p.text(90,240,'Chopstick challenge','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'THIRTY SECONDS. ONE BOWL TO ANOTHER','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Put a bowl of peanuts, or dried beans, in front of you and an empty bowl beside it. When the timer starts, move as many as you can into the empty bowl using only chopsticks. Thirty seconds on a phone timer. Count what made it across. Most moved is the master.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'HOW MANY MOVED','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Student '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,148,126),2)
    p.text(90,1450,'MASTER OF THE NIGHT','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'DUMPLINGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,148,126),2)
        for q in range(5):dumpling(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest moved washes the bowls. With chopsticks.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['po','shifu','tigress','oogway','tailung','five'];ICR=[(.05,0,.7,1),(.4,0,1,1),(.25,0,.7,.6),(.4,0,1,1),(.1,0,.9,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(250,242,224),7240+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,(150,30,24),0)
    p.text(540,130,'TRAINING HALL PASS','Oswald',76,GOLD,'ms',960,wt=600)
    p.text(80,320,'MAT '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'BEGINNER','CourierPrime-Bold',40,JADE,'rs',400)
    p.text(80,450,'STUDENT','CourierPrime-Bold',38,INK,'ls',340);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'LESSON','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also training: '+CAST[k]['n'],'BarlowCondensed-Medium',42,RED,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Kung Fu Panda, with dinner. Bring chopsticks.','BarlowCondensed-Medium',40,JADE,'ms',940)
    return p
TABLE=(52,26,18);ORDER="dumplings|peaches|red bean buns|noodle soup|kung pao chicken|almond cookies|peach tea"
META={'host':'the noodle cook in a peaceful valley','door':('Door sign: the training hall','A training hall sign with a still of the peach tree on the hill at night from the film. Shoes off, bow on entry.'),'show':('The noodle shop menu','A family noodle shop menu with the night\'s dishes from warm up to mastery'),'place':('Training scroll place cards','Six training scrolls with a photo, and a training job on the back'),'game':('Chopstick challenge','Move as many peanuts as you can between bowls with chopsticks in thirty seconds, then dumplings for the food'),'whole':'The Kung Fu Panda kit laid out flat: a training hall door sign, the noodle shop menu, training scroll place cards, a chopstick challenge game card and a training hall pass invite','inside':['A training hall sign for the door','The noodle shop menu','A training scroll and a job for each guest','A chopstick challenge card for the table',"A training hall pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
