"""The Rock (1996). An FBI chemist and the only man ever to escape Alcatraz have to break back in to save San Francisco.
Showpiece: the microfilm on a light box, with the note that says where it was hidden. Door: a weathered island sign. Place: a tray of green glass beads. Game: find the green pea. Invite: the pardon, torn up and taped back together."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Rock (1996)";KEY='the-rock-1996';PRE='rk'
STILLS={'both':(19,),'stan':(16,),'beads':(2,),'flares':(7,),'leap':(12,)
}
CREDIT="The Rock (1996), Hollywood Pictures. Still via TMDB.";SHORT='The Rock (1996). Still via TMDB.'
INK=(20,22,24);RUST=(170,60,34);CREAM=(246,242,232);GREEN=(70,170,60);NAVY=(28,40,60);STONE=(150,146,136)
S=lambda i:f'rk-{i}'
GSTOCK=[CREAM,(240,236,224)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def pea(p,x,y,s=1.):
    """a green bead, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-20*s,x+20*s,y+20*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-12*s,y-12*s,x+12*s,y+12*s),200,260,fill=255,width=3),INK,1.)
def cup(p,x,y,s=1.):
    P=[(x-60*s,y+70*s),(x+60*s,y+70*s),(x+42*s,y-60*s),(x-42*s,y-60*s)]
    p.draw(lambda d:d.polygon(P,fill=255),p.on(RUST,TONER),1.)
    p.lines([(x-64*s,y+70*s,x+64*s,y+70*s)],INK,4)
def card(p,n):
    c1=(GREEN,RUST)[n];c2=(RUST,GREEN)[n]
    p.text(90,240,'Find the green pea','PlayfairSC-Black',110,c1,'ls',1480)
    p.text(90,360,'YOU NEED THREE CUPS AND ONE PEA FROM YOUR PLATE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The hider puts a pea under one of three upside down cups, then slides them around, slowly at first. Everyone else points at the cup they think hides the pea. Lift it. Everyone who was right scores a point. If nobody was right, the hider scores two. Pass the cups on.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i in range(3):cup(p,330+i*420,1020,1.3)
    p.draw(lambda d:d.ellipse((730,1110,770,1150),outline=255,width=3),INK,1.)
    p.text(90,1260,'HARDER: five swaps, then seven, then ten','BarlowCondensed-Medium',44,INK,'ls',1400)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'GREEN BEADS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):pea(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points rows the dishes back across the bay.','BarlowCondensed-Medium',42,INK,'ls',1480)
BOARD=(222,216,196);BLOOD=(168,36,28);STEEL=(74,80,84);GLOW=(238,246,240);FILM=(26,26,30);VX=(60,200,70)
stock=lambda k:STEEL
NAME=dict(x=630,y=342,w=420,s=114)
FIELDS=dict(guest=dict(x=540,y=1226,w=760,s=116,f='felt',rot=-1,col=[20,22,24],a='m'),host=dict(x=430,y=1506,w=500,s=92,col=[26,48,142]),day=dict(x=430,y=1612,w=310,s=92,col=[26,48,142]),time=dict(x=780,y=1612,w=150,s=92,col=[26,48,142]))
CAST=[dict(n='Mason',st='both',f=(.26,.3,.5),g=1.15,job='You are the only one who ever got out. Once tonight, find a clever way out of a job nobody wants.'),
 dict(n='Goodspeed',st='stan',f=(.66,.3,.6),g=1.25,job='You are a nervous expert. Explain one dish tonight in far too much detail, then apologise.'),
 dict(n='The Green Beads',st='beads',box=(.575,.2,.765,.56),job='You are fragile. Hand every dish around the table very, very carefully.'),
 dict(n='The Jets',st='flares',box=(.55,.58,.85,.92),g=1.1,job='You are always about to arrive. Announce dessert five minutes before it is ready, then call it off.'),
 dict(n='The Green Flares',st='flares',f=(.48,.45,.9),job='You are the all clear signal. Raise both arms when the food is ready, and lead the cheer.'),
 dict(n='The Long Way Out',st='leap',f=(.66,.42,.6),g=1.15,job='You left by the window. Make one exit tonight that nobody forgets, then come straight back for dessert.')]
def door(low):
    p=Page(2480,3508,(250,250,250) if low else BOARD,2701,low,tex='Paper006',amt=1.3);p.CREDIT=CREDIT
    if not low:
        n=noise(3508,2480,420,5)[...];m=np.ones((3508,2480),np.float32)
        for y in range(0,3508,390):
            yy=np.arange(3508)-y;m*=(1-.34*np.exp(-(yy/5.)**2)+.10*np.exp(-((yy-12)/6.)**2))[:,None]
        g=noise(3508,2480,9,7);st=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(3508,2480)).astype(np.float32),(0,0),sigmaX=60,sigmaY=1.6);st/=st.std();m*=1+.045*st+.03*n;tone(p,m);del n,g,st,m
        for x,y in((120,120),(2360,120),(120,3388),(2360,3388)):
            smudge(p,x+10,y+110,90,420,(150,80,40),x+y,.5);p.draw(lambda d:d.ellipse((x-34,y-34,x+34,y+34),fill=255),(90,70,58),1.,2)
    p.text(1240,420,'WARNING','SairaStencilOne',380,p.on(BLOOD),'ms',1900);p.text(1240,620,'THIS ISLAND IS HARD TO LEAVE','SairaStencilOne',138,INK,'ms',2050)
    p.photo(S('flares'),(0,0,1,1),1960,1230,1240,1420,-.6,1.06,border=34)
    p.text(1240,2390,'"WELCOME TO','SairaStencilOne',270,p.on(BLOOD),'ms',2000);p.text(1240,2670,'THE ROCK"','SairaStencilOne',300,p.on(BLOOD),'ms',2000)
    for i,t in enumerate(('ONE MAN GOT OUT. HE IS COMING TO DINNER','NO BOATS AFTER DESSERT. NO DIGGING','THE ROCK TONIGHT, WITH DINNER')):p.text(1240,2900+i*160,t,'SairaStencilOne',112,INK if i<2 else p.on(BLOOD),'ms',2050)
    return p.out('door-black' if low else 'door')
def strip(p,y,h,frames,rot=0):
    """a run of 35mm film across the light box. frames: a still and its crop, or lines of words"""
    W=2700;q=Page(W,h,(250,250,250) if p.low else FILM,int(y),p.low,amt=.3);q.CREDIT=p.CREDIT
    if p.low:q.box(3,3,W-4,h-4,TONER,6)
    for x in range(24,W,78):
        for yy in(20,h-62):q.block(x,yy,x+46,yy+42,GLOW,9,1.,4)
    fw=int((h-170)*1.42);x=190
    for f in frames:
        if isinstance(f[0],str) and f[0].startswith('@'):q.C[85:h-85,x:x+fw]=q.still(S(f[0][1:]),f[1],fw,h-170,f[2],int(x)+3,.9,True)
        else:
            q.block(x,85,x+fw,h-85,(214,226,216),0,1.,5);n=len(f);z=(h-170)/(n+.7)
            for i,t in enumerate(f):q.text(x+fw//2,int(85+z*(i+1.05)),t,'ShareTechMono' if i else 'CourierPrime-Bold',int(z*.72),q.on((40,48,44)),'ms',fw-60)
        q.text(x+fw+10,h-90,'','ShareTechMono',20);x+=fw+36
    p.place(np.clip(q.C,0,255),np.ones((h,W),np.float32),1240,y,rot,.3,10)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (40,44,48),2703,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    p.block(90,90,2390,3418,GLOW,30,1.,8)
    if not low:yy,xx=np.mgrid[0:3328,0:2300].astype(np.float32);tone(p,(1.03-.17*(((xx-1150)/1150)**4+((yy-1664)/1664)**4)/2-.05*((xx-1150)/1150)**2).astype(np.float32),90,90)
    p.text(1240,300,'THE MICROFILM','SairaStencilOne',220,p.on((40,70,56)),'ms',2000);p.text(1240,420,'EVERY SECRET SINCE THE SEVENTIES. DO NOT LEAVE IT IN A CHURCH','Oswald',66,INK,'ms',2100,wt=500)
    strip(p,780,560,[('FRAME 11','WHO ATE THE','LAST POTATO','see frame 12'),('@stan',(.28,0,.95,.9),1.25),('FRAME 13','WHAT IS IN','THE SPECIAL SAUCE','mayonnaise'),('FRAME 14','nothing','to see','here')],-1.6)
    strip(p,1390,560,[('@both',(.13,0,.93,1),1.15),('FRAME 31','MOON LANDING','real. lunch there','was not'),('@leap',(.34,.14,.98,.86),1.1),('FRAME 33','BERMUDA TRIANGLE','it is a','rectangle')],1.2)
    strip(p,2000,560,[('FRAME 52','WHO SHOT WHO','ha. nice try','ask the host'),('@flares',(0,0,1,1),1.05),('FRAME 54','THE OVEN','it was off','all along'),('FRAME 56','FAMILY RECIPE','it was on','the box')],-1.)
    def note(q):
        for i,t in enumerate(('St Michael\'s church.','Fort Walton, Kansas.','Front pew, right leg. Hollow.','Bring a screwdriver.','                    M.')):q.hand(90,190+i*150,t.strip(),'NothingYouCouldDo',112 if i<4 else 130,(30,34,60),-1,i+3,1380) if i<4 else q.hand(1330,190+i*150-20,'M.','NothingYouCouldDo',140,(30,34,60),-1,9)
    p.slip(1010,2850,1560,900,-2.2,(248,242,222),note,31,True)
    p.text(2290,2560,'ONE REEL','SairaStencilOne',92,p.on(BLOOD),'rs',460);p.text(2290,2660,'FOUND IN A PEW','SairaStencilOne',70,p.on((40,70,56)),'rs',460)
    p.text(1240,3385,'THE ROCK, WITH DINNER. RETURN TO THE FBI, OR DO NOT','Oswald',62,p.on((40,70,56)),'ms',2100,wt=600)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F)
    if not p.low:tone(p,np.repeat((1+.06*noise(F,2,1.6,k+3)[:,:1]+.10*np.sin(np.arange(F)/F*np.pi)[:,None]),CW,1).astype(np.float32))
    p.block(36,28,CW-36,160,(24,28,28),22,1.,7)
    if not p.low:p.draw(lambda d:d.rounded_rectangle((36,28,CW-36,160),22,outline=255,width=8),(20,20,20),.8,3)
    for i in range(9):ball(p,110+i*120,94,50,VX)
    p.block(36,182,520,F-26,(20,22,24),14,1.,7);p.cut(S(c['st']),crop(c,452/306),452,306,278,350,lambda d,w,h:d.rounded_rectangle((0,0,w,h),10,fill=255),0,c.get('g',1.06))
    p.text(840,222,'CAREFULLY PLACED NEXT TO','SairaStencilOne',38,p.on((160,240,160)),'ms',520);p.block(596,246,1090,384,(250,248,238),6,1.,6)
    p.text(840,444,c['n'],'SairaStencilOne',58,p.on(WHITE),'ms',520);p.text(840,496,'DO NOT SHAKE. DO NOT DROP. DO PASS THE SALT','Oswald',31,p.on((250,214,70)),'ms',530,wt=600);p.text(CW-16,F-8,SHORT,'CourierPrime-Regular',12,p.on(WHITE),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(250,248,238),0,1.,0);p.block(0,0,CW,118,STEEL,0,1.,5);p.text(60,84,'Your orders','SairaStencilOne',68,p.on((160,240,160)),'ls',640);p.text(CW-60,82,c['n'],'SairaStencilOne',46,p.on(WHITE),'rs',440);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'Classified. Tell nobody.','SairaStencilOne',46,p.on(BLOOD),'ls',1060)
def invite(k):
    p=Page(IW,IH,(70,42,30),2740+k,tex='Paper006',amt=1.);p.CREDIT=SHORT;c=CAST[k]
    def doc(q):
        q.box(26,26,q.W-26,q.H-26,(40,60,100),8);q.box(42,42,q.W-42,q.H-42,(40,60,100),3)
        q.text(q.W//2,150,'Full Pardon','UnifrakturCook',130,INK,'ms');q.text(q.W//2,214,'SIGNED BY A MAN WHO PLANS TO TEAR IT UP','Oswald',36,(40,60,100),'ms',780,wt=500)
        q.text(q.W//2,1054,'LET IT BE KNOWN THAT','IMFellSC',42,INK,'ms');q.lines([(80,1174,q.W-80,1174)],INK,3)
        q.para(q.W//2,1196,['is free to go, as soon as dinner','is finished and the film is over.'],'IMFell',50,800,INK,1.16,'m')
        for y,s in((1436,'DIRECTOR'),(1542,'RELEASED')):q.text(80,y,s,'Oswald',42,(40,60,100),'ls',240,wt=600);q.lines([(340,y+16,q.W-80,y+16)],INK,3)
        q.text(q.W//2,1688,'THE ROCK, WITH DINNER','SairaStencilOne',56,BLOOD,'ms',780)
    q=Page(940,1780,(244,236,212),k+5,tex='Paper001',amt=1.);q.CREDIT=SHORT;doc(q);I=np.clip(q.C,0,255);W=940;H=1780
    # torn across between the name and the small print, then taped back
    t=1346+9*noise(1,W,60,k+3)[0]+4*noise(1,W,7,k+4)[0]+.02*np.arange(W);y=np.arange(H)[:,None];top=np.clip(t[None]-y,0,1).astype(np.float32);bot=np.clip(y-t[None]-2,0,1).astype(np.float32);edge=np.exp(-((y-t[None]+5)/5.)**2)[...,None]*.7;J=I*(1-edge)+255*edge
    p.place(J,bot,546,964,0,.45,8);p.place(J,top,540,954,0,.45,8)
    for x,r in((112,4),(968,-5)):p.tape(x,int(964-890+t[int(min(max(x-70,0),W-1))]),r,k+x,130,96)
    p.photo(S(c['st']),crop(c,780/620,True),780,620,540,688,(1,-1,.8,-.8,1,-1)[k],c.get('g',1.06),border=18)
    return p
TABLE=(30,36,44);ORDER="sourdough|arancini|shrimp|cioppino|room service|brownies|rob roy"
META={'host':'the tour guide with the only map','door':('Door sign: the island warning','A weathered stencilled warning board with the green flares from the film. This island is hard to leave'),'show':('The microfilm','Three strips of microfilm on a light box, stills and secrets side by side, with the note that says where it was hidden'),'place':('Green bead place cards','Six steel trays with a row of green glass beads and the photo, and classified orders on the back'),'game':('Find the green pea','A three cup shell game with a pea from your plate, then green beads for the food'),'whole':'The Rock kit laid out flat: a weathered warning door sign, the microfilm, green bead place cards, a find the green pea game card and a torn pardon invite','inside':['A warning board for the door','The microfilm and the note','A tray of green beads and a secret job for each guest','A find the green pea card for the table',"A pardon, torn and taped, for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
