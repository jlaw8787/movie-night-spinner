"""The Fifth Element (1997). A New York cab driver in the 23rd century gets a girl through his roof, a rigged prize trip to a holiday planet, and the job of saving the world with four stones and a fifth element.
Showpiece: the Fhloston Paradise prize letter, with the itinerary and a boarding stub. Door: the spaceport departures board for Fhloston. Place: a multipass. Game: rock, paper, scissors with four elements and one fifth. Invite: the flying noodle boat menu."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Fifth Element (1997)";KEY='the-fifth-element-1997';PRE='fe'
STILLS={
 'korben':(28,),
 'leeloo':(42,),
 'ruby':(35,),
 'zorg':(23,),
 'munro':(8,),
 'pass':(2,),
 'ruby2':(34,),
 'match':(30,),
 'pair':(39,),
 'city':(27,),
 'face':(44,)
}
CREDIT="The Fifth Element (1997), Gaumont and Columbia Pictures. Still via TMDB.";SHORT='The Fifth Element (1997). Still via TMDB.'
INK=(24,24,32);ORNG=(232,104,30);DORNG=(170,64,18);SKY=(64,140,196);NAVY=(22,34,70);PURP=(96,60,150);YEL=(246,206,60);CREAM=(250,246,236);GREY=(110,112,120);LBLU=(222,234,244)
S=lambda i:f'fe-{i}'
CAST=[dict(n='Korben Dallas',st='korben',crop=(0.22,0.05,0.56,0.68),g=1.0,cl='CAB DRIVER. EX MAJOR',job='You drive a cab and you have seen it all. Answer every question with as few words as possible. If anyone tries to give you an order, look tired.'),
 dict(n='Leeloo',st='leeloo',crop=(0.4,0.3,0.66,0.92),g=1.05,cl='SUPREME BEING',job='You are new here and learning fast. Repeat one word someone says, slowly, as if tasting it. When the chicken comes, say whether it is good.'),
 dict(n='Ruby Rhod',st='ruby',crop=(0.3,0.0,0.72,0.86),g=1.0,cl='RADIO HOST. LIVE',job='You host the biggest show in the galaxy and you are always on air. Introduce every dish like a guest star. Never let a silence last more than two seconds.'),
 dict(n='Zorg',st='zorg',crop=(0.22,0.0,0.78,0.9),g=1.1,cl='INDUSTRIALIST',job='You run a very large company and you love a speech. Explain why something small at the table is actually very important. Pause before the last word.'),
 dict(n='Father Vito Cornelius',st='leeloo',crop=(0.59,0.08,0.8,0.56),g=1.1,cl='PRIEST. SECRET ORDER',job='You have waited your whole life for tonight. Worry out loud about the time. Check twice that everyone has brought everything they need.'),
 dict(n='General Munro',st='munro',crop=(0.36,0.02,0.64,0.68),g=1.0,cl='GENERAL. FEDERATED ARMY',job='You are a general and you like a plan. Give someone a mission before the main course. Salute whoever finishes their plate first.')]
stock=lambda k:CREAM
NAME=dict(x=470,y=250,w=640,s=108)
GSTOCK=[(246,240,228),(236,242,246)]
DISH=dict(x=110,y=(540,640),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1328,w=560,s=96,f='felt',rot=-1,col=[24,24,32],a='m'),host=dict(x=410,y=1450,w=500,s=70),day=dict(x=410,y=1562,w=300,s=70),time=dict(x=800,y=1562,w=150,s=70))
EL=[('EARTH','a fist on the table'),('WATER','a flat hand, waving'),('AIR','fingers spread, blow on them'),('FIRE','fingers up, wiggling')]
def stone(p,x,y,r,k,col=INK,fill=None):
    """one of the four element stones, flat: a squat stone with its mark cut in"""
    P=[(x-r*.9,y+r*.7),(x-r,y-r*.2),(x-r*.6,y-r*.85),(x+r*.6,y-r*.85),(x+r,y-r*.2),(x+r*.9,y+r*.7)]
    if fill and not p.low:p.draw(lambda d:d.polygon(P,fill=255),fill,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=max(3,int(r/10))),col)
    s=r*.42;w=max(3,int(r/9))
    up=k in(2,3);t=(-1 if up else 1)
    P=[(x-s,y-t*s*.6),(x+s,y-t*s*.6),(x,y+t*s*.8)]
    p.draw(lambda d:d.polygon(P,outline=255,width=w),col)
    if k in(0,2):p.lines([(x-s*.75,y+t*s*.12,x+s*.75,y+t*s*.12)],col,w)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else NAVY,1101,low,tex='Paper006',amt=.45);p.CREDIT=CREDIT
    p.block(120,120,2360,560,ORNG,18,1.)
    p.text(1240,330,'DEPARTURES','Michroma',190,p.on(CREAM,TONER),'ms',2000)
    p.text(1240,470,'NEW YORK SPACEPORT. GATE 5','Orbitron',70,p.on(NAVY,TONER),'ms',2000,wt=800)
    p.bleed(S('city'),(.28,.0,1,1),120,640,2240,1260)
    p.box(120,640,2360,1900,p.on(ORNG,TONER),8)
    R=[('FHLOSTON PARADISE','DINNER, THEN A FILM','BOARDING'),('NOODLE BOAT','WINDOW SERVICE','ON ITS WAY'),('THE GREAT EVIL','EVERY 5000 YEARS','DELAYED')]
    y=2040
    p.text(150,y,'TO','Orbitron',46,p.on(YEL,TONER),'ls',300,wt=800);p.text(1050,y,'FLIGHT','Orbitron',46,p.on(YEL,TONER),'ls',600,wt=800);p.text(2330,y,'STATUS','Orbitron',46,p.on(YEL,TONER),'rs',500,wt=800)
    p.lines([(150,y+30,2330,y+30)],p.on(YEL,TONER),4)
    for i,(a,b,c) in enumerate(R):
        yy=y+150+i*130;col=p.on(CREAM,TONER)
        p.text(150,yy,a,'ShareTechMono',80,col,'ls',860);p.text(1050,yy,b,'ShareTechMono',80,col,'ls',800);p.text(2330,yy,c,'ShareTechMono',80,p.on(ORNG,TONER) if i==0 else col,'rs',500)
    p.lines([(150,2600,2330,2600)],p.on(YEL,TONER),4)
    for i,t in enumerate(('Have your multipass ready at the door.','No weapons at the table. Negotiations are by talking.')):p.text(1240,2740+i*120,t,'Righteous',84,p.on(CREAM,TONER),'ms',2100)
    for k in range(4):stone(p,640+k*400,3090,70,k,p.on(YEL,TONER))
    p.text(1240,3330,'THE FIFTH ELEMENT TONIGHT, WITH DINNER','Orbitron',76,p.on(ORNG,TONER),'ms',2100,wt=800)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else SKY,1103,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    def letter(q):
        W=q.W
        q.block(0,0,W,250,NAVY,0,1.)
        q.text(90,150,'Fhloston Paradise','Pacifico',120,q.on(ORNG,TONER),'ls',1100);q.text(W-90,120,'THE FLYING HOTEL','Orbitron',40,q.on(CREAM,TONER),'rs',700,wt=800);q.text(W-90,185,'GUEST RELATIONS','Orbitron',40,q.on(YEL,TONER),'rs',700,wt=800)
        q.text(90,380,'Mr Korben Dallas','CourierPrime-Bold',58,INK,'ls',1000)
        q.text(90,450,'Apartment 3, way up, New York','CourierPrime-Regular',50,INK,'ls',1100)
        q.text(W-90,380,'REF: WINNER No. 1','CourierPrime-Bold',46,INK,'rs',700)
        q.text(90,580,'Dear Mr Dallas,','CourierPrime-Regular',54,INK,'ls')
        B=['Congratulations. You have won the Gemini Croquette contest, and with it a holiday for two on Fhloston Paradise. We are as surprised as you are, and we checked.',
           'Your cruiser leaves tonight from the spaceport. Please bring one guest, one bag, and your multipass. Weapons, cats and taxi licences stay at home.',
           'Below is your itinerary. Please read it in a calm voice.']
        y=670
        for t in B:y=q.para(90,y,t,'CourierPrime-Regular',52,W-180,INK,1.36)+36
        q.block(90,y+10,W-90,y+90,ORNG,6,1.);q.text(120,y+68,'ITINERARY','Orbitron',46,q.on(CREAM,TONER),'ls',600,wt=800)
        I=[('Arrive','A welcome drink in the lounge. Chicken served on request.'),('Seven','Live broadcast with Ruby Rhod. Smile, you are on air.'),('Eight','The Diva in concert, the grand opera hall.'),('Late','Dinner and a film. Keep the four stones somewhere safe.')]
        y+=170
        for a,b in I:q.text(110,y,a.upper(),'Orbitron',40,q.on(DORNG,TONER),'ls',260,wt=800);q.text(400,y,b,'CourierPrime-Regular',48,INK,'ls',W-490);y+=96
        q.text(90,y+80,'Yours, with great excitement,','CourierPrime-Regular',50,INK,'ls')
        q.hand(90,y+220,'Fhloston Guest Relations','ReenieBeanie',100,BIRO,-2,4,w=900)
        q.hand(W-90,y+200,'it is rigged. go anyway.','PermanentMarker',64,RED,-4,5,w=800,a='r')
    p.slip(1150,1300,1960,2420,-1.2,CREAM,letter,51)
    def stub(q):
        q.block(0,0,q.W,90,ORNG,0,1.);q.text(q.W/2,64,'BOARDING','Orbitron',48,q.on(CREAM,TONER),'ms',q.W-40,wt=800)
        for i,(a,b) in enumerate((('FROM','New York'),('TO','Fhloston'),('SEAT','Two of two'),('GATE','5'))):q.text(40,170+i*82,a,'Orbitron',30,GREY,'ls',160,wt=800);q.text(220,170+i*82,b,'ShareTechMono',50,INK,'ls',q.W-250)
    p.slip(2140,2470,520,480,6,(244,240,228),stub,53)
    p.photo(S('ruby2'),(.0,.0,1,1),860,484,700,2960,-4,1.0,border=20,tapes=((0,-1,90),))
    p.photo(S('pair'),(.0,.0,1,1),860,484,1660,3030,3,1.0,border=20,tapes=((0,-1,86),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.block(36,36,CW-36,F-36,(236,236,240),30,1.);p.box(36,36,CW-36,F-36,INK,5,30)
    p.block(36,36,CW-36,128,PURP,30,1.);p.block(36,96,CW-36,128,PURP,0,1.)
    if p.low:p.lines([(36,128,CW-36,128)],INK,4)
    p.text(80,108,'MULTI PASS','Michroma',52,p.on(CREAM,TONER),'ls',520);p.text(CW-80,104,'FEDERATED TERRITORIES','Orbitron',28,p.on(YEL,TONER),'rs',480,wt=800)
    p.cut(S(c['st']),c['crop'],230,270,195,330,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,195,310,465,INK,4)
    p.block(450,270,CW-80,300,YEL,0,1.)
    p.lines([(450,330,CW-80,330)],INK,3)
    p.text(450,380,c['cl'],'Orbitron',30,p.on(PURP,TONER),'ls',640,wt=800)
    p.text(450,428,'HOLDER: '+c['n'].upper(),'ShareTechMono',38,INK,'ls',640)
    p.block(450,452,CW-80,486,(220,220,228),4,1.)
    p.text(CW-90,478,'No. 5'+str(k+1)+'0'+str(9-k)+'-'+str(k+2),'ShareTechMono',28,INK,'rs',300)
def back(p,k,c):
    p.block(0,0,CW,26,ORNG,0)
    p.text(60,135,'Your secret mission','Righteous',64,INK,'ls',700);p.text(CW-60,128,c['n'],'Orbitron',30,p.on(DORNG,TONER),'rs',380,wt=800)
    p.lines([(60,162,CW-60,162)],INK,4)
    job(p,c,60,236,1060,48,'CourierPrime-Regular');p.text(60,508,'Tell nobody. Not even the priest.','Righteous',34,p.on(DORNG,TONER),'ls',1060)
def card(p,n):
    c1=(ORNG,SKY)[n];c2=(NAVY,PURP)[n]
    p.text(90,190,'FOUR','Michroma',130,c1,'ls',700);p.text(GW-90,190,'ELEMENTS','Michroma',130,c2,'rs',900)
    p.text(GW/2,280,'ROCK, PAPER, SCISSORS FOR TWO. PLUS ONE THAT BEATS THEM ALL','Orbitron',32,INK,'ms',1480,wt=800)
    p.block(70,340,GW-70,700,(255,255,255),14,.55);p.box(70,340,GW-70,700,INK,4,14)
    p.text(110,430,'STONES FOR THE FOOD. COLOUR THEM IN','Orbitron',34,c2,'ls',1000,wt=800)
    for i in(0,1):
        for q in range(5):stone(p,1010+q*120,DISH['y'][i]-14,40,(q+i)%4,INK)
    p.para(90,790,'Count three, then both throw an element with one hand. Each element beats one, loses to one and draws with the one opposite. Once per game you may throw the fifth element: both hands on your heart. It beats everything. If you both throw it on the same turn, you both lose that round. First to five wins picks the film.','Righteous',42,1480,INK,1.32)
    cx,cy,R=GW/2,1505,290
    pos=[(cx,cy-R),(cx+R,cy),(cx,cy+R),(cx-R,cy)]
    order=[1,3,2,0]
    for j in range(4):
        a=pos[j];b=pos[(j+1)%4];dx,dy=b[0]-a[0],b[1]-a[1];L=np.hypot(dx,dy);ux,uy=dx/L,dy/L
        s=(a[0]+ux*120,a[1]+uy*120);e=(b[0]-ux*130,b[1]-uy*130);p.lines([(s[0],s[1],e[0],e[1])],c2,6)
        px,py=-uy,ux;p.draw(lambda d,e=e,ux=ux,uy=uy,px=px,py=py:d.polygon([(e[0]+ux*30,e[1]+uy*30),(e[0]-ux*10+px*22,e[1]-uy*10+py*22),(e[0]-ux*10-px*22,e[1]-uy*10-py*22)],fill=255),c2)
    for j,k in enumerate(order):
        x,y=pos[j];p.cut_dot(x,y,96,(255,255,255),INK,5);stone(p,x,y+2,62,k,p.on(c1,TONER))
        nm,hd=EL[k];ox={0:125,1:125,2:125,3:-125}[j];oy=-6;al={0:'ls',1:'ls',2:'ls',3:'rs'}[j]
        ww=540 if j in(0,2) else 340;p.text(x+ox,y+oy,nm,'Orbitron',44,INK,al,ww,wt=800);p.text(x+ox,y+oy+54,hd,'Righteous',34,GREY,al,ww)
    p.text(cx,cy-10,'each beats','Righteous',36,GREY,'ms',240);p.text(cx,cy+40,'the next','Righteous',36,GREY,'ms',240)
    p.text(90,2020,'Water puts out fire. Fire burns up the air. Air wears down the earth. Earth dams the water.','Righteous',38,INK,'ls',1480)
    p.text(90,2160,'ROUNDS WON','Orbitron',36,c2,'ls',400,wt=800)
    for j,s in enumerate(('YOU','THEM')):
        xx=520+j*560;p.text(xx,2160,s,'Orbitron',32,INK,'ls',160,wt=800)
        for q in range(5):p.cut_dot(xx+150+q*70,2148,24,(255,255,255),INK,4)
    p.text(GW/2,2300,'The fifth element is love. It still only works once.','Righteous',38,c1,'ms',1480)
IST=['pass','match','korben','pair','ruby','city'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.28,.0,1,1)];IG=[1.0]*6
MN=[('1','Noodles, hot','8'),('2','Noodles, hotter','9'),('3','Dumplings, six','7'),('4','Chicken, good','10')]
def invite(k):
    p=Page(IW,IH,NAVY,1140+k,tex='Paper006',amt=.45);p.CREDIT=SHORT
    def m(q):
        q.block(0,0,900,170,ORNG,0,1.);q.text(450,100,'FLYING NOODLE BOAT','Michroma',54,q.on(CREAM,TONER),'ms',840);q.text(450,148,'TO YOUR WINDOW, ANY FLOOR','Orbitron',28,q.on(NAVY,TONER),'ms',840,wt=800)
        q.photo(S(IST[k]),ICR[k],720,405,450,420,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
        y=700
        for a,b,c in MN:q.text(70,y,a,'Orbitron',36,q.on(DORNG,TONER),'ls',60,wt=800);q.text(130,y,b,'ShareTechMono',46,INK,'ls',560);q.text(830,y,c,'ShareTechMono',46,INK,'rs',120);y+=70
        q.lines([(60,y-20,840,y-20)],INK,3)
        q.text(450,y+40,'TONIGHT: DINNER AND A FILM, FOR','Orbitron',30,INK,'ms',820,wt=800);q.lines([(150,1152,750,1152)],INK,3)
        for yy,s in((1262,'HOST'),(1374,'WHEN')):q.text(60,yy,s,'Orbitron',30,GREY,'ls',200,wt=800);q.lines([(200,yy+12,840,yy+12)],INK,3)
        q.text(450,1452,'COMING AS '+CAST[k]['n'].upper(),'Orbitron',30,q.on(PURP,TONER),'ms',820,wt=800)
        q.text(450,1510,'Open your window. We will find you.','Righteous',36,GREY,'ms',820)
    p.slip(540,970,900,1560,-1,CREAM,m,1150+k)
    for j in range(4):stone(p,300+j*160,1850,40,j,(250,190,90))
    return p
TABLE=(22,30,60);ORDER='noodle boat noodles|martini|dumpling|blue jelly|drumstick|crab|shrimp'
META={'host':'the one with the multipass','door':('Door sign: the spaceport departures board','The New York spaceport departures board: Fhloston Paradise boarding now, have your multipass ready, no weapons at the table. The Fifth Element tonight.'),'show':('The Fhloston Paradise prize letter','The letter telling Korben Dallas he has won a holiday for two on Fhloston Paradise, with the itinerary, a boarding stub and a note that it is rigged'),'place':('Multipass place cards with a secret mission','Six multipasses with a photo and a secret mission on the back'),'game':('Four elements','Rock, paper, scissors with earth, water, air and fire, plus a fifth that beats them all once, then stones for the food'),'whole':'The Fifth Element kit laid out flat: the spaceport departures board, the Fhloston Paradise prize letter, multipass place cards, a four elements card and a flying noodle boat menu invite','inside':['A spaceport departures board for the door','The Fhloston Paradise prize letter','A multipass and a secret mission for each guest','A four elements card for every two guests','A flying noodle boat menu for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
