"""Jaws (1975). Amity Island, the week of the Fourth.
Showpiece: the council's beach notice, changed five times. Door: the hand painted no swimming board. Place: island ferry tickets. Game: beach bingo. Invite: a holiday postcard."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Jaws (1975)';KEY='jaws-1975';PRE='jaws'
CREDIT='Jaws (1975), Universal Pictures. Still via TMDB.';SHORT='Jaws (1975). Still via TMDB.'
NAVY=(20,50,92);RD=(202,44,38);SAND=(248,238,214);YEL=(250,200,48);SEA=(58,128,152)
S=lambda i:f'jaws-{i}'
CAST=[dict(n='Chief Brody',st=24,crop=(.15,.0,.75,.92),g=1.1,job='You hate the water. Turn down every glass you are offered tonight, and say why.'),
 dict(n='Matt Hooper',st=36,crop=(.10,.0,.72,.95),g=1.1,job='You are the expert. Correct three people, kindly, with facts. Measure something on the table.'),
 dict(n='Quint',st=96,crop=(.0,.05,.56,.95),g=1.15,job='When you want the room, make a noise nobody can stand. Then name your price for the dishes.'),
 dict(n='The Mayor',st=39,crop=(.42,.0,1,.95),g=1.1,job='Nothing is wrong. Whatever goes wrong tonight, tell everyone it is a beautiful evening.'),
 dict(n='Ellen Brody',st=84,crop=(.22,.05,.75,.95),g=1.3,job='You are new on the island. Ask three people what it takes to be a local. Argue with the answers.'),
 dict(n='The Shark',st=67,crop=(.03,.0,.55,.75),g=1.1,job='Hum two notes. Then take one bite off somebody else\'s plate. Do it before they work it out.')]
TIX=[(250,214,120),(176,214,222),(244,178,150),(206,222,176),(238,214,226),(222,226,230)]
stock=lambda k:TIX[k]
NAME=dict(x=680,y=268,w=420,s=128)
GSTOCK=[(252,232,170),(200,226,232)]
DISH=dict(x=110,y=(2110,2204),w=870,s=46)
FIELDS=dict(guest=dict(x=640,y=1420,w=370,s=140,f='felt',rot=1,col=[26,25,30]),day=dict(x=70,y=1330,w=330,s=88),time=dict(x=410,y=1330,w=150,s=88),host=dict(x=130,y=1700,w=430,s=100))
def board(p,seed):
    """white paint on boards, a few summers old"""
    if p.low:return
    for y in range(0,p.H,438):
        p.C[y:y+6]*=.80;p.C[y+6:y+14]*=.94
    q=noise(p.H//30,p.W,2.2,seed);q=cv2.resize(q,(p.W,p.H),interpolation=cv2.INTER_CUBIC);p.C*=(1-.022*np.clip(q,-2,2))[...,None]
def door(low):
    p=Page(2480,3508,(243,242,234),12,low);p.CREDIT=CREDIT;board(p,4)
    if not low:
        for x,y in((90,90),(2390,90),(90,3418),(2390,3418)):p.draw(lambda d:d.ellipse((x-22,y-22,x+22,y+22),fill=255),(120,116,108))
    p.text(1240,560,'NO SWIMMING','PermanentMarker',420,RD,'ms',2200,rot=.8);p.text(1240,860,'HAZARDOUS AREA','PermanentMarker',250,(24,24,28),'ms',2000,rot=-.6)
    p.bleed(S(56),(.0,.0,1,1),0,1000,2480,1330,1.12);p.lines([(0,1000,2480,1000),(0,2330,2480,2330)],(24,24,28),12)
    p.text(1240,2680,'KITCHEN OPEN','PermanentMarker',330,NAVY,'ms',2100,rot=.6)
    p.text(1240,2905,'by order of the Amity P.D.','PermanentMarker',130,(24,24,28),'ms',1900)
    p.lines([(300,2990,2180,2990)],RD,10)
    p.text(1240,3190,'JAWS TONIGHT, WITH DINNER','Oswald',150,TONER,'ms',2000,600,4)
    p.hand(1240,3360,"we're going to need a bigger table",size=140,rot=-1,seed=9,a='m');return p.out('door-black' if low else 'door')
ROWS=(('CLOSED','the Chief','Something in the water.'),('OPEN','the Mayor','Boating accident. All fine.'),('CLOSED','town meeting','For 24 hours only.'),('OPEN','the Mayor','They caught a shark.'),('OPEN','the Mayor','Wrong shark. Also the holiday.'))
def show(low):
    p=Page(2480,3508,(250,244,226),24,low,folds=(1200,2370));p.CREDIT=CREDIT
    p.block(90,90,2390,3418,(250,244,226),low=0);p.box(90,90,2390,3418,NAVY,12);p.box(120,120,2360,3388,NAVY,4)
    p.text(1240,300,'TOWN OF AMITY','Bevan',190,NAVY,'ms',2000,sp=8);p.text(1240,400,'OFFICE OF THE MAYOR AND SELECTMEN','Oswald',62,NAVY,'ms',wt=500,sp=10)
    p.block(180,460,2300,740,NAVY);p.text(1240,602,'BEACH NOTICE','Bevan',220,p.on(SAND),'mm',1900,sp=10)
    y=800;X=(180,760,1180,2300)
    for x,t in zip(X,('THE BEACH IS','SAYS WHO','REASON GIVEN')):p.text(x+24,y+42,t,'Oswald',48,NAVY,'lm',wt=600,sp=3)
    y=890;h=186
    p.lines([(180,y+i*h,2300,y+i*h) for i in range(6)]+[(x,890,x,y+5*h) for x in X],NAVY,5)
    for i,(a,b,c) in enumerate(ROWS):
        yy=y+i*h;p.stamp(a,470,yy+h/2,(-4,3,-2,5,-3)[i],100,RD if a=='CLOSED' else (34,120,72));p.text(784,yy+h/2,b,'SpecialElite',62,TONER,'lm',380);p.text(1204,yy+h/2,c,'SpecialElite',62,TONER,'lm',1060)
    for i in range(4):p.strike([(215,y+i*h+130),(420,y+i*h+80),(740,y+i*h+58)],TONER,10)
    p.photo(S(89),(.0,.0,1,1),1060,680,760,2300,-2,1.1,tapes=((-.9,-1,40),(.9,-1,-42)))
    p.photo(S(38),(.03,.0,.97,1),960,560,1780,2170,1.8,1.12,tapes=((0,-1,88),))
    p.slip(1790,2720,980,330,-1.5,(255,240,150),lambda q:(q.hand(50,120,'wrong shark. I measured it.','NothingYouCouldDo',84,BIRO,0,3,880),q.hand(50,230,'nobody listened. M. Hooper','NothingYouCouldDo',84,BIRO,0,4,880)),7)
    p.hand(210,2880,'ten thousand. for that you get the lot.','WaitingfortheSunrise',120,PENCIL,1,5,1100);p.hand(210,2990,'Quint',size=130,col=PENCIL,rot=2,seed=6)
    p.lines([(180,3080,2300,3080)],NAVY,6);p.text(1240,3190,'THE WATER IS LOVELY. PLEASE STAY FOR LUNCH.','Oswald',84,NAVY,'ms',2060,600,4)
    p.text(1240,3300,'This notice replaces the last notice, which replaced the one before it.','SpecialElite',46,TONER,'ms',2060);return p.out('show-black' if low else 'show')
def front(p,k,c):
    # a ferry ticket: stub, photo, then the bit you keep
    p.block(0,0,104,F,NAVY,low=0);p.text(54,F/2,'AMITY FERRY','Bevan',58,p.on(TIX[k]),'mm',500,rot=90,sp=2);p.lines([(116,y,116,y+14) for y in range(0,F,28)],NAVY,5)
    p.bleed(S(c['st']),c['crop'],140,34,470,F-68,c['g']);p.box(140,34,610,F-34,NAVY,6)
    p.text(646,78,'ADMIT ONE','Bevan',70,NAVY,'lm',470,sp=3);p.lines([(646,120,1140,120),(646,300,1140,300)],NAVY,5);p.text(646,144,'PASSENGER','Oswald',28,NAVY,'lm',wt=600,sp=3)
    p.text(646,324,'TRAVELLING AS','Oswald',28,NAVY,'lm',wt=600,sp=3);p.text(646,424,c['n'].upper(),'Bevan',76,RD,'ls',490)
    p.text(646,496,'ONE WAY','Oswald',42,NAVY,'ls',wt=600,sp=2);p.text(1140,496,f'No. 19750{k+1}','CourierPrime-Bold',38,NAVY,'rs')
def back(p,k,c):
    p.text(60,86,"TONIGHT YOU'RE",'Oswald',38,NAVY,'lm',wt=600,sp=3);p.text(1120,88,c['n'].upper(),'Bevan',74,RD,'rm',700);p.lines([(60,142,1120,142),(60,452,1120,452)],NAVY,6)
    job(p,c,60,178,1060);p.text(60,506,'Not valid for swimming.','Oswald',34,NAVY,'ls',wt=500)
B=['Two notes of music','A kid copies his dad','Nails down a blackboard','A jacket with anchors on it','A yellow barrel goes under','They blame a boat','Kids with a cardboard fin','Men compare scars','Everyone sings','The billboard gets a fin','The wrong shark','Chum over the side','A paper cup gets crushed','The radio gets smashed','Cards for one','A bigger boat']
B[12]='A cup gets crushed'
GAMES=3        # six different bingo cards, or everyone wins at once
def card(p,n):
    p.block(0,0,GW,330,NAVY if n%2==0 else RD,low=0)
    if not p.low:p.draw(lambda d:(d.ellipse((1330,50,1560,280),fill=255),[d.polygon([(1445+150*np.sin(a-.09),165-150*np.cos(a-.09)),(1445+190*np.sin(a),165-190*np.cos(a)),(1445+150*np.sin(a+.09),165-150*np.cos(a+.09))],fill=255) for a in np.arange(0,6.28,.3927)]),YEL)
    p.text(96,182,'BEACH BINGO','Bevan',150,p.on(WHITE),'ls',1120,sp=2);p.text(100,276,'JAWS. CROSS IT OFF WHEN YOU SEE IT','Oswald',58,p.on(WHITE),'ls',1120,600,2)
    p.text(96,424,'SWIMMER','Oswald',46,NAVY,'ls',wt=600);p.lines([(290,428,1564,428)],NAVY)
    r=np.random.default_rng(75+n).permutation(16);z=367;x0,y0=96,476
    for i,j in enumerate(r):
        x,y=x0+i%4*z,y0+i//4*z
        if (i%4+i//4)%2==0:p.block(x,y,x+z,y+z,WHITE,low=0,op=.7)
        t=wrap(B[j],'Oswald',52,z-50,500);[p.text(x+z/2,y+z/2+(q-(len(t)-1)/2)*66,l,'Oswald',52,TONER,'mm',wt=500) for q,l in enumerate(t)]
    p.lines([(x0,y0+i*z,x0+4*z,y0+i*z) for i in range(5)]+[(x0+i*z,y0,x0+i*z,y0+4*z) for i in range(5)],NAVY,7)
    p.text(96,2018,'FOUR IN A ROW: you pick the next film.   FULL CARD: no dishes for you.','Oswald',44,RD,'ls',1470,500)
    p.lines([(96,2132,1564,2132),(96,2226,1564,2226)],NAVY,3);rate(p,sys.modules[__name__],1530,128,54,'Oswald',NAVY);p.text(GW/2,2318,'Shout it when you get it. Then stay out of the water.','CourierPrime-Regular',40,TONER,'ms')
IST=[24,36,22,38,84,52];ICR=[(.0,.0,1,.95),(.0,.0,1,1),(.05,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.1,1.1,1.2,1.1,1.3,1.15]
INT=['no boats involved','bring your instruments','name your price','bring the good jacket','you will fit right in','come hungry']
def invite(k):
    p=Page(IW,IH,(94,164,184),70+k,tex='Paper006');p.CREDIT=SHORT
    c=Page(990,860,(252,250,242),30+k);c.CREDIT=SHORT;c.bleed(S(IST[k]),ICR[k],34,34,922,590,IG[k]);c.text(495,748,'AMITY ISLAND','Bevan',130,RD,'ms',900,sp=4);c.text(495,816,'WE HAVE A LOVELY BEACH','Oswald',44,NAVY,'ms',wt=600,sp=6);p.place(np.clip(c.C,0,255),np.ones((860,990),np.float32),540,486,(-2,1.6,-1.4,2,-1.8,1.4)[k],.4,9)
    p.place(*(lambda q:(np.clip(q.C,0,255),np.ones((830,1020),np.float32)))(msg(k)),540,1420,0,.4,9);return p
def msg(k):
    q=Page(1020,830,(252,247,230),50+k);q.CREDIT=SHORT;q.text(510,58,'POST CARD','Bevan',46,NAVY,'mm',sp=10);q.lines([(560,110,560,790)],NAVY,4)
    q.bleed(S(73),(.0,.0,1,1),800,40,180,210,1.15,credit=False);q.box(790,30,990,260,NAVY,5);q.draw(lambda d:([d.ellipse((620+i*14,60+i*14,800-i*14,240-i*14),outline=255,width=4) for i in(0,2)],[d.line([(770+x,110+i*26+7*np.sin(x/18)) for x in range(0,150,6)],fill=255,width=4) for i in range(4)]),TONER,.7)
    q.text(710,156,'JULY','Oswald',36,TONER,'mm',wt=600);q.text(590,296,'TO','Oswald',30,NAVY,'lm',wt=600);q.lines([(590,y,990,y) for y in(420,540,660)],NAVY,3)
    q.text(590,524,"TRAVELLING AS",'Oswald',30,NAVY,'ls',wt=600);q.text(590,640,CAST[k]['n'].upper(),'Bevan',66,RD,'ls',395);q.text(590,730,'ONE WAY ONLY','Oswald',36,NAVY,'ls',wt=500)
    q.hand(40,190,'Dinner and a movie.',size=88,seed=k,w=490);q.lines([(40,y,530,y) for y in(320,)],(150,170,184),2);q.hand(40,440,'The water is fine.',size=88,seed=k+9,w=490);q.hand(40,550,INT[k]+'.',size=88,seed=k+5,w=490);q.hand(40,690,'x',size=88,seed=2);return q
TABLE=(74, 124, 140);ORDER='lobster|chowder|calamari|dip'
META={'host': 'the harbour', 'door': ('Door sign: no swimming, kitchen open', 'No swimming. Hazardous area. Kitchen open. Jaws tonight, with dinner.'), 'show': ('The Amity beach notice', 'The Town of Amity beach notice, closed and opened five times, with photos and scribbled notes'), 'place': ('Ferry ticket place cards with a secret job', 'Six Amity ferry tickets to cut and fold, a photo on the front and a secret job on the back'), 'game': ('Beach bingo cards', 'A beach bingo card, four by four. Cross off moments as they happen, score the food'), 'whole': 'The Jaws kit laid out flat: the no swimming board, the Amity beach notice, ferry tickets, a bingo card and a postcard invite', 'inside': ['A no swimming sign for the door', 'The council beach notice, changed five times', 'A ferry ticket and a secret job for each guest', 'Beach bingo, six different cards', 'A postcard invite for each guest']}
if __name__=='__main__':run(sys.modules[__name__])
