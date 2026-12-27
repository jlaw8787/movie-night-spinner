"""Mean Girls (2004). Where you sit is who you are, and on Wednesdays it is pink.
Showpiece: Janis's cafeteria map. Door: you can sit with us. Place: nice pages from a burn book. Game: a mathletes final, each card holds the other card's answers. Invite: a candy cane gram."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Mean Girls (2004)';KEY='mean-girls-2004';PRE='meangirls'
STILLS={
 'cady':(99,),
 'regina':(41,),
 'trio':(51,),
 'karen':(40,),
 'grass':(58,),
 'damian':(31,),
 'walk':(4,),
 'lunch':(12,),
 'book':(34,),
 'mouse':(42,),
 'aaron':(72,),
 'duvall':(69,),
 'mall':(56,)
}
CREDIT='Mean Girls (2004), Paramount Pictures. Still via TMDB.';SHORT='Mean Girls (2004). Still via TMDB.'
INK=(40,28,40);PINK=(226,62,140);LP=(252,220,234);RD=(206,40,60);GR=(60,140,80);PAPER=(252,248,246)
S=lambda i:f'meangirls-{i}'
CAST=[dict(n='Cady Heron',st='cady',crop=(0.25,0.0,0.85,1),g=1.0,job='You are new here and you were home-schooled. Ask how everything works. Win one argument with maths.'),
 dict(n='Regina George',st='regina',crop=(0.15,0.0,0.75,1),g=1.0,job='You are the queen of this table. Compliment someone\'s outfit, then ask where they got it in a way that makes them unsure.'),
 dict(n='Gretchen Wieners',st='trio',crop=(0.36,0.0,0.7,1),g=1.05,job='Try to make one word happen tonight. Keep using it. Mention your dad invented Toaster Strudel.'),
 dict(n='Karen Smith',st='karen',crop=(0.2,0.0,0.8,1),g=1.0,job='Give the weather forecast at least once. Get one fact wonderfully wrong and stand by it.'),
 dict(n='Janis Ian',st='grass',crop=(0.38,0.12,0.6,0.62),g=1.1,job='You run the art freaks. Draw a map of where everyone is sitting and who should not sit together.'),
 dict(n='Damian',st='damian',crop=(0.45,0.0,0.85,0.75),g=1.1,job='Be very fabulous. Point at one guest and announce, loudly, that they don\'t even go here.')]
stock=lambda k:LP
NAME=dict(x=56,y=420,w=600,s=118)
GSTOCK=[PAPER,(250,244,246)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1180,w=820,s=120,f='felt',rot=-1,col=[200,30,100],a='m'),host=dict(x=330,y=1560,w=670,s=92),day=dict(x=330,y=1680,w=400,s=92),time=dict(x=790,y=1680,w=220,s=92))
def door(low):
    p=Page(2480,3508,LP,211,low);p.CREDIT=CREDIT
    p.bleed(S('walk'),(.0,.05,1,1),0,0,2480,1500,1.05)
    p.text(1240,1800,'"You can\'t sit with us!"','ArchivoBlack',150,PINK,'ms',2300)
    p.text(1240,1960,'Tonight, you can. There is a seat for everyone.','PermanentMarker',90,INK,'ms',2240)
    for i,t in enumerate(('On Wednesdays we wear pink. Today counts.','Ponytails allowed. Once.','Track pants only on Fridays.')):p.text(1240,2200+i*130,t,'Schoolbell',86,INK,'ms',2240)
    p.lines([(300,2640,2180,2640)],PINK,6)
    p.text(1240,2800,'MEAN GIRLS TONIGHT, WITH DINNER','ArchivoBlack',110,INK,'ms',2240)
    p.hand(1240,3120,'get in, loser, we\'re having dinner',size=150,col=PINK if not low else TONER,rot=-3,seed=4,a='m',w=2200,font='PermanentMarker');return p.out('door-black' if low else 'door')
TB=[(330,700,900,880,'FRESHMEN'),(1120,700,1690,880,'ROTC GUYS'),(1880,700,2200,1060,'PREPS'),(330,1080,900,1260,'JV JOCKS'),(1120,1080,1690,1260,'VARSITY JOCKS'),(1880,1260,2200,1640,'BURNOUTS'),(330,1460,900,1640,'GIRLS WHO EAT THEIR FEELINGS'),(1120,1460,1690,1640,"GIRLS WHO DON'T EAT ANYTHING"),(330,1840,900,2020,'DESPERATE WANNABES'),(1120,1840,1690,2020,'ART FREAKS (US)')]
def show(low):
    p=Page(2480,3508,PAPER,213,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    for y in range(300,3400,80):p.lines([(120,y,2360,y)],(170,200,230),2)
    p.lines([(260,120,260,3420)],(230,120,130),3)
    p.text(330,240,'NORTH SHORE HIGH. THE CAFETERIA','ArchivoBlack',84,INK,'ls',2000)
    p.hand(330,420,'where you sit is everything. here is the map.',size=96,col=INK,rot=-1,seed=3,w=2000,font='PermanentMarker')
    p.box(300,560,2230,2240,INK,6);p.text(1260,610,'WINDOWS','Schoolbell',40,INK,'ms')
    for x0,y0,x1,y1,t in TB:
        p.box(x0,y0,x1,y1,INK,5,14);p.para(x0+20,y0+40,t,'PermanentMarker',46,x1-x0-40,INK,1.1)
    p.box(1880,1840,2200,2140,PINK,9,14);p.para(1900,1900,'THE PLASTICS','PermanentMarker',54,280,PINK,1.1)
    p.hand(1600,2210,'beware.',size=110,col=PINK,rot=-6,seed=8,font='PermanentMarker')
    p.lines([(1880,2160,1700,2190)],PINK,5)
    p.text(330,2380,'THE PLASTICS\' RULES, AS EXPLAINED','ArchivoBlack',56,INK,'ls',1900)
    for i,t in enumerate(('"On Wednesdays we wear pink."','Hair in a ponytail once a week. You picked today? Bold.','Jeans or track pants on Fridays only.','Ask the others before you date anyone\'s ex.')):p.hand(360,2500+i*110,t,size=80,col=PINK if i==0 else INK,rot=-.5,seed=10+i,w=1250,font='Schoolbell')
    p.photo(S('lunch'),(.0,.0,1,1),640,380,1960,2690,4,1.05,border=22,tapes=((0,-1,80),))
    p.photo(S('book'),(.1,.0,.95,1),560,380,1820,3130,-3,1.05,border=22,tapes=((0,-1,80),))
    p.hand(330,3080,'she doesn\'t even go here',size=96,col=INK,rot=-2,seed=13,w=1100,font='PermanentMarker')
    p.hand(330,3240,'love, J. & D.',size=96,col=PINK,rot=2,seed=14,w=900,font='PermanentMarker');return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:
        for i,(x,y,r) in enumerate(((120,90,0),(700,70,20),(860,470,-15),(80,470,10))):p.draw(lambda d,x=x,y=y:[d.ellipse((x-40,y-16,x,y+14),fill=255),d.ellipse((x,y-16,x+40,y+14),fill=255)],PINK,.35)
    p.photo(S(c['st']),c['crop'],290,330,975,282,(-3,2.5,-2,3,-2.5,2)[k],c['g'],border=16,tapes=((0,-1,80),))
    p.text(56,150,'THE NICE BOOK','ArchivoBlack',58,PINK,'ls',640);p.text(56,200,'NOT A BURN BOOK. PAGE '+str(k+3)+'.','Schoolbell',34,INK,'ls',640)
    p.lines([(56,440,720,440)],INK,3);p.text(56,500,'is the best person at this table, said '+c['n'].split()[0]+'.','Schoolbell',32,INK,'ls',700)
def back(p,k,c):
    p.text(56,110,"Tonight you're",'Schoolbell',52,INK,'ls');p.text(CW-56,118,c['n'],'ArchivoBlack',58,PINK,'rs',680);p.lines([(56,150,CW-56,150)],PINK,5)
    job(p,c,56,206,1070,50,'Schoolbell');p.text(56,505,'Stop trying to make the main course happen. It is happening.','Schoolbell',32,INK,'ls')
QA=[[('Glen Coco gets four candy canes. Cady gets none. How many between them?','4'),('Wednesdays are pink. How many pink days in four weeks?','4'),('Karen says there is a thirty percent chance it is already raining. What is the chance it is not?','70 percent'),('Each of the four Plastics gets three candy canes. How many in total?','12'),('What is the limit of 1 over x, as x goes to 0?','It does not exist')],
    [('A ponytail is allowed once a week. How many in a year of 52 weeks?','52'),('Gretchen eats two Toaster Strudels a day for a week. How many?','14'),('Jeans only on Fridays. How many jeans days in two weeks?','2'),('A Burn Book has 40 pages. Cady adds 10 more. How many pages?','50'),('The Plastics are four girls at a table for ten. How many empty seats?','6')]]
def card(p,n):
    c1=(PINK,RD)[n];me=QA[n%2];them=QA[1-n%2]
    p.text(90,190,'Mathletes Final','ArchivoBlack',120,c1,'ls',1480);p.text(90,260,'FOR TWO. PLAY IT OVER DINNER, BEFORE THE FILM','Schoolbell',40,INK,'ls',1480)
    p.para(90,320,'Your partner reads you their questions and you read them yours. Their answers are at the bottom of your card, so no peeking at your own. One point each. Sudden death if it is a tie.','Schoolbell',40,1480,INK)
    p.text(90,560,'READ THESE TO YOUR PARTNER','ArchivoBlack',40,INK,'ls')
    y=640
    for i,(q,a) in enumerate(them):
        p.text(90,y,str(i+1),'ArchivoBlack',60,c1,'ls');p.para(180,y-44,q,'Schoolbell',44,1380,INK,1.15);y+=180
    p.lines([(90,1560,1570,1560)],c1,4)
    p.text(90,1630,'YOUR ANSWERS, WRITE THEM HERE','ArchivoBlack',40,INK,'ls')
    for i in range(5):p.text(90+i*296,1730,str(i+1),'ArchivoBlack',40,c1,'ls');p.lines([(130+i*296,1740,350+i*296,1740)],INK,3)
    p.text(90,1840,'THE ANSWERS TO THE QUESTIONS YOUR PARTNER READS YOU: ','Schoolbell',30,INK,'ls',1480)
    p.text(90,1895,',   '.join(f'{i+1} is {a}' for i,(q,a) in enumerate(me)),'Schoolbell',34,INK,'ls',1480)
    p.text(90,1950,'Your partner keeps these covered with a thumb until the end.','Schoolbell',30,c1,'ls',1480)
    p.lines([(90,2010,1570,2010)],INK,5)
    for i in(0,1):
        for q in range(5):
            x=820+q*120;y=DISH['y'][i]-14
            p.draw(lambda d,x=x,y=y:[d.arc((x-4,y-40,x+30,y-6),180,360,fill=255,width=10),d.line((x-4,y-23,x-4,y+40),fill=255,width=10)],RD if not p.low else TONER)
            if not p.low:p.draw(lambda d,x=x,y=y:[d.line((x-9,y-8+j*16,x+1,y-14+j*16),fill=255,width=4) for j in range(4)],(255,255,255),.9)
    p.text(90,2320,'HOW MANY CANDY CANES IS THE FOOD WORTH?','ArchivoBlack',44,INK,'ls',1480)
IST=['walk','mall','lunch','mouse','aaron','duvall'];ICR=[(.0,.05,1,1),(.0,.0,1,1),(.0,.0,1,1),(.1,.0,1,1),(.1,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.05,1.05,1.05,1.05,1.05]
INT=['wear pink, it is Wednesday somewhere','bring your best compliment','no carbs, just kidding','dress as a mouse, duh','come as you are','no Burn Books at the table']
def invite(k):
    p=Page(IW,IH,(255,236,244),270+k);p.CREDIT=SHORT
    p.box(70,70,IW-70,IH-70,PINK,8,40)
    p.text(540,230,'CANDY CANE GRAM','ArchivoBlack',84,PINK,'ms',900);p.text(540,300,'DELIVERED IN HOMEROOM. READ IT OUT LOUD.','Schoolbell',38,INK,'ms',900)
    p.photo(S(IST[k]),ICR[k],800,470,540,620,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=20,tapes=((0,-1,80),))
    p.text(540,980,'One for you, for dinner and a film.','Schoolbell',50,INK,'ms',880)
    p.text(540,1060,'FOR','ArchivoBlack',36,INK,'ms',860)
    p.lines([(150,1220,930,1220)],PINK,4)
    p.text(540,1320,'YOU GO, COMING AS','ArchivoBlack',34,INK,'ms',860);p.text(540,1420,CAST[k]['n'],'ArchivoBlack',76,PINK,'ms',860)
    for y,s in((1560,'FROM'),(1680,'WHEN')):p.text(150,y,s,'ArchivoBlack',42,INK,'ls');p.lines([(330,y+20,930,y+20)],PINK,4)
    p.hand(540,1820,INT[k],'PermanentMarker',54,INK,.5,k,820,'m');return p
TABLE=(70,40,60);ORDER='strudel|pink|candy|pizza|salad|fries'
META={'host':'Regina, for one night only','door':("Door sign: you can sit with us","You can't sit with us, but tonight you can. On Wednesdays we wear pink. Mean Girls tonight."),'show':("Janis's cafeteria map","A hand drawn map of the cafeteria with every group's table, the Plastics marked beware, and the Plastics' rules"),'place':('Nice book place cards with a secret job','Six pink pages from a nice book, not a burn book, with a photo on the front and a secret job on the back'),'game':('Mathletes final','A maths quiz for two where each card holds the other card\'s answers, then candy canes for the food'),'whole':'The Mean Girls kit laid out flat: the you can sit with us door sign, the cafeteria map, nice book place cards, a mathletes game and a candy cane gram invite','inside':['A you can sit with us sign for the door',"Janis's cafeteria map",'A nice book page and a secret job for each guest','A mathletes card for every two guests','A candy cane gram for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
