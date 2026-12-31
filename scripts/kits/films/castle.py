"""The Castle (1997). The Kerrigans of 3 Highview Crescent, Coolaroo, love their house by the airport, and fight all the way to the High Court when it is taken for an airport extension.
Showpiece: a page of trading paper classifieds, circled in biro. Door: a hand painted not for sale sign. Place: a gold trophy with the photo, ready for the pool room. Game: what's it worth, guess the asking price. Invite: a notice to appear at dinner."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Castle (1997)";KEY='the-castle-1997';PRE='ca'
STILLS={
 'darryl':(8,),
 'court':(6,),
 'photo':(0,),
 'dennis':(4,),
 'night':(2,)
}
CREDIT="The Castle (1997), Village Roadshow. Still via TMDB.";SHORT='The Castle (1997). Still via TMDB.'
INK=(28,28,32);BLUE=(40,92,170);SKY=(150,200,236);YEL=(246,214,70);GOLD=(214,170,60);DGOLD=(150,110,30);RED=(200,46,40);NEWS=(238,232,214);CREAM=(248,244,232);GRN=(70,140,70)
S=lambda i:f'ca-{i}'
CAST=[dict(n='Darryl Kerrigan',st='darryl',crop=(0.2,0,0.436,0.42),g=1.05,job='You are proud of everything at this table. Ask the cook what is in each dish, then tell everyone it is the best you have ever had.'),
 dict(n='Dennis Denuto',st='darryl',crop=(0.61,0.15,0.85,0.57),g=1.05,job='You are doing your best and it shows. When anyone asks you a question tonight, think hard, then answer with how it feels instead.'),
 dict(n='Lawrie Hammill',st='court',crop=(0.35,0.24,0.59,0.66),g=1.1,job='You are a gentleman who helps for nothing. Offer to help with something tonight, the dishes or the drinks, and accept no thanks for it.'),
 dict(n='The Family Photo',st='photo',crop=(0.12,0.02,0.94,0.98),g=1.05,job='You are proof that everyone was here. Before the film, gather the whole table for a photo, and make sure the cook is in the middle.'),
 dict(n='The High Court',st='court',crop=(0.22,0,0.78,1),g=1.1,job='You have the final say. If an argument breaks out tonight, hear both sides, then rule in favour of whoever made dessert.'),
 dict(n='The Courtroom',st='dennis',crop=(0.08,0.0,0.92,1.0),g=1.1,job='You keep order. Tap your glass with a spoon whenever two people talk at once, and give the floor to the quieter one.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=260,w=560,s=112)
GSTOCK=[NEWS,(244,240,228)]
DISH=dict(x=110,y=(1900,1990),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=520,w=760,s=110,f='felt',rot=-1,col=[28,28,32],a='m'),host=dict(x=330,y=1500,w=560,s=70),day=dict(x=330,y=1610,w=320,s=70),time=dict(x=790,y=1610,w=200,s=70))
def house(p,x,y,s=1.,col=YEL):
    """a little brick veneer house, for scores"""
    if not p.low:p.draw(lambda d:d.rectangle((x-30*s,y-10*s,x+30*s,y+30*s),fill=255),col,1.)
    p.draw(lambda d:d.rectangle((x-30*s,y-10*s,x+30*s,y+30*s),outline=255,width=3),INK)
    p.draw(lambda d:d.polygon([(x-40*s,y-8*s),(x,y-40*s),(x+40*s,y-8*s)],outline=255,width=3),INK)
def trophy(p,cx,cy,s=1.):
    """a gold cup on a base"""
    z=lambda a,b:(cx+a*s,cy+b*s)
    if not p.low:
        p.draw(lambda d:d.pieslice(z(-150,-260)+z(150,40),0,180,fill=255),GOLD,1.)
        p.draw(lambda d:d.rectangle(z(-150,-210)+z(150,-110),fill=255),GOLD,1.)
        p.draw(lambda d:d.rectangle(z(-26,40)+z(26,120),fill=255),DGOLD,1.)
        p.draw(lambda d:d.rectangle(z(-110,120)+z(110,170),fill=255),(120,80,40),1.)
    for a,b in(((-210,-200),(-150,-60)),((150,-200),(210,-60))):p.draw(lambda d,a=a,b=b:d.arc(z(*a)+z(*b),90 if a[0]<0 else -90,270 if a[0]<0 else 90,fill=255,width=int(14*s)),p.on(DGOLD,TONER))
    p.draw(lambda d:d.line([z(-110,170),z(110,170)],fill=255,width=4),INK)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else SKY,1101,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(260,260,2220,1500,(244,240,228),4);p.box(260,260,2220,1500,p.on(INK,TONER),6,4)
    p.block(1180,1500,1300,2980,(150,110,70),0,.95,0)
    p.hand(1240,640,'NOT',font='PermanentMarker',size=420,col=p.on(RED,TONER),seed=1,a='m')
    p.hand(1240,980,'FOR SALE',font='PermanentMarker',size=320,col=p.on(RED,TONER),seed=2,a='m',w=1800)
    p.hand(1240,1300,'Dinner inside. Come in.',font='PermanentMarker',size=150,col=p.on(BLUE,TONER),seed=3,a='m',w=1800)
    p.photo(S('photo'),(.08,.0,.98,1),1400,1110,1240,2300,-2,1.05,border=24,tapes=((-.9,-1,-26),(.9,-1,26)))
    p.block(320,2980,2160,3340,(244,240,228),6);p.box(320,2980,2160,3340,p.on(INK,TONER),4,6)
    p.text(1240,3110,'3 HIGHVIEW CRESCENT','Oswald',110,p.on(INK,TONER),'ms',1800,wt=600)
    p.text(1240,3270,'Mind the planes. Wipe your feet. The Castle tonight.','BarlowCondensed-Medium',76,p.on(INK,TONER),'ms',1800)
    return p.out('door-black' if low else 'door')
ADS=[('JET SKI','Runs most days. Trailer extra. Will swap for a pool table.'),('POOL TABLE','Full size. One leg on a book. Comes with three cues.'),('HORSE','Retired. Good with kids. Eats a lot.'),('SPEED BOAT','Needs paint, engine and seats. Otherwise mint.'),('DOG KENNEL','Holds four greyhounds. Smells like four greyhounds.'),('LOUNGE SUITE','Brown. Very brown. Three piece, two cushions.'),('ANTLERS','Mounted. From a deer, we think.'),('POWER POLE','Real. Ask no questions. Pick up only.'),('BOOK SHELF','Holds trophies, ornaments or books if you must.'),('SHANDY GLASSES','Set of six. Five left. Matching coasters.')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else NEWS,1103,low,tex='Paper006',amt=.6,folds=(1754,));p.CREDIT=CREDIT
    p.text(1240,250,'THE TRADING PAPER','PlayfairSC-Black',170,INK,'ms',2100)
    p.text(1240,360,'BUY, SELL, SWAP. EVERY THURSDAY. NO HAGGLING ON THE PHONE','Oswald',56,INK,'ms',2100,wt=600)
    p.lines([(120,400,2360,400),(120,412,2360,412)],INK,4)
    for i,(a,b) in enumerate(ADS):
        col=i%2;row=i//2;x=140+col*1120;y=520+row*520
        p.box(x,y,x+1060,y+460,(120,116,110),2,0)
        p.text(x+30,y+90,a,'Oswald',70,INK,'ls',1000,wt=600)
        p.para(x+30,y+170,b,'BarlowCondensed-Medium',58,1000,INK,1.25)
        p.text(x+30,y+420,'$ ask','CourierPrime-Bold',46,(90,90,90),'ls')
        if i in(0,1,6):p.strike([(x+20,y+50),(x+600,y+10),(x+1040,y+60),(x+600,y+120),(x+20,y+50)],BIRO,7)
    p.hand(1480,3240,'Ring about the jet ski. Ask how much.',font='GochiHand',size=90,col=BIRO,seed=5,rot=-2,a='m',w=1800)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(SKY,(250,236,200))[k%2],0)
    trophy(p,270,F//2+60,1.0)
    p.cut(S(c['st']),c['crop'],240,200,270,F//2-62,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.block(480,330,CW-60,430,GOLD,4);p.text(510,400,c['n'].upper(),'Oswald',40,p.on(INK,TONER),'ls',CW-600,wt=600)
    p.text(510,480,'For the pool room','BarlowCondensed-Medium',34,INK,'ls',CW-600)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,BLUE,0)
    p.text(60,86,'Straight to the pool room with this one','BarlowCondensed-Bold',46,p.on(CREAM,TONER),'ls',800);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',36,p.on(YEL,TONER),'rs',330)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep it to yourself. It is the vibe of the thing.','BarlowCondensed-Medium',34,p.on(BLUE,TONER),'ls',1060)
GUESS=['A jet ski that runs most days','A pool table with a wobbly leg','A horse, retired','Antlers, mounted','A lounge suite, very brown','A speed boat that needs work','A greyhound kennel for four','A set of shandy glasses']
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,240,"What's it worth?",'PlayfairSC-Black',140,c1,'ls',1480)
    p.text(90,350,'FOR THE WHOLE TABLE. ONE READER, A PENCIL EACH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,420,'The reader picks a line, reads the item out, and secretly writes an asking price in the reader box. Everyone else writes their guess. Closest scores a point. Spot on scores three. Pass the reading on. Most points picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,760,'THE ITEM','Oswald',38,c1,'ls',600,wt=600);p.text(1100,760,'READER','Oswald',38,c1,'ms',300,wt=600);p.text(1380,760,'YOUR GUESS','Oswald',38,c1,'ms',300,wt=600)
    for i,t in enumerate(GUESS):
        y=850+i*110;p.text(90,y,t,'BarlowCondensed-Medium',46,INK,'ls',880)
        p.box(1010,y-50,1190,y+20,INK,3,4);p.box(1270,y-50,1500,y+20,INK,3,4)
        p.text(1020,y,'$','Oswald',36,(120,120,120),'ls',wt=500);p.text(1280,y,'$','Oswald',36,(120,120,120),'ls',wt=500)
    p.text(90,1810,'LITTLE HOUSES FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):house(p,960+q*130,DISH['y'][i]-6,1.,(YEL,SKY)[n])
    p.text(90,2160,'Tie? The reader decides. Their word is law, in this house.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['darryl','darryl','court','photo','court','dennis'];ICR=[(0,0,0.7,0.7),(0.45,0.1,1,0.65),(0.2,0.2,0.8,0.8),(0.08,0,0.98,1),(0,0,1,1),(0,0,1,1)];IG=[1.05,1.05,1.1,1.05,1.1,1.1]
def invite(k):
    p=Page(IW,IH,(244,240,228),1140+k,tex='Paper001',amt=.4);p.CREDIT=SHORT
    p.text(540,170,'NOTICE TO APPEAR','PlayfairSC-Black',80,INK,'ms',920);p.lines([(80,210,1000,210),(80,222,1000,222)],INK,3)
    p.text(540,310,'AT DINNER, AND AT THE FILM','Oswald',44,RED,'ms',920,wt=600)
    p.text(100,420,'IN THE MATTER OF:','CourierPrime-Bold',38,INK,'ls',600);p.lines([(100,560,980,560)],INK,3)
    p.text(540,660,'THE CASTLE. HOME COOKING','Oswald',44,BLUE,'ms',920,wt=600)
    p.photo(S(IST[k]),ICR[k],720,420,540,960,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1290,'You appear as '+CAST[k]['n']+'.','BarlowCondensed-Medium',44,INK,'ms',920)
    for y,s in((1500,'HOST'),(1610,'WHEN')):p.text(100,y,s,'CourierPrime-Bold',38,INK,'ls',200);p.lines([(330,y+14,980,y+14)],INK,3)
    p.text(540,1780,'Bring a plate. Planes may fly over.','BarlowCondensed-Medium',40,INK,'ms',920)
    return p
TABLE=(120,160,190);ORDER="rissoles|barbie|prawns|pies|kabana|sponge|shandy"
META={'host':'the one who says it is the best they have ever had','door':('Door sign: not for sale','A hand painted not for sale sign on a post, the family photo and the address plate for 3 Highview Crescent. The Castle tonight.'),'show':('The trading paper classifieds','A page of trading paper classifieds with ten made up ads: a jet ski, a pool table, a retired horse, antlers, circled and crossed out in biro'),'place':('Trophy place cards for the pool room','Six gold trophies with the photo in the cup and a secret job on the back, ready for the pool room'),'game':("What's it worth?","Guess the asking price: one reader writes a secret price, everyone guesses, closest scores, then little houses for the food"),'whole':'The Castle kit laid out flat: a not for sale door sign, the trading paper classifieds, trophy place cards, a what\'s it worth game card and a notice to appear invite','inside':['A not for sale sign for the door','A page of trading paper classifieds','A trophy and a secret job for each guest','A what\'s it worth card for the table','A notice to appear for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
