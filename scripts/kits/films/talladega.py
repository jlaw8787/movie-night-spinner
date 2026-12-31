"""Talladega Nights: The Ballad of Ricky Bobby (2006). A NASCAR driver who only knows how to win loses his nerve after a crash and has to find his way back to the track.
Showpiece: the race day programme. Door: the pit lane gate. Place: hot pit passes. Game: race caller. Invite: a driver hero card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Talladega Nights: The Ballad of Ricky Bobby (2006)";KEY='talladega-nights-the-ballad-of-ricky-bobby-2006';PRE='tdn'
STILLS={'ricky':(3,),'cal':(8,),'jean':(7,),'cougar':(15,),'crowd':(13,),'trophy':(10,),'crash':(16,),'track':(12,)
}
CREDIT="Talladega Nights (2006), Columbia Pictures. Still via TMDB.";SHORT='Talladega Nights (2006). Still via TMDB.'
INK=(22,24,30);RED=(206,30,40);BLUE=(24,64,150);YEL=(250,200,30);WHITE=(250,250,248)
S=lambda i:f'tdn-{i}'
CAST=[dict(n='Ricky Bobby',st='ricky',f=(.3,.34,.6),job='You only know one speed. Be first to finish each course, then wait very patiently.'),
 dict(n='Cal Naughton Jr.',st='cal',f=(.61,.22,.3),job='You are the loyal teammate. Cheer for whoever finishes first.'),
 dict(n='Jean Girard',st='jean',f=(.68,.42,.52),job='You are very sophisticated. Describe every dish like a fancy food critic.'),
 dict(n='The Cougar',st='cougar',f=(.27,.32,.52),job='You are a wild cat in the passenger seat. Growl softly when someone takes the last bite.'),
 dict(n='The Grandstand',st='crowd',f=(.5,.5,1.),job='You are forty thousand fans. Do a wave down the table when the food arrives.'),
 dict(n='Victory Lane',st='trophy',f=(.49,.22,.46),job='You are the winner\'s circle. Hand out a pretend trophy to the cook.')]
stock=lambda k:WHITE
NAME=dict(x=590,y=330,w=520,s=118)
GSTOCK=[WHITE,(246,244,236)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1200,w=820,s=120,f='felt',rot=-4,col=[22,24,30],a='m'),host=dict(x=380,y=1520,w=560,s=74),day=dict(x=380,y=1640,w=320,s=74),time=dict(x=800,y=1640,w=180,s=74))
def flag(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.line((x-16*s,y-20*s,x-16*s,y+22*s),fill=255,width=3),d.rectangle((x-16*s,y-20*s,x+18*s,y+2*s),outline=255,width=3),d.rectangle((x-16*s,y-20*s,x+1*s,y-9*s),fill=255),d.rectangle((x+1*s,y-9*s,x+18*s,y+2*s),fill=255)),col,1.)
def checks(p,y,h,n=20):
    w=2480/n
    for i in range(n):
        for j in range(2):
            if (i+j)%2==0:p.block(i*w,y+j*h/2,(i+1)*w,y+(j+1)*h/2,INK,0)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,230,226),7801,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    checks(p,0,240);checks(p,3268,240)
    p.block(240,420,2240,1320,(250,250,250) if low else RED,16);p.box(240,420,2240,1320,INK,8,16)
    p.text(1240,700,'PIT LANE','Bungee',260,p.on(WHITE,TONER),'ms',1900)
    p.text(1240,920,'CREW, DRIVERS AND HUNGRY FANS ONLY','Oswald',90,p.on(WHITE,TONER),'ms',1900,wt=600)
    p.text(1240,1160,'SPEED LIMIT: WALKING PACE, PLEASE','Oswald',80,p.on(YEL,TONER),'ms',1900,wt=600)
    p.photo(S('track'),(0,0,1,1),1600,900,1240,2020,-1,1.05,border=22,tapes=((-.9,-1,-20),(.9,-1,20)))
    p.text(1240,2820,'Talladega Nights tonight, with dinner','Bungee',100,INK,'ms',2100)
    p.text(1240,3020,'Engines off at the table','Oswald',90,p.on(RED,TONER),'ms',2100,wt=600)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,244,236),7803,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,980,BLUE,0)
    p.text(1240,200,'OFFICIAL RACE DAY PROGRAMME','Oswald',80,p.on(YEL,TONER),'ms',2200,wt=700)
    p.text(1240,500,'THE DINNER','Bungee',260,p.on(WHITE,TONER),'ms',2200)
    p.text(1240,760,'500','Bungee',230,p.on(RED,TONER),'ms',2200)
    p.text(1240,900,'LAPS OF THE TABLE. SOUVENIR EDITION','Oswald',64,p.on(WHITE,TONER),'ms',2200,wt=600)
    p.photo(S('crash'),(0,0,1,1),1000,562,720,1420,-2.5,1.05,border=16,tapes=((0,-1,-5),))
    p.photo(S('trophy'),(0,0,1,1),1000,562,1760,1460,2,1.05,border=16,tapes=((0,-1,6),))
    p.text(1240,1900,'TODAY\'S RUNNING ORDER','Oswald',90,INK,'ms',2100,wt=700);p.lines([(240,1940,2240,1940)],INK,5)
    L=[('PRACTICE','Corn dogs'),('QUALIFYING','Ham and cheese crepes'),('QUALIFYING','Cajun boiled peanuts'),('THE MAIN EVENT','Fried chicken, pizza and tacos'),('PIT STOP','Pulled pork rolls'),('CHEQUERED FLAG','Brownies'),('VICTORY LANE','Iced caramel coffee')]
    for i,(a,b) in enumerate(L):
        y=2080+i*150;p.text(260,y,str(i+1),'Bungee',90,p.on(RED,TONER),'ls',120);p.text(400,y,a,'Oswald',56,p.on(BLUE,TONER),'ls',600,wt=700);p.text(1040,y,b,'BarlowCondensed-Medium',86,INK,'ls',1200)
        p.lines([(260,y+36,2220,y+36)],(200,200,200),2)
    p.text(1240,3330,'Programme price: one clean plate','Oswald',70,INK,'ms',2100,wt=600)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(YEL,(120,200,120),(250,150,60),YEL,(120,200,120),(250,150,60))[k],0)
    p.draw(lambda d:d.ellipse((CW//2-40,24,CW//2+40,64),outline=255,width=6),INK,1.)
    p.photo(S(c['st']),face(c['f'],.8),260,325,250,F//2+20,0,1.05,border=10,credit=False)
    p.block(560,190,1120,360,WHITE,6)
    p.text(560,140,'HOT PASS','Bungee',70,INK,'ls',400);p.text(1120,140,'PIT '+str(k+1),'Oswald',44,p.on(RED,TONER),'rs',200,wt=700)
    p.text(560,440,c['n'],'Oswald',42,INK,'ls',560,wt=700);p.text(560,500,'ALL AREAS. INCLUDING THE KITCHEN','Oswald',28,INK,'ls',560,wt=600)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,4,10);p.text(CW/2,120,'Crew chief notes: '+c['n'],'Oswald',52,p.on(RED,TONER),'ms',1040,wt=700);job(p,c,80,170,1020,58,'BarlowCondensed-Medium');p.text(CW/2,496,'Team orders. Tell nobody.','Oswald',42,INK,'ms',1000,wt=600)
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,240,'Race caller','Bungee',130,c1,'ls',1480)
    p.text(90,360,'CALL IT LIKE THE LAST LAP','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the race caller. The person on your left does an ordinary thing from the list, very slowly. You commentate for thirty seconds like it is the last lap of the biggest race of the year. The table votes thumbs up or down. Most of the table says up and you score.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['Pours a glass of water','Butters a bread roll','Folds a napkin','Picks the last chip','Finds the remote','Stacks two plates']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'FLAGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,150,150),2)
        for q in range(5):flag(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points works the pit stop at the sink.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,WHITE,7840+k,amt=.2);p.CREDIT=SHORT
    p.block(0,0,IW,IH,(BLUE,RED,BLUE,RED,BLUE,RED)[k],0)
    p.block(60,60,IW-60,IH-60,WHITE,30)
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'],1.15),90,90,900,780,1.05)
    p.text(540,980,'DRIVER CARD','Bungee',90,(RED,BLUE,RED,BLUE,RED,BLUE)[k],'ms',900)
    p.text(540,1060,'SIGNED FOR','Oswald',44,INK,'ms',900,wt=600);p.lines([(160,1230,920,1230)],INK,3)
    for y,s in((1520,'HOST'),(1640,'RACE DAY')):p.text(110,y,s,'Oswald',40,INK,'ls',240,wt=700);p.lines([(330,y+14,980,y+14)],INK,3)
    p.text(540,1780,'With '+CAST[k]['n']+'. Talladega Nights, after dinner.','BarlowCondensed-Medium',46,INK,'ms',900)
    return p
TABLE=(24,30,48);ORDER="corn dogs|crepes|boiled peanuts|chicken pizza tacos|pulled pork|brownies|caramel coffee"
META={'host':'a racing driver from North Carolina','door':('Door sign: pit lane','A pit lane gate between chequered flags, with a still of the track. Crew, drivers and hungry fans only.'),'show':('The race day programme','A souvenir programme for the dinner, with the running order of the food and two stills'),'place':('Hot pit pass place cards','Six all areas pit passes with a photo, and crew chief notes on the back'),'game':('Race caller','Commentate on someone doing something ordinary like it is the last lap, the table votes, then flags for the food'),'whole':'The Talladega Nights kit laid out flat: a pit lane door sign, the race day programme, hot pit pass place cards, a race caller game card and a driver card invite','inside':['A pit lane sign for the door','The race day programme','A hot pit pass and crew notes for each guest','A race caller card for the table',"A driver card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
