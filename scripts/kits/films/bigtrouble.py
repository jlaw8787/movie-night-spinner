"""Big Trouble in Little China (1986). A loudmouth truck driver follows his friend into a magical underworld under San Francisco's Chinatown.
Showpiece: Jack's daily truck log for the longest day of his life. Door: the skull in neon. Place: a CB radio. Game: thunder, lightning, rain, a three way hand duel. Invite: an IOU in a red envelope."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Big Trouble in Little China (1986)";KEY='big-trouble-in-little-china-1986';PRE='bt'
STILLS={'jack':(22,),'group':(19,),'lopan':(11,),'lightning':(12,),'lair':(16,),'four':(27,),'talk':(21,)
}
CREDIT="Big Trouble in Little China (1986), 20th Century Fox. Still via TMDB.";SHORT='Big Trouble in Little China (1986). Still via TMDB.'
INK=(24,20,22);RED=(196,30,36);GOLD=(222,170,40);CREAM=(248,240,222);JADE=(30,130,110);NEON=(60,200,190)
S=lambda i:f'bt-{i}'
LOG=(224,236,214);LGRN=(40,110,76);NRED=(255,70,60);NTEAL=(70,240,210);NBLUE=(80,160,255);BLK=(20,16,22);FACE=(46,48,54);ENV=(190,24,32);LGOLD=(240,202,100)
stock=lambda k:FACE
NAME=dict(x=560,y=196,w=520,s=112)
FIELDS=dict(guest=dict(x=540,y=690,w=760,s=140,f='felt',rot=-1,col=[24,20,22],a='m'),host=dict(x=400,y=830,w=520,s=96,col=[26,48,142]),day=dict(x=400,y=946,w=310,s=96,col=[26,48,142]),time=dict(x=740,y=946,w=190,s=96,col=[26,48,142]))
CAST=[dict(n='Jack Burton',st='jack',f=(.5,.32,.62),job='You talk big. Tell one tall story tonight about your own bravery, then admit the true version at dessert.'),
 dict(n='Gracie',st='group',f=(.315,.36,.4),fi=(.3,.36,.38),job='You ask all the hard questions. Ask the host one question about tonight\'s film nobody else knows the answer to.'),
 dict(n='Wang Chi',st='group',f=(.67,.44,.36),fi=(.68,.46,.32),job='You are the real hero. Quietly do the useful jobs tonight while someone else takes the credit.'),
 dict(n='Lo Pan',st='lopan',f=(.68,.36,.72),job='You have waited a long time for this meal. Be dramatic every time a new dish arrives at the table.'),
 dict(n='Lightning',st='lightning',f=(.5,.44,.88),job='You arrive with a flash. Start a toast at the table tonight and get everyone to raise a glass.'),
 dict(n='The Lair',st='lair',f=(.49,.42,.84),g=1.15,job='You are full of hidden rooms. Keep one secret about tonight and reveal it after the film.')]
GSTOCK=[CREAM,(244,234,214)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def bolt(p,x,y,s=1.):
    """a small lightning bolt, for scores"""
    P=[(x+4*s,y-28*s),(x-14*s,y+4*s),(x-1*s,y+4*s),(x-6*s,y+28*s),(x+14*s,y-6*s),(x+1*s,y-6*s)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),CREAM,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=3),INK)
def card(p,n):
    c1=(RED,JADE)[n];c2=(JADE,RED)[n]
    p.text(90,240,'Thunder, lightning, rain','Bevan',100,c1,'ls',1480)
    p.text(90,360,'A HAND DUEL FOR TWO. EVERYONE TAKES A TURN','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Two players face off, count to three and throw a hand. Best of five wins the duel and a point. Then the next pair steps up, until everyone has duelled everyone once.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,(a,b) in enumerate((('THUNDER','A closed fist. Thunder beats lightning.'),('LIGHTNING','Two fingers in a zigzag. Lightning beats rain.'),('RAIN','Fingers wiggling down. Rain beats thunder.'))):
        y=760+i*110;p.text(110,y,a,'Oswald',52,c2,'ls',360,wt=600);p.text(480,y,b,'BarlowCondensed-Medium',46,INK,'ls',1100)
    p.text(110,1110,'Same hand? Both players shout the name of a dish on tonight\'s menu. First one wins the throw.','BarlowCondensed-Medium',42,INK,'ls',1420)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'LIGHTNING BOLTS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):bolt(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points clears the takeout boxes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def neon(p,x,y,t,font,size,col,w=None,wt=None):
    """lettering bent out of glowing tube. Plain ink on the black only version"""
    if w:size=shrink(t,font,size,w,wt)
    f=ft(font,size,wt);D=lambda d,sw=0:d.text((x,y),t,font=f,fill=255,anchor='ms',stroke_width=sw)
    if p.low:p.draw(D,TONER);return
    p.draw(lambda d:D(d,10),col,.5,40);p.draw(lambda d:D(d,4),col,.75,12);p.draw(D,col,1.);p.draw(D,tuple(int(v*.35+255*.65) for v in col),.95,3)
def tube(p,P,col,w=14):
    if p.low:p.draw(lambda d:d.line(P,fill=255,width=6,joint='curve'),TONER);return
    for a,b,s in((w+16,.45,34),(w+6,.7,10),(w,1.,1)):p.draw(lambda d:d.line(P,fill=255,width=a,joint='curve'),col,b,s)
    p.draw(lambda d:d.line(P,fill=255,width=w//2,joint='curve'),(255,250,245),.9,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else BLK,4301,low,amt=.5);p.CREDIT=CREDIT
    p.bleed(S('lair'),(.18,0,.82,1),0,0,2480,2180,1.12);wipe(p,0,2180,2480,3508)
    if not low:
        g=np.linspace(0,1,260)[:,None,None];p.C[1920:2180]=p.C[1920:2180]*(1-g*.0)
    tube(p,[(150,2300),(150,3400),(2330,3400),(2330,2300),(150,2300)],NRED,14);tube(p,[(196,2346),(196,3354),(2284,3354),(2284,2346),(196,2346)],NBLUE,9)
    neon(p,1240,2650,'COME ON IN','Righteous',290,NTEAL,1900);neon(p,1240,2840,'if it glows, do not drink it','Pacifico',150,NRED,1850)
    p.text(1240,3040,'Tall stories by the door. Lightning takes the lift.','BarlowCondensed-Medium',104,p.on(CREAM),'ms',1950)
    neon(p,1240,3260,'BIG TROUBLE IN LITTLE CHINA TONIGHT, WITH DINNER','Oswald',104,GOLD,1960,600)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else LOG,4303,low,amt=.8,folds=(1180,2340));p.CREDIT=CREDIT;G=p.on(LGRN);P1=(26,48,142);P2=(190,30,34)
    p.text(130,250,"DRIVER'S DAILY LOG",'Oswald',170,G,'ls',1400,wt=600);p.text(130,330,'ONE CALENDAR DAY. 24 HOURS. TELL THE TRUTH','CourierPrime-Bold',50,G,'ls',1500);p.box(1740,120,2350,340,G,5);p.text(1770,176,'MILES TODAY','CourierPrime-Bold',38,G,'ls');p.hand(2045,308,'mostly down',size=130,a='m',seed=1,w=540)
    for x,a,b,w in((130,'DRIVER','Jack Burton',760),(960,'TRUCK','the Pork Chop Express',1390)):p.text(x,470,a,'CourierPrime-Bold',46,G,'ls');p.hand(x+210,474,b,size=150,seed=len(b),w=w-250);p.lines([(x,504,x+w,504)],G,4)
    X=lambda h:560+h*74.5;Y0_=640;H=130
    p.block(130,560,2350,640,LGRN,0,1.,4);[p.text(X(h),618,'M' if h in(0,24) else 'N' if h==12 else str(h%12),'Oswald',42,p.on(LOG),'ms',wt=600) for h in range(24)]
    for i,t in enumerate(('OFF DUTY','ASLEEP','DRIVING','')):
        y=Y0_+i*H;p.lines([(130,y+H,2350,y+H)],G,4);p.text(150,y+82,t,'Oswald',56,G,'ls',380,wt=600)
        p.lines([(X(h),y,X(h),y+H) for h in range(25)],G,3);p.lines([(X(h+.5),y+H-60,X(h+.5),y+H) for h in range(24)]+[(X(h+q),y+H-34,X(h+q),y+H) for h in range(24) for q in(.25,.75)],G,2)
    p.lines([(130,640,130,640+4*H),(2350,640,2350,640+4*H)],G,4);p.hand(146,Y0_+3*H+86,'fighting a ghost',size=100,col=P2,seed=3,w=400)
    S_=[(0,2),(5,0),(7,2),(11,0),(12.5,2),(13,3),(17,0),(17.5,3),(20.5,1),(20.75,3),(23.25,2),(24,2)];L=[]
    for i,(h,q) in enumerate(S_):
        y=Y0_+q*H+H/2
        if L:L.append((X(h),L[-1][1]))
        L.append((X(h),y))
    p.draw(lambda d:d.line(L,fill=255,width=15,joint='curve'),P2 if not low else TONER)
    p.text(130,1290,'REMARKS. WRITE DOWN ANYTHING UNUSUAL','Oswald',58,G,'ls',1500,wt=600)
    R=(('5 am','unloaded. played cards till sunup'),('11 am','airport with Wang. it went badly'),('1 pm','drove over an old man. he got up'),('1.15','lost the truck. LOST THE TRUCK'),('5 pm','took a lift. wrong floor, very wrong'),('8.30','drank something Egg had in a bag. felt great'),('8.31','knocked myself out. nobody saw'),('8.45','caught a knife. threw it back'),('11 pm','truck found. saved the day, more or less'))
    p.lines([(130,1390+i*112,2350,1390+i*112) for i in range(10)],G,3)
    for i,(a,b) in enumerate(R):
        y=1472+i*112-12;p.hand(150,y+6,a,size=110,seed=i+3,w=260,col=P1);p.hand(460,y+6,b,size=124,seed=i+13,w=1420 if i<9 else 900,col=P2 if i in(3,6) else P1)
    p.stamp('SOBER',2170,1580,-7,96,RED);p.stamp('HONEST',2150,2230,6,96,(40,110,76))
    p.photo(S('four'),(.24,.06,.96,1),1040,690,740,2960,-1.8,1.15,border=32,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.photo(S('jack'),(.14,0,.76,1),760,520,1850,2880,2.2,1.06,border=30,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.hand(1850,3250,'not my lipstick. well, not my idea',size=100,a='m',seed=40,w=840)
    p.block(1300,3290,2360,3440,RED,0,1.);p.text(1830,3400,'"It\'s all in the reflexes."','Bevan',84,p.on(CREAM),'ms',980)
    return p.out('show-black' if low else 'show')
def knob(p,x,y,r,a):
    p.cut_dot(x,y,r,(24,24,28) if not p.low else WHITE,(150,154,160) if not p.low else INK,5);p.lines([(x,y,x+(r-8)*np.sin(a),y-(r-8)*np.cos(a))],p.on((240,240,240)),8)
def front(p,k,c):
    C=p.on((226,228,232));p.box(16,16,CW-16,F-16,p.on((150,154,162)),7,22)
    for x in(44,CW-44):
        for y in(44,F-44):p.cut_dot(x,y,13,(150,154,160),INK,3)
    p.block(76,76,470,F-76,(14,14,18),16,1.);p.cut(S(c['st']),face(c['f'],1.),366,366,273,F//2,lambda d,w,h:d.rounded_rectangle((0,0,w,h),12,fill=255),0,c.get('g',1.08))
    p.block(530,84,1110,226,CREAM,8,1.);p.box(530,84,1110,226,INK,4,8)
    p.text(530,300,c['n'].upper(),'Oswald',62,C,'ls',580,wt=600)
    p.block(530,340,700,480,(30,6,8),10,1.);p.text(615,452,str(11+k),'VT323',150,p.on((255,64,50)),'ms',150);p.text(530,F-28,'CHANNEL','BarlowCondensed-Bold',26,C,'ls')
    for i,(x,t) in enumerate(((790,'VOLUME'),(920,'SQUELCH'),(1050,'BRAGGING'))):knob(p,x,402,50,(.6,-1.,2.3)[i]);p.text(x,482,t,'BarlowCondensed-Bold',30,C,'ms',120)
    p.text(CW-64,F-28,SHORT,'CourierPrime-Regular',13,C,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,LOG,0,1.,0);G=p.on(LGRN);p.box(26,26,CW-26,F-26,G,6);p.text(66,126,'Radio in, then keep it quiet','Oswald',58,G,'ls',700,wt=600);p.text(CW-66,126,c['n'],'BarlowCondensed-Bold',48,INK,'rs',340);p.lines([(66,154,CW-66,154)],G,5);job(p,c,66,190,1046,58,'BarlowCondensed-Medium',lead=1.22);p.text(66,490,'Over and out. Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(RED),'ls',1040)
def invite(k):
    p=Page(IW,IH,(120,14,20),4340+k,amt=.5);p.CREDIT=SHORT
    def note(q):
        q.box(26,26,q.W-26,q.H+80,(90,130,100),5);q.text(q.W/2,220,'I.O.U.','AlfaSlabOne',210,INK,'ms',700);q.text(q.W/2,320,'ONE DINNER, PAID IN FULL TONIGHT','Oswald',54,(40,110,76),'ms',800,wt=600)
        q.text(80,600,'TO','Oswald',54,(40,110,76),'ls',wt=600)
        for y in(626,):q.lines([(80,y,q.W-80,y)],INK,4)
        for y,s in((746,'FROM'),(862,'DUE')):q.text(80,y,s,'Oswald',54,(40,110,76),'ls',wt=600);q.lines([(300,y+22,q.W-80,y+22)],INK,3)
    p.slip(540,660,920,1160,0,(246,242,222),note,6+k)
    p.block(40,1020,1040,1880,ENV,14,1.);p.block(40,1020,1040,1046,(214,50,50),0,.7,0);p.box(70,1072,1010,1850,LGOLD,6,8);p.box(86,1088,994,1834,LGOLD,2,4)
    c=CAST[k];p.cut(S(c['st']),face(c.get('fi',c['f']),1.),470,470,540,1352,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.08));p.draw(lambda d:d.ellipse((290,1102,790,1602),outline=255,width=13),LGOLD)
    p.text(540,1684,'Nothing or double','Bevan',68,LGOLD,'ms',820);p.text(540,1768,'BIG TROUBLE, AFTER DINNER','Oswald',62,(252,240,214),'ms',820,wt=600);p.text(540,1818,SHORT,'CourierPrime-Regular',18,LGOLD,'ms');return p
TABLE=(60,20,24);ORDER="dumplings|squid|spring rolls|ribs|ho fun|fried rice|gai lan|fortune cookies|potion";ORDER="dumplings|squid|spring rolls|ribs|ho fun|fried rice|gai lan|fortune cookies|potion"
META={'host':'Wang, who runs the restaurant','door':('Door sign: the skull in neon','The great neon skull from the film over a glowing sign. If it glows, do not drink it.'),'show':("Jack's truck log","A driver's daily log for the longest day on the road, with the hours drawn in red and nine remarks that get stranger"),'place':('CB radio place cards','Six trucker radios with the photo in the window, a channel each and a dial for bragging, and a message to keep quiet on the back'),'game':('Thunder, lightning, rain','A three way hand duel, best of five, with everyone taking a turn, then lightning bolts for the food'),'whole':"The Big Trouble in Little China kit laid out flat: a neon skull door sign, Jack's truck log, CB radio place cards, a hand duel game card and a red envelope invite",'inside':['The skull in neon for the door',"Jack's truck log, mostly true",'A CB radio and a secret job for each guest','A hand duel card for the table',"A red envelope with an IOU for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
