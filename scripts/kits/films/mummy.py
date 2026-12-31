"""The Mummy (1999). An adventurer, a librarian and her brother dig up a lost city in the desert and accidentally wake a cursed high priest.
Showpiece: the Cairo bazaar menu. Door: the dig site sign. Place: expedition papers with a job on the back. Game: hide the scarab, a three cup shuffle. Invite: a riverboat passage ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Mummy (1999)";KEY='the-mummy-1999';PRE='mu'
STILLS={
 'rick':(14,),
 'evelyn':(6,),
 'jonathan':(7,),
 'ardeth':(34,),
 'mummy':(8,),
 'team':(21,),
 'pyramid':(45,),
 'caravan':(47,)
}
CREDIT="The Mummy (1999), Universal Pictures. Still via TMDB.";SHORT='The Mummy (1999). Still via TMDB.'
INK=(36,26,16);SAND=(214,162,72);LAPIS=(34,62,120);TERRA=(180,82,40);CREAM=(248,240,222);DARK=(40,26,14)
S=lambda i:f'mu-{i}'
CAST=[dict(n='Rick',st='rick',crop=(0.12,0.0,0.44,0.62),g=1.05,job='You are brave and a bit reckless. Volunteer to try any dish first.'),
 dict(n='Evelyn',st='evelyn',crop=(0.3,0.0,0.85,1.0),g=1.05,job='You know everything about history. Share one fact about the food on the table.'),
 dict(n='Jonathan',st='jonathan',crop=(0.5,0.0,0.98,1.0),g=1.05,job='You are always after treasure. Try to win the last bit of dessert.'),
 dict(n='Ardeth',st='ardeth',crop=(0.15,0.0,0.75,1.0),g=1.05,job='You guard the secrets. Make sure nobody peeks at the film before it starts.'),
 dict(n='The Mummy',st='mummy',crop=(0.0,0.0,0.45,1.0),g=1.05,job='You have been asleep for three thousand years. Act very surprised by everything modern.'),
 dict(n='The Expedition',st='team',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You keep the group moving. Round everyone up when the film is about to start.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,232,206)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[36,26,16]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def pyr(p,x,y,s=1.):
    """a little pyramid, for scores"""
    p.draw(lambda d:d.polygon([(x-24*s,y+18*s),(x,y-22*s),(x+24*s,y+18*s)],outline=255,width=3),INK,1.)
    p.lines([(x,y-22*s,x+6*s,y+18*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (238,222,190),6901,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(SAND,TONER),10,10)
    p.text(1240,440,'DIG SITE','Oswald',260,p.on(SAND,TONER),'ms',2000,wt=600)
    p.text(1240,690,'EXPEDITION MEMBERS ONLY','Oswald',96,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,890,'DO NOT READ ANYTHING OUT LOUD','Oswald',80,p.on((230,130,90),TONER),'ms',2000,wt=600)
    p.photo(S('pyramid'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(LAPIS,TONER),6,6)
    p.text(1240,2600,'DESERT DINNER','Oswald',120,p.on(LAPIS,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Cursed priest. Blessed dinner.','Shake the sand out first.','The Mummy tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (248,240,222),6903,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,LAPIS,0)
    p.text(1240,300,'THE BAZAAR','Oswald',220,p.on(SAND,TONER),'ms',2200,wt=600)
    p.text(1240,560,'GOOD FOOD FOR A LONG DIG','Oswald',80,p.on(TERRA,TONER),'ms',2200,wt=600)
    p.photo(S('caravan'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('THE MARKET','Falafel'),('THE MARKET','Stuffed dates'),('THE RIVER','Baba ghanoush'),('THE DIG','Slow cooked lamb and rice'),('THE DIG','Koshari'),('THE TREASURE','Walnut honey pastries'),('THE OASIS','Hibiscus and lime cooler')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(TERRA,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(228,214,186),2)
    p.text(1240,2560,'ALL TREASURE MUST BE SHARED','Oswald',78,p.on(LAPIS,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Beware the last pastry. It may be cursed.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):pyr(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(240,222,186),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'EXPEDITION PAPERS','Oswald',34,p.on(TERRA,TONER),'ls',700,wt=600);p.text(CW-70,110,'NO. '+str(1923+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'DESTINATION: THE TABLE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your expedition job','BarlowCondensed-Bold',50,p.on(SAND,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Ancient secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(TERRA,TONER),'ls',1060)
def card(p,n):
    c1=(LAPIS,TERRA)[n];c2=(TERRA,LAPIS)[n]
    p.text(90,240,'Hide the scarab','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'THREE CUPS. ONE TREASURE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the guardian. Put three cups upside down on the table and hide a coin, your scarab, under one. Shuffle them around as fast as you can while everyone watches. Everyone points to a cup at once. Each person who finds the scarab scores a point. If nobody finds it, the guardian scores two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'TREASURE FOUND','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Explorer '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,150,130),2)
    p.text(90,1450,'BEST GUARDIAN','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PYRAMIDS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,150,130),2)
        for q in range(5):pyr(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points carries the dishes back across the desert.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['rick','evelyn','jonathan','ardeth','mummy','team'];ICR=[(.06,0,.5,.45),(.25,0,.9,1),(.45,0,1,1),(.1,0,.8,1),(0,0,.5,1),(.05,0,.95,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(248,240,222),6940+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,LAPIS,0)
    p.text(540,130,'RIVERBOAT PASSAGE','Oswald',78,SAND,'ms',960,wt=600)
    p.text(80,320,'CABIN '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'UP THE NILE','CourierPrime-Bold',40,TERRA,'rs',500)
    p.text(80,450,'PASSENGER','CourierPrime-Bold',38,INK,'ls',340);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on board: '+CAST[k]['n'],'BarlowCondensed-Medium',42,LAPIS,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Mummy, with dinner. Bring a torch.','BarlowCondensed-Medium',40,TERRA,'ms',940)
    return p
TABLE=(44,30,18);ORDER="falafel|dates|baba ghanoush|lamb and rice|koshari|honey pastries|hibiscus cooler"
META={'host':'the cook on a desert dig in the 1920s','door':('Door sign: dig site','A desert dig site sign with a still of a pyramid at sunset from the film. Do not read anything out loud.'),'show':('The bazaar menu','A desert bazaar menu with the night\'s dishes from the market to the oasis'),'place':('Expedition papers place cards','Six expedition papers with a photo, and an expedition job on the back'),'game':('Hide the scarab','Hide a coin under one of three cups, shuffle, and see who finds it, then pyramids for the food'),'whole':'The Mummy kit laid out flat: a dig site door sign, the bazaar menu, expedition papers place cards, a hide the scarab game card and a riverboat passage invite','inside':['A dig site sign for the door','The bazaar menu','Expedition papers and a job for each guest','A hide the scarab card for the table',"A riverboat passage ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
