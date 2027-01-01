"""Demolition Man (1993). A tough cop frozen in 1996 is thawed out in a spotless, polite future city.
Showpiece: the official guide to the three seashells, with the one step that matters covered by a fine. Door: a cheerful sky screen on the wall. Place: a fine curling out of the machine. Game: fine machine, one banned word each. Invite: a photo frozen in a block of ice."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Demolition Man (1993)";KEY='demolition-man-1993';PRE='dm'
STILLS={'pair':(12,),'phoenix':(14,),'crew':(40,),'chief':(45,),'machine':(4,),'city':(33,),'shells':(29,)
}
CREDIT="Demolition Man (1993), Warner Bros. Still via TMDB.";SHORT='Demolition Man (1993). Still via TMDB.'
INK=(20,22,30);CYAN=(40,170,200);PINK=(210,60,140);SILVER=(200,206,214);CREAM=(242,244,246);DARK=(18,22,34)
S=lambda i:f'dm-{i}'
TEAL=(16,96,110);LEM=(246,240,130);SKYT=(38,118,186);SKYB=(150,210,236);SAND=(236,226,212)
stock=lambda k:(190,196,204)
NAME=dict(x=640,y=278,w=440,s=112)
FIELDS=dict(guest=dict(x=540,y=1330,w=840,s=138,f='felt',rot=-1,col=[20,40,70],a='m'),host=dict(x=400,y=1480,w=560,s=96,col=[26,48,142]),day=dict(x=400,y=1596,w=330,s=96,col=[26,48,142]),time=dict(x=780,y=1596,w=190,s=96,col=[26,48,142]))
CAST=[dict(n='Spartan',st='pair',f=(.27,.44,.86),fi=(.26,.42,.82),job='You were frozen for years and you are starving. Ask for a proper plate of food, loudly.'),
 dict(n='Huxley',st='pair',f=(.85,.5,.9),fi=(.8,.5,.72),job='You love anything old fashioned, and you get the sayings slightly wrong. Mangle one tonight.'),
 dict(n='Phoenix',st='phoenix',f=(.72,.42,.8),job='You are trouble. Swap two people\'s drinks when nobody is looking.'),
 dict(n='Garcia',st='crew',f=(.14,.32,.56),job='You follow every rule. Politely remind people about their manners, then slowly give up.'),
 dict(n='Chief Earle',st='chief',f=(.76,.38,.72),job='You do not approve of any of this. Sigh at one thing each person does.'),
 dict(n='The Fine Machine',st='machine',f=(.8,.46,.82),job='You hear everything. Make a loud buzz whenever anybody says a rude word.')]
GSTOCK=[CREAM,(230,236,242)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def snow(p,x,y,s=1.):
    """a little snowflake, for scores"""
    import math
    L=[]
    for a in range(3):
        t=a*math.pi/3;dx=math.cos(t)*22*s;dy=math.sin(t)*22*s;L.append((x-dx,y-dy,x+dx,y+dy))
    p.lines(L,INK,3)
WORDS=['Yes','No','Dinner','Food','Like','Really','Okay','Mine','Please','Good']
def card(p,n):
    c1=(CYAN,PINK)[n];c2=(PINK,CYAN)[n]
    p.text(90,240,'Fine machine','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'ONE BANNED WORD EACH','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Before the food comes out, everyone picks a word from the list below and tells the table. That word is now banned for everyone. Anyone who says a banned word gets a ticket from the person whose word it was. Keep your tickets in front of you. Fewest tickets at dessert wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'BANNED WORDS TO PICK FROM','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(WORDS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',46,INK,'ls',600)
    p.text(90,1450,'TICKETS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SNOWFLAKES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,156,166),2)
        for q in range(5):snow(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Most tickets clears the table. Politely.','BarlowCondensed-Medium',42,INK,'ls',1480)
def sky(p,x0,y0,x1,y1,seed=3):
    """blue sky with soft clouds, like the screens on the walls"""
    if p.low:p.C[y0:y1,x0:x1]=250;p.box(x0,y0,x1,y1,TONER,8);return
    h,w=y1-y0,x1-x0;t=np.linspace(0,1,h)[:,None,None];g=(1-t)*np.array(SKYT[::-1],np.float32)+t*np.array(SKYB[::-1],np.float32);n=.6*noise(h,w,300,seed)+.3*noise(h,w,120,seed+1)+.16*noise(h,w,45,seed+2)+.08*noise(h,w,16,seed+4);m=np.clip((n-.35)*1.2,0,1)[...,None]**.8*.62;p.C[y0:y1,x0:x1]=g*(1-m)+m*np.array([252,250,246],np.float32)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (56,62,70),5901,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT;L=p.on(LEM);W=p.on(WHITE)
    if not low:p.C*=(1+.05*noise(3508,2480,2,3)[:, :1])[...,None]
    p.block(110,110,2370,3398,TEAL,120,1.,10);sky(p,220,240,2260,2010);p.box(220,240,2260,2010,p.on((10,50,60)),16)
    sh=lambda x,y,t,f,z,c,w,**k:(None if low else p.text(x+7,y+9,t,f,z,(20,60,110),'ms',w,op=.5,**k),p.text(x,y,t,f,z,c,'ms',w,**k))
    sh(1240,620,'GREETINGS,','JosefinSans',300,L,1800,wt=700);sh(1240,920,'CITIZEN!','JosefinSans',340,L,1800,wt=700)
    sh(1240,1190,'How hungry are you on','JosefinSans',150,W,1800,wt=700);sh(1240,1370,'this glorious evening?','JosefinSans',150,W,1800,wt=700)
    for i,(t,c) in enumerate((('RATHER',CYAN),('VERY',PINK),('FROZEN SINCE 1996',(230,120,40)))):
        x0=(300,860,1330)[i];x1=(820,1290,2180)[i];p.block(x0,1560,x1,1790,c,60,1.,8);p.text((x0+x1)//2,1712,t,'Oswald',100,W,'ms',x1-x0-90,wt=600)
    p.text(1240,1930,'press one. the door is already listening','JosefinSans',74,p.on((16,50,90)),'ms',1700,wt=700)
    p.bleed(S('city'),(0,.06,1,1),220,2070,2040,960,1.12);p.box(220,2070,2260,3030,p.on((10,50,60)),16)
    p.text(1240,3180,'Demolition Man tonight, with dinner','JosefinSans',110,L,'ms',1960,wt=700);p.text(1240,3310,'NO SHAKING HANDS. NO SALT. BE WELL','Oswald',76,W,'ms',1960,wt=600)
    return p.out('door-black' if low else 'door')
def shell(p,x,y,s,seed=1):
    """a scallop in brushed metal"""
    A=np.linspace(np.radians(198),np.radians(342),64);R=lambda a:s*(1+.035*abs(np.cos((a-A[0])/(A[-1]-A[0])*np.pi*9)))
    P=[(x+R(a)*np.cos(a)*1.08,y+R(a)*np.sin(a)*1.05) for a in A];B=[(x+.3*s,y+.1*s),(x+.26*s,y+.2*s),(x-.26*s,y+.2*s),(x-.3*s,y+.1*s)];O=P+[(x+.2*s,y+.02*s)]+B+[(x-.2*s,y+.02*s)]
    if not p.low:
        p.draw(lambda d:d.polygon([(a+14,b+20) for a,b in O],fill=255),(90,100,116),.45,16);p.draw(lambda d:d.polygon(O,fill=255),(176,184,196),1.)
        for i in range(9):
            a=A[0]+(A[-1]-A[0])*(i+.5)/9;e=(A[-1]-A[0])/9*.32;q=[(x,y)]+[(x+R(b)*.97*np.cos(b)*1.08,y+R(b)*.97*np.sin(b)*1.05) for b in np.linspace(a-e,a+e,6)];l=1-abs(i-2.6)/8;p.draw(lambda d:d.polygon(q,fill=255),(int(214+38*l),int(220+32*l),int(228+26*l)),.85,5)
    p.lines([(x+.12*s*np.cos(a),y+.12*s*np.sin(a),x+R(a)*.98*np.cos(a)*1.08,y+R(a)*.98*np.sin(a)*1.05) for a in np.linspace(A[0],A[-1],10)[1:-1]],p.on((112,120,136)),5)
    p.draw(lambda d:d.line(O+O[:1],fill=255,width=8,joint='curve'),p.on((84,92,110)))
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (238,244,248),5903,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT;T=p.on(TEAL)
    p.block(0,0,2480,560,TEAL,0,1.);p.text(1240,250,'THE THREE SEASHELLS','JosefinSans',220,p.on(LEM),'ms',2200,wt=700);p.text(1240,420,'An official guide for visitors from the past','JosefinSans',120,p.on(WHITE),'ms',2100,wt=700);p.text(1240,515,'SAN ANGELES. PLEASE DO NOT GIGGLE','Oswald',56,p.on(SKYB),'ms',2000,wt=600)
    for i,(n,t) in enumerate((('ONE','the big one'),('TWO','the other one'),('THREE','you will see'))):
        x=450+i*790;shell(p,x,1130,330,i);p.text(x,1290,n,'JosefinSans',110,T,'ms',600,wt=700);p.text(x,1375,t,'JosefinSans',74,INK,'ms',660,wt=600)
    p.lines([(140,1450,2340,1450)],T,8)
    st=(('1','Greet the shells.','Warmly. They have had a long day.'),('2','','') ,('3','Return the shells.','In order. The next citizen will know.'),('4','Leave with joy.','Wash your hands. Be well.'))
    for i,(n,a,b) in enumerate(st):
        y=1700+i*380;p.cut_dot(250,y,96,TEAL if not low else WHITE,T,8);p.text(250,y+48,n,'JosefinSans',140,p.on(WHITE),'ms',wt=700)
        if a:p.text(420,y-6,a,'JosefinSans',130,INK,'ls',950,wt=700);p.text(420,y+92,b,'JosefinSans',76,(70,80,96),'ls',980,wt=600)
    p.photo(S('shells'),(.2,0,1,.72),760,520,1930,1800,1.6,1.7,border=26,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.text(420,2060,'Now take the','JosefinSans',130,INK,'ls',950,wt=700)
    def tick(q):
        q.block(0,0,q.W,70,PINK,0,1.,5);q.text(q.W//2,54,'VIOLATION','Oswald',50,q.on(WHITE),'ms',wt=600,sp=8);q.text(40,170,'YOU ARE FINED','ShareTechMono',100,INK,'ls',q.W-80);q.text(40,280,'ONE CREDIT','ShareTechMono',130,INK,'ls',q.W-80);q.text(40,356,'for needing to ask','ShareTechMono',60,INK,'ls',q.W-80)
    p.slip(905,2110,1010,390,-3,(255,253,246),tick,7)
    p.photo(S('machine'),(.02,0,1,1),760,560,1930,2540,-1.8,1.25,border=26,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.hand(1930,2920,'he took a lot of fines','GochiHand',100,FELT,-1,5,760,'m');p.hand(1930,3020,'he did not pay any','GochiHand',100,FELT,-1,6,760,'m')
    p.block(0,3130,2480,3508,(214,232,240),0,1.);p.text(1240,3270,'Still unsure? Everybody here knows how.','JosefinSans',116,T,'ms',2200,wt=700);p.text(1240,3410,'Nobody will tell you. Enhance your calm.','JosefinSans',96,INK,'ms',2200,wt=700)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.C*=(1+.03*noise(F,CW,2,k+3)[:, :1])[...,None]*np.linspace(1.08,.84,F)[:,None,None]
    p.block(40,40,512,F-40,(36,42,54),30,1.,6);p.cut(S(c['st']),face(c.get('f'),436/429),436,429,276,272,lambda d,w,h:d.rounded_rectangle((0,0,w,h),40,fill=255),0,c.get('g',1.12));p.box(58,58,494,487,p.on(CYAN),5,20)
    p.block(550,40,1140,130,(36,42,54),24,1.,6);p.text(845,106,'WATCH YOUR LANGUAGE','ShareTechMono',56,p.on((255,90,80)),'ms',540)
    # the ticket
    x0,x1=600,1100;Z=[(x0,116)]+[(x1,116)]+[(x1-i*25,492 if i%2 else 474) for i in range(21)]
    if not p.low:p.draw(lambda d:d.polygon([(a+7,b+9) for a,b in Z],fill=255),(50,56,66),.5,7)
    wipe(p,x0,116,x1,480);poly(p,Z,(255,253,246),1.,4)
    if not p.low:p.draw(lambda d:d.rectangle((x0,116,x1,136),fill=255),(90,96,104),.5,6)
    p.text(850,184,'DEAR CITIZEN','ShareTechMono',44,INK,'ms',460);p.lines([(630,304,1070,304)],(130,136,146),3);p.text(850,358,'IS FINED ONE CREDIT','ShareTechMono',52,INK,'ms',460);p.text(850,410,'FOR: BEING '+the(c['n']).upper(),'ShareTechMono',40,PINK if not p.low else INK,'ms',460);p.text(850,452,SHORT,'CourierPrime-Regular',14,INK,'ms')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,130,TEAL,0,1.,5);p.text(60,94,'Your joyful duty','JosefinSans',80,p.on(LEM),'ls',660,wt=700);p.text(CW-60,90,c['n'],'BarlowCondensed-Bold',48,p.on(WHITE),'rs',400);job(p,c,60,166,1060,59,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Telling anyone is a fine of one credit.','BarlowCondensed-Bold',46,p.on(PINK),'ls',1060)
def invite(k):
    p=Page(IW,IH,(168,206,226),5940+k,tex='Paper006',amt=.6);p.CREDIT=SHORT;c=CAST[k];n=noise(IH,IW,240,k+2)*.5+noise(IH,IW,70,k+3)*.3+noise(IH,IW,18,k+4)*.2
    p.C=np.clip(p.C*(1+.13*n)[...,None],0,255);r=np.random.default_rng(k+3)
    for i in range(16):
        x,y,a=r.uniform(0,IW),r.uniform(0,IH),r.uniform(0,3.14);q=np.cumsum(np.c_[np.cos(a+np.cumsum(r.normal(0,.22,12))),np.sin(a+np.cumsum(r.normal(0,.22,12)))]*46,0)+(x-200,y-200);path(p,[tuple(v) for v in q],(236,248,252),3)
    p.text(540,200,'THAW ORDER','JosefinSans',170,(14,60,100),'ms',940,wt=700);p.text(540,280,'CRYO PRISON. INMATE IS READY FOR DINNER','Oswald',46,(14,60,100),'ms',920,wt=600)
    # the photo, deep in the ice: frost only round the edge
    w,h=860,740;x,y=110,340;a=p.still(S(c['st']),face(c.get('fi',c['f']),w/h),w,h,c.get('g',1.14),k+5,.8,True);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=np.minimum.reduce([xx,yy,w-1-xx,h-1-yy]);m=np.clip((d-10-12*noise(h,w,60,k+8)-7*noise(h,w,14,k+9))/34,0,1);m[h-44:h-8,w//2:w-20]=1;m=blur(m,2)[...,None]
    p.C[y:y+h,x:x+w]=p.C[y:y+h,x:x+w]*(1-m)+a*m;p.C=np.clip(p.C,0,255)
    p.block(70,1130,1010,1680,(244,250,252),26,.95);p.box(70,1130,1010,1680,(14,60,100),5,26);p.text(110,1202,'DEFROST','Oswald',50,(14,60,100),'ls',wt=600);p.lines([(110,1360,970,1360)],(14,60,100),4)
    for y,s in((1474,'WARDEN'),(1590,'THAW AT')):p.text(110,y,s,'Oswald',50,(14,60,100),'ls',270,wt=600);p.lines([(390,y+24,970,y+24)],(14,60,100),3)
    p.text(540,1786,'Demolition Man, with dinner','JosefinSans',84,(14,60,100),'ms',940,wt=700);p.text(540,1860,'Drip on the mat, please. Be well.','JosefinSans',56,(14,60,100),'ms',940,wt=700);return p
TABLE=(24,28,40);ORDER="chips and salsa|rice crackers|fish tacos|burger|jelly cubes|spritz"
META={'host':'a polite citizen of a spotless future city','door':('Door sign: greetings, citizen','A cheerful sky blue wall screen that asks how hungry you are, over the clean green city from the film'),'show':('The three seashells, explained','The official guide to the three seashells, with a photo of the real ones and a fine stuck over the only step that matters'),'place':('Fine machine place cards','Six fines curling out of the machine with the photo beside them, and a joyful duty on the back'),'game':('Fine machine','Everyone bans a word, then hands out tickets to anyone who says one, then snowflakes for the food'),'whole':'The Demolition Man kit laid out flat: a greetings citizen door sign, the three seashells guide, fine machine place cards, a fine machine game card and a block of ice invite','inside':['A sky screen sign for the door','The guide to the three seashells','A fine and a joyful duty for each guest','A fine machine card for the table',"A guest frozen in ice for each phone"]}
if __name__=='__main__':run(sys.modules[__name__])
