"""Night at the Museum (2006). A new night guard at a natural history museum finds that every exhibit, from a dinosaur skeleton to a tiny cowboy, comes alive after closing.
Showpiece: the old guard's typed instructions, chewed by the monkey. Door: closed, the exhibits are awake. Place: caught in the torch beam. Game: freeze, statues by torchlight. Invite: the visitor floor map with a route to dinner."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Night at the Museum (2006)";KEY='night-at-the-museum-2006';PRE='nm'
STILLS={'guards':(1,),'tiny':(5,),'minis':(13,),'rex':(12,),'hall':(15,),'bones':(16,)
}
CREDIT="Night at the Museum (2006), 20th Century Fox. Still via TMDB.";SHORT='Night at the Museum (2006). Still via TMDB.'
INK=(34,26,18);GOLD=(214,160,60);NAVY=(46,74,130);BROWN=(110,70,36);CREAM=(248,240,224);DARK=(30,22,16)
S=lambda i:f'nm-{i}'
NIGHT=(16,20,36);BEAM=(255,240,186);ROPE=(150,28,40);STONE=(222,214,196)
stock=lambda k:NIGHT
NAME=dict(x=640,y=300,w=440,s=112)
FIELDS=dict(guest=dict(x=540,y=1240,w=760,s=124,f='felt',rot=-1,col=[34,26,18],a='m'),host=dict(x=370,y=1510,w=600,s=86),day=dict(x=370,y=1630,w=330,s=86),time=dict(x=740,y=1630,w=230,s=86))
CAST=[dict(n='Larry',st='guards',f=(.29,.28,.52),job='You are the new night guard and nothing makes sense. Act shocked every time a new dish arrives.'),
 dict(n='Teddy',st='guards',f=(.72,.25,.5),job='You are bold and full of speeches. Give a short rousing speech before dessert.'),
 dict(n='Jedediah',st='minis',f=(.27,.42,.62),job='You are tiny but loud. Complain that your plate is far too big.'),
 dict(n='Octavius',st='minis',f=(.67,.36,.7),job='You lead a tiny army. Organise everyone to pass the dishes in a neat line.'),
 dict(n='Rexy',st='bones',f=(.22,.4,.76),job='You are a giant skeleton who just wants to play. Ask someone to throw you a bread roll.'),
 dict(n='The Exhibits',st='hall',f=(.42,.45,.8),job='You all come alive at night. Freeze whenever someone looks at you.')]
GSTOCK=[CREAM,(242,232,212)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def bone(p,x,y,s=1.):
    """a little dinosaur bone, for scores"""
    p.lines([(x-14*s,y+14*s,x+14*s,y-14*s)],INK,5)
    for a,b in((-18,18),(-12,22),(18,-18),(12,-22)):
        p.draw(lambda d,a=a,b=b:d.ellipse((x+a*s-6*s,y+b*s-6*s,x+a*s+6*s,y+b*s+6*s),outline=255,width=3),INK,1.)
def card(p,n):
    c1=(NAVY,BROWN)[n];c2=(BROWN,NAVY)[n]
    p.text(90,240,'Freeze!','Oswald',150,c1,'ls',1480,wt=600)
    p.text(90,360,'STATUES BY TORCHLIGHT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the night guard. Dim the lights. Everyone else wiggles, dances or pulls a pose while the guard looks away. When the guard turns round with a phone torch, everyone freezes like an exhibit. Anyone the guard catches moving is out. Last exhibit standing scores a point and becomes the next guard.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'ROUNDS SURVIVED','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Exhibit '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,148,126),2)
    p.text(90,1450,'BEST FROZEN POSE','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BONES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,148,126),2)
        for q in range(5):bone(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points mops the museum floor. And the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(14,14,20),4301,low,amt=.2);p.CREDIT=CREDIT
    p.bleed(S('bones'),(.0,0,.46,1),0,0,2480,3030,1.35,credit=False)
    lw=p.low;p.low=False
    for x in(210,2270):
        p.block(x-34,2280,x+34,3508,(196,152,66),0,1.);p.block(x-14,2280,x+4,3508,(236,204,128),0,1.);p.cut_dot(x,2250,66,(214,170,82),(120,86,30),6);p.block(x-64,2360,x+64,2410,(236,204,128),10,1.)
    t=np.linspace(0,1,60);P=[(244+1992*a,2390+430*4*a*(1-a)) for a in t]
    p.draw(lambda d:d.line(P,fill=255,width=92,joint='curve'),ROPE,1.);p.draw(lambda d:d.line([(x,y-22) for x,y in P],fill=255,width=16,joint='curve'),(206,74,84),.9);p.low=lw
    def sign(q):
        q.box(26,26,q.W-26,q.H-26,q.on(GOLD),8);q.text(q.W/2,270,'MUSEUM CLOSED','Cinzel',200,q.on(GOLD),'ms',1500,wt=900);q.text(q.W/2,420,'THE EXHIBITS ARE WIDE AWAKE','Cinzel',96,q.on(CREAM),'ms',1500,wt=700)
        q.text(q.W/2,560,'Throw the bone. He only wants to play.','DMSerifDisplay',92,q.on(CREAM),'ms',1500)
    p.slip(1240,2790,1700,650,-1.2,(250,250,250) if low else (38,28,20),sign,5)
    p.text(1240,3400,'NIGHT AT THE MUSEUM TONIGHT, WITH DINNER','Cinzel',88,p.on(GOLD),'ms',1880,wt=800)
    p.text(2210,3488,CREDIT,'CourierPrime-Regular',20,p.on(CREAM),'rs')
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (70,52,36),4303,low,amt=.9,tex='Paper006');p.CREDIT=CREDIT
    w,h=2180,3240;q=Page(w,h,(250,250,250) if low else (246,238,214),4304,low,amt=.6,folds=(1080,2150));q.CREDIT=CREDIT
    q.text(150,270,'NIGHT GUARD','SpecialElite',190,INK,'ls',1400);q.text(150,380,'INSTRUCTIONS. DO THEM ALL. DO THEM IN ORDER.','CourierPrime-Bold',66,INK,'ls',1850);q.lines([(150,430,2030,430)],INK,6)
    L=[('Throw the bone.','he brings it back. every time.',1),('Lock up the lions.','before the bone. trust me',1),('Check your belt for the keys.','he has them again',0),('Do not feed the big stone head.','he wants gum. he only wants gum',1),('Keep the cowboys away from the Romans.','good luck',0),('Put out the fire the cavemen started.','twice',1),('Nobody leaves before sunrise.','nobody comes in. nobody goes out',0)]
    for i,(a,b,t) in enumerate(L):
        y=600+i*216;q.text(150,y,str(i+1)+'.','SpecialElite',94,INK,'ls');q.text(290,y,a,'SpecialElite',94,INK,'ls',1620);q.hand(300,y+96,b,size=100,col=BIRO,seed=i+3,w=1400)
        q.box(1950,y-66,2026,y+10,INK,5)
        if t:q.strike([(1958,y-34),(1986,y),(2056,y-104)],(178,34,36),15)
    q.photo(S('rex'),(.32,0,1,1),940,690,640,2540,-3,1.35,border=26,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    q.photo(S('tiny'),(.0,.0,1,1),760,470,1620,2380,3.5,1.1,border=24,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    q.hand(640,3040,'week one. going well',size=110,col=BIRO,a='m',seed=2,w=900);q.hand(1560,2780,'small man. big voice',size=104,col=BIRO,a='m',seed=6,w=720)
    q.text(1200,2970,'8.  Whatever you do, never','SpecialElite',74,INK,'ls',700)
    X,Y=np.meshgrid(np.arange(w),np.arange(h));A=np.ones((h,w),np.float32)
    for cx,cy,r in((2180,3240,310),(1870,3225,120),(2170,2890,110),(1980,3010,96),(1720,3260,120)):A*=np.clip((np.hypot(X-cx,Y-cy)-r-6*noise(h,w,14,7))/3,0,1)
    p.place(np.clip(q.C,0,255),A.astype(np.float32),1240,1730,-.8,.4,10)
    p.text(2090,3425,'THE MONKEY ATE THIS BIT','PermanentMarker',60,p.on(BEAM),'ms',640)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    B=p.on(BEAM,(236,236,236));poly(p,[(CW,250),(CW,296),(300,512),(300,28)],(58,60,72),1.) if not p.low else None
    p.cut_dot(300,270,236,(255,246,206),p.on((255,250,226)),6);p.cut(S(c['st']),face(c['f'],1.),424,424,300,270,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.2)
    p.block(600,170,1120,330,CREAM,8,1.);p.box(600,170,1120,330,INK,4,8)
    p.text(604,120,'WHO GOES THERE?','ArchivoBlack',50,p.on(GOLD),'ls',510);p.text(604,400,c['n'],'DMSerifDisplay',66,p.on(CREAM),'ls',500);p.text(CW-30,F-22,SHORT,'CourierPrime-Regular',14,p.on(CREAM),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(246,238,214),0,1.,0);p.text(60,116,'Night shift job','SpecialElite',70,INK,'ls',640);p.text(1120,116,c['n'],'BarlowCondensed-Bold',46,INK,'rs',400);p.lines([(60,146,1120,146)],p.on(ROPE),6);job(p,c,60,190,1060,58,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'After hours only. Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(ROPE),'ls',1060)
HALL=[('AFRICAN MAMMALS',70,270,440,200,(232,196,120)),('ROMANS',530,270,220,200,(222,160,150)),('OLD WEST',770,270,240,200,(240,214,150)),('EGYPT',70,490,220,450,(236,206,130)),('HUNS',790,490,220,450,(206,180,210)),('',310,490,460,450,(184,206,184))]
def invite(k):
    p=Page(IW,IH,(240,232,212),4340+k,amt=.45);p.CREDIT=SHORT
    p.block(0,0,IW,230,NIGHT,0,1.);p.text(540,120,'FLOOR MAP','Cinzel',104,GOLD,'ms',900,wt=900);p.text(540,195,'NIGHT VISITORS ONLY','Oswald',50,CREAM,'ms',900,wt=600,sp=5)
    for t,x,y,w,h,col in HALL:
        p.block(x,y,x+w,y+h,col,0,1.);p.box(x,y,x+w,y+h,INK,6)
        if t:p.text(x+16,y+h-18,t,'Oswald',38,INK,'ls',w-30,wt=600)
    p.block(480,934,600,946,(184,206,184),0,1.);path(p,[(70,1000),(540,1000),(540,952)],(190,34,40),12,40)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],1.),370,370,540,715,(2,-1.6,1.5,-2,1.6,-1.4)[k],1.2,border=16)
    p.text(80,1062,'START','Oswald',44,(190,34,40),'ls',wt=600);p.hand(590,1068,'torch, keys, appetite',size=92,col=BIRO,w=420,seed=2)
    p.lines([(120,1275,960,1275)],INK,4);p.text(540,1370,'You are on the night shift','DMSerifDisplay',74,INK,'ms',900)
    for y,s in((1510,'HOST'),(1630,'WHEN')):p.text(80,y,s,'Oswald',56,INK,'ls',wt=600);p.lines([(350,y+22,1000,y+22)],INK,3)
    p.text(540,1790,'NIGHT AT THE MUSEUM, AFTER DINNER','Oswald',56,(190,34,40),'ms',920,wt=600);p.text(540,1860,'Do not be late. The lions notice.','BarlowCondensed-Medium',46,INK,'ms',900);return p
TABLE=(36,26,18);ORDER="olives and focaccia|breadsticks|watermelon skewers|hot dogs|sliders|banana bread|hot chocolate"
META={'host':'the cook in a museum cafe that only opens at night','door':('Door sign: museum closed','The dinosaur skeleton from the film behind a red velvet rope. The museum is closed and the exhibits are wide awake.'),'show':("The night guard's instructions","The old guard's typed instructions with the new guard's notes in pen, two photos from the job and a corner chewed off by the monkey"),'place':('Torch beam place cards','Six dark cards with the photo caught in a torch beam, and a night shift job on the back'),'game':('Freeze!','Statues by torchlight, where anyone caught moving is out, then bones for the food'),'whole':"The Night at the Museum kit laid out flat: a museum closed door sign, the night guard's chewed instructions, torch beam place cards, a freeze game card and a floor map invite",'inside':['A museum closed sign for the door',"The night guard's instructions, slightly chewed",'A torch beam card and a night shift job for each guest','A freeze card for the table',"A floor map with a route to dinner for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
