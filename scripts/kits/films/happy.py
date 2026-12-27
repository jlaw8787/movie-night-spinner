"""Happy Gilmore (1996). A hockey player who cannot skate finds he can hit a golf ball four hundred yards, and joins the tour to save his grandma's house.
Showpiece: Happy's scorecard. Door: a marshal's quiet please paddle. Place: a hockey jersey. Game: flick golf round the table. Invite: a tee time card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Happy Gilmore (1996)";KEY='happy-gilmore-1996';PRE='hg'
STILLS={
 'happy':(28,),
 'chubbs':(7,),
 'shooter':(43,),
 'grandma':(18,),
 'virginia':(29,),
 'barker':(4,),
 'tee':(27,),
 'lake':(11,),
 'putt':(2,),
 'otto':(22,),
 'gallery':(41,)
}
CREDIT="Happy Gilmore (1996), Universal Pictures. Still via TMDB.";SHORT='Happy Gilmore (1996). Still via TMDB.'
INK=(24,30,24);GRN=(40,110,60);DGRN=(24,70,40);GOLD=(214,170,40);SKY=(150,196,226);CARD=(250,248,238);RED=(190,40,40)
S=lambda i:f'hg-{i}'
CAST=[dict(n='Happy Gilmore',st='happy',crop=(0.12,0.0,0.62,1),g=1.0,job='You were a hockey player first and it shows. Take a little run-up before you sit down. If dinner gets tense, go to your happy place out loud.'),
 dict(n='Chubbs Peterson',st='chubbs',crop=(0.0,0.0,0.55,1),g=1.0,job='You lost a hand to an alligator and it comes up. Coach someone on how they hold their fork. Tell them it is all in the hips.'),
 dict(n='Shooter McGavin',st='shooter',crop=(0.2,0.0,0.78,1),g=1.0,job='You are the best player on the tour and you want everyone to know. Do a small finger gun when you win anything, even an argument.'),
 dict(n='Grandma',st='grandma',crop=(0.04,0.08,0.48,0.96),g=1.0,job='You worry that everyone is too thin. Make sure every plate gets seconds. You are very proud of your grandson, whatever he did.'),
 dict(n='Virginia Venit',st='virginia',crop=(0.16,0.0,0.62,1),g=1.0,job='You run public relations for the tour. Remind the table to mind its language. Keep a straight face during any argument.'),
 dict(n='Bob Barker',st='barker',crop=(0.38,0.0,0.72,1),g=1.0,job='You host a game show and you are lovely to everyone. Be the most charming person at the table. Until someone is rude to you.')]
stock=lambda k:CARD
NAME=dict(x=520,y=360,w=600,s=110)
GSTOCK=[CARD,(242,246,236)]
DISH=dict(x=860,y=(2190,2290),w=300,s=34)
FIELDS=dict(guest=dict(x=540,y=1260,w=640,s=104,f='felt',rot=-1,col=[24,30,24],a='m'),host=dict(x=330,y=1480,w=560,s=78),day=dict(x=330,y=1590,w=330,s=78),time=dict(x=780,y=1590,w=200,s=78))
def door(low):
    p=Page(2480,3508,(214,232,206),411,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.draw(lambda d:d.rounded_rectangle((1150,1300,1330,2050),30,fill=255),p.on((150,110,70),TONER))
    if not p.low:p.draw(lambda d:d.ellipse((290,140,2190,1440),fill=255),DGRN,1.)
    p.draw(lambda d:d.ellipse((290,140,2190,1440),outline=255,width=16),p.on(WHITE,TONER))
    p.text(1240,700,'QUIET','Graduate',360,p.on(WHITE,TONER),'ms',1600)
    p.text(1240,1020,'PLEASE','Graduate',300,p.on(WHITE,TONER),'ms',1600)
    p.text(1240,1200,'PLAYERS ARE EATING','BarlowCondensed-Bold',90,p.on(GOLD,TONER),'ms',1400)
    p.photo(S('tee'),(.0,.0,1,1),1700,956,1240,2430,-1.5,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('No heckling from the gallery.','Hockey sticks stay at the door.','Shoes on. Jackets optional, unless gold.')):p.text(1240,3060+i*110,t,'BarlowCondensed-Medium',90,INK,'ms',2100)
    p.text(1240,3440,'HAPPY GILMORE TONIGHT, WITH DINNER','Graduate',80,p.on(DGRN,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(120,150,110) if not low else (250,250,250),413,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def sc(q):
        if not q.low:q.block(0,0,2100,260,DGRN,0)
        q.text(1050,150,'TOUR CHAMPIONSHIP','Graduate',110,q.on(WHITE,TONER),'ms',1900);q.text(1050,225,'OFFICIAL SCORECARD. PLAYER: H. GILMORE. CADDY: OTTO','BarlowCondensed-Bold',48,q.on(GOLD,TONER),'ms',1900)
        P=[4,4,3,5,4,4,3,5,4,4,4,3,5,4,4,3,5,4];Y=[410,380,170,540,400,420,190,560,390,410,380,160,530,400,420,180,560,450]
        H=[2,3,6,4,3,7,2,3,5,3,9,2,4,5,6,1,3,2]
        N={1:'drove the green',3:'six putts. had words with the ball',6:'seven. had words with a fan',8:'eagle. the crowd went nuts',11:'nine. do not ask',12:'gallery chanting my name',14:'got hit by a car. kept going',16:'went to my happy place. ace',18:'tv tower fell over. used it'}
        x0=60;cw=[130,150,130,170,1460];hd=['HOLE','YARDS','PAR','SCORE','NOTES']
        X=[x0];[X.append(X[-1]+w) for w in cw]
        y=320
        for i,h in enumerate(hd):q.text(X[i]+14,y+52,h,'BarlowCondensed-Bold',44,DGRN,'ls',cw[i]-20)
        q.lines([(x0,y,X[-1],y),(x0,y+76,X[-1],y+76)],INK,4)
        for r in range(18):
            yy=y+76+(r+1)*100;q.lines([(x0,yy,X[-1],yy)],(170,190,170),3)
            for i,t in enumerate((str(r+1),str(Y[r]),str(P[r]))):q.text(X[i]+cw[i]//2,yy-26,t,'BarlowCondensed-Medium',46,INK,'ms')
            q.hand(X[3]+cw[3]//2,yy-18,str(H[r]),size=70,col=BIRO if H[r]<=P[r] else RED,seed=r,a='m',w=120)
            if r+1 in N:q.hand(X[4]+20,yy-22,N[r+1],size=72,col=BIRO,seed=30+r,w=1400)
        yy=y+76+19*100;q.lines([(x,y,x,y+76+18*100) for x in X],INK,3)
        q.text(X[2]+cw[2]//2,yy,'72','BarlowCondensed-Bold',52,INK,'ms');q.hand(X[3]+cw[3]//2,yy+6,str(sum(H)),size=80,col=RED,seed=90,a='m',w=140)
        q.text(X[1]-10,yy,'TOTAL','BarlowCondensed-Bold',46,INK,'rs')
        q.hand(X[4]+20,yy,'grandma owes $270,000 in back taxes. 90 days. keep going.',size=60,col=RED,seed=91,w=1400)
        q.text(X[4]+20,yy+130,'Attested:','BarlowCondensed-Medium',44,INK,'ls');q.hand(X[4]+240,yy+130,'otto',size=80,col=BIRO,seed=92,w=500)
    p.slip(1240,1440,2100,2560,-1.5,CARD,sc,17)
    p.photo(S('lake'),(.0,.0,1,1),800,450,700,3100,-3,1.0,border=14,tapes=((0,-1,90),))
    p.photo(S('putt'),(.0,.0,1,1),800,450,1760,3130,3,1.0,border=14,tapes=((0,-1,80),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(40,40,CW-40,F-40,DGRN,4,8)
    J=[(90,120),(170,70),(260,100),(350,70),(430,120),(470,230),(400,250),(390,500),(130,500),(120,250),(50,230)]
    if not p.low:p.draw(lambda d:d.polygon(J,fill=255),(30,30,32),1.)
    p.draw(lambda d:d.line(J+J[:1],fill=255,width=6),p.on(GOLD,TONER))
    if not p.low:p.draw(lambda d:[d.rectangle((125,380,395,410),fill=255),d.rectangle((125,430,395,460),fill=255)],GOLD)
    p.photo(S(c['st']),c['crop'],200,200,260,260,-3,c['g'],border=8,credit=False)
    p.lines([(520,400,CW-90,400)],INK,3)
    p.text(520,460,c['n'].upper()+'. NUMBER '+str(k+1),'Graduate',32,GRN,'ls',580)
def back(p,k,c):
    p.text(60,115,'Your game plan','Graduate',54,GRN,'ls',620);p.text(CW-60,115,c['n'],'BarlowCondensed-Bold',46,INK,'rs',420)
    p.lines([(60,145,CW-60,145)],INK,4)
    job(p,c,60,220,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep your job quiet. The gallery is listening.','BarlowCondensed-Medium',32,GRN,'ls',1060)
HO=[('1','your plate','the salt',2),('2','the salt','a glass',3),('3','a glass','the host\'s plate',3),('4','the host\'s plate','a spoon',2),('5','a spoon','the far edge',4),('6','the far edge','the bread',3),('7','the bread','a napkin',3),('8','a napkin','the pepper',2),('9','the pepper','your plate',4)]
def card(p,n):
    c1=(GRN,RED)[n]
    p.text(90,240,'FLICK GOLF','Graduate',150,c1,'ls',1480);p.text(90,310,'NINE HOLES ROUND THE TABLE. FOR TWO, OR THE WHOLE TABLE','BarlowCondensed-Bold',42,INK,'ls',1480)
    p.para(90,390,'Scrunch a ball of paper the size of a grape. Flick it with one finger from the tee to the hole. Count your flicks. Touch the hole to finish. Off the table is one extra flick. A run-up is allowed. Hockey sticks are not.','BarlowCondensed-Medium',48,1480,INK,1.28)
    y=800;Xc=[90,200,590,1000,1210,1400]
    for i,t in enumerate(('HOLE','TEE','HOLE IS','PAR','YOU','THEM')):p.text(Xc[i],y,t,'BarlowCondensed-Bold',38,c1,'ls',380)
    p.lines([(90,y+20,1570,y+20)],INK,4)
    for r,(h,a,b,par) in enumerate(HO):
        yy=y+110+r*100;p.text(Xc[0]+20,yy,h,'Graduate',50,INK,'ls');p.text(Xc[1],yy,a[0].upper()+a[1:],'BarlowCondensed-Medium',46,INK,'ls',370);p.text(Xc[2],yy,b[0].upper()+b[1:],'BarlowCondensed-Medium',46,INK,'ls',370);p.text(Xc[3]+30,yy,str(par),'BarlowCondensed-Bold',50,INK,'ls')
        p.box(1210,yy-60,1360,yy+18,INK,3);p.box(1400,yy-60,1550,yy+18,INK,3)
    yy=y+110+9*100;p.text(1150,yy,'TOTAL','BarlowCondensed-Bold',46,INK,'rs');p.box(1210,yy-60,1360,yy+18,INK,5);p.box(1400,yy-60,1550,yy+18,INK,5)
    p.text(90,yy+130,'Lowest total picks the film. Highest total goes to their happy place, then does the dishes.','BarlowCondensed-Medium',44,INK,'ls',1480)
    p.box(90,2080,1570,2330,INK,4)
    p.text(130,2150,'GOLF BALLS FOR THE FOOD','Graduate',38,c1,'ls',800)
    for i in(0,1):
        for q in range(5):
            x=1300+q*56;y=DISH['y'][i]-14
            p.draw(lambda d,x=x,y=y:d.ellipse((x-22,y-22,x+22,y+22),outline=255,width=4),INK)
            p.draw(lambda d,x=x,y=y:[d.ellipse((x-8+a,y-8+b,x-2+a,y-2+b),fill=255) for a in(0,12) for b in(0,12)],(150,150,150))
IST=['otto','lake','putt','tee','gallery','happy'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['the caddy will meet you','bring an umbrella','practise your putting','quiet on the tee','no heckling','bring your happy place']
def invite(k):
    p=Page(IW,IH,(40,110,60),470+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(110,110,970,1810,CARD,24);p.box(140,140,940,1780,GRN,4,18)
    p.text(540,280,'TEE TIME','Graduate',110,GRN,'ms',760);p.text(540,350,'ONE ROUND. DINNER AT THE CLUBHOUSE','BarlowCondensed-Bold',36,INK,'ms',760)
    p.photo(S(IST[k]),ICR[k],640,360,540,620,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,900,'Dinner and a film. Collared shirts welcome.','BarlowCondensed-Medium',42,INK,'ms',760)
    p.hand(540,1000,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m')
    p.lines([(220,1280,860,1280)],INK,3)
    p.text(540,1350,'PLAYING AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',38,RED,'ms',760)
    for y,s in((1480,'HOST'),(1590,'TEE OFF')):p.text(190,y,s,'BarlowCondensed-Bold',30,INK,'ls',140);p.lines([(330,y+16,880,y+16)],INK,3)
    p.draw(lambda d:d.polygon([(540,1660),(520,1700),(560,1700)],fill=255),GOLD);p.draw(lambda d:d.line((540,1700,540,1750),fill=255,width=6),GOLD)
    return p
TABLE=(40,90,50);ORDER='meatloaf|biscuit|burger|cheese ball|chicken|lemon'
META={'host':'the man who cannot putt','door':('Door sign: quiet please','A marshal\'s quiet please paddle: players are eating, no heckling from the gallery, hockey sticks stay at the door. Happy Gilmore tonight.'),'show':('Happy\'s scorecard','The Tour Championship scorecard, hole by hole: drove the green on the first, six putts on the third, hit by a car on the fourteenth, the TV tower on the eighteenth'),'place':('Hockey jersey place cards with a secret job','Six hockey jerseys with a photo on the chest and a secret job on the back'),'game':('Flick golf','Nine holes round the table, flicking a paper ball from plate to salt to glass, then golf balls for the food'),'whole':'The Happy Gilmore kit laid out flat: the quiet please door sign, Happy\'s scorecard, hockey jersey place cards, a flick golf card and a tee time invite','inside':['A quiet please sign for the door','Happy\'s scorecard','A hockey jersey and a secret job for each guest','A flick golf card for every two guests','A tee time invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
