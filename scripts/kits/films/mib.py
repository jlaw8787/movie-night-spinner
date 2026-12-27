"""Men in Black (1997). Two agents, one cat with a galaxy on its collar, and a farmer whose skin does not fit.
Showpiece: the tabloid front page, best reporting on the planet. Door: arrivals desk. Place: black sunglasses with the photo in one lens. Game: explain yourself, pick the target and argue it like J. Invite: a plain white card on black."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Men in Black (1997)";KEY='men-in-black-1997';PRE='mib'
STILLS={
 'j':(45,),
 'k':(47,),
 'zed':(50,),
 'laurel':(34,),
 'edgar':(39,),
 'orion':(52,),
 'bench':(68,),
 'chair':(46,),
 'saucer':(67,),
 'pawn':(42,),
 'coffee':(29,),
 'pair':(36,)
}
CREDIT="Men in Black (1997), Columbia Pictures. Still via TMDB.";SHORT='Men in Black (1997). Still via TMDB.'
INK=(18,18,20);NEWS=(234,230,218);RED=(196,30,36);GREY=(120,122,128);BLUE=(40,70,140)
S=lambda i:f'mib-{i}'
CAST=[dict(n='Agent J',st='j',crop=(0.24,0.0,0.76,1),g=1.05,job='You ask a lot of questions. Make a big entrance. Mention, more than once, that you look good in a black suit.'),
 dict(n='Agent K',st='k',crop=(0.4,0.08,0.84,0.92),g=1.15,job='Say almost nothing. Read the paper at the table. Tell anyone who asks too many questions to forget it.'),
 dict(n='Zed',st='zed',crop=(0.3,0.0,0.92,1),g=1.0,job='You run this place. Tell one guest they will have to give up their name. Point out that everyone here dresses alike for a reason.'),
 dict(n='Dr Laurel Weaver',st='laurel',crop=(0.36,0.0,0.92,1),g=1.1,job='You work in a morgue and nothing shocks you. Be calm about something gross. Ask for a job before you leave.'),
 dict(n='Edgar',st='edgar',crop=(0.08,0.0,0.36,1),g=1.25,job='Your skin does not quite fit. Ask the host for sugar in your water. Keep adjusting your face.'),
 dict(n='Orion',st='orion',crop=(0.22,0.1,0.8,0.95),g=1.05,job='You are a cat with a galaxy on your collar. Ignore everyone. Refuse to give up your chair for any reason.')]
stock=lambda k:(244,244,240)
NAME=dict(x=590,y=410,w=540,s=104)
GSTOCK=[(244,244,240),(238,240,244)]
DISH=dict(x=90,y=(2180,2280),w=560,s=44)
FIELDS=dict(guest=dict(x=540,y=1230,w=720,s=106,f='felt',rot=-1,col=[18,18,20],a='m'),host=dict(x=330,y=1470,w=600,s=84),day=dict(x=330,y=1590,w=360,s=84),time=dict(x=790,y=1590,w=220,s=84))
def door(low):
    p=Page(2480,3508,(232,232,228),311,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,700,INK)
    p.text(1240,330,'ARRIVALS','Michroma',230,p.on((244,244,240),TONER),'ms',2200)
    p.text(1240,520,'ALL VISITORS FROM OFF THE PLANET, PLEASE DECLARE YOURSELVES','BarlowCondensed-Bold',70,p.on((200,200,204),TONER),'ms',2200)
    p.photo(S('coffee'),(.0,.0,1,1),1900,1180,1240,1420,1.5,1.05,border=30,tapes=((-.9,-1,-30),(.9,-1,30)))
    for i,t in enumerate(('Keep your human disguise on at the table.','Two heads, one plate. House rules.','No flash photography. We have our own.')):p.text(1240,2280+i*120,t,'BarlowCondensed-Medium',80,INK,'ms',2200)
    p.lines([(400,2680,2080,2680)],INK,5)
    p.text(1240,2860,'MEN IN BLACK TONIGHT, WITH DINNER','Michroma',80,INK,'ms',2200)
    p.hand(1240,3180,'black suits optional. sunglasses after dark, why not',size=96,col=BIRO,rot=-1.5,seed=4,a='m',w=2100);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,NEWS,313,low,tex='Paper001',amt=.8);p.CREDIT=CREDIT
    if not p.low:p.block(140,140,2340,420,RED)
    p.text(1240,360,'THE HOT SHEET','BowlbyOne',230,p.on((250,246,236),TONER),'ms',2100)
    p.text(160,480,'BEST REPORTING ON THE PLANET','BarlowCondensed-Bold',54,INK,'ls',1100);p.text(2320,480,'ON SALE AT EVERY CHECKOUT','BarlowCondensed-Bold',54,INK,'rs',1100)
    p.lines([(140,510,2340,510)],INK,6)
    p.text(1240,760,'FARMER\'S WIFE:','AbrilFatface',190,INK,'ms',2160);p.text(1240,960,'HUSBAND REPLACED','AbrilFatface',190,INK,'ms',2160);p.text(1240,1160,'BY SOMETHING ELSE','AbrilFatface',190,RED,'ms',2160)
    p.text(1240,1260,'She says his skin did not fit and he wanted sugar in his water. Page 2.','BarlowCondensed-Medium',66,INK,'ms',2160)
    p.photo(S('saucer'),(.0,.0,1,1),1300,780,860,1820,-2,1.1,border=18)
    p.text(860,2290,'Flaming saucer lands in Queens. City says it was a stage show.','BarlowCondensed-Medium',46,INK,'ms',1300)
    p.photo(S('orion'),(.0,.0,1,1),640,480,1940,1720,3,1.05,border=18)
    p.text(1940,2060,'CAT WEARS GALAXY','BowlbyOne',58,RED,'ms',700);p.text(1940,2140,'ON ITS COLLAR','BowlbyOne',58,RED,'ms',700)
    p.lines([(140,2400,2340,2400)],INK,5)
    H=[('MORGUE DOCTOR SAYS BODY','HAD A LITTLE MAN IN ITS HEAD'),('ELVIS NOT DEAD,','JUST WENT HOME'),('PAWN SHOP OWNER','GROWS HEAD BACK')]
    for i,(a,b) in enumerate(H):
        x=140+i*740;p.text(x+350,2540,a,'BarlowCondensed-Bold',58,INK,'ms',660);p.text(x+350,2620,b,'BarlowCondensed-Bold',58,INK,'ms',660)
        p.para(x+20,2700,['Witnesses say they saw it,','then a bright flash, then','they could not remember why','they had called us.'],'SpecialElite',38,640,INK,1.3)
        if i:p.lines([(x,2440,x,3020)],INK,3)
    p.lines([(140,3060,2340,3060)],INK,5)
    p.text(1240,3160,'READ IT BEFORE THEY FLASH YOU. THE NEW YORK TIMES GETS LUCKY SOMETIMES.','BarlowCondensed-Bold',50,INK,'ms',2160)
    p.hand(1800,3330,'K: page 2. circled.',size=90,col=BIRO,rot=-3,seed=9,w=800);return p.out('show-black' if low else 'show')
def lens(d,w,h):d.rounded_rectangle((0,0,w-1,h-1),int(h*.42),fill=255)
def front(p,k,c):
    p.draw(lambda d:[d.rounded_rectangle((60,60,540,330),110,fill=255),d.rounded_rectangle((640,60,1120,330),110,fill=255),d.rectangle((520,110,660,150),fill=255),d.line((60,110,20,80),fill=255,width=16),d.line((1120,110,1160,80),fill=255,width=16)],INK)
    p.cut(S(c['st']),c['crop'],440,240,300,195,lens,0,c['g'],credit=False)
    if p.low:p.draw(lambda d:d.rounded_rectangle((640,60,1120,330),110,fill=255),(250,250,250));p.draw(lambda d:d.rounded_rectangle((640,60,1120,330),110,outline=255,width=10),TONER)
    p.text(880,170,'MEN','Michroma',40,p.on((140,140,146),TONER),'ms',400);p.text(880,230,'IN BLACK','Michroma',30,p.on((140,140,146),TONER),'ms',400)
    p.text(60,410,c['n'].upper(),'Michroma',30,INK,'ls',500);p.text(60,460,'Wear these. You will see why.','BarlowCondensed-Medium',30,INK,'ls',500)
    p.lines([(590,430,CW-60,430)],INK,3)
def back(p,k,c):
    p.text(60,110,'YOUR ASSIGNMENT','Michroma',40,INK,'ls',700);p.text(CW-60,110,c['n'],'BarlowCondensed-Bold',46,RED,'rs',420)
    p.lines([(60,140,CW-60,140)],INK,4)
    job(p,c,60,210,1060,50,'BarlowCondensed-Medium');p.text(60,505,'This card will be neuralysed after pudding. Enjoy it now.','BarlowCondensed-Medium',32,GREY,'ls',1060)
R=[('A man arguing with a lamp post','A woman with a toaster under one arm','A child with a library card'),('A pug reading the paper','A pigeon wearing one shoe','A jogger at three in the morning'),('A farmer in a suit two sizes small','A man stirring sugar into water','A tourist with no shadow'),('A cat that will not move','A taxi with no driver','A hot dog cart with no customers'),('A dentist who is very tall','A baby that is already walking','A busker with six hands'),('A man selling sunglasses at night','A lady with a lot of cats','A pawn shop with nothing in it')]
def card(p,n):
    c1=(INK,BLUE)[n]
    p.text(90,190,'EXPLAIN YOURSELF','Michroma',90,c1,'ls',1480);p.text(90,270,'THE TEST WHERE THE ANSWER MATTERS LESS THAN THE REASON','BarlowCondensed-Bold',40,INK,'ls',1480)
    p.para(90,330,'Each round, circle the one you would stop first. Then say why, out loud. The table votes on your reason. A good reason scores, even if everybody else picked something sensible. Six rounds. Best reasons pick the film.','BarlowCondensed-Medium',44,1480,INK,1.3)
    y=640
    for i,r in enumerate(R):
        p.text(90,y,f'ROUND {i+1}','Michroma',30,c1,'ls',300)
        for j,t in enumerate(r):p.text(140,y+62+j*54,'abc'[j]+'.  '+t,'BarlowCondensed-Medium',42,INK,'ls',1100)
        p.text(1390,y+40,'TABLE','Michroma',20,INK,'ms');p.box(1340,y+56,1440,y+136,INK,3);y+=230
    p.lines([(90,2030,1570,2030)],INK,4)
    p.text(90,2100,'WORMS FOR THE FOOD, OUT OF FIVE','Michroma',34,c1,'ls',1000)
    for i in(0,1):
        for q in range(5):
            x=880+q*130;y=DISH['y'][i]-18;P=[(x-42+t*6,y+10*np.sin(t*1.1)) for t in range(15)]
            p.draw(lambda d,P=P:[d.line(P,fill=255,width=14,joint='curve'),d.ellipse((P[-1][0]-9,P[-1][1]-9,P[-1][0]+9,P[-1][1]+9),fill=255)],p.on((170,120,90),TONER))
IST=['bench','chair','pawn','pair','saucer','orion'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.0,1.0,1.05,1.05,1.1,1.0]
INT=['wear the suit','take the egg chair','no cash refunds','sit up straight','parking near the saucer','the cat keeps its chair']
def invite(k):
    p=Page(IW,IH,(16,16,18),370+k,tex='Paper001',amt=.25);p.CREDIT=SHORT
    p.photo(S(IST[k]),ICR[k],880,560,540,470,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=10)
    p.block(140,880,940,1800,(248,248,246),8)
    p.text(540,1000,'This card will not be explained.','BarlowCondensed-Medium',40,INK,'ms',740)
    p.text(540,1080,'DINNER AND A FILM. BLACK SUIT IF YOU HAVE ONE.','Michroma',22,INK,'ms',740)
    p.lines([(220,1260,860,1260)],INK,3)
    p.text(540,1340,'REPORTING AS '+CAST[k]['n'].upper(),'Michroma',30,RED,'ms',740)
    for y,s in((1470,'HOST'),(1590,'WHEN')):p.text(220,y,s,'Michroma',22,INK,'ls',200);p.lines([(320,y+16,880,y+16)],INK,3)
    p.hand(540,1720,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m');return p
TABLE=(30,30,34);ORDER='hot dog|pastrami|cornbread|snowball|bean|worm'
META={'host':'Zed','door':('Door sign: arrivals','Arrivals. All visitors from off the planet, please declare yourselves. Men in Black tonight.'),'show':('The tabloid front page','The Hot Sheet: a farmer replaced by something else, a saucer in Queens and a cat with a galaxy on its collar'),'place':('Sunglasses place cards with a secret job','Six pairs of black sunglasses with a photo in one lens and a secret job on the back'),'game':('Explain yourself','Pick who to stop first in six rounds and argue your reason, then worms for the food'),'whole':'The Men in Black kit laid out flat: the arrivals door sign, the tabloid front page, sunglasses place cards, an explain yourself card and a plain white card invite','inside':['An arrivals sign for the door','The Hot Sheet front page','A pair of sunglasses and a secret job for each guest','An explain yourself card for every two guests','A plain white card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
