"""Die Hard (1988). The Christmas party on 30, and one guest who came in his socks. Then not even those.
Showpiece: the vault door, all seven locks. Door: tower security. Place: visitor passes. Game: climb the building. Invite: the party memo."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Die Hard (1988)';KEY='die-hard-1988';PRE='diehard'
STILLS={
 'sparks':(22,),
 'tower':(15, 0.16, 0, 0.72, 1),
 'dock':(27, 0, 0, 0.56, 1),
 'vent':(44,),
 'hans':(57,),
 'hans2':(55,),
 'holly':(59,),
 'hostage':(60,),
 'powell':(14,),
 'argyle':(58,),
 'tony':(46,)
}
CREDIT='Die Hard (1988), 20th Century Fox. Still via TMDB.';SHORT='Die Hard (1988). Still via TMDB.'
INK=(24,26,30);RD=(196,28,30);CON=(206,208,206);BP=(24,62,112);LINE=(214,230,244);GRN=(26,92,66);PAPER=(244,243,238);DUSK=(240,150,70)
S=lambda i:f'diehard-{i}'
CAST=[dict(n='John McClane',st='vent',crop=(0.25,0.1,0.8,0.75),g=1.15,fl='VENTS',job='You are not meant to be here. Take your shoes off at some point tonight and complain about it for an hour.'),
 dict(n='Hans Gruber',st='hans',crop=(0.38,0.0,0.92,0.55),g=1.1,fl='30',job='You are very well dressed and slightly disappointed in everybody. Make one calm announcement to the room.'),
 dict(n='Holly Gennaro',st='holly',crop=(0.32,0.3,0.75,0.75),g=1.15,fl='30',job='You run this place. Quietly fix three things at dinner before anyone notices they were wrong.'),
 dict(n='Al Powell',st='powell',crop=(0.74,0.03,1.0,0.6),g=1.15,fl='STREET',job='You are the only one who believes them. Back up whatever the person on your left says. Bring snack cakes.'),
 dict(n='Argyle',st='argyle',crop=(0.0,0.55,0.26,1.0),g=1.45,fl='P3',job='You have no idea anything has happened. Choose the music. Be surprised by everything after dessert.'),
 dict(n='Tony',st='tony',crop=(0.05,0.05,0.5,0.55),g=1.05,fl='LIFT 2',job='You went first. Say nothing until somebody asks if you are all right. Then hold up a sign.')]
stock=lambda k:PAPER
NAME=dict(x=52,y=262,w=640,s=138)
GSTOCK=[PAPER,(226,232,226)]
DISH=dict(x=90,y=(2094,2196),w=560,s=44)
FIELDS=dict(guest=dict(x=300,y=742,w=700,s=136,f='felt',rot=.6,col=[26,25,30]),host=dict(x=300,y=882,w=700,s=100),day=dict(x=300,y=1010,w=420,s=100),time=dict(x=800,y=1010,w=210,s=100))
def door(low):
    p=Page(2480,3508,PAPER,71,low);p.CREDIT=CREDIT
    p.bleed(S('tower'),(.46,.0,1,1),0,0,1000,3508,1.0)
    p.block(1080,150,2360,330,INK,low=6);p.text(1720,242,'TOWER SECURITY','Michroma',92,p.on(WHITE),'mm',1180)
    p.text(1080,690,'PARTY','ArchivoBlack',380,INK,'ls',1280);p.text(1080,1010,'ON 30','ArchivoBlack',380,RD,'ls',1280)
    p.lines([(1080,1090,2360,1090)],INK,10)
    for i,(a,b) in enumerate((('LIFTS','some'),('PHONES','no'),('LIGHTS','for now'),('SHOES','keep them on'),('VENTS','occupied'),('ROOF','do not'),('DINNER','yes'))):y=1250+i*170;p.text(1080,y,a,'ArchivoBlack',92,INK,'ls');p.text(2360,y,b,'CourierPrime-Bold',92,RD if i in(1,5) else INK,'rs',760);p.lines([(1080,y+44,2360,y+44)],INK,4)
    p.text(1080,2560,'DIE HARD TONIGHT,','ArchivoBlack',150,INK,'ls',1280);p.text(1080,2710,'WITH DINNER','ArchivoBlack',150,INK,'ls',1280)
    p.para(1080,2790,'Sign in at the desk. If nobody is at the desk, that is how it starts.','CourierPrime-Regular',72,1280)
    p.hand(1080,3230,'yes it is a Christmas film',size=150,rot=3,seed=4,w=1260,col=RD);p.hand(1080,3370,'come out to the coast, have a few laughs',size=120,rot=2,seed=7,w=1280);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,BP,73,low,folds=(1754,),amt=.8);p.CREDIT=CREDIT;L=p.on(LINE);cx,cy,R=1240,1330,820
    if not low:p.draw(lambda d:[d.line((x,0,x,3508),fill=255,width=2) for x in range(0,2480,80)]+[d.line((0,y,2480,y),fill=255,width=2) for y in range(0,3508,80)],LINE,.13)
    p.box(80,80,2400,3428,L,7);p.box(104,104,2376,3404,L,3)
    p.text(170,240,'VAULT, 30TH FLOOR','Michroma',104,L,'ls',1500);p.text(170,320,'SEVEN LOCKS. ALLOW TWO AND A HALF HOURS','Michroma',40,L,'ls',1500);p.text(2310,240,'SHEET 7 OF 7','Michroma',46,L,'rs');p.text(2310,310,'NOT TO LEAVE THE BUILDING','Michroma',30,L,'rs')
    ci=lambda d,r,w=6:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=w)
    p.draw(lambda d:[ci(d,R,14),ci(d,R-50,5),ci(d,R-190,10),ci(d,R-214,4),ci(d,300,10),ci(d,250,4),ci(d,86,12)],L)
    p.draw(lambda d:[d.line((cx+86*np.cos(a),cy+86*np.sin(a),cx+470*np.cos(a),cy+470*np.sin(a)),fill=255,width=26) or d.ellipse((cx+470*np.cos(a)-34,cy+470*np.sin(a)-34,cx+470*np.cos(a)+34,cy+470*np.sin(a)+34),fill=255) for a in np.arange(.3,6.5,2*np.pi/5)],L)
    p.draw(lambda d:[d.ellipse((cx+(R-120)*np.cos(a)-16,cy+(R-120)*np.sin(a)-16,cx+(R-120)*np.cos(a)+16,cy+(R-120)*np.sin(a)+16),outline=255,width=5) for a in np.linspace(0,2*np.pi,28,endpoint=False)],L)
    for i in range(7):
        a=-np.pi/2+2*np.pi*i/7;x,y=cx+(R-120)*np.cos(a),cy+(R-120)*np.sin(a)
        if low:
            q=np.s_[int(y-74):int(y+74),int(x-74):int(x+74)];p.C[q]=250
        p.cut_dot(x,y,70,WHITE if i<6 else (250,206,90),L if low else INK,8);p.text(x,y+4,str(i+1),'ArchivoBlack',90,INK,'mm')
        if i<6:p.strike([(x-62,y+44),(x+66,y-50)],RD,16)
    # dimension line
    p.lines([(cx-R,2240,cx+R,2240),(cx-R,2200,cx-R,2280),(cx+R,2200,cx+R,2280)],L,5);p.block(cx-310,2205,cx+310,2275,BP if not low else (250,250,250),low=0);p.text(cx,2242,'WIDER THAN A PIANO','Michroma',36,L,'mm')
    T=(('1','Code key','six people know it. he will not say'),('2 to 5','Mechanical','drill. bring snacks'),('6','Somewhere in the middle','also drill. also snacks'),('7','Electromagnetic','cannot be cut from here. needs a miracle'))
    for i,(a,b,c) in enumerate(T):
        y=2440+i*128;p.lines([(170,y+40,1420,y+40)],L,3);p.text(170,y,a,'ArchivoBlack',62,L,'ls');p.text(400,y-26,b,'Michroma',40,L,'ls',1000);p.text(400,y+22,c,'CourierPrime-Bold',40,L,'ls',1020)
    p.hand(170,3060,'the FBI will turn the power off for us','NothingYouCouldDo',84,p.on((255,226,130)),1,3,1240);p.hand(170,3170,'they cannot help themselves. H.','NothingYouCouldDo',84,p.on((255,226,130)),1,4,1240)
    p.text(170,3330,'WHEN IT OPENS: DESSERT','ArchivoBlack',84,p.on((250,206,90)),'ls',1240)
    p.photo(S('sparks'),(.05,.0,1,1),760,470,1930,2600,2.2,1.05,border=30,tapes=((0,-1,88),));p.photo(S('dock'),(.0,.0,1,1),620,560,1920,3090,-2,1.25,border=30,tapes=((0,-1,92),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.text(56,96,'HOLIDAY PARTY','Michroma',50,RD,'ls',600);p.text(56,136,'VISITOR. MUST BE WORN AT ALL TIMES','Oswald',28,INK,'ls',600,500,2)
    p.lines([(56,300,690,300)],INK,5);p.block(500,18,680,46,(190,190,186),14,low=4)
    p.bleed(S(c['st']),c['crop'],740,40,400,300,c['g'],credit=True);p.box(740,40,1140,340,INK,5)
    p.block(0,380,CW,F,(RD,INK,GRN,(30,54,98),DUSK,(92,96,100))[k],low=0)
    if p.low:p.lines([(0,380,CW,380)],TONER,6)
    p.text(56,494,c['n'].upper(),'ArchivoBlack',88,p.on(WHITE),'ls',700);p.text(CW-50,428,'FLOOR','Oswald',30,p.on(WHITE),'rm',wt=600,sp=3);p.text(CW-50,512,c['fl'],'ArchivoBlack',72,p.on(WHITE),'rs',320)
def back(p,k,c):
    p.lines([(56,140,CW-56,140)],INK,8);p.text(56,108,"TONIGHT YOU'RE",'Michroma',42,RD,'ls');p.text(CW-56,112,c['n'].upper(),'ArchivoBlack',76,INK,'rs',540)
    job(p,c,56,172,1068,52);p.text(56,506,'Keep this channel clear.','CourierPrime-Bold',38,RD,'ls')
MO=[('Somebody makes fists with his toes',2),('A teddy bear in a limousine',2),('Everyone out of their offices',3),('A sweatshirt with a message on it',4),('Somebody lands on a police car',4),('A lift shaft gets a chair',4),('Shoot the what?',3),('A lighter in a vent',3),('A snack cake gets blamed',2),('A fire hose is not long enough',5),('The seventh lock',4),('A watch comes undone',4)]
def card(p,n):
    c1=(RD,GRN)[n];x0,x1=1230,1560;y0,h=130,51
    # the tower: 40 floors to colour in
    p.lines([(x0+165,40,x0+165,104)],INK,8);p.lines([(x0+60,104,x1-60,104)],INK,16)
    for i in range(40):
        y=y0+i*h;f=40-i;p.box(x0,y,x1,y+h,INK,3);p.draw(lambda d:[d.rectangle((x0+76+q*40,y+13,x0+100+q*40,y+h-13),outline=255,width=2) for q in range(6)],INK)
        p.text(x0+38,y+h/2+1,str(f),'ArchivoBlack',28,c1 if f==30 else INK,'mm')
    p.text(x0-20,y0+10*h+h/2,'party','ReenieBeanie',70,c1,'rm');p.text(x0-20,y0+h/2,'roof','ReenieBeanie',70,c1,'rm')
    p.lines([(x0-40,y0+40*h+4,x1+40,y0+40*h+4)],INK,12)
    p.text(90,290,'Take','ArchivoBlack',176,c1,'ls',1000);p.text(90,480,'the stairs','ArchivoBlack',176,c1,'ls',1000);p.text(90,590,'DIE HARD, FLOOR BY FLOOR','Michroma',42,INK,'ls',960)
    p.text(90,690,'GUEST','ArchivoBlack',42,INK,'ls');p.lines([(280,694,1040,694)],INK,4);p.para(90,722,'See it, call it, climb it. Colour in that many floors from the ground up. Highest up at the credits wins.','CourierPrime-Regular',40,960)
    for i,(t,v) in enumerate(MO):y=912+i*78;p.box(90,y,152,y+62,INK,5);p.text(121,y+33,'+'+str(v),'ArchivoBlack',34,INK,'mm');p.text(180,y+32,t,'Oswald',48,INK,'lm',900,500)
    p.text(90,1910,'Highest up picks the next film.','Oswald',50,c1,'ls',980,600);p.text(90,1970,'Lowest one takes the bins down.','Oswald',50,INK,'ls',980,600)
    # signal bars for the food
    p.lines([(90,2000,1120,2000)],INK,6)
    for i in(0,1):
        for q in range(5):x=700+q*88;b=DISH['y'][i]+10;t=28+q*11;p.box(x,b-t,x+62,b,INK,5);p.text(x+31,b-t/2 if q>1 else b-t/2,str(q+1),'ArchivoBlack',24+q*2,INK,'mm')
    p.text(90,2286,'HOW IS THE FOOD COMING THROUGH?','Michroma',36,INK,'ls',1050);p.text(GW-90,2330,'Out here by the fax machine, over.','CourierPrime-Regular',36,INK,'rs')
IST=['vent', 'hans2', 'hostage', 'powell', 'argyle', 'tony'];ICR=[(0,0.1,1,0.9),(0,0,1,0.8),(0,0.1,1,0.75),(0,0,1,0.8),(0,0.15,1,0.95),(0,0,1,0.8)];IG=[1.15, 1.15, 1.15, 1.2, 1.1, 1.05]
INT=['bring slippers','a nice suit, please','bring the good watch','bring snack cakes, all of them','park downstairs and wait','festive jumpers welcome']
def invite(k):
    p=Page(IW,IH,PAPER,120+k);p.CREDIT=SHORT
    p.block(0,0,IW,150,INK);p.text(60,82,'INTERNAL MEMO','Michroma',62,WHITE,'lm',640);p.text(1020,82,'24 DEC','Michroma',44,(250,206,90),'rm')
    p.text(540,330,'CHRISTMAS EVE','ArchivoBlack',150,RD,'ms',960);p.text(540,460,'IN ALL BUT DATE','ArchivoBlack',150,INK,'ms',960);p.lines([(60,520,1020,520)],INK,8)
    for y,t in((730,'TO'),(870,'FROM'),(998,'WHEN')):p.text(60,y,t,'ArchivoBlack',44,INK,'ls');p.lines([(280,y+24,1020,y+24)],INK,3)
    p.bleed(S(IST[k]),ICR[k],60,1090,960,430,IG[k]);p.box(60,1090,1020,1520,INK,6)
    p.text(60,1600,'RE: DINNER AND A FILM. YOU ARE DOWN AS','CourierPrime-Bold',40,INK,'ls',960);p.text(540,1722,CAST[k]['n'].upper(),'ArchivoBlack',110,RD,'ms',960);p.hand(540,1840,INT[k],size=92,rot=.8,seed=k,w=900,a='m');return p
TABLE=(74,80,86);ORDER='roast beef|teriyaki|sushi|canap'
META={'host':'the front desk','door':('Door sign: party on 30','Tower security. Party on 30. Lifts, some. Vents, occupied. Die Hard tonight, with dinner.'),'show':('The vault door, all seven locks','A blueprint of the vault door with six of the seven locks crossed off, two photos and a note from Hans'),'place':('Visitor pass place cards with a secret job','Six party visitor passes to cut and fold, a photo on the front and a secret job on the back'),'game':('Take the stairs','A forty floor tower to colour in, a few floors for each moment you call, then score the food'),'whole':'The Die Hard kit laid out flat: the tower security sign, the vault blueprint, visitor passes, a tower to climb and a phone invite','inside':['A tower security sign for the door','The vault door on a blueprint, six locks down','A visitor pass and a secret job for each guest','A tower each to climb, floor by floor','A party memo for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
