"""Inception (2010). A thief who steals secrets from people's dreams is hired to do the opposite and plant an idea, several dreams deep.
Showpiece: the plan, five levels down, with how slowly time runs in each. Door: Paris folded in half, readable from both ends. Place: a totem in a turning corridor. Game: keep it spinning. Invite: a customs card for the long flight."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Inception (2010)";KEY='inception-2010';PRE='ic'
STILLS={'cobb':(10,),'arthur':(19,),'ariadne':(28,),'fischer':(21,),'eames':(37,),'mal':(25,),'fold':(55,),'van':(38,),'hall':(14,),'snow':(22,),'limbo':(66,),'top':(72,),'street':(3,)
}
CREDIT="Inception (2010), Warner Bros. Still via TMDB.";SHORT='Inception (2010). Still via TMDB.'
INK=(24,28,34);STEEL=(70,110,150);AMBER=(214,150,60);CREAM=(242,240,234);DARK=(20,26,34)
S=lambda i:f'ic-{i}'
STEEL=(70,110,150);AMBER=(204,132,44);CREAM=(242,238,226);DARK=(20,26,34);RUSTY=(190,50,40);WOOD=(148,104,62)
CAST=[dict(n='Cobb',st='cobb',f=(.5,.24,.46),t='A spinning top',job='You lead the team. Make sure everyone knows the plan for the night, then change it.'),
 dict(n='Arthur',st='arthur',f=(.55,.24,.44),t='A loaded dice',job='You do all the research. Know where every dish came from and tell people.'),
 dict(n='Ariadne',st='ariadne',f=(.62,.45,.52),t='A chess piece',job='You design the world. Rearrange the table decorations once during dinner.'),
 dict(n='Fischer',st='fischer',f=(.53,.36,.7),t='A paper windmill',job='You do not trust anyone. Ask the cook what is really in the sauce.'),
 dict(n='Eames',st='eames',f=(.13,.48,.62),t='A poker chip',job='You are a master of disguise. Do an impression of someone at the table.'),
 dict(n='Mal',st='mal',f=(.22,.27,.36),t='A spinning top, first',job='You keep showing up when least expected. Appear behind someone and ask if they are enjoying dinner.')]
stock=lambda k:(226,190,140)
NAME=dict(x=640,y=296,w=440,s=112)
FIELDS=dict(guest=dict(x=110,y=470,w=820,s=112,f='felt',rot=-1,col=[24,28,34]),host=dict(x=110,y=650,w=400,s=78),day=dict(x=570,y=650,w=260,s=78),time=dict(x=850,y=650,w=150,s=78))
GSTOCK=[CREAM,(230,234,238)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def top(p,x,y,s=1.):
    """a little spinning top, for scores"""
    p.draw(lambda d:d.polygon([(x-20*s,y-4*s),(x+20*s,y-4*s),(x,y+24*s)],outline=255,width=3),INK,1.)
    p.lines([(x,y-4*s,x,y-24*s)],INK,3)
CATS=['Things in a hotel','Cities','Things that spin','Breakfast foods','Things with keys','Desserts','Things in a suitcase','Types of weather','Board games','Sports']
def card(p,n):
    c1=(STEEL,AMBER)[n];c2=(AMBER,STEEL)[n]
    p.text(90,240,'Keep it spinning','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TALK FAST BEFORE IT FALLS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. The person on your left picks a category from the list. Spin a coin on its edge on the table. Name as many things in the category as you can before the coin stops and falls flat. Each thing named scores a point. If the coin rolls off the table, spin again.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'CATEGORIES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CATS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',700)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'TOPS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,150,150),2)
        for q in range(5):top(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes. Or dreams they did.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(232,226,212),6801,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    def half(q):
        q.bleed(S('street'),(0,0,1,1),0,0,2480,1190,1.12,credit=False);q.text(1240,1440,'DINNER IS REAL','JosefinSans',210,INK,'ms',2200,wt=700,sp=8);q.text(1240,1590,'Inception tonight. Mind the fold in the street','JosefinSans',92,INK,'ms',2200,wt=500)
    a=Page(2480,1754,(232,226,212),6802,low,tex='Paper001',amt=.35);a.CREDIT=CREDIT;half(a)
    b=Page(2480,1754,(40,46,56),6803,low,tex='Paper001',amt=.35);b.CREDIT=CREDIT
    b.bleed(S('street'),(0,0,1,1),0,0,2480,1190,1.12);b.text(1240,1440,'ARE YOU SURE?','JosefinSans',210,b.on(CREAM),'ms',2200,wt=700,sp=8);b.text(1240,1590,'Turn the sign over. Now which way is up?','JosefinSans',92,b.on(CREAM),'ms',2200,wt=500)
    p.C[:1754]=a.C[:, :];p.C[1754:]=b.C[::-1,::-1]
    # the tops of both streets meet at the outside edges, the writing meets at the fold
    p.lines([(x,1754,x+40,1754) for x in range(0,2480,80)],p.on(AMBER),7);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(238,232,214),6803,low,tex='Paper006',amt=.6,folds=(1754,));p.CREDIT=CREDIT;P=PENCIL
    if not p.low:p.lines([(x,0,x,3508) for x in range(70,2480,70)]+[(0,y,2480,y) for y in range(4,3508,70)],(214,212,200),2)
    p.text(130,250,'HOW DEEP ARE WE GOING?','JosefinSans',170,INK,'ls',2000,wt=700);p.hand(136,370,'burn this after dinner. A.',size=110,col=RUSTY,seed=3)
    L=[('THE PLANE','ten hours','everyone asleep before the peanuts',None,None),('THE CITY','one week','it is raining. somebody had two glasses at the airport','van',(.05,.05,.95,.9)),('THE HOTEL','six months','hold on to your plate','hall',(.05,.05,.95,.95)),('THE SNOW','ten years','dress warm. bring soup','snow',(.1,0,.95,.85)),('LIMBO','you tell me','no dessert down here','limbo',(.05,.1,.95,.95))]
    y=470
    for i,(a,t,n,s,cr) in enumerate(L):
        x0=130+i*150;x1=2350-i*50;h=560 if i else 300;y1=y+h
        p.block(x0,y,x1,y1,(250,247,236),0,1.,0);p.draw(lambda d:[d.rectangle((x0+j*3,y-j*2,x1-j*2,y1+j*3),outline=255,width=5) for j in(0,2)],INK)
        tx=x0+(790 if s else 60)
        if s:p.photo(S(s),cr,680,430,x0+385,y+278,(-1.5,1.6,-1.2,1.8)[i-1],1.22,border=20)
        p.text(tx,y+120,(str(i)+'  ' if i else '')+a,'JosefinSans',96,INK,'ls',x1-tx-60,wt=700)
        if s:p.hand(tx,y+262,t,size=170,col=RUSTY,seed=i+4,w=x1-tx-80);p.lines([(tx,y+300,x1-80,y+300)],P,4);[p.hand(tx,y+384+j*96,q,size=94,seed=i*3+j,w=x1-tx-70) for j,q in enumerate(wrap(n,'ReenieBeanie',94,x1-tx-150)[:2])]
        else:p.hand(1080,y+130,t,size=170,col=RUSTY,seed=2);p.hand(tx,y+240,n,size=100,seed=5,w=1500)
        y=y1+34
    p.hand(1240,3420,'the kick: someone drops a pan. everybody up, one level at a time',size=118,col=RUSTY,seed=8,a='m',w=2200)
    for q in range(4):yy=802+q*594;path(p,[(2330-q*50,yy+130),(2420-q*20,yy+60),(2424-q*20,yy-60),(2348-q*40,yy-110)],RUSTY,12);x,y_=2348-q*40,yy-110;p.lines([(x,y_,x+52,y_-16),(x,y_,x+36,y_+44)],RUSTY,12)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    # the hotel corridor, turning
    cx,cy=300,F//2
    for i,s in enumerate((640,540,450)):
        an=np.radians(6+i*11+k*7);P=[(cx+s*.5*(u*np.cos(an)-v*np.sin(an)),cy+s*.5*(u*np.sin(an)+v*np.cos(an))) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))];poly(p,P,((196,150,98),(168,120,74),(122,82,48))[i],1.,5,(92,60,34))
    p.block(580,0,CW,F,(226,190,140),0,1.,0)
    if p.low:p.C[:,582:]=250
    p.photo(S(c['st']),face(c['f']),286,286,cx,cy,-(k*7+28)%20-10,1.12,border=14,credit=False)
    p.text(606,120,'TOTEM. DO NOT TOUCH','JosefinSans',50,INK,'ls',520,wt=700);p.block(606,160,1130,340,WHITE,4,1.);p.box(606,160,1130,340,INK,4,4)
    p.text(606,420,c['n'].upper(),'JosefinSans',64,INK,'ls',520,wt=700);p.text(606,484,c['t'],'BarlowCondensed-Medium',50,INK,'ls',520)
def back(p,k,c):
    p.block(0,0,CW,F,(40,46,56),0,1.,0);W=p.on(CREAM);p.text(60,114,'Your part of the job','JosefinSans',76,p.on((240,180,96)),'ls',800,wt=700);p.text(1120,114,c['n'],'JosefinSans',50,W,'rs',300,wt=500);job(p,c,60,170,1060,60,'BarlowCondensed-Medium',W,lead=1.24);p.text(60,500,'If they ask, you were always here.','BarlowCondensed-Medium',48,p.on((240,180,96)),'ls',1060)
ANS=['I put it there','read the file','I drew the maze','my father sent me','who is asking?','to catch a train']
def invite(k):
    p=Page(IW,IH,(214,226,236),6840+k,tex='Paper001',amt=.45);p.CREDIT=SHORT;B=(30,58,96)
    p.box(50,50,1030,1870,B,6);p.text(80,160,'ARRIVALS CARD','JosefinSans',96,B,'ls',900,wt=700);p.text(80,230,'SYDNEY TO LOS ANGELES. TEN HOURS. FEELS LONGER','Oswald',40,B,'ls',920,wt=500);p.lines([(50,270,1030,270),(50,510,1030,510),(50,690,1030,690),(540,510,540,690),(50,1290,1030,1290)],B,4)
    for x,y,s in((80,326,'NAME OF DREAMER'),(80,560,'HOST'),(560,560,'WHEN')):p.text(x,y,s,'Oswald',36,B,'ls',wt=600)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],400/500),400,500,300,990,(-2,2,-1.6,1.8,-2.2,1.6)[k],1.1,border=18,tapes=((-.8,-.97,-36),))
    p.text(560,790,'TRAVELLING WITH','Oswald',36,B,'ls',wt=600);p.text(560,860,CAST[k]['n'],'JosefinSans',76,INK,'ls',440,wt=700);p.text(560,960,'WHY ARE YOU HERE?','Oswald',36,B,'ls',wt=600);p.hand(560,1040,ANS[k],size=92,seed=k+2,w=440);p.text(560,1140,'ANYTHING TO DECLARE?','Oswald',36,B,'ls',wt=600);p.hand(560,1220,'one small idea',size=92,seed=k+8,w=440)
    for i,(t,a) in enumerate((('Did you pack this dream yourself?',1),('Has anyone else been in it?',0),('Do you remember how you got here?',1),('Will you stay for dinner and the film?',0))):
        y=1380+i*92;p.text(80,y,t,'BarlowCondensed-Medium',54,INK,'ls',700)
        for j,s in enumerate(('YES','NO')):
            x=800+j*120;p.box(x,y-42,x+44,y+2,B,4);p.text(x+52,y-2,s,'Oswald',28,B,'ls')
            if j==a:p.strike([(x+4,y-30),(x+20,y-6),(x+54,y-62)],BIRO,8)
    p.text(540,1738,'INCEPTION, AFTER DINNER','JosefinSans',66,B,'ms',900,wt=700);p.stamp('ADMITTED. PROBABLY AWAKE',540,1808,-2,46,RUSTY);return p
TABLE=(24,30,40);ORDER="croissants|meatballs|samosas|salmon bento|beef stew|layer cake|espresso martini"
META={'host':'the architect who built this dining room','door':('Door sign: the folded street','The Paris street from the film folded in half, right way up from both ends. One end says dinner is real, the other asks if you are sure.'),'show':('The plan, five levels down','A hand drawn plan of the dream levels from the plane to limbo, with a still for each and how long time lasts down there'),'place':('Totem place cards','Six cards with the photo in a turning hotel corridor and each person\'s totem, and a part of the job on the back'),'game':('Keep it spinning','Name things in a category while a coin spins on the table, then tops for the food'),'whole':'The Inception kit laid out flat: a folded street door sign, the plan of the dream levels, totem place cards, a keep it spinning game card and an arrivals card','inside':['The folded street for the door','The plan, five levels down','A totem and a part of the job for each guest','A keep it spinning card for the table',"An arrivals card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
