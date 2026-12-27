"""Speed (1994). A bomb on a Los Angeles city bus that goes off if the bus drops below 50 miles an hour.
Showpiece: the bus fare notice. Door: the destination sign. Place: a speedometer with the needle on 50. Game: fifty seconds, talk without stopping. Invite: a bus transfer slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Speed (1994)";KEY='speed-1994';PRE='sp'
STILLS={
 'jack':(17,),
 'annie':(30,),
 'payne':(56,),
 'harry':(25,),
 'mac':(22,),
 'bus':(35,),
 'air':(47,),
 'escort':(52,),
 'drive':(12,),
 'phone':(45,),
 'smile':(33,)
}
CREDIT="Speed (1994), 20th Century Fox. Still via TMDB.";SHORT='Speed (1994). Still via TMDB.'
INK=(20,24,34);BLUE=(110,160,206);NAVY=(28,52,110);RED=(204,40,40);YEL=(250,204,40);WHITE=(248,248,244)
S=lambda i:f'sp-{i}'
CAST=[dict(n='Jack Traven',st='jack',crop=(0.16,0.0,0.8,1),g=1.0,job='You stay calm when it all goes wrong. If anything spills or drops, take charge of it at once. Never sit still for long.'),
 dict(n='Annie Porter',st='annie',crop=(0.1,0.0,0.72,1),g=1.0,job='You lost your licence for speeding, which is why you take the bus. Offer to drive everyone home. Accept that nobody will let you.'),
 dict(n='Howard Payne',st='payne',crop=(0.34,0.0,1.0,1),g=1.0,job='You were on the bomb squad and you feel nobody thanked you. Mention your pension twice. Smile a little too much.'),
 dict(n='Harry Temple',st='harry',crop=(0.26,0.0,0.68,1),g=1.0,job='You are the clever one of the partnership. Work out one small problem at the table before anyone asks you to.'),
 dict(n='Lieutenant McMahon',st='mac',crop=(0.0,0.0,0.6,1),g=1.0,job='You are in charge. Spend part of dinner on the phone, or pretend to. If anyone calls you sir, tell them it is Mac.'),
 dict(n='Bus 2525',st='bus',crop=(0.1,0.0,0.9,1),g=1.0,job='You must not slow down. Keep the talk going all night. The moment the table goes quiet, start a new subject.')]
stock=lambda k:WHITE
NAME=dict(x=560,y=330,w=560,s=108)
GSTOCK=[WHITE,(246,244,232)]
DISH=dict(x=150,y=(2150,2250),w=520,s=40)
FIELDS=dict(guest=dict(x=540,y=1230,w=640,s=104,f='felt',rot=-1,col=[20,24,34],a='m'),host=dict(x=330,y=1470,w=560,s=78),day=dict(x=330,y=1580,w=330,s=78),time=dict(x=780,y=1580,w=200,s=78))
def door(low):
    p=Page(2480,3508,(232,236,238),401,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(120,120,2360,860,(24,24,26),30)
    p.box(120,120,2360,860,TONER,10,30)
    if not p.low:p.block(200,200,2280,780,WHITE,8)
    p.text(300,620,'33','ArchivoBlack',380,INK,'ls',520)
    p.text(960,560,'DINNER','ArchivoBlack',240,INK,'ls',1240)
    p.text(2200,720,'via FREEWAY','ArchivoBlack',90,INK,'rs',800)
    p.photo(S('bus'),(.0,.0,1,1),1800,1012,1240,1540,1.5,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    if not p.low:p.block(120,2220,2360,2400,NAVY,0)
    p.text(1240,2350,'BOARD AT THE FRONT. DO NOT GET OFF.','BarlowCondensed-Bold',110,p.on(WHITE,TONER),'ms',2100)
    for i,t in enumerate(('Minimum speed tonight: fifty miles an hour.','Mind the gap in the freeway.','Exact change only. The driver cannot stop.')):p.text(1240,2600+i*140,t,'BarlowCondensed-Medium',96,INK,'ms',2100)
    p.text(1240,3260,'SPEED TONIGHT, WITH DINNER','FugazOne',130,p.on(RED,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(196,200,202),403,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    if not p.low:p.block(130,130,2350,3380,WHITE,24)
    p.box(130,130,2350,3380,NAVY,8,24)
    if not p.low:p.block(130,130,2350,520,NAVY,24);p.block(130,400,2350,520,NAVY,0)
    p.draw(lambda d:d.ellipse((240,190,520,470),outline=255,width=14),p.on(WHITE,TONER))
    p.text(380,380,'33','ArchivoBlack',130,p.on(WHITE,TONER),'ms')
    p.text(620,330,'FARES AND CONDITIONS','ArchivoBlack',110,p.on(WHITE,TONER),'ls',1650)
    p.text(620,450,'ROUTE 33 DOWNTOWN, VIA FREEWAY. THIS BUS: 2525','BarlowCondensed-Bold',62,p.on(YEL,TONER),'ls',1650)
    R=[('Adult','$1.10'),('Seniors and children','55c'),('Transfer','25c'),('Tourists','$1.10, plus the view')]
    y=660
    for a,b in R:p.text(260,y,a,'BarlowCondensed-Medium',84,INK,'ls',1200);p.text(2220,y,b,'BarlowCondensed-Bold',84,INK,'rs',900);p.lines([(260,y+34,2220,y+34)],(190,196,206),3);y+=130
    p.text(260,y+110,'CONDITIONS OF TRAVEL','ArchivoBlack',84,RED,'ls',1900);y+=240
    C=['1. This bus must not drop below 50 miles per hour.','2. Passengers may not leave the bus while it is moving. It will be moving.','3. Exact change only. The driver is not able to stop for change.','4. Do not pull the stop cord. The bus will not be stopping.','5. Drivers wanted. A current licence is preferred but not essential.','6. Some parts of the freeway are unfinished. Please hold on.','7. This route does not go to the airport. Tonight it may.']
    for t in C:y=p.para(260,y,t,'BarlowCondensed-Medium',80,1950,INK,1.2)+40
    p.photo(S('air'),(.0,.0,1,1),1000,560,760,3000,-2.5,1.0,border=16,tapes=((0,-1,90),))
    p.para(1400,2840,'Issued by the transit authority. Complaints to the driver, who has had a very long day.','BarlowCondensed-Medium',52,820,INK,1.25)
    p.stamp('KEEP ABOVE 50',1820,3180,-6,84,RED)
    return p.out('show-black' if low else 'show')
def dial(p,cx,cy,r,needle=50):
    if not p.low:p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),(26,28,34),1.)
    p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=8),p.on((150,150,150),TONER))
    p.draw(lambda d:d.arc((cx-r+26,cy-r+26,cx+r-26,cy+r-26),135,135+270*.5,fill=255,width=16),RED)
    for v in range(0,101,10):
        a=np.radians(135+270*v/100);x0,y0=cx+np.cos(a)*(r-30),cy+np.sin(a)*(r-30);x1,y1=cx+np.cos(a)*(r-62),cy+np.sin(a)*(r-62)
        p.lines([(x0,y0,x1,y1)],p.on(WHITE,TONER),5)
        if v%20==0:p.text(cx+np.cos(a)*(r-96),cy+np.sin(a)*(r-96)+12,str(v),'BarlowCondensed-Bold',34,p.on(WHITE,TONER),'ms')
def front(p,k,c):
    p.box(40,40,CW-40,F-40,NAVY,4,10)
    cx,cy,r=270,272,232;dial(p,cx,cy,r)
    p.cut(S(c['st']),c['crop'],210,210,cx,cy+40,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    a=np.radians(135+270*.5);p.lines([(cx,cy,cx+np.cos(a)*(r-40),cy+np.sin(a)*(r-40))],RED,10)
    p.draw(lambda d:d.ellipse((cx-16,cy-16,cx+16,cy+16),fill=255),RED)
    p.text(cx,cy+r-20,'MPH','BarlowCondensed-Bold',30,p.on(WHITE,TONER),'ms')
    p.lines([(560,380,CW-90,380)],INK,3)
    p.text(560,450,'ABOARD: '+c['n'].upper(),'BarlowCondensed-Bold',36,NAVY,'ls',560)
    p.text(560,500,'Keep it above fifty all night.','BarlowCondensed-Medium',32,INK,'ls',560)
def back(p,k,c):
    p.text(60,115,'TRAVELLING AS','FugazOne',56,RED,'ls',560);p.text(CW-60,115,c['n'],'BarlowCondensed-Bold',48,INK,'rs',480)
    p.lines([(60,145,CW-60,145)],INK,4)
    job(p,c,60,220,1060,48,'BarlowCondensed-Medium');p.text(60,505,'If you tell anyone your job, it is armed.','BarlowCondensed-Medium',32,NAVY,'ls',1060)
T=['Bus etiquette','The best road trip snack','Lifts, and why you take the stairs','Your licence photo','Coffee','The worst traffic you have been in','A job you would never do','Why you would be good in a crisis','Airports','Your first car','Keeping calm','The perfect pudding']
def card(p,n):
    c1=(RED,NAVY)[n]
    p.text(90,260,'FIFTY','FugazOne',220,c1,'ls',1480);p.text(90,340,'SECONDS. FOR TWO. NO SLOWING DOWN','BarlowCondensed-Bold',50,INK,'ls',1480)
    p.para(90,420,'Pick a subject below and talk about it for fifty seconds while your partner times you. You lose the turn if you stop, say um, repeat a word that matters, or wander off the subject. Your partner calls it. Write down how far you got. Then swap.','BarlowCondensed-Medium',50,1480,INK,1.28)
    y=840;p.text(90,y-20,'SUBJECTS','BarlowCondensed-Bold',42,c1,'ls');y+=80
    for i,t in enumerate(T):
        yy=y+(i//2)*112;x=90+(i%2)*740
        p.text(x,yy,str(i+1).rjust(2),'BarlowCondensed-Bold',54,c1,'ls');p.text(x+80,yy,t,'BarlowCondensed-Medium',54,INK,'ls',640)
    p.text(90,1600,'SECONDS LASTED','BarlowCondensed-Bold',42,c1,'ls',600)
    for i in range(6):
        x=90+i*248;p.box(x,1640,x+220,1790,INK,4);p.text(x+20,1680,'Turn '+str(i+1),'BarlowCondensed-Medium',30,INK,'ls')
    p.text(90,1880,'Highest total picks the film. Lowest total does the washing up.','BarlowCondensed-Medium',46,INK,'ls',1480)
    if not p.low:p.block(90,1960,1570,2310,(28,30,36),18)
    else:p.box(90,1960,1570,2310,TONER,5,18)
    p.text(150,2050,'STEERING WHEELS FOR THE FOOD','BarlowCondensed-Bold',42,p.on(YEL,TONER),'ls',900)
    for i in(0,1):
        for q in range(5):
            x=1000+q*110;y=DISH['y'][i]-14
            p.draw(lambda d,x=x,y=y:[d.ellipse((x-38,y-38,x+38,y+38),outline=255,width=8),d.line((x-36,y,x+36,y),fill=255,width=6),d.line((x,y,x,y+36),fill=255,width=6)],p.on(WHITE,TONER))
    if not p.low:
        for i in(0,1):p.block(140,DISH['y'][i]-48,700,DISH['y'][i]+16,WHITE,6)
IST=['escort','drive','smile','phone','air','jack'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['take the 33','hold on tight','do not be late','bring exact change','it is a long ride','keep it above fifty']
def invite(k):
    p=Page(IW,IH,(28,52,110),460+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(150,90,930,1830,(250,236,170),4)
    for y in range(130,1800,60):p.draw(lambda d,y=y:d.ellipse((168,y,186,y+18),fill=255),(28,52,110))
    p.text(560,230,'TRANSFER','ArchivoBlack',96,INK,'ms',700);p.text(560,300,'ROUTE 33. BUS 2525. GOOD FOR ONE DINNER','BarlowCondensed-Bold',34,RED,'ms',700)
    p.photo(S(IST[k]),ICR[k],620,350,560,560,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(560,850,'Dinner and a film. Do not get off.','BarlowCondensed-Medium',44,INK,'ms',700)
    p.hand(560,950,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,700,'m')
    p.lines([(250,1250,870,1250)],INK,3)
    p.text(560,1320,'PASSENGER: '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',38,RED,'ms',700)
    for y,s in((1470,'HOST'),(1580,'WHEN')):p.text(220,y,s,'BarlowCondensed-Bold',32,INK,'ls',200);p.lines([(330,y+16,890,y+16)],INK,3)
    for i,h in enumerate(('6','7','8','9','10','11')):x=250+i*110;p.box(x,1650,x+90,1740,INK,3);p.text(x+45,1715,h,'BarlowCondensed-Bold',40,INK,'ms')
    p.draw(lambda d:d.ellipse((250+110+20,1670,250+110+70,1720),fill=255),(28,52,110));return p
TABLE=(70,90,120);ORDER='taco|burger|nachos|corn|ice cream|snack'
META={'host':'the driver who cannot stop','door':('Door sign: route 33, dinner, via freeway','A bus destination sign: 33 Dinner via Freeway. Board at the front, do not get off, mind the gap in the freeway. Speed tonight.'),'show':('The bus fare notice','Fares and conditions for route 33, bus 2525: this bus must not drop below 50 miles per hour, exact change only, drivers wanted, licence preferred'),'place':('Speedometer place cards with a secret job','Six speedometers with the needle on 50, a photo in the dial and a secret job on the back'),'game':('Fifty seconds','Talk on a subject for fifty seconds without stopping or repeating, then steering wheels for the food'),'whole':'The Speed kit laid out flat: a bus destination sign for the door, the fare notice, speedometer place cards, a fifty seconds card and a transfer slip invite','inside':['A bus destination sign for the door','The bus fare notice','A speedometer and a secret job for each guest','A fifty seconds card for every two guests','A transfer slip invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
