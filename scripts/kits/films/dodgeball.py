"""Dodgeball: A True Underdog Story (2004). A run-down gym and its misfit members enter a dodgeball tournament in Las Vegas to win the $50,000 that will save it from the flashy gym across the road.
Showpiece: Average Joe's tournament entry form, filled in by hand. Door: Average Joe's open for dinner. Place: a red dodgeball with the photo in it. Game: the hot seat, dodge three questions in a row. Invite: a ticket to the final."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Dodgeball: A True Underdog Story (2004)";KEY='dodgeball-a-true-underdog-story-2004';PRE='db'
STILLS={
 'team':(9,),
 'joes':(17,),
 'white':(7,),
 'booth':(16,),
 'face':(6,),
 'dive':(18,),
 'cobras':(3,),
 'arms':(1,)
}
CREDIT="Dodgeball: A True Underdog Story (2004), 20th Century Fox. Still via TMDB.";SHORT='Dodgeball (2004). Still via TMDB.'
INK=(26,24,30);YEL=(250,200,40);DYEL=(214,150,20);RED=(206,38,40);DRED=(150,24,28);PURP=(92,50,140);FLOOR=(214,168,110);CREAM=(250,246,234);GREY=(104,104,112);NAVY=(26,30,62)
S=lambda i:f'db-{i}'
CAST=[dict(n='Peter La Fleur',st='team',crop=(0.6,0.16,0.8,0.52),g=1.0,tm='AVERAGE JOE\'S',no='CAPTAIN',job='You own a gym that is falling apart and you are fine with it. Stay calm whatever happens. Tell one person they are perfect just the way they are.'),
 dict(n='White Goodman',st='white',crop=(0.56,0.05,0.8,0.45),g=1.0,tm='GLOBO GYM',no='OWNER',job='You own a very big gym and an even bigger opinion of yourself. Flex when you pass the salt. Offer someone a free personal training session.'),
 dict(n='Kate Veatch',st='joes',crop=(0.27,0.33,0.43,0.63),g=1.0,tm='AVERAGE JOE\'S',no='NEW SIGNING',job='You are a lawyer and very good with numbers. Check the bill twice. If anyone doubts you can throw, mention your eight years of softball.'),
 dict(n='Steve the Pirate',st='team',crop=(0.78,0.22,0.96,0.55),g=1.0,tm='AVERAGE JOE\'S',no='REGULAR',job='You are a pirate and nobody knows why. Talk like a pirate all night. Call yourself Steve, never I, as in Steve be wanting the gravy.'),
 dict(n='Cotton McKnight',st='booth',crop=(0.2,0.04,0.44,0.46),g=1.0,tm='COMMENTARY BOX',no='PLAY BY PLAY',job='You commentate sport for television. Call every course as if it is the final. Give each dish its chances out loud before anyone eats.'),
 dict(n='Pepper Brooks',st='booth',crop=(0.6,0.0,0.86,0.44),g=1.0,tm='COMMENTARY BOX',no='COLOUR',job='You sit next to Cotton and agree with him, then say something nobody expected. At least once tonight, call something a bold strategy.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,240,250)]
DISH=dict(x=120,y=(1320,1560),w=560,s=40)
FIELDS=dict(guest=dict(x=560,y=1118,w=600,s=96,f='felt',rot=-1,col=[26,24,30],a='m'),host=dict(x=330,y=1266,w=560,s=70),day=dict(x=330,y=1376,w=300,s=70),time=dict(x=800,y=1376,w=170,s=70))
def wrench(p,x,y,s,col=INK,w=5,rot=-25,fill=None):
    """an open end spanner with a ring at the tail, outline only unless fill"""
    L,H=int(s*1.3),int(s*.5);im=Image.new('L',(L*2,H*2),0);d=ImageDraw.Draw(im);k=2;c=H
    d.rounded_rectangle((s*.3*k,c-s*.075*k,s*1.15*k,c+s*.075*k),int(s*.07*k),fill=255)
    d.ellipse((s*.04*k,c-s*.21*k,s*.46*k,c+s*.21*k),fill=255);d.ellipse((s*1.02*k,c-s*.12*k,s*1.26*k,c+s*.12*k),fill=255)
    d.ellipse((s*-.02*k,c-s*.09*k,s*.2*k,c+s*.09*k),fill=0);d.rectangle((0,c-s*.07*k,s*.1*k,c+s*.07*k),fill=0);d.ellipse((s*1.09*k,c-s*.055*k,s*1.19*k,c+s*.055*k),fill=0)
    A=np.asarray(im.resize((L,H),Image.LANCZOS),np.float32)/255
    m=A if fill is not None else np.clip(A-cv2.erode(A,np.ones((w,w),np.uint8)),0,1)*1.4
    D=int(np.hypot(L,H)/2)+6;M=cv2.getRotationMatrix2D((L/2,H/2),rot,1);M[:,2]+=(D-L/2,D-H/2);m=cv2.warpAffine(np.clip(m,0,1),M,(2*D,2*D))
    p.paint(m,p.c(fill if fill is not None else col),.95,x-D,y-D)
def ball(p,x,y,r,col=RED):
    """a rubber dodgeball, flat, with its pebbled diamonds"""
    if not p.low:
        p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),fill=255),col,1.)
        L=[]
        for k in range(-8,9):o=k*r/4;L+=[(x+o-r,y-r,x+o+r,y+r),(x+o+r,y-r,x+o-r,y+r)]
        im=Image.new('L',(p.W,p.H),0);ImageDraw.Draw(im).ellipse((x-r+8,y-r+8,x+r-8,y+r-8),fill=255)
        p.draw(lambda d:[d.line(l,fill=255,width=3) for l in L]+[d.bitmap((0,0),Image.eval(im,lambda v:255-v),fill=0)],DRED,.35)
    p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=max(5,int(r/40))),p.on(DRED,TONER))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else YEL,4101,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(0,0,2480,520,RED,0,1.)
    p.text(1240,370,'Average Joe\'s','Yellowtail',300,p.on(YEL,TONER),'ms',2100)
    p.text(1240,700,'OPEN TONIGHT FOR DINNER','FugazOne',140,p.on(RED,TONER),'ms',2200)
    p.photo(S('face'),(.0,.0,1,1),1840,1035,1240,1440,-1.2,1.0,border=30,tapes=((-.92,-1,-26),(.92,-1,26)))
    R=['Dodge, duck, dip, dive and dodge.','No balls thrown at the table.','Members only. Everyone is a member.']
    for i,t in enumerate(R):p.text(1240,2300+i*160,t,'BarlowCondensed-Bold',116,INK,'ms',2100)
    wrench(p,620,2920,300,INK,8,-18);wrench(p,1860,2920,300,INK,8,198)
    ball(p,1240,2930,150)
    p.block(0,3220,2480,3508,RED,0,1.)
    p.text(1240,3390,'DODGEBALL TONIGHT, WITH DINNER','FugazOne',96,p.on(YEL,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else FLOOR,4103,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    if not p.low:
        p.lines([(0,y,2480,y) for y in range(140,3508,230)],(176,128,80),4)
        p.draw(lambda d:d.ellipse((-900,2500,1400,4800),outline=255,width=30),(250,250,250),.75)
    def f(q):
        W=q.W
        q.block(0,0,W,300,RED,0,1.)
        q.text(80,140,'DODGEBALL TOURNAMENT. LAS VEGAS','FugazOne',86,q.on(CREAM,TONER),'ls',W-160)
        q.text(80,240,'TEAM ENTRY FORM. GRAND PRIZE $50,000. PLEASE PRINT CLEARLY','BarlowCondensed-Bold',52,q.on(YEL,TONER),'ls',W-160)
        def field(y,a,b,wd=1200,x=80):
            q.text(x,y,a,'BarlowCondensed-Bold',44,GREY,'ls',360);q.lines([(x+380,y+10,x+380+wd,y+10)],INK,3);q.hand(x+400,y-6,b,'ReenieBeanie',96,BIRO,-.5,int(y),w=wd-20)
        field(440,'TEAM NAME','Average Joe\'s');field(560,'HOME GYM','Average Joe\'s, the old one');field(680,'CAPTAIN','Peter La Fleur');field(800,'COACH','Patches O\'Houlihan')
        q.text(80,960,'PLAYERS','FugazOne',56,q.on(RED,TONER),'ls',600);q.lines([(80,985,1180,985)],INK,4)
        PL=['Peter La Fleur','Kate Veatch','Justin Redman','Gordon Pibb','Dwight Baumgarten','Owen Dittman']
        for i,t in enumerate(PL):y=1080+i*100;q.text(80,y,str(i+1),'BarlowCondensed-Bold',48,INK,'ls',60);q.lines([(140,y+10,1180,y+10)],(170,170,176),2);q.hand(160,y-4,t,'ReenieBeanie',84,BIRO,-.5,20+i,w=1000)
        q.text(80,1760,'TRAINING DONE. TICK ALL THAT APPLY','FugazOne',50,q.on(RED,TONER),'ls',1200);q.lines([(80,1785,W-80,1785)],INK,4)
        T=[('Dodging wrenches',1),('Dodging traffic',1),('The five Ds: dodge, duck, dip, dive and dodge',1),('Reading the rule book',0)]
        for i,(t,on) in enumerate(T):
            y=1880+i*96;q.box(90,y-50,146,y+6,INK,4,4);q.text(180,y,t,'BarlowCondensed-Medium',54,INK,'ls',W-280)
            if on:q.strike([(96,y-26),(116,y),(156,y-70)],BIRO,9)
        q.text(80,2330,'WHY ARE YOU ENTERING','FugazOne',50,q.on(RED,TONER),'ls',1200);q.lines([(80,2355,W-80,2355)],INK,4)
        q.hand(90,2460,'to save the gym. we need $50,000 in 30 days.','ReenieBeanie',84,BIRO,-.5,61,w=W-180)
        q.hand(90,2560,'qualified at the sub-regionals. by default.','ReenieBeanie',84,BIRO,-.5,62,w=W-180)
        q.block(80,2640,W-80,2840,(244,236,210),8,1.);q.box(80,2640,W-80,2840,INK,3,8)
        q.text(120,2715,'NOTE FROM THE COACH','BarlowCondensed-Bold',40,GREY,'ls',800)
        q.text(120,2800,'"If you can dodge a wrench, you can dodge a ball."','BarlowCondensed-Medium',62,INK,'ls',W-240)
        q.text(80,2970,'CAPTAIN','BarlowCondensed-Bold',44,GREY,'ls',300);q.lines([(300,2980,1100,2980)],INK,3);q.hand(320,2970,'P. La Fleur','NothingYouCouldDo',72,BIRO,-2,70,w=700)
        q.text(1220,2970,'DATE','BarlowCondensed-Bold',44,GREY,'ls',200);q.lines([(1360,2980,W-80,2980)],INK,3);q.hand(1380,2970,'day 30, nearly','ReenieBeanie',84,BIRO,-1,71,w=W-1480)
    p.slip(1240,1690,2160,3080,-1,CREAM,f,4111)
    p.photo(S('team'),(.0,.0,1,1),860,484,1880,1420,5,1.0,border=18,tapes=())
    p.draw(lambda d:[d.rounded_rectangle((1620,1060,1700,1320),40,outline=255,width=10),d.rounded_rectangle((1640,1110,1682,1340),20,outline=255,width=9)],(150,150,160))
    ball(p,2010,650,150)
    p.stamp('ENTRY RECEIVED',1880,2300,-8,96,RED)
    wrench(p,2150,3330,360,INK,9,-20,fill=(120,124,132))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    for i in range(5):y=150+i*60;p.lines([(40,y,140+i*12,y)],p.on(RED,TONER),6)
    ball(p,300,F/2,225)
    p.cut(S(c['st']),c['crop'],330,330,300,F/2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((300-165,F/2-165,300+165,F/2+165),outline=255,width=6),p.on(CREAM,TONER))
    p.lines([(560,272,CW-60,272)],INK,4)
    p.text(560,330,c['n'].upper(),'FugazOne',40,INK,'ls',CW-620)
    p.text(560,395,c['tm'],'BarlowCondensed-Bold',40,p.on(PURP if c['tm']=='GLOBO GYM' else RED,TONER),'ls',CW-620)
    p.text(560,450,c['no'],'BarlowCondensed-Medium',38,GREY,'ls',CW-620)
    p.text(CW-60,110,'LAS VEGAS','FugazOne',38,p.on(DYEL,TONER),'rs',400)
def back(p,k,c):
    p.block(0,0,CW,30,RED,0)
    p.text(60,135,'Your game plan','FugazOne',62,INK,'ls',600);p.text(CW-60,128,c['n'].upper(),'BarlowCondensed-Bold',38,RED,'rs',420)
    p.lines([(60,165,CW-60,165)],INK,4)
    job(p,c,60,240,1060,50,'BarlowCondensed-Medium');p.text(60,510,'Dodge every question about it.','BarlowCondensed-Bold',38,RED,'ls',1060)
Q0=['Did you eat the last meatball?','Are you any good at dodgeball?','Who is the best cook at this table?','Have you ever dodged a wrench?','What is in your pockets right now?','Who would win, you or the host?','Did you wash your hands?','What is your worst habit?','Where were you last Saturday night?','Do you like this dinner?','How old are you, really?','Why should you pick the film?']
Q1=['Have you ever been to Las Vegas?','What did you have for lunch?','Who here would you pick first?','Can you do a push up right now?','Are you wearing odd socks?','What is your secret talent?','Who is your favourite person here?','Did you bring dessert?','What time did you get up today?','Would you join Globo Gym?','How many dodgeballs can you hold?','Do you snore?']
def card(p,n):
    c1=(RED,PURP)[n];Q=(Q0,Q1)[n]
    ball(p,230,250,160,c1)
    p.text(230,280,'THE','FugazOne',90,p.on(CREAM,TONER),'ms',260)
    p.text(430,260,'HOT SEAT','FugazOne',190,INK,'ls',1150)
    p.text(440,350,'DODGE THREE QUESTIONS IN A ROW. A GAME FOR TWO','BarlowCondensed-Bold',46,c1,'ls',1140)
    p.para(90,520,'One player takes the hot seat. The other fires questions from the list, fast. The hot seat must dodge every one: no yes, no no, no straight answer, and no pause longer than a count of three. Dodge three in a row and you score a hit. Answer one, or freeze, and you swap. First to five hits picks the film.','BarlowCondensed-Medium',50,1480,INK,1.3)
    p.text(90,880,'WAYS TO DODGE','FugazOne',44,c1,'ls',600)
    for i,t in enumerate(('answer with a question','change the subject','praise the asker','tell a long story')):
        x=90+i*372;p.box(x,920,x+350,1010,c1,4,45);p.text(x+175,978,t,'BarlowCondensed-Bold',38,INK,'ms',320)
    p.box(80,1110,780,1760,INK,4,0);p.block(80,1110,780,1180,c1,0,1.)
    p.text(110,1160,'WRENCHES FOR THE FOOD','FugazOne',40,p.on(CREAM,TONER),'ls',640)
    p.text(110,1240,'One to five. Fill them in','BarlowCondensed-Medium',38,GREY,'ls',640)
    for i in(0,1):
        for q in range(5):wrench(p,170+q*124,DISH['y'][i]+92,118,INK,4,-35)
    p.text(80,1880,'HITS','FugazOne',60,c1,'ls',300)
    for j,s in enumerate(('YOU','THEM')):
        y=1990+j*120;p.text(80,y,s,'BarlowCondensed-Bold',46,INK,'ls',150)
        for q in range(5):x=280+q*100;p.cut_dot(x,y-16,34,(255,255,255),INK,4)
    p.text(860,1150,'FIRE THESE','FugazOne',50,c1,'ls',700);p.lines([(860,1175,1580,1175)],INK,4)
    for i,t in enumerate(Q):
        y=1250+i*82;p.text(860,y,str(i+1),'FugazOne',38,c1,'ls',60);p.text(930,y,t,'BarlowCondensed-Medium',42,INK,'ls',650)
    p.text(GW/2,2290,('Nobody makes you answer. Nobody.','It is a bold strategy. Let\'s see if it pays off.')[n],'BarlowCondensed-Bold',44,c1,'ms',1480)
IST=['face','team','arms','booth','dive','cobras'];ICR=[(.0,.0,1,1)]*3+[(.0,.0,1,.6)]+[(.0,.0,1,1)]*2;IG=[1.0]*6
def invite(k):
    p=Page(IW,IH,NAVY,4140+k,tex='Paper006',amt=.45);p.CREDIT=SHORT
    def t(q):
        W=q.W
        q.block(0,0,W,250,RED,0,1.)
        q.text(W/2,110,'ADMIT ONE','FugazOne',88,q.on(YEL,TONER),'ms',W-80)
        q.text(W/2,200,'DODGEBALL TOURNAMENT. LAS VEGAS','BarlowCondensed-Bold',44,q.on(CREAM,TONER),'ms',W-80)
        q.photo(S(IST[k]),ICR[k],760,428,W/2,510,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
        q.text(W/2,800,'THE FINAL. DINNER AND A FILM','FugazOne',44,INK,'ms',W-100)
        q.text(W/2,860,'Average Joe\'s v Globo Gym. Courtside seats.','BarlowCondensed-Medium',42,INK,'ms',W-100)
        q.text(70,980,'TICKET HOLDER','BarlowCondensed-Bold',30,GREY,'ls',300);q.lines([(70,1030,W-70,1030)],INK,3)
        q.text(W/2,1095,'PLAYING AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',38,q.on(RED,TONER),'ms',W-100)
        for yy,s in((1160,'HOST'),(1270,'WHEN')):q.text(70,yy,s,'BarlowCondensed-Bold',32,GREY,'ls',160);q.lines([(240,yy+12,W-70,yy+12)],INK,3)
        q.lines([(0,1360,W,1360)],GREY,2)
        for x in range(20,W,36):q.lines([(x,1360,x+18,1360)],CREAM,4)
        for j,(a,b) in enumerate((('SECTION','J'),('ROW','5'),('SEAT',str(k+1)))):x=150+j*300;q.text(x,1440,a,'BarlowCondensed-Bold',30,GREY,'ms',240);q.text(x,1540,b,'FugazOne',80,INK,'ms',240)
        q.text(W/2,1620,'No balls thrown in the stands.','BarlowCondensed-Medium',36,GREY,'ms',W-100)
    p.slip(540,940,940,1680,-1,CREAM,t,4150+k)
    return p
TABLE=(70,40,100);ORDER='dodgeball meatballs|pot pie|steak and eggs|underdog|protein|cooler|dip platter'
META={'host':'the captain of Average Joe\'s','door':('Door sign: Average Joe\'s, open for dinner','Average Joe\'s open tonight for dinner, with the team in their jerseys: dodge, duck, dip, dive and dodge, no balls thrown at the table. Dodgeball tonight.'),'show':('Average Joe\'s tournament entry form','The Las Vegas tournament entry form, filled in by hand: the team, Patches O\'Houlihan as coach, training done, why they are entering, and the coach\'s note about wrenches'),'place':('Dodgeball place cards with a secret job','Six red dodgeballs with the photo in the middle, the team and a secret job on the back'),'game':('The hot seat','Dodge three questions in a row without a straight answer to score a hit, then wrenches for the food'),'whole':'The Dodgeball kit laid out flat: the Average Joe\'s door sign, the tournament entry form, dodgeball place cards, a hot seat card and a ticket to the final invite','inside':['An Average Joe\'s sign for the door','The tournament entry form','A dodgeball and a secret job for each guest','A hot seat card for every two guests','A ticket to the final for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
