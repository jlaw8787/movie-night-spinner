"""Kill Bill: Vol. 1 (2003). A bride wakes up, wiggles her big toe, and starts working through a list.
Showpiece: the list, two names crossed off, and tonight's dinner list under it. Door: the House of Blue Leaves. Place: a wooden sushi bar menu slat. Game: the stare down. Invite: a boarding pass to Tokyo."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Kill Bill: Vol. 1 (2003)";KEY='kill-bill-vol-1-2003';PRE='kb1'
STILLS={
 'bride':(35,),
 'oren':(96,),
 'gogo':(84,),
 'elle':(80,),
 'hanzo':(56,),
 'entourage':(23,),
 'bike':(20,),
 'plane':(51,),
 'list':(74,),
 'snow':(55,),
 'leaves':(106,),
 'blue':(41,),
 'window':(27,)
}
CREDIT="Kill Bill: Vol. 1 (2003), Miramax. Still via TMDB.";SHORT='Kill Bill: Vol. 1 (2003). Still via TMDB.'
INK=(20,20,22);YEL=(244,200,20);RED=(196,30,30);WOOD=(196,160,112);BLUE=(36,70,180);PAPER=(246,244,236)
S=lambda i:f'kb1-{i}'
CAST=[dict(n='The Bride',st='bride',crop=(0.1,0.0,0.9,1),g=1.0,job='You have a list. Cross things off it out loud as dinner goes on. Before you stand up, wiggle your big toe.'),
 dict(n='O-Ren Ishii',st='oren',crop=(0.5,0.0,0.92,1),g=1.15,job='You run this table. Insist the dinner is in your honour. Settle every argument with one cold look.'),
 dict(n='Gogo Yubari',st='gogo',crop=(0.24,0.0,0.74,1),g=1.15,job='You are polite and terrifying. Smile at everyone. Ask one guest a very personal question, sweetly.'),
 dict(n='Elle Driver',st='elle',crop=(0.3,0.0,0.66,0.85),g=1.15,job='Whistle quietly whenever you walk past someone. Bring a gift for the host and refuse to say what is in it.'),
 dict(n='Hattori Hanzo',st='hanzo',crop=(0.02,0.0,0.48,1),g=1.0,job='You make the best sushi in Okinawa and the best of something else too. Insist you are retired. Serve someone anyway.'),
 dict(n='Sofie Fatale',st='entourage',crop=(0.7,0.0,0.98,0.7),g=1.15,job='You translate for the host. Repeat everything the host says, slightly more politely.')]
stock=lambda k:(230,214,180)
NAME=dict(x=560,y=380,w=520,s=104)
GSTOCK=[PAPER,(250,246,224)]
DISH=dict(x=90,y=(2180,2280),w=560,s=44)
FIELDS=dict(guest=dict(x=160,y=1200,w=560,s=96,f='felt',rot=-1,col=[20,20,22]),host=dict(x=330,y=1530,w=560,s=80),day=dict(x=330,y=1640,w=330,s=80),time=dict(x=780,y=1640,w=200,s=80))
def door(low):
    p=Page(2480,3508,(30,30,34) if not low else (250,250,250),351,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    W=p.on(PAPER,TONER)
    p.bleed(S('leaves'),(.0,.0,1,1),0,0,2480,1395,1.1)
    if not p.low:p.block(0,1395,2480,1640,BLUE,0)
    p.text(1240,1560,'THE HOUSE OF BLUE LEAVES','ArchivoBlack',140,W,'ms',2300)
    p.text(1240,1840,'PRIVATE PARTY UPSTAIRS. THE BAND IS ON AT EIGHT.','ArchivoBlack',70,p.on(YEL,TONER),'ms',2200)
    for i,t in enumerate(('Swords at the door, please. Most of you have one.','Leave your shoes on. It is that kind of evening.','Tables for eighty eight are not available.')):p.text(1240,2100+i*130,t,'BarlowCondensed-Medium',86,W,'ms',2200)
    p.lines([(380,2560,2100,2560)],p.on(YEL,TONER),8)
    p.text(1240,2760,'KILL BILL: VOL. 1 TONIGHT','ArchivoBlack',120,p.on(YEL,TONER),'ms',2200)
    p.text(1240,2900,'WITH DINNER','ArchivoBlack',90,W,'ms',2200)
    p.hand(1240,3220,'the sushi is fresh. the host is cranky.',size=104,col=p.on((220,220,226),PENCIL),rot=-1.5,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(248,248,242),353,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    p.lines([(0,y,2480,y) for y in range(380,3508,96)],p.on((150,190,220),(200,200,200)),3)
    p.lines([(300,0,300,3508)],p.on((220,120,120),(180,180,180)),4)
    for y in range(240,3508,560):p.draw(lambda d,y=y:d.ellipse((80,y,150,y+70),fill=255),(220,220,214))
    R=p.on(RED,TONER)
    p.hand(420,330,'Death List Five',font='PermanentMarker',size=150,col=INK,rot=0,seed=1,w=1500)
    p.lines([(400,380,1900,390)],INK,10)
    L=[('O-Ren Ishii','cottonmouth',True),('Vernita Green','copperhead',True),('Budd','sidewinder',False),('Elle Driver','California mountain snake',False),('Bill','',False)]
    y=560
    for i,(n,c,x) in enumerate(L):
        p.draw(lambda d,y=y:d.ellipse((380,y-110,520,y+20),outline=255,width=8),INK);p.hand(422,y-10,str(i+1),font='PermanentMarker',size=100,col=INK,seed=i)
        p.hand(600,y,n,font='PermanentMarker',size=120,col=R,rot=-.5,seed=10+i,w=1300)
        if c:p.hand(700,y+70,c,font='ReenieBeanie',size=70,col=R,seed=20+i,w=900)
        if x:p.strike([(560,y-40),(1000,y-48),(1500,y-36)],INK,10)
        y+=190
    p.photo(S('list'),(.0,.0,1,1),620,350,1980,880,5,1.0,border=16,tapes=((0,-1,90),))
    p.photo(S('snow'),(.0,.0,1,1),620,350,1960,1340,-4,1.0,border=16,tapes=((0,-1,80),))
    p.hand(420,1720,'and tonight',font='PermanentMarker',size=110,col=INK,seed=33,w=1200);p.lines([(400,1760,1400,1768)],INK,8)
    D=[('sushi, from Okinawa',True),('gyoza',True),('ramen',False),('matcha ice cream',False),('the film',False)]
    y=1940
    for i,(n,x) in enumerate(D):
        p.hand(422,y,str(i+1)+'.',font='PermanentMarker',size=90,col=INK,seed=40+i);p.hand(560,y,n,font='PermanentMarker',size=100,col=R,rot=-.5,seed=50+i,w=1400)
        if x:p.strike([(540,y-34),(900,y-40),(1300,y-30)],INK,9)
        y+=170
    p.hand(420,2900,'slept for four years. woke up hungry.',font='ReenieBeanie',size=100,col=BIRO,rot=-1,seed=60,w=1800)
    p.hand(420,3060,'revenge is a dish best served cold. so is the ice cream.',font='ReenieBeanie',size=90,col=BIRO,rot=.6,seed=61,w=1900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(60,30,CW-60,F-30,WOOD,6);p.draw(lambda d:[d.line((70,y,CW-70,y+8),fill=255,width=2) for y in range(60,F-40,22)],(176,140,96),.5)
    p.box(60,30,CW-60,F-30,p.on((120,90,60),TONER),5,6)
    p.draw(lambda d:[d.ellipse((CW//2-14,50,CW//2+14,78),fill=255)],p.on((90,64,40),TONER))
    p.photo(S(c['st']),c['crop'],320,360,270,F//2+10,0,c['g'],border=10,credit=False)
    p.text(600,170,'TONIGHT','ArchivoBlack',40,p.on(RED,TONER),'ls',460)
    p.text(600,230,'FROM THE SUSHI BAR','BarlowCondensed-Bold',34,INK,'ls',460)
    p.lines([(560,400,CW-100,400)],INK,3)
    p.text(560,456,c['n'].upper(),'ArchivoBlack',34,INK,'ls',520)
def back(p,k,c):
    p.text(60,120,'YOUR ROLE','ArchivoBlack',64,INK,'ls',500);p.text(CW-60,120,c['n'],'BarlowCondensed-Bold',50,RED,'rs',560)
    if not p.low:p.block(60,140,CW-60,154,YEL,0)
    job(p,c,60,220,1060,50,'BarlowCondensed-Medium');p.text(60,505,'Those of you lucky enough to have a sword, keep it under the table.','BarlowCondensed-Medium',30,INK,'ls',1060)
def card(p,n):
    c1=(INK,RED)[n]
    if not p.low:p.block(0,0,GW,90,YEL,0);p.block(0,90,GW,110,INK,0)
    p.text(90,300,'THE STARE DOWN','ArchivoBlack',120,c1,'ls',1480);p.text(90,370,'FOR TWO. NO SWORDS. NO BLINKING','BarlowCondensed-Bold',44,INK,'ls',1480)
    p.para(90,440,'Face your partner. On three, lock eyes. First to blink, look away or laugh loses the round. Best of three makes a match. Play one match each course.','BarlowCondensed-Medium',50,1480,INK,1.3)
    R=[('Starter','Plain. No talking.'),('Main','The loser of the last match may say one word, once.'),('Pudding','Both of you hold a spoon in your mouth. Mind the ice cream.')]
    y=800
    for i,(h,t) in enumerate(R):
        p.text(90,y,h.upper(),'ArchivoBlack',56,c1,'ls',500);p.text(90,y+70,t,'BarlowCondensed-Medium',46,INK,'ls',1000)
        for j in range(3):x=1120+j*150;p.box(x,y-60,x+110,y+50,INK,4)
        y+=300
    p.text(1270,760-60,'ROUNDS WON','BarlowCondensed-Bold',32,INK,'ms')
    p.para(90,1740,'Whoever wins more matches picks the film. The loser wiggles their big toe on request.','BarlowCondensed-Medium',48,1480,INK,1.3)
    p.lines([(90,2030,1570,2030)],INK,5)
    p.text(90,2100,'SUSHI FOR THE FOOD, OUT OF FIVE','ArchivoBlack',36,c1,'ls',760)
    for i in(0,1):
        for q in range(5):
            x=880+q*130;y=DISH['y'][i]-18
            if p.low:p.draw(lambda d,x=x,y=y:[d.rounded_rectangle((x-46,y-6,x+46,y+30),16,outline=255,width=5),d.rounded_rectangle((x-44,y-34,x+44,y+2),16,outline=255,width=5)],TONER)
            else:p.draw(lambda d,x=x,y=y:d.rounded_rectangle((x-46,y-6,x+46,y+30),16,fill=255),(250,250,246));p.draw(lambda d,x=x,y=y:d.rounded_rectangle((x-46,y-6,x+46,y+30),16,outline=255,width=3),(150,150,150));p.draw(lambda d,x=x,y=y:d.rounded_rectangle((x-44,y-34,x+44,y+2),16,fill=255),(240,110,80))
IST=['plane','window','bike','blue','snow','hanzo'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.0,1.05,1.0,1.0,1.0,1.0]
INT=['bring an appetite','window seat, sword stays with you','the bike is yellow','leave the lights on','dress warm, it may snow','ask for the sushi']
def invite(k):
    p=Page(IW,IH,(36,36,40),410+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(90,90,990,1830,PAPER,20)
    p.block(90,90,990,300,YEL,20);p.block(90,240,990,300,YEL,0)
    p.text(540,220,'BOARDING PASS','ArchivoBlack',80,INK,'ms',820)
    p.text(160,380,'TO','BarlowCondensed-Bold',34,INK,'ls');p.text(160,470,'TOKYO','ArchivoBlack',90,RED,'ls',500)
    p.text(920,380,'SEAT','BarlowCondensed-Bold',34,INK,'rs');p.text(920,470,str(k+1)+'A','ArchivoBlack',90,INK,'rs',300)
    p.photo(S(IST[k]),ICR[k],720,400,540,760,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=10)
    p.lines([(150,1000,930,1000)],INK,3);p.draw(lambda d:[d.line((x,1000,x+16,1000),fill=0) for x in range(150,930,32)],INK)
    p.text(160,1070,'PASSENGER','BarlowCondensed-Bold',30,INK,'ls')
    p.lines([(150,1220,930,1220)],INK,3)
    p.text(540,1300,'TRAVELLING AS '+CAST[k]['n'].upper(),'ArchivoBlack',36,RED,'ms',820)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(160,y,s,'BarlowCondensed-Bold',30,INK,'ls',200);p.lines([(300,y+16,930,y+16)],INK,3)
    p.hand(540,1760,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,760,'m');return p
TABLE=(30,30,34);ORDER='sushi|gyoza|yakitori|ramen|corn|matcha'
META={'host':'O-Ren Ishii','door':('Door sign: the House of Blue Leaves','The House of Blue Leaves. Private party upstairs. Swords at the door. Kill Bill: Vol. 1 tonight.'),'show':('The list, and tonight\'s list','The list of five names with two crossed off, and under it tonight\'s list: sushi and gyoza crossed off, ramen, ice cream and the film to go'),'place':('Sushi bar menu slat place cards with a secret job','Six wooden menu slats with a photo on the front and a secret job on the back'),'game':('The stare down','A stare down for two, three matches over three courses, then sushi for the food'),'whole':'The Kill Bill kit laid out flat: the House of Blue Leaves door sign, the list, wooden menu slat place cards, a stare down card and a boarding pass invite','inside':['A House of Blue Leaves sign for the door','The list, and tonight\'s list','A menu slat and a secret job for each guest','A stare down card for every two guests','A boarding pass invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
