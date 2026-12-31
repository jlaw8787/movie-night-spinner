"""The Godfather Part II (1974). Michael tightens his grip on the family business in 1958, while young Vito's rise plays out in New York sixty years earlier.
Showpiece: the menu for a Havana New Year's Eve dinner. Door: the Genco Importing olive oil shop sign. Place: an Ellis Island inspection tag. Game: then or now, twelve moments from Vito's story or Michael's. Invite: a Havana New Year's Eve ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Godfather Part II (1974)";KEY='the-godfather-part-ii-1974';PRE='g2'
STILLS={
 'michael':(46,),
 'vito':(32,),
 'fredo':(153,),
 'roth':(64,),
 'fanucci':(95,),
 'hagen':(115,),
 'cake':(88,),
 'genco':(110,)
}
CREDIT="The Godfather Part II (1974), Paramount Pictures. Still via TMDB.";SHORT='The Godfather Part II (1974). Still via TMDB.'
INK=(30,22,16);SEPIA=(120,84,48);GOLD=(196,156,72);WINE=(120,24,30);CREAM=(246,238,220);OLIVE=(98,104,48);DARK=(34,26,20)
S=lambda i:f'g2-{i}'
CAST=[dict(n='Michael Corleone',st='michael',crop=(0.2,0.0,0.75,1.0),g=1.1,job='You are calm and you see everything. Say very little tonight, and when you do speak, lean in close and keep it short.'),
 dict(n='Young Vito',st='vito',crop=(0.15,0.0,0.85,1.0),g=1.15,job='You are new in town and you look after your neighbours. Quietly do one small favour for each person at the table before dessert.'),
 dict(n='Fredo',st='fredo',crop=(0.08,0.0,0.55,1.0),g=1.05,job='You want to be taken seriously. Offer to do one important job tonight, like carving or pouring, and do it with great care.'),
 dict(n='Hyman Roth',st='roth',crop=(0.0,0.0,0.48,1.0),g=1.05,job='You are a businessman with a sweet tooth. Talk about the dessert as if it were a very big deal, and share it with everyone.'),
 dict(n='Don Fanucci',st='fanucci',crop=(0.35,0.0,0.85,1.0),g=1.2,job='You think you own the street. Ask everyone at the table to pass you a little taste of their plate. Thank them grandly.'),
 dict(n='Tom Hagen',st='hagen',crop=(0.05,0.0,0.6,1.0),g=1.05,job='You are the family lawyer. If anyone argues tonight, step in, hear both sides and settle it fairly in one sentence.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,230,208)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=660,w=820,s=96,f='felt',rot=-1,col=[30,22,16]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def orange(p,x,y,s=1.):
    """an orange with a leaf, for scores"""
    if not p.low:p.draw(lambda d:d.ellipse((x-26*s,y-26*s,x+26*s,y+26*s),fill=255),(236,150,40),1.)
    p.draw(lambda d:d.ellipse((x-26*s,y-26*s,x+26*s,y+26*s),outline=255,width=3),INK)
    p.draw(lambda d:d.polygon([(x+2*s,y-24*s),(x+20*s,y-40*s),(x+12*s,y-22*s)],outline=255,width=3),INK)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (222,210,188),1501,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.block(120,160,2360,1000,WINE,10);p.box(120,160,2360,1000,p.on(INK,TONER),8,10)
    p.text(1240,500,'GENCO IMPORTING','Cinzel',200,p.on(GOLD,TONER),'ms',2100)
    p.text(1240,760,'PURE OLIVE OIL. EST. NEW YORK','Oswald',110,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.text(1240,900,'FAMILY ONLY TONIGHT','Oswald',70,p.on(GOLD,TONER),'ms',2100,wt=600)
    p.photo(S('genco'),(.0,.0,1,1),1700,956,1240,1690,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2380,2240,3260,CREAM,6);p.box(240,2380,2240,3260,p.on(WINE,TONER),6,6)
    p.text(1240,2560,'DINNER WITH THE FAMILY','Cinzel',110,p.on(WINE,TONER),'ms',1900)
    for i,t in enumerate(('Leave the arguments at the door.','Pay your respects to the cook.','The Godfather Part II tonight, with dinner.')):p.text(1240,2760+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,236,218),1503,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    p.box(80,80,2400,3428,p.on(GOLD,TONER),6,10);p.box(110,110,2370,3398,p.on(GOLD,TONER),2,8)
    p.text(1240,330,'HAVANA','Cinzel',200,p.on(WINE,TONER),'ms',2100)
    p.text(1240,520,'NEW YEAR\'S EVE, 1958. A FAMILY DINNER','Oswald',86,INK,'ms',2100,wt=600)
    p.lines([(400,600,2080,600)],p.on(GOLD,TONER),4)
    p.photo(S('cake'),(.05,0,.95,1),1200,760,1240,1080,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('TO START','Genco olive oil arancini','Havana Cuban sandwiches','Lake Tahoe smoked trout pâté'),('MAINS','Vito\'s tenement baked ziti','Havana mojo pork'),('DESSERT','Hyman Roth\'s birthday cake'),('AT MIDNIGHT','Fredo\'s Havana daiquiri')]
    y=1620
    for blk in L:
        p.text(1240,y,blk[0],'Oswald',70,p.on(GOLD,TONER),'ms',1900,wt=600);y+=110
        for t in blk[1:]:p.text(1240,y,t,'IMFell',84,INK,'ms',1900);y+=105
        y+=60
    p.hand(1240,3260,'Everyone stays until the countdown.',font='GochiHand',size=88,col=WINE,seed=6,a='m',w=2000)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(238,226,200),0)
    p.box(26,26,CW-26,F-26,p.on(SEPIA,TONER),4,4)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,115,'INSPECTED. ELLIS ISLAND','SpecialElite',30,p.on(WINE,TONER),'ls',640)
    p.draw(lambda d:d.ellipse((CW-150,60,CW-60,150),outline=255,width=4),p.on(WINE,TONER));p.text(CW-105,125,str(k+1),'Oswald',50,p.on(WINE,TONER),'ms',wt=600)
    p.text(470,410,'NAME AS WRITTEN AT THE DOCK','SpecialElite',24,INK,'ls',640)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,p.on(SEPIA,TONER),'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'A word from the family','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep this between us. It stays in the family.','BarlowCondensed-Medium',34,p.on(WINE,TONER),'ls',1060)
MO=[('A boy is kept in quarantine at Ellis Island','THEN'),('A first communion party by a lake','NOW'),('A man in a white suit runs the street','THEN'),('A hearing in front of a row of senators','NOW'),('A birthday cake with an island drawn on it','NOW'),('A rug is carried home over a shoulder','THEN'),('Bullets come through a bedroom window','NOW'),('A street parade for a saint','THEN'),('A New Year\'s Eve party turns to chaos','NOW'),('A widow asks to keep her flat','THEN'),('An olive oil company opens','THEN'),('A train leaves a station in Sicily','THEN')]
def card(p,n):
    c1=(WINE,OLIVE)[n];c2=(OLIVE,WINE)[n]
    p.text(90,240,'Then or now?','Cinzel',120,c1,'ls',1480)
    p.text(90,360,'BEFORE THE FILM. A PENCIL EACH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The film jumps between young Vito in the early 1900s and Michael in the late 1950s. Before you press play, tick THEN for Vito\'s story or NOW for Michael\'s. Tick it again when it happens. Most right picks the next film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for x,t in zip((1250,1410),('THEN','NOW')):p.text(x,700,t,'Oswald',36,c1,'ms',150,wt=600)
    for i,(t,_) in enumerate(MO):
        y=780+i*72;p.text(90,y,f'{i+1}. {t}','BarlowCondensed-Medium',40,INK,'ls',1080)
        for x in(1250,1410):p.draw(lambda d,x=x,y=y:d.ellipse((x-40,y-38,x+40,y+10),outline=255,width=3),(150,150,150))
    p.text(90,1690,'ORANGES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):orange(p,960+q*120,DISH['y'][i]-6,1.)
    p.box(90,2060,1570,2300,INK,4,12)
    p.text(130,2120,'ANSWERS, NO PEEKING','Oswald',34,c1,'ls',900,wt=600)
    p.text(1530,2280,'TURN UPSIDE DOWN FOR THE ANSWERS','Oswald',28,(120,120,120),'rs',900,wt=600)
    for i,(t,a) in enumerate(MO):p.text(1530-(i//6)*700,2236-(i%6)*30,f'{i+1}. {a}','CourierPrime-Regular',26,INK,'ls',600,rot=180)
IST=['michael','vito','fredo','roth','fanucci','hagen'];ICR=[(.1,0,.85,1),(.1,0,.9,1),(0,0,.65,1),(0,0,.6,1),(.25,0,.9,1),(0,0,.7,1)];IG=[1.1,1.15,1.05,1.05,1.2,1.05]
def invite(k):
    p=Page(IW,IH,(240,232,214),1540+k,tex='Paper001',amt=.45);p.CREDIT=SHORT
    p.box(40,40,IW-40,IH-40,GOLD,5,10)
    p.text(540,190,'HAVANA','Cinzel',110,WINE,'ms',960)
    p.text(540,290,'NEW YEAR\'S EVE. ADMIT ONE','Oswald',48,INK,'ms',960,wt=600)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'DRESS','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Your very best','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'At your table tonight: '+CAST[k]['n'],'BarlowCondensed-Medium',42,SEPIA,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Godfather Part II, with dinner.','BarlowCondensed-Medium',40,WINE,'ms',940)
    return p
TABLE=(96,22,28);ORDER="arancini|sandwich|trout|ziti|pork|cake|daiquiri"
META={'host':'the head of the family','door':('Door sign: Genco Importing','The Genco Importing olive oil shop sign, with the shop front from the film. Family only tonight.'),'show':('The Havana New Year\'s Eve menu','A New Year\'s Eve dinner menu from Havana, 1958, with the night\'s seven dishes and Hyman Roth\'s birthday cake'),'place':('Ellis Island tag place cards','Six Ellis Island inspection tags with the photo and a number, and a word from the family on the back'),'game':('Then or now?','Twelve moments, ticked before the film as young Vito\'s story or Michael\'s, then checked as they happen, with oranges for the food'),'whole':'The Godfather Part II kit laid out flat: a Genco Importing door sign, the Havana New Year\'s Eve menu, Ellis Island tag place cards, a then or now game card and a Havana ticket invite','inside':['A Genco Importing sign for the door','The Havana New Year\'s Eve menu','An Ellis Island tag and a secret job for each guest','A then or now card for the table','A Havana ticket for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
