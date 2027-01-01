"""WALL-E (2008). A lonely trash compacting robot on an empty Earth falls for a sleek probe robot and follows her into space, changing the fate of humanity.
Showpiece: the spork problem, WALL-E's own sorting chart for forks, spoons and the one that is both. Door: his front panel, with the solar charge level. Place: a cube of compacted rubbish. Game: beep talk. Invite: an advert on the space cruise ship, where blue is the new red."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Wall-E (2008)";KEY='wall-e-2008';PRE='wa'
STILLS={'walle':(29,),'eve':(30,),'roach':(12,),'plant':(35,),'robots':(42,),'flight':(43,),'city':(33,),'shelf':(31,),'tv':(41,)
}
CREDIT="WALL-E (2008), Pixar Animation Studios. Still via TMDB.";SHORT='WALL-E (2008). Still via TMDB.'
INK=(34,30,26);RUST=(220,156,40);BLUE=(56,138,214);DUST=(196,120,70);CREAM=(248,242,230);DARK=(30,32,46)
S=lambda i:f'wa-{i}'
GSTOCK=[CREAM,(240,234,222)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def cube(p,x,y,s=1.):
    """a little trash cube, for scores"""
    p.draw(lambda d:d.rectangle((x-18*s,y-12*s,x+12*s,y+18*s),outline=255,width=3),INK,1.)
    p.lines([(x-18*s,y-12*s,x-10*s,y-20*s),(x-10*s,y-20*s,x+20*s,y-20*s),(x+20*s,y-20*s,x+12*s,y-12*s),(x+20*s,y-20*s,x+20*s,y+10*s),(x+20*s,y+10*s,x+12*s,y+18*s)],INK,2)
MSGS=['Pass the salt','I love this song','The oven is on fire','Can I have seconds','Where is the remote','I need a hug','Look, a shooting star','My shoe is untied','The cat ate my homework','Time for bed']
def card(p,n):
    c1=(BLUE,RUST)[n];c2=(RUST,BLUE)[n]
    p.text(90,240,'Beep talk','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'NO WORDS. BEEPS AND GESTURES ONLY','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the robot. The person on your left points to a message from the list without saying it. Get it across to the table using only beeps, whistles, whirs and gestures. No words at all. Whoever guesses it first scores a point, and so do you.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'MESSAGES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(MSGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',700)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'CUBES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,150,136),2)
        for q in range(5):cube(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points compacts the rubbish.','BarlowCondensed-Medium',42,INK,'ls',1480)
PANEL=(222,158,44);RUSTY=(140,72,34);CARD_=(198,156,104);LED=(190,240,80);SHIP=(232,242,250);AXI=(20,120,210)
stock=lambda k:((150,140,128),(132,140,150),(160,138,116),(138,146,128),(146,134,146),(128,134,142))[k]
NAME=dict(x=624,y=300,w=420,s=114)
FIELDS=dict(guest=dict(x=540,y=1216,w=720,s=116,f='felt',rot=-1,col=[20,60,120],a='m'),host=dict(x=440,y=1376,w=470,s=92,col=[20,60,120]),day=dict(x=440,y=1486,w=300,s=92,col=[20,60,120]),time=dict(x=770,y=1486,w=150,s=92,col=[20,60,120]))
CAST=[dict(n='WALL-E',st='walle',f=(.5,.42,.84),g=1.2,job='You collect little treasures. Keep one small thing from dinner as a souvenir and show it off.'),
 dict(n='EVE',st='eve',f=(.22,.42,.84),job='You are on a very important mission. Check that every plate has something green on it.'),
 dict(n='The Cockroach',st='roach',f=(.17,.72,.56),g=1.3,job='You survive anything. Finish whatever nobody else wants.'),
 dict(n='The Plant',st='plant',f=(.51,.27,.46),g=1.7,job='You are small but very important. Remind everyone to drink some water.'),
 dict(n='The Rogue Robots',st='robots',f=(.5,.56,.88),job='You are a bit broken and proud of it. Do everything slightly wrong, on purpose.'),
 dict(n='The Spacewalk',st='flight',f=(.6,.48,.94),g=1.15,job='You float about. Swap seats with someone between courses.')]
def worn(p,x0,y0,x1,y1,seed,k=1.,t=1.9):
    """paint worn back to rust at the edges and in scuffs"""
    if p.low:return
    h,w=int(y1-y0),int(x1-x0);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=np.minimum.reduce([xx,yy,w-1-xx,h-1-yy]);n=noise(h,w,46,seed)+.55*noise(h,w,12,seed+1)+.3*noise(h,w,4,seed+2)
    m=np.clip((n-t+t*np.exp(-d/34))*3,0,1)*k;p.paint(m,RUSTY,.88,x0,y0,False);p.paint(np.clip((n-t-.4+1.7*np.exp(-d/24))*3,0,1)*k,(70,44,30),.8,x0,y0,False);tone(p,(1+.05*noise(h,w,240,seed+4)).astype(np.float32),x0,y0)
def bolt(p,x,y,r=30):p.cut_dot(x,y,r,(168,160,148),(70,60,52),6);p.lines([(x-r*.55,y-r*.3,x+r*.55,y+r*.3)],(70,60,52),8)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else PANEL,7101,low,tex='Paper006',amt=1.1);p.CREDIT=CREDIT;worn(p,0,0,2480,3508,3,1.,2.5)
    for x in(110,2370):
        for y in(110,1760,3398):bolt(p,x,y,38)
    p.text(1240,360,'EARTH: OPEN AGAIN','SairaStencilOne',230,INK,'ms',2100);p.text(1240,500,'PLEASE WIPE YOUR TREADS','SairaStencilOne',120,INK,'ms',1800)
    p.block(250,610,2230,1800,(40,36,34),40,1.,9);p.bleed(S('city'),(0,0,1,1),300,660,1880,1090,1.05)
    wipe(p,250,1910,2230,2960);p.block(250,1910,2230,2960,(34,38,30),40,1.,9);p.text(330,2050,'SOLAR CHARGE LEVEL','Michroma',74,p.on(LED),'ls',1200)
    cx,cy=640,2480
    p.draw(lambda d:d.ellipse((cx-130,cy-130,cx+130,cy+130),outline=255,width=30),p.on(LED))
    for i in range(12):a=np.pi*i/6;p.lines([(cx+180*np.cos(a),cy+180*np.sin(a),cx+(290 if i%2 else 250)*np.cos(a),cy+(290 if i%2 else 250)*np.sin(a))],p.on(LED),28)
    for i,t in enumerate(('READY TO DANCE','FULL','SECONDS','FIRST COURSE','HUNGRY')):
        y=2130+i*158
        if i==0:p.box(1060,y,1500,y+104,p.on(LED),8)
        else:p.block(1060,y,1500,y+104,LED,0,1.,7)
        if low and i:p.lines([(x,y+98,x+60,y+6) for x in range(1070,1440,50)],TONER,5)
        p.text(1550,y+76,t,'Michroma',58,p.on(LED),'ls',620)
    p.text(1240,3150,'WALL-E TONIGHT, WITH DINNER','SairaStencilOne',150,INK,'ms',2080);p.text(1240,3300,'Bring one small treasure. Leave the plant where it is.','Oswald',92,INK,'ms',2000,wt=500)
    return p.out('door-black' if low else 'door')
def tool(p,cx,y,kind,s,col):
    """the outline of a fork, a spoon or a spork, painted round the real thing"""
    Y=lambda v:y+v*s;X=lambda v:cx+v*s;W=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(W)
    d.rounded_rectangle((X(-15),Y(190),X(15),Y(520)),int(15*s),fill=255);d.polygon([(X(-15),Y(300)),(X(15),Y(300)),(X(27),Y(510)),(X(-27),Y(510))],fill=255);d.ellipse((X(-27),Y(484),X(27),Y(538)),fill=255)
    if kind=='fork':
        d.rounded_rectangle((X(-52),Y(110),X(52),Y(216)),int(44*s),fill=255)
        for q in(-43,-14.5,14.5,43):d.rounded_rectangle((X(q-9),Y(0),X(q+9),Y(160)),int(9*s),fill=255)
    else:
        d.ellipse((X(-64),Y(4),X(64),Y(216)),fill=255)
        if kind=='spork':
            d.rectangle((X(-70),Y(-6),X(70),Y(44)),fill=0)
            for q in(-45,-15,15,45):d.polygon([(X(q-16),Y(62)),(X(q-7),Y(2)),(X(q+7),Y(2)),(X(q+16),Y(62))],fill=255)
    b=W.getbbox();m=np.asarray(W.crop((b[0]-20,b[1]-20,b[2]+20,b[3]+20)),np.float32)/255
    if p.low:e=cv2.dilate(m,np.ones((9,9),np.uint8))-m;p.paint(e,TONER,1.,b[0]-20,b[1]-20);return
    p.paint(blur(np.roll(m,(9,9),(0,1)),6),(40,24,12),.42,b[0]-20,b[1]-20,False);p.paint(blur(m,.8),col,1.,b[0]-20,b[1]-20);xx=np.linspace(-1,1,m.shape[1],dtype=np.float32)[None,:];tone(p,(1+m*(.20*np.exp(-((xx+.3)/.22)**2)-.16*np.exp(-((xx-.5)/.3)**2))).astype(np.float32),b[0]-20,b[1]-20)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else CARD_,7103,low,tex='Paper006',amt=1.2);p.CREDIT=CREDIT
    if not low:
        xx=np.arange(2480,dtype=np.float32)[None,:];tone(p,np.repeat(1+.028*np.sin(xx*2*np.pi/23),3508,0).astype(np.float32));e=np.ones((3508,2480),np.float32);tone(p,1+.05*noise(3508,2480,500,8));smudge(p,2100,3200,520,320,(70,44,26),5,.35);smudge(p,330,260,420,260,(70,44,26),6,.3)
    def sten(x,y,t,z,w=None,c=INK,a='ms'):p.text(x,y,t,'SairaStencilOne',z,p.on(c),a,w,op=.9)
    sten(1240,300,'THE SORTING',250,2100);sten(1240,420,'ONE ROBOT. SEVEN HUNDRED YEARS. ONE PROBLEM',88,2100,(120,50,24))
    wipe(p,140,520,2340,2120)
    for x0,x1,t in((140,930,'FORKS'),(980,1500,'?'),(1550,2340,'SPOONS')):
        p.block(x0,520,x1,2120,(226,196,150) if t!='?' else (250,214,70),16,1.,9);p.box(x0,520,x1,2120,p.on((110,70,36)),9,16);sten((x0+x1)//2,760 if t!='?' else 800,t,190 if t!='?' else 300,x1-x0-90)
    ST=((196,198,200),(214,214,210),(180,184,188))
    for i in range(4):tool(p,400+(i%2)*270,880+(i//2)*600,'fork',1.02,ST[i%3]);tool(p,1810+(i%2)*270,880+(i//2)*600,'spoon',1.02,ST[(i+1)%3])
    tool(p,1240,960,'spork',1.62,(240,240,236));p.text(1240,1990,'not a fork','GochiHand',88,INK,'ms',460);p.text(1240,2076,'not a spoon','GochiHand',88,INK,'ms',460)
    p.photo(S('shelf'),(0,0,1,1),1160,690,760,2600,-1.6,1.12,border=26,tapes=((-.94,-.95,34),(.94,-.95,-34)))
    for i,(t,c) in enumerate((('Keep the box.',INK),('Lose the ring.',INK),('Keep the light bulb.',INK),('Show her the boot.',(30,100,50)))):p.hand(1480,2400+i*150,t,'GochiHand',128,c,-1,i+3,820,bold=2)
    sten(1240,3200,'PUT IT IN THE MIDDLE. MOVE ON. EAT',140,2120,(150,44,26));sten(1240,3340,'WALL-E, WITH DINNER. SPORKS WELCOME',84,2000)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F);r=np.random.default_rng(60+k)
    if p.low:p.box(14,14,CW-14,F-14,TONER,8)
    else:
        C=((196,60,46),(60,110,160),(210,170,70),(90,96,100),(170,170,166),(70,120,80),(130,84,54),(220,214,200),(110,104,98),(54,58,64))
        for i in range(330):
            x,y=r.uniform(-60,CW),r.uniform(-40,F);w,h=r.uniform(40,210),r.uniform(12,46);a=r.normal(0,.10);q=C[r.integers(len(C))];P=[(x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a)) for u,v in((0,0),(w,r.uniform(-6,6)),(w+r.uniform(-8,8),h),(r.uniform(-8,8),h))];x0=int(min(u for u,_ in P));
            p.draw(lambda d:d.polygon([(u+3,v+6) for u,v in P],fill=255),(20,16,14),.6,3);p.draw(lambda d:d.polygon(P,fill=255),tuple(int(v*r.uniform(.62,1.05)) if v else 0 for v in q),1.);p.draw(lambda d:d.line([P[0],P[1]],fill=255,width=3),(250,244,230),.35)
        yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);d=np.minimum.reduce([xx,yy,CW-1-xx,F-1-yy]);tone(p,(.94-.42*np.exp(-d/20)+.06*noise(F,CW,30,k+1)).astype(np.float32))
    p.block(50,64,540,F-40,(34,32,30),12,1.,7);p.cut(S(c['st']),crop(c,462/412),462,412,295,284,lambda d,w,h:d.rounded_rectangle((0,0,w,h),8,fill=255),0,c.get('g',1.06))
    wipe(p,574,90,1110,490);p.block(574,90,1110,490,PANEL,18,1.,8);worn(p,576,92,1108,488,k+20,.8,3.)
    for x,y in((604,120),(1080,120),(604,460),(1080,460)):bolt(p,x,y,13)
    p.text(842,164,'ONE CUBE, PROPERTY OF','SairaStencilOne',38,INK,'ms',420);p.block(598,188,1086,332,(252,248,236),6,1.,6)
    p.text(842,406,c['n'],'SairaStencilOne',60,INK,'ms',470);p.text(842,458,'DO NOT COMPACT TWICE','SairaStencilOne',34,p.on((130,30,20)),'ms',420);p.text(534,F-46,SHORT,'CourierPrime-Regular',12,p.on((230,226,216)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(252,248,236),0,1.,0);p.block(0,0,CW,118,PANEL,0,1.,5);p.text(60,84,'Your directive','SairaStencilOne',66,INK,'ls',640);p.text(CW-60,82,c['n'],'SairaStencilOne',46,INK,'rs',440);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'Classified. Tell nobody.','SairaStencilOne',46,p.on((30,90,170)),'ls',1060)
def invite(k):
    p=Page(IW,IH,(10,60,130),7140+k,tex='Paper006',amt=.25);p.CREDIT=SHORT;c=CAST[k]
    yy,xx=np.mgrid[0:IH,0:IW].astype(np.float32);tone(p,(1+.9*np.exp(-(((xx-540)/620)**2+((yy-700)/760)**2))).astype(np.float32));r=np.random.default_rng(k+3)
    p.draw(lambda d:[d.ellipse((x-q,y-q,x+q,y+q),fill=255) for x,y,q in zip(r.uniform(0,IW,90),r.uniform(0,IH,90),r.uniform(1,3.4,90))],WHITE,.8)
    p.block(60,90,1020,1830,SHIP,90,.97);p.draw(lambda d:d.rounded_rectangle((82,112,998,1808),74,outline=255,width=6),(120,190,240))
    p.text(540,210,'ATTENTION, PASSENGERS','Michroma',50,AXI,'ms',800);p.text(540,334,'"TRY BLUE.','Michroma',96,(16,90,180),'ms',820);p.text(540,436,"IT'S THE NEW RED!\"",'Michroma',76,(16,90,180),'ms',840)
    p.draw(lambda d:d.rounded_rectangle((128,478,952,1100),60,fill=255),AXI,1.);p.cut(S(c['st']),crop(c,800/598,True),800,598,540,789,lambda d,w,h:d.rounded_rectangle((0,0,w,h),96,fill=255),0,c.get('g',1.06),credit=False);p.text(900,1076,SHORT,'CourierPrime-Regular',16,(240,246,250),'rs')
    p.block(150,1120,930,1252,(255,255,255),60,1.);p.draw(lambda d:d.rounded_rectangle((150,1120,930,1252),60,outline=255,width=5),AXI)
    for y,s in((1370,'CAPTAIN'),(1480,'SEATED BY')):p.text(160,y,s,'Michroma',34,AXI,'ls',250);p.lines([(430,y+20,920,y+20)],AXI,4)
    p.block(150,1570,930,1690,AXI,60,1.);p.text(540,1650,'WALL-E, WITH DINNER','Michroma',50,WHITE,'ms',680);p.text(540,1754,'PLEASE REMAIN STATIONARY. SNACKS ARE COMING','Oswald',42,AXI,'ms',760,wt=500);return p
TABLE=(34,36,50);ORDER="pressed loaf|pea smash|rice cubes|pumpkin soup|roast veg|sponge cakes|slushie"
META={'host':'a little robot who has been tidying the planet for years','door':('Door sign: the solar charge level','A worn yellow robot panel with the dusty city from the film and a charge meter that runs from hungry to ready to dance'),'show':('The spork problem','A cardboard sorting chart for forks, spoons and the one in the middle, with the shelf of treasures from the film'),'place':('Compacted cube place cards','Six cubes of compacted rubbish with a photo set in, and a directive on the back'),'game':('Beep talk','Get a message across using only beeps and gestures, then cubes for the food'),'whole':'The WALL-E kit laid out flat: a solar charge door sign, the spork sorting chart, compacted cube place cards, a beep talk game card and a cruise ship advert invite','inside':['A solar charge meter for the door','The spork sorting chart','A compacted cube and a directive for each guest','A beep talk card for the table',"A cruise ship advert for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
