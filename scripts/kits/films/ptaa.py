"""Planes, Trains and Automobiles (1987). Two days before Thanksgiving, Neal Page tries to get home from New York to Chicago and ends up travelling with Del Griffith, a shower curtain ring salesman.
Showpiece: the car rental agreement for the car that caught fire. Door: the Braidwood Inn, one room left. Place: a motel room door. Game: quick draw, travel words. Invite: a car hire key tag."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Planes, Trains and Automobiles (1987)";KEY='planes-trains-and-automobiles-1987';PRE='pt'
STILLS={
 'neal':(40,),
 'del':(37,),
 'agent':(41,),
 'racer':(20,),
 'car':(32,),
 'trunk':(14,),
 'inn':(10,),
 'trooper':(34,),
 'room':(36,),
 'gate':(24,),
 'cheese':(35,),
 'rings':(38,)
}
CREDIT="Planes, Trains and Automobiles (1987), Paramount Pictures. Still via TMDB.";SHORT='Planes, Trains and Automobiles (1987). Still via TMDB.'
INK=(28,28,34);NAVY=(24,32,52);PURP=(96,56,116);RED=(186,38,40);BLUE=(36,86,180);MUST=(226,184,62);BROWN=(92,70,52);CREAM=(248,242,226);CARBON=(250,243,206)
S=lambda i:f'pt-{i}'
CAST=[dict(n='Neal Page',st='neal',crop=(0.24,0.0,0.54,0.62),g=1.0,job='You just want to get home. Check your watch out loud every ten minutes. When something goes wrong, stay very calm. Then stop.'),
 dict(n='Del Griffith',st='del',crop=(0.06,0.0,0.36,0.5),g=1.05,job='You sell shower curtain rings and you like everybody. Make small talk with the whole table. Try to sell someone something before dessert.'),
 dict(n='The Car Rental Agent',st='agent',crop=(0.38,0.02,0.8,0.62),g=1.0,job='You work the rental desk and nothing rattles you. Make one person wait while you finish a chat. Then smile and ask how you can help.'),
 dict(n='The Taxi Racer',st='racer',crop=(0.26,0.06,0.56,0.62),g=1.0,job='You beat a man to a cab in New York and you would do it again. Take the best seat at the table before anyone else can.'),
 dict(n='The Rental Car',st='car',crop=(0.06,0.3,0.92,0.98),g=1.25,job='You caught fire and kept going. Act as if nothing is wrong all night. If anyone asks, you are perfectly fine to drive.'),
 dict(n='The Trunk',st='trunk',crop=(0.41,0.4,0.66,0.8),g=1.12,job='You are enormous and someone always has to carry you. Ask for a hand every time you move. Never get left behind.')]
stock=lambda k:(236,230,214)
NAME=dict(x=480,y=345,w=560,s=112)
GSTOCK=[CREAM,(238,240,246)]
DISH=dict(x=130,y=(770,850),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1260,w=620,s=104,f='felt',rot=-1,col=[28,28,34],a='m'),host=dict(x=360,y=1470,w=520,s=74),day=dict(x=360,y=1580,w=300,s=74),time=dict(x=790,y=1580,w=170,s=74))
def ring(p,x,y,r,col,w=7):
    """a shower curtain ring: a hoop with a gap and a little catch"""
    p.draw(lambda d:d.arc((x-r,y-r,x+r,y+r),-60,250,fill=255,width=w),p.on(col,TONER))
    p.draw(lambda d:d.ellipse((x+r*.5-w*.9,y-r*.87-w*.9,x+r*.5+w*.9,y-r*.87+w*.9),fill=255),p.on(col,TONER))
def door(low):
    p=Page(2480,3508,(232,226,212) if not low else (250,250,250),711,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(260,160,2220,900,(70,62,54),24);p.box(290,190,2190,870,p.on(MUST,TONER),8,18)
    p.text(1240,500,'BRAIDWOOD INN','Oswald',260,p.on(MUST,TONER),'ms',1800,wt=600)
    p.text(1240,720,'ONE ROOM LEFT. ONE BED.','Oswald',130,p.on(CREAM,TONER),'ms',1800,wt=500)
    p.block(760,940,1720,1120,RED,18);p.text(1240,1065,'NO VACANCY','Oswald',120,p.on(CREAM,TONER),'ms',900,wt=600)
    p.photo(S('inn'),(.0,.0,1,1),1900,1069,1240,1800,1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Check in tonight. Check out after the film.','Sharing the bed is not up for discussion.','Shower curtain rings on sale in the lobby.')):p.text(1240,2600+i*140,t,'BarlowCondensed-Medium',100,INK,'ms',2100)
    p.text(1240,3130,'PLANES, TRAINS AND AUTOMOBILES','Oswald',120,p.on(PURP,TONER),'ms',2100,wt=600)
    p.text(1240,3270,'TONIGHT, WITH DINNER','Oswald',90,p.on(RED,TONER),'ms',2100,wt=500)
    return p.out('door-black' if low else 'door')
def car(q,x,y,s,col=INK):
    """a car seen from above, flat"""
    q.draw(lambda d:[d.rounded_rectangle((x,y,x+s*.46,y+s),s*.12,outline=255,width=5),d.rounded_rectangle((x+s*.06,y+s*.28,x+s*.4,y+s*.4),s*.03,outline=255,width=4),d.rounded_rectangle((x+s*.06,y+s*.66,x+s*.4,y+s*.76),s*.03,outline=255,width=4)]+[d.rectangle((x+a,y+b,x+a+s*.06,y+b+s*.14),fill=255) for a in(-s*.04,s*.44) for b in(s*.14,s*.72)],col)
def show(low):
    p=Page(2480,3508,(60,70,90) if not low else (250,250,250),713,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def form(q):
        q.block(0,0,2000,230,PURP,0)
        q.text(60,130,'CAR RENTAL AGREEMENT','Oswald',96,q.on(CREAM,TONER),'ls',1300,wt=600);q.text(60,200,'CUSTOMER COPY. PICK UP ST. LOUIS. DROP OFF CHICAGO','BarlowCondensed-Bold',46,q.on(MUST,TONER),'ls',1880)
        q.text(1940,130,'No. 1187','CourierPrime-Bold',56,q.on(CREAM,TONER),'rs')
        F=[('RENTER','DEL GRIFFITH'),('OCCUPATION','SHOWER CURTAIN RINGS'),('CHARGED TO','CARD IN THE NAME OF N. PAGE'),('VEHICLE','CONVERTIBLE'),('PICK UP','ST. LOUIS'),('RETURN TO','CHICAGO')]
        y=330
        for i,(a,b) in enumerate(F):
            yy=y+i*120;q.text(60,yy,a,'BarlowCondensed-Bold',40,PURP,'ls',380);q.text(440,yy,b,'CourierPrime-Bold',52,INK,'ls',1480);q.lines([(60,yy+30,1940,yy+30)],(170,160,130),2)
        q.hand(1080,y+2*120+80,'he says he found it in the other man\'s wallet','ReenieBeanie',62,BIRO,-1,3,900)
        y=1150;q.text(60,y,'CONDITION','BarlowCondensed-Bold',48,PURP,'ls',600)
        q.text(300,y+90,'OUT','Oswald',50,INK,'ms',wt=600);q.text(1250,y+90,'BACK','Oswald',50,INK,'ms',wt=600)
        car(q,190,y+140,520);car(q,1140,y+140,520)
        q.hand(560,y+420,'no marks','ReenieBeanie',80,BIRO,-2,4,360)
        for k in range(26):
            a=np.random.default_rng(k);x0=1150+a.uniform(0,220);y0=y+150+a.uniform(0,480);q.lines([(x0,y0,x0+a.uniform(40,120),y0-a.uniform(30,90))],(30,30,30),6)
        q.hand(1440,y+300,'fire.','ReenieBeanie',96,RED,-3,5,420);q.hand(1440,y+400,'all of it.','ReenieBeanie',96,RED,-3,6,460);q.hand(1440,y+510,'roof gone','ReenieBeanie',80,RED,-2,7,460)
        y=1900;q.text(60,y,'NOTES','BarlowCondensed-Bold',48,PURP,'ls',600)
        N=['Driven the wrong way on the freeway.','Fire started by a cigarette.','Kept on driving it anyway.','Impounded by the Illinois State Police. Not roadworthy.']
        for i,t in enumerate(N):q.text(80,y+90+i*82,t,'CourierPrime-Regular',50,INK,'ls',1840)
        q.text(60,y+480,'RENTER SIGNS HERE','BarlowCondensed-Bold',36,PURP,'ls');q.lines([(420,y+490,1200,y+490)],INK,3);q.hand(460,y+470,'Del Griffith','Yellowtail',80,BIRO,-2,8,700)
        q.stamp('IMPOUNDED',1580,y+470,-8,110,RED)
    p.slip(1180,1340,2000,2480,-1.2,CARBON,form,31)
    def res(q):
        q.text(40,90,'MARATHON CAR RENTAL','Oswald',60,PURP,'ls',640,wt=600);q.text(40,170,'RESERVED FOR N. PAGE','CourierPrime-Bold',38,INK,'ls',640)
        q.hand(40,290,'car not in the lot.','ReenieBeanie',78,RED,-2,9,640);q.hand(40,380,'space empty. please see desk.','ReenieBeanie',66,RED,-1,10,640)
    p.slip(1940,2780,720,440,6,(248,248,244),res,33)
    p.photo(S('car'),(.0,.0,1,1),860,484,600,2920,-4,1.0,border=14,tapes=((0,-1,90),))
    p.photo(S('trooper'),(.0,.0,1,1),760,428,1180,3170,3,1.0,border=14,tapes=((0,-1,80),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,222,206),0)
    if not p.low:p.lines([(0,y,CW,y) for y in range(30,F,70)],(190,200,184),3)
    p.block(40,70,390,480,(250,246,236),6);p.box(40,70,390,480,BROWN,6,6)
    p.cut(S(c['st']),c['crop'],264,380,215,275,lambda d,w,h:d.rectangle((0,0,w,h),fill=255))
    for x0 in(50,352):
        if not p.low:p.block(x0,80,x0+30,470,(214,120,50),4)
        p.box(x0,80,x0+30,470,p.on((160,80,30),TONER),3,4)
    p.block(440,24,1140,F-24,(206,176,128),8);p.box(440,24,1140,F-24,BROWN,5,8);p.box(475,195,1105,F-60,p.on((170,140,96),TONER),3,4)
    p.block(475,52,705,160,MUST,10);p.box(475,52,705,160,p.on((140,110,40),TONER),3,10);p.text(590,135,str(100+k+1),'Oswald',74,p.on(INK,TONER),'ms',wt=600)
    p.text(1100,118,'BRAIDWOOD INN','Oswald',40,BROWN,'rs',360,wt=600)
    if not p.low:p.draw(lambda d:d.ellipse((1060,280,1110,330),fill=255),MUST,1.)
    p.draw(lambda d:d.ellipse((1060,280,1110,330),outline=255,width=4),p.on((140,110,40),TONER))
    p.lines([(500,385,1040,385)],INK,3)
    p.text(500,440,c['n'].upper()+'. ONE BED','Oswald',34,RED,'ls',540,wt=500)
def back(p,k,c):
    p.text(60,115,'Check out time','Oswald',60,PURP,'ls',640,wt=600);p.text(CW-60,112,'Room '+str(100+k+1)+'. '+c['n'],'BarlowCondensed-Bold',38,INK,'rs',440)
    p.lines([(60,148,CW-60,148)],INK,4)
    job(p,c,60,222,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep your job quiet. Leave the key at the desk.','BarlowCondensed-Medium',34,PURP,'ls',1060)
W=[['shower curtain ring','one double bed','a taxi','a train broken down','a huge trunk','a burnt out car','a pillow','a roast turkey','a snowstorm'],
   ['a credit card','a motel key','the devil','a crowded bus','a wrong way sign','a cheese truck','a pair of mittens','a gold watch','a plane in fog']]
def card(p,n):
    c1=(PURP,BLUE)[n]
    T='QUICK DRAW';x=90
    for ch in T:
        if ch==' ':x+=60;continue
        p.block(x,80,x+128,270,NAVY,10);p.lines([(x+4,175,x+124,175)],p.on((60,70,96),TONER),3);p.text(x+64,240,ch,'Oswald',150,p.on(CREAM,TONER),'ms',wt=600);x+=140
    p.text(90,345,'TRAVEL WORDS. FOR TWO. NOW BOARDING','Oswald',44,c1,'ls',1480,wt=500)
    p.para(90,420,'Keep your card hidden. Draw each word in its box while your partner guesses, twenty seconds a go. No letters, no numbers, no pointing at the host. Tick the box when they get it. Then swap.','BarlowCondensed-Medium',44,1480,INK,1.25)
    p.box(90,650,1570,880,INK,4,14)
    for x in range(110,1560,40):p.draw(lambda d,x=x:d.ellipse((x-6,644,x+6,656),fill=255),(150,150,150))
    p.text(130,700,'SHOWER CURTAIN RINGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c1,'ls',780,wt=500)
    for i in(0,1):
        for q in range(5):ring(p,980+q*114,DISH['y'][i]-14,30,(RED,BLUE,MUST,PURP,(40,140,90))[q],7)
    bw,bh=470,400
    for i,w in enumerate(W[n]):
        x0=90+i%3*(bw+35);y0=950+i//3*(bh+30)
        p.box(x0,y0,x0+bw,y0+bh,INK,4,10);p.lines([(x0,y0+bh-80,x0+bw,y0+bh-80)],(160,160,160),2)
        p.text(x0+20,y0+bh-24,str(i+1)+'. '+w,'BarlowCondensed-Bold',40,INK,'ls',bw-110);p.box(x0+bw-72,y0+bh-66,x0+bw-18,y0+bh-12,c1,4,6)
    p.text(1420,2320,'TICKS','Oswald',46,INK,'rs',wt=600);p.box(1450,2240,1570,2340,INK,5,8);p.text(90,2320,'Most ticks picks the film.','BarlowCondensed-Medium',44,INK,'ls',900)
IST=['inn','trunk','room','gate','cheese','rings'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['bring your own pillow','carry your own luggage','one bed. we will manage','delays expected','it is a bit cold in the back','rings available on request']
def invite(k):
    p=Page(IW,IH,NAVY,720+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.lines([(540,40,540,150)],p.on((200,200,210),TONER),5)
    p.draw(lambda d:d.ellipse((470,120,610,260),outline=255,width=14),(190,190,196))
    p.block(90,230,990,1840,CREAM,60);p.box(120,260,960,1810,PURP,5,44)
    p.draw(lambda d:d.ellipse((490,290,590,390),fill=255),NAVY,1.)
    p.text(540,500,'CAR HIRE','Oswald',120,PURP,'ms',760,wt=600);p.text(540,570,'KEY TAG. BAY '+str(k+1)+'. ONE CAR, TWO DRIVERS','BarlowCondensed-Bold',38,INK,'ms',760)
    p.photo(S(IST[k]),ICR[k],720,405,540,840,(1.2,-1,1,-1.2,1.1,-1)[k],IG[k],border=12)
    p.text(540,1120,'Dinner and a film. Home in time.','BarlowCondensed-Medium',46,INK,'ms',760)
    p.lines([(220,1280,860,1280)],INK,3)
    p.text(540,1350,'DRIVER: '+CAST[k]['n'].upper(),'Oswald',40,RED,'ms',760,wt=500)
    for y,s in((1470,'HOST'),(1580,'PICK UP')):p.text(190,y,s,'BarlowCondensed-Bold',32,INK,'ls',160);p.lines([(350,y+16,880,y+16)],INK,3)
    p.hand(540,1700,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,720,'m')
    return p
TABLE=(30,40,62);ORDER='shower curtain|turkey|cider|vending|chicken|pumpkin'
META={'host':'the one with the trunk','door':('Door sign: the Braidwood Inn, one room left','The Braidwood Inn sign: one room left, one bed, no vacancy. Sharing the bed is not up for discussion.'),'show':('The car rental agreement','The rental agreement for the car that caught fire: rented by Del on a card in Neal\'s name, driven the wrong way, roof gone, impounded'),'place':('Motel room door place cards with a secret job','Six motel room doors with a room number, a photo in the window and a secret job on the back'),'game':('Quick draw, travel words','Nine travel words to draw for your partner, twenty seconds each, then shower curtain rings for the food'),'whole':'The Planes, Trains and Automobiles kit laid out flat: the Braidwood Inn sign, the car rental agreement, motel door place cards, a quick draw card and a car hire key tag invite','inside':['A Braidwood Inn sign for the door','The car rental agreement','A motel room door and a secret job for each guest','A quick draw card for every two guests','A car hire key tag for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
