"""Top Gun (1986). The best of the best, and a long list of complaints about one of them.
Showpiece: a flight report full of complaints. Door: the pattern is full. Place: call sign tags. Game: lock on, radar. Invite: transfer orders."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Top Gun (1986)';KEY='top-gun-1986';PRE='topgun'
STILLS={
 'mav':(55,),
 'goose':(27,),
 'ice':(17,),
 'charlie':(12,),
 'stinger':(73,),
 'bike':(40,),
 'jets':(36,),
 'carrier':(19,),
 'bar':(16,),
 'walk':(20,),
 'locker':(8,)
}
CREDIT='Top Gun (1986), Paramount Pictures. Still via TMDB.';SHORT='Top Gun (1986). Still via TMDB.'
NAVY=(24,40,76);KH=(214,198,154);INK=(26,28,32);RD=(186,32,40);SUN=(230,136,54);LEA=(110,70,42);GOLD=(206,166,74);PAPER=(244,242,232)
S=lambda i:f'topgun-{i}'
CAST=[dict(n='Maverick',st='mav',crop=(0.12,0.0,0.88,1),g=1.05,job='You feel the need for speed. Be first to every dish. Ask twice if you can do a flyby of the kitchen.'),
 dict(n='Goose',st='goose',crop=(0.7,0.0,1,0.9),g=1.1,job='You are everybody\'s best friend. Back up whatever the person on your right says. Play the table like a piano.'),
 dict(n='Iceman',st='ice',crop=(0.0,0.0,0.55,1),g=1.05,job='You are cool, calm and slightly annoyed by somebody. Snap your teeth at them once. Win the night politely.'),
 dict(n='Charlie',st='charlie',crop=(0.25,0.0,0.75,1),g=1.0,job='You know more about all this than anyone at the table. Correct one person on a fact. Smile while you do it.'),
 dict(n='Stinger',st='stinger',crop=(0.0,0.45,0.38,1),g=1.15,job='You run this table. Tell someone their ego is writing cheques. Ask for everybody\'s best behaviour. Get none.'),
 dict(n='The Motorbike',st='bike',crop=(0.35,0.2,0.75,1),g=1.05,job='You do not wear a helmet in this film, so wear something else. Race one guest to the kitchen. Lose on purpose.')]
stock=lambda k:PAPER
NAME=dict(x=56,y=430,w=560,s=118)
GSTOCK=[PAPER,(232,228,212)]
DISH=dict(x=90,y=(2146,2250),w=600,s=44)
FIELDS=dict(guest=dict(x=260,y=724,w=700,s=118,f='felt',rot=.4,col=[26,28,32]),host=dict(x=300,y=1500,w=700,s=96),day=dict(x=300,y=1620,w=420,s=96),time=dict(x=800,y=1620,w=210,s=96))
def door(low):
    p=Page(2480,3508,PAPER,121,low);p.CREDIT=CREDIT
    p.bleed(S('carrier'),(.0,.0,1,1),0,0,2480,1700,1.05)
    p.block(0,1700,2480,1980,RD,low=0);p.text(1240,1890,'THE PATTERN IS FULL','SairaStencilOne',190,p.on(WHITE),'ms',2300)
    if p.low:p.lines([(0,1700,2480,1700),(0,1980,2480,1980)],TONER,8)
    p.text(1240,2200,'READY ROOM','Graduate',150,NAVY,'ms',2200)
    for i,(a,b) in enumerate((('FLYBYS','not past the tower'),('HARD DECK','10,000 feet'),('SUNGLASSES','on'),('SINGING','one song only'),('DINNER','cleared to land'))):y=2380+i*130;p.text(240,y,a,'Graduate',80,INK,'ls');p.text(2240,y,b,'BarlowCondensed-Bold',84,RD if i in(0,4) else INK,'rs',1100);p.lines([(240,y+36,2240,y+36)],INK,4)
    p.text(1240,3110,'TOP GUN TONIGHT, WITH DINNER','Graduate',112,NAVY,'ms',2200)
    p.hand(1240,3340,'the coffee is hot, please do not buzz the tower',size=130,col=BIRO,rot=-1.5,seed=5,a='m',w=2200);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(246,244,236),123,low);p.CREDIT=CREDIT;t=lambda x,y,s,z=56,c=INK,a='ls',w=None,f='CourierPrime-Regular':p.text(x,y,s,f,z,c,a,w)
    p.box(100,100,2380,3408,INK,6)
    p.text(160,240,'FLIGHT CONDUCT REPORT','Graduate',120,NAVY,'ls',1500);t(2320,200,'FORM 3-ACE',40,a='rs');t(2320,250,'FILE IN TRIPLICATE',40,a='rs')
    p.lines([(100,300,2380,300)],INK,5)
    for i,(a,b) in enumerate((('PILOT','LT. PETE MITCHELL'),('CALL SIGN','MAVERICK'),('RADAR INTERCEPT OFFICER','LT. NICK BRADSHAW, GOOSE'),('REPORTED BY','THE COMMANDING OFFICER, AGAIN'))):
        y=400+i*100;t(160,y,a,44,c=NAVY,f='CourierPrime-Bold');t(900,y,b,54,f='CourierPrime-Bold',w=1400)
    p.lines([(100,790,2380,790)],INK,5);t(160,880,'NATURE OF COMPLAINT',48,RD,f='CourierPrime-Bold');t(2320,880,'TIMES',48,RD,'rs',f='CourierPrime-Bold')
    C=[('Buzzed the control tower. Coffee went all over the Air Boss.','2'),('Flew upside down, very close above another jet. Took a photo.','1'),('Went below the hard deck. Says he had the shot.','1'),
       ('Left his wingman to chase a better target.','1'),('Sang an old song to a woman in a bar. The whole bar joined in.','1'),('Followed the same woman into the ladies\'.','1'),
       ('Played volleyball. Shirts optional, apparently.','1'),('Attitude.','ongoing')]
    for i,(a,b) in enumerate(C):
        y=1000+i*150;p.box(160,y-50,214,y+4,INK,4);p.text(187,y-10,'X','ArchivoBlack',44,RD,'mm');t(260,y,a,52,w=1820);t(2320,y,b,56,a='rs',f='CourierPrime-Bold')
        p.lines([(160,y+40,2320,y+40)],(170,170,170),2)
    p.lines([(100,2240,2380,2240)],INK,5);t(160,2330,'COMMANDING OFFICER\'S REMARKS',48,RD,f='CourierPrime-Bold')
    p.hand(160,2480,'"Son, your ego is writing checks',size=104,col=BIRO,rot=-1,seed=2,w=1300);p.hand(220,2600,'your body can\'t cash."',size=104,col=BIRO,rot=-1,seed=3,w=1200)
    p.hand(160,2760,'Also he is very good. Do not tell him.',size=96,col=BIRO,rot=-1,seed=4,w=1300)
    p.photo(S('walk'),(.0,.0,1,1),720,500,1880,2660,3,1.05,border=28,tapes=((0,-1,90),))
    p.stamp('REVIEWED',1880,3060,-8,110,RD);p.stamp('NO ACTION TAKEN',700,3200,4,90,NAVY)
    t(160,3340,'Copy to: Viper. Copy to: the Air Boss, once he has changed his shirt.',40,w=2160);return p.out('show-black' if low else 'show')
def wings(p,cx,cy,s=1.,col=GOLD):
    p.draw(lambda d:[d.polygon([(cx-30*s,cy-12*s),(cx-260*s,cy-40*s+q*24*s),(cx-250*s+q*30*s,cy-4*s+q*10*s),(cx-30*s,cy+14*s)],outline=255,width=int(5*s)) for q in range(3)]+[d.polygon([(cx+30*s,cy-12*s),(cx+260*s,cy-40*s+q*24*s),(cx+250*s-q*30*s,cy-4*s+q*10*s),(cx+30*s,cy+14*s)],outline=255,width=int(5*s)) for q in range(3)]+[d.ellipse((cx-36*s,cy-36*s,cx+36*s,cy+36*s),outline=255,width=int(6*s))],col)
def front(p,k,c):
    p.block(40,40,640,240,LEA,30,low=6);wings(p,340,110,.9,p.on(GOLD));p.text(340,212,c['n'].upper(),'Graduate',50,p.on(GOLD),'ms',540)
    p.text(56,330,'YOUR CALL SIGN','SairaStencilOne',40,RD,'ls');p.lines([(56,450,630,450)],INK,4);p.text(56,505,'THE BEST OF THE BEST, APPARENTLY','BarlowCondensed-Medium',30,INK,'ls',570)
    p.photo(S(c['st']),c['crop'],400,390,915,272,(2.5,-2,1.8,-2.4,2,-1.6)[k],c['g'],border=20)
def back(p,k,c):
    p.block(0,0,CW,150,NAVY,low=4);p.text(56,100,"TONIGHT YOU'RE",'SairaStencilOne',44,p.on(KH),'ls');p.text(CW-56,104,c['n'].upper(),'Graduate',62,p.on(WHITE),'rs',640)
    job(p,c,56,200,1070,50,'CourierPrime-Regular');p.text(56,505,'Talk to me. Tell nobody else.','SairaStencilOne',34,RD,'ls')
MO=['A jet buzzes the tower','A volleyball game','Somebody sings in a bar','Somebody plays the piano','A jet flies upside down','A photo gets taken','A motorbike at sunset','A trophy changes hands']
def card(p,n):
    c1=(NAVY,RD)[n];cx,cy,R=830,1180,560
    p.text(90,200,'Lock on','SairaStencilOne',170,c1,'ls',1000);p.text(1570,200,'RADAR, FRONT SEAT','Graduate',36,INK,'rs')
    p.para(90,270,'Before the film, shade in three targets. Each one that turns up on screen is a kill: draw a star on it. Most kills at the end is the top gun.','CourierPrime-Regular',40,1480)
    if not p.low:p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255),(36,60,52),.9)
    G=p.on((150,220,170))
    p.draw(lambda d:[d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=4) for r in(R,R*.75,R*.5,R*.25)]+[d.line((cx,cy,cx+R*np.cos(a),cy+R*np.sin(a)),fill=255,width=3) for a in np.linspace(0,2*np.pi,8,endpoint=False)+np.pi/8],G)
    p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=10),INK)
    for i,m in enumerate(MO):
        a=-np.pi/2+i*np.pi/4;x,y=cx+R*.66*np.cos(a),cy+R*.66*np.sin(a);L=wrap(m,'BarlowCondensed-Bold',40,230)
        for q,l in enumerate(L):p.text(x,y-(len(L)-1)*22+q*44,l,'BarlowCondensed-Bold',40,p.on(WHITE),'mm')
    p.draw(lambda d:d.ellipse((cx-14,cy-14,cx+14,cy+14),fill=255),G)
    p.text(90,1860,'Wingmen may not share targets. Most kills picks the next film.','CourierPrime-Bold',42,c1,'ls',1480);p.text(90,1930,'Fewest kills is on dishes. Permission to buzz the sink denied.','CourierPrime-Bold',42,INK,'ls',1480)
    p.lines([(90,2010,1570,2010)],INK,5)
    for i in(0,1):
        for q in range(5):x=800+q*130;y=DISH['y'][i]-16;p.box(x-46,y-34,x+46,y+34,INK,5,8);p.text(x,y+2,f'{q+1}G','Graduate',36,INK,'mm')
    p.text(90,2320,'HOW MANY Gs DID THE FOOD PULL?','Graduate',44,INK,'ls',1480)
IST=['jets','bar','locker','charlie','walk','bike'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.1,.0,1,1),(.15,.0,.85,1),(.0,.0,1,.85),(.1,.1,.9,1)];IG=[1.05,1.1,1.05,1.0,1.05,1.05]
INT=['bring aviators','bring a jacket with patches','bring a towel','bring a better fact','wear a flight suit if you have one','no helmet, but drive safely']
def invite(k):
    p=Page(IW,IH,(240,236,222),180+k);p.CREDIT=SHORT
    p.block(0,0,IW,200,NAVY);p.text(540,120,'TRANSFER ORDERS','Graduate',76,p.on(WHITE),'ms',960);p.text(540,176,'ONE PERCENT OF ONE PERCENT','BarlowCondensed-Medium',34,p.on(KH),'ms',960)
    p.photo(S(IST[k]),ICR[k],880,360,540,410,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=20)
    p.text(80,724,'TO','Graduate',50,INK,'ls');p.lines([(240,746,1000,746)],INK,3)
    for i,t in enumerate(('YOU ARE ORDERED TO REPORT FOR','DINNER AND A FILM. SUNGLASSES','ARE ON. THE PATTERN IS NOT FULL.')):p.text(80,840+i*80,t,'CourierPrime-Bold',48,INK,'ls',920)
    p.text(80,1110,'REPORT AS','Graduate',44,INK,'ls');p.text(80,1230,CAST[k]['n'].upper(),'SairaStencilOne',110,RD,'ls',920)
    for y,s in((1500,'FROM'),(1620,'WHEN')):p.text(80,y,s,'Graduate',46,INK,'ls');p.lines([(240,y+20,1000,y+20)],INK,3)
    p.stamp('APPROVED',820,1360,-8,56,RD);p.hand(80,1780,INT[k],'WaitingfortheSunrise',62,PENCIL,.5,k,900);return p
TABLE=(52,58,62);ORDER='burger|wing|pizza|steak|dog'
META={'host':'the commanding officer','door':('Door sign: the pattern is full','Ready room rules: flybys not past the tower, sunglasses on, dinner cleared to land. Top Gun tonight.'),'show':('The flight report full of complaints','A flight conduct report on Maverick: eight complaints, a remark from the commanding officer and two stamps'),'place':('Call sign place cards with a secret job','Six call sign cards with a leather name patch, a photo on the front and a secret job on the back'),'game':('Lock on','A radar scope with eight targets: pick three, score a kill when one turns up, then Gs for the food'),'whole':'The Top Gun kit laid out flat: the ready room door sign, the flight report, call sign cards, a radar game and transfer orders','inside':['A ready room sign for the door','A flight conduct report, full of complaints','A call sign and a secret job for each guest','A radar card each to lock on with','Transfer orders for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
