"""Back to the Future (1985). One storm, one clock, one chance to get dinner on the table.
Showpiece: the Hill Valley front page, with the Doc's workings on it. Door: save us a seat. Place: a time circuit each. Game: put the night in order. Invite: where to set the dial."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Back to the Future (1985)';KEY='back-to-the-future-1985';PRE='bttf'
STILLS={
 'court':(94, 0, 0, 0.6, 1),
 'speed':(91,),
 'fire':(66, 0, 0.22, 0.7, 1),
 'flash':(67,),
 'street':(86,),
 'car':(13, 0, 0, 0.5, 1),
 'guitar':(139, 0, 0.44, 0.5, 1),
 'malt':(46, 0, 0.61, 0.35, 1),
 'dance':(124, 0, 0.44, 0.5, 1),
 'remote':(49, 0, 0.53, 0.42, 1),
 'table':(115, 0.35, 0.61, 0.7, 1)
}
CREDIT='Back to the Future (1985), Universal Pictures. Still via TMDB.';SHORT='Back to the Future (1985). Still via TMDB.'
INK=(28,28,34);BLUE=(30,58,112);FIRE=(214,84,28);STEEL=(196,200,204);DARK=(34,36,42);RDL=(255,92,70);GRL=(120,240,140);AML=(255,196,70)
S=lambda i:f'bttf-{i}'
CAST=[dict(n='Marty',st='guitar',crop=(.0,.0,1,1),g=1.,job='You are from thirty years ahead. Mention one thing nobody here should know about yet. Then look worried.'),
 dict(n='Doc',st='remote',crop=(.25,.0,1,1),g=1.05,job='Everything is urgent. Get two people to check the time, then tell them it is worse than you thought.'),
 dict(n='George',st='malt',crop=(.42,.0,1,1),g=1.,job='You have written a line down to say to someone. Read it out from your phone. Get one word wrong.'),
 dict(n='Lorraine',st='dance',crop=(.0,.05,.62,1),g=1.25,job='You think someone at this table is a dream. Make sure they get the best serve. Tell nobody why.'),
 dict(n='The DeLorean',st='car',crop=(.0,.25,1,.95),g=1.,job='You only start when you feel like it. The first time you are asked for something, stall. Then go very fast.'),
 dict(n='The Clock',st='court',crop=(.25,.02,.85,.6),g=1.1,job='You stopped at four minutes past ten. Whenever anyone asks the time tonight, that is the time.')]
stock=lambda k:STEEL
NAME=dict(x=70,y=330,w=600,s=112)
GSTOCK=[(244,240,226),(222,232,240)]
DISH=dict(x=110,y=(1986,2106),w=720,s=46)
FIELDS=dict(guest=dict(x=150,y=948,w=760,s=140,f='felt',rot=.5,col=[26,25,30]),day=dict(x=150,y=1232,w=440,s=100),time=dict(x=690,y=1232,w=230,s=100),host=dict(x=150,y=1510,w=760,s=108))
def door(low):
    p=Page(2480,3508,(186,208,226),31,low);p.CREDIT=CREDIT
    p.text(1240,430,'SAVE US','PlayfairSC-Black',430,INK,'ms',2200);p.text(1240,800,'A SEAT','PlayfairSC-Black',430,INK,'ms',2200)
    p.lines([(150,880,2330,880),(150,900,2330,900)],INK,8)
    p.bleed(S('court'),(.0,.05,1,.67),150,950,2180,1250,.95,.0);p.box(150,950,2330,2200,INK,10)
    p.lines([(150,2260,2330,2260)],INK,8)
    p.text(1240,2470,'LIGHTNING STRIKES AT 10:04','PlayfairSC-Black',190,INK,'ms',2180);p.text(1240,2620,'Dinner is a good deal earlier than that.','DMSerifDisplay',112,INK,'ms',2100)
    for i,t in enumerate(('Give generously. We take chips, dips and dessert.','Park anywhere you can get a decent run up.','If you meet yourself at the door, do not let them in.')):p.text(330,2810+i*118,t,'DMSerifDisplay',84,INK,'ls',1900);p.block(200,2752+i*118,260,2812+i*118,INK,30)
    p.lines([(150,3130,2330,3130),(150,3150,2330,3150)],INK,8);p.text(1240,3290,'BACK TO THE FUTURE TONIGHT, WITH DINNER','PlayfairSC-Black',104,INK,'ms',2180)
    p.hand(2280,3440,'keep this. you will want it in thirty years',size=108,rot=1,seed=4,a='r',w=1500);return p.out('door-black' if low else 'door')
COL1='Hill Valley lost its clock on Saturday night, when a bolt of lightning hit the courthouse at 10:04. The hands have not moved since. The mayor says it will be looked at. Nobody we spoke to believes him.'
COL2='Two lines of fire were found down the middle of the main street, both perfectly straight. A man in a long coat was seen jumping up and down beside them. He told this paper he was conducting a weather experiment.'
COL3='Across town the school dance went ahead. A guitarist nobody had met filled in for the last two numbers. The first went down well. Most of the room is still thinking about the second.'
def col(p,x,y,t,w=660,sz=47):return p.para(x,y,t,'DMSerifDisplay',sz,w,INK,1.27)
def show(low):
    p=Page(2480,3508,(238,232,212),33,low,folds=(1754,),amt=.8);p.CREDIT=CREDIT
    p.text(1240,300,'Hill Valley Telegraph','UnifrakturCook',250,INK,'ms',2200);p.lines([(140,360,2340,360),(140,450,2340,450)],INK,6)
    p.text(150,407,'SUNDAY, NOVEMBER 13, 1955','PlayfairSC-Black',44,INK,'lm');p.text(1240,407,'LATE EDITION','PlayfairSC-Black',44,INK,'mm');p.text(2330,407,'FIVE CENTS','PlayfairSC-Black',44,INK,'rm')
    p.text(1240,690,'CLOCK TOWER HIT','PlayfairSC-Black',300,INK,'ms',2200);p.text(1240,880,'Town now right twice a day','DMSerifDisplay',150,INK,'ms',2100)
    p.bleed(S('court'),(.0,.05,1,.8),140,960,1440,1000,.95,.0);p.text(140,2016,'The clock in better days. It is fine up there now, if you like four minutes past ten.','DMSerifDisplay',42,INK,'ls',1440)
    y=col(p,1660,960,COL1,680);p.lines([(1660,y+24,2340,y+24)],INK,4);p.text(1660,y+110,'Fire on Main','PlayfairSC-Black',76,INK,'ls',680);y=col(p,1660,y+140,COL2,680)
    p.lines([(140,2070,2340,2070)],INK,6);p.bleed(S('street'),(.0,.05,.8,1),140,2110,1060,740,1.7,.0);p.text(140,2900,'Main Street, a minute after. The Town was showing a western.','DMSerifDisplay',42,INK,'ls',1060)
    p.text(1260,2200,'Stranger plays loud','PlayfairSC-Black',92,INK,'ls',1080);col(p,1260,2230,COL3,1080)
    p.box(1260,2590,2340,2900,INK,6);p.text(1800,2690,"TONIGHT AT YOUR PLACE",'PlayfairSC-Black',70,INK,'ms',1000);p.text(1800,2780,'Dinner, a film and no manure.','DMSerifDisplay',64,INK,'ms',1000);p.text(1800,2855,'Bring a skateboard if you have one.','DMSerifDisplay',50,INK,'ms',1000)
    p.lines([(140,2950,2340,2950)],INK,6)
    for i,(a,t) in enumerate((('WEATHER','Clear. Everyone thought it would be.'),('LOST','One wooden pine. There used to be two.'),('FOR SALE','Chocolate milk, stirred, no takers.'))):x=140+i*740;p.text(x,3040,a,'PlayfairSC-Black',56,INK,'ls');p.para(x,3056,t,'DMSerifDisplay',48,680,INK)
    p.strike([(150+840+300*np.cos(a),1240+190*np.sin(a)) for a in np.linspace(-2.2,4.6,40)],(190,30,34),14)
    p.hand(200,1080,'10:04 exactly!',size=170,col=(190,30,34),rot=4,seed=2,w=640)
    p.hand(180,3290,'1.21 gigawatts / one wire / one car doing 88',size=150,col=(190,30,34),rot=1,seed=5,w=2000);p.hand(180,3430,'nothing can go wrong. E.B.',size=130,col=(190,30,34),rot=1,seed=6,w=1500)
    return p.out('show-black' if low else 'show')
def row(p,x,y,w,h,label,text,c,size):
    p.block(x,y,x+w,y+h,DARK,10,low=5);p.text(x+w/2,y+h*.60 if label else y+h*.5,text,'Orbitron',size,p.on(c),'mm',w-40,900,4)
    if label:p.block(x+w/2-150,y+8,x+w/2+150,y+38,(150,34,34),4,low=0);p.text(x+w/2,y+23,label,'Oswald',24,p.on(WHITE),'mm',wt=600,sp=3)
def front(p,k,c):
    p.bleed(S(c['st']),c['crop'],740,0,CW-740,F,c['g']);p.lines([(740,0,740,F)],INK,8)
    row(p,40,26,660,150,'DESTINATION TIME','NOV 12 1955 10:04',RDL,56)
    p.block(40,200,700,370,(246,244,236),10,low=5);p.text(60,226,'PRESENT PASSENGER','Oswald',26,(150,34,34),'lm',wt=600,sp=3)
    row(p,40,394,660,126,'LAST SEEN AS',c['n'].upper(),AML,56)
def back(p,k,c):
    row(p,40,24,CW-80,120,'',"TONIGHT YOU'RE "+c['n'].upper(),(RDL,GRL,AML)[k%3],56);job(p,c,60,180,1060);p.text(60,510,'Tell no one. You know what it does to the photo.','Oswald',34,(150,34,34),'ls',wt=500)
MO=['A guitar solo goes on too long','The dog goes first','A punch lands','Something hits a clock','A pine tree has a bad night','Dinner in front of the new television','The biggest amplifier in town','A car full of manure','Marty asks for a drink with no sugar','A visitor from space turns up the volume']
ANS=[9,2,8,10,3,5,1,7,4,6]
def card(p,n):
    p.lines([(96,96,1564,96),(96,112,1564,112)],INK,6);p.text(GW/2,300,'What happened when?','PlayfairSC-Black',190,INK,'ms',1468);p.lines([(96,350,1564,350)],INK,6)
    p.text(96,412,'HILL VALLEY, 1955 (MOSTLY)','PlayfairSC-Black',46,INK,'ls');p.text(900,412,'TRAVELLER','PlayfairSC-Black',46,INK,'ls');p.lines([(1230,416,1564,416)],INK,4)
    p.para(96,440,'Somebody has knocked the night out of order. Before you press play, number these from 1 to 10. A point for each one in its right place.','CourierPrime-Regular',42,1468)
    y=640;h=108
    for i,t in enumerate(MO):
        yy=y+i*h;p.block(96,yy,226,yy+88,DARK,8,low=5);p.text(161,yy+44,'','Orbitron',50,WHITE,'mm');p.block(108,yy+10,214,yy+78,(250,248,240),4,low=0);p.text(262,yy+46,t,'DMSerifDisplay',62,INK,'lm',1290)
    p.lines([(96,1744,1564,1744)],INK,6);p.text(96,1818,'10 out of 10 picks the next film.','PlayfairSC-Black',52,FIRE if n==0 else BLUE,'ls',790);p.text(1564,1818,'0 out of 10 does the dishes.','PlayfairSC-Black',52,INK,'rs',620)
    p.text(96,1908,'HOW FAST DID DINNER GO?','PlayfairSC-Black',46,INK,'ls')
    for i in(0,1):
        yy=DISH['y'][i]-16;p.lines([(880,yy,1520,yy)],INK,4)
        for q,v in enumerate((25,40,55,70,88)):x=880+q*160;p.cut_dot(x,yy,50,(FIRE if q==4 else (250,248,240)),INK);p.text(x,yy+2,str(v),'Orbitron',40,p.on(WHITE) if q==4 else INK,'mm',wt=700)
    p.text(1564,2230,'Upside down on purpose. Turn it over after the lightning.','CourierPrime-Regular',36,INK,'rs')
    p.text(1564,2262,'  '.join(f'{t}' for t in ('Top to bottom:',*map(str,ANS))),'CourierPrime-Bold',44,INK,'ls',rot=180)
IST=['flash','speed','table','fire','car','court'];IG=[1.1,1.4,1.1,1.3,1.,1.1];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,.62),(.0,.0,1,1),(.0,.25,1,.9),(.0,.05,1,.62)]
INT=['no sugar in yours','bring the trout. or any fish','bring a pen','bring a coat, it gets cold in the car','fill up on the way','you know what time']
def invite(k):
    p=Page(IW,IH,STEEL,80+k,tex='Paper006');p.CREDIT=SHORT;p.bleed(S(IST[k]),ICR[k],0,0,IW,640,IG[k]);p.lines([(0,644,IW,644)],INK,10)
    p.text(540,744,'SET THE DIAL','Orbitron',84,INK,'ms',940,900,6)
    for y0,y1,t,c in((790,1010,'PASSENGER',(150,34,34)),(1060,1290,'DESTINATION TIME',(30,110,60)),(1340,1570,'DRIVER',(176,116,20))):p.block(60,y0,1020,y1,DARK,16);p.block(110,y0+54,970,y1-24,(246,244,236),8);p.block(390,y0+10,690,y0+46,c,5);p.text(540,y0+29,t,'Oswald',28,WHITE,'mm',wt=600,sp=3)
    p.lines([(650,1118,650,1262)],(170,170,170),4);p.text(540,1650,'DINNER, THEN BACK IN TIME FOR THE FILM','Oswald',46,INK,'ms',960,600,2);p.text(540,1762,"YOU'RE "+CAST[k]['n'].upper(),'Orbitron',72,(150,34,34),'ms',940,900,3);p.hand(540,1864,INT[k],size=88,rot=.6,seed=k,w=900,a='m');return p
TABLE=(58,66,84);ORDER='cheeseburger|breakfast|fries|pretzel'
META={'host':'the Doc','door':('Door sign: save us a seat','Save us a seat. Lightning strikes at 10:04, dinner is earlier. Back to the Future tonight.'),'show':('The Hill Valley front page','A newspaper front page about the clock tower, with two photos and notes in red pen'),'place':('Time circuit place cards with a secret job','Six time circuit cards to cut and fold, a photo on the front and a secret job on the back'),'game':('Put the night in order','A card with ten moments to number in order before the film, and a speed to give each dish'),'whole':'The Back to the Future kit laid out flat: the save us a seat door sign, the Hill Valley front page, time circuit cards, an ordering game and a phone invite','inside':['A save us a seat sign for the door','The front page from the morning after the lightning','A time circuit and a secret job for each guest','Ten moments each to put back in order','A phone invite with the dial already set']}
if __name__=='__main__':run(sys.modules[__name__])
