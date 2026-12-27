"""Star Wars (1977). Two suns, one moisture farm, and a pair of droids bought off the back of a sandcrawler.
Showpiece: the used droid receipt. Door: no droids. Place: passage to Alderaan tickets. Game: drop a coin on the exhaust port. Invite: a hologram message."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Star Wars (1977)';KEY='star-wars-1977';PRE='starwars'
STILLS={
 'luke':(72,),
 'leia':(60,),
 'crew':(121,),
 'chewie':(62,),
 'ben':(98,),
 'vader':(80,),
 'droids':(52,),
 'r2':(99,),
 'hall':(24,),
 'tarkin':(88,),
 'suns':(48,),
 'station':(77,),
 'pilot':(115,)
}
CREDIT='Star Wars (1977), Lucasfilm and 20th Century Fox. Still via TMDB.';SHORT='Star Wars (1977). Still via TMDB.'
INK=(28,28,34);OR=(222,112,28);RD=(186,38,34);BL=(42,92,170);SAND=(230,212,172);PAPER=(248,246,238);HOLO=(140,200,255)
S=lambda i:f'starwars-{i}'
CAST=[dict(n='Luke Skywalker',st='luke',crop=(0.1,0.0,0.68,1),g=1.0,job='You were going to pick up power converters today. Mention it. Stare at the oven light like it is two suns setting.'),
 dict(n='Princess Leia',st='leia',crop=(0.42,0.0,1.0,1),g=1.15,job='Somebody has to take charge here, so it is you. Tell the tallest guest they are a little short for a stormtrooper.'),
 dict(n='Han Solo',st='crew',crop=(0.29,0.0,0.57,0.5),g=1.1,job='Ask to be paid up front. Bring up the Kessel Run at least twice. Say you have a bad feeling about this, then eat it anyway.'),
 dict(n='Chewbacca',st='chewie',crop=(0.3,0.0,0.75,0.8),g=1.25,job='No words tonight, only roars. Carry something heavy for someone. Win one game. Everyone has been told to let you.'),
 dict(n='Obi-Wan Kenobi',st='ben',crop=(0.5,0.0,0.98,1),g=1.05,job='Wave your hand and tell one guest this is not the dessert they are looking for. Call the youngest person here young one.'),
 dict(n='Darth Vader',st='vader',crop=(0.18,0.0,0.82,1),g=1.3,job='Breathe loudly between bites. Find someone\'s lack of faith in the food disturbing. Point, do not reach.')]
stock=lambda k:PAPER
NAME=dict(x=300,y=420,w=520,s=112)
GSTOCK=[(240,236,224),(236,234,226)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1240,w=820,s=116,f='felt',rot=0,col=[170,215,255],a='m'),host=dict(x=330,y=1600,w=670,s=90,col=[170,215,255]),day=dict(x=330,y=1720,w=400,s=90,col=[170,215,255]),time=dict(x=790,y=1720,w=220,s=90,col=[170,215,255]))
def door(low):
    p=Page(2480,3508,(238,226,196),191,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    p.bleed(S('droids'),(.0,.0,1,1),0,0,2480,1500,1.05)
    p.text(1240,1880,'NO DROIDS','BarlowCondensed-Bold',380,RD,'ms',2300)
    p.text(1240,2040,'THEY WAIT OUTSIDE. THEY KNOW WHY.','BarlowCondensed-Medium',96,INK,'ms',2200,sp=6)
    for i,t in enumerate(('Blasters stay at the door.','Settle what you owe before you sit down.','Nobody asks the man with the Wookiee any questions.')):p.text(1240,2260+i*130,t,'ShareTechMono',70,INK,'ms',2240)
    p.lines([(300,2700,2180,2700)],INK,5)
    p.text(1240,2830,'STAR WARS TONIGHT, WITH DINNER','BarlowCondensed-Bold',130,INK,'ms',2240,sp=4)
    p.hand(1240,3140,'the gold one can come in, he is very polite',size=130,col=BIRO,rot=-2,seed=4,a='m',w=2100);p.hand(1240,3330,'the short one can wait',size=120,col=RD,rot=2,seed=7,a='m',w=1500);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,SAND,193,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    X0,X1=330,1560
    if not p.low:p.block(X0,90,X1,3420,(250,250,246))
    p.box(X0,90,X1,3420,INK,3)
    t=lambda y,s,z=50,c=INK,a='ls',x=None,w=None,f='VT323':p.text(X0+60 if x is None else x,y,s,f,z,c,a,w if w else X1-X0-120)
    M=(X0+X1)//2
    p.text(M,250,'SANDCRAWLER TRADING','BarlowCondensed-Bold',112,INK,'ms',1120,sp=4);p.text(M,320,'USED DROIDS, PARTS AND SCRAP','VT323',60,INK,'ms',1120)
    p.text(M,380,'NOW PARKED OUTSIDE THE LARS HOMESTEAD','VT323',52,INK,'ms',1120)
    p.lines([(X0+50,420,X1-50,420)],INK,3)
    t(470,'SOLD TO:  O. LARS, MOISTURE FARMER',56);t(530,'PAID BY:  HAGGLING, AT LENGTH',56)
    p.lines([(X0+50,580,X1-50,580)],INK,3)
    t(640,'QTY  ITEM',56,f='VT323');t(640,'PRICE',56,a='rs',x=X1-60)
    I=[('1','PROTOCOL DROID, GOLD. C-3PO.','Fluent in over six million forms of communication. Will use all of them.','HAGGLED'),
       ('1','ASTROMECH, RED AND WHITE. R5-D4.','Bad motivator. Went up in smoke at the door.','RETURNED'),
       ('1','ASTROMECH, BLUE AND WHITE. R2-D2.','Swapped in for the red one. Will not stop beeping.','SWAP'),
       ('1','RESTRAINING BOLT.','Fitted to R2-D2. Do not remove.','INCL.')]
    y=720
    for q,a,b,c in I:
        t(y,q+'    '+a,58,w=870);t(y,c,58,a='rs',x=X1-60);p.para(X0+175,y+30,b,'VT323',48,900,INK,1.1);y+=230
    p.hand(X0+175,y-40,'Luke took it off',size=96,col=RD,rot=-4,seed=8)
    p.lines([(X0+50,y,X1-50,y)],INK,3)
    t(y+70,'MEMORY FLUSH:',56);t(y+70,'BOOKED, ANCHORHEAD',56,a='rs',x=X1-60)
    t(y+140,'FOUND INSIDE UNIT R2-D2:',56);p.para(X0+60,y+170,'One recorded message for an Obi-Wan Kenobi. Plays on a loop. Not ours. Not our problem.','VT323',52,1100,INK,1.1)
    p.lines([(X0+50,y+330,X1-50,y+330)],INK,3)
    t(y+400,'TOTAL',72);t(y+400,'HAGGLED',72,a='rs',x=X1-60)
    p.para(X0+60,y+460,'No refunds. No returns. Except that one red droid. Both droids to be cleaned up before dinner.','VT323',52,1100,INK,1.1)
    p.stamp('UTINNI!',M,y+760,-5,140,RD)
    p.hand(X0+120,y+960,'power converters can wait',size=104,col=BIRO,rot=-2,seed=11,w=1100)
    p.hand(X0+260,y+1090,'Tosche Station? Tomorrow.',size=96,col=BIRO,rot=1,seed=12,w=1000)
    for i in range(0,X1-X0,40):p.draw(lambda d,i=i:d.polygon([(X0+i,3420),(X0+i+20,3446),(X0+i+40,3420)],fill=255),SAND if not p.low else (255,255,255),1)
    p.photo(S('droids'),(.25,.0,.95,1),780,560,1950,700,4,1.05,border=26,tapes=((0,-1,80),))
    p.photo(S('r2'),(.15,.0,.75,1),700,560,2010,1520,-3,1.15,border=26,tapes=((0,-1,80),))
    p.hand(1990,2000,'the blue one',size=110,col=BIRO,rot=-3,seed=14,a='m')
    p.photo(S('hall'),(.15,.0,.75,1),640,520,2040,2560,3,1.1,border=26,tapes=((0,-1,80),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.lines([(250,0,250,F)],INK,3)
    for y in range(20,F,40):p.draw(lambda d,y=y:d.ellipse((240,y,260,y+20),fill=255),(220,214,200) if not p.low else (255,255,255),1)
    p.text(125,140,'NO.','BarlowCondensed-Bold',40,INK,'ms');p.text(125,240,'%04d'%(1138+k*7),'VT323',72,RD,'ms')
    p.text(125,350,'ADMIT','BarlowCondensed-Bold',44,INK,'ms');p.text(125,400,'ONE','BarlowCondensed-Bold',44,INK,'ms')
    p.text(300,100,'PASSAGE TO ALDERAAN','BarlowCondensed-Bold',70,OR,'ls',560,sp=2)
    p.text(300,150,'NO QUESTIONS ASKED. NO IMPERIAL ENTANGLEMENTS.','VT323',34,INK,'ls',560)
    p.text(300,230,'PASSENGER','BarlowCondensed-Medium',32,INK,'ls',wt=None,sp=3)
    p.lines([(300,440,840,440)],INK,3)
    p.text(300,500,'FARE 17,000. 2,000 NOW, 15 ON ARRIVAL.','VT323',34,INK,'ls',560)
    p.photo(S(c['st']),c['crop'],290,330,1010,272,(2.5,-2,1.5,-2.5,2,-1.5)[k],c['g'],border=16)
def back(p,k,c):
    p.text(56,110,'ON BOARD TONIGHT AS','BarlowCondensed-Medium',44,INK,'ls',wt=None,sp=3);p.text(CW-56,114,c['n'].upper(),'BarlowCondensed-Bold',66,OR,'rs',700,sp=2);p.lines([(56,148,CW-56,148)],INK,4)
    job(p,c,56,200,1070,50,'ShareTechMono');p.text(56,505,'Fastest dinner in the galaxy. Less than twelve courses.','VT323',38,BL,'ls')
def card(p,n):
    c1=(OR,BL)[n];W=INK
    p.text(90,200,'Trust your feelings','BarlowCondensed-Bold',150,c1,'ls',1480,sp=2);p.text(90,270,'FOR TWO OR MORE. PLAY IT OVER DINNER, BEFORE THE FILM','BarlowCondensed-Medium',38,W,'ls',1480,None,3)
    p.para(90,330,'Turn off your targeting computer. Hold a coin at eye height over the trench, close your eyes and let it go. Three drops each. Score the ring the coin stops in. If it rolls off the card, the Death Star wins that one.','ShareTechMono',36,1480,W)
    cx,cy=830,1080
    R=[(660,500),(500,380),(340,260),(180,140),(46,46)]
    p.lines([(cx-660,cy-500,cx-46,cy-46),(cx+660,cy-500,cx+46,cy-46),(cx-660,cy+500,cx-46,cy+46),(cx+660,cy+500,cx+46,cy+46)],(150,150,160),3)
    for i,(a,b) in enumerate(R):p.box(cx-a,cy-b,cx+a,cy+b,c1 if i==4 else W,6 if i<4 else 8)
    if not p.low:p.block(cx-46,cy-46,cx+46,cy+46,c1)
    for (a,b),v in zip(R[:4],('1','3','5','10')):p.text(cx,cy-b+50,v,'BarlowCondensed-Bold',48,c1,'ms')
    p.text(cx,cy+90,'EXHAUST PORT','VT323',36,W,'ms')
    p.text(90,1660,'Outside the trench scores nothing. On the port scores 25.','ShareTechMono',36,W,'ls',1480)
    for r,(a,b) in enumerate(((1760,'RED LEADER'),(1860,'RED FIVE'))):
        p.text(90,a,b,'BarlowCondensed-Bold',44,c1,'ls');[p.lines([(420+q*260,a+8,620+q*260,a+8)],W,3) for q in range(4)]
    p.text(420,1720,'DROP 1           DROP 2           DROP 3           TOTAL','VT323',30,W,'ls')
    p.lines([(90,2010,1570,2010)],W,5)
    for i in(0,1):
        for q in range(5):
            x=800+q*124;y=DISH['y'][i]-14
            p.draw(lambda d,x=x,y=y:[d.rectangle((x-36,y-6,x-6,y+8),fill=255),d.line((x-6,y,x+48,y),fill=255,width=7)],c1 if not p.low else W)
            p.draw(lambda d,x=x,y=y:d.rectangle((x-36,y-6,x-6,y+8),outline=255,width=2),W)
    p.text(90,2320,'HOW MANY LIGHTSABERS IS THE FOOD WORTH?','BarlowCondensed-Bold',48,W,'ls',1480,sp=2)
IST=['luke','leia','crew','chewie','ben','vader'];ICR=[(.0,.0,1,1),(.15,.0,1,1),(.08,.0,.72,.8),(.05,.0,.95,1),(.15,.0,1,1),(.0,.0,1,1)];IG=[1.0,1.15,1.1,1.25,1.05,1.3]
INT=['dress for a desert','hair in two buns is fine','bring your own co-pilot','wear something warm','robes optional','black is always correct']
def invite(k):
    p=Page(IW,IH,(10,14,26),250+k);p.CREDIT=SHORT
    for y in range(0,IH,8):p.lines([(0,y,IW,y)],(18,26,46),2)
    p.text(540,190,'INCOMING RECORDING','BarlowCondensed-Bold',84,HOLO,'ms',900,sp=6);p.text(540,250,'PLAYS ON A LOOP. PLEASE WATCH TO THE END.','VT323',40,HOLO,'ms',900)
    p.photo(S(IST[k]),ICR[k],820,560,540,600,0,IG[k],border=12)
    p.text(540,1000,'This is a recording. You are needed at dinner.','VT323',44,HOLO,'ms',900);p.text(540,1050,'Bring nothing. The droids are doing the dishes.','VT323',44,HOLO,'ms',900)
    p.text(540,1140,'MESSAGE FOR','BarlowCondensed-Medium',40,HOLO,'ms',860,None,4)
    p.lines([(150,1290,930,1290)],HOLO,3)
    p.text(540,1380,'ARRIVING AS','BarlowCondensed-Medium',36,HOLO,'ms',860,None,4);p.text(540,1470,CAST[k]['n'].upper(),'BarlowCondensed-Bold',86,OR,'ms',860,sp=3)
    for y,s in((1600,'FROM'),(1720,'WHEN')):p.text(150,y,s,'BarlowCondensed-Medium',44,HOLO,'ls',wt=None,sp=3);p.lines([(320,y+20,930,y+20)],HOLO,3)
    p.text(540,1830,INT[k],'VT323',48,HOLO,'ms',820);return p
TABLE=(30,30,40);ORDER='ronto|lamb|meatball|snack|pudding|milk'
META={'host':'the moisture farmer','door':('Door sign: no droids','No droids, they wait outside. Blasters stay at the door. Star Wars tonight.'),'show':('The used droid receipt','A receipt from the sandcrawler for C-3PO, the returned red droid and R2-D2, with a message found inside'),'place':('Passage to Alderaan place cards with a secret job','Six passage tickets to Alderaan, no questions asked, with a photo on the front and a secret job on the back'),'game':('Trust your feelings','Drop a coin on the trench with your eyes shut and try for the exhaust port, then lightsabers for the food'),'whole':'The Star Wars kit laid out flat: the no droids door sign, the used droid receipt, passage tickets, a trench game and a hologram invite','inside':['A no droids sign for the door','The used droid receipt from the sandcrawler','A passage ticket and a secret job for each guest','A trench run card for every two guests','A hologram invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
