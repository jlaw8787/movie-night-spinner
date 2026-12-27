"""Big (1988). A kid makes a wish at a fortune telling machine, wakes up a grown man, and gets a job testing toys in New York.
Showpiece: the Zoltar fortune card. Door: the toy company door. Place: a toy shop price tag. Game: wishes, guess who wrote each one. Invite: a carnival prize tag."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Big (1988)";KEY='big-1988';PRE='bg'
STILLS={
 'josh':(14,),
 'young':(20,),
 'billy':(30,),
 'piano':(15,),
 'mac':(31,),
 'zoltar':(5,),
 'card':(25,),
 'boardwalk':(12,),
 'night':(22,),
 'coin':(9,),
 'lights':(4,)
}
CREDIT="Big (1988), 20th Century Fox. Still via TMDB.";SHORT='Big (1988). Still via TMDB.'
INK=(30,24,26);ZRED=(150,28,38);GOLD=(214,164,62);TEAL=(30,112,112);NIGHT=(20,24,52);CREAM=(250,244,228);MANILA=(232,204,146);CORN=(240,200,70);LEAF=(110,150,60)
S=lambda i:f'bg-{i}'
CAST=[dict(n='Josh Baskin',st='josh',crop=(0.44,0.02,0.64,0.4),g=1.0,job='You are a kid in a grown-up\'s body. Eat any small food like corn on the cob. If anyone talks about work, ask them what is fun about it.'),
 dict(n='Young Josh',st='young',crop=(0.56,0.08,0.82,0.5),g=1.0,job='You got turned away from a ride for being too short. Make one wish out loud tonight. Then look worried about it for the rest of dinner.'),
 dict(n='Billy Kopecki',st='billy',crop=(0.62,0.3,0.92,0.82),g=1.0,job='You are the best friend and the only one who knows the secret. Keep it. When anyone loses something tonight, you are the one who finds out where it went.'),
 dict(n='Mr. MacMillan',st='mac',crop=(0.18,0.08,0.35,0.4),g=1.0,job='You own the toy company. Ask a guest which toy they would buy, then hire them on the spot. Play a duet on anything, even the table.'),
 dict(n='Zoltar',st='zoltar',crop=(0.38,0.18,0.7,0.6),g=1.0,job='You are a fortune telling machine. Say nothing at all during the first course. When someone finally asks you something, grant it, slowly.'),
 dict(n='The Big Piano',st='piano',crop=(0.15,0.72,0.85,0.98),g=1.0,job='You are the giant piano in the toy shop. Every time someone stands up, play a note out loud. Join in on any duet you hear.')]
stock=lambda k:(252,250,244)
NAME=dict(x=510,y=320,w=420,s=100)
GSTOCK=[CREAM,(246,240,236)]
DISH=dict(x=190,y=(1810,1895),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1240,w=620,s=100,f='felt',rot=-1,col=[30,24,26],a='m'),host=dict(x=330,y=1440,w=560,s=74),day=dict(x=330,y=1550,w=330,s=74),time=dict(x=790,y=1550,w=200,s=74))
def corn(p,x,y,s=1.,fill=True):
    """a baby corn: a little cob with a leaf"""
    w,h=26*s,70*s
    p.draw(lambda d:d.polygon([(x-6*s,y+h*.5),(x-34*s,y-h*.1),(x-14*s,y+h*.2)],fill=255),p.on(LEAF,TONER))
    if fill and not p.low:p.draw(lambda d:d.ellipse((x-w/2,y-h/2,x+w/2,y+h/2),fill=255),CORN,1.)
    p.draw(lambda d:[d.ellipse((x-w/2,y-h/2,x+w/2,y+h/2),outline=255,width=max(3,int(4*s)))]+[d.point((x+a*w*.22,y+b*h*.1),fill=255) for a in(-1,0,1) for b in range(-3,4)],p.on((150,110,30),TONER))
def bulbs(p,x0,y0,x1,y1,step=70,r=14):
    P=[(x,y0) for x in np.arange(x0,x1+1,step)]+[(x,y1) for x in np.arange(x0,x1+1,step)]+[(x0,y) for y in np.arange(y0+step,y1,step)]+[(x1,y) for y in np.arange(y0+step,y1,step)]
    p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),fill=255) for x,y in P],p.on((252,226,140),TONER))
def door(low):
    p=Page(2480,3508,CREAM,611,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    C=[(200,50,50),(40,110,180),(230,170,40),(60,140,80)]
    for i,ch in enumerate('TOYS'):
        x=380+i*440;y=200;p.block(x,y,x+400,y+400,C[i],16);p.box(x+20,y+20,x+380,y+380,p.on(CREAM,TONER),6,10);p.text(x+200,y+330,ch,'Rye',300,p.on(CREAM,TONER),'ms')
    p.text(1240,800,'MacMILLAN TOY COMPANY','Rye',120,ZRED,'ms',2100)
    p.text(1240,920,'PRODUCT TESTING IN PROGRESS. PLEASE PLAY QUIETLY.','BarlowCondensed-Bold',78,INK,'ms',2000)
    p.photo(S('piano'),(.0,.0,1,1),1800,1012,1240,1630,-1.2,1.05,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Grown-ups welcome, if they can still play.','Shoes off for the piano.','Tonight\'s menu has been tested on a kid.','Batteries not included.')):p.text(1240,2440+i*150,t,'DMSerifDisplay',96,INK,'ms',2100)
    p.lines([(300,3100,2180,3100)],GOLD,6)
    p.text(1240,3300,'BIG TONIGHT, WITH DINNER','Rye',120,ZRED,'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,ZRED if not low else (250,250,250),613,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    if not p.low:
        for y in range(0,3508,180):p.draw(lambda d,y=y:[star(d,x+(90 if y//180%2 else 0),y+90,26,4,.3) for x in range(0,2600,180)],(176,46,54),1.)
    def fc(q):
        q.box(40,40,1860,1460,q.on(GOLD,TONER),10,10);q.box(76,76,1824,1424,q.on(GOLD,TONER),3,6)
        for x,y in((130,130),(1770,130),(130,1370),(1770,1370)):q.draw(lambda d,x=x,y=y:star(d,x,y,46,4,.28),q.on(GOLD,TONER))
        q.text(950,290,'ZOLTAR SPEAKS','Rye',150,ZRED,'ms',1500,sp=6)
        q.draw(lambda d:[d.ellipse((860,340,960,440),fill=255),d.ellipse((890,330,990,430),fill=0)],q.on(GOLD,TONER))
        q.draw(lambda d:star(d,1010,390,30,5,.4),q.on(GOLD,TONER))
        q.text(950,720,'Your Wish is Granted','Rye',150,INK,'ms',1600)
        q.lines([(420,820,1480,820)],q.on(GOLD,TONER),4)
        for i,t in enumerate(('One wish per coin. No refunds.','Please do not wish for more wishes.','Keep this card. Wishes cannot be exchanged.')):q.text(950,950+i*92,t,'DMSerifDisplay',62,INK,'ms',1560)
        q.text(950,1330,'THE GREAT ZOLTAR. MAKE YOUR WISH.','BarlowCondensed-Bold',52,ZRED,'ms',1500,sp=4)
    p.slip(1240,980,1900,1500,-1.5,CREAM,fc,61)
    p.photo(S('zoltar'),(.0,.1,1,.9),700,700,560,2400,-4,1.1,border=22,tapes=((0,-1,90),))
    p.photo(S('night'),(.0,.0,1,1),1200,675,1660,2280,3,1.05,border=22,tapes=((-.9,-1,-30),(.9,-1,30)))
    def note(q):
        q.lines([(40,y,1160,y) for y in range(130,560,100)],q.on((150,180,210),(200,200,200)),2)
        q.hand(70,115,'josh. read this.',size=80,col=BIRO,seed=1,w=1000)
        q.hand(70,215,'the machine was not even plugged in.',size=76,col=BIRO,seed=2,w=1060)
        q.hand(70,315,'we have to find it. it moved.',size=76,col=BIRO,seed=3,w=1060)
        q.hand(70,415,'try the boardwalk.  billy',size=76,col=BIRO,seed=4,w=1060)
    p.slip(1660,3010,1200,560,-2.5,(250,250,246),note,63)
    p.photo(S('card'),(.25,.15,.8,.75),560,420,600,3050,5,1.05,border=18,tapes=((0,-1,80),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    T=[(160,70),(1130,70),(1130,475),(160,475),(60,375),(60,170)]
    if not p.low:p.draw(lambda d:d.polygon(T,fill=255),MANILA,1.)
    p.draw(lambda d:d.line(T+T[:1],fill=255,width=5),p.on((150,120,70),TONER))
    p.draw(lambda d:d.ellipse((128-40,272-40,128+40,272+40),fill=255),p.on((246,236,214),(250,250,250)))
    p.draw(lambda d:d.ellipse((128-40,272-40,128+40,272+40),outline=255,width=5),p.on((150,120,70),TONER))
    p.draw(lambda d:d.ellipse((128-16,272-16,128+16,272+16),fill=255),(120,120,120))
    p.strike([(128,272),(80,220),(30,190),(0,180)],p.on((200,40,40),TONER),6)
    p.photo(S(c['st']),c['crop'],250,250,350,272,-2,c['g'],border=10,credit=False)
    p.text(510,150,'MacMILLAN TOYS','Rye',44,ZRED,'ls',380)
    p.lines([(510,345,940,345)],INK,3)
    p.text(510,410,'ITEM '+str(k+1)+'. '+c['n'].upper(),'BarlowCondensed-Bold',38,INK,'ls',430)
    if not p.low:p.draw(lambda d:d.ellipse((960,110,1110,260),fill=255),(206,40,46),1.)
    p.draw(lambda d:d.ellipse((960,110,1110,260),outline=255,width=5),p.on((140,20,30),TONER))
    p.text(1035,205,'25c','Rye',62,p.on(CREAM,TONER),'ms')
    p.text(1035,440,'ONE ONLY','BarlowCondensed-Bold',30,INK,'ms')
def back(p,k,c):
    p.text(60,125,'Instructions for play','Rye',58,ZRED,'ls',700);p.text(CW-60,118,c['n'],'BarlowCondensed-Bold',42,INK,'rs',360)
    p.lines([(60,152,CW-60,152)],INK,4)
    job(p,c,60,228,1060,48,'DMSerifDisplay');p.text(60,508,'Keep it secret. Batteries not included.','BarlowCondensed-Bold',34,TEAL,'ls',1060)
def card(p,n):
    c1=(ZRED,TEAL)[n]
    p.block(90,60,1570,330,c1 if not p.low else c1,18);bulbs(p,120,90,1540,300,71,14)
    p.text(830,250,'WISHES','Rye',170,p.on(GOLD,TONER),'ms',1200,sp=14)
    p.text(90,420,'THE WHOLE TABLE PLAYS. ONE WISH EACH. NO WISHING FOR MORE WISHES','BarlowCondensed-Bold',42,c1,'ls',1480)
    p.para(90,490,'Cut off a wish slip at the bottom. Write one wish, keep it secret, fold it and drop it in a bowl. The host reads them out one at a time, and everyone writes down whose wish they think it is. A point for each right guess. If nobody guesses yours, you get two.','DMSerifDisplay',44,1480,INK,1.3)
    y0=860;p.text(90,y0,'WISH','BarlowCondensed-Bold',38,c1,'ls');p.text(260,y0,'WHOSE WISH IS IT?','BarlowCondensed-Bold',38,c1,'ls');p.text(1570,y0,'RIGHT?','BarlowCondensed-Bold',38,c1,'rs')
    for i in range(8):
        y=y0+90+i*84;p.text(120,y,str(i+1),'Rye',50,INK,'ms');p.lines([(260,y+6,1360,y+6)],INK,3);p.box(1470,y-50,1550,y+14,INK,4,6)
    yt,yb=1650,1960;R=36
    if not p.low:p.draw(lambda d:d.rounded_rectangle((90,yt,1570,yb),14,fill=255),(250,226,150),1.)
    p.draw(lambda d:d.rounded_rectangle((90,yt,1570,yb),14,outline=255,width=5),INK)
    if not p.low:
        for x in(90,1570):p.draw(lambda d,x=x:d.ellipse((x-R,(yt+yb)/2-R,x+R,(yt+yb)/2+R),fill=255),GSTOCK[n],1.)
    p.lines([(150,yt+18,150,yb-18),(1510,yt+18,1510,yb-18)],INK,2)
    p.text(190,yt+80,'ADMIT ONE. BABY CORN FOR THE FOOD, OUT OF FIVE','BarlowCondensed-Bold',38,c1,'ls',1280)
    for i in(0,1):
        for q in range(5):corn(p,900+q*125,DISH['y'][i]-14,.95)
    L=[(x,2030,x+18,2030) for x in range(60,GW-60,34)];p.lines(L,(110,110,110),3);p.lines([(830,y,830,y+18) for y in range(2030,GH-40,34)],(110,110,110),3)
    p.text(80,2015,'cut here','BarlowCondensed-Medium',30,(110,110,110),'ls')
    for k in(0,1):
        x=110+k*760;p.text(x,2120,'I wish','Rye',56,ZRED,'ls');p.lines([(x+200,2124,x+680,2124),(x,2220,x+680,2220),(x,2316,x+680,2316)],INK,3)
IST=['zoltar','piano','card','young','boardwalk','lights'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['bring a coin for the machine','shoes off for the piano','your wish is granted','come as you are, any size','meet by the boardwalk','the rides close at dinner']
def invite(k):
    p=Page(IW,IH,NIGHT,640+k,tex='Paper001',amt=.25);p.CREDIT=SHORT
    xs=np.linspace(-20,1100,18);ys=60+40*np.sin(np.linspace(0,np.pi,18))
    p.lines([(xs[i],ys[i],xs[i+1],ys[i+1]) for i in range(17)],(60,60,70),3)
    for i,(x,y) in enumerate(zip(xs,ys)):p.draw(lambda d,x=x,y=y:d.ellipse((x-12,y+4,x+12,y+30),fill=255),((252,226,140),(230,80,70),(120,200,230))[i%3],1.)
    p.strike([(540,150),(520,110),(560,60),(540,0)],(230,230,230),5)
    p.block(110,170,970,1840,CREAM,40);p.box(140,200,940,1810,ZRED,6,28)
    p.draw(lambda d:d.ellipse((540-30,230,540+30,290),fill=255),NIGHT);p.draw(lambda d:d.ellipse((540-44,216,540+44,304),outline=255,width=6),GOLD)
    p.text(540,450,'PRIZE','Rye',150,ZRED,'ms',720,sp=10)
    p.text(540,520,'CARNIVAL PRIZE. EVERY TICKET A WINNER','BarlowCondensed-Bold',36,TEAL,'ms',720)
    p.photo(S(IST[k]),ICR[k],660,371,540,780,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,1040,'You have won one dinner and a film.','DMSerifDisplay',42,INK,'ms',740)
    p.hand(540,1130,INT[k],'WaitingfortheSunrise',48,PENCIL,.5,k,720,'m')
    p.lines([(230,1260,850,1260)],INK,3)
    p.text(540,1330,'WON AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',38,ZRED,'ms',720)
    for y,s in((1440,'HOST'),(1550,'WHEN')):p.text(180,y,s,'BarlowCondensed-Bold',32,INK,'ls',140);p.lines([(320,y+16,890,y+16)],INK,3)
    p.text(540,1700,'Prize must be claimed in person.','DMSerifDisplay',36,TEAL,'ms',740)
    return p
TABLE=(110,22,30);ORDER='baby corn|caviar|egg cream|cookie|hot dog|crab'
META={'host':'the kid in the grown-up\'s suit','door':('Door sign: the toy company','The MacMillan Toy Company door, in toy blocks: product testing in progress, shoes off for the piano, batteries not included. Big tonight.'),'show':('The Zoltar fortune card','Zoltar\'s fortune card, your wish is granted, with the machine, the boardwalk at night and a note from Billy: the machine was not even plugged in'),'place':('Toy shop price tag place cards with a secret job','Six toy shop price tags, 25c each, with a photo and a secret job on the back'),'game':('Wishes','Everyone writes a wish and the table guesses whose it is, with wish slips to cut off, then baby corn for the food'),'whole':'The Big kit laid out flat: the toy company door sign, Zoltar\'s fortune card, toy shop price tag place cards, a wishes card and a carnival prize tag invite','inside':['A toy company sign for the door','Zoltar\'s fortune card','A toy shop price tag and a secret job for each guest','A wishes card with wish slips for every two guests','A carnival prize tag invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
