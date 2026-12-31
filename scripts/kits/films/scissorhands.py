"""Edward Scissorhands (1990). A gentle, unfinished man with scissors for hands is taken from his hilltop castle to a pastel suburb, where he trims hedges into animals and cuts the neighbours' hair.
Showpiece: a sheet of cut paper snow, made by Edward. Door: ding dong, the pastel street. Place: a heart shaped biscuit. Game: tear it. Invite: the beauty lady's calling card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Edward Scissorhands (1990)";KEY='edward-scissorhands-1990';PRE='eh'
STILLS={'edward':(23,),'topiary':(26,),'kim':(31,),'suburb':(17,),'castle':(24,),'haircut':(47,),'snow':(15,)
}
CREDIT="Edward Scissorhands (1990), 20th Century Fox. Still via TMDB.";SHORT='Edward Scissorhands (1990). Still via TMDB.'
INK=(26,24,30);MINT=(70,150,130);PINK=(206,96,126);SKY=(60,120,170);CREAM=(246,242,236);DARK=(24,22,32)
S=lambda i:f'eh-{i}'
PEACH=(250,206,176);LEMON=(250,232,156);MINTL=(184,226,206);LILAC=(214,198,232);ROSE=(244,182,196);BISC=(226,172,104);BISC2=(176,118,60);NIGHTB=(40,58,104)
stock=lambda k:(PEACH,MINTL,LILAC,LEMON,ROSE,MINTL)[k]
NAME=dict(x=600,y=300,w=490,s=112)
FIELDS=dict(guest=dict(x=540,y=560,w=820,s=128,f='felt',rot=-1,col=[26,24,30],a='m'),host=dict(x=360,y=1560,w=600,s=84),day=dict(x=360,y=1670,w=330,s=84),time=dict(x=760,y=1670,w=210,s=84))
CAST=[dict(n='Edward',st='edward',f=(0.47, 0.34, 0.64),job="You are shy and very gentle. Compliment every dish quietly, and help cut anyone's food who asks."),
 dict(n='The Hedge Dancer',st='topiary',f=(0.5, 0.48, 0.94),job='You are a work of art. Strike a pose whenever someone takes a photo.'),
 dict(n='Kim',st='kim',f=(0.42, 0.4, 0.76),job='You make everything sparkle. Add a little decoration to the table before dessert.'),
 dict(n='The Cul de Sac',st='suburb',f=(0.45, 0.5, 0.9),job='You know all the gossip. Share one harmless rumour about the cook.'),
 dict(n='The Castle',st='castle',f=(0.45, 0.5, 0.94),job='You are a bit spooky and very old. Tell a short ghost story between courses.'),
 dict(n='The New Haircut',st='haircut',f=(0.48, 0.5, 0.92),job='You love a makeover. Give everyone at the table a new nickname.')]
GSTOCK=[CREAM,(236,240,240)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def snip(p,x,y,s=1.):
    """a little pair of scissors, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y+6*s,x-6*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x+6*s,y+6*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.lines([(x-10*s,y+8*s,x+12*s,y-26*s),(x+10*s,y+8*s,x-12*s,y-26*s)],INK,3)
SHAPES=['A dog','A fish','A crown','A swan','A tree','A heart','A star','A rabbit','A hat','A boat']
def card(p,n):
    c1=(SKY,PINK)[n];c2=(PINK,SKY)[n]
    p.text(90,240,'Tear it','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'SHAPE IT WITH NO SCISSORS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a shape below in secret. You have one minute to tear and fold a paper napkin into that shape, with no scissors and no words. The first person to guess it scores a point, and so do you. Nobody gets it, and the napkin goes on show anyway.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SHAPES TO MAKE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(SHAPES):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SCISSORS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(156,152,160),2)
        for q in range(5):snip(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points sweeps up the napkin bits and does the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,MINTL,9801,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT;H=p.on((60,56,70))
    for i,c_ in enumerate((PEACH,LEMON,MINTL,LILAC,ROSE)):p.block(i*496,0,i*496+496,2020,c_,0,1.,0)
    p.text(1240,540,'Ding dong!','Pacifico',400,p.on(PINK),'ms',2150);p.text(1240,930,'WELCOME TO THE STREET','JosefinSans',150,H,'ms',2100,wt=700,sp=4)
    for i,t in enumerate(('Hedges shaped','Dogs clipped','Hair by appointment')):
        x=430+i*810;p.block(x-350,1040,x+350,1420,WHITE,350//2,1.);p.box(x-350,1040,x+350,1420,p.on(PINK),7,175);q=wrap(t,'JosefinSans',100,560,700)
        for j,l in enumerate(q):p.text(x,1260-(len(q)-1)*56+j*112,l,'JosefinSans',100,H,'ms',600,wt=700)
    p.text(1240,1640,'Please ring with your elbow.','BarlowCondensed-Medium',130,H,'ms',2000);p.text(1240,1840,'EDWARD SCISSORHANDS TONIGHT, WITH DINNER','JosefinSans',100,p.on((150,50,90)),'ms',2200,wt=700)
    p.bleed(S('suburb'),(0,0,.9385,1),0,2020,2480,1488,1.12)
    return p.out('door-black' if low else 'door')
def paper(R,seed,n=8):
    """a real folded and cut circle of paper: cuts in one wedge, unfolded n times. 1 where the paper is left"""
    s=2;N=2*R*s;r=np.random.default_rng(seed);yy,xx=np.mgrid[0:N,0:N].astype(np.float32);xx=(xx-N/2)/(N/2);yy=(yy-N/2)/(N/2);d=np.hypot(xx,yy);a=np.arctan2(xx,yy);w=np.pi/n;f=np.abs((a%(2*w))-w)                     # 0 to w, folded
    X=d*np.cos(f);Y=d*np.sin(f);m=(d<.97-.05*np.cos(f/w*np.pi)).astype(np.float32)
    k=np.tan(w)
    for i,q in enumerate(np.linspace(.2,.86,6)):          # cuts from one fold, then the other
        h=r.uniform(.045,.07);e=q*k*r.uniform(.45,.62)
        if i%2:m[(np.abs(X-q)/h+Y/e)<1]=0
        else:t=q*k-Y;m[(np.abs(X-q)/h+t/e)<1]=0
    m[(X>.9)&(Y<.05)]=0
    for q,z in((.33,.03),(.6,.036),(.78,.03)):m[np.hypot(X-q,Y-q*k*.5)<z*r.uniform(.8,1.1)]=0
    return cv2.resize(m,(2*R,2*R),interpolation=cv2.INTER_AREA)
def snowy(p,x,y,R,seed,n=8,col=(250,250,252)):
    m=paper(R,seed,n)
    if p.low:p.paint(cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((5,5))),TONER,.9,x-R,y-R);return
    sh=blur(np.pad(m,40),9)*.4;p.paint(sh,(16,24,56),1.,x-R-40+8,y-R-40+14,False);p.paint(m,col,1.,x-R,y-R,False)
def show(low):
    p=Page(2480,3508,NIGHTB,9803,low,tex='Paper006',amt=1.2,folds=(1754,));p.CREDIT=CREDIT;W=p.on(WHITE)
    for x,y,R,s,n in((1240,1640,900,3,8),(340,420,290,4,6),(2130,410,300,5,8),(330,2690,290,6,8),(2150,2700,290,7,6),(1240,330,210,8,6),(180,1560,170,9,6),(2300,1700,150,10,6),(800,2990,140,11,6),(1680,2990,140,12,6)):snowy(p,x,y,R,s,n)
    lw=p.low;p.low=False;p.cut(S('snow'),(.18,0,.8,1),760,700,1240,1640,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.2,credit=False,shadow=.3);p.low=lw
    p.draw(lambda d:d.ellipse((1240-392,1640-362,1240+392,1640+362),outline=255,width=22),WHITE if not p.low else TONER)
    p.text(1240,2780,'It snows every time','Pacifico',150,W,'ms',1120)
    p.text(1240,3260,'CUT BY EDWARD. NO SCISSORS WERE BORROWED','JosefinSans',84,W,'ms',2200,wt=700,sp=3);p.text(1240,3380,'Cut round the big one and hang it over the table','BarlowCondensed-Medium',90,W,'ms',2100);p.text(2440,3480,CREDIT,'CourierPrime-Regular',22,W,'rs')
    return p.out('show-black' if low else 'show')
def heart(cx,cy,s):
    t=np.linspace(0,2*np.pi,90);x=16*np.sin(t)**3;y=13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t);return [(cx+u*s,cy-(v+2.5)*s) for u,v in zip(x,y)]
def front(p,k,c):
    poly(p,heart(300,272,17.2),BISC,1.,10,p.on(BISC2))
    if not p.low:
        g=np.random.default_rng(k);H=heart(0,0,1)
        for i in range(0,90,6):
            x,y=H[i];p.draw(lambda d:d.ellipse((300+x*15.6-5,272+y*15.6-5,300+x*15.6+5,272+y*15.6+5),fill=255),BISC2,.8)
    M=heart(.5,.5,.0306);p.cut(S(c['st']),face(c['f'],1.05),430,410,300,262,lambda d,w,h:d.polygon([(x*w,y*h) for x,y in M],fill=255),0,1.12)
    q=[(300+(x-.5)*430,262+(y-.5)*410) for x,y in M];p.draw(lambda d:d.line(q+q[:1],fill=255,width=8,joint='curve'),p.on(WHITE,TONER))
    p.text(602,138,'BAKED WITH CARE','JosefinSans',52,p.on((150,50,90)),'ls',510,wt=700);p.block(586,176,1120,352,WHITE,14,1.);p.box(586,176,1120,352,p.on((150,50,90)),4,14);p.text(602,436,c['n'],'Pacifico',62,INK,'ls',510);p.text(602,500,'Handle gently','BarlowCondensed-Medium',46,INK,'ls',510)
def back(p,k,c):
    p.block(0,0,CW,F,(252,248,240),0,1.,0);p.text(60,114,'Neighbourly secret','Pacifico',70,p.on((150,50,90)),'ls',700);p.text(1120,110,c['n'],'Oswald',46,INK,'rs',350,wt=600);p.lines([(60,152,1120,152)],p.on(PINK),6);job(p,c,60,190,1060,60,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'Tell the whole street by Tuesday.','BarlowCondensed-Medium',48,p.on((150,50,90)),'ls',1060)
SH=[('Castle dust',(178,176,190)),('Hedge',(120,170,110)),('Peg\'s blush',(240,166,170)),('Lawn at noon',(250,226,130)),('Cul de sac',(160,206,226)),('First snow',(246,248,252))]
def invite(k):
    p=Page(IW,IH,(254,244,240),9840+k,tex='Paper001',amt=.4);p.CREDIT=SHORT;R=(170,60,100)
    p.block(0,0,IW,340,ROSE,0,1.);p.text(540,170,'I called today!','Pacifico',130,R,'ms',900);p.text(540,302,'AND I BROUGHT SAMPLES','JosefinSans',50,R,'ms',900,wt=700,sp=5)
    p.text(540,412,'Just popping in to see','JosefinSans',54,INK,'ms',900,wt=600);p.lines([(120,600,960,600)],R,4)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f'],1.25),720,576,540,930,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.12);p.draw(lambda d:[d.ellipse((540-q,930-q*.8,540+q,930+q*.8),outline=255,width=w) for q,w in((368,16),(392,4))],R)
    for i,(n,c_) in enumerate(SH):x=140+i*160;p.cut_dot(x,1332,52,c_,(150,130,140),4);p.text(x,1424,n,'BarlowCondensed-Medium',36,INK,'ms',150)
    for y,s in((1560,'HOST'),(1670,'WHEN')):p.text(110,y,s,'JosefinSans',50,R,'ls',wt=700);p.lines([(350,y+18,970,y+18)],R,3)
    p.text(540,1780,'Dinner on the patio, with '+the(CAST[k]['n']),'JosefinSans',50,INK,'ms',920,wt=600);p.text(540,1862,'EDWARD SCISSORHANDS, AFTER','JosefinSans',56,R,'ms',920,wt=700);p.text(1050,1905,SHORT,'CourierPrime-Regular',16,INK,'rs');return p
TABLE=(30,28,40);ORDER="chicken skewers|green goddess platter|meatloaf|glazed ham|cherry pie|pink lemonade"
META={'host': 'the neighbour throwing the welcome barbecue', 'door': ('Door sign: ding dong', 'Pastel stripes and a still of the street from the film. Hedges shaped, dogs clipped, hair by appointment. Please ring with your elbow.'), 'show': ("Edward's paper snow", 'A sheet of cut paper snowflakes with a still of the dance in the snow in the middle. Cut out the big one and hang it over the table.'), 'place': ('Heart biscuit place cards', 'Six heart shaped biscuits with the photo inside, and a neighbourly secret on the back'), 'game': ('Tear it', 'Tear a paper napkin into a secret shape with no scissors while the table guesses, then scissors for the food'), 'whole': "The Edward Scissorhands kit laid out flat: a pastel street door sign, Edward's paper snow, heart biscuit place cards, a tear it game card and a beauty lady's calling card", 'inside': ['The pastel street for the door', "Edward's paper snow, ready to cut out", 'A heart biscuit and a secret for each guest', 'A tear it card for the table', "A calling card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
