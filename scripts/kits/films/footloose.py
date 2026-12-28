"""Footloose (1984). A city kid moves to the small town of Bomont, where the council has banned dancing and rock music, and sets out to get the seniors a dance.
Showpiece: the Bomont town council's ordinance on dancing, with the seniors' request stamped denied and their notes in the margin. Door: a road sign, now leaving Bomont. Place: a tractor with the photo in the cab window. Game: six steps, link a film star to Kevin Bacon. Invite: a senior dance ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Footloose (1984)";KEY='footloose-1984';PRE='fl'
STILLS={
 'ren':(13,),
 'ariel':(1,),
 'rusty':(15,),
 'warehouse':(3,),
 'prom':(9,),
 'promfloor':(11,),
 'hall':(10,),
 'renprom':(8,),
 'car':(14,),
 'jeans':(17,)
}
CREDIT="Footloose (1984), Paramount Pictures. Still via TMDB.";SHORT='Footloose (1984). Still via TMDB.'
INK=(30,28,32);DENIM=(44,70,118);DDEN=(28,44,80);RUST=(178,60,40);WHEAT=(224,178,76);CREAM=(247,240,224);LEGAL=(250,246,226);SIGN=(34,104,70);TRED=(196,52,40)
S=lambda i:f'fl-{i}'
CAST=[dict(n='Ren McCormack',st='ren',crop=(0.44,0.0,0.84,0.7),g=1.02,role='FROM CHICAGO',job='You just moved here from Chicago and nobody lets you forget it. Ask what people do for fun around here. Tap your foot whenever someone says no.'),
 dict(n='Ariel Moore',st='ariel',crop=(0.54,0.06,0.82,0.6),g=1.0,role='THE MINISTER\'S DAUGHTER',job='Your dad is the minister and you hate being told what to do. Agree with every rule out loud, then quietly break a small one, like eating dessert first.'),
 dict(n='Rusty',st='rusty',crop=(0.2,0.12,0.43,0.7),g=1.0,role='BEST FRIEND',job='You are Ariel\'s best friend and you say what everyone else is thinking. Tell one guest they should ask somebody to dance. Laugh first at every joke.'),
 dict(n='The Warehouse',st='warehouse',crop=(0.1,0.0,0.75,1),g=1.05,role='THE ANGRY DANCE',job='You are the warehouse where Ren dances off his temper. Once tonight, when something annoys you, stand and do one big angry move. Then pass the salt.'),
 dict(n='The Senior Dance',st='prom',crop=(0.3,0.0,0.75,0.75),g=1.05,role='OVER THE COUNTY LINE',job='You are the senior dance, held just over the county line. Keep everyone cheerful. When the plates are cleared, ask the table who is ready to dance.'),
 dict(n='The School Hallway',st='hall',crop=(0.2,0.12,0.66,0.92),g=1.05,role='NO MUSIC IN THE HALLS',job='You are the school hallway, where the music has to stay in the headphones. Hum quietly all night. Stop the moment anyone looks at you.')]
stock=lambda k:CREAM
NAME=dict(x=480,y=236,w=470,s=112)
GSTOCK=[CREAM,(240,236,224)]
DISH=dict(x=130,y=(230,320),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1190,w=640,s=104,f='felt',rot=-1,col=[28,44,80],a='m'),host=dict(x=330,y=1430,w=560,s=72),day=dict(x=330,y=1540,w=300,s=72),time=dict(x=790,y=1540,w=150,s=72))
def shoe(p,x,y,s=1.,col=INK,fill=None):
    """a dance shoe side on, toe to the right. x,y is the back of the heel at the floor. s=1 is about 100 wide"""
    P=[(0,-8),(2,-36),(12,-50),(34,-52),(52,-40),(80,-30),(98,-20),(100,-8),(94,0),(24,0),(22,-8)]
    Q=[(x+a*s,y+b*s) for a,b in P]
    if fill and not p.low:p.draw(lambda d:d.polygon(Q,fill=255),fill,1.)
    p.draw(lambda d:d.line(Q+Q[:1],fill=255,width=max(3,int(4*s)),joint='curve'),col)
    p.draw(lambda d:d.rectangle((x,y-8*s,x+22*s,y),fill=255),col)
    p.draw(lambda d:d.line([(x+40*s,y-46*s),(x+58*s,y-30*s)],fill=255,width=max(2,int(3*s))),col)
def roadsign(p,x0,y0,x1,y1):
    if not p.low:p.block(x0,y0,x1,y1,SIGN,40,1.)
    p.box(x0+30,y0+30,x1-30,y1-30,p.on(WHITE,TONER),14,26)
    if p.low:p.box(x0,y0,x1,y1,TONER,8,40)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,214,190),3101,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    for x in(560,1920):
        if not p.low:p.block(x-40,1100,x+40,1500,(120,124,130),4,1.)
        else:p.box(x-40,1100,x+40,1500,TONER,6,4)
    roadsign(p,170,150,2310,1150)
    p.text(1240,420,'NOW LEAVING','Oswald',150,p.on(WHITE,TONER),'ms',1800,wt=600,sp=18)
    p.text(1240,760,'BOMONT','Oswald',330,p.on(WHITE,TONER),'ms',1800,wt=700,sp=24)
    p.lines([(420,850,2060,850)],p.on(WHITE,TONER),8)
    p.text(1240,1010,'COUNTY LINE. DANCING ALLOWED','Oswald',110,p.on(WHEAT,TONER),'ms',1800,wt=600,sp=6)
    p.photo(S('promfloor'),(.0,.04,1,1),1880,1010,1240,2080,-1.2,1.05,border=26,tapes=((-.92,-1,-30),(.92,-1,30)))
    for i,t in enumerate(('Dinner inside. The dancing starts after.','Wear shoes you can move in.','No council members past this point.')):p.text(1240,2790+i*150,t,'PatrickHand',112,INK,'ms',2100)
    for k in range(7):shoe(p,560+k*200,3290,1.2,INK,RUST if k%2==0 else DENIM)
    p.text(1240,3420,'FOOTLOOSE TONIGHT, WITH DINNER','Oswald',80,p.on(RUST,TONER),'ms',2200,wt=600,sp=12)
    return p.out('door-black' if low else 'door')
def seal(q,cx,cy,r,col):
    q.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=10),col)
    q.draw(lambda d:d.ellipse((cx-r+34,cy-r+34,cx+r-34,cy+r-34),outline=255,width=4),col)
    t='TOWN OF BOMONT * TOWN COUNCIL * '
    for i,c in enumerate(t):
        a=np.pi*2*i/len(t)-np.pi/2;x=cx+(r-17)*np.cos(a);y=cy+(r-17)*np.sin(a)
        q.text(int(x),int(y)+8,c,'Oswald',30,col,'ms',wt=600,rot=-np.degrees(a)-90)
    for k in range(-3,4):
        tx,ty=cx+k*22,cy-30-abs(k)*4;q.lines([(cx+k*5,cy+80,tx,ty)],col,5)
        for j in range(3):
            gy=ty-14-j*24;q.draw(lambda d,tx=tx,gy=gy:[d.ellipse((tx-17,gy-9,tx-3,gy+9),fill=255),d.ellipse((tx+3,gy-9,tx+17,gy+9),fill=255)],col)
        q.draw(lambda d,tx=tx,ty=ty:d.ellipse((tx-6,ty-96,tx+6,ty-74),fill=255),col)
    q.lines([(cx-34,cy+30,cx+34,cy+30)],col,10)
RULES=[('1.','No person shall dance in public within the town limits of Bomont.','what counts as dancing??'),
 ('2.','No rock music shall be played in public within the town limits.','does humming count'),
 ('3.','This applies to school functions, socials and the senior dance.','we have never had one'),
 ('4.','Any request to change this ordinance shall be put to the council.','we did. see below')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (40,60,98),3103,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    def sheet(q):
        seal(q,330,330,200,q.on(DDEN,TONER))
        q.text(600,260,'TOWN OF BOMONT','SpecialElite',100,INK,'ls',1400)
        q.text(600,350,'OFFICE OF THE TOWN COUNCIL','SpecialElite',52,INK,'ls',1400)
        q.text(600,440,'ORDINANCE ON PUBLIC DANCING','SpecialElite',62,q.on(RUST,TONER),'ls',1400)
        q.lines([(100,580,2000,580),(100,594,2000,594)],INK,4)
        q.text(100,700,'Be it known to every resident of Bomont:','SpecialElite',58,INK,'ls',1900)
        y=860
        for a,b,c in RULES:
            q.text(100,y,a,'SpecialElite',58,INK,'la')
            yy=q.para(200,y,b,'SpecialElite',58,1200,INK,1.3,'l')
            q.hand(1440,y+70,c,size=80,col=TRED,rot=-4,seed=len(c),w=620)
            y=max(yy,y+150)+70
        q.lines([(100,y-10,2000,y-10)],(150,140,120),3)
        y+=90
        q.text(100,y,'REQUEST FROM THE SENIOR CLASS:','SpecialElite',58,INK,'ls',1900)
        q.para(100,y+90,'That a senior dance be allowed this year, with chaperones.','SpecialElite',58,1800,INK,1.3)
        q.text(100,y+300,'Put to the council. Vote taken.','SpecialElite',58,INK,'ls',1900)
        q.stamp('DENIED',1600,y+320,-8,150,TRED,'Oswald',700,.85)
        y+=470
        q.lines([(100,y,800,y)],INK,3);q.text(100,y+60,'FOR THE TOWN COUNCIL','SpecialElite',40,INK,'ls')
        q.strike([(140,y-30),(220,y-70),(280,y-20),(360,y-80),(430,y-30),(520,y-60),(640,y-40)],INK,6)
        q.hand(1000,y+70,'then we hold it over the county line.',size=86,col=TRED,rot=-3,seed=7,w=980)
        q.hand(1070,y+180,'the grain mill. bring your shoes.',size=86,col=TRED,rot=-3,seed=8,w=900)
    p.slip(1240,1500,2100,2700,-1.2,LEGAL,sheet,3111)
    if not p.low:p.draw(lambda d:d.rounded_rectangle((1000,120,1480,190),20,fill=255),(170,170,176),1.)
    p.draw(lambda d:d.rounded_rectangle((1000,120,1480,190),20,outline=255,width=5),INK)
    p.photo(S('hall'),(.0,.0,1,1),900,506,690,3120,-3,1.05,border=16,tapes=((0,-1,90),))
    p.photo(S('warehouse'),(.0,.0,1,1),900,506,1790,3140,3,1.05,border=16,tapes=((0,-1,86),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    tr=(RUST,DENIM,RUST,DENIM,RUST,DENIM)[k];gl=p.on(WHITE,TONER)
    p.lines([(30,512,CW-30,512)],INK,5)
    # cab
    if not p.low:p.block(80,30,450,330,tr,14,1.)
    p.box(80,30,450,330,INK,6,14)
    p.lines([(60,30,470,30)],INK,14)
    # hood
    if not p.low:p.block(440,300,1010,420,tr,10,1.)
    p.box(440,300,1010,420,INK,6,10)
    for x in range(800,990,34):p.lines([(x,320,x,400)],p.on((250,240,220),TONER),5)
    p.lines([(960,300,960,190)],INK,14);p.lines([(948,190,972,190)],INK,10)
    p.text(620,385,c['n'].upper(),'Oswald',34,p.on(WHITE,TONER),'ms',320,wt=600,sp=2)
    # wheels
    for cx,cy,r in((265,400,112),(900,455,57)):
        if not p.low:p.draw(lambda d,cx=cx,cy=cy,r=r:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),(40,38,40),1.)
        p.draw(lambda d,cx=cx,cy=cy,r=r:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=6),INK)
        p.draw(lambda d,cx=cx,cy=cy,r=r:[d.line((cx+(r-4)*np.cos(a),cy+(r-4)*np.sin(a),cx+(r+8)*np.cos(a),cy+(r+8)*np.sin(a)),fill=255,width=10) for a in np.linspace(0,2*np.pi,18 if r>80 else 10,endpoint=False)],INK)
        rr=r*.45
        if not p.low:p.draw(lambda d,cx=cx,cy=cy,rr=rr:d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=255),WHEAT,1.)
        p.draw(lambda d,cx=cx,cy=cy,rr=rr:d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=255,width=5),INK)
    # window with the photo
    if not p.low:p.block(108,56,422,286,(250,248,240),6,1.)
    p.photo(S(c['st']),c['crop'],270,200,265,171,0,c['g'],border=6,credit=False)
    p.box(126,66,404,276,INK,5,4)
    p.lines([(480,256,CW-60,256)],INK,3)
    p.text(480,60,c['role'],'Oswald',34,p.on(RUST,TONER),'ls',640,wt=600,sp=4)
def back(p,k,c):
    p.text(60,140,'Your secret job','Rye',74,p.on(RUST,TONER),'ls',620);p.text(CW-60,126,c['n'].upper(),'Oswald',32,INK,'rs',420,wt=600,sp=3)
    p.lines([(60,170,CW-60,170)],INK,4)
    job(p,c,60,245,1060,50,'PatrickHand',rows=3)
    p.text(60,505,'Keep it quiet. The council is listening.','Oswald',32,p.on(DENIM,TONER),'ls',1060,wt=500,sp=2)
STARS=[['Julia Roberts','Meryl Streep','Will Smith','Dolly Parton','Jack Black','Emma Stone'],
 ['Sandra Bullock','Keanu Reeves','Whoopi Goldberg','Ryan Reynolds','Nicole Kidman','Leonardo DiCaprio']]
def card(p,n):
    c1=(RUST,DENIM)[n];c2=(DENIM,RUST)[n]
    p.box(90,80,1570,380,INK,4,10)
    p.text(130,150,'DANCING SHOES FOR THE FOOD, OUT OF FIVE','Oswald',34,c1,'ls',900,wt=600,sp=3)
    for i in(0,1):
        for q in range(5):shoe(p,860+q*140,DISH['y'][i]+12,.95,INK,c2 if q%2==0 else None)
    p.text(80,720,'SIX','Bungee',300,c1,'ls',700)
    p.text(720,590,'steps','Rye',150,INK,'ls',700);p.text(724,700,'to Kevin Bacon','Rye',74,c2,'ls',760)
    p.draw(lambda d:d.ellipse((1400,460,1560,620),outline=255,width=8),c2);p.text(1480,540,'AB'[n],'Bungee',90,c2,'mm')
    y=800;p.lines([(110,y,110+5*150,y)],INK,5)
    for j in range(6):
        x=110+j*150
        if not p.low:p.draw(lambda d,x=x:d.ellipse((x-30,y-30,x+30,y+30),fill=255),(c1,c2)[j%2],1.)
        p.draw(lambda d,x=x:d.ellipse((x-30,y-30,x+30,y+30),outline=255,width=5),INK)
        p.text(x,y,str(j+1),'Oswald',34,p.on(WHITE,TONER),'mm',wt=600)
    p.para(90,900,'For two. Kevin Bacon plays Ren in this film, and a famous party game says any film star can be linked to him in six steps or fewer. Pick a star from your list. Link them to Kevin Bacon through films: star, film, co-star, film, until you reach him. Write the chain. Your partner can challenge any link and the table votes.','PatrickHand',50,1480,INK,1.22)
    p.text(90,1280,'Like this: Tom Hanks was in Apollo 13 with Kevin Bacon. One film.','PatrickHand',48,c2,'ls',1480)
    p.text(90,1390,'YOUR STARS','Oswald',40,c1,'ls',600,wt=600,sp=5);p.text(1570,1390,'FILMS','Oswald',36,c1,'rs',wt=600,sp=4)
    p.lines([(90,1412,1570,1412)],INK,3)
    for r,t in enumerate(STARS[n]):
        yy=1490+r*125
        p.text(90,yy,t,'Oswald',46,INK,'ls',420,wt=600)
        p.lines([(x,yy+6,x+18,yy+6) for x in range(530,1380,30)],(120,116,110),3)
        p.box(1440,yy-50,1570,yy+16,INK,4,8)
    y=2270
    p.lines([(90,y-110,1570,y-110)],INK,3)
    p.para(90,y-50,'One film scores six. Six films score one. No chain, no points. Most points picks the film.','PatrickHand',46,1100,INK,1.2)
    p.text(1380,y,'TOTAL','Oswald',36,INK,'rs',wt=600);p.box(1410,y-60,1570,y+20,INK,5,8)
IST=['prom','promfloor','renprom','ariel','warehouse','hall'];ICR=[(.0,.0,1,1),(.0,.04,1,1),(.0,.0,1,1),(.08,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.05,1.0,1.0,1.05,1.05]
def invite(k):
    p=Page(IW,IH,DENIM,3140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    def tk(d):
        d.rectangle((110,110,970,1810),fill=255)
        for y in(110,1810):
            for x in(110,970):d.ellipse((x-50,y-50,x+50,y+50),fill=0)
        for y in(1630,):
            d.ellipse((60,y-40,140,y+40),fill=0);d.ellipse((940,y-40,1020,y+40),fill=0)
    im=Image.new('L',(IW,IH),0);tk(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;p.paint(blur(m,.8),CREAM,1.,wear=False)
    p.box(160,160,920,1590,RUST,4,8)
    p.lines([(x,1630,x+18,1630) for x in range(150,930,32)],INK,3)
    p.text(540,280,'SENIOR DANCE','Rye',92,RUST,'ms',720)
    p.text(540,350,'AT THE GRAIN MILL, OVER THE COUNTY LINE','Oswald',30,INK,'ms',700,wt=600,sp=3)
    p.photo(S(IST[k]),ICR[k],600,338,540,600,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,850,'Dinner first, then a film. Then maybe a dance.','PatrickHand',48,INK,'ms',720)
    p.text(540,960,'ADMIT ONE','Oswald',44,DENIM,'ms',wt=600,sp=14)
    p.lines([(230,1210,850,1210)],INK,3)
    p.text(540,1290,'DANCING AS '+CAST[k]['n'].upper(),'Oswald',34,RUST,'ms',700,wt=600,sp=2)
    for y,s in((1430,'HOST'),(1540,'WHEN')):p.text(200,y,s,'Oswald',30,INK,'ls',140,wt=600,sp=2);p.lines([(320,y+16,880,y+16)],INK,3)
    p.text(540,1700,'KEEP THIS HALF','Oswald',36,INK,'ms',wt=600,sp=10)
    for j in range(4):shoe(p,180+j*0+(0 if j<2 else 560)+(0 if j%2==0 else 110),1770,.8,INK,RUST if j%2==0 else DENIM)
    return p
TABLE=(44,70,118);ORDER='sunday roast|fried chicken|tractor|popcorn|punch|cheeseburger|corn fritter'
META={'host':'the new kid from Chicago','door':('Door sign: now leaving Bomont','A green road sign: now leaving Bomont, county line, dancing allowed, over a photo of the senior dance. Dinner inside, the dancing starts after.'),'show':('The town ordinance on dancing','The Bomont town council\'s ordinance on public dancing, typed and sealed: no dancing, no rock music, the senior class request stamped denied, and the seniors\' notes in the margin'),'place':('Tractor place cards with a secret job','Six tractors with a photo in the cab window and the guest\'s name above the hood, and a secret job on the back'),'game':('Six steps to Kevin Bacon','Link six film stars to Kevin Bacon through the films they share, one film scores six, with dancing shoes for the food'),'whole':'The Footloose kit laid out flat: the now leaving Bomont door sign, the town ordinance on dancing, tractor place cards, a six steps card and a senior dance ticket invite','inside':['A now leaving Bomont road sign for the door','The town ordinance on dancing','A tractor and a secret job for each guest','A six steps card for every two guests','A senior dance ticket invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
