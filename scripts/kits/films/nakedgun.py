"""The Naked Gun (1988). A clumsy but very serious police lieutenant tries to stop a plot at a big baseball game, and never once cracks a smile.
Showpiece: Frank's damage claim form. Door: nothing to see here. Place: an evidence bag. Game: straight face. Invite: the reception for the Queen."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Naked Gun: From the Files of Police Squad! (1988)";KEY='the-naked-gun-from-the-files-of-police-squad-1988';PRE='ng'
STILLS={'frank':(2,),'jane':(74,),'pair':(27,),'ludwig':(44,),'park':(22,),'stake':(8,),'boom':(6,),'queen':(68,),'fish':(35,),'horns':(24,)
}
CREDIT="The Naked Gun (1988), Paramount Pictures. Still via TMDB.";SHORT='The Naked Gun (1988). Still via TMDB.'
INK=(22,22,26);RED=(196,30,40);BLUE=(24,60,130);CREAM=(248,244,232);GRASS=(60,130,60);GOLD=(220,170,50)
S=lambda i:f'ng-{i}'
KRAFT=(222,200,158);RED_=(196,30,40)
stock=lambda k:(236,238,240)
NAME=dict(x=572,y=246,w=520,s=94)
FIELDS=dict(guest=dict(x=540,y=900,w=800,s=122,f='felt',rot=-.6,col=[30,34,80],a='m'),host=dict(x=380,y=1480,w=560,s=82),day=dict(x=380,y=1590,w=310,s=82),time=dict(x=750,y=1590,w=200,s=82))
CAST=[dict(n='Frank Drebin',st='frank',f=(0.43, 0.31, 0.6),job='You are very serious. Say everything tonight with a totally straight face, even the silly stuff.'),
 dict(n='Jane',st='jane',f=(0.71, 0.38, 0.72),job='You are a great host. Make sure every guest gets a proper welcome and a drink in hand.'),
 dict(n='Ed Hocken',st='pair',f=(0.4, 0.4, 0.76),job='You are the steady partner. Back up every story someone tells tonight, even the ones you were not there for.'),
 dict(n='Vincent Ludwig',st='ludwig',f=(0.37, 0.36, 0.68),job='You are polished and charming. Make one very grand toast tonight, the longer the better.'),
 dict(n='The Ballpark',st='park',f=(0.6, 0.42, 0.84),job='You love a crowd. Lead a stretch at the table halfway through dinner, everyone on their feet.'),
 dict(n='The Stakeout',st='stake',f=(0.5, 0.55, 0.9),job='You watch and wait. Quietly keep track of who eats the most, and announce it at the end.')]
GSTOCK=[CREAM,(244,240,226)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def ball(p,x,y,s=1.):
    """a baseball, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-20*s,x+20*s,y+20*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-30*s,y-18*s,x-2*s,y+18*s),-60,60,fill=255,width=2),INK,1.)
    p.draw(lambda d:d.arc((x+2*s,y-18*s,x+30*s,y+18*s),120,240,fill=255,width=2),INK,1.)
LINES=['Read a recipe like it is breaking news','Describe your shoes like a crime scene','Announce the weather like a royal visit','Explain how to boil an egg like a heist','Give a speech about the salt shaker','Read the back of a cereal box as a love letter','Report a missing sock to the police','Commentate someone eating like a sports match']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Straight face','Bevan',140,c1,'ls',1480)
    p.text(90,360,'ONE SPEAKER. EVERYONE ELSE TRIES NOT TO LAUGH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns as the speaker. Pick a line from the list and perform it for thirty seconds with a totally straight, serious face. Everyone who laughs gives the speaker a point. If the speaker laughs first, everyone else gets a point instead.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,800,'PICK ONE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(LINES):p.text(110,880+i*68,t,'BarlowCondensed-Medium',42,INK,'ls',1400)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BASEBALLS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):ball(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points clears the stands: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(24,22,28),9601,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    p.C[:]=p.still(S('boom'),(.32,0,.72,1),2480,3508,1.08,5,.95,True)*(1+p.g*.2)[...,None]
    lw=p.low;p.low=False
    for (x,y,rot,w,t) in((1240,1980,4,2900,'POLICE SQUAD   DO NOT CROSS   POLICE SQUAD'),(1240,3240,-3,2900,'KEEP CALM   KEEP EATING   KEEP CALM')):
        p.slip(x,y,w,210,rot,(250,206,40),lambda q,t=t:q.text(1450,152,t,'ArchivoBlack',124,INK,'ms',2700),6)
    p.slip(1240,2590,2060,860,-1,(250,248,240),lambda q:(q.text(1030,340,'NOTHING TO','ArchivoBlack',290,INK,'ms',1860),q.text(1030,610,'SEE HERE','ArchivoBlack',290,INK,'ms',1860),q.text(1030,770,'THE NAKED GUN TONIGHT, WITH DINNER','Oswald',94,RED,'ms',1860,wt=600)),9);p.low=lw
    return p.out('door-black' if low else 'door')
CL=[('One fish tank','and one very rare fish','it looked thirsty'),('One reception','and most of a cake','slipped on duty'),('One fireworks shop','all of it','saved on New Year')]
def show(low):
    p=Page(2480,3508,(248,238,206),9603,low,tex='Paper001',amt=.55,folds=(1754,));p.CREDIT=CREDIT;B=BLUE
    p.text(130,240,'DAMAGE CLAIM','ArchivoBlack',190,B if not low else TONER,'ls',1500);p.text(134,340,'POLICE SQUAD. ONE FORM PER BUILDING, PLEASE','Oswald',64,INK,'ls',1500,wt=600,sp=2);p.text(2350,150,'FORM 12 OF 40','CourierPrime-Bold',60,INK,'rs');p.lines([(130,390,2350,390)],INK,9)
    for i,(a,b) in enumerate((('OFFICER','Lt Frank Drebin'),('BADGE','flushed by mistake. waiting'),('WAS IT YOUR FAULT?','define fault'))):y=510+i*124;p.text(130,y,a,'Oswald',58,INK,'ls',560,wt=600);p.hand(720,y+4,b,size=126,seed=i+3,w=1600);p.lines([(700,y+28,2350,y+28)],(150,150,140),3)
    for x,t in((950,'WHAT GOT BROKEN'),(1780,'REASON')):p.text(x,940,t,'Oswald',56,B if not low else TONER,'ls',wt=600)
    for i,((a,b,c),s,cr) in enumerate(zip(CL,('fish','queen','boom'),((.2,.05,.95,.95),(.05,0,.85,.98),(.2,0,.86,.98)))):
        y=990+i*640;p.box(130,y,2350,y+610,INK,5);p.photo(S(s),cr,700,440,530,y+300,(-2,1.8,-1.5)[i],(1.35,1.1,1.05)[i],border=22);p.hand(950,y+220,a,size=128,seed=i+7,w=770);p.hand(950,y+350,b,size=112,seed=i+9,w=770);p.hand(1780,y+220,c,size=108,seed=i+12,w=540);p.text(1780,y+470,('$40,000','one apology','see attached crater')[i],'CourierPrime-Bold',66,p.on(RED_),'ls',540)
    p.text(130,3050,'WITNESSES','Oswald',58,INK,'ls',wt=600);p.hand(560,3056,'about fifty thousand, it was a home game',size=118,seed=20,w=1780)
    p.text(130,3180,'TOTAL','Oswald',58,INK,'ls',wt=600);p.hand(560,3186,'ran out of zeros. sorry Ed',size=118,seed=21,w=1500)
    p.stamp('NOT AGAIN, FRANK',1700,3350,-3,130,RED_);p.hand(130,3370,'can we eat now?',size=140,seed=23,w=1000)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.block(0,0,CW,92,RED_,0,1.);p.text(50,70,'EVIDENCE. DO NOT EAT','ArchivoBlack',56,p.on(WHITE),'ls',780);p.text(1130,70,'BAG '+'ABCDEF'[k],'ArchivoBlack',56,p.on(WHITE),'rs')
    p.lines([(0,110,CW,110),(0,122,CW,122)],p.on((130,150,170)),4)
    p.photo(S(c['st']),face(c['f'],.95),330,348,290,332,(-7,5,-4,7,-6,4)[k],1.1,border=18,credit=False)
    if not p.low:                                  # the shine of the plastic
        for x,w in((70,26),(126,10),(470,16)):poly(p,[(x+120,130),(x+120+w,130),(x+w-40,F),(x-40,F)],(255,255,255),.30)
    p.block(540,148,1130,508,(252,250,240),6,1.);p.box(540,148,1130,508,INK,4,6);p.lines([(560,262,1110,262),(560,372,1110,372)],INK,3)
    p.text(560,344,c['n'],'CourierPrime-Bold',54,INK,'ls',540);p.text(560,430,'FOUND AT THE TABLE','Oswald',42,INK,'ls',540,wt=600);p.text(560,488,'Holding a fork, acting natural','BarlowCondensed-Medium',46,INK,'ls',540)
def back(p,k,c):
    p.block(0,0,CW,F,(248,238,206),0,1.,0);p.text(60,112,'YOUR ASSIGNMENT','ArchivoBlack',66,p.on(BLUE),'ls',700);p.text(1120,110,c['n'],'Oswald',46,INK,'rs',340,wt=600);p.lines([(60,140,1120,140)],INK,6);job(p,c,60,180,1060,60,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Keep a straight face. This is serious.','BarlowCondensed-Medium',48,p.on(RED_),'ls',1060)
NOTE=['Lt Drebin is to stand nowhere near the Queen.','Miss Spencer has asked not to be rescued.','Capt Hocken will bring the nice napkins.','Mr Ludwig will bring his own pen. Do not click it.','Transfers to the ballgame after dessert.','Please move the car off the lobby.']
def invite(k):
    p=Page(IW,IH,(252,250,240),9640+k,tex='Paper001',amt=.5);p.CREDIT=SHORT;N=(30,34,80);G=(178,138,50)
    p.box(36,36,1044,1884,G,10,6);p.box(58,58,1022,1862,G,3,4)
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'],560/400),260,120,560,400,1.1);p.box(248,108,832,532,G,8)
    p.text(540,640,'You are invited','PinyonScript',120,N,'ms',860);p.text(540,712,'TO A RECEPTION FOR HER MAJESTY','Cinzel',38,N,'ms',860,wt=700);p.lines([(130,930,950,930)],G,4)
    p.text(540,1030,'Dinner, a toast, then','DMSerifDisplay',58,N,'ms',860);p.text(540,1130,'THE NAKED GUN','Cinzel',84,N,'ms',860,wt=700);p.text(540,1230,'Formal dress. Trousers all evening, Frank','DMSerifDisplay',46,N,'ms',860);p.lines([(400,1290,680,1290)],G,5)
    for y,s in((1480,'HOST'),(1590,'WHEN')):p.text(130,y,s,'Cinzel',46,N,'ls',wt=700);p.lines([(370,y+18,950,y+18)],G,3)
    p.slip(540,1740,860,130,-1.2,(255,240,150),lambda q:q.hand(430,88,NOTE[k],size=78,seed=k+3,a='m',w=810),4);return p
TABLE=(28,40,80);ORDER="peanuts|hot dogs|chilli dogs|roast beef|ice cream cups|lemonade"
META={'host': 'the captain at Police Squad headquarters', 'door': ('Door sign: nothing to see here', 'Police tape and a nothing to see here notice, right in front of an exploding fireworks shop from the film'), 'show': ("Frank's damage claim", "Lieutenant Drebin's damage claim form with a photo of the fish tank, the reception and the fireworks shop, and his excuses"), 'place': ('Evidence bag place cards', 'Six evidence bags with the photo sealed inside, and an assignment on the back'), 'game': ('Straight face', 'Perform a silly line with a totally serious face while the table tries not to laugh, then baseballs for the food'), 'whole': "The Naked Gun kit laid out flat: a nothing to see here door sign, Frank's damage claim, evidence bag place cards, a straight face game card and an invitation to the Queen's reception", 'inside': ['Nothing to see here for the door', "Frank's damage claim", 'An evidence bag and an assignment for each guest', 'A straight face card for the table', "An invitation to the Queen's reception for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
