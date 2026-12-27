"""The Goonies (1985). A map, a rainy Saturday and somebody else's money.
Showpiece: the way to the treasure, from the front door to the fridge. Door: closed for the season. Place: full picture cards with a torn slip. Game: fill the chest. Invite: a scrap of the map."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='The Goonies (1985)';KEY='the-goonies-1985';PRE='goonies'
STILLS={
 'ship':(23, 0, 0, 0.5, 0.56),
 'sea':(14,),
 'town':(18,),
 'map':(5, 0, 0.53, 0.42, 1),
 'lantern':(22, 0.58, 0, 1, 0.75),
 'falls':(10, 0, 0, 0.5, 0.89),
 'gear':(35, 0, 0.44, 0.5, 1),
 'shoes':(26, 0.41, 0.61, 0.76, 1),
 'bell':(31, 0, 0, 0.35, 0.39),
 'chunk':(32, 0, 0.43, 0.42, 0.89),
 'mouth':(16, 0.32, 0.44, 0.82, 1),
 'brand':(33, 0.53, 0.53, 0.95, 1)
}
CREDIT='The Goonies (1985), Warner Bros. Still via TMDB.';SHORT='The Goonies (1985). Still via TMDB.'
PAR=(226,190,132);PALE=(244,226,186);INK=(58,34,20);RD=(168,38,26);GOLD=(226,164,44);SEA=(52,86,92);NIGHT=(34,30,30)
S=lambda i:f'goonies-{i}'
CAST=[dict(n='Mikey',st='map',crop=(.0,.1,1,1),g=1.05,job='This is our time. Give a short, brave speech before anyone is allowed to start eating. Mean every word.'),
 dict(n='Chunk',st='chunk',crop=(.0,.0,1,1),g=1.5,job='You have to tell everything. Confess to three things tonight that nobody asked about. Start in primary school.'),
 dict(n='Mouth',st='mouth',crop=(.1,.0,1,1),g=1.05,job='You translate. Whenever someone says something polite, tell the table what they really meant.'),
 dict(n='Data',st='gear',crop=(.1,.0,1,1),g=1.05,job='You have a gadget for this. Solve one problem at dinner with things already in your pockets. Name it first.'),
 dict(n='Brand',st='brand',crop=(.0,.0,1,1),g=1.3,job='You are meant to be minding this lot. Do one stretch every time somebody else gets up.'),
 dict(n='One-Eyed Willy',st='ship',crop=(.05,.05,.95,1),g=2.1,job='You have been keeping your treasure for centuries. Hide something small from the table. Give it back at dessert.')]
stock=lambda k:NIGHT
NAME=dict(x=575,y=332,w=460,s=120)
GSTOCK=[PALE,(232,206,158)]
DISH=dict(x=130,y=(1930,2050),w=650,s=46)
FIELDS=dict(guest=dict(x=540,y=1000,w=720,s=160,f='felt',rot=2,col=[48,28,18],a='m'),day=dict(x=360,y=1240,w=420,s=108,a='m'),time=dict(x=780,y=1240,w=220,s=108,a='m'),host=dict(x=540,y=1440,w=640,s=108,a='m'))
def edge(p,d=90,seed=1,col=(92,52,24)):
    """old paper: browned and uneven round the edges"""
    if p.low:return
    y,x=np.mgrid[0:p.H,0:p.W].astype(np.float32);q=np.minimum.reduce([x,y,p.W-1-x,p.H-1-y])+d*.35*noise(p.H,p.W,120,seed)+d*.12*noise(p.H,p.W,24,seed+1);m=np.exp(-np.clip(q,0,None)/d)[...,None];p.C[:]=p.C*(1-.72*m)+np.array(col[::-1],np.float32)*.72*m
    st=np.clip(noise(p.H,p.W,260,seed+2)-1.1,0,1)[...,None]*.22;p.C[:]=p.C*(1-st)+np.array((60,100,150),np.float32)*st
def door(low):
    p=Page(2480,3508,(222,206,176),61,low,tex='Paper006',amt=.9);p.CREDIT=CREDIT
    p.bleed(S('sea'),(.0,.0,1,1),0,0,2480,1395,1.0)
    p.text(1240,1800,'CLOSED','BowlbyOne',500,RD,'ms',2200);p.text(1240,2010,'FOR THE SEASON','BowlbyOne',210,INK,'ms',2150)
    p.lines([(170,2090,2310,2090),(170,2112,2310,2112)],INK,8)
    p.hand(1240,2310,'except tonight','PermanentMarker',230,SEA,-2,2,1500,'m',bold=3)
    for i,t in enumerate(('Mind the fireplace. It goes further down than it looks.','Do not open the freezer. We mean it this time.','Bikes round the side. Pirates round the back.')):p.text(1240,2520+i*140,t,'SpecialElite',92,INK,'ms',2140)
    p.lines([(170,2890,2310,2890)],INK,8);p.text(1240,3080,'THE GOONIES TONIGHT, WITH DINNER','BowlbyOne',130,RD,'ms',2150);p.hand(1240,3290,'you have to do the dance to get in the gate',size=150,rot=1,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def path(p,L,col,w=16,on=46,off=34):
    t=np.linspace(0,len(L)-1,900);q=np.stack([np.interp(t,range(len(L)),[v[i] for v in L]) for i in(0,1)],1).astype(np.float32);q=np.stack([cv2.GaussianBlur(q[:,i:i+1].copy(),(0,0),22,borderType=cv2.BORDER_REPLICATE)[:,0] for i in(0,1)],1);s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
    p.draw(lambda d:[d.line([tuple(v) for v in q[(s>=a)&(s<=a+on)]],fill=255,width=w,joint='curve') for a in np.arange(0,s[-1],on+off) if ((s>=a)&(s<=a+on)).sum()>1],col)
def show(low):
    p=Page(2480,3508,PAR,63,low,folds=(1169,2338),amt=1.);p.CREDIT=CREDIT;edge(p,110,5);r=np.random.default_rng(7);I=INK
    p.text(1240,420,'The Way to the Treasure','PirataOne',300,I,'ms',2060);p.text(1240,540,'from thy front door unto the refrigerator','IMFell',96,I,'ms',1800)
    # sea and coast
    co=[(230,900),(420,820),(610,930),(800,860),(960,980),(880,1180),(1010,1330),(870,1510),(640,1620),(400,1590),(250,1340),(330,1110),(230,900)]
    t=np.linspace(0,12,400);c=[blur(np.interp(t,range(13),[v[i] for v in co]).astype(np.float32)[:,None],7)[:,0] for i in(0,1)];c=[c[i]+7*noise(1,400,9,i+3)[0] for i in(0,1)];p.draw(lambda d:d.line(list(zip(*c)),fill=255,width=11,joint='curve'),I)
    def wave(d,x,y):d.arc((x,y,x+60,y+50),200,340,fill=255,width=6);d.arc((x+52,y,x+112,y+50),200,340,fill=255,width=6)
    p.draw(lambda d:[wave(d,x,y) for x,y in((1120,820),(1330,930),(1190,1080),(1240,1290))],I,.7)
    # hills, trees, house, organ, skull rock
    def hill(d,x,y,w,h):d.arc((x-w,y-h,x+w,y+h),180,360,fill=255,width=9);[d.line((x+w*.2+i*26,y-h*.75+i*i*4,x+w*.2+i*26-22,y-h*.35+i*i*5),fill=255,width=5) for i in range(5)]
    p.draw(lambda d:[hill(d,*v) for v in((1500,1700,150,170),(1690,1730,170,230),(1900,1700,130,160),(2080,1740,150,190))],I)
    def tree(d,x,y):[d.line([(x-34+i*6,y-i*34),(x,y-40-i*34),(x+34-i*6,y-i*34)],fill=255,width=7) for i in range(3)];d.line((x,y,x,y+30),fill=255,width=8)
    p.draw(lambda d:[tree(d,x,y) for x,y in((520,1080),(620,1130),(560,1220),(690,1240),(460,1960),(580,2020),(500,2130),(660,2110),(390,2080))],I)
    def house(d,x,y,k=1.):d.rectangle((x-90*k,y-90*k,x+90*k,y+40*k),outline=255,width=9);d.line([(x-115*k,y-84*k),(x,y-190*k),(x+115*k,y-84*k)],fill=255,width=10,joint='curve');d.rectangle((x-24*k,y-40*k,x+24*k,y+40*k),fill=255);d.rectangle((x+44*k,y-176*k,x+72*k,y-120*k),fill=255)
    p.draw(lambda d:house(d,480,1370),I);p.text(620,1480,'THY FRONT DOOR','IMFellSC',54,I,'ms')
    def organ(d,x,y):[d.rounded_rectangle((x+i*40,y-150+abs(i-4)*22,x+i*40+26,y),8,outline=255,width=7) for i in range(9)];d.rectangle((x-20,y+8,x+370,y+62),outline=255,width=8);[d.rectangle((x+i*36+4,y+18,x+i*36+18,y+52),fill=255) for i in range(10)]
    p.draw(lambda d:organ(d,1560,2230),I);p.text(1750,2370,'PLAY THE RIGHT NOTE','IMFellSC',54,I,'ms');p.text(1750,2425,'or lose the floor','IMFell',50,I,'ms')
    def slide(d,x,y):
        for o in(0,70):d.line([(x+o+110*np.sin(a/1.1),y+a*50) for a in np.linspace(0,8,70)],fill=255,width=9,joint='curve')
    p.draw(lambda d:slide(d,900,2060),I);p.text(935,2530,'ye olde water slide','IMFell',56,I,'ms');p.text(935,2010,'THE HALLWAY','IMFellSC',54,I,'ms')
    p.text(1790,1800,'THE COUCH. MANY WERE LOST HERE','IMFellSC',50,I,'ms',900)
    path(p,[(520,1520),(600,1680),(800,1740),(1000,1640),(1230,1600),(1330,1820),(1370,2060),(1390,2240),(1350,2440),(1240,2590),(1090,2700),(880,2750),(740,2680)],RD)
    for x,y,s_ in((560,2650,130),):p.lines([(x-s_*.8,y-s_,x+s_*.8,y+s_),(x+s_*.8,y-s_,x-s_*.8,y+s_)],RD,42)
    p.text(560,2920,'THE FRIDGE','PirataOne',150,I,'ms');p.text(560,2985,'second shelf, behind the milk','IMFell',58,I,'ms',760)
    # compass
    x,y=2090,2690;p.draw(lambda d:[star(d,x,y,150,4,.16),d.ellipse((x-112,y-112,x+112,y+112),outline=255,width=6)],I);p.text(x,y-166,'N','PirataOne',90,I,'ms')
    p.photo(S('ship'),(.0,.0,1,1),760,480,1780,1010,2.4,2.1,border=30,tapes=((0,-1,88),))
    for i,t in enumerate(('Ye who would eat must follow the smell.','Step where the cat steps. Touch not the thermostat.','Each wrong turn shall cost thee a chip.')):p.text(1240,3090+i*92,t,'IMFell',84,I,'ms',2000)
    p.hand(2230,3390,'Mikey says left at the couch','WaitingfortheSunrise',92,PENCIL,1,6,1000,'r');return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.bleed(S(c['st']),c['crop'],0,0,CW,F,c['g'])
    def w(q):
        edge(q,26,k+3);q.text(290,88,'NEVER SAY','PirataOne',58,RD,'ms');q.lines([(50,262,530,262)],INK,4);q.text(290,354,c['n'],'PirataOne',88,INK,'ms',480)
    p.slip(810,276,580,380,(1.5,-1.4,1.2,-1.6,1.4,-1)[k],PALE,w,9+k,True)
def back(p,k,c):
    p.C[:]=np.array(((250,)*3 if p.low else PALE[::-1]),np.float32)*(1+p.g*.6)[...,None];edge(p,34,k+11);p.text(64,122,"Tonight you're",'IMFell',68,INK,'ls');p.text(CW-64,126,c['n'],'PirataOne',118,RD,'rs',620);p.lines([(64,150,CW-64,150)],INK,5)
    job(p,c,64,180,1052,51);p.text(64,502,'Swear it on the map. Then never mention it again.','IMFell',44,RD,'ls')
MO=[('Someone earns their way through the gate',1),('A statue loses something small',1),('A map comes out of its frame',1),('Somebody meets the wrong thing in the freezer',2),('A full confession, with a blender',2),('Coins come up out of a wishing well',1),('One of the gadgets does what it should',2),('A wrong note takes out the floor',3),('The water slides',2),('A pirate comes down a sail',3)]
def coin(p,x,y,r):p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=6),d.ellipse((x-r*.74,y-r*.74,x+r*.74,y+r*.74),outline=255,width=2)],INK)
def card(p,n):
    edge(p,54,20+n);p.text(130,290,'Fill the chest','PirataOne',270,RD if n==0 else SEA,'ls',1000)
    p.hand(1520,180,'finders keepers','WaitingfortheSunrise',84,PENCIL,-3,3,400,'r')
    # a chest with the lid up
    x,y=1340,330;p.draw(lambda d:[d.rectangle((x-140,y-30,x+140,y+90),outline=255,width=9),d.arc((x-140,y-130,x+140,y+40),180,360,fill=255,width=9),d.line((x-140,y-44,x+140,y-44),fill=255,width=9),d.rectangle((x-22,y-50,x+22,y+6),fill=255)],INK)
    p.text(130,398,'GOONIE','IMFellSC',64,INK,'ls');p.lines([(440,402,1130,402)],INK,4)
    p.para(130,452,'Spot it before anyone else shouts and colour in its gold. The harder it is to believe, the more it is worth.','CourierPrime-Regular',42,1400)
    y=640;h=104
    for i,(t,v) in enumerate(MO):
        yy=y+i*h;p.lines([(130,yy+h,1530,yy+h)],INK,2);p.text(130,yy+h/2+4,t,'IMFell',58,INK,'lm',1000)
        for q in range(v):coin(p,1492-q*92,yy+h/2,38)
    p.text(130,1754,'18 GOLD IN ALL. MINE COMES TO','IMFellSC',58,INK,'ls',980);p.box(1200,1690,1530,1766,INK,6);p.text(130,1830,'Richest picks the next film. Poorest goes back for the dishes.','IMFell',52,RD if n==0 else SEA,'ls',1400)
    for i in(0,1):
        for q in range(5):x=880+q*156;p.text(x,DISH['y'][i]-16,str(q+1),'PirataOne',72,INK,'mm');coin(p,x,DISH['y'][i]-16,50)
    p.lines([(130,1856,1530,1856)],INK,6);p.text(130,2150,'That is the food, out of five gold pieces.','IMFell',52,INK,'ls')
    p.text(GW/2,2256,'Good enough? Then it is good enough for you.','IMFellSC',52,INK,'ms',1400)
IST=['town','shoes','bell','gear','falls','lantern'];IG=[1.05,1.3,1.4,1.05,1.05,1.0];ICR=[(.0,.0,1,1),(.0,.1,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,.8),(.0,.0,1,.8)]
INT=['bring your inhaler','bring a spare Hawaiian shirt','bring your Spanish','bring batteries','borrow a bike, any size','bring the good eye']
def invite(k):
    p=Page(IW,IH,NIGHT,110+k,tex='Paper006');p.CREDIT=SHORT;p.photo(S(IST[k]),ICR[k],940,600,540,360,(1,-1.2,.8,-1,1.3,-.8)[k],IG[k],border=26)
    q=Page(980,1190,PAR,33+k,amt=1.);edge(q,40,k+21);q.text(490,120,'A Piece of the Map, for','PirataOne',84,INK,'ms',800);q.lines([(110,330,870,330)],INK,4)
    q.text(490,406,'BE AT THE DOOR BY','IMFellSC',50,RD,'ms');q.lines([(110,566,870,566)],INK,4);q.text(490,636,'ASK FOR','IMFellSC',50,RD,'ms');q.lines([(180,766,800,766)],INK,4)
    q.text(490,866,'Dinner, then The Goonies. You are','IMFell',52,INK,'ms',820);q.text(490,980,CAST[k]['n'],'PirataOne',130,RD,'ms',800);q.hand(490,1090,INT[k],size=84,rot=.6,seed=k,w=780,a='m')
    h,w=1190,980;y,x=np.mgrid[0:h,0:w].astype(np.float32);e=np.minimum.reduce([x-14-11*noise(1,h,40,k)[0][:,None],y-14-11*noise(1,w,40,k+1),w-15-x-11*noise(1,h,40,k+2)[0][:,None],h-15-y-11*noise(1,w,40,k+3)]);p.place(np.clip(q.C,0,255),np.clip(e,0,1),540,1310-20,0,.5,10);return p
TABLE=(66,56,50);ORDER='pizza|fish and chips|chowder|doubloon'
META={'host':'the lighthouse','door':('Door sign: closed for the season','Closed for the season, except tonight. Mind the fireplace. The Goonies tonight, with dinner.'),'show':('The way to the treasure','An old map from your front door to your fridge, past the couch, a water slide and an organ'),'place':('Picture place cards with a secret job','Six cards with a full photo and a torn name slip, to cut and fold, and a secret job on the back'),'game':('Fill the chest','Ten moments worth one, two or three gold coins to colour in, then score the food'),'whole':'The Goonies kit laid out flat: the closed sign, the treasure map, picture place cards, a chest to fill and a phone invite','inside':['A closed for the season sign, except tonight','A treasure map from your front door to your fridge','A picture card and a secret job for each guest','A chest each to fill with gold','A scrap of the map for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
