"""The Castle (1997). The Kerrigans of 3 Highview Crescent, Coolaroo, love their house by the airport, and fight all the way to the High Court when it is taken for an airport extension.
Showpiece: the trading paper, open at the good bits, with Darryl's verdicts in biro. Door: the wall of the pool room. Place: greyhound racing rugs, one to six. Game: what's it worth, guess the asking price. Invite: the serenity at Bonnie Doon."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Castle (1997)";KEY='the-castle-1997';PRE='ca'
STILLS={
 'darryl':(8,),
 'court':(6,),
 'photo':(0,),
 'dennis':(4,),
 'fish':(3,),
 'lawrie':(7,)
}
CREDIT="The Castle (1997), Village Roadshow. Still via TMDB.";SHORT='The Castle (1997). Still via TMDB.'
INK=(28,28,32);BLUE=(40,92,170);SKY=(150,200,236);YEL=(246,214,70);GOLD=(214,170,60);DGOLD=(150,110,30);RED=(200,46,40);NEWS=(238,232,214);CREAM=(248,244,232);GRN=(70,140,70)
S=lambda i:f'ca-{i}'
CAST=[dict(n='Darryl Kerrigan',st='darryl',f=(.325,.25,.48),g=1.05,job='You are proud of everything at this table. Ask the cook what is in each dish, then tell everyone it is the best you have ever had.'),
 dict(n='Dennis Denuto',st='darryl',f=(.735,.42,.48),g=1.05,job='You are doing your best and it shows. When anyone asks you a question tonight, think hard, then answer with how it feels instead.'),
 dict(n='Lawrie Hammill',st='court',f=(.445,.45,.44),g=1.12,job='You are a gentleman who helps for nothing. Offer to help with something tonight, the dishes or the drinks, and accept no thanks for it.'),
 dict(n='The Family Photo',st='photo',box=(.24,.15,.79,.9),g=1.15,job='You are proof that everyone was here. Before the film, gather the whole table for a photo, and make sure the cook is in the middle.'),
 dict(n='The High Court',st='court',f=(.57,.45,.9),fi=(.46,.5,1.),g=1.1,job='You have the final say. If an argument breaks out tonight, hear both sides, then rule in favour of whoever made dessert.'),
 dict(n='The Courtroom',st='dennis',f=(.7,.34,.68),g=1.15,job='You keep order. Tap your glass with a spoon whenever two people talk at once, and give the floor to the quieter one.')]
stock=lambda k:CREAM
NAME=dict(x=705,y=270,w=390,s=118,a='m',rot=-1)
GSTOCK=[NEWS,(244,240,228)]
DISH=dict(x=110,y=(1900,1990),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1434,w=740,s=112,f='felt',rot=-1,col=[28,28,32],a='m'),host=dict(x=330,y=1556,w=600,s=84),day=dict(x=330,y=1668,w=340,s=84),time=dict(x=720,y=1668,w=210,s=84))
def house(p,x,y,s=1.,col=YEL):
    """a little brick veneer house, for scores"""
    if not p.low:p.draw(lambda d:d.rectangle((x-30*s,y-10*s,x+30*s,y+30*s),fill=255),col,1.)
    p.draw(lambda d:d.rectangle((x-30*s,y-10*s,x+30*s,y+30*s),outline=255,width=3),INK)
    p.draw(lambda d:d.polygon([(x-40*s,y-8*s),(x,y-40*s),(x+40*s,y-8*s)],outline=255,width=3),INK)
def framed(p,x,y,w,h,rot,i,c,g,col=(120,70,34),m=40,seed=1,mat=26):
    """a picture frame on the wall, with the print behind glass"""
    W,H=w+2*(m+mat),h+2*(m+mat);q=Page(W,H,(244,238,222),seed,p.low);q.CREDIT=p.CREDIT
    if not p.low:
        K=(1.2,.8,.66,1.02)
        for s,P in enumerate(([(0,0),(W,0),(W-m,m),(m,m)],[(W,0),(W,H),(W-m,H-m),(W-m,m)],[(W,H),(0,H),(m,H-m),(W-m,H-m)],[(0,H),(0,0),(m,m),(m,H-m)])):poly(q,P,tuple(int(min(255,v*K[s])) for v in col),1.,0)
        q.box(m*.45,m*.45,W-m*.45,H-m*.45,tuple(int(v*.6) for v in col),4)
    else:q.box(3,3,W-4,H-4,TONER,8);q.box(m,m,W-m,H-m,TONER,5)
    q.bleed(i,c,m+mat,m+mat,w,h,g);p.place(np.clip(q.C,0,255),np.ones((H,W),np.float32),x,y,rot,.62,16)
def cup(p,x,y,s=1.,col=(226,178,70)):
    """a trophy for the shelf"""
    z=lambda L:[(x+a*s,y+b*s) for a,b in L]
    for sx in(-1,1):path(p,curve(z([(sx*96,-250),(sx*176,-262),(sx*178,-170),(sx*70,-130)]),8),p.on((176,128,40)),int(20*s))
    for L,c in((z([(-22,-110),(22,-110),(30,-40),(-30,-40)]),(190,142,50)),(z([(-84,-44),(84,-44),(84,0),(-84,0)]),(70,44,26)),(curve(z([(-112,-286),(112,-286),(104,-190),(60,-120),(0,-100),(-60,-120),(-104,-190)]),6,True),col)):clear(p,L);poly(p,L,c,1.,6);puff(p,L,.55,.01,int(x)%50)
    Q=ring(x,y-286*s,112*s,18*s);clear(p,Q);poly(p,Q,(250,216,120),1.,5)
def panelling(p,y0,y1,seed=3):
    if p.low:return
    wood(p,0,y0,2480,y1,(150,98,52),9,True,seed,.07)
ADV=[('JOUSTING STICKS','Two. Hardly jousted. Horse not included.','$450',"dreamin'",1),('PULPIT','Solid timber. Off a church. Great for speeches at tea.','$80','what for?',0),('ERGONOMIC CHAIR','Good for your back. Bad for everything else.','$180',"dreamin'",1),('POOL TABLE','Full size. One leg sits on a phone book.','$300','got one. get another',0),('SPEED BOAT','Needs paint, seats and a motor. Otherwise mint.','$900','take it to the lake',0),('SET OF ANTLERS','Mounted. From a deer, we think.','$35','ring him. NOW',2),('RISSOLES','Twelve. Home made. Secret is the egg.','$0','not for sale, ever',2)]
def icon(q,k,x,y):
    """little line drawings, the sort that ran beside an ad"""
    L=lambda P,w=7:q.draw(lambda d:d.line([(x+a,y+b) for a,b in P],fill=255,width=w,joint='curve'),INK);E=lambda cx,cy,rx,ry,w=7:L(ring(cx,cy,rx,ry),w)
    if k==0:
        for o in(0,70):L([(-150,90-o),(150,10-o)],9);L([(-90,110-o),(-70,46-o)],14);L([(150,10-o),(118,2-o),(124,34-o),(150,10-o)])
    if k==1:L([(-90,-60),(90,-90),(90,-60),(-90,-30),(-90,-60)]);L([(-50,-40),(-50,80),(50,80),(50,-56)]);L([(-80,80),(80,80),(80,104),(-80,104),(-80,80)]);L([(0,-20),(0,60)]);L([(-24,10),(24,10)])
    if k==2:L([(-50,-100),(40,-90),(50,10),(-40,10),(-50,-100)]);L([(-60,10),(70,10),(70,30),(-60,30),(-60,10)]);L([(5,30),(5,80)]);L([(-60,104),(5,80),(70,104)]);E(-60,106,8,8);E(70,106,8,8)
    if k==3:L([(-140,-20),(140,-20),(110,30),(-110,30),(-140,-20)]);L([(-100,30),(-100,96)],10);L([(100,30),(100,80)],10);L([(70,80),(130,80),(130,96),(70,96),(70,80)]);[E(a,-36,12,12) for a in(-40,0,50)];L([(-120,-90),(60,-46)],7)
    if k==4:L([(-150,20),(150,0),(110,70),(-120,70),(-150,20)]);L([(-20,10),(10,-40),(50,-40),(60,6)]);L(curve([(-160,92),(-100,80),(-40,94),(20,80),(80,94),(150,80)],6))
    if k==5:
        for s in(-1,1):L(curve([(s*10,60),(s*70,20),(s*110,-40),(s*100,-110)],6),9);L([(s*70,20),(s*60,-60)],8);L([(s*104,-20),(s*146,-70)],8)
        E(0,70,44,30)
    if k==6:
        E(0,60,140,34);[E(a,b,46,26) for a,b in((-60,40),(40,44),(-10,10))];[L(curve([(a,-30),(a+14,-52),(a-10,-74),(a+6,-98)],5),6) for a in(-50,0,50)]
def paper(q):
    q.text(70,64,'THURSDAY. NO HAGGLING ON THE PHONE','BarlowCondensed-Bold',50,INK,'ls',900);q.text(2070,64,'PAGE 42. THE GOOD BITS','BarlowCondensed-Bold',50,INK,'rs',700);q.lines([(60,84,2080,84)],INK,5)
    q.text(1070,256,'THE TRADING PAPER','PlayfairSC-Black',190,INK,'ms',2000);q.lines([(60,300,2080,300),(60,314,2080,314)],INK,6)
    C=[(60,720),(740,1400),(1420,2080)];pos=[(0,340),(0,1000),(0,1660),(1,340),(1,1000),(2,1000),(2,1660)];r=np.random.default_rng(5)
    for i,(a,b,pr,v,mk) in enumerate(ADV):
        col,y=pos[i];x0,x1=C[col];x=(x0+x1)/2;q.box(x0,y,x1,y+636,INK,4)
        icon(q,i,x,y+150);q.text(x,y+350,a,'BarlowCondensed-Bold',88,INK,'ms',600);e=q.para(x0+30,y+380,b,'BarlowCondensed-Medium',58,600,INK,1.16);q.text(x0+30,y+606,pr,'BarlowCondensed-Bold',88,INK,'ls')
    # the middle of the page is a photo and his rule about prices
    q.box(1420,340,2080,976,INK,4);q.bleed(S('darryl'),face((.325,.27,.52),640/616),1430,350,640,616,1.08)
    for k,y in enumerate(range(1700,2270,34)):q.lines([(744,y,1392-(k%4)*40,y)],(170,164,150),8)
    q.text(740,1692,'PUBLIC NOTICES','BarlowCondensed-Bold',60,INK,'ls')
    q.slip(1070,1990,636,520,-2.4,(252,238,150),lambda s:(s.hand(318,180,'"Tell him','PermanentMarker',140,BIRO,0,3,590,'m'),s.hand(318,330,"he's dreamin'!\"",'PermanentMarker',112,BIRO,0,4,590,'m'),s.hand(318,454,'Darryl','GochiHand',100,(190,40,40),0,6,400,'m')),1117)
    # his biro
    for i,(a,b,pr,v,mk) in enumerate(ADV):
        col,y=pos[i];x0,x1=C[col];w=width(pr,'BarlowCondensed-Bold',88)
        if mk==1:sketch(q,[(x0+20,y+592),(x0+50+w,y+560)],(190,40,40),10,i+3)
        if mk==2:sketch(q,ring(x0+30+w/2,y+576,w/2+34,48),BIRO,8,i+5,True)
        q.hand(x1-20,y+(604 if i!=6 else 596),v,'GochiHand',82,(190,40,40) if mk==1 else BIRO,-2,i+2,x1-x0-w-110,'r')
RUG=[((206,34,38),(255,250,240)),((250,250,246),(20,20,24)),((246,244,236),(20,20,24)),((30,76,170),(255,250,240)),((250,206,40),(20,20,24)),((30,130,70),(255,250,240))]
def pylon(p,x,y,h,col=(40,30,56)):
    """a power pole with serenity"""
    w=h*.13;L=[((x-w,y),(x-w*.2,y-h)),((x+w,y),(x+w*.2,y-h))]
    for i in range(7):a,b=i/7,(i+1)/7;u=lambda t:w*(1-t)+w*.2*t;L+=[((x-u(a),y-h*a),(x+u(b),y-h*b)),((x+u(a),y-h*a),(x-u(b),y-h*b))]
    for t,z in((.72,2.1),(.84,1.7),(.95,1.2)):L+=[((x-w*z,y-h*t),(x+w*z,y-h*t))]
    p.draw(lambda d:[d.line(q,fill=255,width=max(4,int(h*.011))) for q in L],col,1.,1.);return [(x+s*w*z,y-h*t) for t,z in((.72,2.1),(.84,1.7),(.95,1.2)) for s in(-1,1)]
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (150,98,52),1101,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT;panelling(p,0,3508)
    if not low:yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);tone(p,1.22-.55*np.clip(np.hypot((xx-1240)/1700,(yy-1300)/2300),0,1))
    # the sign, done with a router in the shed
    def rs(q):
        if not q.low:tone(q,(1+.05*streak(q.H,q.W,4,6,26,False)).astype(np.float32))
        for o,c in((6,(250,206,140)),(0,(64,34,14))):
            if q.low and o:continue
            q.text(900+o,290+o,'THE POOL ROOM','Bevan',260,q.on(c),'ms',1620)
        q.text(900,410,'KERRIGAN FAMILY. LOOK, DO NOT TOUCH','BarlowCondensed-Bold',84,q.on((64,34,14)),'ms',1560)
    p.slip(1240,370,1800,500,-.8,(206,148,84),rs,1107);[p.cut_dot(x,y,20,(210,180,90)) for x,y in((410,200),(2060,176),(424,566),(2076,542))]
    framed(p,1240,1250,1500,900,.6,S('fish'),(.145,.18,.82,.98),1.1,(96,54,28),46,5)
    framed(p,560,2210,720,560,-2.2,S('photo'),(.24,.15,.79,.9),1.15,(176,126,52),36,7)
    framed(p,1560,2200,560,600,1.6,S('lawrie'),face((.68,.42,.8),560/600),1.05,(60,40,30),34,9)
    # the shelf
    wipe(p,90,2760,2390,2840)
    if not low:p.draw(lambda d:d.rectangle((90,2800,2400,2900),fill=255),(20,8,0),.5,22)
    p.block(90,2760,2390,2836,(120,72,34),6,1.,8);tube(p,90,2760,2390,2836,.4,90)
    cup(p,2190,2760,1.12);cup(p,1076,2760,.74,(206,210,218));cup(p,800,2760,.56,(206,140,80))
    def pen(q):pass
    for i,(x,c) in enumerate(((300,(30,90,160)),(560,(190,40,40)),(820,(240,190,40)))):P=[(x-110,2856),(x+110,2856),(x,3000)];clear(p,P);poly(p,P,c,1.,6);p.text(x,2916,('1ST','2ND','TRIED')[i],'BarlowCondensed-Bold',62,p.on((255,250,236) if i<2 else INK),'ms',130)
    p.slip(1660,3060,1280,330,-1.2,(250,246,232),lambda q:(q.text(640,140,'"This is going straight','BarlowCondensed-Bold',130,INK,'ms',1180),q.text(640,270,'to the pool room."','BarlowCondensed-Bold',130,q.on(RED),'ms',1180)),1113)
    p.text(520,3200,'So are the leftovers','Lobster',120,p.on((255,226,160)),'ms',900)
    p.text(1240,3420,'The Castle tonight, with dinner','Lobster',170,p.on((255,226,160)),'ms',2100)
    return p.out('door-black' if low else 'door')
ADS=[('JET SKI','Runs most days. Trailer extra. Will swap for a pool table.'),('POOL TABLE','Full size. One leg on a book. Comes with three cues.'),('HORSE','Retired. Good with kids. Eats a lot.'),('SPEED BOAT','Needs paint, engine and seats. Otherwise mint.'),('DOG KENNEL','Holds four greyhounds. Smells like four greyhounds.'),('LOUNGE SUITE','Brown. Very brown. Three piece, two cushions.'),('ANTLERS','Mounted. From a deer, we think.'),('POWER POLE','Real. Ask no questions. Pick up only.'),('BOOK SHELF','Holds trophies, ornaments or books if you must.'),('SHANDY GLASSES','Set of six. Five left. Matching coasters.')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (206,178,130),1103,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    if not low:
        # a kitchen table with a checked plastic cloth
        yy,xx=np.mgrid[0:3508,0:2480];a=((xx//155)%2).astype(np.float32);b=((yy//155)%2).astype(np.float32);I=np.array((232,244,250),np.float32)*np.ones((3508,2480,1),np.float32);k=(.5*a+.5*b)[...,None];p.C[:]=(I*(1-k)+np.array((70,120,40),np.float32)*k)*(1+p.g*.3)[...,None]
    p.slip(1240,1290,2160,2340,-.9,NEWS,paper,1109);coffee(p,2130,330,118,seed=4)
    p.photo(S('court'),face((.5,.5,1.),1.5),960,640,640,2900,-2.6,1.12,border=28,tapes=((-.9,-.96,34),(.9,-.96,-34)))
    def ls(q):
        q.text(60,120,'IF THEY RING BACK','BarlowCondensed-Bold',90,q.on(RED),'ls',940);q.lines([(60,146,1000,146)],q.on(RED),6)
        for i,t in enumerate(('say it is the vibe of it','offer half, then a rissole','never say how many we have',"tea is at six, they're welcome")):q.hand(70,256+i*106,t,'GochiHand',92,BIRO,-.6,3+i,930)
    p.slip(1800,2860,1060,620,2,(252,250,240),ls,1121)
    wipe(p,1240,3238,2400,3450);p.block(1240,3238,2400,3450,(36,92,46),16,1.,7);p.text(1820,3390,'The Castle, with dinner','Lobster',122,p.on((255,240,190)),'ms',1060)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    base,num=RUG[k]
    if not p.low:
        p.C[:]=np.array(base[::-1],np.float32)
        if k==1:[p.block(x,-10,x+74,F+10,(24,24,28),0,1.) for x in range(-20,CW,148)]
        h,w=F,CW;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);t=.03*np.sin(xx*1.1)*np.sin(yy*1.1)+.05*noise(h,w,120,30+k)+.05*np.sin((xx*.6+yy*.25+34*noise(h,w,210,40+k))/46);p.C*=(1+t)[...,None]
    e=p.on(num if k!=1 else (206,34,38));p.lines([(x,22,x+24,22) for x in range(20,CW-20,40)]+[(x,F-22,x+24,F-22) for x in range(20,CW-20,40)],e,6)
    cx,cy=250,F//2;wipe(p,cx-196,cy-196,cx+196,cy+196);p.block(cx-196,cy-196,cx+196,cy+196,(250,248,240),26,1.,6)
    p.cut(S(c['st']),crop(c,1.),356,356,cx,cy,lambda d,w,h:d.rounded_rectangle((0,0,w,h),30,fill=255),0,c['g'],credit=True);p.box(cx-188,cy-188,cx+188,cy+188,p.on((40,40,44)),5,20)
    wipe(p,478,100,932,446);p.block(478,100,932,446,(252,250,242),18,1.,7);p.lines([(506,312,904,312)],p.on((40,40,44)),5);p.text(705,396,c['n'].upper(),'BarlowCondensed-Bold',66,INK,'ms',410)
    wipe(p,956,60,1150,486)
    if k==1:p.block(956,60,1150,486,(250,250,246),18,1.)
    if not p.low:p.text(1054,384,str(k+1),'AlfaSlabOne',340,(0,0,0),'ms',190,op=.25)
    p.text(1048,378,str(k+1),'AlfaSlabOne',340,p.on(num),'ms',190)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,(36,92,46),0)
    p.text(60,90,'Tips from the kennel','Lobster',72,p.on((255,240,190)),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',42,p.on((255,250,240)),'rs',330)
    job(p,c,60,215,1060,50,'BarlowCondensed-Medium');p.text(60,505,'Keep it to yourself. Not even the dogs know','BarlowCondensed-Bold',38,p.on(RED,TONER),'ls',1060)
GUESS=['A jet ski that runs most days','A pool table with a wobbly leg','A horse, retired','Antlers, mounted','A lounge suite, very brown','A speed boat that needs work','A greyhound kennel for four','A set of shandy glasses']
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,240,"What's it worth?",'PlayfairSC-Black',140,c1,'ls',1480)
    p.text(90,350,'FOR THE WHOLE TABLE. ONE READER, A PENCIL EACH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,420,'The reader picks a line, reads the item out, and secretly writes an asking price in the reader box. Everyone else writes their guess. Closest scores a point. Spot on scores three. Pass the reading on. Most points picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,760,'THE ITEM','Oswald',38,c1,'ls',600,wt=600);p.text(1100,760,'READER','Oswald',38,c1,'ms',300,wt=600);p.text(1380,760,'YOUR GUESS','Oswald',38,c1,'ms',300,wt=600)
    for i,t in enumerate(GUESS):
        y=850+i*110;p.text(90,y,t,'BarlowCondensed-Medium',46,INK,'ls',880)
        p.box(1010,y-50,1190,y+20,INK,3,4);p.box(1270,y-50,1500,y+20,INK,3,4)
        p.text(1020,y,'$','Oswald',36,(120,120,120),'ls',wt=500);p.text(1280,y,'$','Oswald',36,(120,120,120),'ls',wt=500)
    p.text(90,1810,'LITTLE HOUSES FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):house(p,960+q*130,DISH['y'][i]-6,1.,(YEL,SKY)[n])
    p.text(90,2160,'Tie? The reader decides. Their word is law, in this house.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['darryl','darryl','court','photo','court','dennis'];ICR=[(0,0,0.7,0.7),(0.45,0.1,1,0.65),(0.2,0.2,0.8,0.8),(0.08,0,0.98,1),(0,0,1,1),(0,0,1,1)];IG=[1.05,1.05,1.1,1.05,1.1,1.1]
def invite(k):
    p=Page(IW,IH,(250,190,120),1140+k,tex='Paper001',amt=.4);p.CREDIT=SHORT;st=CAST[k]
    grad(p,0,0,IW,700,((0,(64,110,180)),(.45,(236,150,130)),(.8,(252,206,120)),(1,(255,226,150))));r=np.random.default_rng(8)
    H=[(0,620)]+[(x,620-70*abs(np.sin(x/190.+1))-24*np.sin(x/61.)) for x in range(0,1100,30)]+[(1100,760),(0,760)];poly(p,H,(96,90,120),1.,0);grad(p,0,690,IW,IH,((0,(244,186,120)),(.2,(120,140,160)),(1,(34,66,96))))
    for i in range(70):y=700+i*16;w=r.uniform(30,220);x=r.uniform(0,IW);p.draw(lambda d:d.line((x-w,y,x+w,y),fill=255,width=3),(255,226,170),.35,1.6)
    a=pylon(p,110,704,500);b=pylon(p,965,700,360)
    for (x0,y0),(x1,y1) in zip(a,b):path(p,curve([(x0,y0),((x0+x1)/2,(y0+y1)/2+60),(x1,y1)],14),(40,30,56),4)
    for o,c in((6,(70,40,60)),(0,(255,250,236))):p.text(540+o,230+o,"\"How's the",'Lobster',150,c,'ms',800);p.text(540+o,372+o,'serenity?"','Lobster',170,c,'ms',800)
    p.draw(lambda d:d.rounded_rectangle((116,450,984,1186),10,fill=255),(20,20,40),.5,16);p.block(106,434,974,1170,(252,250,242),10,1.);p.bleed(S(st['st']),crop(st,820/688,True),130,458,820,688,st['g'])
    def jetty(q):
        if not q.low:
            for i in range(4):y=i*162;tone(q,(r.uniform(.92,1.06)+.07*streak(162,q.W,i+3,4,24,False)).astype(np.float32),0,y)
        q.block(24,24,896,586,(252,250,240),10,1.)
    p.slip(540,1530,920,610,0,(190,146,96),jetty,1150+k)
    p.text(540,1308,'SO MUCH SERENITY. THEN WE EAT','BarlowCondensed-Bold',60,RED,'ms',800);p.lines([(160,1458,920,1458)],INK,4)
    for y,s in((1556,'HOST'),(1668,'WHEN')):p.text(130,y,s,'BarlowCondensed-Bold',54,INK,'ls',180);p.lines([(320,y+18,940,y+18)],INK,4)
    p.text(540,1772,'The Castle, with dinner. Come as '+the(st['n']),'BarlowCondensed-Bold',48,(36,92,46),'ms',820)
    return p
TABLE=(120,160,190);ORDER="rissoles|barbie|prawns|pies|kabana|sponge|shandy"
META={'host':'the one who says it is the best they have ever had','door':('Door sign: the pool room','The wood panelled wall of the pool room, with the fishing photo, the family photo and the trophy shelf. This is going straight to the pool room. The Castle tonight.'),'show':('The trading paper, marked up in biro',"A page of trading paper ads on the kitchen table: jousting sticks, a pulpit, an ergonomic chair, with Darryl's verdict on every price"),'place':('Greyhound rug place cards','Six greyhound racing rugs in the real race colours, one to six, with the photo sewn on and a tip from the kennel on the back'),'game':("What's it worth?","Guess the asking price: one reader writes a secret price, everyone guesses, closest scores, then little houses for the food"),'whole':'The Castle kit laid out flat: a pool room door sign, the trading paper marked up in biro, greyhound rug place cards, a what\'s it worth game card and a serenity invite','inside':['The pool room wall for the door','The trading paper, marked up in biro','A greyhound rug and a secret job for each guest','A what\'s it worth card for the table','A bit of serenity for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
