"""Aladdin (1992). A street kid in Agrabah finds a magic lamp with a genie inside who grants him three wishes.
Showpiece: the Genie's three wishes, with the small print. Door: the cave, touch nothing but the lamp. Place: little flying rugs with tassels. Game: carpet ride, a memory chain of everything you saw from the magic carpet. Invite: the palace window, the Sultan will see you now."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Aladdin (1992)";KEY='aladdin-1992';PRE='al'
STILLS={'aladdin':(20,),'jasmine':(22,),'genie':(30,),'jafar':(21,),'sultan':(36,),'carpet':(34,),'lamp':(35,),'hug':(32,),'palace':(6,)
}
CREDIT="Aladdin (1992), Walt Disney Pictures. Still via TMDB.";SHORT='Aladdin (1992). Still via TMDB.'
INK=(30,20,40);GOLD=(226,170,50);PLUM=(110,40,110);TEAL=(30,130,150);CREAM=(248,240,224);DARK=(36,20,56)
S=lambda i:f'al-{i}'
NIGHT=(34,28,92);VIO=(92,44,130);PARCH=(242,224,182);SAND=(236,196,120);DGOLD=(150,100,20);SMOKE=(60,130,196);RUBY=(176,36,60)
RUG=((104,40,120),(24,110,130),(40,60,150),(130,30,50),(20,104,80),(150,70,30))
stock=lambda k:RUG[k]
NAME=dict(x=560,y=262,w=470,s=112)
FIELDS=dict(guest=dict(x=540,y=640,w=720,s=128,f='felt',rot=-1,col=[92,30,110],a='m'),host=dict(x=440,y=1452,w=460,s=88,col=[34,28,92]),day=dict(x=440,y=1560,w=280,s=88,col=[34,28,92]),time=dict(x=740,y=1560,w=170,s=88,col=[34,28,92]))
CAST=[dict(n='Aladdin',st='aladdin',f=(.43,.44,.86),job='You are quick on your feet. Be the first to offer to fetch anything from the kitchen.'),
 dict(n='Jasmine',st='jasmine',f=(.37,.48,.74),job='You make your own choices. Pick which dish everyone tries next.'),
 dict(n='Genie',st='genie',f=(.49,.52,.62),g=1.2,job='You are the life of the party. Grant one small wish at the table tonight, like topping up a drink.'),
 dict(n='Jafar',st='jafar',f=(.36,.37,.72),job='You love a scheme. Try to swap your plate for a bigger one without anyone noticing.'),
 dict(n='The Sultan',st='sultan',f=(.58,.37,.74),fi=(.6,.35,.56),job='You love a treat. Declare one dish the royal favourite of the night.'),
 dict(n='The Carpet',st='carpet',f=(.51,.5,.98),job='You never speak, only point. Communicate one thing tonight with gestures only.')]
GSTOCK=[CREAM,(240,230,214)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def lamp(p,x,y,s=1.):
    """a little oil lamp, for scores"""
    p.draw(lambda d:d.chord((x-22*s,y-10*s,x+14*s,y+18*s),0,180,outline=255,width=3),INK,1.)
    p.lines([(x-22*s,y+4*s,x+14*s,y+4*s),(x+14*s,y+4*s,x+30*s,y-6*s),(x-22*s,y+4*s,x-30*s,y-4*s),(x-8*s,y+18*s,x-8*s,y+24*s),(x-16*s,y+24*s,x,y+24*s)],INK,3)
    p.draw(lambda d:d.ellipse((x-10*s,y-14*s,x-2*s,y-6*s),outline=255,width=2),INK,1.)
SEEN=['A camel','A palace','A tiger','A monkey','A market stall','A rooftop','A sand dune','A parrot','A gold coin','A shooting star']
def card(p,n):
    c1=(PLUM,TEAL)[n];c2=(TEAL,PLUM)[n]
    p.text(90,240,'Carpet ride','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'REMEMBER EVERYTHING YOU SAW','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The first person says: on my carpet ride I saw a camel. The next person repeats the whole list in order and adds one more thing. Keep going round the table. Forget something or get the order wrong and you are out. Last one flying wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'IDEAS FROM THE SKY','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(SEEN):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'LONGEST LIST','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'LAMPS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(170,156,150),2)
        for q in range(5):lamp(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'First one out does the dishes. No wishes allowed.','BarlowCondensed-Medium',42,INK,'ls',1480)
def lattice(p,x0,y0,x1,y1,s,col,w=4):
    """an eight point star screen, the sort cut into a palace window"""
    q=s*.29
    def f(d):
        for j,y in enumerate(np.arange(y0+s/2,y1+s/2,s)):
            for x in np.arange(x0+s/2,x1+s/2,s):
                r=s*.36;P=[]
                for i in range(16):a=np.pi*i/8;R=r if i%2==0 else r*.72;P.append((x+R*np.cos(a),y+R*np.sin(a)))
                d.line(P+P[:1],fill=255,width=w)
                for a in(0,np.pi/2,np.pi,3*np.pi/2):d.line((x+r*np.cos(a),y+r*np.sin(a),x+s/2*np.cos(a),y+s/2*np.sin(a)),fill=255,width=w)
    p.draw(f,col,.8)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else NIGHT,4501,low,amt=.6);p.CREDIT=CREDIT
    lattice(p,40,40,2440,3468,240,p.on((64,54,140),(200,200,200)),5)
    G=p.on(GOLD);poly(p,ogee(1900,2130,290,130),SAND if not low else WHITE,1.,10,G);wipe(p,360,900,2120,2260)
    poly(p,ogee(1780,2030,350,220),(120,70,20),1.,8,G)
    p.cut(S('lamp'),(.17,0,.84,1),1680,1940,1240,1260,lambda d,w,h:d.polygon(ogee(w,h),fill=255),0,1.05,credit=False)
    p.text(2060,2222,SHORT,'CourierPrime-Regular',20,(230,230,240),'rs') if not low else None
    p.block(0,2360,2480,3508,(24,18,66),0,1.,0);wipe(p,0,2360,2480,3508);p.lines([(0,2366,2480,2366),(0,2384,2480,2384)],G,6)
    p.text(1240,2690,'TOUCH NOTHING','CinzelDecorative',270,G,'ms',2200)
    p.text(1240,2880,'but the lamp.','CinzelDecorative',190,p.on(CREAM),'ms',1700)
    p.text(1240,3060,'The bread is also fine. We paid for ours.','BarlowCondensed-Medium',112,p.on(CREAM),'ms',2100)
    p.lines([(700,3130,1780,3130)],G,5)
    p.text(1240,3310,'ALADDIN TONIGHT, WITH DINNER','CinzelDecorative',116,G,'ms',2200)
    p.text(2440,3470,CREDIT,'CourierPrime-Regular',20,p.on(CREAM),'rs')
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else PARCH,4503,low,amt=1.1,tex='Paper006',folds=(1190,2330));p.CREDIT=CREDIT
    if not low:smudge(p,120,1700,520,3600,(150,96,30),4,.35);smudge(p,2380,1700,480,3600,(150,96,30),7,.35)
    for y in(0,3388):
        p.block(0,y,2480,y+120,VIO,0,1.,5)
        for x in(0,2380):p.block(x,y,x+100,y+120,GOLD,0,1.,5)
    for y in(150,3340):p.lines([(120,y,2360,y),(120,y+16,2360,y+16)],p.on(DGOLD),5)
    p.text(1240,430,'Three wishes','CinzelDecorative',270,p.on(VIO),'ms',2160);p.text(1240,540,'TERMS, CONDITIONS AND ALL THE SMALL PRINT','Oswald',72,INK,'ms',2100,wt=600,sp=3)
    p.text(1240,640,'Good for one lamp, one owner, one rub. Three wishes only.','DMSerifDisplay',72,INK,'ms',2100)
    W=(('ONE','make me a prince','with elephants','GRANTED'),('TWO','fished out of the sea','he nodded, sort of','GRANTED'),('THREE','set the Genie free','he promised','KEPT'))
    for i,(n,a,b,s) in enumerate(W):
        y=740+i*390;p.block(130,y,1440,y+340,(250,238,208),0,.8,0);p.box(130,y,1440,y+340,p.on(DGOLD),5);p.block(130,y,430,y+340,VIO,0,1.,4);p.text(280,y+205,n,'CinzelDecorative',96,p.on(GOLD),'ms',270)
        p.hand(470,y+140,a,size=140,col=(34,28,92),seed=i,w=930);p.hand(470,y+260,b,size=96,col=(34,28,92),seed=i+4,w=560);p.stamp(s,1240,y+262,-6,82,RUBY)
    p.photo(S('genie'),(.03,.07,.76,1),800,600,1945,1070,2.4,1.3,border=26,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.photo(S('hug'),(0,0,1,1),760,440,1945,1730,-2,1.0,border=26,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.block(130,1990,1440,2840,(46,34,110),0,1.,8);p.text(785,2130,'NOT ON THE LIST','CinzelDecorative',112,p.on(GOLD),'ms',1200)
    for i,t in enumerate(('Wishing anyone dead.','Making anyone fall in love.','Bringing anyone back. It is not pretty.','Wishing for more wishes. Nice try.')):
        y=2290+i*140;p.draw(lambda d,y=y:star(d,220,y-26,34,4,.3),p.on(GOLD));p.text(290,y,t,'BarlowCondensed-Bold',86,p.on(CREAM),'ls',1090)
    p.photo(S('palace'),(0,0,1,1),740,416,1945,2330,1.6,1.05,border=26,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.text(1945,2690,'YOUR WISH TONIGHT','CinzelDecorative',66,p.on(VIO),'ms',820);p.lines([(1550,2820,2340,2820)],p.on(DGOLD),5)
    p.block(130,2930,2350,3270,RUBY,0,1.);p.text(1240,3060,'"Phenomenal cosmic powers!','CinzelDecorative',118,p.on(GOLD),'ms',2080);p.text(1240,3200,'Itty bitty living space!"','CinzelDecorative',92,p.on(CREAM),'ms',1900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    G=p.on((238,190,84));C=p.on(CREAM);D=tuple(int(v*.62) for v in RUG[k])
    p.block(0,0,74,F,CREAM,0,1.,0);p.block(CW-74,0,CW,F,CREAM,0,1.,0)
    p.lines([(8,y,66,y+(3 if (y//12)%2 else -3)) for y in range(8,F,12)]+[(CW-66,y,CW-8,y+(3 if (y//12)%2 else -3)) for y in range(8,F,12)],p.on((206,150,50)),5)
    p.box(92,18,CW-92,F-18,G,8);p.box(112,38,CW-112,F-38,G,3)
    Z=lambda y,s:[(x,y+(s if (i%2) else 0)) for i,x in enumerate(range(124,CW-110,28))]
    for y in(46,F-66):path(p,Z(y,20),G,5)
    p.draw(lambda d:d.regular_polygon((330,F//2,196),8,rotation=22,fill=255) if not p.low else d.regular_polygon((330,F//2,196),8,rotation=22,outline=255,width=6),D if not p.low else INK,1.)
    p.cut(S(c['st']),face(c['f'],1.),344,344,330,F//2,lambda d,w,h:d.regular_polygon((w/2,h/2,w*.54),8,rotation=22,fill=255),0,c.get('g',1.12))
    p.draw(lambda d:d.regular_polygon((330,F//2,186),8,rotation=22,outline=255,width=8),G)
    p.block(540,130,1050,310,CREAM,0,1.);p.box(540,130,1050,310,G,6)
    p.text(795,392,c['n'],'CinzelDecorative',62,C,'ms',490);p.text(795,446,'CLEARED FOR TAKE OFF','BarlowCondensed-Bold',38,G,'ms',480)
    p.text(CW-126,F-74,SHORT,'CourierPrime-Regular',14,C,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,NIGHT,0,1.,0);r=np.random.default_rng(k+3)
    if not p.low:p.draw(lambda d:[d.ellipse((x,y,x+q,y+q),fill=255) for x,y,q in zip(r.integers(10,CW,46),r.integers(8,F,46),r.integers(2,7,46))],(130,120,200),.8)
    p.block(40,40,CW-40,F-40,CREAM,0,1.,4);p.text(80,140,'Your wish tonight','CinzelDecorative',62,p.on(VIO),'ls',640);p.text(CW-80,140,c['n'],'BarlowCondensed-Bold',46,INK,'rs',340);p.lines([(80,168,CW-80,168)],p.on(DGOLD),5);job(p,c,80,204,1010,58,'BarlowCondensed-Medium',lead=1.24);p.text(80,470,'Lamp secret. Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(RUBY),'ls',1000)
def invite(k):
    p=Page(IW,IH,NIGHT,4540+k,amt=.4);p.CREDIT=SHORT;lattice(p,0,0,IW,IH,180,(62,52,136),4)
    poly(p,ogee(1000,1840,40,40,.3),GOLD);poly(p,ogee(960,1800,60,68,.3),(250,240,214))
    p.text(540,390,'THE PALACE','CinzelDecorative',74,VIO,'ms',520);p.text(540,480,'SUITOR NUMBER '+str(12+k),'Oswald',52,DGOLD,'ms',700,wt=600,sp=4)
    p.lines([(200,672,880,672)],DGOLD,4);p.text(540,756,'the Sultan will see you now','DMSerifDisplay',62,INK,'ms',800)
    p.cut(S(CAST[k]['st']),face(CAST[k].get('fi',CAST[k]['f']),1.4),760,540,540,1064,lambda d,w,h:d.rounded_rectangle((0,0,w,h),0,fill=255),0,CAST[k].get('g',1.08),credit=True);p.box(160,794,920,1334,GOLD,10)
    for y,s in((1450,'HOST'),(1558,'WHEN')):p.text(130,y,s,'CinzelDecorative',58,VIO,'ls',270);p.lines([(430,y+18,950,y+18)],DGOLD,4)
    p.text(540,1694,'ALADDIN, AFTER DINNER','CinzelDecorative',56,VIO,'ms',840);p.text(540,1776,'Carpets land out the front. Elephants round the side.','BarlowCondensed-Medium',48,INK,'ms',840);return p
TABLE=(48,26,66);ORDER="flatbread|hummus and baba|dates|palace chicken|lamb kofta|baklava|mint lemonade";ORDER="flatbread|hummus and baba|dates|palace chicken|lamb kofta|baklava|mint lemonade"
META={'host':'the Sultan of Agrabah','door':('Door sign: touch nothing but the lamp','Aladdin reaching for the lamp from the film, inside a pointed palace arch on a night blue star screen. The bread is also fine.'),'show':('The three wishes','The Genie\'s wishes with the small print: what was asked for, what was granted and what is not on the list, with a line for your own'),'place':('Flying rug place cards','Six little rugs with tassels, the photo in the middle of the weave and a secret wish on the back'),'game':('Carpet ride','A memory chain of everything you saw from the magic carpet, then lamps for the food'),'whole':'The Aladdin kit laid out flat: a touch nothing but the lamp door sign, the three wishes, flying rug place cards, a carpet ride game card and a palace window invite','inside':['A touch nothing but the lamp sign for the door','The three wishes, small print and all','A flying rug and a secret wish for each guest','A carpet ride card for the table',"A palace window for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
