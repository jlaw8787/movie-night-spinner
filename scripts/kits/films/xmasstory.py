"""A Christmas Story (Christmas in Hohman, Indiana, sometime around 1940; the film gives no year). Ralphie wants one thing for Christmas, a Red Ryder BB gun, and everyone tells him he'll shoot his eye out.
Showpiece: Ralphie's theme, What I want for Christmas, marked in red with a C+. Door: the side of the crate the major award came in. Place: a leg lamp with the photo in its shade. Game: the dare ladder, dare up to the triple dog dare. Invite: a secret decoder message with its decoder pin."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="A Christmas Story (1983)";KEY='a-christmas-story-1983';PRE='xs'
STILLS={
 'ralphie':(1,),
 'santa':(4,),
 'farkus':(12,),
 'soap':(3,),
 'house':(20,),
 'tree':(13,),
 'lap':(0,),
 'yard':(11,)
}
CREDIT="A Christmas Story (1983), Metro-Goldwyn-Mayer. Still via TMDB.";SHORT='A Christmas Story (1983). Still via TMDB.'
INK=(34,30,32);RED=(178,32,38);GRN=(30,86,58);CREAM=(248,242,226);WOOD=(206,166,112);DWOOD=(120,84,46);GOLD=(222,168,70);NAVY=(26,34,64);LINE=(150,180,214);PINK=(238,176,196);SKIN=(236,200,170)
S=lambda i:f'xs-{i}'
CAST=[dict(n='Ralphie',st='ralphie',crop=(0.3,0.0,0.72,0.82),g=1.0,job='You want one thing for Christmas and you will not stop hinting. Steer every conversation back to it. Push your glasses up while you think.'),
 dict(n='Department Store Santa',st='santa',crop=(0.0,0.0,0.5,0.86),g=1.0,job='You have had a very long day. Ask each guest what they want, then send them on before they finish. Ho ho ho, but tired.'),
 dict(n='Scut Farkus',st='farkus',crop=(0.0,0.0,0.56,0.92),g=1.0,job='You are the bully from down the street, and it is all bluster. Grin at people a lot. If anyone stands up to you, back down at once.'),
 dict(n='The Bar of Soap',st='soap',crop=(0.36,0.0,0.92,0.82),g=1.1,job='Any time someone says a word they should not, clear your throat and look at them. You taste terrible and you know it.'),
 dict(n='The Parker House',st='house',crop=(0.32,0.14,0.86,0.82),g=1.1,job='You are the house on the corner, warm and noisy. Make everyone welcome. Warn them about the furnace. It has a temper.'),
 dict(n='The Christmas Tree',st='tree',crop=(0.52,0.0,1.0,0.9),g=1.4,job='You are the Christmas tree. Stand tall and be admired. Gasp quietly every time a present is opened.')]
stock=lambda k:CREAM
NAME=dict(x=600,y=330,w=500,s=112)
GSTOCK=[CREAM,(242,246,240)]
DISH=dict(x=150,y=(820,920),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1350,w=640,s=96,f='felt',rot=-1,col=[248,242,226],a='m'),host=dict(x=340,y=1520,w=560,s=66,col=[248,242,226]),day=dict(x=340,y=1615,w=300,s=66,col=[248,242,226]),time=dict(x=780,y=1615,w=170,s=66,col=[248,242,226]))
def solid(p,fn,fill,edge,w=5):
    """a flat shape: filled in colour, and an ink edge that also prints on the black only version"""
    if not p.low:p.draw(fn,fill,1.)
    im=Image.new('L',(p.W,p.H),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on(edge,TONER),.95)
def lamp(p,cx,top,s,photo=None,ss=None):
    """the leg lamp: a fringed shade, a stockinged leg, a black shoe on a little base. photo=(still,crop,gain) fills the shade"""
    ss=ss or s;sw,sb,sh=100*ss,160*ss,170*ss;y1=top+sh
    shade=[(cx-sw,top),(cx+sw,top),(cx+sb,y1),(cx-sb,y1)]
    L=[(cx-40*s,y1),(cx+44*s,y1),(cx+34*s,y1+90*s),(cx+18*s,y1+170*s),(cx+12*s,y1+214*s),(cx-6*s,y1+214*s),(cx-14*s,y1+170*s),(cx-30*s,y1+90*s)]
    solid(p,lambda d:d.polygon(L,fill=255),SKIN,INK,max(3,int(3*s)))
    im=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(im)
    for k in range(-40,40):d.line((cx+k*14*s-200*s,y1,cx+k*14*s+200*s,y1+400*s),fill=255,width=max(1,int(1.6*s)));d.line((cx+k*14*s+200*s,y1,cx+k*14*s-200*s,y1+400*s),fill=255,width=max(1,int(1.6*s)))
    mk=Image.new('L',(p.W,p.H),0);ImageDraw.Draw(mk).polygon(L,fill=255);q=np.asarray(im,np.float32)*np.asarray(mk,np.float32)/255/255
    b=q.nonzero()
    if len(b[0]):y0,y9,x0,x9=b[0].min(),b[0].max()+1,b[1].min(),b[1].max()+1;p.paint(blur(q[y0:y9,x0:x9],.6),p.on((60,40,40),TONER),.55,x0,y0)
    shoe=[(cx-14*s,y1+206*s),(cx+16*s,y1+206*s),(cx+30*s,y1+236*s),(cx+50*s,y1+244*s),(cx+50*s,y1+252*s),(cx-10*s,y1+252*s),(cx-14*s,y1+240*s)]
    solid(p,lambda d:d.polygon(shoe,fill=255),(30,28,30),INK,max(3,int(2*s)))
    solid(p,lambda d:d.rounded_rectangle((cx-70*s,y1+252*s,cx+70*s,y1+276*s),int(6*s),fill=255),(70,60,50),INK,max(3,int(2*s)))
    if photo:
        st,cr,g=photo;W,H=int(2*sb),int(sh);p.cut(st,cr,W,H,cx,top+sh/2,lambda d,w,h:d.polygon([(w/2-sw*w/W,0),(w/2+sw*w/W,0),(w,h),(0,h)],fill=255),0,g)
    else:solid(p,lambda d:d.polygon(shade,fill=255),(244,214,150),INK,max(3,int(3*s)))
    p.draw(lambda d:d.polygon(shade,outline=255,width=max(3,int(3*s))),INK)
    p.draw(lambda d:[d.line((cx-sb+i*sb/9,y1,cx-sb+i*sb/9,y1+18*s),fill=255,width=max(2,int(2.5*s))) for i in range(19)],p.on((40,30,20),TONER))
    return y1
def door(low):
    p=Page(2480,3508,WOOD if not low else (250,250,250),711,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    PL=(640,1290,1960,2730,3150,3450)
    p.lines([(0,y,2480,y) for y in PL],p.on(DWOOD,TONER),6)
    p.lines([(0,y+8,2480,y+8) for y in PL],p.on((230,196,150),(200,200,200)),3)
    p.text(1240,420,'FRAGILE','BowlbyOne',380,p.on(RED,TONER),'ms',1640,sp=20)
    p.text(1240,560,'THIS SIDE UP. HANDLE WITH CARE','Oswald',90,p.on(INK,TONER),'ms',2100,wt=600,sp=8)
    for x in(190,2290):p.draw(lambda d,x=x:d.polygon([(x,180),(x-70,300),(x-26,300),(x-26,420),(x+26,420),(x+26,300),(x+70,300)],fill=255),p.on(INK,TONER))
    p.photo(S('house'),(.0,.0,1,1),1860,1046,1240,1360,-1.5,1.05,border=28,tapes=((-.92,-1,-30),(.92,-1,30)))
    def label(q):
        q.text(60,110,'SHIP TO','Oswald',50,INK,'ls',400,wt=600,sp=4);q.text(60,210,'The Parker House, Hohman, Indiana','DMSerifDisplay',80,INK,'ls',1500)
        q.lines([(60,250,1540,250)],INK,3)
        q.text(60,340,'CONTENTS','Oswald',50,INK,'ls',400,wt=600,sp=4);q.text(60,440,'One major award. Some assembly.','DMSerifDisplay',80,INK,'ls',1500)
        q.stamp('A MAJOR AWARD INSIDE',1180,560,-4,56,RED)
    p.slip(1240,2350,1620,640,1.2,(246,240,224),label,51)
    R=('Bumpus hounds wait outside.','Mind the furnace. It has a temper.')
    for i,t in enumerate(R):p.text(1240,2880+i*140,t,'DMSerifDisplay',92,p.on(INK,TONER),'ms',2100)
    p.text(1240,3330,'A CHRISTMAS STORY TONIGHT, WITH DINNER','BowlbyOne',84,p.on(GRN,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(150,40,44) if not low else (250,250,250),713,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    def theme(q):
        q.lines([(0,y,q.W,y) for y in range(300,q.H-40,96)],q.on(LINE,(205,205,205)),3);q.lines([(200,0,200,q.H)],q.on((222,120,120),(180,180,180)),3)
        for y in(260,1100,1940):q.draw(lambda d,y=y:d.ellipse((60,y-34,128,y+34),fill=255),q.on((150,40,44),(230,230,230)))
        q.hand(240,190,'Ralph Parker',font='Schoolbell',size=72,col=PENCIL,seed=1,w=600)
        q.hand(240,282,'What I want for Christmas',font='Schoolbell',size=88,col=PENCIL,seed=2,w=1100)
        T=['What I want for Christmas is a Red Ryder','BB gun, the one with a compass in the','stock and a thing that tells time.','It is a very useful present. A boy could','use it for protection, and for finding his','way home, and for knowing what time','dinner is. I would look after it very well','and I would never point it at anybody.','Everybody should have one. It would be','the best Christmas present ever made.']
        for i,t in enumerate(T):q.hand(240,474+i*96,t,font='Schoolbell',size=70,col=PENCIL,seed=10+i,w=1500)
        q.draw(lambda d:d.ellipse((1310,30,1630,260),outline=255,width=9),q.on(RED,TONER),.9)
        q.hand(1470,200,'C+',font='covered-by-your-grace',size=180,col=RED,seed=41,a='m',w=280,bold=5)
        q.hand(240,1520,'Very neat. Too many ands.',font='covered-by-your-grace',size=74,col=RED,seed=42,w=1300,rot=-1)
        q.hand(240,1630,'P.S. You\'ll shoot your eye out.',font='covered-by-your-grace',size=92,col=RED,seed=43,w=1300,rot=-1.5,bold=3)
        q.hand(1080,1820,'an A+, surely?',font='Schoolbell',size=56,col=PENCIL,seed=44,w=500,rot=4)
        q.strike([(1070,1800),(1460,1790)],q.on(PENCIL,TONER),4)
    p.slip(1240,1230,1720,2000,-1.6,(252,252,246),theme,61)
    p.photo(S('lap'),(.0,.0,1,1),980,551,700,2800,-4,1.0,border=18,tapes=((0,-1,86),))
    p.photo(S('soap'),(.0,.0,1,1),980,551,1780,2850,3.5,1.0,border=18,tapes=((0,-1,94),))
    p.text(1240,3330,'RALPHIE\'S THEME. MARKED BY MISS SHIELDS.','Oswald',64,p.on(CREAM,TONER),'ms',2100,wt=600,sp=6)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,RED,4,10);p.box(44,44,CW-44,F-44,GRN,2,8)
    lamp(p,296,40,.74,(S(c['st']),c['crop'],c['g']),1.55)
    p.lines([(600,380,CW-80,380)],INK,3)
    p.text(600,442,c['n'].upper(),'BowlbyOne',40,p.on(RED,TONER),'ls',500)
    p.text(600,492,'Fragile. Handle with care.','DMSerifDisplay',32,INK,'ls',500)
    p.text(600,130,'A MAJOR AWARD FOR','Oswald',36,p.on(GRN,TONER),'ls',500,wt=600,sp=5)
def back(p,k,c):
    p.box(30,30,CW-30,F-30,RED,4,10)
    p.text(70,128,'Your secret, triple dog sworn','DMSerifDisplay',54,p.on(RED,TONER),'ls',720);p.text(CW-70,124,c['n'],'Oswald',36,INK,'rs',330,wt=600)
    p.lines([(70,154,CW-70,154)],INK,4)
    job(p,c,70,230,1040,48,'DMSerifDisplay');p.text(70,500,'Tell no one. Not even your little brother.','DMSerifDisplay',32,p.on(GRN,TONER),'ls',1040)
RUNGS=[('TRIPLE DOG DARE',5,['Swap seats with the host for a whole course.','Talk like a dad fighting the furnace for twenty seconds. No bad words.']),
 ('TRIPLE DARE',4,['Accept a major award, with a thirty second speech.','Read out what you want for Christmas as if it were a school theme.']),
 ('DOUBLE DOG DARE',3,['Balance a spoon on your nose for five seconds.','Hold your arms straight out like a kid in a snowsuit for one minute.']),
 ('DOUBLE DARE',2,['Wear your napkin as bunny ears until the next course.','Do your best tired department store Santa.']),
 ('DARE',1,['Say fragile the Old Man\'s way, three times.','Eat your next bite with your eyes shut.'])]
def card(p,n):
    c1=(RED,GRN)[n]
    p.text(110,200,'The Dare Ladder','Limelight',150,c1,'ls',1440)
    p.text(110,272,'FOR TWO. CLIMB ALL THE WAY TO THE TRIPLE DOG DARE','Oswald',40,INK,'ls',1440,wt=600,sp=3)
    p.para(110,350,'Take turns. Pick a rung and read one of its dares to your partner. They do it and score the points, or chicken out and you score them. Tick each dare once it is used. Skipping the triple dare is a breach of etiquette.','DMSerifDisplay',44,1440,INK,1.28)
    p.box(100,640,1560,980,INK,4,4);p.box(112,652,1548,968,c1,2,2)
    p.text(150,720,'REPORT CARD: DINNER. LEG LAMPS, OUT OF FIVE','Oswald',38,c1,'ls',1360,wt=600,sp=3)
    for i in(0,1):
        for q in range(5):lamp(p,880+q*140,DISH['y'][i]-58,.2)
    x0,x1=150,250;y0,y1=1060,2160
    p.lines([(x0,y0,x0,y1),(x1,y0,x1,y1)],p.on(DWOOD,TONER),12)
    for r,(nm,pt,D) in enumerate(RUNGS):
        y=y0+60+r*215;p.lines([(x0,y,x1,y)],p.on(DWOOD,TONER),12)
        p.text(300,y-6,nm,'Oswald',46,c1,'ls',560,wt=600,sp=3);p.text(1550,y-6,str(pt)+(' POINTS' if pt>1 else ' POINT'),'Oswald',40,INK,'rs',300,wt=600,sp=2)
        for j,t in enumerate(D):
            yy=y+62+j*64;p.box(300,yy-40,340,yy,INK,3);p.text(370,yy-4,t,'DMSerifDisplay',40,INK,'ls',1180)
    p.text(110,2250,'YOUR POINTS','Oswald',40,c1,'ls',380,wt=600,sp=3);p.box(400,2190,560,2270,INK,4)
    p.text(640,2250,'THEIRS','Oswald',40,c1,'ls',300,wt=600,sp=3);p.box(800,2190,960,2270,INK,4)
    p.para(1010,2215,['No flagpoles. No tongues on','anything cold. Most points wins.'],'DMSerifDisplay',36,540,INK,1.2)
IST=['ralphie','lap','farkus','soap','house','tree'];ICR=[(.0,.0,1,1)]*6;IG=[1.0,1.0,1.0,1.05,1.05,1.4]
MSG='DINNER AND A FILM';SH=3
INT=['wear your warmest coat','be good, Santa is watching','no bullies at the table','mind your language','follow the lights','dress up for the tree']
def pin(p,cx,cy,r):
    """the decoder pin: letters round the outside, numbers round the inside, set to this message"""
    if not p.low:p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),GOLD,1.)
    p.draw(lambda d:[d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=5),d.ellipse((cx-r*.72,cy-r*.72,cx+r*.72,cy+r*.72),outline=255,width=3),d.ellipse((cx-r*.42,cy-r*.42,cx+r*.42,cy+r*.42),outline=255,width=3)],INK)
    for i in range(26):
        a=2*np.pi*i/26;x,y=cx+np.sin(a)*r*.86,cy-np.cos(a)*r*.86;p.text(x,y+11,chr(65+i),'Oswald',30,INK,'ms',wt=700)
        x,y=cx+np.sin(a)*r*.57,cy-np.cos(a)*r*.57;p.text(x,y+9,str((i+SH)%26+1),'Oswald',26,INK,'ms',wt=500)
    p.text(cx,cy+12,'SECRET','Oswald',30,INK,'ms',wt=700,sp=2)
def invite(k):
    p=Page(IW,IH,NAVY,720+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.text(540,150,'SECRET MESSAGE','BowlbyOne',84,GOLD,'ms',900)
    p.text(540,214,'FOR MEMBERS ONLY. USE YOUR DECODER PIN','Oswald',34,CREAM,'ms',900,wt=500,sp=4)
    p.photo(S(IST[k]),ICR[k],600,338,370,470,(1.5,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    pin(p,850,470,190)
    p.text(540,770,'Decode it. Each number is one letter.','DMSerifDisplay',40,CREAM,'ms',860)
    for r,row in enumerate(('DINNER AND','A FILM')):
        bw,gp,sg=84,14,46;tw=sum(len(w)*(bw+gp)-gp for w in row.split())+sg*(len(row.split())-1);x=540-tw/2;y=830+r*210
        for w in row.split():
            for ch in w:
                n=(ord(ch)-65+SH)%26+1;p.block(x,y,x+bw,y+bw,CREAM,8);p.text(x+bw/2,y+62,str(n),'Oswald',50,NAVY,'ms',wt=700);p.lines([(x+6,y+bw+76,x+bw-6,y+bw+76)],CREAM,4);x+=bw+gp
            x+=sg-gp+gp
    p.lines([(220,1360,860,1360)],CREAM,3)
    p.text(540,1418,'PLAYING AS '+CAST[k]['n'].upper(),'Oswald',34,GOLD,'ms',860,wt=600,sp=3)
    for y,s in((1520,'HOST'),(1615,'WHEN')):p.text(160,y,s,'Oswald',32,GOLD,'ls',200,wt=600,sp=2);p.lines([(320,y+16,920,y+16)],CREAM,3)
    p.text(700,1615,'AT','Oswald',30,GOLD,'ls',wt=600)
    p.hand(540,1740,INT[k],'WaitingfortheSunrise',52,(200,200,220),.5,k,720,'m')
    p.text(540,1850,'Answer: '+MSG.lower()+'.','DMSerifDisplay',28,(140,150,180),'ma',rot=180)
    return p
TABLE=(120,30,36);ORDER='duck|turkey|malted|meatloaf|potato|cookie|prosciutto'
META={'host':'the Old Man, winner of a major award','door':('Door sign: the major award crate','The side of the crate the major award came in: fragile, this side up, ship to the Parker house in Hohman, Indiana. A Christmas Story tonight.'),'show':('Ralphie\'s theme','Ralphie\'s theme, What I want for Christmas, all about the BB gun with a compass in the stock, marked by Miss Shields with a C+ and a P.S.'),'place':('Leg lamp place cards with a secret job','Six leg lamps with a photo in the shade, and a secret job on the back, triple dog sworn'),'game':('The dare ladder','Dare your partner up five rungs to the triple dog dare, then leg lamps for the food'),'whole':'The A Christmas Story kit laid out flat: the major award crate door sign, Ralphie\'s marked theme, leg lamp place cards, a dare ladder card and a secret decoder message invite','inside':['A major award crate sign for the door','Ralphie\'s theme, marked','A leg lamp and a secret job for each guest','A dare ladder card for every two guests','A secret decoder message invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
