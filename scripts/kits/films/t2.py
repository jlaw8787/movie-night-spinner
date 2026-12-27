"""Terminator 2: Judgment Day (1991). A machine sent back to protect a kid, and a lot of things that need fixing afterwards.
Showpiece: the T-800 repair estimate. Door: come with me. Place: target found, a red scan screen. Game: count down to Judgment Day, take 1 to 3. Invite: a cassette tape."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Terminator 2: Judgment Day (1991)';KEY='terminator-2-judgment-day-1991';PRE='t2'
STILLS={
 't800':(13,),
 'sarah':(39,),
 'john':(58,),
 't1000':(9,),
 'smile':(55,),
 'chrome':(37,),
 'mill':(51,),
 'camp':(59,),
 'fate':(47,),
 'tunnel':(29,),
 'carve':(40,),
 'hall':(52,),
 'desert':(33,)
}
CREDIT='Terminator 2: Judgment Day (1991), Carolco Pictures. Still via TMDB.';SHORT='Terminator 2 (1991). Still via TMDB.'
INK=(24,26,30);RD=(210,30,30);STEEL=(120,130,140);PAPER=(244,242,236);DK=(14,16,20)
S=lambda i:f't2-{i}'
CAST=[dict(n='The Terminator',st='t800',crop=(0.38,0.0,0.85,1),g=1.0,job='You have been sent to protect the youngest guest. Stand near them. Say you will be back, then actually come back.'),
 dict(n='Sarah Connor',st='sarah',crop=(0.1,0.0,0.75,1),g=1.0,job='You know what is coming and nobody believes you. Warn the table about dessert. Do a chin-up on something sturdy.'),
 dict(n='John Connor',st='john',crop=(0.5,0.0,0.92,1),g=1.1,job='Teach the Terminator one bit of slang tonight. Make everyone promise not to hurt anybody, including the salad.'),
 dict(n='The T-1000',st='t1000',crop=(0.25,0.0,0.8,1),g=1.0,job='You can look like anyone. Copy the way one guest holds their fork until they notice. Never run, walk briskly.'),
 dict(n='The Smiling Terminator',st='smile',crop=(0.0,0.0,0.6,1),g=1.0,job='You are learning to smile. Practise on everyone. It should look worse every time.'),
 dict(n='Liquid Metal',st='chrome',crop=(0.2,0.0,0.85,1),g=1.0,job='You are very hard to get rid of. Every time you leave the table, come back a little later than anyone expects.')]
stock=lambda k:PAPER
NAME=dict(x=80,y=420,w=580,s=118)
GSTOCK=[PAPER,(238,238,234)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1095,w=820,s=118,f='felt',rot=-1,col=[24,26,30],a='m'),host=dict(x=330,y=1600,w=670,s=92),day=dict(x=330,y=1720,w=400,s=92),time=dict(x=790,y=1720,w=220,s=92))
def door(low):
    p=Page(2480,3508,PAPER,241,low);p.CREDIT=CREDIT
    p.bleed(S('t800'),(.0,.0,1,1),0,0,2480,1500,1.05)
    p.text(1240,1760,'COME WITH ME','SairaStencilOne',230,RD,'ms',2300)
    p.text(1240,1960,'IF YOU WANT TO EAT','SairaStencilOne',170,INK,'ms',2300)
    for i,t in enumerate(('Clothes, boots and motorbike may be left at the door.','Nobody gets hurt. Not even the dishes.','Dinner will be back. It always comes back.')):p.text(1240,2220+i*120,t,'ShareTechMono',66,INK,'ms',2240)
    p.lines([(300,2640,2180,2640)],RD,6)
    p.text(1240,2800,'TERMINATOR 2 TONIGHT, WITH DINNER','Michroma',84,INK,'ms',2240)
    p.hand(1240,3120,'no fate but what we cook',size=150,col=p.on(RD,BIRO),rot=-2,seed=4,a='m',w=2100,font='PermanentMarker');return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,248,240),243,low,tex='Paper001',amt=.5,folds=(1754,));p.CREDIT=CREDIT;t=lambda x,y,s,z=52,c=INK,a='ls',w=1500,f='CourierPrime-Regular':p.text(x,y,s,f,z,c,a,w)
    p.text(200,280,'REPAIR ESTIMATE','Michroma',110,INK,'ls',2100);t(200,370,'ENRIQUE\'S GARAGE, OUT PAST THE DESERT. CASH ONLY. NO QUESTIONS.',46,f='CourierPrime-Bold',w=2100)
    p.lines([(200,420,2280,420)],INK,5)
    t(200,510,'UNIT:  T-800, MODEL 101. CYBERNETIC ORGANISM.',50,f='CourierPrime-Bold',w=2100);t(200,580,'OWNER: J. CONNOR, AGE 10. SAYS IT IS HIS.',50,f='CourierPrime-Bold',w=2100)
    p.lines([(200,640,2280,640)],INK,3);t(200,710,'PART',44,f='CourierPrime-Bold');t(1100,710,'WORK NEEDED',44,f='CourierPrime-Bold');t(2280,710,'COST',44,a='rs',f='CourierPrime-Bold')
    I=[('CPU chip','Taken out by Sarah and John. Switched to learn. Put back.','NO CHARGE'),('Outer skin','Bullet holes, a lot. Heals by itself, says the owner.','WAIT'),('Left arm','Lost in a gear at the steel mill. Not found.','BACK ORDER'),('Main power','Knocked out by a steel bar. Came back on by itself.','N/A'),('Clothes, boots, bike','Taken off a man at a bar. He did not ask for them back.','FREE'),('Sunglasses','One pair, also from the bar. Worn indoors.','FREE'),('Vocabulary','Slang added by owner. Some of it is rude.','LABOUR')]
    y=810
    for a,b,c in I:t(200,y,a,52,f='CourierPrime-Bold',w=850);p.para(1100,y-40,b,'CourierPrime-Regular',46,900,INK,1.15);t(2280,y,c,46,RD,'rs',f='CourierPrime-Bold');p.lines([(200,y+90,2280,y+90)],(200,196,190),2);y+=170
    t(200,y+40,'MECHANIC\'S NOTE:',52,f='CourierPrime-Bold');p.para(200,y+70,'Unit asked to be lowered into molten steel when we were done. Says it cannot do it itself. Estimate cancelled.','CourierPrime-Regular',50,1300,INK,1.2)
    p.stamp('NOT REPAIRABLE',1880,y+150,-6,96,RD)
    p.photo(S('mill'),(.0,.0,1,1),760,440,700,2700,-3,1.05,border=24,tapes=((0,-1,80),))
    p.photo(S('fate'),(.0,.0,1,1),760,440,1700,2690,2.5,1.05,border=24,tapes=((0,-1,80),))
    p.hand(1240,3150,'he gave us a thumbs up on the way down',size=92,col=BIRO,rot=-1,seed=9,a='m',w=2000);return p.out('show-black' if low else 'show')
def front(p,k,c):
    R=p.on(RD,TONER);W=p.on(RD,TONER)
    if not p.low:
        for y in range(0,F,10):p.lines([(0,y,CW,y)],(236,222,220),2)
    p.cut(S(c['st']),c['crop'],320,380,930,272,lambda d,w,h:d.rectangle((0,0,w-1,h-1),fill=255),0,c['g'],credit=True)
    x0,y0,x1,y1=770,82,1090,462
    for (a,b,u,v) in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):p.lines([(a,b,a+u*60,b),(a,b,a,b+v*60)],R,7)
    p.text(70,110,'TARGET FOUND','Michroma',52,W,'ls',640);p.text(70,160,'MATCH 98.6%. ASSIGNED: '+c['n'].upper(),'ShareTechMono',28,W,'ls',660)
    p.lines([(70,440,700,440)],W,3);p.text(70,500,'THREAT LEVEL: HUNGRY','ShareTechMono',30,W,'ls',640)
def back(p,k,c):
    p.text(56,110,'TONIGHT YOU ARE','Michroma',36,INK,'ls');p.text(CW-56,118,c['n'].upper(),'SairaStencilOne',54,RD,'rs',700);p.lines([(56,150,CW-56,150)],INK,4)
    job(p,c,56,206,1070,50,'ShareTechMono');p.text(56,505,'No fate but what we make.','ShareTechMono',34,RD,'ls')
def card(p,n):
    c1=(RD,STEEL)[n]
    p.text(90,190,'Judgment Day','Michroma',120,c1,'ls',1480);p.text(90,260,'FOR TWO. PLAY IT OVER DINNER, BEFORE THE FILM','ShareTechMono',38,INK,'ls',1480)
    p.para(90,320,'Judgment Day is 29 August 1997. Start on the 1st and take turns crossing off one, two or three days, in order. Whoever has to cross off day 29 starts Judgment Day and loses that round. Best of five. There is a way to always win. Find it.','ShareTechMono',38,1480,INK)
    for r in range(5):
        y=700+r*230;p.text(90,y+60,'ROUND '+str(r+1),'Michroma',30,INK,'ls')
        for q in range(29):
            x=330+(q%15)*82;yy=y+(q//15)*96;p.box(x,yy,x+70,yy+80,c1 if q==28 else INK,3 if q<28 else 6);p.text(x+35,yy+56,str(q+1),'ShareTechMono',32,c1 if q==28 else INK,'ms')
    p.text(90,1880,'Most rounds won picks the film. The other one says I\'ll be back, and goes to get dessert.','ShareTechMono',34,c1,'ls',1480)
    p.lines([(90,2010,1570,2010)],INK,5)
    for i in(0,1):
        for q in range(5):
            x=830+q*120;y=DISH['y'][i]-16
            p.draw(lambda d,x=x,y=y:[d.rounded_rectangle((x-44,y-14,x-6,y+14),8,fill=255),d.rounded_rectangle((x+6,y-14,x+44,y+14),8,fill=255),d.line((x-6,y-6,x+6,y-6),fill=255,width=5)],INK)
    p.text(90,2320,'HOW MANY PAIRS OF SUNGLASSES IS THE FOOD WORTH?','Michroma',38,INK,'ls',1480)
IST=['camp','sarah','tunnel','john','hall','carve'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.2,.0,1,1),(.1,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.0,1.05,1.1,1.0,1.05]
INT=['bring sunglasses, wear them inside','be ready to leave in a hurry','no motorbikes on the lawn','bring a kid who knows slang','no hospital gowns','bring a good knife for the bread']
def invite(k):
    p=Page(IW,IH,(30,32,36),300+k);p.CREDIT=SHORT
    p.text(540,190,'PLAY ME','Michroma',80,(240,240,236),'ms',900);p.text(540,250,'A RECORDING, FOR YOU, IN CASE','ShareTechMono',36,(200,200,196),'ms',900)
    p.photo(S(IST[k]),ICR[k],780,440,540,520,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=18)
    p.block(110,820,970,1820,(214,210,200),30)
    p.block(160,860,920,1370,(250,246,232),10)
    p.lines([(160,930,920,930)],RD,10)
    p.text(200,910,'SIDE A','Michroma',38,INK,'ls');p.text(880,910,'DINNER, THEN THE FILM','ShareTechMono',30,INK,'rs')
    p.text(540,1000,'FOR','Michroma',32,INK,'ms',700)
    p.lines([(200,1120,880,1120)],INK,3)
    p.text(540,1200,'COMING AS','Michroma',28,INK,'ms',700);p.text(540,1300,CAST[k]['n'].upper(),'SairaStencilOne',64,RD,'ms',700)
    for cx in (330,750):p.draw(lambda d,cx=cx:[d.ellipse((cx-70,1410,cx+70,1550),fill=255)],(60,60,64));p.draw(lambda d,cx=cx:[d.ellipse((cx-30,1450,cx+30,1510),fill=255)],(214,210,200))
    p.block(470,1440,610,1520,(60,60,64),6)
    for y,s in((1620,'FROM'),(1740,'WHEN')):p.text(180,y,s,'Michroma',32,INK,'ls');p.lines([(330,y+20,900,y+20)],INK,3)
    p.text(540,1880,INT[k],'ShareTechMono',38,(220,220,216),'ms',900);return p
TABLE=(30,30,34);ORDER='taco|burrito|nacho|burger|fries|chicken'
META={'host':'the Terminator','door':('Door sign: come with me','Come with me if you want to eat. Nobody gets hurt, not even the dishes. Terminator 2 tonight.'),'show':('The T-800 repair estimate','A garage repair estimate for the T-800: CPU switched to learn, left arm lost at the steel mill, estimate cancelled'),'place':('Target found place cards with a secret job','Six red scan screens that say target found, with a photo on the front and a secret job on the back'),'game':('Judgment Day','Count down the 29 days to Judgment Day, one to three at a time, then sunglasses for the food'),'whole':'The Terminator 2 kit laid out flat: the come with me door sign, the repair estimate, target found place cards, a countdown game and a cassette tape invite','inside':['A come with me sign for the door','The T-800 repair estimate','A target found card and a secret job for each guest','A Judgment Day card for every two guests','A cassette tape invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
