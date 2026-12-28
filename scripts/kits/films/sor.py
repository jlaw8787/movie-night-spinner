"""School of Rock (2003). A broke rock musician talks his way into a job as a substitute teacher at a strict prep school and turns his class into a band.
Showpiece: the band roles chart on the blackboard, every kid's part chalked up. Door: band practice in progress. Place: a gold star stuck on an exercise book page. Game: clap it back, the pattern grows. Invite: a field trip permission slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="School of Rock (2003)";KEY='school-of-rock-2003';PRE='sr'
STILLS={
 'dewey':(17,),
 'summer':(12,),
 'mullins':(11,),
 'zack':(14,),
 'boots':(8,),
 'kit':(7,),
 'chart':(0,),
 'class':(5,),
 'stage':(15,),
 'mic':(16,),
 'axe':(22,),
 'solo':(9,)
}
CREDIT="School of Rock (2003), Paramount Pictures. Still via TMDB.";SHORT='School of Rock (2003). Still via TMDB.'
INK=(24,24,30);NAVY=(26,40,82);GOLD=(222,172,40);RRED=(198,36,40);BOARD=(44,74,60);CHALK=(236,236,228);WOOD=(124,84,50);LINE=(150,186,220);MARG=(214,90,90);PAPER=(250,249,242);GREY=(104,104,112);CREAM=(248,242,222)
S=lambda i:f'sr-{i}'
CAST=[dict(n='Dewey Finn',st='dewey',crop=(0.2,0.0,0.8,1),g=1.0,ro='LEAD VOCALS, RHYTHM GUITAR',job='You are the substitute teacher, more or less. Call everyone by their surname. Turn any question about maths into a lesson about music.'),
 dict(n='Summer Hathaway',st='summer',crop=(0.28,0.06,0.56,0.56),g=1.0,ro='BAND MANAGER',job='You are the band manager and you keep a list. Hand out gold stars for good manners. Take one back from anyone who talks with their mouth full.'),
 dict(n='Principal Mullins',st='mullins',crop=(0.22,0.04,0.52,0.58),g=1.15,ro='PRINCIPAL',job='You run the school and you run a tight ship. Check the time often. If anyone mentions Stevie Nicks, relax completely for one whole course.'),
 dict(n='Zack Mooneyham',st='zack',crop=(0.18,0.29,0.36,0.61),g=1.05,ro='LEAD GUITAR',job='You play lead guitar and you take it very seriously. Play air guitar whenever someone says something good. No smiling until dessert.'),
 dict(n='The Platform Boots',st='boots',crop=(0.12,0.0,0.62,1),g=1.0,ro='WARDROBE',job='You are the star boots from the costume box. Stand up tall whenever someone new walks in. Pay one person a compliment on their outfit every course.'),
 dict(n='The Drum Kit',st='kit',crop=(0.24,0.1,0.74,0.95),g=1.05,ro='DRUMS',job='You keep time for the whole table. Count everyone in to each course: one, two, three, four. If the talk drags, tap a soft beat on the table.')]
stock=lambda k:PAPER
NAME=dict(x=560,y=218,w=560,s=112)
GSTOCK=[PAPER,(246,244,236)]
DISH=dict(x=130,y=(1260,1360),w=560,s=40)
FIELDS=dict(guest=dict(x=560,y=1128,w=600,s=96,f='felt',rot=-1,col=[24,24,30],a='m'),host=dict(x=350,y=1282,w=560,s=70),day=dict(x=350,y=1394,w=300,s=70),time=dict(x=800,y=1394,w=170,s=70))
def pick(p,x,y,s,col=INK,fill=None,w=4):
    """a guitar pick, point down: the hull of two wide round corners and one tight one"""
    t=np.linspace(0,2*np.pi,40);Q=[]
    for cx,cy,r in((-s*.5,-s*.45,s*.42),(s*.5,-s*.45,s*.42),(0,s*.62,s*.16)):Q+=[(x+cx+r*np.cos(u),y+cy+r*np.sin(u)) for u in t]
    H=cv2.convexHull(np.array(Q,np.float32))[:,0];P=[tuple(v) for v in H]
    if fill and not p.low:p.draw(lambda d:d.polygon(P,fill=255),fill,1.)
    p.draw(lambda d:d.line(P+P[:1],fill=255,width=w),col)
def star(p,x,y,r,rot=0):
    return [(x+(r if i%2==0 else r*.48)*np.sin(np.pi*i/5+rot),y-(r if i%2==0 else r*.48)*np.cos(np.pi*i/5+rot)) for i in range(10)]
def guitar(p,x,y,s,col,op=.85,rot=0):
    """a chalk guitar, two horned body, drawn flat"""
    def g(d):
        d.ellipse((x-s*.55,y-s*.1,x+s*.55,y+s*.8),fill=255);d.ellipse((x-s*.5,y-s*.45,x-s*.05,y+s*.15),fill=255);d.ellipse((x+s*.05,y-s*.45,x+s*.5,y+s*.15),fill=255)
        d.rectangle((x-s*.07,y-s*1.6,x+s*.07,y),fill=255);d.polygon([(x-s*.13,y-s*1.6),(x+s*.13,y-s*1.6),(x+s*.1,y-s*1.95),(x-s*.1,y-s*1.95)],fill=255)
    p.draw(g,col,op)
    if not p.low:p.draw(lambda d:[d.ellipse((x-s*.12,y+s*.25,x+s*.12,y+s*.49),fill=255),d.rectangle((x-s*.2,y+s*.55,x+s*.2,y+s*.6),fill=255)],BOARD,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else NAVY,3101,low,tex='Paper006',amt=.4);p.CREDIT=CREDIT
    p.box(110,110,2370,3398,p.on(GOLD,TONER),10,0);p.box(140,140,2340,3368,p.on(GOLD,TONER),4,0)
    p.text(1240,330,'HORACE GREEN. CLASSROOM NOTICE','Graduate',62,p.on(GOLD,TONER),'ms',2000)
    p.text(1240,600,'BAND PRACTICE','Bungee',230,p.on(CHALK,TONER),'ms',2050)
    p.text(1240,800,'IN PROGRESS','Bungee',190,p.on(RRED,TONER),'ms',2050)
    p.photo(S('class'),(.0,.0,1,1),1700,956,1240,1460,1.5,1.0,border=30,tapes=((-.92,-1,-26),(.92,-1,26)))
    R=['Instruments are tuned.','Homework is listening.','Dinner is at seven.']
    for i,t in enumerate(R):p.text(1240,2200+i*130,t,'Graduate',92,p.on(CHALK,TONER),'ms',2000)
    def note(q):
        q.lines([(30,y,q.W-30,y) for y in range(130,q.H,80)],LINE,2);q.lines([(110,0,110,q.H)],MARG,3)
        q.hand(150,150,'If Principal Mullins asks,','PermanentMarker',64,RRED,-1,7,w=q.W-200)
        q.hand(150,250,'this is maths.','PermanentMarker',78,RRED,-1,8,w=q.W-200)
        q.hand(q.W-70,350,'Mr S','ReenieBeanie',96,BIRO,-3,9,w=300,a='r')
    p.slip(1240,2900,1500,420,-2,PAPER,note,3121)
    p.text(1240,3290,'SCHOOL OF ROCK TONIGHT, WITH DINNER','Graduate',76,p.on(GOLD,TONER),'ms',2000)
    return p.out('door-black' if low else 'door')
R1=[('LEAD VOCALS','Mr S'),('LEAD GUITAR','Zack'),('DRUMS','Freddy'),('BASS','Katie'),('KEYBOARDS','Lawrence'),('BACKING VOCALS','Alicia, Marta, Tomika'),('BAND MANAGER','Summer')]
R2=[('STYLIST','Billy'),('LIGHTS','Gordon'),('SPECIAL EFFECTS','Marco'),('SECURITY','Frankie, Leonard'),('GROUPIES','Michelle, Eleni'),('ROADIES','everyone else'),('PARENTS','do not tell them')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (236,230,214),3103,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    C=p.on(CHALK,TONER);Y=p.on((240,214,90),TONER);Pk=p.on((240,150,160),TONER)
    p.block(70,70,2410,3000,WOOD,6,1.);p.block(120,120,2360,2950,BOARD,0,1.)
    if p.low:p.box(120,120,2360,2950,TONER,4)
    if not p.low:
        for k in range(14):yy=200+k*200;p.draw(lambda d,yy=yy:d.line((160,yy+20*np.sin(k),2320,yy-30*np.cos(k)),fill=255,width=60),(70,100,86),.18)
    p.text(230,380,'THE BAND','Schoolbell',230,C,'ls',1300,op=.9)
    p.lines([(230,420,1260,420)],C,8)
    p.text(230,520,'class project. top secret.','Schoolbell',84,Y,'ls',1200,op=.9)
    p.photo(S('chart'),(.0,.0,1,1),760,428,1880,420,4,1.0,border=18,tapes=((0,-1,88),))
    def col(L,x,y0):
        for i,(a,b) in enumerate(L):
            y=y0+i*230;p.text(x,y,a,'Schoolbell',64,Y,'ls',1000,op=.88)
            p.text(x+40,y+96,b,'Schoolbell',96,C,'ls',1000,op=.92)
            p.draw(lambda d,y=y:d.line((x-60,y-24,x-24,y-24),fill=255,width=7),C,.8)
    col(R1,260,820);col(R2,1340,820)
    p.draw(lambda d:d.line((1250,800,1250,2380),fill=255,width=6),C,.5)
    guitar(p,2080,2560,180,C,.8)
    p.text(260,2640,'BATTLE OF THE BANDS','Schoolbell',110,Pk,'ls',1600,op=.92)
    p.text(260,2790,'prize $20,000. rent: also due.','Schoolbell',84,C,'ls',1500,op=.88)
    p.block(120,2950,2360,3040,(150,112,74),0,1.)
    for i,(x,c) in enumerate(((520,CHALK),(700,(240,214,90)),(860,(240,150,160)))):p.block(x,2930,x+130,2962,c,10,1.)
    p.block(1700,2910,1980,2970,(60,60,64),6,1.);p.block(1700,2950,1980,2970,(200,180,150),0,1.)
    p.text(1240,3200,'Copy it into your book. This will be on the test.','Graduate',64,INK,'ms',2200)
    p.text(1240,3330,'There is no test.','Graduate',52,RRED,'ms',2200)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.lines([(0,y,CW,y) for y in range(120,F,74)],LINE,2);p.lines([(120,0,120,F)],MARG,3)
    P=star(p,270,F/2+12,250,.08)
    if not p.low:p.draw(lambda d:d.polygon([(a+6,b+8) for a,b in P],fill=255),(150,130,90),.35,4)
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),GOLD,1.)
    p.draw(lambda d:d.line(P+P[:1],fill=255,width=6),p.on((176,128,20),TONER))
    p.cut(S(c['st']),c['crop'],250,250,270,F/2+22,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((145,F/2-103,395,F/2+147),outline=255,width=6),p.on((176,128,20),TONER))
    p.lines([(560,240,CW-60,240)],INK,3)
    p.text(560,300,c['ro'],'Graduate',34,p.on(RRED,TONER),'ls',CW-620)
    p.text(560,360,c['n'].upper(),'Graduate',30,INK,'ls',CW-620)
    p.text(CW-60,470,'mr s says: well done.','Schoolbell',40,BIRO,'rs',500)
def back(p,k,c):
    p.lines([(0,y,CW,y) for y in range(150,F,74)],LINE,2);p.lines([(120,0,120,F)],MARG,3)
    p.text(150,110,'Your part in the band','Graduate',52,NAVY,'ls',640);p.text(CW-60,104,c['ro'].split(',')[0],'Graduate',26,RRED,'rs',300)
    job(p,c,150,214,980,44,'Schoolbell',INK,1.5,4);p.text(150,520,'Top secret. Do not tell the parents.','Schoolbell',38,RRED,'ls',980)
SND=[('C','clap'),('S','snap'),('T','tap the table'),('K','knee slap'),('H','say hey')]
def card(p,n):
    c1=(RRED,NAVY)[n];c2=(NAVY,RRED)[n]
    p.text(110,250,'CLAP IT','Bungee',150,c1,'ls',900,rot=3)
    p.text(820,300,'BACK','Bungee',220,c2,'ls',700,rot=3)
    p.text(110,380,'A RHYTHM GAME FOR TWO. THE PATTERN GROWS','Graduate',36,INK,'ls',1450)
    p.para(110,470,'One player starts with two sounds from the key. The other copies them exactly, then adds one more. Back and forth, one more sound each turn, no writing it down. Miss a sound, get the order wrong or freeze, and the round ends. The longest pattern you got right is your score. Best of three picks the film.','Nunito',42,1440,INK,1.34,wt=600)
    y=950
    for i,(a,b) in enumerate(SND):
        x=200+i*310;p.cut_dot(x,y,62,(255,255,255),c1,6);p.text(x,y+24,a,'Bungee',70,c1,'ms',100);p.text(x,y+120,b,'Graduate',32,INK,'ms',290)
    p.box(80,1110,GW-80,1420,INK,4,10)
    p.text(130,1165,'GUITAR PICKS FOR THE FOOD. ONE TO FIVE','Graduate',34,c1,'ls',1000)
    for i in(0,1):
        for q in range(5):pick(p,830+q*130,DISH['y'][i]-14,40,INK,None,5)
    p.text(110,1500,'THE PATTERN GROWS','Bungee',60,c2,'ls',1000)
    p.text(110,1560,'Shade a bar for every sound you got right. Longest wins the round.','Nunito',38,INK,'ls',1450,wt=600)
    for j,s in enumerate(('YOU','THEM')):
        x0=110+j*760;p.text(x0,2240,s,'Bungee',46,c1,'ls',200)
        for q in range(10):
            h=60+q*52;x=x0+150+q*56;p.box(x,2210-h,x+46,2210,INK,3,4);p.text(x+23,2250,str(q+3),'Graduate',28,GREY,'ms',50)
    p.text(GW/2,2330,('If anyone does a guitar solo by mouth, that counts as hey.','Clapping on the wrong beat is still clapping.')[n],'Graduate',32,c2,'ms',1480)
IST=['stage','class','chart','mic','axe','solo'];ICR=[(.0,.0,1,1)]*6;IG=[1.05,1.0,1.0,1.0,1.0,1.05]
def invite(k):
    p=Page(IW,IH,BOARD,3140+k,tex='Paper006',amt=.45);p.CREDIT=SHORT
    def m(q):
        W=q.W
        q.text(W/2,110,'HORACE GREEN','Graduate',56,NAVY,'ms',W-100);q.text(W/2,170,'PERMISSION SLIP. CLASS FIELD TRIP','Graduate',30,RRED,'ms',W-100)
        q.lines([(60,205,W-60,205)],NAVY,4)
        q.photo(S(IST[k]),ICR[k],700,394,W/2,440,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
        q.para(70,720,'Dear parent or guardian, your child is invited on a class trip to dinner and a film. Snacks provided. Instruments optional.','Nunito',36,W-140,INK,1.36,wt=600)
        q.text(70,960,'STUDENT','Graduate',28,GREY,'ls',200);q.lines([(70,1005,W-70,1005)],INK,3)
        q.text(W/2,1065,'BAND PART: '+CAST[k]['ro'],'Graduate',28,RRED,'ms',W-120)
        for yy,s in((1140,'TEACHER'),(1252,'WHEN')):q.text(70,yy,s,'Graduate',28,GREY,'ls',220);q.lines([(240,yy+12,W-70,yy+12)],INK,3)
        q.lines([(0,1340,W,1340)],GREY,2)
        for x in range(20,W,36):q.lines([(x,1340,x+18,1340)],PAPER,4)
        q.text(70,1405,'I give permission. Rock responsibly.','Schoolbell',40,INK,'ls',W-140)
        q.text(70,1470,'Return to Mr S by Friday.','Schoolbell',40,BIRO,'ls',W-140)
        q.text(70,1550,'PARENT OR GUARDIAN','Graduate',26,GREY,'ls',360);q.lines([(400,1556,W-70,1556)],INK,3)
    p.slip(540,940,920,1600,-1.2,PAPER,m,3150+k)
    p.tape(540,150,92,k)
    return p
TABLE=(30,52,44);ORDER='beat the man|gold star|guitar|fruit punch|corn dog|burger|sandwich'
META={'host':'Mr S, the substitute','door':('Door sign: band practice in progress','A classroom notice: band practice in progress, instruments tuned, homework is listening, and a note from Mr S that if Principal Mullins asks, it is maths. School of Rock tonight.'),'show':('The band roles chart on the blackboard','The blackboard with every part in the band chalked up, from Zack on lead guitar to Summer as band manager and everyone else as roadies, plus the Battle of the Bands prize'),'place':('Gold star place cards with a secret job','Six exercise book pages with a gold star photo, a part in the band and a secret job on the back'),'game':('Clap it back','A rhythm game for two: copy the pattern, add one sound, and the longest wins, then guitar picks for the food'),'whole':'The School of Rock kit laid out flat: the band practice door notice, the band roles blackboard, gold star place cards, a clap it back card and a field trip permission slip invite','inside':['A band practice notice for the door','The band roles chart on the blackboard','A gold star and a secret job for each guest','A clap it back card for every two guests','A field trip permission slip for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
