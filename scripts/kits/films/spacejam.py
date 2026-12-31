"""Space Jam (1996). A basketball legend is pulled into a cartoon world to help the Tune Squad win a game against alien invaders.
Showpiece: the secret stuff bottle label. Door: the Tune Squad locker room. Place: jersey roster cards. Game: cartoon physics. Invite: a courtside ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Space Jam (1996)";KEY='space-jam-1996';PRE='sjm'
STILLS={'mj':(4,),'bugs':(4,),'lola':(9,),'monstars':(3,),'bill':(1,),'swack':(8,),'court':(22,),'stuff':(14,),'mon':(7,)
}
CREDIT="Space Jam (1996), Warner Bros. Still via TMDB.";SHORT='Space Jam (1996). Still via TMDB.'
INK=(24,24,40);ORANGE=(240,120,30);BLUE=(30,80,170);RED=(214,40,46);PURPLE=(60,30,96);WHITE=(252,250,246)
S=lambda i:f'sjm-{i}'
CAST=[dict(n='Michael',st='mj',f=(.45,.36,.76),job='You are the star player. Pass the bread to everyone before you take any.'),
 dict(n='Bugs Bunny',st='bugs',f=(.82,.3,.72),job='You are the team captain. Ask the cook what is up, every time food comes out.'),
 dict(n='Lola Bunny',st='lola',f=(.43,.4,.56),job='You are the best shooter in the room. Land a balled-up napkin in an empty cup.'),
 dict(n='The Monstars',st='monstars',f=(.5,.45,.95),job='You are a team of aliens who borrow other people\'s talent. Steal one chip from every plate, then give it back.'),
 dict(n='Bill Murray',st='bill',f=(.25,.55,.6),job='You turned up uninvited and nobody minds. Help yourself to seconds first.'),
 dict(n='Swackhammer',st='swack',f=(.43,.45,.56),job='You own a theme park on another planet. Try to sign the best cook to your side.')]
stock=lambda k:(WHITE,(236,242,252),WHITE,(236,242,252),WHITE,(236,242,252))[k]
NAME=dict(x=600,y=320,w=520,s=120)
GSTOCK=[WHITE,(238,242,252)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1210,w=760,s=110,f='felt',rot=-1,col=[24,24,40],a='m'),host=dict(x=380,y=1390,w=560,s=74),day=dict(x=380,y=1510,w=320,s=74),time=dict(x=800,y=1510,w=180,s=74))
def ball(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.ellipse((x-18*s,y-18*s,x+18*s,y+18*s),outline=255,width=3),d.line((x-18*s,y,x+18*s,y),fill=255,width=2),d.line((x,y-18*s,x,y+18*s),fill=255,width=2)),col,1.)
def stripes(p,y,h):
    if p.low:p.lines([(0,y,2480,y),(0,y+h,2480,y+h)],TONER,6);return
    p.block(0,y,2480,y+h,BLUE,0);p.block(0,y+h*.3,2480,y+h*.45,RED,0);p.block(0,y+h*.55,2480,y+h*.7,WHITE,0)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (220,224,232),7301,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    p.block(200,140,2280,3380,(250,250,250) if low else (70,110,170),24);p.box(200,140,2280,3380,INK,8,24)
    for y in(260,600):p.lines([(320,y+i*44,2160,y+i*44) for i in range(5)],INK if low else (40,70,120),6)
    p.block(520,880,1960,1300,WHITE,12);p.box(520,880,1960,1300,INK,6,12)
    p.text(1240,1060,'TUNE SQUAD','Bungee',190,p.on(RED,TONER),'ms',1380);p.text(1240,1220,'HOME TEAM LOCKER ROOM','Oswald',80,INK,'ms',1380,wt=600)
    p.photo(S('court'),(0,0,1,1),1500,844,1240,1940,-1.2,1.05,border=22,tapes=((-.9,-1,-22),(.9,-1,22)))
    p.block(520,2520,1960,2880,(252,236,120) if not low else WHITE,10);p.box(520,2520,1960,2880,INK,5,10)
    p.text(1240,2670,'VISITORS FROM SPACE','Oswald',96,INK,'ms',1380,wt=600);p.text(1240,2810,'please use the other door','Oswald',70,INK,'ms',1380)
    p.text(1240,3200,'Space Jam tonight, with dinner','Bungee',90,p.on(WHITE,TONER),'ms',1900)
    if not low:p.draw(lambda d:d.ellipse((2010,1880,2130,2000),fill=255),(200,190,90),1.)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (40,24,70),7303,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    lab=(250,250,250) if low else (246,218,96)
    p.block(180,180,2300,3330,lab,80);p.box(180,180,2300,3330,INK,10,80)
    p.text(1240,560,"MICHAEL'S",'LuckiestGuy',220,p.on(RED,TONER),'ms',1900)
    p.text(1240,860,'SECRET STUFF','LuckiestGuy',260,p.on(BLUE,TONER),'ms',1960,rot=-3)
    p.text(1240,1030,'FOR THE SECOND HALF. AND THE FIRST HALF. AND DINNER','Oswald',64,INK,'ms',1900,wt=600)
    p.photo(S('stuff'),(0,0,1,1),1000,562,720,1500,-3,1.05,border=16,tapes=((0,-1,-5),))
    p.photo(S('mon'),(0,0,1,1),1000,562,1760,1560,2.5,1.05,border=16,tapes=((0,-1,6),))
    p.text(1240,2010,'INGREDIENTS','Oswald',90,INK,'ms',1900,wt=700);p.lines([(300,2050,2180,2050)],INK,5)
    L=['Carrot sticks, crunchy','Cheese balls, the size of a basketball, almost','Pigs in blankets from up the mountain','Courtside meatball subs','Halftime tenders and wedges','Chocolate pudding, very large','Orange cooler, shaken, not explained']
    for i,t in enumerate(L):p.text(1240,2170+i*110,t,'BarlowCondensed-Medium',82,INK,'ms',1860)
    p.text(1240,3040,'Shake well. Take a big gulp. Believe it is working.','Oswald',64,p.on(RED,TONER),'ms',1900,wt=600)
    p.text(1240,3200,'Contains no actual secret. Do not tell the other team.','BarlowCondensed-Medium',56,INK,'ms',1900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    cx,cy=280,F//2
    if not p.low:p.draw(lambda d:d.ellipse((cx-200,cy-200,cx+200,cy+200),fill=255),ORANGE,1.)
    p.cut(S(c['st']),face(c['f']),360,360,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.draw(lambda d:(d.ellipse((cx-200,cy-200,cx+200,cy+200),outline=255,width=10),d.arc((cx-300,cy-200,cx-100,cy+200),-60,60,fill=255,width=8),d.arc((cx+100,cy-200,cx+300,cy+200),120,240,fill=255,width=8)),INK,1.)
    p.text(1140,150,str((23,1,11,4,30,0)[k]),'Bungee',130,p.on(RED,TONER),'rs',300)
    p.text(580,130,'TUNE SQUAD ROSTER','Oswald',44,p.on(BLUE,TONER),'ls',460,wt=600)
    p.text(580,430,c['n'],'Bungee',44,INK,'ls',540)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,130,BLUE,0)
    p.text(60,92,"Coach's play",'Bungee',54,p.on(WHITE,TONER),'ls',700);p.text(CW-60,92,c['n'],'Oswald',40,p.on(WHITE,TONER),'rs',420,wt=600)
    job(p,c,60,220,1060,52,'BarlowCondensed-Medium');p.text(60,505,'Keep it in the huddle.','BarlowCondensed-Medium',38,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,240,'Cartoon physics','Bungee',120,c1,'ls',1480)
    p.text(90,360,'ACT OUT THE GAG. THE TABLE GUESSES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a cartoon gag from the list in secret and act it out with no words, the bigger the better. The first person to guess it scores, and so do you. Nobody gets it in a minute and nobody scores.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['Run off a cliff and only fall when you look down','Get flattened by a piano','Stretch your arm across the room','Spin so fast you turn into a whirlwind','Step on a rake','Get your nose tied in a knot']
    for i,t in enumerate(L):p.text(110,840+i*80,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BASKETBALLS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,150,170),2)
        for q in range(5):ball(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points sweeps the court. And the kitchen.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,PURPLE,7340+k,amt=.2);p.CREDIT=SHORT
    p.text(540,170,'COURTSIDE','Bungee',120,(246,218,96),'ms',960);p.text(540,270,'TUNE SQUAD v VISITORS','Oswald',56,WHITE,'ms',960,wt=600)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f']),480,480,540,600,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.draw(lambda d:d.ellipse((300,360,780,840),outline=255,width=12),ORANGE,1.)
    def tk(q):
        q.text(450,90,'ADMIT ONE','Oswald',56,RED,'ms',840,wt=700)
        q.text(70,180,'SEAT FOR','Oswald',40,INK,'ls',300,wt=600);q.lines([(70,300,830,300)],INK,3)
        q.text(450,380,'Dinner first, then the big game','BarlowCondensed-Medium',48,INK,'ms',840)
        for y,s in((480,'HOST'),(600,'TIP OFF')):q.text(70,y,s,'Oswald',40,INK,'ls',240,wt=600);q.lines([(240,y+14,830,y+14)],INK,3)
    p.slip(540,1280,900,720,0,WHITE,tk,7350+k)
    p.text(540,1800,'With '+CAST[k]['n']+'. Space Jam, after dinner.','BarlowCondensed-Medium',50,WHITE,'ms',940)
    return p
TABLE=(40,24,70);ORDER="carrot sticks|cheese balls|pigs in blankets|meatball subs|tenders and wedges|chocolate pudding|orange cooler"
META={'host':'the coach of a cartoon basketball team','door':('Door sign: Tune Squad locker room','A locker room door for the home team, with a still of the big game and a note for the visitors from space.'),'show':('The secret stuff label','The label off the bottle of secret stuff, with the night\'s food as the ingredients and two stills'),'place':('Jersey roster place cards','Six Tune Squad roster cards with a photo in a basketball, and the coach\'s play on the back'),'game':('Cartoon physics','Act out a cartoon gag with no words until someone guesses, then basketballs for the food'),'whole':'The Space Jam kit laid out flat: a locker room door sign, the secret stuff label, jersey roster place cards, a cartoon physics game card and a courtside ticket','inside':['A Tune Squad locker room sign for the door','The secret stuff label','A roster card and a play for each guest','A cartoon physics card for the table',"A courtside ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
