"""The Mummy (1999). An adventurer, a librarian and her brother dig up a lost city in the desert and accidentally wake a cursed high priest.
Showpiece: the map to Hamunaptra, with the important corner burnt off. Door: a carved stone at the museum. Place: a gold cartouche. Game: hide the scarab. Invite: the golden book."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Mummy (1999)";KEY='the-mummy-1999';PRE='mm'
STILLS={'rick':(29,),'evelyn':(6,),'jonathan':(56,),'ardeth':(34,),'mummy':(54,),'team':(21,),'pyramid':(45,),'riders':(47,),'box':(9,),'read':(26,)
}
CREDIT="The Mummy (1999), Universal Pictures. Still via TMDB.";SHORT='The Mummy (1999). Still via TMDB.'
INK=(36,26,16);SAND=(214,162,72);LAPIS=(34,62,120);TERRA=(180,82,40);CREAM=(248,240,222);DARK=(40,26,14)
S=lambda i:f'mm-{i}'
SAND=(226,190,126);LAPIS=(28,58,120);TERRA=(172,74,36);CREAM=(248,240,222);DARK=(40,26,14);GOLD=(222,172,62);STONE=(206,178,134);NIGHT=(24,20,18)
CAST=[dict(n='Rick',st='rick',f=(.6,.28,.52),g=1.3,job='You are brave and a bit reckless. Volunteer to try any dish first.'),
 dict(n='Evelyn',st='evelyn',f=(.52,.36,.72),job='You know everything about history. Share one fact about the food on the table.'),
 dict(n='Jonathan',st='jonathan',f=(.48,.24,.46),job='You are always after treasure. Try to win the last bit of dessert.'),
 dict(n='Ardeth',st='ardeth',f=(.44,.27,.54),job='You guard the secrets. Make sure nobody peeks at the film before it starts.'),
 dict(n='The Mummy',st='mummy',f=(.45,.3,.58),job='You have been asleep for three thousand years. Act very surprised by everything modern.'),
 dict(n='The Expedition',st='team',f=(.45,.42,.8),job='You keep the group moving. Round everyone up when the film is about to start.')]
stock=lambda k:LAPIS
NAME=dict(x=600,y=318,w=420,s=118)
FIELDS=dict(guest=dict(x=540,y=1230,w=760,s=120,f='felt',rot=-1,col=[60,34,8],a='m'),host=dict(x=360,y=1390,w=560,s=80,col=[60,34,8]),day=dict(x=360,y=1510,w=320,s=80,col=[60,34,8]),time=dict(x=780,y=1510,w=200,s=80,col=[60,34,8]))
GSTOCK=[CREAM,(244,232,206)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def pyr(p,x,y,s=1.):
    """a little pyramid, for scores"""
    p.draw(lambda d:d.polygon([(x-24*s,y+18*s),(x,y-22*s),(x+24*s,y+18*s)],outline=255,width=3),INK,1.)
    p.lines([(x,y-22*s,x+6*s,y+18*s)],INK,2)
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
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,150,130),2)
        for q in range(5):pyr(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points carries the dishes back across the desert.','BarlowCondensed-Medium',42,INK,'ls',1480)
GL=[0x13000,0x13050,0x13080,0x130ED,0x13171,0x131CB,0x131F3,0x13216,0x13283,0x132AA,0x132F4,0x1337F,0x133CF,0x1340D,0x13191,0x131A3,0x130C0,0x13153]
gly=lambda i:chr(GL[i%len(GL)])
def door(low):
    p=Page(2480,3508,STONE,7601,low,tex='Paper006',amt=1.5);p.CREDIT=CREDIT;CUT=p.on((112,84,48));HI=(236,214,172)
    def carve(x,y,t,f,s,w=None):
        s=shrink(t,f,s,w) if w else s
        if not p.low:p.text(x+7,y+8,t,f,s,HI,'ms')
        p.text(x,y,t,f,s,CUT,'ms')
    for x in(200,2280):
        for i in range(17):carve(x,300+i*196,gly(i*5+(x>999)*7),'NotoGlyph',150)
        p.lines([(x-130 if x<999 else x-134,80,x-130 if x<999 else x-134,3428),(x+134,80,x+134,3428)],CUT,8)
    carve(1240,440,'DO NOT READ','Cinzel',300,1720);carve(1240,740,'FROM THE BOOK','Cinzel',300,1720)
    p.photo(S('read'),(.05,0,.95,.95),1560,900,1240,1360,-1.4,1.3,border=36,tapes=((-.95,-.96,-38),(.95,-.96,38)))
    p.text(1240,2050,'"No harm ever came from reading a book."','DMSerifDisplay',92,p.on(DARK),'ms',1720);p.hand(1240,2190,'famous last words',size=150,col=BIRO,seed=3,a='m')
    for i in range(9):carve(500+i*185,2440,gly(i*3+2),'NotoGlyph',150)
    p.lines([(380,2510,2100,2510)],CUT,8)
    carve(1240,2760,'Read from the menu','Cinzel',150,1720);carve(1240,2930,'instead','Cinzel',150)
    p.text(1240,3190,'THE MUMMY TONIGHT, WITH DINNER','Oswald',110,p.on(TERRA),'ms',1720,wt=600);p.text(1240,3330,'If the lights go out, it is probably locusts.','BarlowCondensed-Medium',84,p.on(DARK),'ms',1720)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(232,204,148),7603,low,tex='Paper006',amt=1.2,folds=(1170,2340));p.CREDIT=CREDIT;B=p.on((92,58,28))
    if not p.low:n=speck(300,9)[:3508,:2480];p.C*=(1+.05*n)[...,None]
    p.box(110,110,2370,3398,B,10);p.box(140,140,2340,3368,B,4)
    p.text(1240,360,'THE WAY TO HAMUNAPTRA','CinzelDecorative',150,B,'ms',1900);p.text(1240,450,'CITY OF THE DEAD. BRING WATER. BRING MORE WATER','Cinzel',58,B,'ms',1900)
    r=np.random.default_rng(5);t=np.linspace(0,1,200);nile=np.c_[1960+150*np.sin(t*9)+70*np.sin(t*21),620+2300*t]
    for d in(-34,34):path(p,nile+[d,0],p.on(LAPIS),7)
    if not p.low:
        for d in range(-26,28,8):path(p,nile+[d,0],(120,150,180),6)
    p.text(2140,1560,'THE NILE','Cinzel',70,p.on(LAPIS),'mm',rot=-84)
    for _ in range(170):                                  # dunes
        x=r.uniform(220,1680);y=r.uniform(620,2850);s=r.uniform(40,90);p.draw(lambda d:d.arc((x-s,y-s*.42,x+s,y+s*.42),195,335,fill=255,width=4),B,.55)
    def pyr(x,y,s):poly(p,[(x-s,y),(x,y-s*1.15),(x+s,y)],(240,218,170),1.,7,B);poly(p,[(x+s*.28,y),(x,y-s*1.15),(x+s,y)],(196,156,98),1.,7,B)
    pyr(1620,900,120);pyr(1480,930,90);p.text(1540,1020,'GIZA','Cinzel',64,B,'ms')
    p.draw(lambda d:[d.ellipse((1880-q,760-q,1880+q,760+q),outline=255,width=9) for q in(16,34)],p.on(TERRA));p.block(1955,690,2330,800,(236,210,156),6,.9,0);p.text(1960,780,'CAIRO','Cinzel',90,B,'ls',360)
    P=[(1880,800),(1960,1100),(1900,1420),(1990,1760),(1700,1900),(1460,1840),(1240,2060),(1010,2120),(840,2330),(690,2480)];q=np.linspace(0,9,200);Q=np.stack([np.interp(q,range(10),[v[i] for v in P]) for i in(0,1)],1);Q=np.stack([blur(Q[:,i:i+1].astype(np.float32),6)[:,0] for i in(0,1)],1);path(p,Q,p.on(TERRA),14,62)
    for x,y,tx,c in((1800,1230,'boat on fire. swam',BIRO),(1120,2230,'camels. no comment',BIRO),(560,1690,'keep the sun on your left',BIRO)):p.hand(x,y,tx,size=112,col=c,seed=int(x),a='r' if x>1700 else 'l' if x<1500 else 'm',w=900)
    cx,cy=470,900;p.draw(lambda d:[d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=5) for R in(190,176)],B)
    for a in range(8):an=a*np.pi/4;L=170 if a%2==0 else 100;w=.16;poly(p,[(cx+L*np.sin(an),cy-L*np.cos(an)),(cx+30*np.sin(an+w*5),cy-30*np.cos(an+w*5)),(cx,cy),(cx+30*np.sin(an-w*5),cy-30*np.cos(an-w*5))],B,1.,4)
    p.text(cx,cy-206,'N','Cinzel',74,B,'ms',wt=700)
    # the important corner, burnt away
    yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);e=np.hypot((xx-120)/900,(yy-3060)/860)-1+.10*speck(90,7)[:3508,:2480]*.6+.03*speck(22,8)[:3508,:2480]
    if p.low:e2=np.abs(e)<.006;p.C[e<0]=255;p.C[e2]=40
    else:
        p.C*=(1-.93*np.exp(-np.clip(e,0,9)/.05)-.0)[...,None]*1.;p.C*=(1-.35*np.exp(-np.clip(e,0,9)/.16))[...,None];p.C[e<0]=np.array([246,250,252],np.float32)
    p.hand(210,3060,'sorry about the corner.',size=132,seed=4,w=720);p.hand(210,3190,'it was only a candle. J.',size=120,seed=7,w=680)
    p.photo(S('box'),(0,0,1,1),1020,574,1690,2700+0,2.2,1.25,border=28,tapes=((-.9,-1,-26),(.9,-1,28)))
    p.hand(1690,3130,'little box, big trouble',size=130,seed=9,a='m');p.text(1720,3300,'X MARKS THE BIT THAT IS MISSING','Cinzel',62,p.on(TERRA),'ms',1160,wt=700)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    G=p.on(GOLD)
    p.block(60,60,1080,F-60,GOLD,212,1.);p.draw(lambda d:[d.rounded_rectangle((60+j,60+j,1080-j,F-60-j),212-j,outline=255,width=6) for j in(14,30)],(120,78,20))
    p.lines([(1112,70,1112,F-70)],G,30)
    if not p.low:p.lines([(1112,y,1112,y+4) for y in range(90,F-80,40)],(120,78,20),30)
    p.cut(S(c['st']),face(c['f']),340,340,284,F//2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.1));p.draw(lambda d:d.ellipse((284-172,F//2-172,284+172,F//2+172),outline=255,width=9),(120,78,20))
    p.text(500,176,' '.join(gly(k*4+j*3) for j in range(6)),'NotoGlyph',72,DARK,'ls',470);p.lines([(500,346,1000,346)],DARK,4)
    p.block(500,204,1000,340,(250,232,176),8,1.,0);p.text(500,420,c['n'].upper(),'Cinzel',62,DARK,'ls',480,wt=700)
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.text(60,110,'Your curse','CinzelDecorative',76,p.on(LAPIS),'ls',700);p.text(1120,110,c['n'],'Cinzel',48,INK,'rs',380,wt=700);p.lines([(60,140,1120,140)],p.on(GOLD),8);job(p,c,60,180,1060,62,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Lifted at dessert. Tell nobody.','BarlowCondensed-Medium',48,p.on(TERRA),'ls',1060)
def invite(k):
    p=Page(IW,IH,GOLD,7640+k,tex='Paper006',amt=1.1);p.CREDIT=SHORT;D=(92,56,10)
    if not p.low:yy,xx=np.mgrid[0:IH,0:IW].astype(np.float32);p.C*=(1.06-.22*np.hypot((xx-540)/760,(yy-900)/1300)**2)[...,None]
    p.box(36,36,1044,1884,D,12,20);p.box(150,150,930,1770,D,6,8)
    for i in range(9):
        for x in(93,987):p.text(x,250+i*190,gly(i*2+k+(x>500)*5),'NotoGlyph',72,D,'ms')
    for i in range(7):
        for y in(120,1850):p.text(198+i*114,y-6,gly(i*3+k+(y>500)*4),'NotoGlyph',64,D,'ms')
    p.text(540,280,'THE GOLDEN BOOK','CinzelDecorative',78,D,'ms',720);p.text(540,350,'OPENS WITH DINNER','Cinzel',46,D,'ms',720,wt=700)
    import math;P=[(540+(340 if i%2==0 else 290)*math.sin(i*math.pi/8),708-(340 if i%2==0 else 290)*math.cos(i*math.pi/8)) for i in range(16)];poly(p,P,(196,140,36),1.,7,D)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f'][:2]+(min(1,CAST[k]['f'][2]*1.1),)),500,500,540,708,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,CAST[k].get('g',1.1));p.draw(lambda d:d.ellipse((288,456,792,960),outline=255,width=10),D)
    p.text(540,1098,'READ ALOUD BY','Cinzel',38,D,'ms',wt=700);p.lines([(210,1262,870,1262)],D,4)
    for y,s in((1390,'HOST'),(1510,'WHEN')):p.text(180,y,s,'Cinzel',44,D,'ls',wt=700);p.lines([(350,y+18,900,y+18)],D,4)
    p.text(540,1624,'With '+the(CAST[k]['n'])+'. The Mummy, after dinner','DMSerifDisplay',48,D,'ms',720);p.text(540,1700,'Please do not say the last word','DMSerifDisplay',44,D,'ms',720);p.text(910,1752,SHORT,'CourierPrime-Regular',17,D,'rs');return p
TABLE=(44,30,18);ORDER="falafel|dates|baba ghanoush|lamb and rice|koshari|honey pastries|hibiscus cooler"
META={'host':'the librarian who really should have known better','door':('Door sign: the carved stone','A carved museum stone with hieroglyphs that says do not read from the book, read from the menu instead'),'show':('The map with the corner missing','An old map from Cairo to Hamunaptra with the route in red and the most important corner burnt off, with an apology from Jonathan'),'place':('Gold cartouche place cards','Six gold cartouches with the photo and a line of hieroglyphs, and a curse on the back'),'game':('Hide the scarab','Hide a coin under one of three cups, shuffle, and see who finds it, then pyramids for the food'),'whole':'The Mummy kit laid out flat: a carved stone door sign, the burnt map to Hamunaptra, gold cartouche place cards, a hide the scarab game card and the golden book invite','inside':['The carved stone for the door','The map with the corner missing','A gold cartouche and a curse for each guest','A hide the scarab card for the table',"The golden book for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
