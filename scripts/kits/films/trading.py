"""Trading Places (1983). Two rich brothers bet one dollar on swapping a snob and a street hustler's lives, and it ends on the trading floor.
Showpiece: the gentlemen's club lunch menu. Door: the brokers' members' entrance. Place: trading floor badges. Game: buy or sell, call the market on a die roll. Invite: a share certificate."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Trading Places (1983)";KEY='trading-places-1983';PRE='tp'
STILLS={
 'pair':(9,),
 'ophelia':(2,),
 'dukes':(17,),
 'floor':(21,),
 'swap':(24,)
}
CREDIT="Trading Places (1983), Paramount Pictures. Still via TMDB.";SHORT='Trading Places (1983). Still via TMDB.'
INK=(22,24,22);GREEN=(36,84,58);GOLD=(184,146,64);CREAM=(246,240,222);ORANGE=(236,128,30);RED=(160,36,40);MINT=(214,228,206)
S=lambda i:f'tp-{i}'
CAST=[dict(n='Louis',st='pair',crop=(0.08,0.0,0.55,1.0),g=1.05,job='You were raised on fine things. Comment on the cutlery, the napkins and the wine like a proper snob, all night.'),
 dict(n='Billy Ray',st='pair',crop=(0.52,0.0,0.98,1.0),g=1.05,job='You learn the game fast. By dessert, explain one thing at the table better than the person who started it.'),
 dict(n='Ophelia',st='ophelia',crop=(0.3,0.05,0.64,1.0),g=1.05,job='You have a savings plan. Keep a running tally of who owes who a drink tonight, and settle up at the end.'),
 dict(n='The Duke Brothers',st='dukes',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You love a wager. Make one small bet with someone tonight, for one dollar, and shake on it.'),
 dict(n='The Trading Floor',st='floor',crop=(0.15,0.0,0.75,1.0),g=1.1,job='You are loud and busy. Whenever a dish arrives, shout its price like a trader, then pass it on.'),
 dict(n='The Swap',st='swap',crop=(0.05,0.0,0.85,1.0),g=1.05,job='You turn things around. Once tonight, get two people to swap seats for a course.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(242,236,216)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,24,22]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def orange(p,x,y,s=1.):
    """an orange, for scores"""
    if not p.low:p.draw(lambda d:d.ellipse((x-22*s,y-20*s,x+22*s,y+24*s),fill=255),CREAM,1.)
    p.draw(lambda d:d.ellipse((x-22*s,y-20*s,x+22*s,y+24*s),outline=255,width=3),INK)
    p.lines([(x,y-20*s,x+4*s,y-30*s)],INK,3)
    p.draw(lambda d:d.ellipse((x+4*s,y-34*s,x+18*s,y-24*s),outline=255,width=2),INK)
def frame(p,x0,y0,x1,y1,col):
    p.box(x0,y0,x1,y1,col,6,4);p.box(x0+24,y0+24,x1-24,y1-24,col,2,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (228,226,214),2201,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,GREEN,4);frame(p,150,190,2330,1010,p.on(GOLD,TONER))
    p.text(1240,440,'COMMODITY BROKERS','PlayfairSC-Black',150,p.on(CREAM,TONER),'ms',2000)
    p.text(1240,660,'EST. PHILADELPHIA','Cinzel',90,p.on(GOLD,TONER),'ms',2000)
    p.text(1240,880,"MEMBERS' ENTRANCE",'Oswald',100,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.photo(S('swap'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,4);frame(p,240,2420,2240,3260,p.on(GREEN,TONER))
    p.text(1240,2620,'DINNER IS IN SESSION','Cinzel',110,p.on(GREEN,TONER),'ms',1800)
    for i,t in enumerate(('Jackets optional. Manners not.','The market opens at the table.','Trading Places tonight, with dinner.')):p.text(1240,2820+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1800)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,242,228),2203,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    frame(p,120,120,2360,3388,p.on(GREEN,TONER))
    p.text(1240,380,"THE GENTLEMEN'S CLUB",'Cinzel',120,p.on(GREEN,TONER),'ms',2000)
    p.text(1240,540,'LUNCHEON, SERVED IN THE MEMBERS\' ROOM','Oswald',70,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.photo(S('ophelia'),(.0,0,1,1),1060,600,1240,1020,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('To start','Club canapes'),('To start','Club Caesar salad'),('Main','Pocket roast beef'),('Main','Smoked salmon'),('Dessert','Orange cake'),('To drink','Mimosas'),('To drink','Frozen orange juice shots')]
    for i,(a,b) in enumerate(L):
        y=1460+i*140;p.text(320,y,a.upper(),'Oswald',54,p.on(GOLD,TONER),'ls',420,wt=600);p.text(760,y,b,'IMFell',84,INK,'ls',1400)
    p.text(1240,2540,'GENTLEMEN WILL KINDLY NOT DISCUSS THE MARKET','Oswald',66,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2780,'Lunch is on the house. Mostly.',font='GochiHand',size=90,col=BIRO,seed=5,a='m',w=2000)
    for i in range(5):orange(p,840+i*200,3120,2.2)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,MINT,0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'TRADING FLOOR','Oswald',34,p.on(GREEN,TONER),'ls',600,wt=600);p.text(CW-70,110,'BADGE '+str(10+k*7),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'FROZEN ORANGE JUICE PIT','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,GREEN,0)
    p.text(60,86,'Inside tip','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Inside tips are private. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(GREEN,ORANGE)[n];c2=(ORANGE,GREEN)[n]
    p.text(90,240,'Buy or sell?','PlayfairSC-Black',130,c1,'ls',1480)
    p.text(90,360,'YOU NEED ONE DIE. TEN ROUNDS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The price of orange juice starts at 5 on the chart. Each round, everyone secretly writes BUY or SELL, then the caller rolls the die. 4, 5 or 6 and the price goes up one. 1, 2 or 3 and it goes down one. Mark the new price. Buyers win a point when it goes up, sellers when it goes down. Pass the die.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,860,'THE PRICE CHART','Oswald',38,c1,'ls',600,wt=600)
    x0,y0,x1,y1=150,910,1540,1380
    p.box(x0,y0,x1,y1,INK,3,0)
    for v in range(1,10):
        y=y1-(v)*(y1-y0)/10;p.lines([(x0,y,x1,y)],(200,200,190),1);p.text(x0-20,y+14,str(v),'CourierPrime-Bold',28,INK,'rs',60)
    for r in range(11):
        x=x0+r*(x1-x0)/10;p.lines([(x,y0,x,y1)],(220,220,210),1)
    p.draw(lambda d:d.ellipse((x0-10,y1-5*(y1-y0)/10-10,x0+10,y1-5*(y1-y0)/10+10),fill=255),c1,1.)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'ORANGES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):orange(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points owes the winner one dollar. A pretend one.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['pair','pair','ophelia','dukes','floor','swap'];ICR=[(.05,0,.55,1),(.5,0,1,1),(.25,0,.7,1),(0,0,1,1),(.1,0,.8,1),(0,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(246,242,226),2240+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    frame(p,30,30,IW-30,IH-30,GREEN)
    p.text(540,200,'SHARE CERTIFICATE','Cinzel',64,GREEN,'ms',940)
    p.text(540,290,'ONE DINNER SEAT, FULLY PAID','Oswald',40,GOLD,'ms',940,wt=600)
    p.text(100,420,'THIS CERTIFIES THAT','CourierPrime-Bold',34,INK,'ls',600);p.lines([(100,575,980,575)],INK,3)
    p.text(100,720,'IS ENTITLED TO','CourierPrime-Bold',34,INK,'ls',400);p.text(440,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',560)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also holding shares: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GREEN,'ms',900)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(100,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,980,y+14)],INK,3)
    p.text(540,1800,'Trading Places, with dinner. No refunds.','BarlowCondensed-Medium',40,RED,'ms',900)
    return p
TABLE=(30,50,40);ORDER="canapes|caesar|roast beef|smoked salmon|orange cake|mimosas|orange juice shots"
META={'host':'the broker who runs the club','door':("Door sign: the brokers' members' entrance","A green and gold commodity brokers' sign, members' entrance, with Louis and Billy Ray from the film. Trading Places tonight."),'show':("The gentlemen's club luncheon menu",'A formal club lunch menu with the night\'s dishes, mimosas and frozen orange juice shots'),'place':('Trading floor badge place cards','Six trading floor badges for the orange juice pit with the photo, and an inside tip on the back'),'game':('Buy or sell?','Everyone calls BUY or SELL, a die moves the orange juice price on a chart, ten rounds, then oranges for the food'),'whole':'The Trading Places kit laid out flat: a brokers\' door sign, the club lunch menu, trading floor badge place cards, a buy or sell game card and a share certificate invite','inside':["A brokers' sign for the door","The gentlemen's club lunch menu",'A trading floor badge and a secret job for each guest','A buy or sell card for the table',"A share certificate for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
