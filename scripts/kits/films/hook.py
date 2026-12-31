"""Hook (1991). A grown-up Peter Pan returns to Neverland to rescue his children from Captain Hook.
Showpiece: a page of the captain's log. Door: island rules on a plank. Place: brass porthole map scraps. Game: imaginary feast. Invite: a message in a bottle."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Hook (1991)";KEY='hook-1991';PRE='hok'
STILLS={'peter':(20,),'hook':(11,),'tink':(2,),'smee':(12,),'rufio':(6,),'wendy':(22,),'island':(23,),'crew':(24,),'ship':(4,)
}
CREDIT="Hook (1991), TriStar Pictures. Still via TMDB.";SHORT='Hook (1991). Still via TMDB.'
INK=(36,28,24);GOLD=(214,164,52);RED=(160,30,36);SEA=(20,58,66);PARCH=(236,220,182);BRASS=(176,132,58)
S=lambda i:f'hok-{i}'
CAST=[dict(n='Peter',st='peter',f=(.5,.26,.36),job='You forgot how to play. Spend dinner remembering. Start one silly game before dessert.'),
 dict(n='Captain Hook',st='hook',f=(.8,.42,.75),job='You are the grandest person at the table. Demand to be served first, very politely.'),
 dict(n='Tinkerbell',st='tink',f=(.5,.3,.5),job='You keep everyone believing. Clap loudly whenever someone looks bored.'),
 dict(n='Smee',st='smee',f=(.33,.5,.72),job='You look after the captain. Top up drinks before anyone asks.'),
 dict(n='Rufio',st='rufio',f=(.18,.5,.8),job='You lead the Lost Boys. Challenge someone to a staring contest over the food.'),
 dict(n='Granny Wendy',st='wendy',f=(.45,.45,.8),job='You tell the stories. Tuck everyone in with a short bedtime tale after dinner.')]
stock=lambda k:((236,220,182),(228,210,170),(240,226,192),(232,214,176),(226,206,166),(238,222,186))[k]
NAME=dict(x=660,y=330,w=470,s=118)
GSTOCK=[PARCH,(230,214,178)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1150,w=700,s=110,f='felt',rot=-2,col=[36,28,24],a='m'),host=dict(x=380,y=1440,w=560,s=74),day=dict(x=380,y=1560,w=320,s=74),time=dict(x=800,y=1560,w=180,s=74))
def skull(p,x,y,s=1.):
    """a small skull and crossbones, for scores"""
    p.draw(lambda d:(d.ellipse((x-14*s,y-18*s,x+14*s,y+8*s),outline=255,width=3),d.line((x-20*s,y+4*s,x+20*s,y+20*s),fill=255,width=3),d.line((x+20*s,y+4*s,x-20*s,y+20*s),fill=255,width=3)),INK,1.)
def porthole(p,i,f,r,cx,cy):
    if not p.low:p.draw(lambda d:d.ellipse((cx-r-34,cy-r-34,cx+r+34,cy+r+34),fill=255),BRASS,1.)
    p.cut(S(i),face(f),2*r,2*r,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.draw(lambda d:d.ellipse((cx-r-34,cy-r-34,cx+r+34,cy+r+34),outline=255,width=8),INK,1.)
    p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=6),INK,1.)
    for k in range(8):
        a=k*np.pi/4;bx,by=cx+(r+17)*np.cos(a),cy+(r+17)*np.sin(a);p.draw(lambda d:d.ellipse((bx-7,by-7,bx+7,by+7),fill=255),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else SEA,7101,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    p.bleed(S('island'),(0,0,1,1),0,0,2480,1395,1.05)
    for j in range(3):
        y=1520+j*230
        if not p.low:p.block(140,y,2340,y+210,(118,78,44) if j%2 else (132,88,50),8)
        else:p.box(140,y,2340,y+210,TONER,5,8)
    p.text(1240,1690,'NEVERLAND','PirataOne',230,p.on((248,230,180)),'ms',2100)
    p.text(1240,1920,'GROWN-UPS ENTER AT THEIR OWN RISK','IMFellSC',100,p.on((248,230,180)),'ms',2100)
    p.text(1240,2140,'Keep left of the lagoon','IMFell',90,p.on((248,230,180)),'ms',2100)
    def rules(q):
        q.text(780,150,'Island rules','PirataOne',130,RED,'ms',1400)
        for i,t in enumerate(('No growing up at the table.','Pirates leave their swords by the door.','Lost Boys wash their hands. Properly.','Too old to play? You do the dishes.')):q.hand(110,320+i*150,t,font='NothingYouCouldDo',size=82,col=INK,seed=i+3,w=1340)
    p.slip(1240,2820,1560,900,-1.2,PARCH,rules,7105,True)
    p.text(1240,3440,'Hook tonight, with dinner','PirataOne',110,p.on(GOLD),'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (230,212,172),7103,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    p.text(1240,330,"The Captain's Log",'UnifrakturCook',220,INK,'ms',2200)
    p.text(1240,480,'KEPT IN HIS OWN HAND. NOT TO BE READ BY LOST BOYS','IMFellSC',64,p.on(RED),'ms',2200)
    p.lines([(260,540,2220,540)],INK,4)
    p.photo(S('crew'),(0,0,1,1),900,506,1700,960,3,1.05,border=18,tapes=((-.9,-1,-20),(.9,-1,22)))
    p.hand(1700,1350,'the bosun, being useful for once',font='NothingYouCouldDo',size=60,col=INK,seed=4,a='m',w=900)
    cx,cy=660,960;p.draw(lambda d:d.ellipse((cx-260,cy-260,cx+260,cy+260),outline=255,width=10),INK,1.)
    for k in range(12):a=k*np.pi/6;p.lines([(cx+220*np.cos(a),cy+220*np.sin(a),cx+245*np.cos(a),cy+245*np.sin(a))],INK,8)
    p.lines([(cx,cy,cx,cy-170),(cx,cy,cx+130,cy+60)],INK,12);p.hand(cx,cy+360,'tick, tick. always tick',font='NothingYouCouldDo',size=64,col=p.on(RED),seed=2,a='m')
    L=(('Six bells','Guests sighted off the port bow.|Hungry, by the look of them.'),('Seven bells','Rainbow fruit, dips and sprinkle toast.|The Lost Boys took double.'),('Eight bells','Roast chicken, potatoes and corn.|Beef stew from the galley for the crew.'),('Nine bells','Crocodile cake.|I did not touch it, on principle.'),('Ten bells','Fizzy lemonade, lights low, the film.|A fine night at sea.'))
    for i,(a,b) in enumerate(L):
        y=1640+i*300;p.text(260,y,a,'IMFellSC',72,p.on(RED),'ls',600);[p.hand(700,y+j*95,t,font='NothingYouCouldDo',size=72,col=INK,seed=10+i+j,w=1560) for j,t in enumerate(b.split('|'))]
        p.lines([(260,y+150,2220,y+150)],(170,150,118),2)
    p.hand(1700,3200,'J. Hook, Captain',font='PinyonScript',size=140,col=INK,seed=8,a='m',w=900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    porthole(p,c['st'],c['f'],180,280,F//2)
    p.lines([(560+i*36,470+12*np.sin(i*.7),560+i*36+18,470+12*np.sin(i*.7+.35)) for i in range(15)],p.on(RED),5)
    p.text(1060,460,'X','PirataOne',110,p.on(RED),'ms',120)
    p.text(560,140,'TREASURE MAP','PirataOne',74,INK,'ls',560);p.text(560,200,'Marks the spot for','IMFell',44,INK,'ls',560)
    p.text(560,420,c['n'],'IMFellSC',48,INK,'ls',440)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,4,10);p.text(CW/2,120,'Orders for '+c['n'],'PirataOne',80,p.on(RED),'ms',1040);job(p,c,80,170,1020,60,'IMFell');p.text(CW/2,496,'Keep it under your hat.','IMFell',50,INK,'ms',1000)
def card(p,n):
    c1=(RED,SEA)[n];c2=(SEA,RED)[n]
    p.text(90,240,'Imaginary feast','PirataOne',150,c1,'ls',1480)
    p.text(90,360,'EAT IT, DESCRIBE IT, GUESS IT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Think of a food in secret. Pretend to eat it from an empty plate, then describe how it tastes, smells and feels without ever saying its name. The first person to guess it scores, and so do you. Nobody gets it in a minute and nobody scores.','IMFell',48,1480,INK,1.28)
    p.text(90,840,'POINTS','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Player '+str(i+1),'IMFell',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,140,110),2)
    p.text(90,1450,'BEST PRETEND BITE','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SKULLS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,140,110),2)
        for q in range(5):skull(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score walks the plank to the sink.','IMFell',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,SEA,7140+k,amt=.25);p.CREDIT=SHORT
    p.text(540,150,'A MESSAGE','PirataOne',120,GOLD,'ms',960);p.text(540,250,'IN A BOTTLE','PirataOne',90,GOLD,'ms',960)
    porthole(p,CAST[k]['st'],CAST[k]['f'],210,540,560)
    def note(q):
        q.text(430,130,'To','IMFellSC',56,RED,'ms',300);q.lines([(110,240,750,240)],INK,3)
        q.text(430,340,'You are summoned to a feast in Neverland','IMFell',44,INK,'ms',780)
        for y,s in((480,'HOST'),(600,'WHEN')):q.text(60,y,s,'IMFellSC',40,INK,'ls',200);q.lines([(240,y+14,800,y+14)],INK,3)
    p.slip(540,1360,860,700,-1,PARCH,note,7150+k,True)
    p.text(540,1800,'With '+CAST[k]['n']+'. Hook, after dinner.','IMFell',50,(248,230,180),'ms',940)
    return p
TABLE=(20,44,50);ORDER="rainbow fruit|rainbow dips|sprinkle toast|roast chicken|beef stew|crocodile cake|pixie lemonade"
META={'host':'the captain of a pirate ship moored off Neverland','door':('Door sign: Neverland island rules','A still of Neverland over a wooden plank sign, with the island rules on a scrap of parchment. Grown-ups enter at their own risk.'),'show':("A page of the captain's log",'The evening written up as entries in the captain\'s log, bell by bell, with a still of the crew and a ticking clock'),'place':('Porthole treasure map place cards','Six treasure map scraps with a photo in a brass porthole, and orders on the back'),'game':('Imaginary feast','Pretend to eat a secret food from an empty plate and describe it until someone guesses, then rate the real food in skulls'),'whole':"The Hook kit laid out flat: an island rules door sign, a page of the captain's log, porthole treasure map place cards, an imaginary feast game card and a message in a bottle invite",'inside':['An island rules sign for the door',"A page of the captain's log",'A porthole treasure map and orders for each guest','An imaginary feast card for the table',"A message in a bottle for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
