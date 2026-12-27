"""Psycho (1960). Twelve cabins, twelve vacancies, and a very attentive host.
Showpiece: the motel register. Door: vacancy. Place: a mounted specimen with a brass plate. Game: Mother says, twelve vacancies to lose. Invite: a do not disturb door hanger."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Psycho (1960)";KEY='psycho-1960';PRE='psycho'
STILLS={
 'marion':(33,),
 'norman':(75,),
 'lila':(93,),
 'carride':(88,),
 'arbogast':(83,),
 'house':(34,),
 'sign':(35,),
 'supper':(47,),
 'office':(62,),
 'carlot':(113,),
 'paper':(79,)
}
CREDIT="Psycho (1960), Paramount Pictures. Still via TMDB.";SHORT='Psycho (1960). Still via TMDB.'
INK=(28,28,30);TEAL=(96,140,136);RED=(160,34,30);WOOD=(110,72,40);BRASS=(184,150,80);OFF=(240,238,230)
S=lambda i:f'psycho-{i}'
CAST=[dict(n='Marion Crane',st='marion',crop=(0.3,0.0,0.72,0.9),g=1.05,job='You have somewhere else to be. Keep your handbag close all night. Sign in under a slightly different name.'),
 dict(n='Norman Bates',st='norman',crop=(0.58,0.0,0.98,1),g=1.05,job='You are a very good host. Bring someone a sandwich they did not ask for. Mention your mother more than once.'),
 dict(n='Lila Crane',st='lila',crop=(0.24,0.0,0.76,1),g=1.0,job='You want answers. Ask the host three questions about the house. Go and look in one room nobody mentioned.'),
 dict(n='Sam Loomis',st='carride',crop=(0.66,0.0,1.0,1),g=1.0,job='Keep the host talking at the front desk while someone else looks around. Mention your hardware shop. Repeat.'),
 dict(n='Detective Arbogast',st='arbogast',crop=(0.02,0.0,0.4,1),g=1.0,job='Ask to see the register. Check every signature. Say you will just make one quick phone call.'),
 dict(n='Mother',st='house',crop=(0.22,0.0,0.7,1),g=1.0,job='You stay upstairs. Do not come down until the main is served. Disapprove of one guest loudly from another room.')]
stock=lambda k:(226,214,190)
NAME=dict(x=560,y=330,w=560,s=106)
GSTOCK=[OFF,(232,234,228)]
DISH=dict(x=90,y=(2180,2280),w=560,s=44)
FIELDS=dict(guest=dict(x=540,y=1300,w=700,s=104,f='felt',rot=-1,col=[28,28,30],a='m'),host=dict(x=330,y=1520,w=600,s=84),day=dict(x=330,y=1640,w=360,s=84),time=dict(x=790,y=1640,w=220,s=84))
def door(low):
    p=Page(2480,3508,(30,30,32) if not low else (250,250,250),301,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.photo(S('sign'),(.0,.0,1,1),1900,1068,1240,820,-1,1.0,border=30,tapes=((-.9,-1,-30),(.9,-1,30)))
    W=p.on(OFF,TONER)
    p.text(1240,1800,'VACANCY','Oswald',360,p.on(RED,TONER),'ms',2200,700,sp=30)
    p.text(1240,2010,'CHECK IN AT THE OFFICE. THE HOUSE IS PRIVATE.','Oswald',76,W,'ms',2200,400)
    for i,t in enumerate(('Twelve cabins. Twelve vacancies. One of them is yours.','They moved the highway, so you have come a long way.','Supper is in the parlour. Mind the birds.')):p.text(1240,2240+i*120,t,'SpecialElite',66,W,'ms',2200)
    p.lines([(380,2650,2100,2650)],p.on((120,120,120),TONER),4)
    p.text(1240,2820,'PSYCHO TONIGHT, WITH DINNER','Oswald',110,W,'ms',2200,600)
    p.hand(1240,3120,'mother says dinner is at seven',size=110,col=p.on((200,200,210),PENCIL),rot=-1.5,seed=4,a='m',w=1800);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(234,230,214),303,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    p.text(1240,260,'BATES MOTEL','Oswald',170,INK,'ms',2100,700,sp=16)
    p.text(1240,360,'GUEST REGISTER. TWELVE CABINS. PLEASE SIGN IN FULL.','SpecialElite',54,INK,'ms',2100)
    X=[200,520,1240,1920,2280];p.lines([(200,440,2280,440),(200,520,2280,520)],INK,4)
    for x,t in zip(X[:-1],('DATE','NAME','ADDRESS','CABIN')):p.text(x+20,500,t,'Oswald',44,TEAL,'ls',300,500)
    R=[('','','',''),('','','',''),('','','',''),('','Marie Samuels','Los Angeles, Calif.','1'),('','','',''),('','','',''),('','','',''),('','','','')]
    y=520
    for i,(d,n,a,c) in enumerate(R):
        y+=150;p.lines([(200,y,2280,y)],(150,150,150),2)
        if n:p.hand(X[1]+20,y-36,n,size=84,col=BIRO,rot=-1,seed=i,w=680);p.hand(X[2]+20,y-36,a,size=76,col=BIRO,rot=-1,seed=i+9,w=640);p.hand(X[3]+80,y-36,c,size=84,col=BIRO,seed=i+4)
        else:p.strike([(X[1]+60,y-70),(X[3]-60,y-80)],PENCIL,5)
    p.lines([(x,440,x,y) for x in X],INK,3)
    p.hand(560,y+110,'no guests all week. they moved the highway.',size=74,col=PENCIL,rot=-.8,seed=31,w=1600)
    p.photo(S('office'),(.0,.0,1,1),860,520,760,2420,-3,1.05,border=22,tapes=((0,-1,90),))
    p.photo(S('supper'),(.0,.0,1,1),860,520,1720,2440,3,1.05,border=22,tapes=((0,-1,80),))
    p.text(200,2930,'Supper served in the parlour on request. Sandwiches and milk.','SpecialElite',54,INK,'ls',2080)
    p.text(200,3020,'Cabin one has a good view of the office. The office has a good view of cabin one.','SpecialElite',50,INK,'ls',2080)
    p.text(200,3180,'Proprietor','SpecialElite',50,INK,'ls');p.lines([(480,3190,1300,3190)],INK,3);p.hand(520,3170,'N. Bates',size=100,col=INK,rot=-2,seed=8,w=700)
    p.stamp('NO VACANCY',1900,3160,5,100,RED);return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(40,40,CW-40,F-40,(120,80,46),24);p.draw(lambda d:[d.line((60,y,CW-60,y+12),fill=255,width=3) for y in range(70,F-50,38)],(96,62,34),.5)
    p.box(40,40,CW-40,F-40,p.on((80,50,26),TONER),6,24)
    if not p.low:p.draw(lambda d:d.ellipse((90,70,450,F-70),fill=255),(70,44,22))
    p.cut(S(c['st']),c['crop'],320,370,270,F//2,lambda d,w,h:d.ellipse((0,0,w-1,h-1),fill=255),0,c['g'],credit=False,shadow=.2)
    p.draw(lambda d:d.ellipse((110,F//2-185,430,F//2+185),outline=255,width=8),p.on(BRASS,TONER))
    if not p.low:p.block(500,70,CW-80,F-70,(220,194,128),10)
    p.box(500,70,CW-80,F-70,p.on((150,118,60),TONER),4,10)
    for x,y in((520,92),(CW-100,92),(520,F-92),(CW-100,F-92)):p.draw(lambda d,x=x,y=y:d.ellipse((x-9,y-9,x+9,y+9),fill=255),p.on((120,92,40),TONER))
    p.text(840,150,'FROM THE COLLECTION OF N. BATES','Oswald',30,INK,'ms',560,500)
    p.lines([(540,370,CW-120,370)],INK,3);p.text(840,430,c['n'].upper(),'Oswald',40,INK,'ms',560,600)
    p.text(840,470,'Mounted by hand. Please do not feed.','SpecialElite',24,INK,'ms',560)
def back(p,k,c):
    p.text(60,110,'Cabin '+str(k+1),'Oswald',70,TEAL,'ls',400,600);p.text(CW-60,110,c['n'],'SpecialElite',44,INK,'rs',640)
    p.lines([(60,140,CW-60,140)],INK,4)
    job(p,c,60,210,1060,48,'SpecialElite');p.text(60,505,'We all go a little mad sometimes. Keep it to the table.','SpecialElite',30,RED,'ls',1060)
C=['Touch your nose.','Fold your napkin in half.','Say good evening across the table.','Straighten a picture on the wall.','Raise your glass.','Look out of the window.','Pass the salt to your left.','Fix your hair.','Count the birds in the room.','Stand up and sit down again.','Hum quietly.','Hold your fork like a pen.']
def card(p,n):
    c1=(INK,TEAL)[n]
    p.text(90,200,'MOTHER SAYS','Oswald',150,c1,'ls',1480,700,sp=6);p.text(90,270,'A BOY\'S BEST FRIEND IS HIS MOTHER. LISTEN TO HER.','SpecialElite',36,INK,'ls',1480)
    p.para(90,340,'On your turn, read out one order from this list. Start it with Mother says, or do not. Anyone who obeys an order that did not start with Mother says, or ignores one that did, shades in a cabin. Cross off each order once it is used.','SpecialElite',38,1480,INK,1.36)
    y=690
    for i,t in enumerate(C):
        x=90+(i%2)*740;yy=y+(i//2)*100;p.box(x,yy-40,x+40,yy,INK,3);p.text(x+64,yy,t,'SpecialElite',40,INK,'ls',640)
    p.text(90,1360,'YOUR VACANCIES','Oswald',48,c1,'ls',800,600)
    for i in range(12):
        x=90+(i%6)*245;y=1420+(i//6)*230
        p.box(x,y+60,x+200,y+190,INK,4);p.draw(lambda d,x=x,y=y:d.polygon([(x-14,y+64),(x+100,y),(x+214,y+64)],outline=255,width=4),INK);p.text(x+100,y+150,str(i+1),'Oswald',56,c1,'ms')
    p.text(90,1940,'Twelve cabins shaded and you check out. Last with a vacancy picks the film.','SpecialElite',38,INK,'ls',1480)
    p.lines([(90,2030,1570,2030)],INK,4)
    p.text(90,2100,'STUFFED BIRDS FOR THE FOOD, OUT OF FIVE','Oswald',40,c1,'ls',1000,500)
    for i in(0,1):
        for q in range(5):
            x=900+q*130;y=DISH['y'][i]-18
            P=[(x-40,y+10),(x-10,y-20),(x+8,y-36),(x+30,y-34),(x+44,y-22),(x+30,y-16),(x+22,y+4),(x+40,y+30),(x+6,y+18),(x-20,y+22)]
            if p.low:p.draw(lambda d,P=P:d.polygon(P,outline=255,width=5),TONER)
            else:p.draw(lambda d,P=P:d.polygon(P,fill=255),(70,64,60))
IST=['carlot','supper','office','carride','arbogast','house'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.05,1.05,1.0,1.0,1.0]
INT=['bring your own luggage','sandwiches and milk','cabin one is ready','fairvale is fifteen miles on','bring a hat','use the front door']
def invite(k):
    p=Page(IW,IH,(46,46,48),360+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    def hang(d):
        d.rounded_rectangle((150,90,930,1830),40,fill=255)
    p.draw(hang,TEAL,.98)
    p.draw(lambda d:[d.ellipse((410,170,670,430),fill=255),d.rectangle((524,80,556,300),fill=255)],(46,46,48),1)
    p.block(190,560,890,1790,(238,236,228),20)
    p.text(540,640,'PLEASE','Oswald',60,INK,'ms',640,500,sp=10);p.text(540,740,'DO NOT DISTURB','Oswald',84,RED,'ms',660,700)
    p.photo(S(IST[k]),ICR[k],600,360,540,990,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,1210,'DINNER AND A FILM AT THE BATES MOTEL FOR','SpecialElite',28,INK,'ms',640)
    p.lines([(250,1320,830,1320)],INK,3)
    p.text(540,1400,'IN CABIN '+str(k+1)+', AS '+CAST[k]['n'].upper(),'Oswald',36,TEAL,'ms',640,600)
    for y,s in((1530,'HOST'),(1650,'WHEN')):p.text(230,y,s,'Oswald',28,INK,'ls',200,500);p.lines([(320,y+16,860,y+16)],INK,3)
    p.hand(540,1760,INT[k],'WaitingfortheSunrise',48,PENCIL,.5,k,640,'m');return p
TABLE=(40,40,42);ORDER='sandwich|dumpling|onion|meringue|steak'
META={'host':'the proprietor','door':('Door sign: vacancy','Vacancy at the Bates Motel. Twelve cabins, twelve vacancies. Psycho tonight.'),'show':('The motel register','The Bates Motel register: weeks of no guests, then Marie Samuels of Los Angeles in cabin one'),'place':('Mounted specimen place cards with a secret job','Six mounted specimens with a brass plate on the front and a secret job on the back'),'game':('Mother says','Obey only the orders that start with Mother says, or shade in a cabin, then stuffed birds for the food'),'whole':'The Psycho kit laid out flat: the vacancy door sign, the motel register, mounted specimen place cards, a Mother says card and a do not disturb door hanger invite','inside':['A vacancy sign for the door','The Bates Motel register','A mounted specimen and a secret job for each guest','A Mother says card for every two guests','A do not disturb door hanger invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
