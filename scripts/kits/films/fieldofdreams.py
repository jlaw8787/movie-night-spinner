"""Field of Dreams (1989). An Iowa farmer hears a voice in his cornfield, builds a baseball diamond, and old players walk out of the corn to play.
Showpiece: Ray's plan of the ballpark, drawn over his corn. Door: the old wooden scoreboard. Place: an old baseball card. Game: cornfield ball. Invite: the line-up card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Field of Dreams (1989)";KEY='field-of-dreams-1989';PRE='fd'
STILLS={'ray':(8,),'annie':(31,),'mann':(8,),'joe':(18,),'doc':(38,),'players':(19,),'dusk':(2,),'point':(32,)
}
CREDIT="Field of Dreams (1989), Universal Pictures. Still via TMDB.";SHORT='Field of Dreams (1989). Still via TMDB.'
INK=(24,26,20);CORN=(214,170,50);GRASS=(60,120,60);SKY=(70,120,170);CREAM=(246,242,228);DARK=(16,26,20)
S=lambda i:f'fd-{i}'
WOODG=(28,68,48);CHALK=(240,238,222);DIRT=(196,140,88);LAWN=(134,176,96);RED_=(170,40,32)
stock=lambda k:(238,228,200)
NAME=dict(x=600,y=226,w=490,s=112)
FIELDS=dict(guest=dict(x=330,y=742,w=640,s=112,f='felt',rot=-1,col=[150,36,30]),host=dict(x=350,y=1250,w=600,s=84),day=dict(x=350,y=1350,w=320,s=84),time=dict(x=740,y=1350,w=220,s=84))
CAST=[dict(n='Ray',st='ray',f=(0.61, 0.32, 0.6),job='You follow your gut. Make one bold decision for the table tonight, like what to watch next.',fi=(0.64, 0.31, 0.42)),
 dict(n='Annie',st='annie',f=(0.56, 0.3, 0.46),job='You back your people all the way. Stand up for anyone whose idea gets laughed at.',fi=(0.62, 0.31, 0.46)),
 dict(n='The Writer',st='mann',f=(0.33, 0.32, 0.62),job='You are grumpy but wise. Give one short, deep thought about food before dessert.',fi=(0.26, 0.31, 0.5)),
 dict(n='Shoeless Joe',st='joe',f=(0.43, 0.34, 0.66),job='You just want to play. Ask everyone what game they loved as a kid.'),
 dict(n='The Old Doctor',st='doc',f=(0.33, 0.44, 0.86),job='You are kind and gentle. Check that everyone at the table is feeling alright.'),
 dict(n='The Players',st='players',f=(0.5, 0.55, 0.8),job='You appear out of nowhere. Sneak back to the table so nobody sees you arrive.')]
GSTOCK=[CREAM,(236,236,218)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def ball(p,x,y,s=1.):
    """a little baseball, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-22*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-34*s,y-16*s,x-6*s,y+16*s),-50,50,fill=255,width=2),INK,1.)
    p.draw(lambda d:d.arc((x+6*s,y-16*s,x+34*s,y+16*s),130,230,fill=255,width=2),INK,1.)
HITS=[('Single','The nearest cup. Move one base.'),('Double','The second cup. Move two bases.'),('Triple','The third cup. Move three bases.'),('Home run','The far cup. Everyone on base scores.'),('Out','Miss every cup. Three outs and the inning is over.')]
def card(p,n):
    c1=(GRASS,SKY)[n];c2=(SKY,GRASS)[n]
    p.text(90,240,'Cornfield ball','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'BASEBALL ON THE DINNER TABLE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Split into two teams. Put four cups in a line down the table, nearest to furthest. Take turns flicking a scrunched up napkin from the table edge. Where it lands is your hit. Keep track of runners with coins on an imaginary diamond. Three innings each. Most runs wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,(t,d) in enumerate(HITS):
        y=800+i*110;p.text(110,y,t,'Oswald',42,c2,'ls',360,wt=600);p.text(420,y,d,'BarlowCondensed-Medium',40,INK,'ls',1100)
    p.text(90,1450,'RUNS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BASEBALLS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(156,160,146),2)
        for q in range(5):ball(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'The losing team clears the field: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,WOODG,9201,low,tex='Paper006',amt=1.3);p.CREDIT=CREDIT;C=p.on(CHALK)
    if not p.low:p.lines([(0,y,2480,y) for y in range(230,2240,230)],(18,48,34),9)
    p.text(1240,300,'BALLPARK IN THE CORN','Graduate',170,C,'ms',2160)
    X=[1000+i*146 for i in range(9)]
    for i,x in enumerate(X):p.text(x,520,str(i+1),'Graduate',84,C,'ms')
    for y,n,v in((760,'GHOSTS','000000000'),(1040,'GUESTS','00000000?')):
        p.text(130,y+44,n,'Graduate',150,C,'ls',720)
        for x,t in zip(X,v):p.block(x-60,y-110,x+60,y+76,(16,40,28),4,1.);p.box(x-60,y-110,x+60,y+76,C,4,4);p.text(x,y+40,t,'Graduate',130,p.on((250,214,90)) if t=='?' else C,'ms')
    p.lines([(130,1240,2350,1240)],C,8)
    for i,(t,n) in enumerate((('AT BAT','DINNER'),('ON DECK','DESSERT'),('LIGHTS','ON'))):p.text(130+i*800,1380,t,'Oswald',70,p.on((250,214,90)),'ls',wt=600,sp=3);p.text(130+i*800,1530,n,'Graduate',124,C,'ls',640)
    p.text(1240,1800,'FIELD OF DREAMS TONIGHT','Graduate',150,C,'ms',2200);p.text(1240,1980,'Walk in through the corn. Shoes on, chalk lines off limits','BarlowCondensed-Medium',100,C,'ms',2200)
    p.bleed(S('players'),(0,.02,1,.98),0,2140,2480,1368,1.05)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(246,240,220),9203,low,tex='Paper006',amt=.7,folds=(1160,2330));p.CREDIT=CREDIT;hx,hy=1240,2700;r=np.random.default_rng(4)
    pol=lambda R,a:(hx+R*np.sin(np.radians(a)),hy-R*np.cos(np.radians(a)));arc=[pol(1560,a) for a in np.linspace(-45,45,60)]
    # rows of corn everywhere the field is not
    L=[]
    for y in range(640,2760,74):
        for x in range(60,2440,46):
            X=x+(y//74%2)*23+r.normal(0,4);Y=y+r.normal(0,5);d=np.hypot(X-hx,Y-hy);a=abs(np.degrees(np.arctan2(X-hx,hy-Y)))
            if (d<1640 and a<50) or (Y>2060 and a>38 and d<1180) or d<260:continue
            L+=[(X,Y,X,Y-46),(X,Y-16,X-15,Y-40),(X,Y-16,X+15,Y-40)]
    p.lines(L,p.on((108,132,56)),5)
    poly(p,[(hx,hy+40)]+arc,LAWN,.9,8,p.on((70,110,60)))
    inf=[(hx,hy)]+[pol(840,a) for a in np.linspace(-45,45,40)];poly(p,inf,DIRT,.95,6)
    B=[(hx,hy),pol(620,45),pol(877,0),pol(620,-45)];m=lambda k:[(hx+(x-hx)*k,hy-438+(y-hy+438)*k) for x,y in B];poly(p,m(.78),LAWN,.95,6)
    W_=p.on(WHITE);p.lines([(hx,hy)+pol(1560,45),(hx,hy)+pol(1560,-45)],W_ if not p.low else TONER,9)
    for x,y in B:poly(p,[(x-28,y),(x,y-28),(x+28,y),(x,y+28)],WHITE,1.,5,INK)
    p.cut_dot(hx,hy-420,34,DIRT if not p.low else WHITE,INK,5)
    for q in range(5):p.lines([(1880+q*26,2300+q*56,2260+q*10,2220+q*56)],PENCIL,9)
    for x,y in((300,1660),(2190,1660),(760,800),(1730,800)):p.lines([(x,y,x,y-170)],PENCIL,9);p.box(x-50,y-230,x+50,y-166,PENCIL,7)
    H=lambda x,y,t,s=104,k=1,a='l',w=None,rot=0,col=BIRO:p.hand(x,y,t,size=s,seed=k,a=a,w=w,rot=rot,col=col)
    def note(x,y,t,w,k,rot=0):p.slip(x,y,w,130,rot,(255,250,232),lambda q:q.hand(w/2,94,t,size=100,seed=k,a='m',w=w-50),k)
    note(850,1560,'left field: best view in Iowa',900,3,-1);note(500,1880-0,'lights. do not ask what they cost',900,5,2);note(2010,2090,'seats for the family',640,7,-2);note(1240,2440-0,'mound',240,9,1);note(960,2850,'home. kitchen is thirty steps this way',1080,11,-1);note(560,900,'they come out of here',700,13,-3);note(1900,1040,'corn we can afford to lose?',800,15,3)
    p.block(0,0,2480,560,(246,240,220),0,1.,0);p.text(1240,250,'"If you build it, he will come."','DMSerifDisplay',170,INK,'ms',2200);H(1240,410,'he did not say how. Ray\'s plan, second go',128,4,'m',2100);p.lines([(130,480,2350,480)],PENCIL,6)
    p.photo(S('dusk'),(0,0,1,.92),900,466,1840,3200,2.4,1.5,border=28,tapes=((.88,-.97,34),));p.hand(130,3080,'annie says the bank rang.',size=128,seed=2,w=1080);p.hand(130,3210,'annie also says keep going.',size=128,seed=3,w=1080);p.hand(130,3360,'dinner first, then plough',size=140,col=RED_,seed=6,w=1100)
    return p.out('show-black' if low else 'show')
POS=['Farmer','Heart of the team','Writer','Left field','Right field, one inning','The whole outfield']
def front(p,k,c):
    p.box(24,24,CW-24,F-24,INK,5,14);p.block(44,44,560,F-44,(214,120+k*12,60) if k%2 else (70,120,160),0,1.)
    p.cut(S(c['st']),face(c['f'],1.07),476,416,302,262,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,1.08,sat=.62);p.box(64,54,540,470,INK,5)
    p.block(590,60,1130,250,WHITE,4,1.);p.box(590,60,1130,250,INK,4,4)
    p.text(860,356,c['n'],'Yellowtail',112,p.on((160,40,32)),'ms',540);p.text(860,424,POS[k].upper(),'Graduate',44,INK,'ms',520);p.text(860,486,'IOWA CORN LEAGUE','Oswald',38,INK,'ms',520,wt=500,sp=4)
def back(p,k,c):
    p.box(24,24,CW-24,F-24,INK,5,14);p.block(24,24,CW-24,150,(160,40,32),14,1.);p.text(60,116,'YOUR DREAM','Graduate',72,p.on(CHALK),'ls',640);p.text(1110,112,c['n'],'Oswald',48,p.on(CHALK),'rs',400,wt=600);job(p,c,70,190,1040,60,'BarlowCondensed-Medium',lead=1.22);p.text(70,486,'Batting average: hungry.','BarlowCondensed-Medium',48,p.on((160,40,32)),'ls',1040)
def invite(k):
    p=Page(IW,IH,(248,244,228),9240+k,tex='Paper001',amt=.5);p.CREDIT=SHORT;G=WOODG
    p.text(540,170,'LINE-UP CARD','Graduate',120,G,'ms',940);p.text(540,246,'FIELD OF DREAMS, AFTER DINNER','Oswald',48,p.on((160,40,32)),'ms',900,wt=600,sp=3);p.box(60,300,1020,1130,G,7)
    R=['the shy one. bats first','left field, no shoes','the talker','','the writer, if he comes','a doctor, one inning','someone\'s dad','whoever does the dishes']
    for i,t in enumerate(R):
        y=300+i*(104 if 1 else 0);y1=y+104;
        if i==3:y=612;p.block(64,614,1016,776,(252,228,140),0,1.)
    ys=[300,404,508,612,778,882,986,1090]
    p.lines([(60,y,1020,y) for y in ys[1:7]]+[(200,300,200,1130)],G,4)
    for i in range(7):
        y=ys[i]+(76 if i!=3 else 108);p.text(130,y,str(i+1),'Graduate',64,G,'ms')
        if R[i]:p.hand(230,y+4,R[i],size=92,seed=i+k,w=760)
    p.hand(230,1080,R[6],size=92,seed=k+9,w=760) if 0 else None
    for y,s in((1250,'HOST'),(1350,'WHEN')):p.text(80,y,s,'Graduate',46,G,'ls');p.lines([(330,y+18,1000,y+18)],G,3)
    p.photo(S(CAST[k]['st']),face(CAST[k].get('fi',CAST[k]['f']),600/360),600,360,540,1610,(1.6,-1.8,1.4,-1.6,1.8,-1.4)[k],1.08,border=20);p.hand(540,1885,'warming up with '+the(CAST[k]['n']),size=84,seed=k+5,a='m',w=900);return p
TABLE=(22,40,26);ORDER="corn on the cob|sausage rolls|pork tenderloin|potato salad|apple pie|strawberry lemonade"
META={'host': 'the farmer who built a ballpark in his corn', 'door': ('Door sign: the old scoreboard', 'A painted wooden scoreboard, ghosts against guests, with the players walking out of the corn underneath. Dinner is at bat.'), 'show': ("Ray's plan of the ballpark", 'A hand drawn plan of the ballpark cut into the corn, with lights, seats and notes from Ray'), 'place': ('Baseball card place cards', 'Six old baseball cards with a photo, a position and a dream on the back'), 'game': ('Cornfield ball', 'Flick a paper ball into cups for singles, doubles, triples and home runs, then baseballs for the food'), 'whole': "The Field of Dreams kit laid out flat: a wooden scoreboard door sign, Ray's plan of the ballpark, baseball card place cards, a cornfield ball game card and a line-up card", 'inside': ['The old scoreboard for the door', "Ray's plan of the ballpark in the corn", 'A baseball card and a dream for each guest', 'A cornfield ball card for the table', "A line-up card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
