"""Three Amigos! (1986). Three silent film stars mistake a real call for help from a Mexican village for a booking, and ride down to put on a show.
Showpiece: Carmen's telegram, cut down by the clerk from the version that made sense to the version she could pay for. Door: a silent film title card on its strip of film. Place: a black charro jacket with silver braid. Game: silent picture. Invite: cut paper fiesta bunting."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Three Amigos! (1986)";KEY='three-amigos-1986';PRE='amg'
STILLS={'riders':(5,),'stairs':(2,),'carmen':(8,),'town':(4,),'lucky':(7,)
}
CREDIT="Three Amigos! (1986), Orion Pictures. Still via TMDB.";SHORT='Three Amigos! (1986). Still via TMDB.'
INK=(34,28,24);RED=(196,36,40);SILVER=(176,176,180);SAND=(236,214,170);TEAL=(30,120,124);PINK=(222,70,130);CREAM=(250,244,228)
S=lambda i:f'amg-{i}'
CAST=[dict(n='Lucky Day',st='riders',f=(.5,.31,.6),job='You are the leader. Make a big speech before anyone eats.'),
 dict(n='Dusty Bottoms',st='stairs',f=(.28,.56,.56),job='You love a song. Start one up when the dessert comes out.'),
 dict(n='Ned Nederlander',st='riders',f=(.78,.33,.56),job='You are the fastest draw in the room. Be first to pass every plate.'),
 dict(n='Carmen',st='carmen',f=(.46,.32,.62),g=1.2,job='You sent for help and got a show. Keep the night on track, no matter what.'),
 dict(n='The Amigos, Riding In',st='riders',f=(.5,.5,1.),box=(0,0,1,1),job='You are three riders at once. Make the sound of hooves when food arrives.'),
 dict(n='The Village',st='town',f=(.5,.46,.92),job='You are the whole town of Santo Poco. Cheer for every person who sits down.')]
BLK=(26,24,28);SIL=(206,208,212)
stock=lambda k:BLK
NAME=dict(x=610,y=336,w=460,s=118)
GSTOCK=[CREAM,(244,232,210)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1268,w=600,s=108,f='felt',rot=-1,col=[34,28,24],a='m'),host=dict(x=430,y=1412,w=400,s=88),day=dict(x=430,y=1512,w=280,s=88),time=dict(x=735,y=1512,w=130,s=88))
def hat(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.ellipse((x-26*s,y,x+26*s,y+12*s),outline=255,width=3),d.chord((x-12*s,y-22*s,x+12*s,y+14*s),180,360,outline=255,width=3)),col,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (22,21,22),7501,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    W=p.on((236,232,222))
    for x in(40,2240):                                  # the edge of the film
        for y in range(36,3508,230):
            p.draw(lambda d:d.rounded_rectangle((x,y,x+200,y+130),26,fill=0 if low else 255,outline=255,width=6),W,1.)
    if not low:
        yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);q=(xx>290)&(xx<2190);g=1.9-1.1*(((xx-1240)/1100)**2+((yy-1754)/1900)**2);tone(p,np.where(q,np.maximum(g,.6)+.06*noise(3508,2480,300,4),1).astype(np.float32))
    p.lines([(284,0,284,3508),(2196,0,2196,3508)],W,7)
    p.box(360,230,2120,3278,W,12);p.box(396,266,2084,3242,W,4)
    for sx,sy in((1,1),(-1,1)):           # corner scrolls
        cx,cy=(470 if sx>0 else 2010),(340 if sy>0 else 3168)
        for a0,(u,v) in enumerate(((150,20),(20,150))):
            t=np.linspace(0,4.6*np.pi,120);r=92*(1-t/t[-1])+4;P=[(cx+sx*(u+k*(1 if not a0 else 1)),cy+sy*(v+j)) for k,j in zip(r*np.cos(t) if not a0 else r*np.sin(t),r*np.sin(t) if not a0 else r*np.cos(t))];path(p,P,W,8)
    p.photo(S('riders'),(0,0,1,1),1500,860,1240,1000,0,1.14,border=16,sat=0.,credit=True)
    p.text(1240,1680,'Gentlemen,','IMFell',230,W,'ms',1560);p.text(1240,1950,'kindly keep','IMFell',290,W,'ms',1560);p.text(1240,2230,'your hats on','IMFell',290,W,'ms',1560)
    star_=lambda x,y,r:p.draw(lambda d:star(d,x,y,r,8,.2),W,1.)
    for x,r in((1000,26),(1240,46),(1480,26)):star_(x,2370,r)
    p.text(1240,2540,'They are bigger than the picture.','IMFell',104,W,'ms',1560);p.text(1240,2680,'That is rather the point.','IMFell',104,W,'ms',1560)
    p.lines([(700,2780,1780,2780)],W,5);p.text(1240,2950,'THREE AMIGOS! TONIGHT','Rye',130,W,'ms',1500);p.text(1240,3090,'WITH DINNER, AND SOUND','Rye',88,W,'ms',1500)
    if not low:                                          # years of being run through a projector
        r=np.random.default_rng(3);p.draw(lambda d:[d.line([(x,y),(x+r.normal(0,5),y+h)],fill=int(r.uniform(60,190)),width=int(r.integers(1,4))) for x,y,h in [(r.uniform(290,2190),r.uniform(1480,3200),r.uniform(90,900)) for _ in range(26)]],(240,238,230),.5)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (150,98,62),7503,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    wood(p,0,0,2480,3508,(150,100,62),6,True,11,.07)
    bl=p.on((30,44,120));rd_=p.on((190,26,30))
    def form(q):
        ink=(120,40,30);q.text(1130,170,'TELEGRAPH OFFICE','Rye',150,ink,'ms',1800);q.text(1130,262,'WRITE CLEARLY. WE CHARGE BY THE WORD','Oswald',66,ink,'ms',1700,wt=600);q.box(40,40,q.W-40,q.H-40,ink,6);q.lines([(90,310,q.W-90,310)],ink,6)
        q.text(100,410,'TO','Oswald',58,ink,'ls',wt=600);q.hand(230,414,'the Three Amigos, Hollywood','ReenieBeanie',150,bl,-.5,2,1500)
        L=(('You are very great',1,'and so brave',0),('and so very handsome, all three.',0,'',0),('100,000 pesos',1,'is all we have, it is yours',0),('if you',0,'come to Santo Poco',1),('and',0,'put on show',1,'of strength.',0),('Please, please',0,'stop',1,'that wicked, thieving,',0),('horrible man,',0,'the infamous El Guapo',1),('before he comes back.  Carmen',0,'',0))
        for i,r in enumerate(L):
            y=590+i*176;q.lines([(100,y+34,q.W-100,y+34)],(206,178,150),3);x=130
            for j in range(0,len(r),2):
                t,k=r[j],r[j+1]
                if not t:continue
                z=136;f=ft('ReenieBeanie',z);w=f.getlength(t)*1.05;q.hand(x,y,t,'ReenieBeanie',z,bl,-.4,i*7+j)
                if k:path(q,[(x-6,y+24),(x+w+4,y+18)],rd_,8)
                else:sketch(q,[(x-10,y-30),(x+w*.35,y-44),(x+w*.7,y-30),(x+w+8,y-42)],rd_,9,i*5+j,amp=5)
                x+=w+44
        q.lines([(100,2030,q.W-100,2030)],ink,6)
        for i,(a,b,c) in enumerate((('THE WHOLE THING','23 pesos',0),('THE UNDERLINED BITS','10 pesos',1),('SHE HAS','10 pesos',1))):y=2140+i*104;q.text(110,y,a,'Oswald',66,ink,'ls',760,wt=600);q.hand(840,y+4,b,'ReenieBeanie',136,rd_ if c else bl,-1,i,520);q.lines([(110,y+30,1300,y+30)],(206,178,150),3)
    p.slip(1240,1320,2260,2430,-.6,(248,236,206),form,7507)
    def sent(q):
        q.text(70,120,'AS SENT','Rye',86,(120,40,30),'ls',620);q.lines([(70,150,q.W-70,150)],(120,40,30),5)
        for i,t in enumerate(('YOU ARE VERY GREAT','100,000 PESOS','COME TO SANTO POCO PUT ON SHOW','STOP THE INFAMOUS EL GUAPO')):
            y=250+i*130
            q.block(60,y-76,80+width(t,'CourierPrime-Bold',shrink(t,'CourierPrime-Bold',78,q.W-170))+24,y+26,(252,248,236),0,1.,2);q.text(80,y,t,'CourierPrime-Bold',78,INK,'ls',q.W-170)
    p.slip(900,2990,1560,720,1.2,(240,214,140),sent,7509)
    p.photo(S('riders'),face((.5,.44,.88),660/560),660,560,2020,3010,3,1.05,border=22,tapes=((-.96,-1,34),(.96,-1,-34)))
    p.stamp('SOUNDS LIKE A BOOKING',1880,2400,-4,76,(190,26,30))
    p.text(2410,3474,'Three Amigos!, with dinner','Rye',46,p.on((250,230,190)),'rs')
    return p.out('show-black' if low else 'show')
def braid(p,x,y,r,a=0,flip=1,w=7,turns=1.6):
    """one curl of silver braid"""
    t=np.linspace(0,turns*2*np.pi,70);q=r*(1-t/t[-1]*.86);P=[(x+u*np.cos(a)-flip*v*np.sin(a),y+u*np.sin(a)+flip*v*np.cos(a)) for u,v in zip(q*np.cos(t)-r,q*np.sin(t))]
    if not p.low:p.draw(lambda d:d.line([(m+2,n+3) for m,n in P],fill=255,width=w+3),(0,0,0),.6,2)
    path(p,P,p.on(SIL),w)
def front(p,k,c):
    if not p.low:tone(p,(1+.10*noise(F,CW,2.2,k+1)+.16*noise(F,CW,140,k+4)).astype(np.float32))
    else:p.box(4,4,CW-4,F-4,TONER,5)
    # braid up the edges
    for i in range(7):
        for x,f in((512,1),(1150,1)):braid(p,x,58+i*72,26,np.pi/2*(1 if i%2 else -1)+np.pi/2,1,6,1.3)
    for i in range(8):braid(p,610+i*72,66,24,np.pi/2+(0 if i%2 else np.pi),1,6,1.3)
    for x in(548,):
        for y in(150,250,350):p.draw(lambda d:star(d,x,y,18,8,.3),p.on(SIL),1.)
    wipe(p,30,40,472,F-34);p.block(36,40,472,F-34,SIL,10,1.,6)
    if not p.low:shade(p,36,40,472,F-34,.28)
    p.bleed(S(c['st']),crop(c,404/439),52,56,404,439,c.get('g',1.06),credit=False)
    p.block(584,180,1106,372,(250,246,234),8,1.,6)
    p.text(845,160,c['n'].upper(),'Rye',46,p.on(SIL),'ms',500)
    # the red sash
    P=[(500,410)]+[(500+70*i,410+6*np.sin(i*1.1)) for i in range(1,11)]+[(CW,504)]+[(CW-70*i,504+6*np.sin(i*.9)) for i in range(1,10)]+[(500,500)];poly(p,P,RED,1.,6)
    if not p.low:m,a,b=inside(p,P,2);h,w=m.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);tone(p,(1+.16*m*np.sin(yy*.42+2*np.sin(xx/120))).astype(np.float32),a,b)
    p.text(845,478,'HAT SOLD SEPARATELY','Rye',36,p.on((255,240,220)),'ms',520);p.text(CW-30,F-12,SHORT,'CourierPrime-Regular',12,p.on((150,150,156)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,118,RED,0,1.,5);p.text(60,84,'Stage directions','Rye',62,p.on(CREAM),'ls',640);p.text(CW-60,80,c['n'],'Oswald',46,p.on(CREAM),'rs',440,wt=600);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,504,'Not in the script. Tell nobody.','Rye',42,p.on(RED),'ls',1060)
def card(p,n):
    c1=(RED,TEAL)[n];c2=(TEAL,RED)[n]
    p.text(90,240,'Silent picture','Rye',120,c1,'ls',1480)
    p.text(90,360,'ACT THE SCENE. NO WORDS. THE TABLE GUESSES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the star. Pick a scene from the list in secret and act it like an old silent film: big faces, big arms, no sound at all. The first person to guess the scene scores, and so do you. Nobody gets it in a minute and nobody scores.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['A cowboy whose horse will not move','Someone tied to the train tracks','A bank robber who trips on the way out','A rider who falls asleep in the saddle','A singer who forgets the words','A shootout where nobody can aim']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'HATS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,140,120),2)
        for q in range(5):hat(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes. In costume.','BarlowCondensed-Medium',44,INK,'ls',1480)
TIS=((222,60,130),(30,140,150),(244,160,30),(120,70,170),(214,50,44),(60,150,70))
def invite(k):
    bg=(238,206,150);p=Page(IW,IH,bg,7540+k,tex='Paper006',amt=.9);p.CREDIT=SHORT;c=CAST[k];col=TIS[k];bgd=(226,190,132)
    x0,x1,y0,y1=70,1010,130,1770;n=9;w=(x1-x0)/n
    P=[(x0,y0),(x1,y0),(x1,y1)]
    for i in range(n):P+=[(x1-i*w-w/2+w/2*np.cos(t),y1+70*np.sin(t)) for t in np.linspace(0,np.pi,12)]
    p.draw(lambda d:d.polygon([(a+14,b+22) for a,b in P],fill=255),(110,70,30),.45,14);poly(p,P,col,1.)
    m,a,b=inside(p,P,1);tone(p,(1+.05*m*streak(*m.shape,k+2,4,30)).astype(np.float32),a,b)
    p.lines([(0,112,IW,112)],(120,80,40),8);p.block(x0,112,x1,150,tuple(int(v*.84) for v in col),0,1.)
    H=[]                                                # the holes
    def dia(x,y,a,b):H.append([(x,y-b),(x+a,y),(x,y+b),(x-a,y)])
    def pet(x,y,r,q=8):
        for i in range(q):t=i*2*np.pi/q;H.append([(x+r*.62*np.cos(t)+r*.34*np.cos(u)*np.cos(t)-r*.15*np.sin(u)*np.sin(t),y+r*.62*np.sin(t)+r*.34*np.cos(u)*np.sin(t)+r*.15*np.sin(u)*np.cos(t)) for u in np.linspace(0,6.2,14)])
        H.append(ring(x,y,r*.16,n=16))
    for i in range(n):dia(x0+(i+.5)*w,1754,18,34);H.append(ring(x0+(i+.5)*w,1812,12,n=14))
    for i in range(18):y=260+i*80;dia(112,y,16,26);dia(968,y,16,26)
    for i in range(10):dia(180+i*80,190,24,16)
    for x in(190,890):pet(x,310,70)
    for i in range(9):dia(200+i*85,1670,26,18)
    p.draw(lambda d:[d.polygon([(a+3,b+4) for a,b in h],fill=255) for h in H],(110,70,30),.5,3);p.draw(lambda d:[d.polygon(h,fill=255) for h in H],bgd,1.)
    p.text(540,372,'FIESTA','Rye',170,(255,248,226),'ms',560)
    p.photo(S(c['st']),crop(c,720/560,True),720,560,540,730,(1.5,-1.5,1,-1,1.5,-1)[k],c.get('g',1.06),border=18)
    def note(q):
        q.text(q.W//2,80,'Santo Poco is expecting','Oswald',54,RED,'ms',680,wt=600);q.lines([(60,240,q.W-60,240)],INK,3)
        for y,s in((342,'HOST'),(442,'WHEN')):q.text(50,y,s,'Rye',40,INK,'ls',200);q.lines([(260,y+40,q.W-40,y+40)],INK,3)
        q.text(q.W//2,556,'Three Amigos!, with dinner. Big hats','Oswald',44,INK,'ms',680,wt=500)
    p.slip(540,1340,760,590,0,(252,246,230),note,7550+k)
    return p
TABLE=(60,40,30);ORDER="tostadas|grilled corn|salsa|birthday tacos|enchiladas|churros|lime coolers"
META={'host':'a brave young woman from a small Mexican village','door':('Door sign: keep your hats on','A silent film title card on a strip of film, with the three amigos singing on horseback in black and white'),'show':("Carmen's telegram","The draft that made sense, crossed out by the clerk down to what ten pesos buys, and the version that arrived"),'place':('Charro jacket place cards','Six black jackets with silver braid and a red sash, a photo in a silver frame, and stage directions on the back'),'game':('Silent picture','Act out a silent film scene with no words until someone guesses, then hats for the food'),'whole':"The Three Amigos! kit laid out flat: a silent film door sign, Carmen's crossed out telegram, charro jacket place cards, a silent picture game card and a cut paper fiesta invite",'inside':['A silent film title card for the door',"Carmen's telegram, before and after",'A charro jacket and stage directions for each guest','A silent picture card for the table',"Cut paper fiesta bunting for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
