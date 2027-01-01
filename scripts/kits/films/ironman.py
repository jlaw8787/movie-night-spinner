"""Iron Man (2008). A billionaire weapons maker is taken captive, builds a suit of armour to escape, then rebuilds it better at home.
Showpiece: the three official cards he was told to stick to, and what he wrote instead. Door: the workshop noticeboard, days since the robot used the fire extinguisher. Place: an engraved steel plate, proof that you have a heart. Game: workshop build. Invite: the cheeseburger receipt."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Iron Man (2008)";KEY='iron-man-2008';PRE='im'
STILLS={'tony':(90,),'pepper':(44,),'rhodey':(75,),'obadiah':(23,),'yinsen':(47,),'suit':(70,),'garage':(63,),'heart':(67,)
}
CREDIT="Iron Man (2008), Paramount Pictures and Marvel Studios. Still via TMDB.";SHORT='Iron Man (2008). Still via TMDB.'
INK=(26,24,26);RED=(176,32,32);GOLD=(226,178,60);ARC=(96,196,236);CREAM=(242,240,236);DARK=(22,20,24)
S=lambda i:f'im-{i}'
CONC=(70,74,80);YEL=(246,196,40);STEEL=(188,192,196)
stock=lambda k:STEEL
NAME=dict(x=620,y=306,w=450,s=116)
FIELDS=dict(guest=dict(x=560,y=1238,w=700,s=112,f='felt',rot=-1,col=[26,24,26],a='m'),host=dict(x=440,y=1372,w=480,s=92,col=[26,48,142]),day=dict(x=440,y=1482,w=290,s=92,col=[26,48,142]),time=dict(x=760,y=1482,w=170,s=92,col=[26,48,142]))
CAST=[dict(n='Tony',st='tony',f=(.53,.37,.74),job='You are a genius and you know it. Explain how you would improve every dish.'),
 dict(n='Pepper',st='pepper',f=(.68,.3,.56),job='You keep everything running. Make sure the night stays on schedule, and take out the trash.'),
 dict(n='Rhodey',st='rhodey',f=(.47,.42,.84),g=1.3,job='You are the loyal friend. Eye somebody else\'s plate and say: next time.'),
 dict(n='Obadiah',st='obadiah',f=(.63,.25,.48),job='You want to run the whole show. Bring the pizza, then try to sit at the head of the table.'),
 dict(n='Yinsen',st='yinsen',f=(.47,.44,.86),job='You are kind and wise. Ask someone what they would do with a second chance.'),
 dict(n='The Suit',st='suit',f=(.41,.33,.64),job='You are shiny and strong. Carry the heaviest dish to the table, and land it gently.')]
GSTOCK=[CREAM,(232,232,236)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def arc(p,x,y,s=1.):
    """a little reactor ring, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-22*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-10*s,y-10*s,x+10*s,y+10*s),outline=255,width=3),INK,1.)
def card(p,n):
    c1=(RED,GOLD)[n];c2=(GOLD,RED)[n]
    p.text(90,240,'Workshop build','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'SIXTY SECONDS. WHATEVER IS ON THE TABLE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. You have sixty seconds to build an invention out of anything on the table, like napkins, spoons and corks. Then pitch it to the table in one sentence: what it is and what it does. Everyone else scores it out of five. Highest total wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'INVENTIONS','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Inventor '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(150,150,154),2)
    p.text(90,1450,'BEST INVENTION','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'REACTORS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,150,154),2)
        for q in range(5):arc(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score cleans the workshop. And the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def stripes(p,x0,y0,x1,y1,s=90):
    wipe(p,x0,y0,x1,y1);p.block(x0,y0,x1,y1,YEL,0,1.,5);p.draw(lambda d:hazard(d,x0,y0,x1,y1,s),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else CONC,7501,low,tex='Paper006',amt=1.3);p.CREDIT=CREDIT;W=p.on(CREAM);Y=p.on(YEL)
    if not low:p.C*=(1+.09*noise(3508,2480,420,4)+.02*noise(3508,2480,5,6))[...,None]
    stripes(p,0,0,2480,130);p.text(1240,380,'DAYS SINCE THE ROBOT','Oswald',230,W,'ms',2240,wt=700);p.text(1240,610,'USED THE FIRE EXTINGUISHER','Oswald',230,W,'ms',2240,wt=700)
    for i,x in enumerate((700,1260)):
        p.block(x,690,x+520,1390,(20,20,24),30,1.,10);p.text(x+260,1290,'0','ArchivoBlack',640,W if i else p.on((100,100,106)),'ms');
        if not low:p.lines([(x,1040,x+520,1040)],(60,62,68),10)
    p.bleed(S('garage'),(0,0,1,1),0,1480,2480,1220,1.15);stripes(p,0,1440,2480,1490,40);stripes(p,0,2690,2480,2740,40)
    p.text(1240,2950,'FLIGHT TEST IN PROGRESS','Oswald',190,Y,'ms',2200,wt=700);p.text(1240,3100,'Start at ten per cent. That goes for the chilli too.','BarlowCondensed-Medium',116,W,'ms',2200)
    p.text(1240,3290,'IRON MAN TONIGHT, WITH DINNER','Oswald',130,W,'ms',2200,wt=600);stripes(p,0,3378,2480,3508);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (40,42,52),7503,low,tex='Paper006',amt=.9);p.CREDIT=CREDIT
    if not low:p.C*=(1+.1*noise(3508,2480,600,4))[...,None]
    def base(q,n,a):
        for i in range(0 if q.low else 8):q.lines([(60,330+i*96,q.W-60,330+i*96)],(190,206,222),3)
        q.lines([(60,214,q.W-60,214)],(214,110,104),5);q.text(70,160,'OFFICIAL STATEMENT','Oswald',92,INK,'ls',900,wt=600);q.text(q.W-70,160,f'CARD {n} OF 3','CourierPrime-Bold',56,INK,'rs')
        for i,t in enumerate(a):q.text(80,400+i*128,t,'CourierPrime-Bold',88,INK,'ls',q.W-160)
    def one(q):
        base(q,1,('I was on my yacht.','All night. Fifty guests','will swear to it.'));q.hand(1090,410,'which yacht?','GochiHand',110,RED,3,3,560);q.hand(900,712,'I would remember fifty guests','GochiHand',100,RED,-1,4,1000)
    def two(q):
        base(q,2,('The man in the metal suit','is my bodyguard.','I am not a hero type.'));q.strike([(76,500),(560,492),(980,506)],RED,12);q.hand(1160,560,'he wishes','GochiHand',120,RED,2,5,600);q.hand(1230,664,'ok, that one is fair','GochiHand',96,RED,1,6,640)
    p.slip(1180,620,1960,940,-3,(250,248,240),one,5);p.slip(1310,1440,1960,940,2.4,(252,249,240),two,6)
    def three(q):
        for i in range(0 if q.low else 12):q.lines([(60,330+i*96,q.W-60,330+i*96)],(190,206,222),3)
        q.lines([(60,214,q.W-60,214)],(214,110,104),5);q.text(70,160,'OFFICIAL STATEMENT','Oswald',92,INK,'ls',900,wt=600);q.text(q.W-70,160,'CARD 3 OF 3','CourierPrime-Bold',56,INK,'rs')
        q.text(80,340,'Nothing else to report. Thank you, no questions.','CourierPrime-Bold',66,INK,'ls',q.W-160);q.strike([(70,322),(700,310),(1400,328),(1980,316)],RED,13)
        q.hand(q.W//2,690,'"I am','PermanentMarker',320,(24,22,28),-2,7,1300,'m',.97,bold=7);q.hand(q.W//2,1040,'Iron Man."','PermanentMarker',380,(24,22,28),-2,8,1800,'m',.97,bold=7)
    p.slip(1240,2320,2100,1240,-1.4,(253,250,242),three,7)
    p.photo(S('tony'),(0,0,1,1),900,506,620,3150,1.6,1.04,border=28,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    W=p.on(CREAM);p.text(1180,3140,'ALL HE HAD TO DO','Oswald',140,W,'ls',1180,wt=600);p.text(1180,3290,'WAS STICK TO THE CARDS','Oswald',140,p.on(GOLD),'ls',1180,wt=600);p.text(1180,3415,'Back to you, and back to the burgers.','BarlowCondensed-Medium',88,W,'ls',1180)
    return p.out('show-black' if low else 'show')
def arcword(p,t,cx,cy,r,a0,a1,z,col,f='Oswald',wt=600):
    """letters round a circle, from a0 to a1 in degrees"""
    w=[width(c,f,z,wt) for c in t];s=np.cumsum([0]+w);m=s[-1]
    for c,x,v in zip(t,s,w):
        a=np.radians(a0+(a1-a0)*(x+v/2)/m);p.text(cx+r*np.cos(a),cy+r*np.sin(a),c,f,z,col,'mm',wt=wt,rot=-np.degrees(a)-90)
def front(p,k,c):
    K=p.on((52,54,60))
    if not p.low:
        n=noise(1,F,1.6,k+3)[0]*.028+noise(1,F,7,k+4)[0]*.02;g=np.linspace(1.08,.86,F)*(1+n);p.C*=g[:,None,None];xx=np.arange(CW);p.C*=(1+.12*np.exp(-((xx-760)/160)**2))[None,:,None]
    p.box(24,24,CW-24,F-24,K,5,18)
    for x in(58,CW-58):
        for y in(58,F-58):
            p.cut_dot(x,y,18,(150,154,160),K,4);p.lines([(x-10,y-8,x+10,y+8)],K,5)
    cx,cy=310,F//2;p.cut_dot(cx,cy,222,(150,156,162),K,5)
    arcword(p,'MALIBU WORKSHOP',cx,cy,200,-158,-22,30,K)
    p.lines([(cx+190*np.cos(a),cy+190*np.sin(a),cx+212*np.cos(a),cy+212*np.sin(a)) for a in np.linspace(.15,np.pi-.15,26)],K,5)
    if not p.low:p.draw(lambda d:d.ellipse((cx-182,cy-182,cx+182,cy+182),fill=255),(190,234,250),1.,8)
    p.draw(lambda d:d.ellipse((cx-180,cy-180,cx+180,cy+180),outline=255,width=5),K);p.cut(S(c['st']),face(c['f'],1.),344,344,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06))
    eng=lambda y,t,z:(None if p.low else p.text(842,y+3,t,'Oswald',z,(232,236,240),'ms',520,wt=600),p.text(840,y,t,'Oswald',z,K,'ms',520,wt=600))
    eng(140,'PROOF THAT',78);p.block(600,172,1090,348,(246,247,246),10,1.);p.box(600,172,1090,348,K,5,10);eng(440,'HAS A HEART',78);p.text(840,492,c['n'].upper()+' EDITION','ShareTechMono',34,K,'ms',430);p.text(310,F-30,SHORT,'CourierPrime-Regular',13,K,'ms')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,126,RED,0,1.,5);p.text(60,92,'Your upgrade','Oswald',80,p.on(GOLD),'ls',660,wt=600);p.text(CW-60,90,c['n'],'BarlowCondensed-Bold',48,p.on(CREAM),'rs',400);job(p,c,60,162,1060,59,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Top secret. Do not hold a press conference.','BarlowCondensed-Bold',46,p.on(RED),'ls',1060)
def invite(k):
    p=Page(IW,IH,RED,7540+k,tex='Paper006',amt=.9);p.CREDIT=SHORT;c=CAST[k]
    for i in range(-2,14):p.draw(lambda d:d.polygon([(i*160,0),(i*160+80,0),(i*160-240,IH),(i*160-320,IH)],fill=255),(150,24,24),.6)
    x0,x1=90,990;Z=[(x0+i*30,60+(16 if i%2 else 0)) for i in range(31)]+[(x1-i*30,1700-(16 if i%2 else 0)) for i in range(31)]
    p.draw(lambda d:d.polygon([(a+12,b+16) for a,b in Z],fill=255),(50,6,6),.5,12);poly(p,Z,(250,249,244),1.,3)
    M='CourierPrime-Bold';p.text(540,160,'BURGERS FIRST','ArchivoBlack',92,INK,'ms',800);p.text(540,216,'then the press. then everything else','CourierPrime-Regular',42,INK,'ms',800);p.lines([(130,244,950,244)],INK,4)
    p.photo(S(c['st']),face(c.get('fi',c['f']),800/620),800,620,540,584,0,c.get('g',1.06),border=8)
    for i,(a,b) in enumerate((('1 x CHEESEBURGER','YES'),('1 x ANOTHER ONE','YES'),('3 MONTHS IN A CAVE','VOID'))):p.text(140,970+i*54,a,M,46,INK,'ls',560);p.text(940,970+i*54,b,M,46,INK,'rs')
    p.lines([(130,1100,950,1100)],INK,4);p.text(140,1146,'ORDER FOR','CourierPrime-Bold',34,INK,'ls');p.lines([(140,1260,940,1260)],INK,3)
    for y,s in((1366,'SERVED BY'),(1476,'PICK UP')):p.text(140,y,s,M,44,INK,'ls',270);p.lines([(430,y+22,940,y+22)],INK,3)
    r=np.random.default_rng(k+4);q=150
    while q<920:n=int(r.integers(4,13));p.block(q,1540,q+n,1650,INK,0,1.);q+=n+int(r.integers(5,12))
    p.text(540,1796,'IRON MAN, WITH DINNER','Oswald',88,GOLD,'ms',900,wt=700);p.text(540,1862,'Happy at the wheel. Eat in the car.','BarlowCondensed-Medium',50,CREAM,'ms',900);return p
TABLE=(26,22,24);ORDER="canapes|flatbread|cheeseburgers|rib eye|cupcakes|whisky sour"
META={'host':'a genius inventor with a very good kitchen','door':('Door sign: days since','The workshop noticeboard: zero days since the robot used the fire extinguisher, with the flight test in the garage from the film'),'show':('The official cards','The three cards he was told to stick to at the press conference, his notes all over them, and what he wrote on the last one'),'place':('Steel plate place cards','Six engraved steel plates, proof that your guest has a heart, with the photo in the ring and an upgrade on the back'),'game':('Workshop build','Build an invention from table things in sixty seconds and pitch it, then reactors for the food'),'whole':'The Iron Man kit laid out flat: a workshop noticeboard door sign, the official cards, steel plate place cards, a workshop build game card and a burger receipt invite','inside':['A workshop noticeboard for the door','The official cards, ignored','A steel plate and an upgrade for each guest','A workshop build card for the table',"A burger receipt for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
