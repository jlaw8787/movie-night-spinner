"""Rocky (1976). A long shot from Philadelphia goes the distance, and the robe is too big.
Showpiece: the fight night bill for the Spectrum. Door: Adrian. Place: round cards. Game: score the fight like a judge. Invite: a gym membership card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Rocky (1976)';KEY='rocky-1976';PRE='rocky'
STILLS={
 'rocky':(13,),
 'rink':(9,),
 'corner':(28,),
 'apollo':(41,),
 'turtles':(42,),
 'steps':(0,),
 'ring':(7,),
 'street':(53,),
 'beret':(26,),
 'stool':(52,),
 'pray':(25,),
 'look':(37,),
 'bridge':(10,)
}
CREDIT='Rocky (1976), United Artists. Still via TMDB.';SHORT='Rocky (1976). Still via TMDB.'
INK=(28,24,22);RD=(180,30,34);BL=(30,50,110);CREAM=(244,236,214);GOLD=(200,160,60)
S=lambda i:f'rocky-{i}'
CAST=[dict(n='Rocky Balboa',st='rocky',crop=(0.4,0.0,0.92,1),g=1.0,job='Nobody gives you a chance tonight. Go the distance: be the last one still eating. Say yo at least once.'),
 dict(n='Adrian',st='rink',crop=(0.06,0.0,0.52,1),g=1.25,job='You are shy until you are not. Say almost nothing until dessert, then win an argument.'),
 dict(n='Paulie',st='corner',crop=(0.0,0.0,0.34,1),g=1.15,job='You work in a meat locker and you want a job in the fight game. Ask Rocky for work, twice.'),
 dict(n='Mickey',st='corner',crop=(0.66,0.0,1.0,1),g=1.15,job='You run the gym and you have seen it all. Give everyone a tough pep talk before the main course.'),
 dict(n='Apollo Creed',st='apollo',crop=(0.15,0.0,0.65,1),g=1.3,job='You are the champ and a showman. Make a big entrance. Give the food a nickname.'),
 dict(n='Cuff and Link',st='turtles',crop=(0.2,0.2,0.7,1),g=1.3,job='You are two turtles in a bowl. Move very slowly. Whatever happens, you are not fussed.')]
stock=lambda k:CREAM
NAME=dict(x=380,y=430,w=500,s=118)
GSTOCK=[CREAM,(240,236,226)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1170,w=820,s=118,f='felt',rot=-1,col=[30,50,110],a='m'),host=dict(x=330,y=1580,w=670,s=92),day=dict(x=330,y=1700,w=400,s=92),time=dict(x=790,y=1700,w=220,s=92))
def door(low):
    p=Page(2480,3508,CREAM,251,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    p.bleed(S('steps'),(.0,.0,1,1),0,0,2480,1500,1.1)
    p.text(1240,1840,'"ADRIAN!"','AlfaSlabOne',300,RD,'ms',2300)
    p.text(1240,2000,'SHE CAN HEAR YOU. COME ON IN.','Oswald',96,INK,'ms',2240,500,6)
    for i,t in enumerate(('Ring the bell. Then go to your corner.','No raw eggs at the table. We tried.','Go the distance. Stay for every course.')):p.text(1240,2220+i*130,t,'CourierPrime-Bold',72,INK,'ms',2240)
    p.lines([(300,2640,2180,2640)],RD,6)
    p.text(1240,2800,'ROCKY TONIGHT, WITH DINNER','AlfaSlabOne',120,BL,'ms',2240)
    p.hand(1240,3120,'yo. the food is ready.',size=150,col=p.on(RD,BIRO),rot=-2,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(240,232,210),253,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    if not p.low:p.block(120,120,2360,560,RD,0)
    p.text(1240,300,'THE SPECTRUM','AlfaSlabOne',200,p.on((250,244,230),TONER),'ms',2100);p.text(1240,470,'PHILADELPHIA. NEW YEAR\'S DAY, 1976','Oswald',90,p.on((250,244,230),TONER),'ms',2100,500,6)
    p.text(1240,700,'WORLD HEAVYWEIGHT CHAMPIONSHIP. 15 ROUNDS.','Oswald',84,INK,'ms',2200,500,4)
    p.photo(S('apollo'),(.12,.0,.7,1),760,560,720,1140,-2,1.3,border=22)
    p.photo(S('rocky'),(.38,.0,.95,1),760,560,1760,1140,2,1.0,border=22)
    p.text(720,1540,'APOLLO CREED','AlfaSlabOne',110,BL,'ms',1000);p.text(720,1620,'THE CHAMPION','Oswald',56,INK,'ms',1000,500,6)
    p.text(1240,1220,'VS','AlfaSlabOne',150,RD,'ms')
    p.text(1760,1540,'ROCKY BALBOA','AlfaSlabOne',110,RD,'ms',1000);p.text(1760,1620,'THE ITALIAN STALLION','Oswald',56,INK,'ms',1000,500,6)
    p.lines([(200,1720,2280,1720)],INK,5)
    p.text(1240,1840,'ON THE UNDERCARD','Oswald',64,INK,'ms',2000,500,8)
    for i,t in enumerate(('Paulie vs a side of beef, in the meat locker','Mickey vs the stairs to his gym','Two turtles vs an empty bowl, a draw','Rocky\'s dog vs a postman, untitled')):p.text(1240,1960+i*100,t,'CourierPrime-Bold',58,INK,'ms',2100)
    p.lines([(200,2400,2280,2400)],INK,5)
    p.text(1240,2520,'A BICENTENNIAL EVENT. TICKETS AT THE DOOR.','Oswald',64,BL,'ms',2100,500,4)
    p.hand(300,2730,'the trunks on the poster are the wrong colour',size=96,col=BIRO,rot=-2,seed=8,w=1900)
    p.hand(300,2880,'it does not matter, says the promoter',size=96,col=BIRO,rot=1,seed=9,w=1900)
    p.hand(300,3030,'also, the robe is too big',size=96,col=BIRO,rot=-1,seed=10,w=1900)
    p.stamp('SOLD OUT',1960,3080,-8,130,RD);return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,330,F,(RD,BL)[k%2])
    p.text(165,150,'ROUND','Oswald',50,p.on((250,244,230),TONER),'ms',300,500,6);p.text(165,370,str(k+1),'AlfaSlabOne',230,p.on((250,244,230),TONER),'ms')
    p.photo(S(c['st']),c['crop'],250,280,1020,262,(2,-2,1.5,-1.5,2.5,-2)[k],c['g'],border=14)
    p.text(380,130,'IN THIS CORNER','AlfaSlabOne',46,(RD,BL)[k%2],'ls',500);p.text(380,180,c['n'].upper(),'Oswald',34,INK,'ls',500,500,3)
    p.lines([(380,440,880,440)],INK,3);p.text(380,500,'GOES THE DISTANCE TONIGHT','Oswald',28,INK,'ls',500,500,3)
def back(p,k,c):
    p.text(56,110,"Tonight you're",'Oswald',46,INK,'ls',wt=500);p.text(CW-56,118,c['n'],'AlfaSlabOne',58,RD,'rs',680);p.lines([(56,150,CW-56,150)],INK,4)
    job(p,c,56,206,1070,50,'CourierPrime-Regular');p.text(56,505,'Ain\'t gonna be no rematch on dessert.','CourierPrime-Bold',34,BL,'ls')
def card(p,n):
    c1=(RD,BL)[n]
    p.text(90,190,'Judges\' Scorecard','AlfaSlabOne',112,c1,'ls',1480);p.text(90,260,'FOR TWO. PLAY IT DURING THE BIG FIGHT AT THE END','Oswald',38,INK,'ls',1480,500,3)
    p.para(90,320,'Score each round like a ringside judge. The round winner gets 10, the loser 9, or 8 if they hit the floor. Don\'t look at each other\'s card. At the final bell, add it up and call the winner. Closest to the real result picks the next film.','CourierPrime-Regular',38,1480,INK)
    p.text(320,700,'ROUND','Oswald',36,INK,'ms',wt=500);p.text(700,700,'CREED','AlfaSlabOne',40,BL,'ms');p.text(1100,700,'BALBOA','AlfaSlabOne',40,RD,'ms')
    for r in range(15):
        y=740+r*72;p.lines([(200,y,1300,y)],(160,150,140),2);p.text(320,y+52,str(r+1),'AlfaSlabOne',38,INK,'ms')
        p.box(620,y+10,780,y+62,INK,3);p.box(1020,y+10,1180,y+62,INK,3)
    y=740+15*72;p.lines([(200,y,1300,y)],INK,4);p.text(320,y+60,'TOTAL','Oswald',40,INK,'ms',wt=500);p.box(620,y+14,780,y+74,c1,5);p.box(1020,y+14,1180,y+74,c1,5)
    p.text(90,1960,'My winner:','CourierPrime-Bold',40,INK,'ls');p.lines([(380,1966,1100,1966)],INK,3)
    p.lines([(90,2010,1570,2010)],INK,5)
    for i in(0,1):
        for q in range(5):
            x=830+q*120;y=DISH['y'][i]-16
            p.draw(lambda d,x=x,y=y:[d.ellipse((x-28,y-34,x+28,y+18),fill=255),d.rectangle((x-20,y+12,x+20,y+38),fill=255)],RD if not p.low else TONER)
            p.draw(lambda d,x=x,y=y:d.line((x-20,y+14,x+20,y+14),fill=255,width=4),(250,244,230) if not p.low else (255,255,255))
    p.text(90,2320,'HOW MANY GLOVES IS THE FOOD WORTH?','AlfaSlabOne',44,INK,'ls',1480)
IST=['steps','beret','ring','street','bridge','stool'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.15,.0,.85,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.05,1.1,1.05,1.15,1.05]
INT=['wear a grey tracksuit','bring a hat for the cold','no fighting over dessert','bring a raw egg, joking','meet you at the steps','bring a towel and a stool']
def invite(k):
    p=Page(IW,IH,(36,34,40),310+k);p.CREDIT=SHORT
    p.block(70,90,IW-70,IH-90,CREAM,24)
    if True:p.block(70,90,IW-70,330,RD,24);p.block(70,300,IW-70,330,RD,0)
    p.text(540,210,'MEMBERSHIP CARD','AlfaSlabOne',70,(250,244,230),'ms',880);p.text(540,280,'MIGHTY MICK\'S BOXING. PHILADELPHIA','Oswald',36,(250,244,230),'ms',880,500,4)
    p.photo(S(IST[k]),ICR[k],780,440,540,590,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=18)
    p.text(540,900,'Free entry for one. Dinner, then the fight.','CourierPrime-Bold',38,INK,'ms',880)
    p.text(540,1010,'MEMBER','Oswald',36,INK,'ms',860,500,4)
    p.lines([(150,1200,930,1200)],BL,4)
    p.text(540,1300,'TRAINING AS','Oswald',34,INK,'ms',860,500,4);p.text(540,1410,CAST[k]['n'].upper(),'AlfaSlabOne',72,RD,'ms',860)
    for y,s in((1580,'FROM'),(1700,'WHEN')):p.text(150,y,s,'Oswald',44,INK,'ls',wt=500);p.lines([(320,y+20,930,y+20)],BL,4)
    p.hand(540,1790,INT[k],'WaitingfortheSunrise',54,PENCIL,.5,k,820,'m');return p
TABLE=(50,30,30);ORDER='meatball|steak|cheesesteak|egg|spaghetti|hoagie'
META={'host':'the promoter','door':('Door sign: Adrian','Adrian! She can hear you, come on in. Go the distance, stay for every course. Rocky tonight.'),'show':('The fight night bill','A fight bill for the Spectrum, New Year\'s Day 1976: Apollo Creed against Rocky Balboa, with a silly undercard'),'place':('Round card place cards with a secret job','Six round cards, round one to six, with a photo on the front and a secret job on the back'),'game':('Judges\' scorecard','Score all 15 rounds of the big fight like a judge, then gloves for the food'),'whole':'The Rocky kit laid out flat: the Adrian door sign, the fight night bill, round card place cards, a judges\' scorecard and a gym membership card invite','inside':['An Adrian sign for the door','The fight night bill for the Spectrum','A round card and a secret job for each guest','A judges\' scorecard for every two guests','A gym membership card for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
