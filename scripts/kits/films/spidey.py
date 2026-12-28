"""Spider-Man (2002). Peter Parker, a shy student from Queens, is bitten by a spider, loses his uncle, and sells photos of his own masked self to the Daily Bugle while the Green Goblin goes after everyone he loves.
Showpiece: Peter's photo invoice to the Daily Bugle, marked up by the editor. Door: a Daily Bugle front page. Place: a press pass. Game: caption contest, a headline for each photo. Invite: a photo assignment slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Spider-Man (2002)";KEY='spider-man-2002';PRE='sp'
STILLS={
 'peter':(60,),
 'mj':(19,),
 'norman':(85,),
 'harry':(75,),
 'family':(73,),
 'camera':(82,),
 'ring':(16,),
 'goblin':(84,),
 'street':(54,),
 'crowd':(31,),
 'kiss':(78,),
 'balcony':(53,),
 'campus':(22,)
}
CREDIT="Spider-Man (2002), Columbia Pictures. Still via TMDB.";SHORT='Spider-Man (2002). Still via TMDB.'
INK=(24,24,30);SRED=(190,32,40);DRED=(120,20,28);SBLUE=(30,62,138);NEWS=(238,234,222);PAPER=(250,248,242);YEL=(246,226,140);GREY=(110,110,116)
S=lambda i:f'sp-{i}'
CAST=[dict(n='Peter Parker',st='peter',crop=(0.22,0.0,0.66,0.78),g=1.05,role='FREELANCE PHOTOGRAPHER',job='You are always late and you always have an excuse. Arrive at the table a little out of breath. Take a photo of every dish before anyone is allowed to eat it.'),
 dict(n='Mary Jane Watson',st='mj',crop=(0.2,0.06,0.62,0.81),g=1.05,role='ACTRESS. NEXT DOOR',job='You live next door and you have big plans. Mention your audition at least twice. Laugh, kindly, at the clumsiest thing anyone does tonight.'),
 dict(n='Norman Osborn',st='norman',crop=(0.18,0.0,0.74,1),g=1.1,role='OSCORP. BOARD BUSINESS',job='You run a science company and the board is on your back. Ask people how they are in a way that sounds a little too interested. Smile at the wrong moments.'),
 dict(n='Harry Osborn',st='harry',crop=(0.16,0.05,0.58,0.8),g=1.0,role='STUDENT. VERY RICH',job='Your father seems to like your best friend more than you. Say so once, as a joke. Then offer to pay for everything and pay for nothing.'),
 dict(n='Aunt May',st='family',crop=(0.52,0.0,0.84,0.57),g=1.05,role='FOREST HILLS, QUEENS',job='You worry about everyone. Ask whoever looks most tired if they are eating enough. Offer seconds before anyone has finished their firsts.'),
 dict(n='Uncle Ben',st='family',crop=(0.27,0.3,0.57,0.83),g=1.05,role='FOREST HILLS, QUEENS',job='You give good advice whether anyone asks or not. Pick one person and tell them something wise, gently. Then offer them a lift home.')]
stock=lambda k:PAPER
NAME=dict(x=440,y=330,w=640,s=112)
GSTOCK=[NEWS,(240,238,230)]
DISH=dict(x=990,y=(590,730),w=540,s=40)
FIELDS=dict(guest=dict(x=460,y=1148,w=500,s=92,f='felt',rot=-1,col=[24,24,30]),host=dict(x=460,y=1306,w=480,s=72),day=dict(x=460,y=1466,w=280,s=72),time=dict(x=800,y=1466,w=150,s=72))
def web(p,x,y,r,col=INK,w=3,fill=None):
    """a flat spider web: eight spokes and four rings"""
    A=[np.pi*i/4+np.pi/8 for i in range(8)]
    if fill and not p.low:p.draw(lambda d:d.polygon([(x+r*np.cos(a),y+r*np.sin(a)) for a in A],fill=255),fill,1.)
    L=[(x,y,x+r*np.cos(a),y+r*np.sin(a)) for a in A]
    for f in(.3,.55,.8,1.):
        P=[(x+r*f*np.cos(a),y+r*f*np.sin(a)) for a in A];L+=[(P[i][0],P[i][1],P[(i+1)%8][0],P[(i+1)%8][1]) for i in range(8)]
    p.lines(L,col,w)
def door(low):
    p=Page(2480,3508,NEWS,901,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    p.text(200,190,'FINAL EDITION','Oswald',56,INK,'ls',600,wt=600);p.text(2280,190,'NEW YORK. SATURDAY','Oswald',56,INK,'rs',800,wt=600)
    p.lines([(150,230,2330,230)],INK,6)
    p.text(1240,500,'The Daily Bugle','UnifrakturCook',300,INK,'ms',2100)
    p.lines([(150,570,2330,570),(150,586,2330,586)],INK,5)
    p.text(1240,830,'DINNER AND A','AbrilFatface',230,INK,'ms',2160)
    p.text(1240,1080,'FILM TONIGHT','AbrilFatface',250,p.on(SRED,TONER),'ms',2160)
    p.text(1240,1200,'Wall-crawler expected. Freelancers welcome. Editor unhappy as usual.','DMSerifDisplay',76,INK,'ms',2100)
    p.bleed(S('crowd'),(.0,.0,1,1),150,1290,2180,1226)
    p.lines([(150,1290,2330,1290),(150,2516,2330,2516)],INK,4)
    p.text(150,2590,'In the crowd: a masked man in red. Photo by our freelancer, who was somehow there again.','DMSerifDisplay',52,INK,'ls',2180)
    p.lines([(150,2640,2330,2640)],INK,3)
    C=[('HOUSE RULES','Take your shoes off at the door. Webs off the furniture. Anyone climbing the walls eats in the hall.'),('THE MENU','Tonight\'s dinner is on the table at seven. Photographs of the food will be sold to the highest bidder.'),('CORRECTION','The host is not Spider-Man. The host would like that printed in large type, page one.')]
    for i,(h,t) in enumerate(C):
        x=150+i*745;p.text(x,2730,h,'Oswald',62,p.on(SRED,TONER),'ls',680,wt=700);p.para(x,2810,t,'DMSerifDisplay',54,680,INK,1.3)
        if i:p.lines([(x-35,2690,x-35,3260)],INK,3)
    p.lines([(150,3300,2330,3300)],INK,6)
    p.text(1240,3410,'SPIDER-MAN TONIGHT, WITH DINNER','AbrilFatface',90,INK,'ms',2100)
    return p.out('door-black' if low else 'door')
ITEMS=[('1','Masked man in red, in action, self timer, 8 x 10','100.00','crap'),('2','The same, from the other side of the web','100.00','crap'),('3','The wall-crawler on a ledge, night, long exposure','100.00','crap'),('4','Spider-Man and the green flying man, the festival','200.00','better'),('5','Film, developing and chemicals','25.00',''),('6','Bus fare from Forest Hills and back','3.00','no')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (52,66,58),903,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def inv(q):
        q.text(90,170,'PETER PARKER','AbrilFatface',120,INK,'ls',1200);q.text(90,240,'PHOTOGRAPHY. FOREST HILLS, QUEENS, NEW YORK','Oswald',44,q.on(SRED,TONER),'ls',1200,wt=600)
        q.text(1820,170,'INVOICE','Oswald',96,INK,'rs',600,wt=700);q.text(1820,240,'No. 0001','CourierPrime-Bold',48,INK,'rs',600)
        q.lines([(90,290,1820,290)],INK,5)
        q.text(90,380,'TO','Oswald',40,GREY,'ls',200,wt=600)
        for i,t in enumerate(('Mr J. Jonah Jameson','Editor in Chief, The Daily Bugle','New York, New York')):q.text(90,450+i*64,t,'CourierPrime-Regular',52,INK,'ls',1100)
        q.text(1200,380,'TERMS','Oswald',40,GREY,'ls',300,wt=600);q.para(1200,450,'Cash, please. Rent is due on Friday.','CourierPrime-Regular',48,620,INK,1.3)
        y=720;q.block(90,y,1820,y+80,INK,0);q.text(120,y+56,'ITEM','Oswald',40,q.on(PAPER,TONER),'ls',200,wt=600);q.text(300,y+56,'DESCRIPTION','Oswald',40,q.on(PAPER,TONER),'ls',600,wt=600);q.text(1790,y+56,'AMOUNT, $','Oswald',40,q.on(PAPER,TONER),'rs',400,wt=600)
        for r,(n,d,a,m) in enumerate(ITEMS):
            yy=y+190+r*120;q.text(140,yy,n,'CourierPrime-Bold',52,INK,'ls');q.text(300,yy,d,'CourierPrime-Regular',46,INK,'ls',1060);q.text(1790,yy,a,'CourierPrime-Regular',52,INK,'rs')
            q.lines([(90,yy+40,1820,yy+40)],(190,186,176),3)
            if m:q.hand(1475,yy-4,m,'PermanentMarker',60,RED,-6,r,w=190,a='m')
        yy=y+190+6*120+60;q.text(1450,yy,'TOTAL','Oswald',56,INK,'rs',300,wt=700);q.text(1790,yy,'528.00','CourierPrime-Bold',60,INK,'rs')
        q.strike([(1580,yy-14),(1680,yy-26),(1800,yy-16)],RED,9)
        q.hand(1790,yy+120,'200 for all of them.','PermanentMarker',84,RED,-3,7,w=900,a='r')
        q.hand(1790,yy+220,'Freelance. Bring me more.','PermanentMarker',72,RED,-2,8,w=900,a='r')
        q.hand(90,yy+380,'still owed: the bus fare. and a box of christmas meat?','NothingYouCouldDo',58,PENCIL,-1,9,w=1300)
        q.text(90,yy+470,'Thank you for your business. Photos are the property of the photographer until paid for.','CourierPrime-Regular',40,GREY,'ls',1730)
    p.slip(1240,1330,1910,2290,-1.2,PAPER,inv,31)
    p.stamp('RECEIVED. THE DAILY BUGLE',760,1990,-7,64,RED)
    p.photo(S('camera'),(.1,.0,.9,1),860,574,620,2960,-5,1.05,border=22,tapes=((0,-1,92),))
    p.photo(S('goblin'),(.0,.0,1,1),900,506,1650,3060,3,1.0,border=22,tapes=((0,-1,86),))
    def tag(q):
        q.text(190,80,'ITEM 1','Oswald',44,INK,'ms',340,wt=700);q.hand(190,160,'self timer','ReenieBeanie',76,BIRO,-2,3,w=330,a='m')
    p.slip(880,2640,380,200,8,YEL,tag,33)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.block(40,40,CW-40,F-40,(244,242,236),22,1.);p.box(40,40,CW-40,F-40,INK,4,22)
    if not p.low:p.draw(lambda d:d.rounded_rectangle((40,40,CW-40,150),22,fill=255),SRED,1.);p.block(40,110,CW-40,150,SRED,0,1.)
    if p.low:p.box(40,40,CW-40,150,INK,4,0)
    p.draw(lambda d:d.rounded_rectangle((CW//2-80,62,CW//2+80,88),13,fill=None if p.low else 255,outline=255,width=4),p.on(PAPER,TONER),1.)
    p.text(80,128,'PRESS','Oswald',64,p.on(PAPER,TONER),'ls',300,wt=700);p.text(CW-80,126,'The Daily Bugle','UnifrakturCook',58,p.on(PAPER,TONER),'rs',420)
    p.cut(S(c['st']),c['crop'],290,290,225,330,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,185,370,475,INK,4)
    p.lines([(440,370,CW-80,370)],INK,3)
    p.text(440,418,c['role'],'Oswald',34,p.on(SRED,TONER),'ls',640,wt=600)
    p.text(440,462,'PASS FOR '+c['n'].upper()+'. No. '+str(1001+k),'CourierPrime-Bold',30,INK,'ls',640)
    r=np.random.default_rng(k+5);x=440;B=[]
    while x<CW-90:w=int(r.choice([3,3,6,9]));B.append((x,486,x,496));x+=w+5
    p.lines(B,INK,4)
def back(p,k,c):
    p.block(0,0,CW,24,SRED,0)
    p.text(60,130,'Your assignment','AbrilFatface',66,INK,'ls',700);p.text(CW-60,126,c['n'],'Oswald',38,p.on(SRED,TONER),'rs',380,wt=600)
    p.lines([(60,160,CW-60,160)],INK,4)
    job(p,c,60,236,1060,46,'CourierPrime-Regular');p.text(60,510,'Off the record. Tell no one.','DMSerifDisplay',34,p.on(SRED,TONER),'ls',1060)
PH=[('ring','goblin','street'),('camera','balcony','crowd')]
PCR={'ring':(.0,.08,1,.92),'goblin':(.0,.0,1,1),'street':(.0,.0,1,1),'camera':(.1,.0,.9,1),'balcony':(.0,.0,1,1),'crowd':(.0,.0,1,1)}
def card(p,n):
    c1=(SRED,SBLUE)[n]
    p.text(GW/2,110,'The Daily Bugle','UnifrakturCook',96,INK,'ms',1400)
    p.lines([(70,140,GW-70,140),(70,150,GW-70,150)],INK,3)
    p.text(GW/2,330,'CAPTION CONTEST','AbrilFatface',170,c1,'ms',1500)
    p.lines([(70,380,GW-70,380)],INK,3);p.text(GW/2,425,'A GAME FOR TWO OR THE WHOLE TABLE. ONE PEN EACH','Oswald',38,INK,'ms',1500,wt=600)
    p.lines([(70,450,GW-70,450)],INK,3)
    p.para(90,530,'Write the headline the Bugle would print over each photo, ten words or fewer. Read them out in your best editor voice. The table votes, and the best headline wins the photo. Most photos picks the film.','DMSerifDisplay',42,800,INK,1.28)
    p.box(950,480,1580,840,INK,4);p.block(950,480,1580,530,c1,0);p.text(1265,518,'FOOD CRITIC: SHADE A WEB','Oswald',34,p.on(PAPER,TONER),'ms',600,wt=600)
    for i in(0,1):
        for q in range(5):web(p,1036+q*122,DISH['y'][i]+56,34,INK,2)
    for r,k in enumerate(PH[n]):
        y=930+r*450
        p.photo(S(k),PCR[k],600,338,410,y+190,(-1.5,1.2,-1)[r],1.0,border=14,credit=True)
        p.text(790,y+60,'PHOTO '+str(r+1),'Oswald',40,c1,'ls',300,wt=700)
        p.text(790,y+150,'YOUR HEADLINE','Oswald',30,GREY,'ls',400,wt=600);p.lines([(790,y+220,1440,y+220)],INK,3);p.box(1480,y+130,1580,y+220,INK,3,6)
        p.text(790,y+300,'THEIRS','Oswald',30,GREY,'ls',400,wt=600);p.lines([(790,y+370,1440,y+370)],INK,3);p.box(1480,y+280,1580,y+370,INK,3,6)
        p.text(1580,y+60,'VOTES','Oswald',30,GREY,'rs',200,wt=600)
    p.lines([(70,2330,GW-70,2330)],INK,3)
    p.text(GW/2,2290,'Pictures of Spider-Man wanted. Pay is terrible.','DMSerifDisplay',40,INK,'ms',1500)
IST=['kiss','goblin','ring','street','balcony','camera'];ICR=[(.08,.0,.92,1),(.0,.0,1,1),(.0,.06,1,.94),(.0,.0,1,1),(.0,.0,1,1),(.1,.0,.9,1)];IG=[1.0]*6
ASG=['The kiss in the rain','The festival','The wrestling night','Forest Hills','The balcony','The web']
def invite(k):
    p=Page(IW,IH,(40,52,46),940+k,tex='Paper006',amt=.5);p.CREDIT=SHORT
    def slip(q):
        q.block(0,0,900,150,SRED,0,1.);q.text(450,90,'The Daily Bugle','UnifrakturCook',84,q.on(PAPER,TONER),'ms',820);q.text(450,135,'PHOTO ASSIGNMENT. COPY FOR THE PHOTOGRAPHER','Oswald',28,q.on(PAPER,TONER),'ms',820,wt=600)
        q.photo(S(IST[k]),ICR[k],720,405,450,420,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
        q.text(450,690,'JOB: '+ASG[k].upper()+'. AND DINNER AND A FILM','Oswald',32,INK,'ms',820,wt=600)
        for y,s in((902,'PHOTOGRAPHER'),(1062,'EDITOR'),(1222,'DUE')):
            q.text(60,y,s,'Oswald',30,GREY,'ls',300,wt=600);q.lines([(350,y+10,850,y+10)],INK,3)
        q.text(450,1330,'Bring a camera. Bring an appetite.','DMSerifDisplay',40,INK,'ms',820)
        q.text(450,1400,'ON ASSIGNMENT AS '+CAST[k]['n'].upper(),'Oswald',30,q.on(SRED,TONER),'ms',820,wt=600)
    p.slip(540,980,900,1460,-1,YEL,slip,950+k)
    p.text(540,1820,'Spider-Man tonight, with dinner','DMSerifDisplay',44,PAPER,'ms',900)
    return p
TABLE=(34,44,40);ORDER='thanksgiving roast|bugle|bone saw|kiss|pancake|arancini|leftover'
META={'host':'the editor who pays two hundred for the lot','door':('Door sign: the Daily Bugle front page','A Daily Bugle front page: dinner and a film tonight, wall-crawler expected, house rules and a correction that the host is not Spider-Man'),'show':('Peter\'s photo invoice','Peter Parker\'s typed invoice to the Daily Bugle for six photos and the bus fare, marked crap in red pen and knocked down to two hundred for the lot'),'place':('Press pass place cards with a secret job','Six Daily Bugle press passes with a photo and a secret assignment on the back'),'game':('Caption contest','Write the headline the Bugle would print over each photo, the table votes, then shade webs for the food'),'whole':'The Spider-Man kit laid out flat: a Daily Bugle front page, Peter\'s photo invoice, press pass place cards, a caption contest card and a photo assignment invite','inside':['A Daily Bugle front page for the door','Peter\'s photo invoice to the Bugle','A press pass and a secret assignment for each guest','A caption contest card for every two guests','A photo assignment slip for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
