"""Trading Places (1983). Two rich brothers bet one dollar on swapping a snob and a street hustler's lives, and it ends on the trading floor.
Showpiece: the forged orange crop report, sealed until the bell. Door: the price board over the trading floor. Place: a one dollar wager note. Game: buy or sell, call the market on a die roll. Invite: the brokers' office Christmas party."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Trading Places (1983)";KEY='trading-places-1983';PRE='tp'
STILLS={'pair':(9,),'trio':(2,),'dukes':(17,),'floor':(21,),'swap':(24,),'santa':(23,)
}
CREDIT="Trading Places (1983), Paramount Pictures. Still via TMDB.";SHORT='Trading Places (1983). Still via TMDB.'
INK=(22,24,22);GREEN=(36,84,58);GOLD=(184,146,64);CREAM=(246,240,222);ORANGE=(236,128,30);RED=(160,36,40);MINT=(214,228,206)
S=lambda i:f'tp-{i}'
AMB=(255,178,40);PINE=(24,66,46);NOTE=(222,230,206)
stock=lambda k:NOTE
NAME=dict(x=70,y=352,w=300,s=100)
FIELDS=dict(guest=dict(x=540,y=1090,w=820,s=124,f='felt',rot=-1,col=[150,30,36],a='m'),host=dict(x=400,y=1420,w=580,s=88,col=[24,60,42]),day=dict(x=400,y=1550,w=330,s=88,col=[24,60,42]),time=dict(x=770,y=1550,w=220,s=88,col=[24,60,42]))
CAST=[dict(n='Louis',st='pair',f=(.35,.36,.72),job='You were raised on fine things. Comment on the cutlery, the napkins and the wine like a proper snob, all night.'),
 dict(n='Billy Ray',st='pair',f=(.67,.33,.72),job='You learn the game fast. By dessert, explain one thing at the table better than the person who started it.'),
 dict(n='Ophelia',st='trio',f=(.47,.36,.62),job='You have a savings plan. Keep a running tally of who owes who a drink tonight, and settle up at the end.'),
 dict(n='The Duke Brothers',st='dukes',f=(.21,.32,.66),job='You love a wager. Make one small bet with someone tonight, for one dollar, and shake on it.'),
 dict(n='The Trading Floor',st='floor',f=(.47,.32,.62),job='You are loud and busy. Whenever a dish arrives, shout its price like a trader, then pass it on.'),
 dict(n='The Swap',st='santa',f=(.63,.34,.72),job='You turn things around. Once tonight, get two people to swap seats for a course.')]
GSTOCK=[CREAM,(242,236,216)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def orange(p,x,y,s=1.):
    """an orange, for scores"""
    if not p.low:p.draw(lambda d:d.ellipse((x-22*s,y-20*s,x+22*s,y+24*s),fill=255),CREAM,1.)
    p.draw(lambda d:d.ellipse((x-22*s,y-20*s,x+22*s,y+24*s),outline=255,width=3),INK)
    p.lines([(x,y-20*s,x+4*s,y-30*s)],INK,3)
    p.draw(lambda d:d.ellipse((x+4*s,y-34*s,x+18*s,y-24*s),outline=255,width=2),INK)
def frame(p,x0,y0,x1,y1,col):
    p.box(x0,y0,x1,y1,col,6,4);p.box(x0+24,y0+24,x1-24,y1-24,col,2,2)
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
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):orange(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points owes the winner one dollar. A pretend one.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(16,18,20),4001,low,amt=.25);p.CREDIT=CREDIT
    p.bleed(S('floor'),(.14,0,.82,1),0,0,2480,2050,1.15)
    if low:p.lines([(0,2050,2480,2050)],TONER,12)
    A=p.on(AMB);G=p.on((110,230,130));R=p.on((255,90,70))
    p.text(1240,2210,'THE PRICE BOARD. OPEN UNTIL DESSERT','Oswald',92,p.on(CREAM),'ms',2200,wt=600,sp=4)
    p.lines([(120,2260,2360,2260)],A,6)
    for i,(a,b,u) in enumerate((('ORANGE JUICE','1.42',1),('DINNER','SEVEN SHARP',1),('GOOD MANNERS','RISING',1),('THE DUKES','0.00',0))):
        y=2480+i*215;p.text(140,y,a,'VT323',230,A,'ls',1200);p.text(2180,y,b,'VT323',230,G if u else R,'rs',900)
        poly(p,[(2240,y-30),(2350,y-30),(2295,y-130)] if u else [(2240,y-130),(2350,y-130),(2295,y-30)],G if u else R)
    p.text(1240,3400,'TRADING PLACES TONIGHT, WITH DINNER','Oswald',120,p.on(CREAM),'ms',2200,wt=600)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,238,220),4003,low,folds=(1180,2340));p.CREDIT=CREDIT
    p.box(110,110,2370,3398,INK,8);p.box(138,138,2342,3370,INK,3)
    p.text(1240,360,'ORANGE CROP REPORT','PlayfairSC-Black',190,INK,'ms',2000)
    p.text(1240,460,'FROZEN CONCENTRATED JUICE. ANNUAL ESTIMATE FOR THE MARKET','Oswald',62,INK,'ms',2000,wt=600,sp=3)
    p.block(200,520,2280,650,RED,0);p.text(1240,618,'SEALED. NOT TO BE OPENED BEFORE THE BELL','Oswald',84,p.on(WHITE),'ms',1960,wt=600,sp=4)
    p.text(220,790,'GROVE','Oswald',56,p.on(GREEN),'ls',wt=600);p.text(860,790,'EXPECTED','Oswald',56,p.on(GREEN),'ls',wt=600);p.text(2260,790,'AFTER THE FROST','Oswald',56,p.on(GREEN),'rs',wt=600)
    def fruit(x,y,full):
        if full:p.cut_dot(x,y,38,ORANGE,INK,5);p.lines([(x,y-38,x+8,y-56)],p.on(GREEN),9)
        else:p.draw(lambda d:d.ellipse((x-38,y-38,x+38,y+38),outline=255,width=4),(150,140,120))
    for i,(a,n,t) in enumerate((('North',6,'down a third'),('River',4,'more than half gone'),('Ridge',5,'nearly half gone'),('Coast',7,'bruised, still sour'),('The Dukes',1,'should have kept it'))):
        y=930+i*170;p.lines([(200,y+86,2280,y+86)],(180,168,140),3);p.text(220,y+26,a,'CourierPrime-Bold',78,INK,'ls',560)
        for q in range(9):fruit(880+q*88,y,q<n)
        p.text(2260,y+20,t,'CourierPrime-Regular',56,INK,'rs',560)
    p.text(220,1890,'SUMMARY','Oswald',62,p.on(GREEN),'ls',wt=600)
    y=p.para(220,1930,'A hard winter has hurt the harvest. Supplies will be short. Prices are expected to climb all morning.','CourierPrime-Bold',70,2030,INK,1.36)
    p.hand(230,2330,'this is the FAKE one. the real one says the oranges are fine.',size=112,col=BIRO,rot=1,seed=3,w=2000)
    p.photo(S('dukes'),(0,0,1,1),1060,600,820,2800,-3,1.45,border=30,tapes=((-.9,-.97,-38),(.9,-.97,38)))
    p.hand(820,3220,'bought every orange in sight',size=100,col=BIRO,a='m',seed=8,w=1050)
    def iou(q):
        q.box(24,24,q.W-24,q.H-24,q.on(GREEN),6);q.text(q.W/2,130,'I OWE YOU','PlayfairSC-Black',96,q.on(GREEN),'ms');q.text(q.W/2,300,'$1','AbrilFatface',180,INK,'ms');q.hand(q.W/2,400,'the usual amount. Mortimer',size=82,col=BIRO,a='m',w=q.W-90,seed=2)
    p.slip(1850,2650,720,450,4,(214,228,206),iou,7)
    p.stamp('SWAP ME',1850,3110,-7,150,RED)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    G=p.on(GREEN);p.box(20,20,CW-20,F-20,G,10,14);p.box(40,40,CW-40,F-40,G,3,8)
    for x,y in((96,100),(CW-96,100),(96,F-92),(CW-96,F-92)):p.draw(lambda d:d.ellipse((x-46,y-46,x+46,y+46),outline=255,width=5),G);p.text(x,y+4,'1','AbrilFatface',66,G,'mm')
    for i in range(36):
        a=i*np.pi/18;p.lines([(590+190*np.cos(a),272+214*np.sin(a),590+206*np.cos(a),272+230*np.sin(a))],G,5)
    p.cut(S(c['st']),face(c['f'],.88),350,400,590,272,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.15);p.draw(lambda d:d.ellipse((415,72,765,472),outline=255,width=7),G)
    p.text(290,110,'ONE DOLLAR','PlayfairSC-Black',44,G,'ms',270);p.text(890,110,'THE WAGER','PlayfairSC-Black',44,G,'ms',270)
    p.lines([(66,372,380,372)],G,4);p.text(962,300,c['n'],'PlayfairSC-Black',56,INK,'ms',290);p.text(956,360,'the usual amount','CourierPrime-Bold',30,G,'ms',320)
    p.text(CW-150,F-54,SHORT,'CourierPrime-Regular',14,INK,'rs')
def back(p,k,c):
    G=p.on(GREEN);p.box(20,20,CW-20,F-20,G,6,10);p.text(70,120,'Your side of the bet','PlayfairSC-Black',62,G,'ls',660);p.text(1110,120,c['n'],'CourierPrime-Bold',42,INK,'rs',360);p.lines([(70,150,1110,150)],G,5);job(p,c,70,190,1040,58,'BarlowCondensed-Medium',lead=1.24);p.text(70,490,'Shake on it. Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(RED),'ls',1040)
def invite(k):
    p=Page(IW,IH,PINE,4040+k,amt=.3);p.CREDIT=SHORT
    p.block(50,50,1030,1870,CREAM,8,1.);p.box(76,76,1004,1844,GOLD,6);p.box(92,92,988,1828,RED,2)
    p.text(540,210,'The brokers request','PinyonScript',104,RED,'ms',860);p.text(540,290,'YOUR COMPANY AT THE OFFICE PARTY','PlayfairSC-Black',44,PINE,'ms',820)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],1.15),660,574,540,650,0,1.15,border=16)
    p.box(182,336,898,964,GOLD,5)
    p.lines([(130,1120,950,1120)],GOLD,4)
    p.text(540,1235,'Cocktails, dinner and one small wager','PlayfairSC-Black',44,PINE,'ms',820)
    for y,s in((1420,'HOST'),(1550,'WHEN')):p.text(130,y,s,'PlayfairSC-Black',54,RED,'ls');p.lines([(380,y+22,950,y+22)],GOLD,4)
    p.text(540,1690,'TRADING PLACES, AFTER DINNER','PlayfairSC-Black',46,PINE,'ms',820);p.text(540,1770,'Kindly do not hide the salmon in your coat.','BarlowCondensed-Medium',46,INK,'ms',820);return p
TABLE=(30,50,40);ORDER="canapes|caesar|roast beef|smoked salmon|orange cake|mimosas|orange juice shots"
META={'host':'the broker who runs the club','door':('Door sign: the price board','The trading floor in full celebration over a glowing price board. Orange juice is up, good manners are rising and the Dukes are at zero.'),'show':('The forged crop report','The sealed orange crop report with a harvest chart, the Duke brothers in their car, a one dollar IOU and a note giving away that it is the fake one'),'place':('One dollar wager place cards','Six green wager notes with the photo in the middle, and a side of the bet to keep secret on the back'),'game':('Buy or sell?','Everyone calls BUY or SELL, a die moves the orange juice price on a chart, ten rounds, then oranges for the food'),'whole':'The Trading Places kit laid out flat: a price board door sign, the forged crop report, one dollar wager place cards, a buy or sell game card and an office party invite','inside':['A trading floor price board for the door','The forged orange crop report','A one dollar wager note and a secret job for each guest','A buy or sell card for the table',"An office party invitation for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
