"""John Wick (2014). A retired man in New York wants to be left alone with his car and the puppy his late wife arranged for him. The boss's son does not leave him alone.
Showpiece: the Continental's house rules card, with a gold coin and a room key. Door: the Continental, guests only. Place: a gold coin over the photo. Game: the wink, a whole table game with a deck of cards. Invite: a garage work order for a 1969 Mustang."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="John Wick (2014)";KEY='john-wick-2014';PRE='jw'
STILLS={
 'john':(12,),
 'viggo':(28,),
 'iosef':(27,),
 'daisy':(33,),
 'club':(14,),
 'church':(15,),
 'arrive':(16,),
 'sofa':(1,)
}
CREDIT="John Wick (2014), Summit Entertainment. Still via TMDB.";SHORT='John Wick (2014). Still via TMDB.'
INK=(22,22,24);COAL=(30,30,33);GOLD=(196,160,82);DGOLD=(140,108,46);RED=(148,26,32);BONE=(244,238,224);CREAM=(246,241,230);BRASS=(184,146,70)
S=lambda i:f'jw-{i}'
CAST=[dict(n='John Wick',st='john',crop=(0.3,0.0,0.78,0.96),g=1.15,role='RETIRED',job='You are retired and you would like to stay that way. Say very little. When someone pushes their luck, look at them for a long time.'),
 dict(n='Viggo Tarasov',st='viggo',crop=(0.12,0.0,0.74,1),g=1.1,role='THE BOSS',job='You run this city and you are having a very bad week. Sigh before you answer anything. Tell one story about a man nobody should cross.'),
 dict(n='Iosef Tarasov',st='iosef',crop=(0.26,0.02,0.66,0.74),g=1.3,role='THE SON',job='You have never once been told no. Ask to swap plates with someone. Go very quiet whenever the host looks your way.'),
 dict(n='Daisy',st='daisy',crop=(0.46,0.14,0.76,0.78),g=1.0,role='THE GIFT',job='You are the best gift anyone was ever given. Be friendly to everyone at the table. Accept every pat and every compliment.'),
 dict(n='The Red Circle',st='club',crop=(0.12,0.0,0.62,1),g=1.1,role='THE CLUB',job='You are the loudest room in town. Keep the talk going between courses. If the table goes quiet, start something.'),
 dict(n='The Church',st='church',crop=(0.36,0.0,0.92,1),g=1.0,role='THE VAULT',job='You hold far more than you let on. Keep one small secret all night. Give it up only if the host asks nicely, twice.')]
stock=lambda k:CREAM
NAME=dict(x=640,y=290,w=480,s=110)
GSTOCK=[CREAM,(238,236,230)]
DISH=dict(x=140,y=(2180,2275),w=560,s=40)
FIELDS=dict(guest=dict(x=430,y=1080,w=520,s=96,f='felt',rot=-1,col=[22,22,24]),host=dict(x=380,y=1500,w=500,s=70),day=dict(x=380,y=1610,w=300,s=70),time=dict(x=800,y=1610,w=160,s=70))
def coin(p,cx,cy,r):
    """a gold coin, flat: rim, a ring of dots and a plain star in the middle"""
    if not p.low:p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),GOLD,1.)
    p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=max(3,int(r*.05))),p.on(DGOLD,TONER))
    p.draw(lambda d:d.ellipse((cx-r*.8,cy-r*.8,cx+r*.8,cy+r*.8),outline=255,width=max(2,int(r*.03))),p.on(DGOLD,TONER))
    q=max(2,r*.035)
    p.draw(lambda d:[d.ellipse((cx+r*.9*np.cos(a)-q,cy+r*.9*np.sin(a)-q,cx+r*.9*np.cos(a)+q,cy+r*.9*np.sin(a)+q),fill=255) for a in np.linspace(0,2*np.pi,36,endpoint=False)],p.on(DGOLD,TONER))
    p.draw(lambda d:star(d,cx,cy,r*.5,5,.45),p.on(DGOLD,TONER))
def deco(p,x0,y0,x1,y1,col,w=6):
    """a deco frame: two lines and stepped corners"""
    p.box(x0,y0,x1,y1,col,w,0);p.box(x0+24,y0+24,x1-24,y1-24,col,max(2,w//2),0)
    L=[]
    for (x,y,sx,sy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        for k in(50,80,110):L+=[(x+sx*24,y+sy*k,x+sx*k,y+sy*k),(x+sx*k,y+sy*24,x+sx*k,y+sy*k)]
    p.lines(L,col,max(2,w//2))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else COAL,1301,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    deco(p,110,110,2370,3398,p.on(GOLD,TONER),8)
    p.text(1240,470,'THE','PlayfairSC-Black',90,p.on(GOLD,TONER),'ms',800,sp=30)
    p.text(1240,700,'CONTINENTAL','CinzelDecorative',230,p.on(GOLD,TONER),'ms',2000)
    p.text(1240,830,'GUESTS ONLY. NEW YORK','PlayfairSC-Black',64,p.on(BONE,TONER),'ms',2000,sp=10)
    p.photo(S('arrive'),(.0,.0,1,1),1800,1012,1240,1520,-1.2,1.1,border=24)
    for i,t in enumerate(('No business at the table.','Settle up at the bar in gold coin.','Coats and car keys to the concierge.','The dog is welcome. Always.')):p.text(1240,2300+i*140,t,'DMSerifDisplay',92,p.on(BONE,TONER),'ms',2000)
    coin(p,1240,2960,90)
    p.lines([(560,2960,1100,2960),(1380,2960,1920,2960)],p.on(GOLD,TONER),3)
    p.text(1240,3220,'JOHN WICK TONIGHT, WITH DINNER','PlayfairSC-Black',80,p.on(GOLD,TONER),'ms',2000,sp=4)
    return p.out('door-black' if low else 'door')
RULES=[('I','No business of any kind is to be done on Continental grounds.'),('II','The hotel is neutral ground. Every guest is equal at the table.'),('III','Services are settled in gold coin. One coin buys a drink and no questions.'),('IV','The concierge will hold your coat, your car keys and your temper.'),('V','Any guest who breaks these rules loses their membership, at once.'),('VI','Dogs are welcome.')]
def key(p,cx,cy,rot,num):
    """a brass room key on a teardrop fob"""
    a=np.radians(rot);R=lambda u,v:(cx+u*np.cos(a)-v*np.sin(a),cy+u*np.sin(a)+v*np.cos(a))
    F=[R(170*np.cos(t)*(1 if np.cos(t)>0 else .55),120*np.sin(t)) for t in np.linspace(0,2*np.pi,60)]
    if not p.low:p.draw(lambda d:d.polygon(F,fill=255),BRASS,1.)
    p.draw(lambda d:d.polygon(F,outline=255,width=6),p.on((110,80,30),TONER))
    p.draw(lambda d:d.ellipse((R(-60,0)[0]-14,R(-60,0)[1]-14,R(-60,0)[0]+14,R(-60,0)[1]+14),fill=255),p.on((90,64,24),TONER))
    p.text(*map(int,R(55,0)),num,'PlayfairSC-Black',90,p.on((90,64,24),TONER),'mm',rot=-rot)
    p.draw(lambda d:d.line((R(-74,0),R(-170,0)),fill=255,width=8),p.on((110,80,30),TONER))
    B=[R(-170,0),R(-230,0),R(-230,0),R(-470,0)]
    p.draw(lambda d:[d.ellipse((R(-205,0)[0]-40,R(-205,0)[1]-40,R(-205,0)[0]+40,R(-205,0)[1]+40),outline=255,width=12),d.line((R(-245,0),R(-480,0)),fill=255,width=16),d.line((R(-420,0),R(-420,30)),fill=255,width=14),d.line((R(-460,0),R(-460,38)),fill=255,width=14)],p.on(BRASS,TONER))
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (16,16,18),1303,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    def card(q):
        deco(q,40,40,1760,2560,q.on(DGOLD,TONER),6)
        q.text(900,300,'THE CONTINENTAL','CinzelDecorative',120,q.on(DGOLD,TONER),'ms',1500)
        q.text(900,390,'HOUSE RULES FOR GUESTS','PlayfairSC-Black',46,INK,'ms',1500,sp=8)
        q.lines([(560,450,1240,450)],q.on(DGOLD,TONER),3);q.draw(lambda d:d.polygon([(900,432),(918,450),(900,468),(882,450)],fill=255),q.on(DGOLD,TONER))
        y=580
        for n,t in RULES:
            q.text(260,y+62,n,'PlayfairSC-Black',68,q.on(RED,TONER),'rs')
            y=q.para(320,y,t,'DMSerifDisplay',66,1300,INK,1.3)+80
        q.lines([(560,y+20,1240,y+20)],q.on(DGOLD,TONER),3)
        q.text(900,y+130,'By order of the management','IMFell',66,INK,'ms',1400)
        q.hand(900,y+300,'W.',font='PinyonScript',size=190,col=INK,seed=4,a='m',w=300)
        q.text(900,2440,'Rooms by the night. Dinner at any hour. Ask at the desk.','IMFell',44,(90,84,76),'ms',1500)
    p.slip(1240,1500,1800,2600,-.8,BONE,card,1311)
    p.photo(S('club'),(.0,.0,1,1),780,439,720,3080,-4,1.1,border=16)
    coin(p,1530,3000,140);coin(p,1640,3110,140)
    key(p,2000,3130,-20,'27')
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,p.on(INK,TONER),4,4)
    p.bleed(S(c['st']),c['crop'],34,34,436,F-68,c['g'],.9,credit=False)
    coin(p,470,F//2,104)
    p.lines([(640,360,CW-80,360)],INK,3)
    p.text(640,425,c['role']+'. '+c['n'].upper(),'PlayfairSC-Black',34,p.on(RED,TONER),'ls',460)
    p.text(640,482,'The Continental, New York','DMSerifDisplay',36,INK,'ls',460)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,24,INK,0)
    p.text(60,135,'Your instructions','CinzelDecorative',62,p.on(DGOLD,TONER),'ls',700);p.text(CW-60,130,c['n'].upper(),'PlayfairSC-Black',30,INK,'rs',380)
    p.lines([(60,160,CW-60,160)],INK,3)
    job(p,c,60,236,1060,48,'DMSerifDisplay');p.text(60,508,'No business at the table.','DMSerifDisplay',34,p.on(RED,TONER),'ls',1060)
def bone(p,x,y,s=1.):
    def f(d):
        d.rounded_rectangle((x-30*s,y-9*s,x+30*s,y+9*s),4,fill=255)
        for a in(-1,1):
            for b in(-1,1):d.ellipse((x+a*30*s-11*s,y+b*8*s-11*s,x+a*30*s+11*s,y+b*8*s+11*s),fill=255)
    if not p.low:p.draw(f,(232,220,196),1.)
    im=Image.new('L',(p.W,p.H),0);f(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on((120,100,70),TONER),.95)
def eye(p,cx,cy,w,col):
    p.draw(lambda d:d.arc((cx-w,cy-w*.55,cx+w,cy+w*.55),12,168,fill=255,width=11),col)
    for t in(45,68,90,112,135):
        a=np.radians(t);p.draw(lambda d,a=a:d.line((cx+w*np.cos(a),cy+w*.55*np.sin(a)+4,cx+w*1.22*np.cos(a),cy+w*.55*np.sin(a)+w*.42),fill=255,width=8),col)
def card(p,n):
    c1=(RED,INK)[n];c2=(INK,RED)[n]
    eye(p,GW/2,150,110,c2)
    p.text(GW/2,380,'The Wink','CinzelDecorative',150,c1,'ms',1300)
    p.text(GW/2,460,'A GAME FOR THE WHOLE TABLE, WITH A DECK OF CARDS','PlayfairSC-Black',36,INK,'ms',1480)
    p.para(90,550,'Take one card for each guest, and make sure the ace of spades and the king of hearts are among them. Shuffle, deal face down, look in secret.','DMSerifDisplay',44,1480,INK,1.32)
    R=[('ACE','You are the Baba Yaga. Catch a guest\'s eye and wink. Do not get seen.'),('KING','You are the concierge. Name the Baba Yaga before three guests are out.'),('THE REST','If you are winked at, count to five, put down your fork, and say you are out.')]
    y=780
    for a,t in R:
        p.block(90,y-10,330,y+70,c1,8,1.);p.text(210,y+46,a,'PlayfairSC-Black',36,p.on(BONE,TONER),'ms',220)
        y=p.para(370,y,t,'DMSerifDisplay',44,1200,INK,1.28)+36
    y=p.para(90,y+10,'The ace scores a coin for each guest out. The king scores three for a right guess. Most coins picks the film, and the concierge serves dessert.','DMSerifDisplay',42,1480,c2,1.3)
    y+=90;X=[90,300,820,1240]
    for j,h in enumerate(('ROUND','THE BABA YAGA WAS','GUESTS OUT','CAUGHT?')):p.text(X[j],y,h,'PlayfairSC-Black',30,c1,'ls',420)
    p.lines([(90,y+20,1570,y+20)],INK,3)
    for r in range(6):
        yy=y+100+r*80;p.text(X[0]+50,yy,str(r+1),'CinzelDecorative',50,INK,'ms')
        p.lines([(X[1],yy+6,X[1]+460,yy+6)],INK,2)
        for q in range(5):p.draw(lambda d,x=X[2]+q*70+20,yy=yy:d.ellipse((x-20,yy-36,x+20,yy+4),outline=255,width=3),INK)
        p.text(X[3]+40,yy,'YES','PlayfairSC-Black',30,(130,130,130),'ls');p.text(X[3]+190,yy,'NO','PlayfairSC-Black',30,(130,130,130),'ls')
    yy=y+100+6*80-24;p.lines([(90,yy,1570,yy)],INK,3)
    p.text(90,2085,'DOG BONES FOR THE FOOD, OUT OF FIVE','PlayfairSC-Black',36,c1,'ls',1000)
    p.lines([(90,2110,1570,2110)],c1,3);p.lines([(90,2320,1570,2320)],c1,3)
    for i in(0,1):
        for q in range(5):bone(p,1000+q*120,DISH['y'][i]-14,1.2)
IST=['arrive','viggo','iosef','sofa','club','church'];ICR=[(.0,.0,1,1)]*6;IG=[1.05,1.1,1.3,1.0,1.1,1.0]
INT=['keys at the front desk','not for sale. any price.','bring a gold coin for the bar','suit and tie if you have one','the dog comes too','quiet night, he says']
def invite(k):
    p=Page(IW,IH,COAL,1340+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    p.block(80,90,1000,1830,(234,226,206),10,1.)
    p.block(80,90,1000,250,INK,10,1.)
    p.text(540,205,'WORK ORDER','SairaStencilOne',104,p.on(BONE,TONER),'ms',840)
    p.text(130,320,'HIGH END REPAIRS','CourierPrime-Bold',38,INK,'ls',600)
    p.text(950,320,'No. '+('0429','1969','0427','0001','0428','0007')[k],'CourierPrime-Bold',36,RED,'rs',300)
    p.lines([(120,350,960,350)],INK,3)
    p.photo(S(IST[k]),ICR[k],780,439,540,640,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(130,1000,'CUSTOMER','CourierPrime-Bold',34,INK,'ls',240);p.lines([(420,1100,950,1100)],INK,3)
    rows=[('VEHICLE','1969 Boss 429 Mustang'),('JOB','Dinner and John Wick'),('SEAT','Playing as '+CAST[k]['n'])]
    for i,(a,b) in enumerate(rows):y=1180+i*86;p.text(130,y,a,'CourierPrime-Bold',34,INK,'ls',240);p.text(420,y,b,'CourierPrime-Regular',38,INK,'ls',530)
    for y,s in((1500,'HOST'),(1610,'BOOKED')):p.text(130,y,s,'CourierPrime-Bold',34,INK,'ls',240);p.lines([(380,y+16,950,y+16)],INK,3)
    p.hand(130,1740,'note: '+INT[k],'WaitingfortheSunrise',54,PENCIL,-1,k,820)
    p.stamp('BOOKED IN',800,1420,-8,56,RED)
    return p
TABLE=(22,22,26);ORDER='short ribs|bourbon|rib eye|crisps|olives|blini'
META={'host':'the one who runs the Continental','door':('Door sign: the Continental','The Continental, guests only: no business at the table, settle up in gold coin, coats and car keys to the concierge, the dog is welcome. John Wick tonight.'),'show':('The Continental\'s house rules','The Continental\'s house rules card in a deco frame: no business on the grounds, gold coin for services, membership lost at once, with two gold coins and a brass room key'),'place':('Gold coin place cards with a secret job','Six cards with a photo and a gold coin laid over it, and your instructions on the back'),'game':('The wink','A whole table game with a deck of cards: the ace winks, the king is the concierge and has to name them, then dog bones for the food'),'whole':'The John Wick kit laid out flat: the Continental door sign, the house rules card, gold coin place cards, a wink card and a garage work order invite','inside':['A Continental door sign','The Continental\'s house rules','A gold coin card and secret instructions for each guest','A wink card for every two guests','A garage work order invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
