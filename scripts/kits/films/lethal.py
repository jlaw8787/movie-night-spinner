"""Lethal Weapon (1987). Roger Murtaugh turns fifty the week before Christmas and gets a new partner, Martin Riggs, a narcotics cop nobody can predict.
Showpiece: Riggs's police psych evaluation in its folder. Door: the Murtaugh front door with a wreath. Place: a birthday cake with the photo on the front. Game: guess the year. Invite: Roger's 50th birthday, with the photo inside the 50."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Lethal Weapon (1987)";KEY='lethal-weapon-1987';PRE='lw'
STILLS={
 'riggs':(11,),
 'roger':(17,),
 'pool':(8,),
 'scene':(19,),
 'roof':(7,),
 'trees':(15,)
}
CREDIT="Lethal Weapon (1987), Warner Bros. Still via TMDB.";SHORT='Lethal Weapon (1987). Still via TMDB.'
INK=(26,28,34);NAVY=(26,38,72);GOLD=(206,164,62);RED=(178,34,40);PINE=(30,84,54);CREAM=(248,243,230);MANILA=(222,196,140);CHOC=(92,56,38);CHOC2=(128,80,52);ICE=(250,238,222)
S=lambda i:f'lw-{i}'
CAST=[dict(n='Martin Riggs',st='riggs',crop=(0.33,0.04,0.66,0.62),g=1.0,role='SGT. MARTIN RIGGS, NARCOTICS',job='You are the new partner and nobody is sure about you yet. Do one thing early that makes the host nervous. Then be lovely all night.'),
 dict(n='Roger Murtaugh',st='roger',crop=(0.18,0.14,0.54,0.8),g=1.0,role='SGT. ROGER MURTAUGH, HOMICIDE',job='You turned fifty this week and you have a nice family. Say you are getting too old for this, in your own words, at least twice.'),
 dict(n='The Partners',st='pool',crop=(0.2,0.12,0.8,0.95),g=1.0,role='THE PARTNERS',job='You and the guest opposite are partners tonight. Back them up in every argument, even when they are plainly wrong.'),
 dict(n='The Witness',st='scene',crop=(0.71,0.18,0.98,0.66),g=1.0,role='THE WITNESS',job='You saw everything. Whenever anyone asks what happened, describe it in far too much detail, sunglasses on.'),
 dict(n='Officer on the Scene',st='scene',crop=(0.02,0.05,0.28,0.5),g=1.0,role='OFFICER ON THE SCENE',job='You got here after it was over and you are in charge now. Ask the table to step back from the food. Take notes.'),
 dict(n='The Rooftop',st='roof',crop=(0.06,0.3,0.6,1),g=1.0,role='THE ROOFTOP',job='Somebody will try to leave the table early. Talk them back down to their seat, calmly, with your hand on their arm.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=290,w=560,s=112)
GSTOCK=[CREAM,(242,240,232)]
DISH=dict(x=130,y=(560,650),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1330,w=640,s=104,f='felt',rot=-1,col=[26,28,34],a='m'),host=dict(x=360,y=1545,w=520,s=74),day=dict(x=360,y=1655,w=300,s=74),time=dict(x=800,y=1655,w=160,s=74))
def wreath(p,cx,cy,r):
    rng=np.random.default_rng(7);L=[]
    for i in range(120):
        a=i/120*2*np.pi+rng.normal(0,.03);rr=r+rng.normal(0,r*.09);L.append((cx+rr*np.cos(a),cy+rr*np.sin(a),rng.uniform(.6,1.),a+rng.normal(0,.6)))
    for j,(x,y,s,a) in enumerate(L):
        col=(PINE,(44,110,70),(24,64,42))[j%3];w=r*.17*s;h=r*.07*s;c,sn=np.cos(a),np.sin(a)
        P=[(x+w*c,y+w*sn),(x-h*sn,y+h*c),(x-w*c,y-w*sn),(x+h*sn,y-h*c)]
        if p.low:p.draw(lambda d,P=P:d.polygon(P,outline=255,width=3),TONER)
        else:p.draw(lambda d,P=P:d.polygon(P,fill=255),col,1.)
    for i in range(16):
        a=rng.uniform(0,2*np.pi);rr=r*rng.uniform(.9,1.1);x,y=cx+rr*np.cos(a),cy+rr*np.sin(a);q=r*.045
        if not p.low:p.draw(lambda d,x=x,y=y,q=q:d.ellipse((x-q,y-q,x+q,y+q),fill=255),RED,1.)
        else:p.draw(lambda d,x=x,y=y,q=q:d.ellipse((x-q,y-q,x+q,y+q),outline=255,width=3),TONER)
    by=cy+r*1.02;b=r*.36
    B=[[(cx,by),(cx-b,by-b*.55),(cx-b,by+b*.55)],[(cx,by),(cx+b,by-b*.55),(cx+b,by+b*.55)],[(cx-b*.12,by),(cx-b*.55,by+b*1.2),(cx-b*.3,by+b*1.2)],[(cx+b*.12,by),(cx+b*.55,by+b*1.2),(cx+b*.3,by+b*1.2)]]
    for P in B:
        if not p.low:p.draw(lambda d,P=P:d.polygon(P,fill=255),RED,1.)
        p.draw(lambda d,P=P:d.polygon(P,outline=255,width=4),p.on((120,20,24),TONER))
    p.draw(lambda d:d.ellipse((cx-b*.16,by-b*.16,cx+b*.16,by+b*.16),fill=255),p.on((140,24,28),TONER))
def door(low):
    p=Page(2480,3508,CREAM,1101,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.box(80,80,2400,3428,p.on(RED,TONER),12,10);p.box(116,116,2364,3392,p.on(PINE,TONER),4,8)
    wreath(p,1240,560,330)
    p.text(1240,660,'50','AlfaSlabOne',300,RED,'ms',600)
    p.text(1240,1230,'Happy birthday, Roger','Lobster',190,RED,'ms',2100)
    p.text(1240,1360,'THE MURTAUGH HOUSE. CHRISTMAS WEEK','Oswald',72,NAVY,'ms',2000,wt=600,sp=6)
    p.photo(S('roger'),(.0,.0,1,1),1800,1012,1240,1960,-1.3,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    R=('Knock first. The birthday boy may be in the bath.','The cat is called Burbank. Be nice to him.','Riggs, the dog waits on the porch.','Trish is cooking. Say something kind.')
    for i,t in enumerate(R):p.text(1240,2690+i*120,t,'DMSerifDisplay',82,INK,'ms',2000)
    p.lines([(640,3110,1840,3110)],p.on(GOLD,TONER),4)
    p.text(1240,3240,'LETHAL WEAPON TONIGHT, WITH DINNER','Oswald',86,PINE,'ms',2000,wt=600,sp=5)
    return p.out('door-black' if low else 'door')
def clip(p,x,y,rot=0):
    """a paperclip, flat, standing up from the top edge of a print"""
    a=np.radians(rot);R=lambda u,v:(x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a))
    def path(d):
        for (u0,v0,u1,v1) in((-18,-70,-18,60),(18,-90,18,40),(-6,-50,-6,30)):d.line((R(u0,v0),R(u1,v1)),fill=255,width=8)
        for cu,cv,rr,s0 in((0,-70,18,180),(0,60,18,0),(6,-50,12,180)):
            P=[R(cu+rr*np.cos(np.radians(t)),cv-rr*np.sin(np.radians(t))*(1 if s0==180 else -1)) for t in np.linspace(0,180,20)];d.line(P,fill=255,width=8)
    p.draw(path,(150,152,160))
def show(low):
    p=Page(2480,3508,(250,250,250) if low else NAVY,1103,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    p.block(140,300,2340,3300,MANILA,18,1.);p.block(140,170,820,330,MANILA,18,1.)
    p.text(200,282,'RIGGS, M.  NARCOTICS','SpecialElite',64,INK,'ls',600)
    def ev(q):
        q.text(90,120,'POLICE PSYCHOLOGIST. CONFIDENTIAL','Oswald',44,q.on(RED,TONER),'ls',1700,wt=600,sp=4)
        q.text(90,250,'EVALUATION FOR FIELD DUTY','Oswald',118,INK,'ls',1720,wt=700)
        q.lines([(90,290,1810,290),(90,304,1810,304)],INK,4)
        F=[('Subject','RIGGS, Martin'),('Rank','Sergeant, Narcotics'),('Moving to','Homicide'),('Partner','Sgt. R. Murtaugh'),('Seen by','Dr S. Woods, staff psychologist'),('Date','The week before Christmas')]
        for i,(a,b) in enumerate(F):y=390+i*74;q.text(90,y,a.upper(),'CourierPrime-Bold',44,INK,'ls',340);q.text(460,y,b,'SpecialElite',50,INK,'ls',1340);q.lines([(460,y+18,1810,y+18)],(170,170,170),2)
        y=q.para(90,910,'Background: former Special Forces. Served in Vietnam. A very good shot. Recently widowed. Lives in a trailer on the beach with his dog, Sam.','SpecialElite',50,1720,INK,1.36)
        q.text(90,y+70,'OBSERVED THIS MONTH','CourierPrime-Bold',46,INK,'ls',1700)
        O=[(1,'Opened a drug bust at a Christmas tree lot with a Three Stooges eye poke.'),(1,'Talked a jumper off a roof by cuffing himself to the man. Both came down the quick way.'),(1,'Laughs at the wrong moments. Says he is fine.'),(0,'Follows orders.'),(0,'Plays well with others.')]
        y+=150
        for i,(t,s) in enumerate(O):
            q.box(90,y+4,140,y+54,INK,4)
            if t:q.strike([(98,y+28),(112,y+48),(150,y-12)],BIRO,8)
            y=q.para(180,y,s,'SpecialElite',48,1620,INK,1.3)+34
        q.lines([(90,y+10,1810,y+10)],INK,3)
        y=q.para(90,y+100,'Assessment: not suited to field duty at present. Recommend a desk, a rest, and a sensible partner.','SpecialElite',52,1720,INK,1.36)
        q.text(90,y+90,'Signed','CourierPrime-Regular',40,INK,'ls');q.hand(280,y+100,'S. Woods',font='Yellowtail',size=96,col=INK,seed=3,w=500)
        q.hand(1340,y+70,'Overruled.',size=120,col=RED,seed=5,w=700,rot=-5,a='m',bold=3)
        q.hand(1340,y+165,'He gets the sensible partner.',size=84,col=RED,seed=7,w=800,rot=-5,a='m',bold=2)
        q.hand(1500,y+250,'Capt. Murphy',size=84,col=RED,seed=6,w=480,rot=-5,a='m',bold=2)
    p.slip(1240,1560,1900,2470,-1.2,(252,251,247),ev,1111)
    def sticky(q):
        q.hand(40,120,'roger here.',size=86,col=BIRO,seed=8,w=480)
        q.hand(40,230,'i just turned fifty.',size=80,col=BIRO,seed=9,w=500)
        q.hand(40,340,'why me',size=96,col=BIRO,seed=10,w=480)
    p.slip(1990,3000,560,420,6,(248,226,120),sticky,1113)
    p.photo(S('roof'),(.0,.1,1,1),760,428,640,2970,-4,1.0,border=16)
    clip(p,520,2730,-4)
    p.photo(S('trees'),(.0,.0,1,1),640,360,1360,3080,3,1.0,border=16)
    clip(p,1460,2875,3)
    return p.out('show-black' if low else 'show')
def cake(p,cx,top,w):
    """a chocolate birthday cake side on: plate, sponge, drips, piping and five candles"""
    x0,x1=cx-w/2,cx+w/2;y0,y1=top+120,top+330
    if not p.low:p.block(x0,y0,x1,y1,CHOC,10,1.)
    p.box(x0,y0,x1,y1,p.on((60,34,22),TONER),4,10)
    D=[(x0,y0)]+[(x0+w*t,y0+(32 if i%2 else 10)+14*np.sin(i*1.7)) for i,t in enumerate(np.linspace(0,1,13))]+[(x1,y0)]
    if not p.low:p.draw(lambda d:d.polygon(D+[(x1,y0-14),(x0,y0-14)],fill=255),CHOC2,1.)
    p.draw(lambda d:d.line(D,fill=255,width=4),p.on((60,34,22),TONER))
    for i in range(9):
        x=x0+20+i*(w-40)/8
        if not p.low:p.draw(lambda d,x=x:d.ellipse((x-11,y1-28,x+11,y1-6),fill=255),ICE,1.)
        else:p.draw(lambda d,x=x:d.ellipse((x-11,y1-28,x+11,y1-6),outline=255,width=3),TONER)
    p.block(x0-30,y1,x1+30,y1+18,(210,214,220),9,1.);p.box(x0-30,y1,x1+30,y1+18,p.on((120,124,132),TONER),3,9)
    for i in range(5):
        x=cx-w*.36+i*w*.18;cy0=top+30
        if not p.low:
            p.block(x-9,cy0,x+9,y0-10,(250,248,240),2,1.)
            for k in range(4):p.draw(lambda d,x=x,k=k:d.polygon([(x-9,cy0+10+k*22),(x+9,cy0+k*22),(x+9,cy0+8+k*22),(x-9,cy0+18+k*22)],fill=255),RED,1.)
        p.box(x-9,cy0,x+9,y0-10,p.on((120,120,120),TONER),2,2)
        F=[(x,cy0-56),(x+13,cy0-20),(x,cy0-6),(x-13,cy0-20)]
        if not p.low:p.draw(lambda d,F=F:d.polygon(F,fill=255),(244,176,40),1.)
        else:p.draw(lambda d,F=F:d.polygon(F,outline=255,width=3),TONER)
    return y0,y1
def front(p,k,c):
    p.box(30,30,CW-30,F-30,p.on(NAVY,TONER),4,10)
    y0,y1=cake(p,285,70,400)
    cy=(y0+y1)//2+8
    p.cut(S(c['st']),c['crop'],170,170,285,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((285-90,cy-90,285+90,cy+90),outline=255,width=8),p.on(ICE,TONER))
    p.lines([(560,360,CW-90,360)],INK,3)
    p.text(560,425,c['role'],'Oswald',38,p.on(RED,TONER),'ls',540,wt=600)
    p.text(560,482,'Roger\'s 50th. Christmas week','DMSerifDisplay',36,INK,'ls',540)
def back(p,k,c):
    p.text(60,130,'Your birthday wish','Lobster',80,p.on(RED,TONER),'ls',700);p.text(CW-60,124,c['n'].upper(),'Oswald',34,INK,'rs',340,wt=600)
    p.lines([(60,160,CW-60,160)],INK,3)
    job(p,c,60,236,1060,48,'DMSerifDisplay');p.text(60,505,'Make a wish. Keep it to yourself.','DMSerifDisplay',34,p.on(PINE,TONER),'ls',1060)
QA=[[('Lethal Weapon opens in cinemas',1987),('The Sydney Harbour Bridge opens',1932),('Mad Max opens in cinemas',1979),('Australia II wins the America\'s Cup',1983),('Neighbours goes to air for the first time',1985),('The $1 coin replaces the $1 note',1984),('Expo 88 opens in Brisbane',1988),('The first call on a handheld mobile phone',1973),('The Apple Macintosh goes on sale',1984),('Die Hard opens in cinemas',1988),('The Berlin Wall comes down',1989),('Halley\'s Comet comes past',1986)],
 [('The Sydney Opera House opens',1973),('Crocodile Dundee opens in Australia',1986),('The first Sony Walkman goes on sale',1979),('The first CDs go on sale, in Japan',1982),('Back to the Future opens in cinemas',1985),('The $2 coin arrives',1988),('Medicare starts',1984),('The Rubik\'s Cube is invented',1974),('The first McDonald\'s in Australia opens',1971),('Top Gun opens in cinemas',1986),('Lethal Weapon 2 opens in cinemas',1989),('Mel Gibson is born',1956)]]
def badge(p,x,y,s=1.):
    P=[(x-24*s,y-24*s),(x-9*s,y-28*s),(x,y-36*s),(x+9*s,y-28*s),(x+24*s,y-24*s),(x+22*s,y+6*s),(x,y+32*s),(x-22*s,y+6*s)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),GOLD,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=4),p.on((120,90,30),TONER))
    p.draw(lambda d:d.ellipse((x-9*s,y-10*s,x+9*s,y+8*s),outline=255,width=3),p.on((120,90,30),TONER))
def card(p,n):
    c1=(NAVY,RED)[n];c2=(RED,NAVY)[n]
    p.text(90,215,'Guess','Lobster',150,c2,'ls',500);p.text(470,215,'THE YEAR','Oswald',150,c1,'ls',900,wt=700)
    p.text(1570,215,'19__','AlfaSlabOne',120,p.on(GOLD,TONER),'rs',380)
    p.lines([(90,260,1570,260)],INK,4)
    p.text(90,330,'A GAME FOR TWO. CARD '+('ONE' if n==0 else 'TWO')+' OF TWO. SWAP CARDS FOR ROUND TWO','Oswald',36,INK,'ls',1480,wt=500)
    p.box(90,400,1570,710,INK,4,12)
    p.text(130,470,'POLICE BADGES FOR THE FOOD, OUT OF FIVE','Oswald',38,c1,'ls',900,wt=600)
    for i in(0,1):
        for q in range(5):badge(p,1000+q*120,DISH['y'][i]-14,1.15)
    p.para(90,800,'Read each one out. You both write a year. Spot on scores 3. Within two years scores 1. The answers run up the left edge, so fold it back and no peeking until all twelve are done.','DMSerifDisplay',44,1480,INK,1.32)
    y=1040;p.text(170,y,'IT HAPPENED IN','Oswald',36,c1,'ls',400,wt=600);p.text(1210,y,'YOU','Oswald',36,c1,'ms',200,wt=600);p.text(1450,y,'THEM','Oswald',36,c1,'ms',200,wt=600)
    p.lines([(150,y+22,1570,y+22)],INK,3)
    for r,(t,a) in enumerate(QA[n]):
        yy=y+100+r*86;p.text(170,yy,str(r+1),'Oswald',44,c2,'ls',wt=600);p.text(250,yy,t,'DMSerifDisplay',42,INK,'ls',830)
        p.text(1110,yy,'19','DMSerifDisplay',42,(120,120,126),'ls');p.lines([(1160,yy+8,1290,yy+8)],INK,3)
        p.text(1350,yy,'19','DMSerifDisplay',42,(120,120,126),'ls');p.lines([(1400,yy+8,1530,yy+8)],INK,3)
    yy=y+100+12*86+30;p.lines([(150,yy-70,1570,yy-70)],INK,3);p.text(1080,yy+20,'SCORE','Oswald',40,INK,'rs',wt=600);p.box(1140,yy-40,1290,yy+40,INK,4,6);p.box(1380,yy-40,1530,yy+40,INK,4,6)
    p.text(90,2330,'Highest score picks the film. Lowest score blows out the candles and cuts the cake.','DMSerifDisplay',38,c1,'ls',1480)
    p.lines([(128,1000,128,2260)],(150,150,150),2);A=[f'{i+1}. {a}' for i,(t,a) in enumerate(QA[n])]
    p.text(62,2250,'ANSWERS  '+'  '.join(A[:6]),'CourierPrime-Bold',38,INK,'ls',1240,rot=90);p.text(108,2250,'         '+'  '.join(A[6:]),'CourierPrime-Bold',38,INK,'ls',1240,rot=90)
IST=['scene','pool','roof','riggs','trees','roger'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.2,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)]
INT=['bring a gift for the house','the pool is open, apparently','no one is jumping off anything','come early, help with the lights','the tree is real this year','bring an appetite. trish is cooking']
def invite(k):
    p=Page(IW,IH,PINE,1140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    rng=np.random.default_rng(k+3)
    for i in range(70):
        x,y=rng.uniform(0,IW),rng.uniform(0,IH);c=(RED,GOLD,CREAM)[i%3];r=rng.uniform(6,12)
        p.draw(lambda d,x=x,y=y,r=r:d.ellipse((x-r,y-r,x+r,y+r),fill=255),c,.85)
    p.block(90,90,990,1830,CREAM,22,1.);p.box(118,118,962,1802,RED,4,16)
    p.text(540,232,'ROGER MURTAUGH IS TURNING','Oswald',50,NAVY,'ms',780,wt=600,sp=3)
    m=lambda d,w,h:d.text((w/2,h*.56),'50',font=ft('AlfaSlabOne',int(h*1.04)),fill=255,anchor='mm')
    p.cut(S(IST[k]),ICR[k],860,640,540,620,m,0,1.05,credit=False)
    im=Image.new('L',(860,640),0);m(ImageDraw.Draw(im),860,640);A=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9));e=np.clip(cv2.dilate(A,kk)-cv2.erode(A,kk),0,1);p.paint(blur(e,.8),RED,.95,540-430,620-320)
    p.text(540,1010,'Dinner, cake and a film at the Murtaughs\'.','DMSerifDisplay',44,INK,'ms',780)
    p.text(540,1072,'The week before Christmas.','DMSerifDisplay',44,INK,'ms',780)
    p.hand(540,1180,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,760,'m')
    p.lines([(220,1355,860,1355)],INK,3)
    p.text(540,1428,'COMING AS '+CAST[k]['n'].upper(),'Oswald',38,RED,'ms',760,wt=600)
    for y,s in((1545,'HOST'),(1655,'WHEN')):p.text(200,y,s,'Oswald',32,INK,'ls',140,wt=600);p.lines([(360,y+16,880,y+16)],INK,3)
    p.text(540,1752,'Photo from Lethal Weapon (1987). Still via TMDB.','CourierPrime-Regular',28,(110,110,110),'ms',760)
    return p
TABLE=(26,38,72);ORDER='birthday cake|stew|red eye|crab|turkey|rolls'
META={'host':'the one turning fifty','door':('Door sign: the Murtaugh front door','The Murtaugh front door with a wreath and a 50: knock first, the birthday boy may be in the bath, the cat is called Burbank, Trish is cooking. Lethal Weapon tonight.'),'show':('Riggs\'s psych evaluation','The police psychologist\'s evaluation of Martin Riggs for field duty, in its folder: the tree lot, the jumper, the dog called Sam, and the captain\'s note overruling it'),'place':('Birthday cake place cards with a secret job','Six chocolate birthday cakes with five candles and a photo on the front, and a birthday wish on the back'),'game':('Guess the year','Twelve things from the 70s and 80s, write the year, spot on scores three, answers up the side, then police badges for the food'),'whole':'The Lethal Weapon kit laid out flat: the Murtaugh front door, Riggs\'s psych evaluation, birthday cake place cards, a guess the year card and a 50th birthday invite','inside':['A front door sign for the Murtaugh house','Riggs\'s psych evaluation in its folder','A birthday cake and a secret wish for each guest','A guess the year card for every two guests','A 50th birthday invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
