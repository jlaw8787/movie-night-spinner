"""Total Recall (1990). A construction worker buys a memory holiday to Mars and finds out he might really be a secret agent.
Showpiece: the walk through X-ray scanner. Door: a Mars colony airlock. Place: a colony passport. Game: real or Rekall. Invite: the ego trip screen at Rekall."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Total Recall (1990)";KEY='total-recall-1990';PRE='tr'
STILLS={'quaid':(26,),'lori':(58,),'melina':(3,),'chair':(55,),'yellow':(47,),'mars':(44,),'xray':(59,)
}
CREDIT="Total Recall (1990), TriStar Pictures. Still via TMDB.";SHORT='Total Recall (1990). Still via TMDB.'
INK=(24,18,16);RUST=(186,58,34);TEAL=(30,128,138);CREAM=(244,236,226);DARK=(36,16,12);SAND=(226,170,120)
S=lambda i:f'tr-{i}'
SCAN=(110,236,220);PASS=(120,34,30);PAPERP=(236,222,204)
stock=lambda k:PAPERP
NAME=dict(x=500,y=276,w=600,s=112)
FIELDS=dict(guest=dict(x=540,y=440,w=860,s=124,f='felt',rot=-.6,col=[220,255,250],a='m'),host=dict(x=360,y=1560,w=600,s=84,col=[220,255,250]),day=dict(x=360,y=1670,w=330,s=84,col=[220,255,250]),time=dict(x=760,y=1670,w=210,s=84,col=[220,255,250]))
CAST=[dict(n='Quaid',st='quaid',f=(0.58, 0.34, 0.66),job='You are not sure who you really are. Answer every question tonight with a question of your own.'),
 dict(n='Lori',st='lori',f=(0.47, 0.4, 0.78),job="You are the perfect host, maybe. Top up everyone's drink with a big smile."),
 dict(n='Melina',st='melina',f=(0.6, 0.36, 0.62),job='You are tough and you say it straight. Give an honest review of every dish.'),
 dict(n='The Memory Chair',st='chair',f=(0.5, 0.46, 0.86),job='You hand out memories. Tell the table about a holiday nobody here believes you took.'),
 dict(n='The Tourist',st='yellow',f=(0.57, 0.42, 0.82),job='You are here for two weeks. Whatever anyone asks you, the first answer is always two weeks.'),
 dict(n='Mars',st='mars',f=(0.62, 0.5, 0.96),job='You are the big red planet. Point out anything red on the table, out loud.')]
GSTOCK=[CREAM,(238,226,212)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def planet(p,x,y,s=1.):
    """a little red planet with craters, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-22*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-10*s,y-12*s,x-2*s,y-4*s),outline=255,width=2),INK,1.)
    p.draw(lambda d:d.ellipse((x+4*s,y+2*s,x+14*s,y+12*s),outline=255,width=2),INK,1.)
    p.lines([(x-30*s,y+6*s,x+30*s,y-6*s)],INK,2)
IDEAS=['Your first job','A holiday','A time you got lost','Your worst meal','A famous person you met','A school memory','A time you won something','A pet','A wedding you went to','A big storm']
def card(p,n):
    c1=(RUST,TEAL)[n];c2=(TEAL,RUST)[n]
    p.text(90,240,'Real or Rekall?','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TELL A MEMORY. THE TABLE GUESSES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Before you start, secretly flip a coin. Heads, tell a true memory. Tails, make one up and sell it. Keep it short. Everyone else votes: real or Rekall? Each right guess scores a point. You score a point for every person you fool.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,800,'MEMORY IDEAS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(IDEAS):
        x=110+(i%2)*740;y=880+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PLANETS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(170,150,140),2)
        for q in range(5):planet(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points works the late shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(150,66,40),9401,low,tex='Paper006',amt=1.5);p.CREDIT=CREDIT;D=p.on(DARK);C=p.on(CREAM)
    p.draw(lambda d:(hazard(d,0,0,2480,190,110),hazard(d,0,3318,2480,3508,110)),p.on((240,186,50)))
    p.box(120,270,2360,3240,D,22,120);p.draw(lambda d:[d.ellipse((x-34,y-34,x+34,y+34),outline=255,width=12) for x in(230,2250) for y in(380,1000,1700,2420,3120)],D)
    p.text(1240,620,'AIRLOCK 7','SairaStencilOne',340,C,'ms',1700);p.text(1240,760,'VENUSVILLE, MARS','Oswald',100,C,'ms',1700,wt=600,sp=14)
    p.cut(S('mars'),(.18,0,.98,1),1330,1330,1240,1550,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.3,credit=False);p.draw(lambda d:[d.ellipse((1240-r,1550-r,1240+r,1550+r),outline=255,width=w) for r,w in((720,56),(742,10))],D)
    for a in np.linspace(0,2*np.pi,13)[:-1]:p.cut_dot(1240+692*np.cos(a),1550+692*np.sin(a),17,(200,120,80) if not low else WHITE,TONER,5)
    p.text(1240,2500,'CLOSE THIS DOOR BEFORE','SairaStencilOne',150,C,'ms',1900);p.text(1240,2670,'YOU OPEN THE OVEN','SairaStencilOne',150,C,'ms',1900)
    p.text(1240,2830,'We only have the one lot of air.','BarlowCondensed-Medium',112,C,'ms',1900);p.text(1240,3080,'TOTAL RECALL TONIGHT, WITH DINNER','Oswald',118,p.on((255,206,110)),'ms',1950,wt=600)
    p.text(2210,3200,CREDIT,'CourierPrime-Regular',20,C,'rs')
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(6,14,18),9403,low,tex='Paper001',amt=.2);p.CREDIT=CREDIT
    a=p.still(S('xray'),(.3,.02,.773,1),2480,2920,1.55,5,1.,True)
    if low:a=255-a.mean(2,keepdims=True)*np.ones(3,np.float32)
    p.C[290:3210]=a
    lw=p.low;p.low=False;H=SCAN if not low else TONER;T='ShareTechMono'
    p.lines([(x,290,x,3210) for x in range(124,2480,248)]+[(0,y,2480,y) for y in range(290,3211,248)],(24,70,74) if not low else (190,190,190),3)
    p.block(0,0,2480,290,(18,34,40) if not low else (250,250,250),0,1.);p.block(0,3210,2480,3508,(18,34,40) if not low else (250,250,250),0,1.)
    p.text(110,196,'SECURITY SCAN','Michroma',120,H,'ls',1500);p.text(2370,130,'GATE 4',T,70,H,'rs');p.text(2370,220,'KEEP WALKING',T,70,(250,90,70) if not low else TONER,'rs')
    def tag(x,y,t,b,tx,ty,red=False):
        c=(250,90,70) if red and not low else H;w=max(width(t,T,72),width(b,T,54))+60
        path(p,[(tx,ty),(x+w/2,y+60)],c,6);p.block(x,y,x+w,y+190,(6,22,26) if not low else (250,250,250),0,1.);p.box(x,y,x+w,y+190,c,6);p.text(x+30,y+84,t,T,72,c,'ls');p.text(x+30,y+154,b,T,54,c,'ls')
    tag(130,520,'HEAD','memories: two sets',1010,1120);tag(1580,760,'JAW','ready for dinner',1290,1430);tag(110,1960,'STOMACH','empty since Earth',1130,2230);tag(1540,2010,'HIP','we need to talk about that',1290,2420,True);tag(110,2960,'HANDS','washed, we hope',640,2790)
    p.text(110,3340,'RESULT: ONE GUEST, POSSIBLY SOMEBODY ELSE',T,86,H,'ls',2260);p.text(110,3440,'Please leave metal objects at the door. Forks are allowed.','BarlowCondensed-Medium',74,H,'ls',2260);p.low=lw
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:
        for j in range(12):path(p,[(x,40+j*44+9*np.sin(x/34+j)) for x in range(0,CW+20,16)],(222,200,178),3)
    p.block(0,0,CW,92,PASS,0,1.);p.text(50,72,'COLONY PASSPORT','SairaStencilOne',62,p.on((240,206,140)),'ls',640);p.text(1130,70,'MARS','SairaStencilOne',62,p.on((240,206,140)),'rs')
    p.photo(S(c['st']),face(c['f'],.86),310,330,246,296,0,1.12,border=14,credit=False);p.stamp('ADMITTED',246,508,-3,38,(40,90,150))
    p.text(500,150,'NAME','Oswald',34,p.on(PASS),'ls',wt=600);p.lines([(500,296,1120,296)],INK,4)
    p.text(500,344,'TRAVELLING AS','Oswald',34,p.on(PASS),'ls',wt=600);p.text(500,406,c['n'],'CourierPrime-Bold',58,INK,'ls',610)
    p.text(500,500,'<'.join(['MARS']+c['n'].upper().split())+'<<<<<<<<<<<<<<'[:26-len(c['n'])],'ShareTechMono',46,INK,'ls',620)
def back(p,k,c):
    p.block(0,0,CW,F,PASS,0,1.,0);W=p.on(WHITE);p.text(60,112,'WHO YOU REALLY ARE','SairaStencilOne',72,p.on((240,206,140)),'ls',740);p.text(1120,110,c['n'],'Oswald',46,W,'rs',320,wt=600);p.lines([(60,140,1120,140)],p.on((240,206,140)),5);job(p,c,60,180,1060,60,'BarlowCondensed-Medium',W,lead=1.24);p.text(60,500,'Or is that just what they told you?','BarlowCondensed-Medium',48,p.on((240,206,140)),'ls',1060)
OPT=[('A-14','MILLIONAIRE PLAYBOY'),('A-15','SPORTS HERO'),('A-16','INDUSTRIAL TYCOON'),('A-17','SECRET AGENT'),('A-18','DINNER GUEST')]
def invite(k):
    p=Page(IW,IH,(8,44,54),9440+k,tex='Paper001',amt=.2);p.CREDIT=SHORT;C=SCAN;T='Michroma'
    if 1:p.C[::6]*=.86
    p.box(40,40,1040,1880,C,8,40);p.text(540,160,'PICK YOUR EGO TRIP',T,60,C,'ms',880);p.text(540,230,'MEMORY HOLIDAY FOR',T,30,C,'ms',880);p.lines([(100,470,980,470)],C,4)
    for i,(a,b) in enumerate(OPT):
        y=580+i*92
        if i==4:p.block(90,y-64,990,y+24,C,6,1.)
        cc=(8,44,54) if i==4 else C;p.text(116,y,a,T,42,cc,'ls');p.text(330,y,b,T,42,cc,'ls',620)
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'],560/480),110,1010,520,446,1.14);p.box(110,1010,630,1456,C,6)
    p.text(670,1070,'TRAVEL PARTNER',T,28,C,'ls',310);p.text(670,1140,CAST[k]['n'],'Oswald',64,WHITE,'ls',310,wt=600)
    for i,t in enumerate(('Brunette or blonde:','pasta or rice?','Side effects: none','that you will recall')):p.text(670,1230+i*62,t,'BarlowCondensed-Medium',46,C,'ls',320)
    for y,s in((1560,'HOST'),(1670,'WHEN')):p.text(110,y,s,T,36,C,'ls');p.lines([(350,y+18,980,y+18)],C,3)
    p.text(540,1780,'TOTAL RECALL, AFTER DINNER','Oswald',58,WHITE,'ms',880,wt=600);p.text(540,1838,'Please do not wake up before dessert','BarlowCondensed-Medium',42,C,'ms',880);return p
TABLE=(46,20,14);ORDER="memory chips|nachos|red rock dip|red beans and rice|colony stew|meringue|blood orange martini"
META={'host': 'the travel agent at Rekall', 'door': ('Door sign: the airlock', 'A rusty Mars colony airlock with a still of the red planet in the window. Close this door before you open the oven.'), 'show': ('The X-ray scanner', 'The walk through security scanner with a full length still, and a tag for everything it found'), 'place': ('Colony passport place cards', 'Six Mars passport pages with a photo and a stamp, and who you really are on the back'), 'game': ('Real or Rekall?', 'Tell a memory, true or made up, and the table guesses which, then planets for the food'), 'whole': 'The Total Recall kit laid out flat: a Mars airlock door sign, the X-ray scanner, colony passport place cards, a real or Rekall game card and an ego trip screen', 'inside': ['The airlock for the door', 'The X-ray scanner', 'A colony passport and a secret identity for each guest', 'A real or Rekall card for the table', "An ego trip screen for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
