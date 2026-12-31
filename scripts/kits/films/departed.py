"""The Departed (2006). A young cop goes undercover in Boston's Irish mob while the mob's own man rises inside the police. Each side hunts for its rat.
Showpiece: the case file on the dinner, with the menu as the evidence list. Door: the headquarters visitors board. Place: a visitor pass. Game: who is the rat, one secret word and one bluffer. Invite: a visitor pass for the phone."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Departed (2006)";KEY='the-departed-2006';PRE='dp'
STILLS={
 'billy':(52,),
 'colin':(54,),
 'frank':(3,),
 'madolyn':(53,),
 'dignam':(30,),
 'queenan':(33,),
 'dome':(17,)
}
CREDIT="The Departed (2006), Warner Bros. Still via TMDB.";SHORT='The Departed (2006). Still via TMDB.'
INK=(22,24,28);NAVY=(28,40,64);GREEN=(34,110,70);MANILA=(226,200,140);DMAN=(170,140,80);CREAM=(246,242,230);RED=(170,30,36);STEEL=(120,130,140)
S=lambda i:f'dp-{i}'
CAST=[dict(n='Billy Costigan',st='billy',crop=(0.3,0.0,0.85,0.9),g=1.1,job='You are undercover and nervous about it. Keep a straight face all night, and if anyone asks what you do for work, change the subject.'),
 dict(n='Colin Sullivan',st='colin',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You are the golden boy. Be the most helpful guest at the table, and make sure the host notices every single time.'),
 dict(n='Frank Costello',st='frank',crop=(0.1,0.0,0.68,0.9),g=1.05,job='You run this neighbourhood. Take the best seat, ask for the biggest helping, and tell one story that starts when you were a boy.'),
 dict(n='Madolyn',st='madolyn',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You listen for a living. Ask one person a gentle question about their week, and actually listen to the whole answer.'),
 dict(n='Dignam',st='dignam',crop=(0.12,0.0,0.6,1.0),g=1.1,job='You are rude and proud of it. Give the cook one cheeky compliment, then tell everyone else at the table to keep up.'),
 dict(n='Queenan',st='queenan',crop=(0.6,0.05,1.0,1.0),g=1.1,job='You are the kind boss. Make sure the quietest person at the table gets the next serving, and thank everyone for coming.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,236,222)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,24,28]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def shamrock(p,x,y,s=1.):
    """a shamrock, for scores"""
    for dx,dy in((0,-14),(-13,4),(13,4)):
        if not p.low:p.draw(lambda d,dx=dx,dy=dy:d.ellipse((x+dx*s-12*s,y+dy*s-12*s,x+dx*s+12*s,y+dy*s+12*s),fill=255),GREEN,1.)
        p.draw(lambda d,dx=dx,dy=dy:d.ellipse((x+dx*s-12*s,y+dy*s-12*s,x+dx*s+12*s,y+dy*s+12*s),outline=255,width=3),INK)
    p.lines([(x,y+8*s,x+6*s,y+30*s)],INK,4)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (214,216,220),1701,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.block(120,160,2360,1000,NAVY,10);p.box(120,160,2360,1000,p.on(INK,TONER),8,10)
    p.text(1240,460,'HEADQUARTERS','Oswald',220,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.text(1240,700,'ALL VISITORS SIGN IN AT THE DESK','Oswald',100,p.on(MANILA,TONER),'ms',2100,wt=600)
    p.text(1240,880,'NO RATS PAST THIS POINT','Oswald',70,p.on((230,120,120),TONER),'ms',2100,wt=600)
    p.photo(S('dome'),(.0,.0,1,1),1700,956,1240,1690,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2380,2240,3260,CREAM,6);p.box(240,2380,2240,3260,p.on(GREEN,TONER),6,6)
    p.text(1240,2560,'DINNER IS UNDERCOVER','Oswald',120,p.on(GREEN,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Everyone is who they say they are. Probably.','Phones face down at the table.','The Departed tonight, with dinner.')):p.text(1240,2760+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (236,232,222),1703,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.draw(lambda d:d.rounded_rectangle((120,240,2360,3300),20,fill=255),MANILA,1.)
    p.draw(lambda d:d.rounded_rectangle((120,240,2360,3300),20,outline=255,width=5),p.on(DMAN,INK))
    if not p.low:p.draw(lambda d:d.rounded_rectangle((120,140,900,300),16,fill=255),MANILA,1.)
    p.draw(lambda d:d.rounded_rectangle((120,140,900,300),16,outline=255,width=5),p.on(DMAN,INK))
    p.text(160,240,'CASE FILE 2006','SpecialElite',70,INK,'ls',700)
    p.text(200,470,'SUBJECT: THE DINNER','SpecialElite',100,INK,'ls',1500)
    p.text(200,580,'STATUS: OPEN','SpecialElite',60,INK,'ls',1500)
    p.photo(S('frank'),(0,0,1,1),900,640,1840,940,4,1.05,border=22,tapes=((0,-1,-4),))
    L=['Boston clam chowder cups','Irish soda bread and butter','Southie fish and chips','Steak tips','Lobster roll','Boston cream pie','Cranberry lime crush']
    p.text(200,1290,'EVIDENCE','SpecialElite',70,p.on(RED,TONER),'ls',900)
    for i,t in enumerate(L):
        y=1420+i*130;p.text(200,y,f'ITEM {i+1:02d}','SpecialElite',56,INK,'ls',300);p.text(560,y,t,'BarlowCondensed-Medium',74,INK,'ls',1700)
        p.lines([(560,y+26,2200,y+26)],p.on(DMAN,INK),2)
    p.stamp('CLASSIFIED',1820,2620,rot=-8,size=110,col=p.on(RED,TONER))
    p.hand(200,2900,'Somebody at this table is not who they say.',font='GochiHand',size=84,col=BIRO,seed=5,w=1900)
    p.hand(200,3080,'Find them before dessert.',font='GochiHand',size=84,col=BIRO,seed=6,w=1900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(232,236,240),0)
    if not p.low:p.block(0,0,CW,90,NAVY,0)
    p.text(40,64,'VISITOR','Oswald',44,p.on(CREAM,TONER),'ls',400,wt=600);p.text(CW-40,64,'PASS NO. '+str(2006+k*17),'SpecialElite',30,p.on(CREAM,TONER),'rs',500)
    p.block(460,150,CW-60,350,(255,255,255),6);p.box(460,150,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2+30,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-135,380,F//2+195,INK,5,0)
    p.text(470,410,'ESCORT REQUIRED AT ALL TIMES','SpecialElite',24,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,p.on(NAVY,TONER),'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,NAVY,0)
    p.text(60,86,'Your cover story','BarlowCondensed-Bold',50,p.on(MANILA,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Stay in character. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
WORDS=['A lobster','A cinema','A police station','A pub','A wedding','A rooftop','A bakery','A boat','A hospital','A football match','A barber shop','A train station']
def card(p,n):
    c1=(NAVY,GREEN)[n];c2=(GREEN,NAVY)[n]
    p.text(90,240,'Who is the rat?','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'FOR FOUR OR MORE. SLIPS OF PAPER AND A PENCIL','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person deals. They pick a number below in secret, write it on a slip for everyone, but write RAT on one slip. Fold them and hand them out. Go round the table: everyone says one word about the secret thing. The rat has to bluff. Then vote. Catch the rat and the table wins. If the rat survives, or names the thing, the rat picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(WORDS):
        x=110+(i%2)*740;y=860+(i//2)*120
        p.draw(lambda d,x=x,y=y:d.ellipse((x,y-50,x+80,y+30),outline=255,width=4),c1);p.text(x+40,y+12,str(i+1),'Oswald',44,c1,'ms',wt=600)
        p.text(x+110,y+10,t,'BarlowCondensed-Medium',46,INK,'ls',600)
    p.text(90,1690,'SHAMROCKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):shamrock(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'The rat, caught or not, clears the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['billy','colin','frank','madolyn','dignam','queenan'];ICR=[(.25,0,.9,1),(.15,0,.9,1),(.05,0,.75,1),(.1,0,.9,1),(.05,0,.7,1),(.5,0,1,1)];IG=[1.1,1.05,1.05,1.05,1.1,1.1]
def invite(k):
    p=Page(IW,IH,(232,236,240),1740+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,NAVY,0)
    p.text(80,130,'VISITOR PASS','Oswald',70,CREAM,'ls',600,wt=600);p.text(1000,130,'NO. '+str(2006+k),'SpecialElite',44,MANILA,'rs',400)
    p.text(80,450,'VISITOR','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PURPOSE','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also signed in tonight: '+CAST[k]['n'],'BarlowCondensed-Medium',42,NAVY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Departed, with dinner. Trust nobody.','BarlowCondensed-Medium',40,GREEN,'ms',940)
    return p
TABLE=(28,40,64);ORDER="chowder|soda bread|fish and chips|steak tips|lobster|cream pie|cranberry"
META={'host':'the captain who keeps everyone honest','door':('Door sign: headquarters','The headquarters visitors board, sign in at the desk, no rats past this point, with the gold dome from the film. The Departed tonight.'),'show':('The case file','A manila case file on tonight\'s dinner, with the menu as the evidence list'),'place':('Visitor pass place cards','Six visitor passes with the photo and a pass number, and a cover story on the back'),'game':('Who is the rat?','One secret word on folded slips, one rat who has to bluff, then the table votes, with shamrocks for the food'),'whole':'The Departed kit laid out flat: a headquarters door sign, the case file menu, visitor pass place cards, a who is the rat game card and a visitor pass invite','inside':['A headquarters sign for the door','The case file with the menu','A visitor pass and a cover story for each guest','A who is the rat card for the table','A visitor pass for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
