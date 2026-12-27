"""National Lampoon's Christmas Vacation (1989). Clark Griswold wants the most fun old-fashioned family Christmas ever, with 25,000 lights on the house.
Showpiece: the lights plan and the power bill. Door: the Griswold front door. Place: a big Christmas bulb. Game: the tangled lights, which plug lights which bulb. Invite: a Jelly of the Month Club certificate."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="National Lampoon's Christmas Vacation (1989)";KEY='national-lampoon-s-christmas-vacation-1989';PRE='cv'
STILLS={
 'clark':(40,),
 'ellen':(74,),
 'eddie':(63,),
 'lewis':(53,),
 'squirrel':(27,),
 'house':(16,),
 'night':(30,),
 'couple':(25,),
 'roof':(41,),
 'turkey':(51,),
 'scarf':(18,)
}
CREDIT="National Lampoon's Christmas Vacation (1989), Warner Bros. Still via TMDB.";SHORT='Christmas Vacation (1989). Still via TMDB.'
INK=(30,26,24);RED=(178,32,36);GRN=(30,90,50);GOLD=(222,170,60);NIGHT=(22,30,56);CREAM=(250,244,230)
BULB=[(214,40,40),(40,150,70),(232,180,40),(40,90,200),(230,110,40),(160,60,170)]
S=lambda i:f'cv-{i}'
CAST=[dict(n='Clark Griswold',st='clark',crop=(0.0,0.0,0.72,1),g=1.0,job='You want this to be the most fun old-fashioned family dinner ever. Make a speech saying so. Do not let anything go wrong, especially the lights.'),
 dict(n='Ellen Griswold',st='ellen',crop=(0.48,0.0,0.88,1),g=1.0,job='You are the calm one. Every time someone panics, tell them it will be fine. You are the only one who knows where the switch is.'),
 dict(n='Cousin Eddie',st='eddie',crop=(0.32,0.0,0.72,1),g=1.0,job='You turned up without being asked and you are staying. Ask the host for a small loan. Say the eggnog is the best you have had.'),
 dict(n='Uncle Lewis',st='lewis',crop=(0.2,0.0,0.8,1),g=1.0,job='You like to light things. Ask for a match at least twice. Keep well away from the tree, for everyone\'s sake.'),
 dict(n='The Squirrel',st='squirrel',crop=(0.18,0.0,0.86,1),g=1.0,job='You were hiding in the Christmas tree. Jump out at one person during dinner. Then run off before anyone catches you.'),
 dict(n='The Lights',st='house',crop=(0.12,0.0,0.88,1),g=1.0,job='You are 25,000 little bulbs. Do not join in the first time you are asked. The second time, light up the whole table.')]
stock=lambda k:CREAM
NAME=dict(x=500,y=330,w=620,s=108)
GSTOCK=[CREAM,(244,246,238)]
DISH=dict(x=110,y=(2190,2290),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1130,w=640,s=104,f='felt',rot=-1,col=[30,26,24],a='m'),host=dict(x=330,y=1440,w=560,s=78),day=dict(x=330,y=1550,w=330,s=78),time=dict(x=780,y=1550,w=200,s=78))
def bulbs(p,x0,x1,y,n,amp=40,r=22):
    xs=np.linspace(x0,x1,n);ys=y+amp*np.sin(np.linspace(0,np.pi*(n/3),n))**2
    p.lines([(xs[i],ys[i],xs[i+1],ys[i+1]) for i in range(n-1)],p.on((30,60,30),TONER),4)
    for i,(x,yy) in enumerate(zip(xs,ys)):
        c=BULB[i%6]
        if not p.low:p.draw(lambda d,x=x,yy=yy:d.ellipse((x-r*.7,yy+6,x+r*.7,yy+6+r*2.2),fill=255),c,1.)
        p.draw(lambda d,x=x,yy=yy:[d.ellipse((x-r*.7,yy+6,x+r*.7,yy+6+r*2.2),outline=255,width=3),d.rectangle((x-r*.4,yy-6,x+r*.4,yy+8),fill=255)],p.on((60,60,60),TONER))
def door(low):
    p=Page(2480,3508,(150,30,34) if not low else (250,250,250),441,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    W=p.on(CREAM,TONER)
    bulbs(p,140,2340,120,26,60,30)
    p.text(1240,560,'The Griswold','Pacifico',240,W,'ms',2100)
    p.text(1240,760,'FAMILY CHRISTMAS DINNER','AlfaSlabOne',120,p.on(GOLD,TONER),'ms',2100)
    p.photo(S('house'),(.0,.0,1,1),1800,1012,1240,1480,-1.5,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Fun. Old fashioned. Not optional.','Mind the extension leads on the stairs.','Please do not light anything without asking.','If the power goes out, it is not us.')):p.text(1240,2280+i*150,t,'DMSerifDisplay',92,W,'ms',2100)
    p.text(1240,3060,'CHRISTMAS VACATION TONIGHT, WITH DINNER','AlfaSlabOne',90,p.on(GOLD,TONER),'ms',2200)
    bulbs(p,140,2340,3260,26,60,30)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(30,40,70) if not low else (250,250,250),443,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    def plan(q):
        q.lines([(x,0,x,1900) for x in range(0,2000,50)],q.on((170,200,220),(215,215,215)),1);q.lines([(0,y,2000,y) for y in range(0,1900,50)],q.on((170,200,220),(215,215,215)),1)
        q.hand(80,140,'THE LIGHTS. the plan',font='PermanentMarker',size=96,col=INK,seed=1,w=1500)
        H=[(300,1200),(300,760),(700,480),(1100,760),(1100,620),(1700,620),(1700,1200)]
        q.lines([(H[i][0],H[i][1],H[i+1][0],H[i+1][1]) for i in range(len(H)-1)]+[(300,1200,1700,1200),(1100,760,1100,1200)],INK,6)
        q.lines([(560,1200,560,960),(560,960,760,960),(760,960,760,1200)],INK,5)
        for x0,y0,x1,y1 in((300,760,700,480),(700,480,1100,760),(1100,620,1700,620),(300,760,300,1200),(1700,620,1700,1200)):
            for t in np.linspace(0,1,14):q.draw(lambda d,x=x0+(x1-x0)*t,y=y0+(y1-y0)*t:d.ellipse((x-10,y-10,x+10,y+10),fill=255),q.on(RED,TONER))
        N=['250 strands','100 bulbs a strand','= 25,000 imported italian twinkle lights','staple gun. ladder. do not look down.','the switch is in the garage. ask ellen.']
        for i,t in enumerate(N):q.hand(80,1360+i*110,t,size=84,col=BIRO,seed=10+i,w=1800,rot=(-1,.5,-.5,1,-1)[i])
        q.hand(1500,1100,'the tree goes here',size=60,col=PENCIL,seed=30,a='m',w=500,rot=-6)
    p.slip(1150,1110,2000,1900,-2,(250,250,246),plan,23)
    def bill(q):
        if not q.low:q.block(0,0,1300,180,GRN,0)
        q.text(60,120,'CITY POWER AND LIGHT','AlfaSlabOne',64,q.on(CREAM,TONER),'ls',1200)
        q.text(60,260,'ACCOUNT: GRISWOLD, C.','CourierPrime-Bold',44,INK,'ls',1200)
        R=[('Last month','312 units'),('This month','one very bright night'),('Peak use','the whole neighbourhood went dark'),('Station note','switched to auxiliary nuclear power'),('Amount due','please call us')]
        for i,(a,b) in enumerate(R):y=360+i*96;q.text(60,y,a,'CourierPrime-Regular',40,INK,'ls',380);q.text(460,y,b,'CourierPrime-Bold',40,INK,'ls',800);q.lines([(60,y+26,1240,y+26)],(180,180,180),2)
        q.stamp('OVERDUE',980,920,-8,90,RED)
    p.slip(1600,2600,1300,1050,4,(246,242,230),bill,29)
    p.photo(S('roof'),(.0,.0,1,1),620,350,500,2420,-5,1.0,border=14,tapes=((0,-1,90),))
    p.photo(S('night'),(.0,.0,1,1),620,350,520,3000,3,1.0,border=14,tapes=((0,-1,80),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(40,40,CW-40,F-40,GRN,4,8)
    col=BULB[k];cx,cy=230,300
    if not p.low:p.draw(lambda d:d.ellipse((cx-150,cy-170,cx+150,cy+190),fill=255),col,1.)
    p.draw(lambda d:d.ellipse((cx-150,cy-170,cx+150,cy+190),outline=255,width=6),p.on((80,60,40),TONER))
    if not p.low:p.block(cx-70,60,cx+70,140,(170,160,140),8)
    p.box(cx-70,60,cx+70,140,p.on((90,80,60),TONER),4,8)
    p.cut(S(c['st']),c['crop'],220,240,cx,cy+20,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.lines([(500,390,CW-90,390)],INK,3)
    p.text(500,450,'BULB '+str(k+1)+' OF 25,000. '+c['n'].upper(),'AlfaSlabOne',26,RED,'ls',590)
    p.text(500,495,'Tested. Works. Mostly.','DMSerifDisplay',28,INK,'ls',590)
def back(p,k,c):
    p.text(60,120,'Your part in the fun','Pacifico',60,RED,'ls',640);p.text(CW-60,115,c['n'],'AlfaSlabOne',36,GRN,'rs',420)
    p.lines([(60,150,CW-60,150)],INK,4)
    job(p,c,60,225,1060,48,'DMSerifDisplay');p.text(60,505,'Keep your job a surprise, like the bonus.','DMSerifDisplay',32,GRN,'ls',1060)
def tangle(p,seed,c1):
    import random;r=random.Random(seed);n=6;perm=list(range(n));r.shuffle(perm)
    while any(perm[i]==i for i in range(n)):r.shuffle(perm)
    top=[180+i*260 for i in range(n)];y0,y1=880,1700
    for i in range(n):
        j=perm[i];P=[(top[i],y0)]
        for t in(0.2,0.4,0.6,0.8):P.append((r.uniform(160,1500),y0+(y1-y0)*t+r.uniform(-60,60)))
        P.append((top[j],y1))
        q=np.array(P,np.float32);T=np.linspace(0,len(q)-1,300);Q=np.stack([np.interp(T,range(len(q)),q[:,a]) for a in(0,1)],1)
        Q=np.stack([cv2.GaussianBlur(Q[:,a:a+1].copy(),(0,0),12)[:,0] for a in(0,1)],1);Q[0]=P[0];Q[-1]=P[-1]
        p.draw(lambda d,Q=Q:d.line([tuple(v) for v in Q],fill=255,width=9),p.on((30,70,40),TONER))
    for i in range(n):
        x=top[i];p.box(x-40,y0-120,x+40,y0-20,INK,5,6);p.lines([(x-18,y0-160,x-18,y0-120),(x+18,y0-160,x+18,y0-120)],INK,6);p.text(x,y0-40,'ABCDEF'[i],'AlfaSlabOne',50,c1,'ms')
        if not p.low:p.draw(lambda d,x=x:d.ellipse((x-28,y1+10,x+28,y1+90),fill=255),BULB[i],1.)
        p.draw(lambda d,x=x:[d.ellipse((x-28,y1+10,x+28,y1+90),outline=255,width=4),d.rectangle((x-16,y1-4,x+16,y1+14),fill=255)],p.on((60,60,60),TONER))
        p.text(x,y1+150,str(i+1),'AlfaSlabOne',50,INK,'ms')
    return ', '.join('ABCDEF'[i]+' lights '+str(perm[i]+1) for i in range(n))
def card(p,n):
    c1=(RED,GRN)[n]
    bulbs(p,40,GW-40,40,14,30,20)
    p.text(90,300,'The tangle','Pacifico',150,c1,'ls',1480);p.text(90,400,'FOR TWO. RACE THE PERSON NEXT TO YOU','AlfaSlabOne',40,INK,'ls',1480)
    p.para(90,480,'Six plugs, six bulbs, one very bad box of lights. Trace each wire with your finger, no pens, and write which bulb each plug lights. First to get all six right wins. Then check the answers, upside down at the bottom.','DMSerifDisplay',46,1480,INK,1.3)
    a=tangle(p,31+n,c1)
    for i in range(6):x=90+i*250;p.text(x,1990,'ABCDEF'[i]+' lights','DMSerifDisplay',40,INK,'ls');p.lines([(x+150,2000,x+220,2000)],INK,3)
    p.lines([(90,2060,1570,2060)],INK,4)
    p.text(90,2120,'BULBS FOR THE FOOD, OUT OF FIVE','AlfaSlabOne',34,c1,'ls',900)
    for i in(0,1):
        for q in range(5):
            x=960+q*110;y=DISH['y'][i]-30
            if not p.low:p.draw(lambda d,x=x,y=y:d.ellipse((x-18,y,x+18,y+44),fill=255),BULB[q],1.)
            p.draw(lambda d,x=x,y=y:[d.ellipse((x-18,y,x+18,y+44),outline=255,width=3),d.rectangle((x-10,y-10,x+10,y+4),fill=255)],p.on((60,60,60),TONER))
    p.text(GW-90,2350,'Answers: '+a+'.','DMSerifDisplay',30,(120,120,120),'la',rot=180)
IST=['couple','turkey','roof','scarf','night','squirrel'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['dress warm','the turkey is ready, maybe','bring a ladder','cousins welcome, apparently','the lights will be on','watch the tree']
def invite(k):
    p=Page(IW,IH,(30,40,70),500+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(80,80,1000,1840,CREAM,6);p.box(110,110,970,1810,GOLD,10,6);p.box(140,140,940,1780,GOLD,3,4)
    p.text(540,280,'Jelly of the Month Club','Pacifico',74,RED,'ms',780)
    p.text(540,350,'CERTIFICATE OF MEMBERSHIP','AlfaSlabOne',38,GRN,'ms',760)
    p.photo(S(IST[k]),ICR[k],600,338,540,590,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,860,'This certifies that','DMSerifDisplay',44,INK,'ms',760)
    p.lines([(220,1150,860,1150)],INK,3)
    p.text(540,1220,'is invited to dinner and a film, as '+CAST[k]['n'],'DMSerifDisplay',36,INK,'ms',760)
    p.hand(540,1310,INT[k],'WaitingfortheSunrise',48,PENCIL,.5,k,720,'m')
    for y,s in((1440,'HOST'),(1550,'WHEN')):p.text(200,y,s,'AlfaSlabOne',28,INK,'ls',200);p.lines([(320,y+16,880,y+16)],INK,3)
    p.text(540,1680,'A gift that keeps on giving, all year.','DMSerifDisplay',34,GRN,'ms',760)
    p.draw(lambda d:star(d,850,1680,50,8,.3),GOLD);return p
TABLE=(22,30,56);ORDER='turkey|ham|lime|sausage|pecan|hot chocolate'
META={'host':'the man with the 25,000 lights','door':('Door sign: the Griswold family Christmas dinner','The Griswold family Christmas dinner: fun, old fashioned and not optional. Mind the extension leads. Christmas Vacation tonight.'),'show':('The lights plan and the power bill','The lights plan on graph paper: 250 strands, 100 bulbs a strand, 25,000 imported Italian twinkle lights, and the power bill that came after'),'place':('Christmas bulb place cards with a secret job','Six big Christmas bulbs with a photo inside and a secret job on the back'),'game':('The tangle','Six plugs, six bulbs and a tangle of wires: trace which plug lights which bulb, then bulbs for the food'),'whole':'The Christmas Vacation kit laid out flat: the Griswold front door sign, the lights plan and power bill, Christmas bulb place cards, the tangle card and a Jelly of the Month Club invite','inside':['A Griswold family Christmas sign for the door','The lights plan and the power bill','A Christmas bulb and a secret job for each guest','A tangle card for every two guests','A Jelly of the Month Club invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
