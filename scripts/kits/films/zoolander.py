"""Zoolander (2001). A really, really ridiculously good-looking male model is brainwashed by a fashion designer to carry out a plot, and has to work out what is going on.
Showpiece: the brochure for the Derek Zoolander Center for Kids Who Can't Read Good, with the building drawn to scale beside an ant. Door: the walk-off is on. Place: a model's comp card. Game: pull a face, the table names the look. Invite: a day spa gift voucher."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Zoolander (2001)";KEY='zoolander-2001';PRE='zl'
STILLS={
 'derek':(0,),
 'hansel':(17,),
 'mugatu':(20,),
 'matilda':(29,),
 'katinka':(31,),
 'maury':(26,),
 'walkoff':(7,),
 'model':(16,),
 'pod':(22,),
 'runway':(23,),
 'frap':(33,),
 'pair':(18,),
 'files':(28,)
}
CREDIT="Zoolander (2001), Paramount Pictures. Still via TMDB.";SHORT='Zoolander (2001). Still via TMDB.'
INK=(22,20,26);MRED=(204,34,46);DRED=(150,20,32);PINK=(232,72,138);GRN=(126,190,44);SILV=(150,154,164);BLU=(38,120,200);YEL=(250,204,44);MINT=(204,232,220);DMINT=(54,128,108);CREAM=(252,250,246);GREY=(110,110,118)
S=lambda i:f'zl-{i}'
CAST=[dict(n='Derek Zoolander',st='derek',crop=(0.33,0.06,0.68,0.96),g=1.0,lk='Blue Steel',kn='cannot turn left',job='You are really, really ridiculously good-looking and you know it. You cannot turn left. If the salt is on your left, go the long way round.'),
 dict(n='Hansel',st='hansel',crop=(0.28,0.0,0.66,0.92),g=1.05,lk='so hot right now',kn='winning the walk-off',job='You are the hottest model in town and very relaxed about it. Agree with everyone, slowly. Tell at least one person at the table they are your hero.'),
 dict(n='Jacobim Mugatu',st='mugatu',crop=(0.36,0.2,0.6,0.68),g=1.05,lk='Derelicte',kn='a little white dog',job='You are the most important designer in the world. Hold something small and fluffy all night, a napkin will do. Call every dish so last season, then eat it.'),
 dict(n='Matilda Jeffries',st='matilda',crop=(0.3,0.08,0.58,0.62),g=1.0,lk='glasses on',kn='the hard questions',job='You are a journalist and you smell a story. Take notes on everyone\'s table manners. Ask one hard question every course, then write the answer down.'),
 dict(n='Katinka',st='katinka',crop=(0.56,0.08,0.84,0.66),g=1.05,lk='the cold stare',kn='Mugatu\'s right hand',job='You work for Mugatu and you never smile. Stand behind someone\'s chair when you talk to them. Fetch whatever the most important guest asks for, coldly.'),
 dict(n='Maury Ballstein',st='maury',crop=(0.16,0.0,0.84,1),g=1.0,lk='orange satin',kn='the agency',job='You are a model agent with a lot on your mind. Mop your brow often. Promise at least two people a big contract, then change the subject.')]
stock=lambda k:CREAM
NAME=dict(x=440,y=232,w=680,s=110)
GSTOCK=[CREAM,(244,246,250)]
DISH=dict(x=1010,y=(320,500),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1262,w=640,s=100,f='felt',rot=-1,col=[22,20,26],a='m'),host=dict(x=340,y=1420,w=560,s=74),day=dict(x=340,y=1534,w=300,s=74),time=dict(x=800,y=1534,w=170,s=74))
def frap(p,x,y,s,col=INK,fill=None,w=4):
    """an orange mocha frappuccino, flat: a tall cup, a dome lid and a straw"""
    B=[(x-s*.42,y-s*.55),(x+s*.42,y-s*.55),(x+s*.3,y+s*.75),(x-s*.3,y+s*.75)]
    if fill and not p.low:p.draw(lambda d:d.polygon(B,fill=255),fill,1.)
    p.draw(lambda d:d.polygon(B,outline=255,width=w),col)
    p.draw(lambda d:d.chord((x-s*.46,y-s*.95,x+s*.46,y-s*.15),180,360,outline=255,width=w),col)
    p.lines([(x-s*.48,y-s*.55,x+s*.48,y-s*.55),(x+s*.06,y-s*.95,x+s*.24,y-s*1.35),(x-s*.36,y+s*.05,x+s*.36,y+s*.05)],col,w)
def ant(p,x,y,s,col=INK):
    """a small ant, side on, feet on the line y"""
    y=y-s*.5;w=max(3,int(s/14))
    p.draw(lambda d:[d.ellipse((x-s*1.1,y-s*.3,x-s*.3,y+s*.28),fill=255),d.ellipse((x-s*.34,y-s*.16,x+s*.12,y+s*.14),fill=255),d.ellipse((x+s*.12,y-s*.3,x+s*.5,y+s*.06),fill=255)],col)
    L=[]
    for dx in(-.55,-.05,.45):L+=[(x-s*.1,y,x-s*.1+dx*s*.55,y-s*.32),(x-s*.1+dx*s*.55,y-s*.32,x-s*.1+dx*s*1.0,y+s*.5)]
    L+=[(x+s*.42,y-s*.22,x+s*.6,y-s*.62),(x+s*.6,y-s*.62,x+s*.86,y-s*.56)]
    p.lines(L,col,w)
def building(p,x,y,k,col,w=5):
    """the Center, drawn plain: k is the scale. x,y is the bottom left corner"""
    a=lambda X,Y:(x+X*k,y-Y*k)
    P=[a(0,0),a(0,60),a(14,60),a(14,74),a(64,74),a(64,60),a(90,60),a(90,0)]
    p.draw(lambda d:d.line(P+P[:1],fill=255,width=w),col)
    L=[]
    for i in range(3):
        for j in range(2):X,Y=8+i*26,24+j*20;L+=[(*a(X,Y),*a(X+16,Y)),(*a(X,Y+12),*a(X+16,Y+12)),(*a(X,Y),*a(X,Y+12)),(*a(X+16,Y),*a(X+16,Y+12))]
    L+=[(*a(38,0),*a(38,16)),(*a(52,0),*a(52,16)),(*a(38,16),*a(52,16))]
    p.lines(L,col,max(2,w-2))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else MRED,2101,low,tex='Paper006',amt=.4);p.CREDIT=CREDIT
    if not p.low:
        for i in range(-1,5):
            for j in range(-1,8):
                cx,cy=i*620+(310 if j%2 else 0),j*520;p.draw(lambda d,cx=cx,cy=cy:d.ellipse((cx-330,cy-330,cx+330,cy+330),outline=255,width=16),DRED,.55)
    p.block(160,150,2320,3360,CREAM,10,1.)
    p.text(1240,360,'TONIGHT ONLY','JosefinSans',70,INK,'ms',1900,wt=700,sp=24)
    p.text(1240,720,'WALK-OFF','AbrilFatface',360,MRED,'ms',2000)
    p.text(1240,860,'Two models. One runway. Dinner after.','JosefinSans',80,INK,'ms',1900,wt=600)
    p.photo(S('walkoff'),(.0,.0,1,1),1760,990,1240,1520,-1.5,1.05,border=30,tapes=((-.92,-1,-26),(.92,-1,26)))
    p.lines([(360,2230,2120,2230)],INK,4)
    R=[('JUDGE','whoever cooked'),('DRESS CODE','Derelicte or better'),('THE RULE','no turning left at the table'),('PHONES','off. Pouts on.')]
    for i,(a,b) in enumerate(R):
        y=2370+i*150;p.text(980,y,a,'JosefinSans',62,MRED,'rs',600,wt=700,sp=6);p.text(1040,y,b,'DMSerifDisplay',84,INK,'ls',1200)
    p.lines([(360,2980,2120,2980)],INK,4)
    p.text(1240,3160,'ZOOLANDER TONIGHT, WITH DINNER','JosefinSans',76,INK,'ms',1900,wt=700,sp=10)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (214,230,244),2103,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    def br(q):
        W=q.W
        q.block(0,0,W,700,BLU,0,1.)
        q.text(110,150,'THE DEREK ZOOLANDER','JosefinSans',62,q.on(YEL,TONER),'ls',1900,wt=700,sp=14)
        q.text(100,330,'Center for Kids Who','AbrilFatface',150,q.on(CREAM,TONER),'ls',W-200)
        q.text(100,490,'Can\'t Read Good','AbrilFatface',150,q.on(CREAM,TONER),'ls',W-200)
        q.text(110,610,'AND WHO WANNA LEARN TO DO OTHER STUFF GOOD TOO','JosefinSans',54,q.on(YEL,TONER),'ls',W-220,wt=700)
        q.bleed(S('model'),(.0,.0,1,1),0,700,1300,732)
        q.text(1380,800,'A WORD FROM OUR FOUNDER','JosefinSans',40,BLU,'ls',840,wt=700,sp=4)
        q.text(1380,930,'"What is this?','DMSerifDisplay',84,INK,'ls',820);q.text(1380,1030,'A center for ants?"','DMSerifDisplay',84,INK,'ls',820)
        q.text(1380,1100,'Derek Zoolander, at the first model','JosefinSans',38,GREY,'ls',820,wt=500)
        q.para(1380,1200,'He was right. Children have to fit inside the building. Our new plans are three times bigger, and we measured.','JosefinSans',44,820,INK,1.3,wt=500)
        y=1510;q.text(100,y,'THE BUILDING, TO SCALE','JosefinSans',46,BLU,'ls',1100,wt=700,sp=4);q.lines([(100,y+24,W-100,y+24)],INK,4)
        building(q,140,2030,2.0,INK,4);ant(q,390,2010,40,INK)
        q.text(240,2100,'First model','JosefinSans',40,INK,'ms',400,wt=600);q.text(240,2150,'one ant wide','JosefinSans',36,GREY,'ms',400,wt=500)
        q.lines([(500,1900,610,1900)],q.on(PINK,TONER),8);q.draw(lambda d:d.polygon([(650,1900),(600,1870),(600,1930)],fill=255),q.on(PINK,TONER))
        q.text(570,1850,'x3','AbrilFatface',70,q.on(PINK,TONER),'ms',200)
        building(q,700,2030,6.0,BLU,6);ant(q,1290,2010,40,INK)
        q.text(970,2100,'What we need','JosefinSans',40,INK,'ms',500,wt=600);q.text(970,2150,'at least three times bigger','JosefinSans',36,GREY,'ms',600,wt=500)
        q.para(1420,1720,'Every door fits a whole child. Every chair fits a whole child. The ant is welcome to stay.','JosefinSans',44,880,INK,1.3,wt=500)
        y=2250;q.text(100,y,'CLASSES THIS TERM','JosefinSans',46,BLU,'ls',1100,wt=700,sp=4);q.lines([(100,y+24,W-100,y+24)],INK,4)
        C=[('Reading good','Mondays. Bring a book, or a magazine with you in it.'),('Turning left','Advanced. By appointment only.'),('Looks','Blue Steel, Le Tigre and Ferrari. Magnum by invitation.'),('Saying merman','Not mermaid. Merman. Practise at home.'),('Finding the files','They are in the computer. We checked.'),('Other stuff, good','Everything else. Also good.')]
        for i,(a,b) in enumerate(C):
            cx=100+i%2*1140;cy=2340+i//2*170;q.box(cx,cy,cx+60,cy+60,INK,5,8)
            if i in(0,2,5):q.strike([(cx+8,cy+28),(cx+26,cy+52),(cx+70,cy-6)],q.on(PINK,TONER),11)
            q.text(cx+90,cy+48,a,'DMSerifDisplay',62,INK,'ls',1000);q.text(cx+90,cy+112,b,'JosefinSans',38,GREY,'ls',1000,wt=500)
        q.block(0,2860,W,3100,YEL,0,1.)
        q.text(100,2945,'FOUNDED BY','JosefinSans',38,INK,'ls',600,wt=700,sp=4)
        q.text(100,3045,'Derek Zoolander, Hansel and Maury Ballstein','DMSerifDisplay',70,INK,'ls',W-200)
        q.lines([(0,3150,W,3150)],GREY,3)
        for x in range(30,W,44):q.lines([(x,3150,x+22,3150)],q.on(CREAM,(250,250,250)),5)
        q.text(100,3230,'ENROL NOW','AbrilFatface',70,BLU,'ls',600)
        q.text(640,3230,'Name','JosefinSans',44,INK,'ls',200,wt=600);q.lines([(780,3240,1560,3240)],INK,3)
        q.text(1640,3230,'Reads','JosefinSans',44,INK,'ls',200,wt=600)
        for j,t in enumerate(('good','not good')):xx=1800+j*210;q.box(xx,3190,xx+44,3234,INK,4,6);q.text(xx+60,3228,t,'JosefinSans',38,INK,'ls',180,wt=500)
    p.slip(1240,1754,2260,3300,-.8,CREAM,br,2111)
    p.text(1240,3470,'Pull out and keep. Or pin it up somewhere a child can reach.','JosefinSans',40,INK,'ms',2200,wt=600)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,INK,3,0)
    p.photo(S(c['st']),c['crop'],300,380,210,F/2+8,0,c['g'],border=12,credit=False)
    p.text(440,110,'TABLE MODELS','JosefinSans',34,MRED,'ls',400,wt=700,sp=10);p.text(CW-70,110,'No. '+str(k+1),'JosefinSans',34,GREY,'rs',200,wt=600)
    p.lines([(440,272,CW-70,272)],INK,3)
    p.text(440,318,c['n'].upper(),'JosefinSans',32,INK,'ls',CW-510,wt=700,sp=4)
    for j,(a,b) in enumerate((('LOOK',c['lk']),('KNOWN FOR',c['kn']))):
        y=382+j*66;p.text(440,y,a,'JosefinSans',28,GREY,'ls',230,wt=700,sp=3);p.text(690,y,b,'DMSerifDisplay',40,INK,'ls',CW-760)
    p.block(440,476,CW-70,488,MRED,0,1.)
def back(p,k,c):
    p.text(60,120,'Your brief from the agency','DMSerifDisplay',62,INK,'ls',760);p.text(CW-60,112,c['n'].upper(),'JosefinSans',30,MRED,'rs',380,wt=700)
    p.lines([(60,152,CW-60,152)],INK,3)
    job(p,c,60,226,1060,46,'DMSerifDisplay');p.text(60,505,'Keep it quiet. Keep the pout.','DMSerifDisplay',40,MRED,'ls',1060)
L0=[('Blue Steel','the famous one. Lips out, eyes hard'),('Le Tigre','a lot like Blue Steel. Fiercer'),('Ferrari','also like Blue Steel. Faster'),('Magnum','the one that stops things in mid air'),('Cake for ants','you have been served a very small slice'),('Last prawn','you want it. You are too polite'),('Seen the bill','someone ordered the lobster'),('Cold chips','you waited too long to start'),('Second helpings','you said no. You meant yes'),('Gravy on the shirt','you have only just noticed'),('Lemon in the water','sour, but stylish'),('The left turn','you have to turn left. You cannot')]
L1=[('Blue Steel','the famous one. Lips out, eyes hard'),('Le Tigre','a lot like Blue Steel. Fiercer'),('Ferrari','also like Blue Steel. Faster'),('Magnum','the one that stops things in mid air'),('Wrong fork','everyone else used the other one'),('Hot plate','you touched it. They warned you'),('Brain freeze','the ice cream got you'),('Surprise chilli','that was not a capsicum'),('Merman','someone said mermaid'),('Phone face','you have just read a text'),('Hand model','show off your best hand'),('Files found','they were in the computer')]
def card(p,n):
    c1=(MRED,PINK)[n];LK=(L0,L1)[n]
    p.para(90,150,'Take turns. Shut your eyes, point at a look below, then keep it secret. Pull that face and hold it for five seconds, no words, no clues. The first person to name the look scores one, and so do you. Nobody gets it, nobody scores. First to five picks the film.','JosefinSans',40,780,INK,1.32,wt=500)
    p.box(960,90,GW-70,680,INK,4,0);p.block(960,90,GW-70,150,c1,0,1.);p.text(990,136,'FRAPPUCCINOS FOR THE FOOD','JosefinSans',34,p.on(CREAM,TONER),'ls',600,wt=700)
    p.text(990,215,'Orange mocha. Fill them in, one to five','JosefinSans',30,GREY,'ls',600,wt=600)
    for i in(0,1):
        for q in range(5):frap(p,1050+q*112,DISH['y'][i]+96,56,INK,None,4)
    for i,(a,b) in enumerate(LK):
        cx=90+i%3*500;cy=740+i//3*250;p.box(cx,cy,cx+470,cy+222,INK,3,0)
        p.text(cx+24,cy+78,str(i+1),'AbrilFatface',58,c1,'ls',80);p.text(cx+100,cy+72,a,'DMSerifDisplay',50,INK,'ls',350)
        p.para(cx+26,cy+132,b,'JosefinSans',34,420,(70,70,78),1.2,wt=600)
    p.text(90,1930,'PULL A','JosefinSans',84,INK,'ls',800,wt=700,sp=20)
    p.text(80,2140,'FACE.','AbrilFatface',260,c1,'ls',900)
    p.text(GW-90,1900,'THE TABLE NAMES THE LOOK','JosefinSans',34,INK,'rs',620,wt=700)
    p.para(GW-90,1960,['If every look comes out','as the same face, you are','doing it right.'],'DMSerifDisplay',44,620,INK,1.25,'r')
    for j,s in enumerate(('YOU','THEM')):
        xx=90+j*760;p.text(xx,2270,s,'JosefinSans',36,INK,'ls',160,wt=700,sp=4)
        for q in range(5):p.box(xx+150+q*84,2214,xx+214+q*84,2278,INK,4,0)
IST=['pod','walkoff','model','runway','mugatu','frap'];ICR=[(.0,.0,1,1)]*4+[(.12,.0,.88,1),(.0,.0,1,1)];IG=[1.0]*6
INT=['cucumbers are on us','a walk-off may break out','bring something to read','dress code: Derelicte','small dogs welcome','frappuccinos at the door']
def invite(k):
    p=Page(IW,IH,MINT,2140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(90,90,990,1830,CREAM,40,1.);p.box(120,120,960,1800,DMINT,3,30)
    p.text(540,240,'GIFT VOUCHER','JosefinSans',38,DMINT,'ms',760,wt=700,sp=16)
    p.text(540,380,'Day Spa','DMSerifDisplay',150,INK,'ms',760)
    p.text(540,450,'ONE EVENING OF TOTAL RELAXATION','JosefinSans',32,INK,'ms',780,wt=600,sp=3)
    p.photo(S(IST[k]),ICR[k],720,405,540,710,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,990,'Treatments: dinner, a film, cucumber bites.','JosefinSans',38,INK,'ms',780,wt=500)
    p.hand(540,1080,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,740,'m')
    p.lines([(220,1290,860,1290)],INK,3)
    p.text(540,1350,'COMING AS '+CAST[k]['n'].upper(),'JosefinSans',34,MRED,'ms',780,wt=700,sp=3)
    for y,s in((1420,'HOST'),(1534,'WHEN')):p.text(190,y,s,'JosefinSans',32,DMINT,'ls',140,wt=700);p.lines([(340,y+14,900,y+14)],INK,3)
    p.text(540,1650,'No records will be played during your stay.','DMSerifDisplay',40,DMINT,'ms',760)
    for j in range(3):frap(p,440+j*100,1740,36,DMINT,None,3)
    return p
TABLE=(150,24,36);ORDER='orange mocha|vodka pasta|lamb cutlets|model cake|crudit|cucumber'
META={'host':'the really, really ridiculously good-looking one','door':('Door sign: the walk-off','A walk-off tonight, with a photo from the walk-off itself: judged by whoever cooked, dress code Derelicte or better, no turning left at the table. Zoolander tonight.'),'show':('The brochure for the Center for Kids Who Can\'t Read Good','The brochure for the Derek Zoolander Center for Kids Who Can\'t Read Good, with the building drawn to scale beside an ant, three times bigger, and the classes this term'),'place':('Model\'s comp card place cards with a secret job','Six model comp cards with a photo, a look and what they are known for, and a secret job on the back'),'game':('Pull a face','Shut your eyes, point at a look, pull it, and the table names it, then orange mocha frappuccinos for the food'),'whole':'The Zoolander kit laid out flat: the walk-off door sign, the brochure for the Center for Kids Who Can\'t Read Good, model comp card place cards, a pull a face card and a day spa voucher invite','inside':['A walk-off sign for the door','The brochure for the Center for Kids Who Can\'t Read Good','A model comp card and a secret job for each guest','A pull a face card for every two guests','A day spa gift voucher for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
