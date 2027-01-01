"""Short Circuit (1986). A military robot is struck by lightning, comes alive, and goes on the run with a kind woman who runs a lunch truck.
Showpiece: the soup blot, where Number 5 stops listing ingredients and starts seeing butterflies. Door: the quilted steel side of the lunch truck. Place: an encyclopaedia, read in seconds. Game: robot moves. Invite: a punch card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Short Circuit (1986)";KEY='short-circuit-1986';PRE='scc'
STILLS={'five':(3,),'steph':(8,),'bandana':(6,),'dance':(1,),'laser':(4,)
}
CREDIT="Short Circuit (1986), TriStar Pictures. Still via TMDB.";SHORT='Short Circuit (1986). Still via TMDB.'
INK=(30,32,36);STEEL=(150,158,166);ORANGE=(232,120,40);GREEN=(40,150,90);PAPER=(248,248,240);STRIPE=(222,236,222)
S=lambda i:f'scc-{i}'
CAST=[dict(n='Number 5',st='five',f=(.35,.3,.56),job='You want to read everything. Read the label on every bottle on the table out loud.'),
 dict(n='Stephanie',st='steph',f=(.26,.3,.58),job='You take in every stray. Make sure nobody at the table goes without seconds.'),
 dict(n='Number 5, Undercover',st='bandana',f=(.76,.48,.96),job='You are in disguise and not fooling anyone. Wear your napkin as a bandana.'),
 dict(n='Lunch Truck Crew',st='five',f=(.6,.5,1.),box=(.1,0,.98,1),job='You run the lunch truck. Take everyone\'s drink order before the food comes.'),
 dict(n='The Dance',st='dance',f=(.62,.42,.84),job='You love an old movie on TV. Teach the table one dance move after dinner.'),
 dict(n='The Laser',st='laser',f=(.42,.28,.56),job='You are very good at pointing. Point, with one straight arm, at the best thing on the table.')]
CL=((140,34,40),(34,74,66),(36,52,104),(112,62,30),(84,40,96),(40,44,50))
stock=lambda k:CL[k]
NAME=dict(x=640,y=352,w=430,s=116)
GSTOCK=[PAPER,(238,242,246)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=560,y=1196,w=700,s=112,f='felt',rot=-1,col=[30,32,36],a='m'),host=dict(x=420,y=1356,w=500,s=92),day=dict(x=420,y=1470,w=310,s=92),time=dict(x=770,y=1470,w=160,s=92))
def bolt(p,x,y,s=1.,col=INK):
    p.draw(lambda d:d.polygon([(x+4*s,y-22*s),(x-12*s,y+2*s),(x,y+2*s),(x-6*s,y+22*s),(x+12*s,y-4*s),(x,y-4*s)],outline=255,width=3),col,1.)
def quilt(p,x0,y0,x1,y1,s=150):
    """padded steel, stitched in diamonds"""
    if p.low:
        L=[]
        for q in range(int(x0-(y1-y0)),int(x1),s*2):L+=[(q,y0,q+(y1-y0),y1),(q+(y1-y0),y0,q,y1)]
        p.draw(lambda d:[d.line(l,fill=255,width=3) for l in L],(150,150,150));return
    h,w=int(y1-y0),int(x1-x0);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u=(xx+yy)/(2*s);v=(xx-yy)/(2*s);a=np.abs(u-np.round(u+.5)+.5)*2;b=np.abs(v-np.round(v+.5)+.5)*2
    fu,fv=u-np.floor(u),v-np.floor(v);d=np.minimum.reduce([fu,1-fu,fv,1-fv]);m=.62+.62*np.clip(d*3.2,0,1)**.7;m=.5*m+.46;m+=.14*np.exp(-(((fu-.33)/.16)**2+((fv-.62)/.2)**2))-.20*np.clip(fu+(1-fv)-1.05,0,1);m*=1+.10*np.sin(yy/420)+.02*streak(h,w,5,3,30,False);tone(p,m.astype(np.float32),x0,y0)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (182,190,198),7601,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT;quilt(p,0,0,2480,3508)
    x0,y0,x1,y1=250,760,2230,2010
    if not low:p.draw(lambda d:d.rectangle((x0-50,y0-20,x1+70,y1+110),fill=255),(20,24,30),.5,26)
    wipe(p,x0-60,y0-60,x1+60,y1+60);p.block(x0-60,y0-60,x1+60,y1+60,(214,220,226),20,1.)
    p.bleed(S('five'),(.04,0,.99,1),x0,y0,x1-x0,y1-y0,1.1);p.box(x0,y0,x1,y1,(40,46,52),8)
    # the counter
    wipe(p,x0-130,y1+30,x1+130,y1+150);p.block(x0-130,y1+30,x1+130,y1+150,(206,212,218),14,1.)
    if not low:shade(p,x0-130,y1+30,x1+130,y1+150,.5)
    # awning
    n=13;w=2240/n
    if not low:p.draw(lambda d:d.rectangle((140,500,2380,800),fill=255),(10,14,20),.5,22)
    for i in range(n):
        a=120+i*w;P=[(a+(i-n/2)*-6+20,330),(a+w+(i+1-n/2)*-6+20,330),(a+w,690)]+[(a+w/2+w/2*np.cos(t),690+74*np.sin(t)) for t in np.linspace(0,np.pi,14)]+[(a,690)];wipe(p,a,330,a+w,764);poly(p,P,((232,110,40),(252,246,232))[i%2],1.,6)
        if not low:puff(p,P,.25,.01,i)
    wipe(p,170,90,2310,300);p.block(170,90,2310,300,(34,38,44),30,1.,8);p.text(1240,248,"STEPHANIE'S LUNCH TRUCK",'Righteous',150,p.on((255,214,110)),'ms',2040)
    wipe(p,170,2290,2310,3390);p.block(170,2290,2310,3390,(34,38,44),40,1.,10)
    if not low:p.box(200,2320,2280,3360,(232,110,40),8,28)
    p.text(1240,2640,'"No disassemble!"','Righteous',270,p.on((255,214,110)),'ms',1960)
    for i,t in enumerate(('Please do not take the robot apart.','Please do not take the salads apart either.')):p.text(1240,2830+i*124,t,'BarlowCondensed-Medium',104,p.on(PAPER),'ms',1900)
    p.lines([(560,3030,1920,3030)],p.on((232,110,40)),6);p.text(1240,3200,'SHORT CIRCUIT TONIGHT, WITH DINNER','Righteous',108,p.on(PAPER),'ms',1900);p.text(1240,3310,'Input welcome','Righteous',72,p.on((255,214,110)),'ms',1900)
    return p.out('door-black' if low else 'door')
def blot(w,h,seed=3):
    """soup on folded paper: both sides the same. Gives how thick it lies, 0 to 1"""
    hw=w//2;yy,xx=np.mgrid[0:h,0:hw].astype(np.float32);u=(hw-xx)/hw;v=(yy-h/2)/(h/2);f=np.full((h,hw),-9.,np.float32)
    def lobe(cx,cy,rx,ry,a=0):c,s=np.cos(a),np.sin(a);X,Y=u-cx,(v-cy);return 1-((X*c+Y*s)/rx)**2-((-X*s+Y*c)/ry)**2
    for q in((.42,-.38,.44,.40,-.55),(.36,.34,.32,.34,.6),(.0,-.02,.10,.72,0),(.70,-.58,.22,.24,-.4),(.20,.0,.25,.2,0),(.05,-.66,.09,.2,.5),(.52,.66,.12,.2,.8)):f=np.maximum(f,lobe(*q))
    f+=.30*noise(h,hw,90,seed)+.16*noise(h,hw,30,seed+1)+.06*noise(h,hw,11,seed+2);f=blur(f,3);return np.hstack([f,f[:,::-1]])
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (250,246,234),7603,low,tex='Paper001',amt=.6);p.CREDIT=CREDIT
    mono='ShareTechMono';w,h=1900,1560;x0,y0=290,620;f=blot(w,h);m=np.clip(f*9+.5,0,1)
    if low:e=np.clip(1-np.abs(f*26),0,1);p.paint(e.astype(np.float32),TONER,1.,x0,y0,False);p.paint((m*.16).astype(np.float32),TONER,1.,x0,y0,False)
    else:
        r=np.random.default_rng(6);edge=np.exp(-(f/.10)**2)*(f>-.02);p.paint(blur(m.astype(np.float32),16)*.22,(230,150,80),1.,x0,y0,False);p.paint(m.astype(np.float32),(214,74,30),.94,x0,y0,False);p.paint((edge*m).astype(np.float32),(150,34,14),.62,x0,y0,False)
        pool=np.clip(f*1.1-.25,0,1)*(.7+.3*noise(h,w,70,8));pool=(pool+pool[:,::-1])/2;p.paint(np.clip(pool,0,1).astype(np.float32),(240,120,44),.6,x0,y0,False)
        oil=np.zeros((h,w),np.float32)
        for _ in range(90):
            a,b,z=int(r.uniform(0,w/2)),int(r.uniform(0,h)),int(r.uniform(5,24))
            if f[b,a]>.25:cv2.circle(oil,(a,b),z,1.,3);cv2.circle(oil,(w-a,b),z,1.,3)
        p.paint(blur(oil,1.4),(252,190,90),.7,x0,y0,False)
        for _ in range(46):
            a,b,z=r.uniform(-120,w/2),r.uniform(-60,h+60),r.uniform(3,15);p.draw(lambda d:[d.ellipse((x0+q-z,y0+b-z,x0+q+z,y0+b+z),fill=255) for q in(a,w-a)],(200,66,26),.9)
    if not low:tone(p,(1-.13*np.exp(-((np.arange(40)-20)/6)**2)[None,:]*np.ones((3508,1))+.07*np.exp(-((np.arange(40)-30)/5)**2)[None,:]).astype(np.float32),1220,0)
    else:path(p,[(1240,40),(1240,600)],(140,140,140),3,30);path(p,[(1240,2230),(1240,3460)],(140,140,140),3,30)
    blu=p.on((26,48,142))
    p.text(150,200,'TEST SUBJECT: NUMBER 5','Righteous',110,INK,'ls',1060);p.text(2330,200,'SOUP: TOMATO','Righteous',110,INK,'rs',900)
    p.hand(150,330,'N. Crosby. made it at the table, no proper ink','ReenieBeanie',112,blu,-1,2,1040);p.hand(1310,330,'question: what do you see?','ReenieBeanie',128,blu,-1,3,1000)
    def lab(y,t,a,b,x=150):p.text(x,y,t,mono,62,p.on((180,40,20)),'ls',800);p.para(x,y+40,a,mono,70,b,INK,1.25)
    p.lines([(150,2330,2330,2330)],INK,6)
    lab(2440,'ANSWER 1','PAPER. TOMATO. WATER. SALT.',860);p.hand(150,2730,'correct. also just a list.','ReenieBeanie',112,blu,-2,4,840);p.hand(150,2840,'a machine would say this','ReenieBeanie',112,blu,-2,5,840)
    lab(2440,'ANSWER 2','BUTTERFLY. MAPLE LEAF.',1000,1330);p.hand(1330,2750,'nobody programmed a butterfly','ReenieBeanie',112,blu,-2,6,980);p.hand(1330,2930,'nobody!!','ReenieBeanie',150,blu,-2,7,980)
    sketch(p,ring(1740,2524,480,78,0,360,40),p.on((26,48,142)),8,9,True,5)
    p.photo(S('five'),face((.36,.42,.82),640/440),600,412,470,3220,-2.5,1.1,border=22,tapes=((-.9,-.94,34),(.9,-.94,-34)))
    p.hand(900,3100,'result:','ReenieBeanie',150,blu,-2,8);p.hand(900,3250,'alive. and out of soup','ReenieBeanie',170,p.on((190,30,30)),-2,9,1300);p.text(2330,3420,'Short Circuit, with dinner','Righteous',70,INK,'rs',1100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    G=(226,182,96);wipe(p,0,0,CW,F)
    if p.low:p.box(5,5,CW-5,F-5,TONER,6)
    else:
        yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);tone(p,(1+.05*np.sin(xx*1.5)*np.sin(yy*1.5)+.05*noise(F,CW,60,k+2)).astype(np.float32));tone(p,(1-.5*np.exp(-((np.arange(60)-30)/9)**2)[None,:]*np.ones((F,1))).astype(np.float32),74,0)
    g=p.on(G)
    for y in(46,62,F-62,F-46):p.lines([(0,y,74,y)],g,5)
    p.text(40,F//2,'5','PlayfairSC-Black',80,g,'mm')
    p.box(140,30,CW-30,F-30,g,6);p.box(156,46,CW-46,F-46,g,2)
    for x,y in((176,66),(CW-66,66),(176,F-66),(CW-66,F-66)):p.draw(lambda d:star(d,x,y,16,8,.3),g,1.)
    x0,y0,x1,y1=200,92,560,F-92;p.block(x0-10,y0-10,x1+10,y1+10,G,0,1.,6);p.bleed(S(c['st']),crop(c,360/361),x0,y0,360,361,c.get('g',1.06),credit=False)
    p.text(850,128,'INPUT','PlayfairSC-Black',78,g,'ms',480);p.text(850,178,'VOLUME 5. DINNER TO DISHES','Oswald',32,g,'ms',500,wt=500)
    p.block(606,220,1092,392,(250,244,226),6,1.,6);p.text(850,446,c['n'].upper(),'PlayfairSC-Black',44,g,'ms',470)
    p.text(CW-60,F-12,SHORT,'CourierPrime-Regular',12,g,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,PAPER,0,1.,0);p.block(0,0,CW,118,CL[k],0,1.,5);p.text(60,84,'Program for tonight','PlayfairSC-Black',60,p.on((250,222,150)),'ls',660);p.text(CW-60,80,c['n'],'Oswald',46,p.on(PAPER),'rs',400,wt=600);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,504,'Keep it in your memory banks.','PlayfairSC-Black',44,p.on(CL[k]),'ls',1060)
def card(p,n):
    c1=(ORANGE,GREEN)[n];c2=(GREEN,ORANGE)[n]
    p.text(90,240,'Robot moves','Righteous',130,c1,'ls',1480)
    p.text(90,360,'MOVE LIKE A ROBOT. FREEZE ON COMMAND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the scientist. Read out a robot move from the list and everyone does it, stiff and jerky, until the scientist shouts power off. Then everybody freezes. Anyone who moves, laughs or goes floppy gets a strike. Fewest strikes picks the film.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['Pick up a cup, very slowly','Turn your head all the way left, then right','Wave hello, one joint at a time','Walk on the spot like your battery is low','Dance to a song only you can hear','Read the room. Look at everyone, one by one']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'STRIKES','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BOLTS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,150,150),2)
        for q in range(5):bolt(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Most strikes powers down the dishwasher. By hand.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    bg=(46,58,66);p=Page(IW,IH,bg,7640+k,tex='Paper006',amt=.6);p.CREDIT=SHORT;c=CAST[k];CRD=((246,228,184),(198,226,206),(246,206,190),(200,218,238),(246,228,184),(198,226,206))[k]
    P=[(170,60),(1020,60),(1020,1860),(60,1860),(60,170)];p.draw(lambda d:d.polygon([(a+10,b+16) for a,b in P],fill=255),(0,0,0),.6,14);poly(p,P,CRD,1.)
    for x in(540,):p.text(560,150,'NOVA LABORATORIES','Righteous',74,INK,'ms',760);p.text(560,212,'INPUT CARD. DO NOT FOLD, BEND OR DISASSEMBLE','Oswald',38,INK,'ms',800,wt=600)
    r=np.random.default_rng(k+3);H=[]
    for i in range(10):
        for j in range(22):
            x,y=110+i*92,1600+j*0
    for j in range(11):
        for i in range(24):
            x=108+i*37;y=268+j*0
    for row in range(3):
        for i in range(24):
            x,y=110+i*37.4,262+row*62
            if r.uniform()<.42:H.append((x,y))
            else:p.text(x+9,y+20,str((i+row)%10),'ShareTechMono',26,(150,110,90),'mm')
    for row in range(4):
        for i in range(24):
            x,y=110+i*37.4,1600+row*60
            if r.uniform()<.42:H.append((x,y))
            else:p.text(x+9,y+20,str((i*3+row)%10),'ShareTechMono',26,(150,110,90),'mm')
    p.draw(lambda d:[d.rectangle((x,y,x+18,y+40),fill=255) for x,y in H],bg,1.);p.draw(lambda d:[d.line((x,y,x+18,y),fill=255,width=4) for x,y in H],(10,14,18),.7,1.5)
    p.photo(S(c['st']),crop(c,780/560,True),780,560,540,752,(1,-1,.8,-.8,1,-1)[k],c.get('g',1.06),border=18)
    p.text(110,1112,'SUBJECT','Oswald',44,(180,40,20),'ls',300,wt=600);p.lines([(110,1222,970,1222)],INK,3)
    for y,s in((1356,'HOST'),(1470,'RUN AT')):p.text(110,y,s,'Oswald',48,(180,40,20),'ls',260,wt=600);p.lines([(390,y+26,970,y+26)],INK,3)
    p.text(540,1566,'Short Circuit, with dinner','Righteous',54,INK,'ms',840)
    return p
TABLE=(36,40,44);ORDER="popcorn|egg rolls|hazelnut brittle|double burger|chilli cheese dogs|blackberry cobbler|raspberry crush"
META={'host':'an animal lover who runs a lunch truck','door':("Door sign: Stephanie's lunch truck",'The quilted steel side of the truck with its awning up, and Number 5 and Stephanie at the hatch. No disassemble'),'show':('The soup blot','A page of tomato soup folded in half, with what Number 5 saw in it and the notes of the man who finally believed him'),'place':('Encyclopaedia place cards','Six cloth bound volumes with a gold frame for the photo, and a program for tonight on the back'),'game':('Robot moves','Take turns calling robot moves and freeze on command, strikes for anyone who wobbles, then bolts for the food'),'whole':'The Short Circuit kit laid out flat: a lunch truck door sign, the soup blot, encyclopaedia place cards, a robot moves game card and a punch card invite','inside':["Stephanie's lunch truck for the door",'The soup blot','An encyclopaedia and a program for each guest','A robot moves card for the table',"A punch card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
