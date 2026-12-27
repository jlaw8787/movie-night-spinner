"""Forrest Gump (1994). A man on a bench in Savannah tells his whole life to whoever sits down next to him.
Showpiece: the bus timetable, with one very long note written down the side. Door: the bus stop. Place: a running race bib. Game: the shrimp list, name a way to cook it or you are out. Invite: a chocolate box lid."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Forrest Gump (1994)";KEY='forrest-gump-1994';PRE='fg'
STILLS={
 'forrest':(14,),
 'jenny':(24,),
 'dan':(44,),
 'bubba':(45,),
 'boat':(49,),
 'bench':(15,),
 'young':(41,),
 'run':(26,)
}
CREDIT="Forrest Gump (1994), Paramount Pictures. Still via TMDB.";SHORT='Forrest Gump (1994). Still via TMDB.'
INK=(34,34,40);BLUE=(70,120,170);RED=(170,40,40);GRN=(56,96,60);CHOC=(92,54,34);CREAM=(244,240,226)
S=lambda i:f'fg-{i}'
CAST=[dict(n='Forrest Gump',st='forrest',crop=(0.16,0.0,0.62,1),g=1.0,job='Tell the person next to you a long story about your life, whether they asked or not. Offer everyone a chocolate.'),
 dict(n='Jenny Curran',st='jenny',crop=(0.0,0.0,0.62,1),g=1.0,job='You keep leaving and coming back. Leave the table twice for no reason. Each time, come back with something.'),
 dict(n='Lieutenant Dan',st='dan',crop=(0.54,0.0,1.0,1),g=1.0,job='You are angry at the weather. Shout at it once from the window. Then make peace with it and help clear the plates.'),
 dict(n='Bubba Blue',st='bubba',crop=(0.12,0.0,0.62,1),g=1.0,job='You know every way to cook shrimp. Name one every time shrimp comes up. Offer someone a business partnership.'),
 dict(n='The Boat Jenny',st='boat',crop=(0.0,0.0,0.6,1),g=1.0,job='You are a shrimp boat. You survived the storm when the others did not. Be very calm whenever things get loud.'),
 dict(n='The Bench',st='bench',crop=(0.18,0.0,0.88,1),g=1.0,job='Everybody sits on you eventually. Keep the chair beside you free for whoever turns up next. Listen.')]
stock=lambda k:(252,250,244)
NAME=dict(x=590,y=420,w=520,s=100)
GSTOCK=[CREAM,(236,242,236)]
DISH=dict(x=90,y=(2180,2280),w=560,s=44)
FIELDS=dict(guest=dict(x=540,y=1300,w=640,s=100,f='felt',rot=-1,col=[34,34,40],a='m'),host=dict(x=330,y=1500,w=560,s=80),day=dict(x=330,y=1610,w=330,s=80),time=dict(x=780,y=1610,w=200,s=80))
def door(low):
    p=Page(2480,3508,(226,234,236),361,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    if not p.low:p.block(300,160,2180,900,BLUE,60)
    p.box(300,160,2180,900,p.on(CREAM,TONER),12,60)
    p.text(1240,520,'BUS STOP','Oswald',280,p.on(CREAM,TONER),'ms',1700,700)
    p.text(1240,760,'PLEASE WAIT HERE. SIT AS LONG AS YOU LIKE.','Oswald',76,p.on(CREAM,TONER),'ms',1700,500)
    p.photo(S('bench'),(.0,.0,1,1),1900,1068,1240,1600,-1,1.0,border=30,tapes=((-.9,-1,-30),(.9,-1,30)))
    for i,t in enumerate(('Shoes off at the door. Somebody has nice ones.','There may be a long story. There will be chocolates.','The bus is not coming. Dinner is.')):p.text(1240,2350+i*120,t,'SpecialElite',70,INK,'ms',2200)
    p.text(1240,2830,'FORREST GUMP TONIGHT, WITH DINNER','Oswald',110,RED,'ms',2200,600)
    p.hand(1240,3180,'sit down. there is room on the bench.',size=104,col=BIRO,rot=-1.5,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(248,246,236),363,low,tex='Paper001',amt=.6);p.CREDIT=CREDIT
    if not p.low:p.block(150,150,2330,420,BLUE,0)
    p.text(1240,320,'CITY BUS TIMETABLE','Oswald',150,p.on(CREAM,TONER),'ms',2000,700)
    p.text(1240,400,'SAVANNAH. STOP: THE BENCH BY THE SQUARE. WEEKDAYS','Oswald',52,p.on(CREAM,TONER),'ms',2000,500)
    X=[150,600,1000,1400];p.lines([(150,520,1400,520)],INK,5)
    for x,t in zip(X,('ROUTE','EVERY','LAST BUS')):p.text(x+30,500,t,'Oswald',44,BLUE,'ls',360,600)
    R=[('4','20 min','6.10 pm'),('7','30 min','6.40 pm'),('9','15 min','7.05 pm'),('11','30 min','5.50 pm'),('12','hourly','8.00 pm'),('14','20 min','6.55 pm'),('16','hourly','7.30 pm'),('20','30 min','6.20 pm')]
    y=520
    for i,r in enumerate(R):
        y+=130;p.lines([(150,y,1400,y)],(170,170,170),2)
        for x,t in zip(X,r):p.text(x+30,y-40,t,'SpecialElite',58,INK,'ls',360)
    p.lines([(x,440,x,y) for x in X],INK,3)
    p.text(150,y+110,'No eating on the bus. No running for the bus. No running.','SpecialElite',44,INK,'ls',1250)
    p.photo(S('run'),(.0,.0,1,1),1000,560,760,y+620,-3,1.0,border=16,tapes=((0,-1,90),))
    p.photo(S('boat'),(.0,.0,1,1),1000,560,760,y+1330,3,1.0,border=16,tapes=((0,-1,80),))
    N=['note from a man on the bench:','grew up in greenbow, alabama.','got leg braces. ran out of them.','played football. met the president.','went to the army. met bubba.','bubba knew all about shrimp.','got a shrimp boat. named her jenny.','a storm took every boat but mine.','played ping pong in china.','went running. kept going for years.','put money in a fruit company.','waiting for jenny. she lives near.','the lady says no bus needed.','five or six blocks. i will walk.','have a chocolate. there are some left.']
    for i,t in enumerate(N):p.hand(1470,600+i*178,t,size=74,col=BIRO,rot=-.8+(i%3)*.5,seed=i,w=840)
    p.lines([(1440,560,1440,3300)],(200,200,220),2)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(40,40,CW-40,F-40,INK,4,10)
    for x,y in((80,80),(CW-80,80),(80,F-80),(CW-80,F-80)):p.draw(lambda d,x=x,y=y:d.ellipse((x-18,y-18,x+18,y+18),outline=255,width=5),(150,150,150))
    if not p.low:p.block(130,60,CW-130,150,RED,0)
    p.text(CW//2,128,'GREENBOW, ALABAMA. CROSS COUNTRY','Oswald',40,p.on(CREAM,TONER),'ms',CW-300,600)
    p.photo(S(c['st']),c['crop'],290,300,260,330,-2,c['g'],border=10,credit=False)
    p.text(780,280,str(k+1).zfill(3),'Oswald',140,INK,'ms',560,700)
    p.lines([(470,420,CW-80,420)],INK,3)
    p.text(470,470,'RUNNER: '+c['n'].upper(),'Oswald',30,BLUE,'ls',600,600)
def back(p,k,c):
    p.text(60,110,'YOUR PART','Oswald',60,BLUE,'ls',400,700);p.text(CW-60,110,c['n'],'SpecialElite',44,INK,'rs',620)
    p.lines([(60,140,CW-60,140)],INK,4)
    job(p,c,60,210,1060,48,'SpecialElite');p.text(60,505,'If you get tired, go home. If you get hungry, eat.','SpecialElite',30,RED,'ls',1060)
def card(p,n):
    c1=(RED,GRN)[n]
    p.text(90,210,'THE SHRIMP LIST','Oswald',140,c1,'ls',1480,700);p.text(90,280,'THE WHOLE TABLE PLAYS. BUBBA KNEW THEM ALL','Oswald',40,INK,'ls',1480,500)
    p.para(90,350,'Go round the table. Each person names a way to cook shrimp, or a shrimp dish. Barbecued, boiled, in a gumbo, on a skewer, anything real. Nobody may repeat one already said. Stall for more than five seconds, or repeat, and you are out of that round. Last one talking wins.','SpecialElite',40,1480,INK,1.36)
    p.text(90,760,'WRITE THEM DOWN AS YOU GO','Oswald',44,c1,'ls',1000,600)
    for i in range(24):
        x=90+(i%2)*740;y=840+(i//2)*80;p.text(x,y+50,str(i+1)+'.','SpecialElite',34,INK,'ls');p.lines([(x+70,y+56,x+690,y+56)],(170,170,170),2)
    p.text(90,1880,'Next round, do it with things you can buy for a dollar. Most rounds won picks the film.','SpecialElite',38,INK,'ls',1480)
    p.lines([(90,2030,1570,2030)],INK,4)
    p.text(90,2100,'SHRIMP FOR THE FOOD, OUT OF FIVE','Oswald',40,c1,'ls',760,600)
    for i in(0,1):
        for q in range(5):
            x=880+q*130;y=DISH['y'][i]-18
            if p.low:p.draw(lambda d,x=x,y=y:d.arc((x-40,y-36,x+40,y+44),200,500,fill=255,width=14),TONER)
            else:p.draw(lambda d,x=x,y=y:d.arc((x-40,y-36,x+40,y+44),200,500,fill=255,width=18),(236,120,90))
IST=['bench','run','boat','young','dan','bubba'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['the bench has room','wear running shoes','bring a raincoat, just in case','sit anywhere you like','bring your appetite','ask about the shrimp']
def invite(k):
    p=Page(IW,IH,(60,40,30),420+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(80,80,1000,1840,(236,224,200),30)
    p.box(110,110,970,1810,CHOC,8,24)
    p.draw(lambda d:[d.ellipse((150+i*130,1700,240+i*130,1790),fill=255) for i in range(6)],CHOC)
    p.text(540,260,'Assorted','Lobster',110,RED,'ms',760);p.text(540,330,'A BOX OF CHOCOLATES. YOU NEVER KNOW','Oswald',34,CHOC,'ms',760,500)
    p.photo(S(IST[k]),ICR[k],640,360,540,600,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,880,'Dinner and a film. Have a chocolate.','SpecialElite',40,INK,'ms',760)
    p.hand(540,980,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m')
    p.lines([(220,1310,860,1310)],INK,3)
    p.text(540,1380,'COMING AS '+CAST[k]['n'].upper(),'Oswald',38,RED,'ms',760,600)
    for y,s in((1500,'HOST'),(1610,'WHEN')):p.text(200,y,s,'Oswald',30,INK,'ls',200,600);p.lines([(320,y+16,880,y+16)],INK,3)
    return p
TABLE=(56,62,52);ORDER='shrimp|fried chicken|biscuit|cobbler|chocolate|gumbo'
META={'host':'the man on the bench','door':('Door sign: bus stop','Bus stop. Please wait here, sit as long as you like. Forrest Gump tonight.'),'show':('The bus timetable, with one very long note','A Savannah bus timetable with a whole life story written down the side, from Greenbow to the shrimp boat to the run'),'place':('Running bib place cards with a secret job','Six running race bibs with a photo on the front and a secret job on the back'),'game':('The shrimp list','Go round the table naming ways to cook shrimp, no repeats, then shrimp for the food'),'whole':'The Forrest Gump kit laid out flat: the bus stop door sign, the bus timetable, running bib place cards, a shrimp list card and a chocolate box invite','inside':['A bus stop sign for the door','The bus timetable with one very long note','A running bib and a secret job for each guest','A shrimp list card for every two guests','A chocolate box invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
