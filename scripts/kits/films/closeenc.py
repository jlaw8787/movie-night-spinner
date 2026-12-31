"""Close Encounters of the Third Kind (1977). After a night time encounter with a UFO, a power line worker cannot stop picturing a strange mountain, and finds his way to the place where visitors will land.
Showpiece: the Neary kitchen menu with a mashed potato mountain. Door: a night sky sighting notice. Place: sighting report cards with a secret on the back. Game: five notes, hum the opening of a well known tune with no words. Invite: a landing site pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Close Encounters of the Third Kind (1977)";KEY='close-encounters-of-the-third-kind-1977';PRE='ce'
STILLS={
 'roy':(6,),
 'lacombe':(10,),
 'jillian':(23,),
 'ship':(3,),
 'model':(31,),
 'sky':(35,)
}
CREDIT="Close Encounters of the Third Kind (1977), Columbia Pictures. Still via TMDB.";SHORT='Close Encounters (1977). Still via TMDB.'
INK=(18,20,30);GLOW=(240,190,80);VIOLET=(110,80,170);SKYB=(60,110,180);CREAM=(242,240,232);DARK=(10,12,26)
S=lambda i:f'ce-{i}'
CAST=[dict(n='Roy',st='roy',crop=(0.35,0.0,0.92,1.0),g=1.05,job='You cannot stop building things. Sculpt something out of your food before you eat it.'),
 dict(n='Lacombe',st='lacombe',crop=(0.45,0.0,0.98,1.0),g=1.05,job='You are a scientist who loves a mystery. Ask everyone what they would say to a visitor from space.'),
 dict(n='Jillian',st='jillian',crop=(0.28,0.05,0.64,1.0),g=1.05,job='You know something is out there. Keep glancing at the window all dinner.'),
 dict(n='The Mothership',st='ship',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You arrive with a big light show. Make a grand entrance when you bring out dessert.'),
 dict(n='The Mountain',st='model',crop=(0.35,0.0,0.92,1.0),g=1.05,job='You are always on someone\'s mind. Shape your mashed potato into a mountain and say it means something.'),
 dict(n='The Night Sky',st='sky',crop=(0.45,0.0,1.0,0.7),g=1.05,job='You are full of strange lights. Hum five notes whenever someone asks you a question.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(226,228,238)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[18,20,30]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def ufo(p,x,y,s=1.):
    """a little flying saucer, for scores"""
    p.draw(lambda d:d.ellipse((x-26*s,y-6*s,x+26*s,y+10*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.chord((x-12*s,y-20*s,x+12*s,y+4*s),180,360,outline=255,width=3),INK,1.)
    p.lines([(x-14*s,y+12*s,x-20*s,y+24*s),(x,y+12*s,x,y+26*s),(x+14*s,y+12*s,x+20*s,y+24*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (216,218,232),5001,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(GLOW,TONER),10,10)
    p.text(1240,460,'SIGHTING TONIGHT','Oswald',220,p.on(GLOW,TONER),'ms',2000,wt=600)
    p.text(1240,700,'STRANGE LIGHTS OVER THE HOUSE','Oswald',96,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,900,'VISITORS WELCOME. BRING AN APPETITE','Oswald',80,p.on((170,150,230),TONER),'ms',2000,wt=600)
    p.photo(S('sky'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(VIOLET,TONER),6,6)
    p.text(1240,2600,'WE ARE NOT ALONE AT THIS TABLE','Oswald',110,p.on(VIOLET,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Something is out there. Something is in the mash.','Please do not stare straight into the light.','Close Encounters tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,238,230),5003,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE FAMILY KITCHEN','Oswald',190,p.on(GLOW,TONER),'ms',2200,wt=600)
    p.text(1240,560,'PLAYING WITH YOUR FOOD IS ALLOWED TONIGHT','Oswald',72,p.on(VIOLET,TONER),'ms',2200,wt=600)
    p.photo(S('model'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('FIRST CONTACT','Five note crackers'),('FIRST CONTACT','Sweetcorn fritters'),('THE MOUNTAIN','Mashed potato mountain'),('THE TABLE','Roast chicken'),('THE MOUNTAIN','Big rock cake'),('THE SKY','Flying saucer meringues'),('THE FRIDGE','Strawberry lemonade')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',54,p.on(SKYB,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(212,212,220),2)
    p.text(1240,2560,'SCULPTING THE MASH IS ENCOURAGED','Oswald',72,p.on(VIOLET,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Seconds of mash are free. Sculpting is extra.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):ufo(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,212,236),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'SIGHTING REPORT','Oswald',34,p.on(VIOLET,TONER),'ls',700,wt=600);p.text(CW-70,110,'CASE '+str(77+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'SEEN AT: THE DINNER TABLE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'What you saw','BarlowCondensed-Bold',50,p.on(GLOW,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Classified report. Tell nobody.','BarlowCondensed-Medium',34,p.on(VIOLET,TONER),'ls',1060)
TUNES=['Happy Birthday','Twinkle Twinkle Little Star','Row Row Row Your Boat','Ode to Joy','Old MacDonald','Auld Lang Syne','The Wedding March','Mary Had a Little Lamb','Frere Jacques','Yankee Doodle']
def card(p,n):
    c1=(VIOLET,SKYB)[n];c2=(SKYB,VIOLET)[n]
    p.text(90,240,'Five notes','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TALK TO THE TABLE IN MUSIC','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a tune below in secret. Hum only the first five notes, no words. If nobody gets it, hum five more. The first person to name the tune scores a point, and so do you. Nobody gets it after three tries, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'TUNES TO HUM','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(TUNES):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SAUCERS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,152,166),2)
        for q in range(5):ufo(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points cleans the kitchen, mash and all.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['roy','lacombe','jillian','ship','model','sky'];ICR=[(.3,0,.95,1),(.4,0,1,1),(.2,0,.7,1),(.1,0,.9,1),(.3,0,.95,1),(.4,0,1,.75)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(240,238,230),5040+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'LANDING SITE PASS','Oswald',78,GLOW,'ms',960,wt=600)
    p.text(80,320,'PASS '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'THE MOUNTAIN','CourierPrime-Bold',40,VIOLET,'rs',440)
    p.text(80,450,'WITNESS','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'EVENT','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the site: '+CAST[k]['n'],'BarlowCondensed-Medium',42,SKYB,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Close Encounters, with dinner. Look up.','BarlowCondensed-Medium',40,VIOLET,'ms',940)
    return p
TABLE=(14,16,36);ORDER="five note crackers|sweetcorn fritters|mashed potato mountain|roast chicken|rock cake|saucer meringues|strawberry lemonade"
META={'host':'the man building a mountain in his living room','door':('Door sign: a sighting tonight','A dark night sky sighting sign with a still of the strange light over the farmhouse from the film. Visitors welcome.'),'show':('The family kitchen menu','A family kitchen menu with a mashed potato mountain and the night\'s dishes'),'place':('Sighting report place cards','Six sighting report cards with a photo, and a secret on the back'),'game':('Five notes','Hum the first five notes of a well known tune while the table guesses, then saucers for the food'),'whole':'The Close Encounters kit laid out flat: a sighting door sign, the family kitchen menu, sighting report place cards, a five notes game card and a landing site pass invite','inside':['A sighting sign for the door','The family kitchen menu','A sighting report and a secret for each guest','A five notes card for the table',"A landing site pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
