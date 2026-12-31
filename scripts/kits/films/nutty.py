"""The Nutty Professor (1996). A kind, clumsy chemistry professor invents a formula that turns him into a loud, slick alter ego.
Showpiece: the professor's blackboard. Door: the chemistry lab door. Place: faculty ID cards. Game: family dinner. Invite: the alumni dinner card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Nutty Professor (1996)";KEY='the-nutty-professor-1996';PRE='nty'
STILLS={'sherman':(16,),'papa':(3,),'mama':(12,),'granny':(14,),'buddy':(27,),'carla':(6,),'lab':(4,),'board':(30,),'family':(28,)
}
CREDIT="The Nutty Professor (1996), Universal Pictures. Still via TMDB.";SHORT='The Nutty Professor (1996). Still via TMDB.'
INK=(30,30,34);CHALK=(236,238,230);BOARD=(38,62,52);MAROON=(120,30,40);GOLD=(212,170,60);PAPER=(248,246,238)
S=lambda i:f'nty-{i}'
CAST=[dict(n='Sherman',st='sherman',f=(.5,.36,.66),job='You are the kindest person at the table. Thank the cook out loud, twice.'),
 dict(n='Papa Klump',st='papa',f=(.53,.3,.5),job='You have opinions about everything. Share one about the gravy.'),
 dict(n='Mama Klump',st='mama',f=(.25,.25,.52),job='You keep the family together. Stop any argument with a kind word.'),
 dict(n='Granny Klump',st='granny',f=(.5,.3,.52),job='You say what everyone is thinking. Give the cook a cheeky compliment.'),
 dict(n='Buddy Love',st='buddy',f=(.43,.3,.6),job='You are very sure of yourself. Tell everyone how great your choice of film is.'),
 dict(n='Carla',st='carla',f=(.25,.36,.56),job='You see the best in people. Point out one nice thing about each person here.')]
stock=lambda k:(PAPER,(240,236,224),PAPER,(240,236,224),PAPER,(240,236,224))[k]
NAME=dict(x=560,y=320,w=560,s=118)
GSTOCK=[PAPER,(240,238,228)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=570,w=760,s=110,f='felt',rot=-1,col=[30,30,34],a='m'),host=dict(x=380,y=1470,w=560,s=74),day=dict(x=380,y=1590,w=320,s=74),time=dict(x=800,y=1590,w=180,s=74))
def flask(p,x,y,s=1.,col=INK):
    p.draw(lambda d:d.polygon([(x-6*s,y-22*s),(x+6*s,y-22*s),(x+6*s,y-8*s),(x+20*s,y+18*s),(x-20*s,y+18*s),(x-6*s,y-8*s)],outline=255,width=3),col,1.)
def chalk(p,x,y,t,size,a='l',w=None,seed=0,col=CHALK):
    p.hand(x,y,t,font='Schoolbell',size=size,col=p.on(col),seed=seed,a=a,w=w,bold=2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (196,170,128),7401,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    p.block(260,160,2220,1200,(250,250,250) if low else (236,232,212),14);p.box(260,160,2220,1200,INK,8,14)
    p.text(1240,360,'WELLMAN COLLEGE','Graduate',110,p.on(MAROON,TONER),'ms',1800)
    p.text(1240,560,'CHEMISTRY LAB 3','Graduate',170,INK,'ms',1800)
    p.text(1240,760,'EXPERIMENT IN PROGRESS','Oswald',110,p.on(MAROON,TONER),'ms',1800,wt=600)
    p.text(1240,960,'Please knock. Mind the hamsters','Oswald',80,INK,'ms',1800)
    p.photo(S('lab'),(0,0,1,1),1500,844,1240,1900,1.2,1.05,border=22,tapes=((-.9,-1,-20),(.9,-1,20)))
    p.stamp('DINNER RESULTS PENDING',1240,2700,-4,120,MAROON)
    p.text(1240,3100,'The Nutty Professor tonight, with dinner','Graduate',80,INK,'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else BOARD,7403,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,90,(120,84,50),0);p.block(0,3418,2480,3508,(120,84,50),0)
    chalk(p,1240,330,"TONIGHT'S FORMULA",210,'m',2200,1)
    chalk(p,1240,540,'Dinner + friends + a film = a good night  (proof below)',90,'m',2200,2)
    p.photo(S('board'),(0,0,1,1),900,506,700,960,-2,1.05,border=14);p.photo(S('family'),(0,0,1,1),900,506,1780,1000,2,1.05,border=14)
    chalk(p,700,1330,'lecture notes',64,'m',None,3);chalk(p,1780,1370,'field research. family dinner',64,'m',None,4)
    L=['Step 1:  crab cakes, the expensive kind','Step 2:  honey butter cornbread, warm','Step 3:  fried chicken and mashed potatoes','Step 4:  T-bone steak with a baked potato','Step 5:  rocky road sundaes, hot fudge','Add:  the professor\'s lemonade formula']
    for i,t in enumerate(L):chalk(p,260,1620+i*170,t,96,'l',2000,10+i)
    chalk(p,260,2720,'Results: everyone full. Nobody turns into anyone else.',82,'l',2000,20,(250,230,140))
    p.lines([(1500,2900,2200,2900),(1500,2960,2200,2960)],p.on(CHALK),5)
    chalk(p,1850,3200,'Prof. S. Klump',110,'m',None,21)
    if not p.low:p.block(300,3360,640,3400,CHALK,8)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,110,MAROON,0)
    p.text(60,80,'WELLMAN COLLEGE','Graduate',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,80,'FACULTY AND FAMILY','Oswald',34,p.on(PAPER,TONER),'rs',420,wt=600)
    p.photo(S(c['st']),face(c['f'],.8),280,350,250,330,0,1.05,border=10,credit=False)
    p.text(520,210,'ID NO. '+str(1996+k*7),'CourierPrime-Bold',34,INK,'ls',500)
    p.text(520,440,c['n'],'Graduate',46,INK,'ls',600)
    p.lines([(520,480,1120,480)],p.on(MAROON,TONER),4);p.text(520,520,'Valid for one dinner','CourierPrime-Regular',30,INK,'ls',600)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,4,8);p.text(CW/2,120,'Lab notes: '+c['n'],'Graduate',54,p.on(MAROON,TONER),'ms',1040);job(p,c,80,170,1020,58,'BarlowCondensed-Medium');p.text(CW/2,496,'Confidential research. Tell nobody.','CourierPrime-Regular',40,INK,'ms',1000)
def card(p,n):
    c1=(MAROON,BOARD)[n];c2=(BOARD,MAROON)[n]
    p.text(90,240,'Family dinner','Graduate',130,c1,'ls',1480)
    p.text(90,360,'PLAY A GUEST. THE TABLE GUESSES WHO','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a dinner guest from the list in secret and act like them at the table for a minute: how they sit, talk, eat and pass the salt. The first person to guess who you are scores, and so do you. Nobody gets it and nobody scores.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['The uncle who tells the same story every year','A food critic','A toddler who will not eat peas','A very proud grandma','Someone on a first day at work','A bodybuilder who loves dessert']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'FLASKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,150,150),2)
        for q in range(5):flask(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the washing up. With safety goggles.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,PAPER,7440+k,amt=.25);p.CREDIT=SHORT
    p.block(0,0,IW,260,MAROON,0);p.text(540,140,'WELLMAN COLLEGE','Graduate',86,GOLD,'ms',960);p.text(540,220,'THE ALUMNI DINNER','Oswald',54,PAPER,'ms',960,wt=600)
    p.text(540,400,'The Dean requests the company of','BarlowCondensed-Medium',52,INK,'ms',900);p.lines([(160,590,920,590)],INK,3)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],.8),400,500,540,1020,(1.5,-1.5,1,-1,1.5,-1)[k],1.05,border=12,credit=False)
    for y,s in((1470,'HOST'),(1590,'WHEN')):p.text(110,y,s,'Graduate',40,INK,'ls',220);p.lines([(330,y+14,980,y+14)],INK,3)
    p.text(540,1760,'With '+CAST[k]['n']+'. The Nutty Professor, after dinner.','BarlowCondensed-Medium',46,MAROON,'ms',920)
    return p
TABLE=(38,62,52);ORDER="crab cakes|cornbread|fried chicken|T-bone|sundaes|lemonade"
META={'host':'a kind chemistry professor at a small college','door':('Door sign: chemistry lab 3','A college lab door with a still of the professor at work: experiment in progress, please knock.'),'show':("The professor's blackboard",'The night written up in chalk as tonight\'s formula, step by step, with two stills'),'place':('Faculty ID place cards','Six college ID cards with a photo, and lab notes on the back'),'game':('Family dinner','Act like a secret dinner guest until someone guesses who, then flasks for the food'),'whole':"The Nutty Professor kit laid out flat: a lab door sign, the professor's blackboard, faculty ID place cards, a family dinner game card and an alumni dinner invitation",'inside':['A chemistry lab sign for the door',"The professor's blackboard",'A college ID and lab notes for each guest','A family dinner card for the table',"An alumni dinner invitation for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
