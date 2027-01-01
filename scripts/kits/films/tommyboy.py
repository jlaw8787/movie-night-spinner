"""Tommy Boy (1995). After his father dies, big hearted Tommy Callahan hits the road with Richard to sell enough brake pads to save the family auto parts plant in Sandusky, Ohio.
Showpiece: Richard's drawing of his car, before Tommy and after. Door: the painted wall at Callahan Auto Parts. Place: a little coat, split up the back. Game: sell it, a thirty second pitch the table votes on. Invite: the box, with the guarantee on it."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Tommy Boy (1995)";KEY='tommy-boy-1995';PRE='tb'
STILLS={
 'tommy':(17,),
 'rich':(15,),
 'bigtom':(1,),
 'michelle':(20,),
 'deer':(18,),
 'roll':(11,),
 'car':(2,)
}
CREDIT="Tommy Boy (1995), Paramount Pictures. Still via TMDB.";SHORT='Tommy Boy (1995). Still via TMDB.'
INK=(26,28,34);YEL=(244,196,40);BLUE=(32,62,130);RED=(196,40,36);CREAM=(248,244,232);GREY=(200,200,196);KRAFT=(206,170,118);DKRAFT=(140,104,62)
S=lambda i:f'tb-{i}'
CAST=[dict(n='Tommy Callahan',st='tommy',f=(.41,.44,.86),g=1.08,job='You have the biggest heart at the table. Hug the host when you arrive and again when you leave, whether they see it coming or not.'),
 dict(n='Richard Hayden',st='rich',f=(.625,.27,.44),g=1.08,job='You are dry and a little tired of everyone. Roll your eyes at one joke tonight, then laugh at it later when nobody is looking.'),
 dict(n='Big Tom Callahan',st='bigtom',f=(.69,.36,.66),g=1.06,job='You are the boss and you love a toast. Stand up before the main course and say something warm about the cook.'),
 dict(n='Michelle',st='michelle',f=(.34,.42,.78),g=1.1,job='You keep it real. If anyone tells a tall story tonight, ask one calm question that brings it back down to earth.'),
 dict(n='The Deer',st='deer',f=(.47,.46,.6),fi=(.5,.46,.8),g=1.7,job='You are a surprise in the back seat. Sit very still all night, then wake up all at once when dessert arrives.'),
 dict(n='The Dinner Roll',st='roll',f=(.58,.5,.96),g=1.08,job='You are a sales tool. Pick up a bread roll at some point and use it to explain anything at all to the person next to you.')]
stock=lambda k:CREAM
NAME=dict(x=815,y=276,w=470,s=124,a='m',rot=-1)
GSTOCK=[CREAM,(244,240,226)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1434,w=740,s=112,f='felt',rot=-1,col=[26,28,34],a='m'),host=dict(x=330,y=1556,w=600,s=84),day=dict(x=330,y=1668,w=340,s=84),time=dict(x=720,y=1668,w=210,s=84))
def plug(p,x,y,s=1.):
    """a spark plug, for scores"""
    p.draw(lambda d:d.rectangle((x-9*s,y-46*s,x+9*s,y-20*s),fill=255),INK,1.)
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-15*s,y-24*s,x+15*s,y+8*s),5,fill=255),CREAM,1.)
    p.draw(lambda d:d.rounded_rectangle((x-15*s,y-24*s,x+15*s,y+8*s),5,outline=255,width=3),INK)
    p.draw(lambda d:d.polygon([(x-17*s,y+8*s),(x+17*s,y+8*s),(x+14*s,y+24*s),(x-14*s,y+24*s)],fill=255),p.on((150,150,150),TONER),1.)
    p.lines([(x,y+24*s,x,y+40*s),(x,y+40*s,x+10*s,y+40*s)],INK,3)
def bricks(p,col=(150,66,48),seed=3):
    if p.low:return
    h,w=p.H,p.W;bw,bh=250,92;yy,xx=np.mgrid[0:h,0:w];row=yy//bh;X=xx+(row%2)*bw//2;cx=X//bw;r=np.random.default_rng(seed);T=r.uniform(.82,1.14,(h//bh+2,w//bw+4)).astype(np.float32)[row,cx];fx,fy=X%bw,yy%bh;e=np.minimum.reduce([fx,fy,bw-1-fx,bh-1-fy]).astype(np.float32)+1.6*noise(h,w,14,seed);m=np.clip((e-7)/3,0,1)[...,None]
    I=np.array(col[::-1],np.float32)*(T*(1+.07*noise(h,w,3,seed+1)+.06*noise(h,w,30,seed+2)))[...,None];p.C[:]=I*m+(1-m)*np.array((150,164,172),np.float32)*(1+.05*noise(h,w,4,seed+3))[...,None]
def worn(p,fn,seed=5,lo=.9):
    """paint on brick: put it down, then let the wall come back through"""
    if p.low:fn();return
    B=p.C.copy();fn();h,w=p.H,p.W;yy,xx=np.mgrid[0:h,0:w];row=yy//92;X=(xx+(row%2)*125)%250;j=((X<9)|(yy%92<9)).astype(np.float32);k=np.clip(lo+.16*noise(h,w,90,seed)+.1*noise(h,w,8,seed+1)-.34*blur(j,2),.1,.97)[...,None];p.C[:]=B*(1-k)+p.C*k
TEAL=(70,140,150)
def carplan(p,cx,cy,s,bad=False):
    """a big old convertible from above, nose to the left. bad: after Tommy"""
    z=lambda L:[(cx+a*s,cy+b*s) for a,b in L];K=(30,34,40);wd=max(4,int(8*s))
    def part(P,c,seed=1,e=wd,pf=.22):Q=z(P);clear(p,Q);poly(p,Q,c,1.,e);puff(p,Q,pf,.015,seed);p.draw(lambda d:d.line(Q+Q[:1],fill=255,width=e,joint='curve'),K);return Q
    for a in(-560,440):
        for b in(-300,262):part([(a,b),(a+190,b),(a+190,b+44),(a,b+44)],(34,34,38),2)
    body=[(-900,-226),(-870,-262),(-500,-284),(0,-290),(520,-284),(880,-256),(930,-200),(936,0),(930,200),(880,256),(520,284),(0,290),(-500,284),(-870,262),(-900,226),(-916,0)];part(body,TEAL,3)
    for b in(-180,140):part([(-912,b),(-880,b),(-880,b+46),(-912,b+46)],(250,240,190),4);part([(908,b),(932,b),(932,b+46),(908,b+46)],(200,40,40),4)
    hood=[(-860,-214),(-330,-236),(-320,236),(-860,214)]
    if not bad:part(hood,(84,156,166),5);[p.draw(lambda d,b=b:d.line(z([(-800,b),(-380,b)]),fill=255,width=wd),K) for b in(-60,60)]
    else:
        part(hood,(48,46,48),5);part([(-720,-120),(-480,-120),(-480,120),(-720,120)],(110,112,116),6);[part(ring(-600+i*0,-80+i*80,30),(160,160,164),7+i) for i in range(3)]
    gl=[(-300,-232),(-210,-214),(-210,214),(-300,232)];part(gl,(176,214,226),8,wd,.1)
    part([(-196,-226),(340,-226),(340,226),(-196,226)],(56,48,46),9)
    for b in(-196,24):part([(-120,b),(60,b),(60,b+172),(-120,b+172)],(40,36,38) if not bad else (64,56,52),10+b%3)
    part([(150,-200),(320,-200),(320,200),(150,200)],(40,36,38) if not bad else (64,56,52),12)
    part([(392,-210),(860,-196),(860,196),(392,210)],(84,156,166),13)
    if not bad:part([(-190,-236),(380,-236),(380,236),(-190,236)],(36,36,40),14,wd,.3);[p.draw(lambda d,a=a:d.line(z([(a,-230),(a,230)]),fill=255,width=3),(90,90,96)) for a in(0,190)]
    else:
        r=np.random.default_rng(3)
        for _ in range(3):pass
        a0=z([(-258,-60)])[0]
        for i in range(11):t=i/11*6.28;Q=[a0]+[(a0[0]+q*s*.34*np.cos(t+r.uniform(-.2,.2)),a0[1]+q*s*.8*np.sin(t+r.uniform(-.2,.2))) for q in(60,110,170)];path(p,Q,K,max(3,int(4*s)))
        RG=[z(jag(-196,-226,-196,226,26,40,4)+jag(-196,226,-120,210,10,30,5)+jag(-120,210,-130,-206,30,36,6)+jag(-130,-206,-196,-226,10,30,7)),z(jag(330,-230,330,230,30,40,8)+jag(330,230,402,226,10,30,9)+jag(402,226,396,-226,30,36,10)+jag(396,-226,330,-230,10,30,11))]
        for Q in RG:clear(p,Q);poly(p,Q,(36,36,40),1.,wd-2,K)
TW=[((146,116,74),(96,70,44),(190,160,110)),((120,128,96),(70,80,56),(180,150,90)),((120,126,140),(70,76,92),(190,180,150)),((150,110,84),(100,60,44),(200,176,130)),((110,92,70),(66,52,38),(176,90,56)),((156,126,80),(110,80,48),(206,180,120))]
def tweed(p,c,seed=1):
    """a checked wool jacket, close up"""
    if p.low:return
    h,w=p.H,p.W;yy,xx=np.mgrid[0:h,0:w];t=(((xx//7)%4+(np.where((xx//56)%2==0,yy,-yy)//7)%4)%4<2).astype(np.float32);a,b,d=[np.array(v[::-1],np.float32) for v in c];I=a*(1-.38*t[...,None])+b*(.38*t[...,None])
    for ax,n in((0,h),(1,w)):
        for o,z,k,q in((0,26,.5,b),(40,8,.7,d),(64,8,.5,b)):m=((np.arange(n)-o)%172<z).astype(np.float32)*k;m=m[:,None,None] if ax==0 else m[None,:,None];I=I*(1-m)+q*m
    p.C[:]=I*(1+.07*noise(h,w,2.4,seed)+.05*noise(h,w,80,seed+1))[...,None]
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (150,66,48),1201,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT;bricks(p)
    Y=(246,200,50);B=(28,58,124);W=(244,238,222);R_=(200,44,38)
    def paint():
        p.block(120,150,2360,1150,B,40,1.,9);p.box(160,190,2320,1110,p.on(W),14,26);p.text(1240,560,'CALLAHAN','Bevan',400,p.on(Y),'ms',2000);p.text(1240,780,'AUTO PARTS','Bevan',200,p.on(W),'ms',1700);p.lines([(420,850,2060,850)],p.on(R_ if not low else TONER),16);p.text(1240,1010,'SANDUSKY, OHIO','BarlowCondensed-Bold',150,p.on(W),'ms',1500)
        p.block(120,2500,2360,3360,W,40,1.,9);p.box(160,2540,2320,3320,p.on(R_),14,26);p.text(1240,2780,'DINNER GUARANTEED','Bevan',190,p.on(R_),'ms',2000);p.text(1240,2930,'It says so right on the box','BarlowCondensed-Bold',140,p.on(B),'ms',1900);p.text(1240,3060,'The door is fine. Please do not test the door','BarlowCondensed-Bold',108,INK,'ms',1940);p.text(1240,3240,'Tommy Boy tonight, with dinner','Yellowtail',170,p.on(R_),'ms',1900)
    worn(p,paint)
    p.photo(S('bigtom'),(.06,.0,.94,1.),1660,1060,1240,1820,-1.4,1.06,border=34,tapes=((-.92,-.95,34),(.92,-.95,-34),(-.92,.95,-34)))
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (250,248,238),1203,low,tex='Paper001',amt=.45,folds=(1754,));p.CREDIT=CREDIT;R=(190,34,30);H=lambda x,y,t,s,c=BIRO,w=None,r=0,a='l',f='GochiHand':p.hand(x,y,t,f,s,c,r,int(x+y)%97,w,a)
    # graph paper
    if not low:p.draw(lambda d:[d.line((x,0,x,3508),fill=255,width=3) for x in range(0,2480,62)]+[d.line((0,y,2480,y),fill=255,width=3) for y in range(0,3508,62)],(150,196,216),.6)
    p.block(0,0,2480,360,(28,58,124),0,1.,0);p.text(110,210,'MY CAR','Bevan',230,p.on((246,200,50)),'ls',1000);p.text(112,312,'A report by Richard Hayden, who used to love it','BarlowCondensed-Bold',86,p.on((250,246,232)),'ls',1500)
    p.text(120,500,'BEFORE TOMMY','Bevan',104,p.on((28,58,124)),'ls');H(1380,490,'1967. Lovely. Nobody had eaten in it',92,BIRO,1000)
    carplan(p,1240,810,.84)
    p.lines([(x,1130,x+40,1130) for x in range(110,2370,80)],p.on((28,58,124)),8)
    p.text(120,1280,'AFTER TOMMY','Bevan',130,p.on(R),'ls')
    cx,cy,s=1310,1850,1.02;carplan(p,cx,cy,s,True);K=(30,34,40)
    # the hood, gone
    hd=[(90,1450),(470,1404),(500,1612),(130,1654)];Q=hd
    if not low:p.draw(lambda d:d.polygon([(a+20,b+30) for a,b in Q],fill=255),(40,40,40),.35,16)
    clear(p,Q);poly(p,Q,(84,156,166),1.,8);puff(p,Q,.3,.02,4);p.draw(lambda d:d.line(Q+Q[:1],fill=255,width=8),K);None
    # the door, also gone
    dr=[(1130,2250),(1660,2280),(1640,2380),(1380,2396),(1120,2350)];clear(p,dr);poly(p,dr,TEAL,1.,8);puff(p,dr,.3,.02,5);p.draw(lambda d:d.line(dr+dr[:1],fill=255,width=8),K);p.lines([(1290,2288,1400,2294)],p.on((220,224,228)),12)
    # sweets down the vents, and a dent or two
    r=np.random.default_rng(5)
    for i in range(26):x,y=r.uniform(1060,1660),r.uniform(1660,2040);p.cut_dot(x,y,13,((220,40,40),(250,200,40),(50,120,210),(60,160,80),(240,120,40))[i%5],K,3)
    def call(t,x,y,px,py,w,c=BIRO,al='l'):
        H(x,y,t,90,c,w,0,al);sketch(p,[(px[0],px[1]),(py[0],py[1])],R,7,int(x))
    H(120,1362,'hood. It left. At speed',90,BIRO,760)
    H(1180,1380,'roof. A deer used the roof',90,BIRO,1100);sketch(p,[(1560,1410),(1600,1600)],R,7,3)
    H(1860,1490,'candy in ALL the vents',86,BIRO,580,0,'l');sketch(p,[(2060,1510),(1680,1700)],R,7,5)
    H(120,2290,'windshield. Ask him',90,BIRO,700);sketch(p,[(700,2240),(1010,2010)],R,7,6)
    H(1710,2340,'door. He says he fixed it',90,BIRO,690)
    p.photo(S('car'),(.02,.0,.98,1.),1160,690,710,2900,-2.,1.12,border=30,tapes=((-.92,-.95,34),(.92,-.95,-34)))
    p.photo(S('deer'),(.0,.05,1.,.98),860,490,1870,2800,2.4,1.6,border=26);p.tape(1408,2536,36,1,150);p.tape(2332,2512,-36,2,160)
    p.slip(1860,3270,1040,330,-1.4,(252,232,120),lambda q:(q.hand(520,150,'"That\'s gonna','PermanentMarker',124,INK,0,3,960,'m'),q.hand(520,290,'leave a mark."','PermanentMarker',124,INK,0,4,960,'m')),1209)
    p.text(130,3440,'Tommy Boy, with dinner','Yellowtail',130,p.on((28,58,124)),'ls',1100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    tweed(p,TW[k],20+k);cx,cy=265,F//2
    # the seam lets go
    S_=[(cx,-10)];r=np.random.default_rng(5+k)
    L=jag(cx,-10,cx-176,120,9,24,k+3)+jag(cx-176,120,cx-186,430,8,26,k+4)+jag(cx-186,430,cx,F+10,9,24,k+5);R_=jag(cx,F+10,cx+186,430,9,24,k+6)+jag(cx+186,430,cx+176,120,8,26,k+7)+jag(cx+176,120,cx,-10,9,24,k+8);P=L+R_
    clear(p,P)
    if p.low:p.draw(lambda d:d.line(P,fill=255,width=5),TONER)
    if not p.low:
        p.draw(lambda d:d.polygon([((x-cx)*1.07+cx,(y-cy)*1.05+cy) for x,y in P],fill=255),(20,12,6),.6,9);p.draw(lambda d:d.polygon(P,fill=255),(244,240,230),1.)
        p.draw(lambda d:[d.line((x,y,x+(cx-x)*.1+r.uniform(-8,8),y+r.uniform(-12,12)),fill=255,width=3) for x,y in P for _ in(0,1)],tuple(min(255,v+50) for v in TW[k][0]),.9)
    p.cut(S(c['st']),crop(c,334/380),334,380,cx,cy+2,lambda d,w,h:d.rounded_rectangle((0,0,w,h),60,fill=255),0,c['g'],credit=True)
    for s in(-1,1):p.lines([(cx+s*(196+i*0),60+i*44,cx+s*(222),72+i*44) for i in range(10)],p.on((246,236,206)),6)
    # the label
    if not p.low:p.draw(lambda d:d.rounded_rectangle((546,106,1108,462),8,fill=255),(20,12,6),.55,10)
    wipe(p,536,92,1096,448);p.block(536,92,1096,448,(246,240,222),8,1.,7);p.lines([(x,106,x+16,106) for x in range(552,1080,30)]+[(x,434,x+16,434) for x in range(552,1080,30)],p.on((190,40,36)),5)
    p.text(816,156,'SIZE: LITTLE','BarlowCondensed-Bold',46,p.on((190,40,36)),'ms',480);p.lines([(576,318,1056,318)],p.on((28,58,124)),4);p.text(816,396,c['n'],'Yellowtail',78,p.on((28,58,124)),'ms',500)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,(28,58,124),0)
    p.text(60,90,'A word from the plant','Yellowtail',74,p.on((246,200,50)),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',42,p.on(CREAM),'rs',380)
    job(p,c,60,215,1060,50,'BarlowCondensed-Medium');p.text(60,505,'Guaranteed to stay a secret','BarlowCondensed-Bold',38,p.on((190,40,36)),'ls',1060)
SELL=['A single dinner roll','A brake pad, used','A deer, very still','A tiny jacket','The last chicken wing','A cassette with one song on it','A box of nothing','A car with no doors','The family dog','An umbrella that is inside out','A fridge magnet','The empty salt shaker']
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,250,'Sell it','Bevan',200,c1,'ls',1300)
    p.text(90,380,'FOR THE WHOLE TABLE. A TIMER AND A STRAIGHT FACE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,450,'Take turns. Pick a number you have not picked, or roll for it. You have thirty seconds to sell that thing to the table. When time is up, everyone votes thumbs up, they would buy it, or thumbs down. A point for each thumbs up. Most points picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(SELL):
        x=90+(i%2)*740;y=830+(i//2)*130
        p.draw(lambda d,x=x,y=y:d.ellipse((x,y-50,x+80,y+30),outline=255,width=4),c1);p.text(x+40,y+12,str(i+1),'Oswald',44,c1,'ms',wt=600)
        p.text(x+110,y+10,t,'BarlowCondensed-Medium',46,INK,'ls',600)
    p.text(90,1660,'SCORES:  _______________________________________','Oswald',46,INK,'ls',1480,wt=500)
    p.text(90,1800,'SPARK PLUGS FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):plug(p,960+q*130,DISH['y'][i]-4,1.)
    p.text(90,2130,'Lowest score pours the next round of lemonade.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['tommy','rich','bigtom','michelle','deer','roll'];ICR=[(0,0,1,1),(0.4,0.1,1,0.7),(0.3,0,1,0.7),(0,0,0.7,0.7),(0.15,0.1,0.9,0.85),(0.1,0,1,0.9)];IG=[1.05,1.05,1.05,1.1,1.3,1.05]
def invite(k):
    p=Page(IW,IH,(206,42,38),1240+k,tex='Paper006',amt=.5);p.CREDIT=SHORT;st=CAST[k];Y=(250,206,50);B=(24,52,116);W=(252,248,236)
    # the box lid
    poly(p,[(0,0),(IW,0),(IW,330),(0,470)],B,1.,0);poly(p,[(0,470),(IW,330),(IW,372),(0,512)],Y,1.,0);poly(p,[(0,532),(IW,392),(IW,408),(0,548)],W,1.,0)
    p.text(540,190,'CALLAHAN','Bevan',176,Y,'ms',940);p.text(54,310,'BRAKE PADS. AND DINNER','BarlowCondensed-Bold',92,W,'ls',900)
    p.draw(lambda d:d.rounded_rectangle((108,486,1000,1192),14,fill=255),(50,0,0),.5,16);p.block(94,470,986,1176,W,14,1.);p.bleed(S(st['st']),crop(st,844/658,True),118,494,844,658,st['g'],.95,False)
    p.block(70,1226,1010,1850,W,18,1.);p.box(88,1244,992,1832,B,6,10)
    p.text(540,1316,'GUARANTEED. IT SAYS SO ON THE BOX','BarlowCondensed-Bold',58,(190,40,36),'ms',840);p.lines([(160,1458,920,1458)],INK,4)
    for y,s in((1556,'HOST'),(1668,'WHEN')):p.text(130,y,s,'BarlowCondensed-Bold',54,B,'ls',180);p.lines([(320,y+18,950,y+18)],INK,4)
    p.text(540,1772,'Tommy Boy. Contains one '+st['n'].replace('The ',''),'BarlowCondensed-Bold',54,B,'ms',840);p.text(976,1820,SHORT,'CourierPrime-Regular',15,(120,110,110),'rs')
    return p
TABLE=(40,64,120);ORDER="barbecue|chilli|wings|pigs|pie|buckeyes|lemonade"
META={'host':'the boss who loves a toast','door':('Door sign: Callahan Auto Parts','A faded painted sign on a brick wall for Callahan Auto Parts in Sandusky, Ohio, with Tommy and Big Tom pasted up. Dinner guaranteed. Tommy Boy tonight.'),'show':("Richard's report on his car","Richard's drawing of his car before Tommy and after Tommy: hood gone, door off, candy in the vents and a roof a deer used"),'place':('Little coat place cards','Six little tweed coats split up the back with the photo bursting out, a name on the label and a word from the plant on the back'),'game':('Sell it','A thirty second sales pitch for twelve odd things, the table votes thumbs up or down, then spark plugs for the food'),'whole':"The Tommy Boy kit laid out flat: a painted brick wall door sign, Richard's report on his car, little coat place cards, a sell it game card and a brake pad box invite",'inside':['The Callahan Auto Parts wall for the door',"Richard's report on his car",'A little coat and a secret job for each guest','A sell it card for the table','A brake pad box for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
