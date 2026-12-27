"""Home Alone (1990). One house, one kid, one large cheese pizza.
Showpiece: the dinner plan, in crayon. Door: this house is not empty. Place: pizza box lids. Game: who cops it. Invite: a delivery docket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Home Alone (1990)';KEY='home-alone-1990';PRE='homealone'
STILLS={
 'house':(26,),
 'plan':(43, 0, 0, 0.9, 1),
 'tree':(51, 0, 0.2, 0.6, 0.87),
 'fan':(7, 0, 0.32, 0.42, 0.79),
 'kevin':(69,),
 'harry':(49,),
 'harryfire':(60,),
 'marv':(56,),
 'marley':(70,),
 'mum':(65,)
}
CREDIT='Home Alone (1990), 20th Century Fox. Still via TMDB.';SHORT='Home Alone (1990). Still via TMDB.'
RD=(188,30,36);GR=(24,92,58);CREAM=(250,243,226);INK=(34,28,28);GOLD=(232,178,64);SNOW=(238,243,247)
S=lambda i:f'homealone-{i}'
CAST=[dict(n='Kevin',st='kevin',crop=(0.25,0.15,0.7,0.95),g=1.0,job='You made your family disappear. Take the best seat, eat the dessert first and say sorry to nobody.'),
 dict(n='Harry',st='harry',crop=(0.15,0.0,0.68,0.95),g=1.0,job='You are the brains. Look around the room and quietly tell someone what you would take first.'),
 dict(n='Marv',st='marv',crop=(0.25,0.0,0.78,0.95),g=1.0,job='You always leave a calling card. Leave a tap running, or a light on, everywhere you go tonight.'),
 dict(n='Old Man Marley',st='marley',crop=(0.3,0.05,0.6,0.6),g=1.1,job='Everyone has heard something terrible about you. Say very little. Then do one very kind thing.'),
 dict(n='Mum',st='mum',crop=(0.22,0.1,0.78,1.0),g=1.0,job='You have forgotten something. Stop dead halfway through dinner, work out what it is and shout it.'),
 dict(n='The Tree',st='tree',crop=(.05,.0,.6,.95),g=1.2,job='You were here first. Wear something shiny all night. If anyone bumps you, make the ornament noise.')]
stock=lambda k:(CREAM,SNOW)[k%2]
NAME=dict(x=560,y=300,w=540,s=132)
GSTOCK=[CREAM,SNOW]
DISH=dict(x=170,y=(1976,2106),w=700,s=46)
FIELDS=dict(guest=dict(x=140,y=1064,w=800,s=150,f='felt',rot=1,col=[26,25,30]),day=dict(x=140,y=1226,w=440,s=104),time=dict(x=730,y=1226,w=220,s=104),host=dict(x=140,y=1384,w=800,s=104))
def bulbs(p,x0,y0,x1,y1,step=128,r=22):
    P=[(x,y0) for x in np.arange(x0,x1,step)]+[(x1,y) for y in np.arange(y0,y1,step)]+[(x,y1) for x in np.arange(x1,x0,-step)]+[(x0,y) for y in np.arange(y1,y0,-step)]
    p.lines([(x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0)],GR if not p.low else TONER,5)
    for c in range(4):p.draw(lambda d:[d.ellipse((x-r*.8,y-r,x+r*.8,y+r*1.2),fill=None if p.low else 255,outline=255,width=5) for i,(x,y) in enumerate(P) if i%4==c],(RD,GOLD,GR,(50,96,170))[c])
def door(low):
    p=Page(2480,3508,CREAM,51,low);p.CREDIT=CREDIT;bulbs(p,90,90,2390,3418)
    p.text(1240,480,'This house is','DMSerifDisplay',300,INK,'ms',2100);p.text(1240,850,'not empty','DMSerifDisplay',430,RD,'ms',2100)
    p.photo(S('house'),(.0,.0,1,1),1880,1040,1240,1520,0,1.1,border=26)
    p.text(1240,2290,'WE HEARD YOU ON THE STEPS. A FEW THINGS','Oswald',92,GR,'ms',2000,600,3)
    for i,(a,b) in enumerate((('FRONT STEPS','icy'),('BACK STEPS','also icy'),('DOORKNOB','use a sleeve'),('PIZZA','leave it on the mat, keep the change'))):y=2450+i*130;p.text(300,y,a,'Oswald',84,INK,'ls',wt=600,sp=1);w=width(a,'Oswald',84,600,1);p.lines([(x,y-6,x+8,y-6) for x in range(int(330+w),1160,34)],INK,7);p.text(1200,y,b,'DMSerifDisplay',100,RD,'ls',1000)
    p.lines([(300,2940,2180,2940)],GR,8);p.text(1240,3090,'HOME ALONE TONIGHT, WITH DINNER','Oswald',124,INK,'ms',1960,600,2);p.hand(1240,3270,'you guys give up yet? come in, it is cold','covered-by-your-grace',124,RD,-1,4,1900,'m');return p.out('door-black' if low else 'door')
def wax(p,L,col,w=16,seed=0):
    """a crayon line: thick, waxy, with gaps where it skipped over the paper"""
    r=np.random.default_rng(seed);im=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(im);Q=[]
    for a in range(len(L)-1):
        n=max(2,int(np.hypot(L[a+1][0]-L[a][0],L[a+1][1]-L[a][1])/34));Q+=[(L[a][0]+(L[a+1][0]-L[a][0])*t+r.normal(0,3.2),L[a][1]+(L[a+1][1]-L[a][1])*t+r.normal(0,3.2)) for t in np.linspace(0,1,n)]
    d.line(Q,fill=255,width=w,joint='curve');b=im.getbbox();b=(max(b[0]-4,0),max(b[1]-4,0),min(b[2]+4,p.W),min(b[3]+4,p.H));m=blur(np.asarray(im.crop(b),np.float32)/255,1.2);m*=np.clip(1.05-.55*(noise(*m.shape,3.2,seed+9)>.75)-.2*noise(*m.shape,8,seed+4),.15,1);p.paint(m,p.c(col),.9,b[0],b[1],False)
def show(low):
    p=Page(2480,3508,(252,250,240),53,low,folds=(1754,));p.CREDIT=CREDIT;C=[(200,36,40),(32,120,60),(34,74,170),(230,130,30),(120,60,150),(90,60,40)]
    h=lambda x,y,t,s=90,c=5,rot=0,a='l',w=None:p.hand(x,y,t,'GochiHand',s,C[c],rot,int(x+y),w,a,bold=5)
    h(1240,330,'MY DINNER PLAN',290,0,1,'m',2150);wax(p,[(330,390),(2150,370)],C[1],18,3);wax(p,[(360,424),(2110,408)],C[0],14,4)
    X0_,Y0_,X1,Y1=330,860,2130,2360
    for i,L in enumerate(([(X0_,Y0_),(X1,Y0_),(X1,Y1),(1500,Y1)],[(1200,Y1),(X0_,Y1),(X0_,Y0_)],[(1230,Y0_),(1230,1240)],[(1230,1480),(1230,1740),(X0_,1740)],[(1230,1740),(1540,1740)],[(1800,1740),(X1,1740)],[(X0_-90,Y0_+30),(1230,520),(X1+90,Y0_+30)])):wax(p,L,C[5],24,10+i)
    for k in range(6):wax(p,[(1500,1900+k*66),(2060,1900+k*66)],C[5],12,30+k)
    wax(p,[(1500,1880),(1500,2250)],C[5],12,40);wax(p,[(2060,1880),(2060,2250)],C[5],12,41)
    h(420,980,'KITCHEN',110,2);h(1330,980,'TV ROOM',110,2);h(420,1870,'DINING ROOM',110,2);h(1510,1860,'STAIRS',84,2);h(1350,2470,'FRONT DOOR',96,0,0,'m')
    # oven, table, telly, tree
    for L,c in (([(470,1080),(770,1080),(770,1400),(470,1400),(470,1080)],4),([(510,1190),(730,1190),(730,1360),(510,1360),(510,1190)],3)):wax(p,L,C[c],14,len(L)+c)
    for x in(540,620,700):wax(p,[(x+18*np.cos(a),1135+18*np.sin(a)) for a in np.linspace(0,6.6,12)],C[0],10,x)
    wax(p,[(800+320*np.cos(a),2080+130*np.sin(a)) for a in np.linspace(0,6.5,40)],C[3],18,7)
    for a in np.linspace(.3,6,6):x,y=800+220*np.cos(a),2080+76*np.sin(a);wax(p,[(x+38*np.cos(b),y+24*np.sin(b)) for b in np.linspace(0,6.6,14)],C[2],9,int(x))
    wax(p,[(1700,1090),(2020,1090),(2020,1320),(1700,1320),(1700,1090)],C[2],16,8);wax(p,[(1800,1090),(1740,1010)],C[2],10,9);wax(p,[(1880,1090),(1960,1010)],C[2],10,10)
    for k in range(3):w=60+k*44;y=1150+k*110;wax(p,[(1400,y-90),(1400-w,y+50),(1400+w,y+50),(1400,y-90)],C[1],18,60+k)
    wax(p,[(1400,1420),(1400,1500)],C[5],26,65);[wax(p,[(x,y),(x+4,y+4)],C[c],28,x) for x,y,c in((1370,1170,0),(1430,1280,3),(1350,1390,2),(1460,1380,0))]
    # the plan itself
    for x,y,t,c,q in((800,1180,'pizza here!',0,[(850,1210),(780,1250)]),(560,1600,'sundae bar',4,[(500,1640),(1000,1640)]),(1560,1500,'old film ON LOUD',0,[(1840,1430),(1850,1350)]),(1500,2325,'watch your step',0,[(1700,2250),(1740,2200)]),(500,2325,'no tarantulas on the table',1,[(800,2240),(800,2250)])):h(x,y,t,78,c,1);wax(p,q,C[c],12,x+y)
    wax(p,[(1350,2640),(1350,2510)],C[0],16,70);wax(p,[(1300,2560),(1350,2500),(1400,2560)],C[0],16,71);h(170,2740,'guests come in this way',100,0)
    p.photo(S('plan'),(.0,.0,1,1),760,475,1900,2960,3,1.1,border=34,tapes=((0,-1,88),))
    for i,(t,c) in enumerate((('7:00  dinner goes out',5),('7:05  Kevin gets a whole pizza',0),('7:30  film',5),('9:15  robbers',1),('9:16  no more robbers',1))):h(170,2870+i*106,t,96,c,.5,w=1200)
    h(1880,3380,'this is it. do not get scared now',84,2,-1,'m',1000);h(170,3440,'by me, aged 8',84,4);return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.draw(lambda d:[d.rectangle((x,y,x+34,y+34),fill=255) for x in range(0,CW,68) for y in(0,F-34)]+[d.rectangle((x+34,y,x+68,y+34),fill=255) for x in range(0,CW,68) for y in(34,F-68)],RD if k%2==0 else GR)
    m=lambda d,w,h:d.ellipse((0,0,w,h),fill=255)
    p.draw(lambda d:d.ellipse((282-212,F/2-212,282+212,F/2+212),outline=255,width=10),INK);p.cut(S(c['st']),c['crop'],400,400,282,F/2,m,gain=c['g'])
    p.text(832,140,"ONE LARGE, JUST FOR",'Oswald',40,GR if k%2==0 else RD,'mm',540,600,2);p.lines([(560,330,1110,330)],INK,5);p.text(832,436,c['n'],'Lobster',104,RD if k%2==0 else GR,'ms',540)
    p.text(518,466,'','Oswald',10);p.text(1120,F-82,SHORT,'CourierPrime-Regular',13,(90,90,90),'rs')
def back(p,k,c):
    p.draw(lambda d:[d.rectangle((x,y,x+34,y+34),fill=255) for x in range(0,CW,68) for y in(0,)]+[d.rectangle((x+34,34,x+68,68),fill=255) for x in range(0,CW,68)],RD if k%2==0 else GR)
    p.text(60,166,"Tonight you're",'DMSerifDisplay',66,INK,'ls');p.text(CW-60,170,c['n'],'Lobster',104,RD if k%2==0 else GR,'rs',620);job(p,c,60,206,1060,52);p.text(60,514,'Not a word to the police. Or to your mother.','Oswald',34,RD,'ls',wt=500)
TR=['A very hot doorknob','An iron, from a height','A blowtorch','Tar, then a nail','Glue, then feathers','Paint tins on a rope','Bare feet, glass ornaments','Toy cars all over the floor','A tarantula on the face','A crowbar to the chest']
AN='HMHMHBMBMH'
def slice_(d,x,y,r,o=6):d.polygon([(x-r*.9,y-r*.7),(x+r*.9,y-r*.7),(x,y+r*1.1)],outline=255,width=o);d.arc((x-r*.95,y-r*1.15,x+r*.95,y-r*.3),180,360,fill=255,width=o)
def card(p,n):
    c1=(RD,GR)[n]
    p.draw(lambda d:[d.polygon([(t,0),(t+45,0),(t+5,40),(t-40,40)],fill=255) or d.polygon([(t,GH-40),(t+45,GH-40),(t+5,GH),(t-40,GH)],fill=255) for t in range(0,GW+90,90)]+[d.polygon([(x,t),(x+40,t-40),(x+40,t+5),(x,t+45)],fill=255) for t in range(0,GH+90,90) for x in(0,GW-40)],c1)
    p.text(GW/2,260,'Who cops it?','Lobster',230,c1,'ms',1400);p.text(GW/2,376,'TEN TRAPS. TWO BURGLARS. NO SHOES','Oswald',58,INK,'ms',1300,600,3)
    p.text(120,476,'LOOKOUT','Oswald',46,INK,'ls',wt=600,sp=2);p.lines([(320,480,1540,480)],INK,4);p.para(120,506,'Before he sets a single one, tick who you think each trap gets. Some of them get both. A point for each one you call.','CourierPrime-Regular',42,1420)
    for x,t in((1120,'HARRY'),(1300,'MARV'),(1480,'BOTH')):p.text(x,700,t,'Oswald',42,c1,'mm',wt=600,sp=1)
    y=730;h=102
    for i,t in enumerate(TR):
        yy=y+i*h;p.lines([(120,yy,1540,yy)],INK,3);p.text(120,yy+h/2+2,str(i+1),'Lobster',66,c1,'lm');p.text(206,yy+h/2,t,'DMSerifDisplay',60,INK,'lm',820);[p.box(x-32,yy+19,x+32,yy+83,INK,5,32) for x in(1120,1300,1480)]
    p.lines([(120,y+10*h,1540,y+10*h)],INK,3);p.text(GW/2,1826,'Best lookout picks the next film. Worst one sweeps up the ornaments.','DMSerifDisplay',50,INK,'ms',1420)
    p.text(120,1908,'HOW MANY SLICES WOULD YOU GIVE IT?','Oswald',44,c1,'ls',wt=600,sp=2)
    for i in(0,1):
        for q in range(5):x=950+q*132;yy=DISH['y'][i]-14;p.draw(lambda d:slice_(d,x,yy,46),INK);p.text(x,yy-6,str(q+1),'Oswald',36,INK,'mm',wt=600)
    p.lines([(120,2176,1540,2176)],INK,3);p.text(120,2222,'NO PEEKING UNTIL THEY ARE IN THE POLICE CAR','Oswald',34,INK,'ls',wt=500)
    p.text(1540,2256,'Harry: 1, 3, 5, 10.   Marv: 2, 4, 7, 9.   Both: 6, 8.','CourierPrime-Bold',42,INK,'ls',rot=180)
IST=['kevin', 'harryfire', 'marv', 'marley', 'mum', 'fan'];IG=[1.0, 1.0, 1.0, 1.1, 1.0, 1.0];ICR=[(0,0,1,1),(0,0,1,1),(0,0,1,1),(0,0,1,0.85),(0,0.05,1,0.95),(0,0,1,1)]
INT=['bring your own aftershave','knock. do not try the handle','keep your shoes on','you are not scary, come in','count everyone before you leave','come as you are, plus tinsel']
def invite(k):
    p=Page(IW,IH,(GR,RD)[k%2],100+k);p.CREDIT=SHORT;p.draw(lambda d:[d.rectangle((x+(y//60%2)*60,y,x+(y//60%2)*60+60,y+60),fill=255) for y in range(0,1920,60) for x in range(0,1080,120)],(255,255,255),.10)
    q=Page(940,1760,CREAM,30+k);q.CREDIT=SHORT;q.text(470,130,'Hot to your door','Lobster',120,RD,'ms',840);q.text(470,196,'EXTRA CHEESE. NO QUESTIONS ASKED','Oswald',40,INK,'ms',840,600,3);q.bleed(S(IST[k]),ICR[k],50,232,840,520,IG[k])
    for y,t in((984,'ORDER FOR'),(1146,'DELIVER'),(1304,'PAID FOR BY')):q.text(70,y-124 if t=='ORDER FOR' else y-104,t,'Oswald',34,GR,'ls',wt=600,sp=2);q.lines([(70,y+12,880,y+12)],INK,3)
    q.text(70,1406,'ONE DINNER, ONE FILM','DMSerifDisplay',52,INK,'ls',520);q.text(870,1406,'no charge','DMSerifDisplay',52,INK,'rs',240)
    q.lines([(70,1430,880,1430)],INK,3);q.text(470,1500,"TONIGHT YOU'RE",'Oswald',36,GR,'ms',wt=600,sp=3);q.text(470,1602,CAST[k]['n'],'Lobster',116,RD,'ms',820);q.hand(470,1706,INT[k],size=84,rot=.6,seed=k,w=800,a='m')
    yy=np.arange(1760)[:,None];xx=np.arange(940)[None];z=np.abs((xx%40)-20);A=(np.clip(yy-z*.9,0,1)*np.clip(1759-yy-z*.9,0,1)).astype(np.float32);p.place(np.clip(q.C,0,255),A,540,960,(-.8,.7,-.5,.8,-.7,.5)[k],.45,10);return p
TABLE=(70,92,76);ORDER='pizza|mac and cheese|ham|popcorn'
META={'host':'the man of the house','door':('Door sign: this house is not empty','This house is not empty. Icy steps, hot doorknob, pizza on the mat. Home Alone tonight.'),'show':('The dinner plan, in crayon','A crayon plan of the house with dinner, the sundae bar and the traps marked on it, by someone aged 8'),'place':('Pizza box place cards with a secret job','Six pizza box lids to cut and fold, a round photo on the front and a secret job on the back'),'game':('Who cops it? trap cards','Ten traps. Tick Harry, Marv or both, then give each dish its slices'),'whole':'The Home Alone kit laid out flat: the door sign, the crayon dinner plan, pizza box cards, a trap card and a phone invite','inside':['A sign so nobody tries the doorknob','The dinner plan, in crayon, by someone aged 8','A pizza box lid and a secret job for each guest','A trap card each: Harry, Marv or both','A delivery docket invite for each guest']}
if __name__=='__main__':run(sys.modules[__name__])
