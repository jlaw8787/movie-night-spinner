"""My Cousin Vinny (1992). A Brooklyn mechanic turned lawyer defends his cousin in a small Alabama town, with Mona Lisa's car know-how saving the day.
Showpiece: the court docket breakfast menu. Door: the county courthouse, court in session. Place: evidence tags. Game: guilty or not guilty, a true or made up story and a jury vote. Invite: a court summons."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="My Cousin Vinny (1992)";KEY='my-cousin-vinny-1992';PRE='mv'
STILLS={
 'vinny':(9,),
 'lisa':(7,),
 'bill':(6,),
 'table':(2,),
 'bench':(10,),
 'court':(0,)
}
CREDIT="My Cousin Vinny (1992), 20th Century Fox. Still via TMDB.";SHORT='My Cousin Vinny (1992). Still via TMDB.'
INK=(26,22,20);WOOD=(110,62,34);RED=(170,32,40);CREAM=(246,240,224);NAVY=(30,44,80);PINK=(214,96,150);GOLD=(196,150,60)
S=lambda i:f'mv-{i}'
CAST=[dict(n='Vinny',st='vinny',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You learn fast on your feet. Every time someone asks a question at the table tonight, answer it like you are in court.'),
 dict(n='Mona Lisa',st='lisa',crop=(0.35,0.0,0.95,0.85),g=1.05,job='You are the expert witness. Once during dinner, settle an argument at the table with one confident fact.'),
 dict(n='Bill',st='bill',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You are sure you did nothing wrong. Whenever someone blames you for anything tonight, say you are innocent and smile.'),
 dict(n='Stan',st='table',crop=(0.0,0.1,0.3,0.8),g=1.05,job='You worry about everything. Check on everyone once tonight: is the food good, is the drink cold, is the chair comfy?'),
 dict(n='Judge Haller',st='bench',crop=(0.74,0.0,0.98,0.42),g=1.1,job='You run a tidy courtroom. Pick the table rules for tonight and keep order, gently, with a tap of your spoon.'),
 dict(n='The Courtroom',st='court',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You have seen it all. At dessert, call the verdict on the best dish of the night and announce it to the table.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,236,218)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[26,22,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def gavel(p,x,y,s=1.):
    """a small gavel, for scores"""
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-26*s,y-22*s,x+10*s,y-4*s),4,fill=255),CREAM,1.)
    p.draw(lambda d:d.rounded_rectangle((x-26*s,y-22*s,x+10*s,y-4*s),4,outline=255,width=3),INK)
    p.lines([(x-8*s,y-4*s,x+14*s,y+20*s)],INK,4)
    p.lines([(x-30*s,y+26*s,x+26*s,y+26*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (232,224,210),1901,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,WOOD,10);p.box(120,160,2360,1040,p.on(INK,TONER),8,10)
    p.block(170,210,2310,990,CREAM,6)
    p.text(1240,430,'COUNTY COURTHOUSE','PlayfairSC-Black',170,p.on(NAVY,TONER),'ms',2000)
    p.text(1240,640,'COURT IN SESSION','Oswald',130,p.on(RED,TONER),'ms',2000,wt=600)
    p.text(1240,860,'PLEASE RISE FOR DINNER','Oswald',90,INK,'ms',2000,wt=600)
    p.photo(S('court'),(.05,.0,.95,1),1700,1000,1240,1760,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2440,2240,3260,CREAM,6);p.box(240,2440,2240,3260,p.on(WOOD,TONER),6,6)
    p.text(1240,2620,'TONIGHT ON THE DOCKET','Oswald',120,p.on(NAVY,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Southern breakfast for dinner.','The jury eats first.','My Cousin Vinny, with dinner.')):p.text(1240,2820+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,240,226),1903,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,380,NAVY,0)
    p.text(1240,250,"TODAY'S DOCKET",'PlayfairSC-Black',150,p.on(CREAM,TONER),'ms',2200)
    p.text(1240,500,'THE PEOPLE VERSUS AN EMPTY STOMACH','Oswald',80,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('bench'),(.0,0,1,1),1100,620,1240,980,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('A','Five minute grits'),('B','Fried green tomatoes'),('C','Biscuits and sausage gravy'),('D','Chicken fried steak'),('E','Venison chilli'),('F','Blackberry cobbler'),('G','Peach sweet tea')]
    for i,(a,b) in enumerate(L):
        y=1460+i*140;p.text(220,y,'EXHIBIT '+a,'Oswald',62,p.on(RED,TONER),'ls',420,wt=600);p.text(700,y,b,'BarlowCondensed-Medium',80,INK,'ls',1560)
        p.lines([(220,y+30,2260,y+30)],(200,194,180),2)
    p.text(1240,2540,'ALL GRITS COOKED THE SLOW WAY','Oswald',80,p.on(NAVY,TONER),'ms',2000,wt=600)
    p.hand(1240,2760,'The defence rests. The kitchen does not.',font='GochiHand',size=90,col=BIRO,seed=5,a='m',w=2000)
    if not p.low:p.block(0,3220,2480,3508,WOOD,0)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(232,214,160),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.draw(lambda d:d.ellipse((CW-140,40,CW-80,100),outline=255,width=4),INK)
    p.text(470,110,'EVIDENCE','Oswald',34,p.on(RED,TONER),'ls',600,wt=600);p.text(CW-170,110,'NO. '+str(1992+k*7),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'DO NOT REMOVE FROM THE TABLE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,NAVY,0)
    p.text(60,86,'Sealed by the court','BarlowCondensed-Bold',50,p.on(CREAM,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep this sealed. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
IDEA=['A trip you took','A food you once ate','Someone famous you met','A job you once had','Something you broke','A prize you won','A bad haircut','A pet you had','A sport you played','A night you got lost']
def card(p,n):
    c1=(RED,NAVY)[n];c2=(NAVY,RED)[n]
    p.text(90,240,'Guilty or not?','PlayfairSC-Black',120,c1,'ls',1480)
    p.text(90,360,'TAKE TURNS ON THE STAND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The person on the stand tells a short story about themselves, true or made up. The jury can ask two questions each, then everyone votes: guilty of lying, or not guilty. Fool the jury and score a point for every vote you fooled. Each juror who got it right scores one too.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'NEED A STORY? TRY ONE OF THESE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(IDEA):
        x=110+(i%2)*740;y=920+(i//2)*95
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'SCORES','Oswald',38,c1,'ls',600,wt=600)
    for r in range(2):
        for i in range(6):p.box(90+i*240,1490+r*95,300+i*240,1565+r*95,INK,3,6)
    p.text(90,1790,'GAVELS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):gavel(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score does the dishes. Court is adjourned.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['vinny','lisa','bill','table','bench','court'];ICR=[(.2,0,.85,1),(.3,0,.95,.9),(.1,0,.9,1),(0,0,1,1),(0,0,1,1),(.1,0,.9,1)];IG=[1.05,1.05,1.05,1.05,1.05,1.05]
def invite(k):
    p=Page(IW,IH,(246,240,226),1940+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,NAVY,0)
    p.text(540,130,'SUMMONS','PlayfairSC-Black',84,CREAM,'ms',960)
    p.text(80,320,'CASE NO. '+str(1992+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'DINNER COURT','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'YOU,','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'MUST APPEAR FOR','CourierPrime-Bold',34,INK,'ls',360);p.text(440,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',560)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the stand: '+CAST[k]['n'],'BarlowCondensed-Medium',42,NAVY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'My Cousin Vinny, with dinner. Please rise.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(70,40,26);ORDER="grits|fried green tomatoes|biscuits|chicken fried steak|chilli|cobbler|sweet tea"
META={'host':'the judge who keeps order at the table','door':('Door sign: the county courthouse','A county courthouse sign with court in session, and the courtroom from the film. My Cousin Vinny tonight.'),'show':("Today's docket menu",'A court docket menu with each Southern dish listed as an exhibit, from grits to peach sweet tea'),'place':('Evidence tag place cards','Six evidence tags with the photo and an exhibit number, and a sealed secret job on the back'),'game':('Guilty or not?','Each player takes the stand with a true or made up story and the jury votes, then gavels for the food'),'whole':'The My Cousin Vinny kit laid out flat: a courthouse door sign, the docket menu, evidence tag place cards, a guilty or not game card and a summons invite','inside':['A courthouse sign for the door',"Today's docket menu",'An evidence tag and a secret job for each guest','A guilty or not card for the table','A summons for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
