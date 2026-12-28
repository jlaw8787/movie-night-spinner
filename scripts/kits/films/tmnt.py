"""Teenage Mutant Ninja Turtles (1990). Four turtle brothers and the rat who raised them come up out of the New York sewers to take on the Foot Clan, with help from a Channel 3 reporter.
Showpiece: the pizza order docket for the sewer. Door: a sewer access sign on a brick wall. Place: a mask strip. Game: sneak up, grandmother's footsteps with ninja moves. Invite: a pizza box lid."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Teenage Mutant Ninja Turtles (1990)";KEY='teenage-mutant-ninja-turtles-1990';PRE='tm'
STILLS={
 'leo':(81,),
 'raph':(94,),
 'mike':(26,),
 'don':(57,),
 'splinter':(126,),
 'april':(109,),
 'street':(43,),
 'ooze':(102,),
 'lair':(11,),
 'roof':(114,),
 'pair':(52,),
 'grate':(47,),
 'fire':(13,),
 'shop':(76,),
 'five':(58,)
}
CREDIT="Teenage Mutant Ninja Turtles (1990), New Line Cinema. Still via TMDB.";SHORT='TMNT (1990). Still via TMDB.'
INK=(26,28,24);SEWER=(30,48,38);GRN=(58,112,54);LIME=(150,190,60);CARD=(246,241,228);BOX=(204,166,114);BRICK=(150,72,52)
RED=(196,40,38);ORA=(230,118,32);PUR=(112,62,150);BLU=(42,88,176);YEL=(236,190,50);WHITE=(252,250,244)
S=lambda i:f'tm-{i}'
CAST=[dict(n='Leonardo',st='leo',crop=(0.36,0.0,0.82,0.72),g=1.0,col=BLU,tag='LEADS. QUOTES SPLINTER.',job='You are the leader and you take it seriously. Call a short family meeting before dessert. Remind everyone that training starts at dawn.'),
 dict(n='Raphael',st='raph',crop=(0.22,0.04,0.66,0.74),g=1.0,col=RED,tag='HAT, COAT, TEMPER.',job='You are the hothead and you know it. Sulk once during dinner, storm off to the kitchen, then come back as if nothing happened.'),
 dict(n='Michelangelo',st='mike',crop=(0.54,0.1,0.86,0.62),g=1.0,col=ORA,tag='PARTY DUDE. PIZZA FIRST.',job='You are the party one. Say cowabunga at least three times. If any food arrives late, ask for three dollars off.'),
 dict(n='Donatello',st='don',crop=(0.1,0.06,0.5,0.66),g=1.0,col=PUR,tag='BO STAFF. BAD PUNS.',job='You carry a long stick and a short supply of good jokes. Make a pun about every dish, then groan at it yourself.'),
 dict(n='Splinter',st='splinter',crop=(0.28,0.04,0.72,0.7),g=1.25,col=(128,92,60),tag='SENSEI. FATHER. RAT.',job='You are the wise old sensei. Answer every question with a short proverb. Once, make a joke and laugh at it far too long.'),
 dict(n="April O'Neil",st='april',crop=(0.24,0.08,0.54,0.6),g=1.0,col=YEL,tag='CHANNEL 3 NEWS.',job='You report for Channel 3 News. Interview the host about the food, live, with a spoon for a microphone. Ask one hard question.')]
stock=lambda k:CARD
NAME=dict(x=480,y=375,w=560,s=108)
GSTOCK=[CARD,(240,244,232)]
DISH=dict(x=130,y=(1670,1770),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=985,w=640,s=104,f='felt',rot=-1.5,col=[26,28,24],a='m'),host=dict(x=330,y=1546,w=560,s=78),day=dict(x=330,y=1666,w=330,s=78),time=dict(x=790,y=1666,w=190,s=78))
def star4(d,x,y,r,rot=0,fill=255,hole=True,outline=0):
    """a four pointed throwing star, with a hole in the middle"""
    P=[]
    for i in range(8):a=rot+np.pi*i/4;q=r if i%2==0 else r*.3;P.append((x+q*np.sin(a),y-q*np.cos(a)))
    if outline:d.line(P+P[:1],fill=255,width=outline,joint='curve');d.ellipse((x-r*.13,y-r*.13,x+r*.13,y+r*.13),outline=255,width=max(2,outline-1))
    else:
        d.polygon(P,fill=fill)
        if hole:d.ellipse((x-r*.13,y-r*.13,x+r*.13,y+r*.13),fill=0)
def bricks(p,x0,y0,x1,y1,h=96,w=250):
    if p.low:return
    L=[]
    for r,y in enumerate(range(y0,y1,h)):
        L.append((x0,y,x1,y));o=(r%2)*w//2
        L+=[(x,y,x,min(y+h,y1)) for x in range(x0-o,x1,w) if x>x0]
    p.lines(L,(96,52,40),7)
def door(low):
    p=Page(2480,3508,BRICK if not low else (250,250,250),611,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    bricks(p,0,0,2480,3508)
    p.block(150,170,2330,1290,(36,96,62),34);p.box(195,215,2285,1245,p.on(WHITE,TONER),9,22)
    for x,y in((250,270),(2230,270),(250,1190),(2230,1190)):p.draw(lambda d,x=x,y=y:d.ellipse((x-20,y-20,x+20,y+20),fill=255),p.on((200,206,198),TONER))
    p.text(1240,600,'SEWER ACCESS','SairaStencilOne',300,p.on(WHITE,TONER),'ms',1980)
    p.text(1240,790,'DINNER IS SERVED BELOW STREET LEVEL','BarlowCondensed-Bold',104,p.on(YEL,TONER),'ms',1980)
    p.text(1240,940,'Pizza deliveries go down the grate.','BarlowCondensed-Medium',88,p.on(WHITE,TONER),'ms',1980)
    p.text(1240,1130,'KNOCK FOUR TIMES','SairaStencilOne',130,p.on(WHITE,TONER),'ms',1980)
    p.photo(S('street'),(0,.14,1,1),1840,976,1240,1880,-1.4,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.block(150,2560,2330,3330,SEWER,24)
    for i,t in enumerate(('No anchovies. We mean it.','Weapons stay in the umbrella stand.','Late pizza pays three dollars less.')):p.text(1240,2740+i*150,t,'BarlowCondensed-Medium',104,p.on(WHITE,TONER),'ms',2000)
    p.text(1240,3220,'TEENAGE MUTANT NINJA TURTLES TONIGHT, WITH DINNER','SairaStencilOne',78,p.on(LIME,TONER),'ms',2080)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,BOX if not low else (250,250,250),613,low,tex='Paper006',amt=.75);p.CREDIT=CREDIT
    if not low:
        p.draw(lambda d:d.ellipse((1560,180,2360,820),fill=255),(176,128,72),.32,30)
        p.draw(lambda d:d.ellipse((140,2900,700,3330),fill=255),(176,128,72),.25,30)
    def dk(q):
        M='ShareTechMono'
        q.text(670,150,'CORNER GRATE PIZZA','BarlowCondensed-Bold',96,INK,'ms',1200);q.text(670,215,'WE DELIVER. EVEN DOWN.','ShareTechMono',44,INK,'ms',1200)
        q.lines([(40,260,1300,260)],INK,4);q.lines([(40,272,1300,272)],INK,2)
        R=[('ORDER NO.','0004'),('ORDERED','9:12 PM'),('PROMISED','9:42 PM'),('ARRIVED','9:44 PM')]
        for i,(a,b) in enumerate(R):y=360+i*80;q.text(60,y,a,M,44,INK,'ls');q.text(1260,y,b,M,48,INK,'rs')
        q.text(60,720,'DELIVER TO:',M,44,INK,'ls')
        q.hand(80,810,'the storm drain, not the door',size=78,col=BIRO,seed=3,w=1180)
        q.hand(80,900,'knock on the grate. ask for mike',size=70,col=BIRO,seed=4,w=1180)
        q.lines([(40,960,1300,960)],INK,3,)
        q.text(60,1040,'QTY  ITEM',M,44,INK,'ls');q.text(1260,1040,'PRICE',M,44,INK,'rs')
        q.text(60,1130,' 1   LARGE PIZZA',M,48,INK,'ls');q.text(1260,1130,'13.00',M,48,INK,'rs')
        q.hand(200,1225,'NO ANCHOVIES.',font='PermanentMarker',size=70,col=RED,seed=7,w=900)
        q.strike([(200,1250),(560,1246),(720,1252)],RED,7);q.strike([(200,1268),(600,1265),(720,1270)],RED,6)
        q.hand(200,1320,'customer was very clear about this',size=62,col=BIRO,seed=8,w=1000)
        q.lines([(40,1390,1300,1390)],INK,3)
        for i,(a,b) in enumerate((('TOTAL','13.00'),('PAID','10.00'),('SHORT','3.00'))):y=1480+i*90;q.text(60,y,a,M,52,INK,'ls');q.text(1260,y,b,M,56,INK,'rs')
        q.stamp('LATE: 2 MIN',900,1800,-9,92,RED)
        q.hand(60,1980,'driver note: paid at the grate. took',size=64,col=BIRO,seed=11,w=1200)
        q.hand(60,2060,'three off for two minutes. would not argue.',size=64,col=BIRO,seed=12,w=1200)
        q.lines([(40,2140,1300,2140)],(160,160,160),2)
        q.para(670,2220,['Thirty minutes or less.','Tips welcome, above and below the street.'],M,40,1200,INK,1.4,'m')
        q.text(670,2420,'THANK YOU, COME AGAIN',M,46,INK,'ma')
    p.text(1240,300,'ONE LARGE, DOWN THE GRATE','Bangers',150,p.on(RED,TONER),'ms',2200,sp=6)
    p.slip(800,1720,1340,2560,-1,(250,248,238),dk,23,torn=True)
    p.photo(S('five'),(.0,.0,1,1),760,560,1860,960,4,1.05,border=16,tapes=((0,-1,88),))
    p.photo(S('ooze'),(.22,.12,.84,.84),760,600,1850,1880,-3,1.1,border=16,tapes=((0,-1,94),))
    def note(q):
        q.hand(50,120,'four large next time.',size=72,col=INK,seed=40,w=640)
        q.hand(50,215,'and something for',size=72,col=INK,seed=41,w=640)
        q.hand(50,305,'an old rat.',size=72,col=INK,seed=42,w=640)
        q.hand(520,420,'S.',size=90,col=INK,seed=43,w=200)
    p.slip(1860,2560,700,480,5,(238,226,120) if not low else (250,250,250),note,31)
    p.text(1240,3200,'"Wise man say, forgiveness is divine, but never','BarlowCondensed-Medium',76,INK,'ms',2200)
    p.text(1240,3290,'pay full price for late pizza."  Michelangelo','BarlowCondensed-Medium',76,INK,'ms',2200)
    p.text(1240,3420,'THE PIZZA ORDER DOCKET. KEEP FOR YOUR RECORDS.','Bangers',62,p.on(RED,TONER),'ms',2200,sp=3)
    return p.out('show-black' if low else 'show')
def eye(d,cx,cy,w,h,fill=255,outline=0):
    t=np.linspace(0,np.pi,24);U=[(cx-w/2*np.cos(a),cy-h/2*np.sin(a)-.18*h*np.cos(a)) for a in t];L=[(cx+w/2*np.cos(a),cy+h*.32*np.sin(a)-.18*h*np.cos(a)*-1) for a in t];P=U+L
    if outline:d.line(P+P[:1],fill=255,width=outline,joint='curve')
    else:d.polygon(P,fill=fill)
def mask(p,col,x0,x1,y0,y1,eyes,kx,seed=0):
    xs=np.linspace(x0,x1,30);T=[(x,y0+9*np.sin(x/90+seed)) for x in xs];B=[(x,y1+9*np.sin(x/90+seed+1)) for x in xs[::-1]];P=T+B
    t1=[(kx,y0+30),(kx+130,y1+70),(kx+86,y1+104),(kx-20,y1-20)];t2=[(kx-10,y0+40),(kx+50,y1+120),(kx,y1+136),(kx-50,y1-10)]
    for tail in(t1,t2):
        if not p.low:p.draw(lambda d,tail=tail:d.polygon(tail,fill=255),tuple(int(v*.82) for v in col),1.)
        p.draw(lambda d,tail=tail:d.line(tail+tail[:1],fill=255,width=4),p.on(tuple(int(v*.5) for v in col),TONER))
    if not p.low:p.draw(lambda d:[d.polygon(P,fill=255),d.ellipse((kx-46,(y0+y1)/2-46,kx+46,(y0+y1)/2+46),fill=255)],col,1.)
    p.draw(lambda d:[d.line(P+P[:1],fill=255,width=5),d.ellipse((kx-46,(y0+y1)/2-46,kx+46,(y0+y1)/2+46),outline=255,width=5)],p.on(tuple(int(v*.5) for v in col),TONER))
    for ex,ey,ew,eh,fl in eyes:
        if not p.low:p.draw(lambda d,ex=ex,ey=ey,ew=ew,eh=eh,fl=fl:eye(d,ex,ey,ew*fl,eh),WHITE,1.)
        p.draw(lambda d,ex=ex,ey=ey,ew=ew,eh=eh,fl=fl:eye(d,ex,ey,ew*fl,eh,outline=5),p.on(INK,TONER))
def front(p,k,c):
    p.box(36,36,CW-36,F-36,SEWER,4,10)
    p.photo(S(c['st']),c['crop'],330,390,240,F//2,(-2.5,2,-2,2.5,-2,2)[k],c['g'],border=11,credit=False)
    mask(p,c['col'],440,990,78,190,((590,128,140,58,1),(800,128,140,58,-1)),1000,k)
    p.lines([(470,405,CW-80,405)],INK,3)
    p.text(470,462,c['n'].upper()+'. '+c['tag'],'BarlowCondensed-Bold',36,SEWER,'ls',640)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,62,c['col'],0)
    else:p.lines([(0,62,CW,62)],TONER,5)
    p.text(60,165,'Your secret mission','Bangers',72,c['col'] if k!=5 else (170,120,20),'ls',640,sp=2);p.text(CW-60,160,c['n'],'BarlowCondensed-Bold',46,INK,'rs',420)
    p.lines([(60,192,CW-60,192)],INK,4)
    job(p,c,60,262,1060,48,'BarlowCondensed-Medium',rows=3);p.text(60,500,'Keep it secret. Ninjas do.','BarlowCondensed-Medium',36,GRN,'ls',1060)
MOVES=['Tiptoe as if the floor is wet.','Carry a plate flat, like a pizza box.','Move as if your shell weighs a tonne.','Crawl the last three steps. Sewer pipe.','Walk backwards. Nobody said it was fair.','Hop. The other foot is in a puddle.','Hold your breath the whole way. Sewer.','Whisper cowabunga with every step.']
def card(p,n):
    c1=(BLU,RED)[n];c2=(PUR,ORA)[n]
    H=[(40,110),(GW-40,70),(GW-60,330),(60,360)]
    if not p.low:p.draw(lambda d:d.polygon(H,fill=255),c1,1.)
    else:p.draw(lambda d:d.line(H+H[:1],fill=255,width=6),TONER)
    p.text(GW//2,300,'SNEAK UP','Bangers',230,p.on(WHITE,TONER),'ms',1400,sp=8,rot=1.2)
    p.text(90,440,"GRANDMOTHER'S FOOTSTEPS, SEWER RULES. THE WHOLE TABLE PLAYS",'BarlowCondensed-Bold',42,INK,'ls',1480)
    p.para(90,520,'One guest is the Lookout and stands at one end of the room, back turned. Everyone else starts at the far wall. Creep forward while the Lookout is turned away. When they spin round, freeze. Anyone seen moving goes back to the wall. First to tap the Lookout on the shell wins the round and takes their place.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,900,'NINJA MOVES. THE LOOKOUT CALLS ONE BEFORE EACH ROUND','BarlowCondensed-Bold',42,c1,'ls',1480)
    for i,m in enumerate(MOVES):
        x=90+(i%2)*760;y=990+(i//2)*120
        p.box(x,y-44,x+50,y+6,INK,4,6);p.text(x+74,y,m,'BarlowCondensed-Medium',40,INK,'ls',650)
    p.lines([(90,1420,1570,1420)],INK,3)
    if not p.low:p.block(90,1470,1570,1830,(232,236,222) if n==0 else (246,232,220),18)
    p.box(90,1470,1570,1830,c1,5,18)
    p.text(130,1550,'THROWING STARS FOR THE FOOD','Bangers',58,c1,'ls',820,sp=2)
    p.text(1530,1546,'shade up to five','PatrickHand',40,PENCIL,'rs')
    for i in(0,1):
        for q in range(5):
            x=830+q*150;y=DISH['y'][i]-14
            p.draw(lambda d,x=x,y=y,q=q:star4(d,x,y,44,np.pi/8*(q%2),outline=5),INK)
    p.text(90,1910,'SCORE: A STAR FOR EVERY SHELL YOU TAP','BarlowCondensed-Bold',42,c1,'ls',1480)
    X=[90,640,800,960,1120,1280,1440];y=1935
    for i,t in enumerate(('NINJA','1','2','3','4','5','TOTAL')):p.text(X[i]+(12 if i==0 else 70),y+50,t,'BarlowCondensed-Bold',38,INK,'ls' if i==0 else 'ms')
    p.lines([(90,y+70,1580,y+70)],INK,4)
    for r in range(4):
        yy=y+70+(r+1)*72;p.lines([(90,yy,1580,yy)],(150,150,150),3)
    p.lines([(x,y,x,y+70+4*72) for x in X[1:]]+[(1580,y,1580,y+70+4*72)],INK,3)
    p.text(90,2350,'Most stars picks the film. Caught moving most, does the dishes.','BarlowCondensed-Medium',38,INK,'ls',1480)
IST=['lair','roof','pair','grate','fire','shop'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.0,1.0,1.0,1.1,1.0]
INT=['training starts at dawn','wear a hat, ask no questions','the pizza dude has thirty seconds','knock on the grate, not the door','bring a proverb','bring a notebook, it is a story']
def invite(k):
    p=Page(IW,IH,SEWER,630+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(60,70,1020,1280,BOX,10)
    p.lines([(60,330,1020,330)],(160,120,76),3)
    p.box(100,110,980,1240,RED,6,8)
    p.text(540,250,'HOT PIZZA','Bangers',140,RED,'ms',820,sp=6)
    p.text(540,310,'DINNER AND A FILM. DELIVERED DOWN THE GRATE','BarlowCondensed-Bold',34,RED,'ms',820)
    p.photo(S(IST[k]),ICR[k],640,360,540,590,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    def lab(q):
        q.text(40,60,'DELIVER TO','BarlowCondensed-Bold',34,RED,'ls');q.lines([(40,150,720,150)],(170,170,170),2)
    p.slip(540,925,780,190,-1.5,(252,252,248),lab,60+k)
    p.text(540,1090,'PLAYING AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',42,RED,'ms',820)
    p.hand(540,1180,INT[k],'WaitingfortheSunrise',50,INK,.5,k,780,'m')
    def rc(q):
        q.text(420,52,'ORDER DETAILS','ShareTechMono',40,INK,'ma')
        for y,s in((200,'HOST'),(320,'WHEN')):q.text(60,y,s,'BarlowCondensed-Bold',32,INK,'ls');q.lines([(190,y+16,780,y+16)],INK,3)
        q.text(420,410,'Thirty minutes or less. Mostly.','ShareTechMono',34,INK,'ma')
    p.slip(540,1600,840,500,.4,(250,248,240),rc,70+k)
    return p
TABLE=(30,48,38);ORDER='pepperoni pie|hot dogs|pizza cookie|pizza rolls|garlic|mozzarella|apple soda'
META={'host':'the sensei','door':('Door sign: sewer access','A sewer access sign on a brick wall: dinner is served below street level, pizza deliveries go down the grate, knock four times. Teenage Mutant Ninja Turtles tonight.'),'show':('The pizza order docket','The pizza docket for the sewer: one large, no anchovies, $13, paid $10 because it came two minutes late, with a note from an old rat'),'place':('Mask strip place cards with a secret job','Six place cards with a mask strip across the top in each character\'s colour, a photo and a secret mission on the back'),'game':('Sneak up','Grandmother\'s footsteps with ninja moves: creep up on the Lookout, freeze when they turn, then throwing stars for the food'),'whole':'The Teenage Mutant Ninja Turtles kit laid out flat: the sewer access door sign, the pizza order docket, mask strip place cards, the sneak up card and a pizza box lid invite','inside':['A sewer access sign for the door','The pizza order docket for the sewer','A mask strip and a secret mission for each guest','A sneak up card for every two guests','A pizza box lid invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
