"""Raiders of the Lost Ark (1981). Everything belongs in a museum, eventually. Mind the boulder on the way in.
Showpiece: a museum loan form. Door: the boulder. Place: maps with the red travel line. Game: dig at Tanis, a two player grid. Invite: a museum opening."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Raiders of the Lost Ark (1981)';KEY='raiders-of-the-lost-ark-1981';PRE='raiders'
STILLS={
 'indy':(30,),
 'marion':(49,),
 'bar':(6,),
 'toht':(35,),
 'dig':(24,),
 'idol':(0,),
 'boulder':(44,),
 'store':(18,),
 'ark':(53,),
 'map':(43,),
 'market':(29,),
 'sword':(9,),
 'wing':(57,)
}
CREDIT='Raiders of the Lost Ark (1981), Paramount Pictures and Lucasfilm. Still via TMDB.';SHORT='Raiders of the Lost Ark (1981). Still via TMDB.'
INK=(40,30,22);RD=(176,40,30);KH=(214,190,140);SAND=(236,222,188);LEA=(120,74,40);NAVY=(30,40,70);PAPER=(244,236,216)
S=lambda i:f'raiders-{i}'
CAST=[dict(n='Indiana Jones',st='indy',crop=(0.3,0.0,0.75,1),g=1.05,job='You make this up as you go. Wear a hat indoors. Swap one thing on the table for something the same weight.'),
 dict(n='Marion Ravenwood',st='marion',crop=(0.35,0.0,0.85,1),g=1.1,job='You run a bar and you can outdrink anyone here. Win one small contest at the table. Bring up an old grudge, nicely.'),
 dict(n='Belloq',st='bar',crop=(0.5,0.0,0.95,1),g=1.05,job='You are always one step behind and very well dressed. Take credit for something someone else found.'),
 dict(n='Toht',st='toht',crop=(0.2,0.0,0.85,1),g=1.1,job='Smile far too politely. Show one guest your palm. Never pick up anything hot from the oven.'),
 dict(n='Sallah',st='dig',crop=(0.08,0.12,0.42,0.7),g=1.1,job='You are everybody\'s friend and you know a lot of people. Sing a little while you work. Warn everyone about the snakes.'),
 dict(n='The Monkey',st='indy',crop=(0.62,0.45,0.9,1),g=1.1,job='You are very cute and you are a spy. Tell the person on your left one secret about the person on your right.')]
stock=lambda k:SAND
NAME=dict(x=56,y=420,w=560,s=118)
GSTOCK=[PAPER,(240,230,206)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1150,w=820,s=118,f='felt',rot=.3,col=[40,30,22],a='m'),host=dict(x=330,y=1560,w=670,s=96),day=dict(x=330,y=1680,w=400,s=96),time=dict(x=790,y=1680,w=220,s=96))
def door(low):
    p=Page(2480,3508,(232,220,192),181,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    p.bleed(S('boulder'),(.0,.0,1,1),0,0,2480,1600,1.25)
    p.text(1240,1900,'WATCH YOUR STEP','AlfaSlabOne',210,RD,'ms',2300)
    p.text(1240,2060,'TEMPLE RULES, NOW YOUR HOST\'S RULES','Oswald',84,INK,'ms',2200,500,4)
    for i,t in enumerate(('Come in quickly. Something round may be rolling.','Leave a bag of sand where you found the dinner.','No snakes. Please. Why does it always have to be snakes.')):p.text(1240,2260+i*130,t,'CourierPrime-Bold',74,INK,'ms',2200)
    p.text(1240,2760,'RAIDERS OF THE LOST ARK TONIGHT, WITH DINNER','AlfaSlabOne',96,INK,'ms',2240)
    p.hand(1240,3080,'hats on, whips at the door',size=160,col=BIRO,rot=-2,seed=4,a='m',w=1900);p.hand(1240,3290,'X marks the kitchen',size=150,col=RD,rot=2,seed=7,a='m',w=1500);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(246,242,230),183,low,folds=(1754,));p.CREDIT=CREDIT;t=lambda x,y,s,z=50,c=INK,a='ls',w=None,f='CourierPrime-Regular':p.text(x,y,s,f,z,c,a,w)
    p.text(1240,230,'THE MUSEUM','PlayfairSC-Black',130,NAVY,'ms',2000);p.text(1240,320,'OBJECT LOAN AGREEMENT, FORM 3','Oswald',62,INK,'ms',2000,500,6)
    p.lines([(150,370,2330,370)],INK,6);t(170,460,'LENDER: DR. HENRY JONES, JR.',50,f='CourierPrime-Bold');t(2310,460,'CURATOR: M. BRODY',50,a='rs',f='CourierPrime-Bold')
    t(170,530,'Please list each object, where it came from and what condition it arrived in.',40,w=2150)
    O=[('1','Golden idol','South America','Did not arrive. Taken at the door by a rival, M. Belloq.'),('2','Headpiece, staff of Ra','Nepal, a bar','One side burned into a man\'s hand. Other side here.'),('3','The Ark of the Covenant','Egypt, then a boat, then a submarine','Arrived. Do not open. Do not look inside. Really.')]
    for i,(n,a,b,c) in enumerate(O):
        y=680+i*430;p.box(150,y-60,2330,y+330,INK,4)
        t(190,y+10,'OBJECT '+n,44,RD,f='CourierPrime-Bold');t(560,y+10,a,62,f='CourierPrime-Bold',w=1720);t(190,y+110,'FROM:',40,NAVY,f='CourierPrime-Bold');t(560,y+110,b,48,w=1720);t(190,y+200,'CONDITION:',40,NAVY,f='CourierPrime-Bold');p.hand(560,y+220,c,size=86,col=BIRO,rot=-.4,seed=i+4,w=1720)
    p.photo(S('ark'),(.0,.0,1,1),780,480,680,2310,-3,1.05,border=28,tapes=((0,-1,90),));p.photo(S('store'),(.0,.0,1,1),860,480,1760,2290,2.5,1.15,border=28,tapes=((0,-1,90),))
    t(170,2700,'STORAGE:',44,NAVY,f='CourierPrime-Bold');t(560,2700,'Government warehouse. Crate 9906753. Top men are on it.',48,w=1720)
    p.hand(560,2830,'Top men?',size=110,col=RD,rot=-2,seed=11);p.hand(1000,2830,'Top. Men.',size=110,col=NAVY,rot=2,seed=12)
    p.stamp('IT BELONGS IN A MUSEUM',1240,3080,-3,110,RD);t(170,3330,'Signed for the museum, with regret:',44);p.lines([(1100,3340,2310,3340)],INK,3);p.hand(1200,3320,'M. Brody',size=110,col=BIRO,rot=-1,seed=14)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:
        p.draw(lambda d:[d.line((x,0,x,F),fill=255,width=2) for x in range(0,CW,90)]+[d.line((0,y,CW,y),fill=255,width=2) for y in range(0,F,90)],(190,170,130),.5)
        for i,(x,y,r) in enumerate(((200,120,90),(520,80,60),(900,460,110))):p.draw(lambda d:d.ellipse((x-r,y-r*.6,x+r,y+r*.6),fill=255),(200,214,190),.6,8)
    P=[(60,500),(190,476),(330,510),(470,474),(610,500),(740,470)][:4+k%3]
    p.strike(P,RD,9);p.draw(lambda d:[d.ellipse((x-9,y-9,x+9,y+9),fill=255) for x,y in P[:-1]],RD)
    p.photo(S(c['st']),c['crop'],330,330,920,272,(3,-2.5,2,-3,2.5,-2)[k],c['g'],border=18)
    p.text(56,96,'FLIGHT TO DINNER','AlfaSlabOne',50,RD,'ls',620);p.text(56,150,'TRAVELLING AS '+c['n'].upper(),'Oswald',30,INK,'ls',620,500,2)
    p.lines([(56,440,640,440)],INK,3)
def back(p,k,c):
    p.text(56,120,"Tonight you're",'Oswald',48,INK,'ls',wt=500);p.text(CW-56,124,c['n'],'AlfaSlabOne',58,RD,'rs',660);p.lines([(56,150,CW-56,150)],LEA,5)
    job(p,c,56,196,1070,52,'CourierPrime-Regular');p.text(56,505,'You are making this up as you go. That is fine.','Oswald',32,NAVY,'ls',wt=500)
def grid(p,x0,y0,s,title,c1):
    p.text(x0,y0-40,title,'AlfaSlabOne',50,c1,'ls')
    for i in range(7):
        p.lines([(x0,y0+i*s,x0+6*s,y0+i*s),(x0+i*s,y0,x0+i*s,y0+6*s)],INK,3)
    for i in range(6):p.text(x0-30,y0+i*s+s/2+4,'ABCDEF'[i],'AlfaSlabOne',34,INK,'mm');p.text(x0+i*s+s/2,y0+6*s+40,str(i+1),'AlfaSlabOne',34,INK,'mm')
def card(p,n):
    c1=(RD,NAVY)[n]
    p.text(90,200,'Dig at Tanis','AlfaSlabOne',140,c1,'ls',1480);p.text(90,270,'FOR TWO. PLAY IT OVER DINNER, BEFORE THE FILM','Oswald',38,INK,'ls',1480,500,3)
    p.para(90,330,'On your dig, shade two squares side by side for the Ark and three single squares for snakes. Take turns calling a square on the other player\'s dig, like A4. Hit a snake and you miss your next go. First to find the whole Ark picks the film.','CourierPrime-Regular',38,1480)
    grid(p,140,740,124,'YOUR DIG',c1);grid(p,960,740,100,'THEIR DIG',c1)
    p.para(960,1440,'Mark X for nothing, S for snake, A for Ark.','CourierPrime-Regular',34,620)
    p.text(90,1780,'No peeking at the other dig. The Ark is not to be looked at.','CourierPrime-Bold',40,INK,'ls',1480);p.text(90,1850,'Loser washes up. Winner may not take the plates to a museum.','CourierPrime-Bold',40,c1,'ls',1480)
    p.lines([(90,2010,1570,2010)],INK,5)
    for i in(0,1):
        for q in range(5):
            x=800+q*124;y=DISH['y'][i]-16
            p.draw(lambda d:[d.ellipse((x-22,y-40,x+22,y+16),outline=255,width=5),d.rectangle((x-30,y+16,x+30,y+34),outline=255,width=5),d.ellipse((x-12,y-24,x-4,y-16),fill=255),d.ellipse((x+4,y-24,x+12,y-16),fill=255)],INK)
    p.text(90,2320,'HOW MANY GOLDEN IDOLS IS THE FOOD WORTH?','AlfaSlabOne',44,INK,'ls',1480)
IST=['map','idol','market','sword','wing','marion'];ICR=[(.0,.0,1,1),(.3,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.05,1.05,1.05,1.05,1.1]
INT=['bring a hat, any hat','bring a bag of sand','dress for a market','no swords, please','bring a spanner','come thirsty']
def invite(k):
    p=Page(IW,IH,(240,234,220),240+k);p.CREDIT=SHORT
    p.box(60,60,IW-60,IH-60,NAVY,4);p.box(80,80,IW-80,IH-80,NAVY,2)
    p.text(540,220,'The Museum','PlayfairSC-Black',96,NAVY,'ms',900);p.text(540,300,'REQUESTS THE PLEASURE OF','Oswald',40,INK,'ms',900,500,4)
    p.photo(S(IST[k]),ICR[k],820,460,540,610,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=20)
    p.lines([(150,1170,930,1170)],INK,3)
    p.text(540,1250,'at the opening of a new exhibit, recently','CourierPrime-Regular',40,INK,'ms',860);p.text(540,1300,'recovered. Dinner first. Crate stays shut.','CourierPrime-Regular',40,INK,'ms',860)
    p.text(540,1380,'ARRIVING AS','Oswald',36,INK,'ms',860,500,3);p.text(540,1470,CAST[k]['n'],'AlfaSlabOne',74,RD,'ms',860)
    for y,s in((1560,'FROM'),(1680,'WHEN')):p.text(150,y,s,'Oswald',44,INK,'ls',wt=500);p.lines([(320,y+20,930,y+20)],INK,3)
    p.hand(540,1810,INT[k],'WaitingfortheSunrise',60,PENCIL,.5,k,820,'m');return p
TABLE=(80,56,36);ORDER='date|lamb|kebab|fig|flatbread|chicken'
META={'host':'the museum curator','door':('Door sign: watch your step','Watch your step. Come in quickly, something round may be rolling. No snakes, please. Raiders of the Lost Ark tonight.'),'show':('The museum loan form','A museum object loan form for the idol, the headpiece and the Ark, crate 9906753, with top men on it'),'place':('Travel map place cards with a secret job','Six map cards with the red travel line, a photo on the front and a secret job on the back'),'game':('Dig at Tanis','A dig for two: hide the Ark and three snakes, call squares to find theirs, then golden idols for the food'),'whole':'The Raiders of the Lost Ark kit laid out flat: the watch your step door sign, the museum loan form, travel map cards, a dig game and a museum invite','inside':['A watch your step sign for the door','The museum loan form, crate 9906753','A travel map and a secret job for each guest','A dig at Tanis card for every two guests','A museum opening invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
