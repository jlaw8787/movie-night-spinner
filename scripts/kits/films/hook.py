"""Hook (1991). A grown-up Peter Pan returns to Neverland to rescue his children from Captain Hook.
Showpiece: the captain's note, still pinned to the nursery door by a dagger, and marked up in red by a lawyer. Door: a ship's clock that no longer ticks. Place: Tootles's bag of marbles. Game: imaginary feast. Invite: the food fight."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Hook (1991)";KEY='hook-1991';PRE='hok'
STILLS={'peter':(18,),'hook':(9,),'tink':(2,),'smee':(12,),'rufio':(6,),'wendy':(22,),'crew':(4,),'family':(8,)
}
CREDIT="Hook (1991), TriStar Pictures. Still via TMDB.";SHORT='Hook (1991). Still via TMDB.'
INK=(36,28,24);GOLD=(214,164,52);RED=(160,30,36);SEA=(20,58,66);PARCH=(236,220,182);BRASS=(176,132,58)
S=lambda i:f'hok-{i}'
CAST=[dict(n='Peter',st='peter',f=(.69,.24,.56),job='You forgot how to play. Spend dinner remembering. Start one silly game before dessert.'),
 dict(n='Captain Hook',st='hook',f=(.675,.24,.5),g=1.25,job='You are the grandest person at the table. Demand to be served first, very politely.'),
 dict(n='Tinkerbell',st='tink',f=(.46,.17,.34),g=1.1,job='You keep everyone believing. Clap loudly whenever someone looks bored.'),
 dict(n='Smee',st='smee',f=(.47,.48,.9),job='You look after the captain. Top up drinks before anyone asks.'),
 dict(n='Rufio',st='rufio',f=(.27,.46,.92),job='You lead the Lost Boys. Challenge someone to a staring contest over the food.'),
 dict(n='Granny Wendy',st='wendy',f=(.47,.44,.88),g=1.08,job='You tell the stories. Tuck everyone in with a short bedtime tale after dinner.')]
stock=lambda k:((206,178,136),(198,170,130),(210,184,142),(202,174,132),(196,168,126),(208,180,138))[k]
NAME=dict(x=610,y=356,w=440,s=118)
GSTOCK=[PARCH,(230,214,178)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1338,w=700,s=104,f='felt',rot=-1,col=[36,28,24],a='m'),host=dict(x=400,y=1500,w=500,s=92),day=dict(x=400,y=1614,w=310,s=92),time=dict(x=740,y=1614,w=170,s=92))
def skull(p,x,y,s=1.):
    """a small skull and crossbones, for scores"""
    p.draw(lambda d:(d.ellipse((x-14*s,y-18*s,x+14*s,y+8*s),outline=255,width=3),d.line((x-20*s,y+4*s,x+20*s,y+20*s),fill=255,width=3),d.line((x+20*s,y+4*s,x-20*s,y+20*s),fill=255,width=3)),INK,1.)
MARB=((40,120,190),(200,50,44),(60,150,70),(236,160,40),(120,60,160),(30,150,160))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (58,36,24),7101,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    wood(p,0,0,2480,3508,(74,46,30),7,True,3,.07)
    cx,cy=1240,1290
    if not low:p.draw(lambda d:d.ellipse((cx-1060,cy-1030,cx+1110,cy+1130),fill=255),(0,0,0),.55,26)
    def disc(r,col,line=8):
        if low:wipe(p,cx-r,cy-r,cx+r,cy+r) if r>1000 else None;p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=line),TONER);return
        p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),col,1.)
    disc(1060,(96,58,34));disc(1000,(206,160,74))
    if not low:
        n=2120;yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-n/2;d=np.hypot(xx,yy);a=np.arctan2(yy,xx);m=np.where(d<1000,1+.2*np.cos(a+2.3)+.08*np.cos(5*a),np.where(d<1060,1+.22*np.cos(a+2.3)+.05*streak(n,n,8),1));tone(p,m.astype(np.float32),cx-n//2,cy-n//2)
    disc(930,(242,234,212));p.draw(lambda d:d.ellipse((cx-900,cy-900,cx+900,cy+900),outline=255,width=5),INK);p.draw(lambda d:d.ellipse((cx-630,cy-630,cx+630,cy+630),outline=255,width=10),INK)
    for i in range(60):
        a=i*np.pi/30;q=860 if i%5==0 else 882;p.lines([(cx+900*np.sin(a),cy-900*np.cos(a),cx+q*np.sin(a),cy-q*np.cos(a))],INK,12 if i%5==0 else 5)
    for i,t in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):
        a=i*np.pi/6;p.text(cx+752*np.sin(a),cy-752*np.cos(a),t,'PlayfairSC-Black',150,INK,'mm',rot=-i*30)
    p.cut(S('crew'),face((.33,.37,.86),1),1236,1236,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.18)
    # smashed from the rim, never across the picture
    r=np.random.default_rng(4);hx,hy=cx+700,cy+560
    for k in range(11):
        a=r.uniform(-2.9,1.6);P=[(hx,hy)]
        for j in range(5):
            s=r.uniform(40,84);a+=r.normal(0,.3);P.append((P[-1][0]+s*np.cos(a),P[-1][1]+s*np.sin(a)))
            if np.hypot(P[-1][0]-cx,P[-1][1]-cy)<655 or np.hypot(P[-1][0]-cx,P[-1][1]-cy)>925:P.pop();break
        if len(P)>1:path(p,P,(60,54,46),5)
    poly(p,[(hx-52,hy-30),(hx+6,hy-60),(hx+54,hy-10),(hx+30,hy+46),(hx-34,hy+40)],(40,26,18),1.,6)
    p.text(2250,2380,CREDIT,'CourierPrime-Regular',20,p.on((214,190,150)),'rs')
    p.text(1240,2640,'No ticking','PirataOne',330,p.on((246,222,150)),'ms',2000);p.text(1240,2800,'BEYOND THIS POINT','IMFellSC',130,p.on((246,222,150)),'ms',1700)
    p.lines([(700,2862,1780,2862)],p.on(GOLD),5)
    for i,t in enumerate(('Watches off, please. The captain can hear them.','Crocodiles use the other door.')):p.text(1240,2990+i*124,t,'IMFell',96,p.on((244,234,212)),'ms',2100)
    p.text(1240,3340,'Hook tonight, with dinner','PirataOne',130,p.on((246,222,150)),'ms',2000)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (150,178,196),7103,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    if not low:tone(p,(1+.03*streak(3508,2480,5,4,40)).astype(np.float32))
    def panel(x0,y0,x1,y1):
        if low:p.box(x0,y0,x1,y1,(120,120,120),3);return
        p.draw(lambda d:d.rectangle((x0,y0,x1,y1),outline=255,width=22),(92,118,136),.8,6);p.lines([(x0+16,y1,x1,y1),(x1,y0+16,x1,y1)],(206,224,234),9)
    panel(110,110,2370,2360);panel(110,2500,2370,3400)
    # the scratch he left on the way out
    for k,(o,w) in enumerate(((0,20),(44,13))):
        t=np.linspace(0,1,40);X=40+2400*t;Y=3290+o-70*np.sin(t*5)-260*t
        if low:path(p,list(zip(X,Y)),TONER,6)
        else:p.draw(lambda d:d.line(list(zip(X,Y)),fill=255,width=w+12),(84,104,118),.7,4);p.draw(lambda d:d.line(list(zip(X,Y)),fill=255,width=w),(226,206,168),1.,1.4)
    red=(196,30,34)
    def note(q):
        if not q.low:
            yy,xx=np.mgrid[0:q.H,0:q.W].astype(np.float32);e=np.minimum.reduce([xx,yy,q.W-xx,q.H-yy]);tone(q,(1-.34*np.exp(-e/70)+.03*noise(q.H,q.W,160,9)).astype(np.float32))
        H=lambda x,y,t,s,w=None,a='l':q.text(x,y,t,'Tangerine',s,INK,a+'s',w)
        H(190,640,'Dear Peter,',260);H(190,920,'your presence is required',250,1420);H(190,1180,'at the request of',250);H(190,1440,'your children.',260)
        H(1620,1760,'Kindest personal regards,',180,1200,'r');H(1620,2010,'Jas. Hook, Captain',290,1250,'r')
    p.slip(1150,1420,1800,2230,-1.3,(238,222,182),note,7107,True)
    def pen(x,y,t,s=104,r=-2,w=None,a='l'):p.hand(x,y,t,'ReenieBeanie',s,red,r,int(x+y)%97,w,a)
    sketch(p,ring(985,1190,300,104,0,360,40),red,8,3,True);pen(1450,985,'define presence',118,-3,560)
    sketch(p,[(1270,1140),(1440,1000)],red,7,4)
    sketch(p,[(730,1800),(1290,1786)],red,9,6);pen(1390,1680,'two of them.',124,-2,560);pen(1390,1790,'see exhibit A',124,-2,560)
    pen(310,1905,'kindest?? you took my kids',124,-1,640)
    pen(310,2440,'no date, no address.  P. Banning, attorney',124,-1.4,880)
    # the dagger
    bx,by=1180,300
    if not low:p.draw(lambda d:d.line([(bx+20,by+30),(bx+250,by+250)],fill=255,width=70),(20,20,24),.4,16)
    poly(p,[(bx-46,by+40),(bx+46,by+40),(bx+34,by+190),(bx,by+262),(bx-34,by+190)],(206,212,218),1.,6);poly(p,[(bx,by+40),(bx+46,by+40),(bx+34,by+190),(bx,by+262)],(146,154,164),1.,4)
    poly(p,[(bx-150,by+10),(bx-120,by-26),(bx+120,by-26),(bx+150,by+10),(bx+110,by+44),(bx-110,by+44)],(206,160,70),1.,6)
    p.block(bx-40,by-250,bx+40,by-24,(66,30,24),18,1.,6);[p.lines([(bx-38,by-232+i*34,bx+38,by-212+i*34)],p.on((206,160,70)),8) for i in range(6)]
    if low:pass
    else:p.draw(lambda d:d.ellipse((bx-56,by-300,bx+56,by-216),fill=255),(206,160,70),1.);p.draw(lambda d:d.ellipse((bx-30,by-286,bx+6,by-256),fill=255),(250,226,160),.9,4)
    p.photo(S('family'),(.13,0,.95,1),980,680,1720,2870,2.5,1.05,border=26,tapes=((-.9,-.95,34),(.9,-.95,-34)))
    p.hand(560,2780,'exhibit A','ReenieBeanie',170,red if not low else TONER,-3,5,None,'m');p.hand(560,2910,'1 Jack, 1 Maggie','ReenieBeanie',120,red if not low else TONER,-3,6,760,'m');p.hand(560,3020,'want both back by bedtime','ReenieBeanie',120,red if not low else TONER,-3,7,860,'m')
    p.text(1240,3462,"HOOK, WITH DINNER. THE CAPTAIN'S NOTE, AS FOUND ON THE NURSERY DOOR",'IMFellSC',50,p.on((30,50,64)),'ms',2200)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F);wood(p,0,0,CW,F,stock(k),3,False,k+2,.05)
    # the pouch
    L=(150,98,58);t=np.linspace(0,1,30);P=[(590,150),(560,210),(540,320),(560,450),(620,520),(1040,520),(1110,450),(1126,320),(1106,210),(1070,150)]
    if not p.low:p.draw(lambda d:d.polygon([(x+12,y+14) for x,y in P],fill=255),(50,30,14),.5,9)
    P=curve(P+[(830,160)],10,True);poly(p,P,L,1.,7);puff(p,P,.55,.03,9)
    R=[(600,156)]+curve([(600,156),(570,90),(600,40),(650,70),(694,34),(742,66),(790,30),(836,64),(884,32),(930,68),(978,36),(1030,66),(1076,44),(1100,92),(1066,156)])+[(1066,156)];poly(p,R,tuple(int(v*1.06) for v in L),1.,6);puff(p,R,.5,.03,4)
    if not p.low:[p.draw(lambda d:d.line([(a,150),(b,76)],fill=255,width=9),(84,50,26),.6,4) for a,b in((650,632),(716,706),(780,776),(850,852),(916,924),(984,996),(1032,1052))]
    path(p,[(582,150),(830,166),(1078,150)],p.on((236,214,160)),12);path(p,[(830,166),(800,214),(812,232)],p.on((236,214,160)),8);path(p,[(830,166),(868,210),(858,234)],p.on((236,214,160)),8)
    p.block(592,246,1076,384,(250,242,222),8,1.,5);p.lines([(604+i*32,256,620+i*32,256) for i in range(15)]+[(604+i*32,374,620+i*32,374) for i in range(15)],p.on((150,98,58),(120,120,120)),3)
    p.text(834,448,c['n'].upper(),'IMFellSC',54,p.on((250,234,196)),'ms',460);p.text(834,496,'HAPPY THOUGHTS. DO NOT LOSE','IMFellSC',28,p.on((250,234,196)),'ms',440)
    # the big one, with a face in it
    x,y,r=284,262,212
    if not p.low:p.draw(lambda d:d.ellipse((x-r+14,y-r+22,x+r+20,y+r+26),fill=255),(50,30,14),.5,12)
    p.cut(S(c['st']),crop(c,1),2*r,2*r,x,y,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06))
    if not p.low:
        n=2*r+20;yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-n/2;d=np.hypot(xx,yy)/r;tone(p,np.where(d<1,1-.55*np.clip((d-.84)/.16,0,1)**1.5,1).astype(np.float32),x-n//2,y-n//2)
        p.draw(lambda d:d.arc((x-r+12,y-r+12,x+r-12,y+r-12),205,250,fill=255,width=12),(255,255,255),.8,3)
    else:p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=7),TONER)
    for i,(a,b,z) in enumerate(((504,486,36),(60,484,40),(520,60,26))):ball(p,a,b,z,MARB[(k+i+1)%6])
    p.text(470,F-10,SHORT,'CourierPrime-Regular',12,p.on((70,44,20)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(250,242,222),0,1.,0);p.block(0,0,CW,118,(110,66,38),0,1.,5);p.text(60,88,'A happy thought','PirataOne',84,p.on((246,222,150)),'ls',680);p.text(CW-60,84,c['n'],'IMFellSC',48,p.on(PARCH),'rs',380);job(p,c,60,160,1060,60,'IMFell',lead=1.2);p.text(60,506,'Keep it in the bag. Tell nobody.','IMFell',48,p.on(RED),'ls',1060)
def card(p,n):
    c1=(RED,SEA)[n];c2=(SEA,RED)[n]
    p.text(90,240,'Imaginary feast','PirataOne',150,c1,'ls',1480)
    p.text(90,360,'EAT IT, DESCRIBE IT, GUESS IT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Think of a food in secret. Pretend to eat it from an empty plate, then describe how it tastes, smells and feels without ever saying its name. The first person to guess it scores, and so do you. Nobody gets it in a minute and nobody scores.','IMFell',48,1480,INK,1.28)
    p.text(90,840,'POINTS','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Player '+str(i+1),'IMFell',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,140,110),2)
    p.text(90,1450,'BEST PRETEND BITE','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SKULLS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,140,110),2)
        for q in range(5):skull(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score walks the plank to the sink.','IMFell',44,INK,'ls',1480)
GOO=((232,60,120),(70,180,80),(250,190,40),(60,150,220),(150,80,200),(240,120,40))
def invite(k):
    p=Page(IW,IH,(150,104,64),7140+k,tex='Paper006',amt=.7);p.CREDIT=SHORT;c=CAST[k];wood(p,0,0,IW,IH,(152,106,66),5,False,k+1,.07)
    for i,(x,y,r) in enumerate(((150,250,190),(930,330,210),(110,960,200),(980,1010,180),(540,1060,170),(70,1780,180),(1010,1760,190))):splat(p,x,y,r,GOO[(i+k)%6],k*10+i+1)
    x,y,r=540,720,370
    p.draw(lambda d:d.ellipse((x-r+10,y-r+30,x+r+24,y+r+44),fill=255),(40,22,10),.55,18);p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),fill=255),(196,142,86),1.)
    n=2*r;yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-r;d=np.hypot(xx,yy);tone(p,np.where(d<r,1+.05*np.sin(d/5)+.12*np.cos(np.arctan2(yy,xx)+2.3),1).astype(np.float32),x-r,y-r)
    p.draw(lambda d:d.ellipse((x-312,y-312,x+312,y+312),fill=255),(120,76,40),1.);p.cut(S(c['st']),crop(c,1,True),600,600,x,y,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06))
    p.text(548,286,'Bangarang!','PirataOne',250,(40,20,10),'ms',960,rot=3);p.text(540,278,'Bangarang!','PirataOne',250,(255,240,180),'ms',960,rot=3)
    def note(q):
        q.text(450,76,'The food is only there if you imagine it','IMFell',50,RED,'ms',800);q.lines([(90,206,810,206)],INK,3)
        for y,s in((360,'HOST'),(474,'WHEN')):q.text(70,y,s,'IMFellSC',48,INK,'ls',200);q.lines([(250,y+26,830,y+26)],INK,3)
        q.text(450,596,'Hook, with dinner. Some of it will be thrown','IMFell',46,INK,'ms',800)
    p.slip(540,1460,900,640,0,(246,234,202),note,7150+k,True)
    return p
TABLE=(20,44,50);ORDER="rainbow fruit|rainbow dips|sprinkle toast|roast chicken|beef stew|crocodile cake|pixie lemonade"
META={'host':'the captain of a pirate ship moored off Neverland','door':('Door sign: no ticking','A big ship\'s clock with its glass smashed and Captain Hook laughing in the dial. No ticking beyond this point'),'show':("The captain's note",'The note left on the nursery door, pinned by a dagger and marked up in red by a lawyer who wants his children back'),'place':('Bag of marbles place cards','Six leather pouches with a big glass marble holding the photo, and a happy thought on the back'),'game':('Imaginary feast','Pretend to eat a secret food from an empty plate and describe it until someone guesses, then rate the real food in skulls'),'whole':"The Hook kit laid out flat: a stopped clock door sign, the captain's note with its dagger, bag of marbles place cards, an imaginary feast game card and a food fight invite",'inside':["A smashed ship's clock for the door","The captain's note, pinned and marked up",'A bag of marbles and a happy thought for each guest','An imaginary feast card for the table',"A food fight for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
