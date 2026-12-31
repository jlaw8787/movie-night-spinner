"""Armageddon (1998). A crew of oil drillers is sent into space to drill into an asteroid and stop it hitting Earth.
Showpiece: the crew's list of demands, written on a greasy drilling report. Door: a cut through the rock, eight hundred feet down to dinner. Place: a box of animal crackers. Game: drill deep, a push your luck dice race to 800 feet. Invite: the front page."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Armageddon (1998)";KEY='armageddon-1998';PRE='ar'
STILLS={'harry':(12,),'grace':(12,),'aj':(21,),'crew':(35,),'pad':(32,),'space':(26,),'suit':(36,),'line':(21,)
}
CREDIT="Armageddon (1998), Touchstone Pictures. Still via TMDB.";SHORT='Armageddon (1998). Still via TMDB.'
INK=(22,18,16);ORANGE=(232,92,30);NAVY=(22,40,80);CREAM=(242,236,226);DARK=(20,22,34);STEEL=(120,130,150)
S=lambda i:f'ar-{i}'
NEWS=(232,226,210);ROCK=((92,80,72),(70,62,60),(52,46,48),(38,34,38),(26,24,30));CARTON=(196,38,34);YEL=(248,196,44);FORM=(238,236,222);FBLUE=(40,72,120)
stock=lambda k:CARTON
NAME=dict(x=560,y=278,w=500,s=112)
FIELDS=dict(guest=dict(x=540,y=1296,w=900,s=132,f='felt',rot=-1,col=[190,30,26],a='m'),host=dict(x=400,y=1540,w=560,s=88,col=[26,48,142]),day=dict(x=400,y=1650,w=320,s=88,col=[26,48,142]),time=dict(x=760,y=1650,w=210,s=88,col=[26,48,142]))
CAST=[dict(n='Harry',st='harry',f=(.79,.42,.84),job='You are the boss of the rig. Give everyone at the table a job before dinner starts.'),
 dict(n='Grace',st='grace',f=(.22,.55,.84),job='You know these drillers better than anyone. Keep them in line all night.'),
 dict(n='AJ',st='aj',f=(.78,.3,.6),fi=(.79,.3,.44),job='You are cocky and you think you know better. Suggest a better way to eat every dish.'),
 dict(n='The Crew',st='crew',f=(.46,.58,.8),job='You walk in slow and cool. Make a big entrance when you come back to the table.'),
 dict(n='The Launch Pad',st='pad',f=(.52,.48,.92),g=1.4,job='You love a countdown. Count down from ten out loud before the main course.'),
 dict(n='The Shuttle',st='space',f=(.42,.6,.78),job='You are in a hurry. Make sure every glass at the table is fuelled up before anyone lifts off.')]
GSTOCK=[CREAM,(236,226,212)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def bit(p,x,y,s=1.):
    """a little drill bit, for scores"""
    p.lines([(x-12*s,y-24*s,x+12*s,y-24*s),(x-12*s,y-24*s,x,y+26*s),(x+12*s,y-24*s,x,y+26*s)],INK,3)
    p.lines([(x-10*s,y-12*s,x+8*s,y-6*s),(x-7*s,y,x+6*s,y+5*s),(x-4*s,y+12*s,x+3*s,y+15*s)],INK,2)
    p.lines([(x-6*s,y-32*s,x+6*s,y-32*s),(x-6*s,y-32*s,x-6*s,y-24*s),(x+6*s,y-32*s,x+6*s,y-24*s)],INK,3)
def card(p,n):
    c1=(ORANGE,NAVY)[n];c2=(NAVY,ORANGE)[n]
    p.text(90,240,'Drill deep','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'FIRST TO 800 FEET SAVES THE PLANET','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'On your turn, roll a die as many times as you like. Each roll drills that many hundred feet, so a 4 is 400 feet. Stop whenever you like and bank your depth. But roll a 1 and you hit solid iron: you lose everything you drilled this turn. First driller to bank 800 feet wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'DEPTH TRACKER','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(8):
        y=920+i*60;p.text(110,y+20,str((i+1)*100)+' ft','CourierPrime-Bold',36,INK,'ls',200)
        for q in range(6):p.box(330+q*190,y-10,480+q*190,y+30,INK,2,4)
    p.text(90,1450,'BANKED','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'DRILL BITS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(170,160,150),2)
        for q in range(5):bit(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Shallowest driller does the clean up: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else ROCK[0],4401,low,amt=1.3,tex='Paper006');p.CREDIT=CREDIT
    r=np.random.default_rng(6);X=np.arange(-20,2521,30);B=(1240,1700,2140,2560,2960)
    if not low:
        for i,y in enumerate(B):
            if i:Y=y+26*np.cumsum(r.normal(0,.35,len(X)))+34*np.sin(X/310+i);poly(p,list(zip(X,Y))+[(2520,3560),(-40,3560)],ROCK[i])
        for i in range(260):x,y=r.uniform(0,2480),r.uniform(1300,3480);q=r.uniform(4,20);p.draw(lambda d:d.polygon([(x,y),(x+q*1.6,y-q*.5),(x+q*2,y+q*.7),(x+q*.5,y+q)],fill=255),tuple(int(v) for v in r.uniform(24,112)*np.array([1,.9,.86])),.8)
    else:
        for i,y in enumerate(B[1:]):path(p,[(x,y+34*np.sin(x/310+i)) for x in X],(150,150,150),3)
    p.bleed(S('line'),(0,0,1,.9),0,0,2480,1255,1.04);wipe(p,0,1255,2480,1500);p.block(0,1255,2480,1500,ORANGE,0,1.)
    p.text(1240,1440,'DRILL CREW ONLY','SairaStencilOne',200,p.on(WHITE),'ms',2300,sp=8)
    wipe(p,300,1500,460,3040)
    for y in range(1500,2960,146):
        p.block(330,y,430,y+140,(168,172,178),4,1.,5)
        if not low:p.block(346,y,366,y+140,(214,218,222),0,.7)
        p.block(312,y+118,448,y+148,(110,114,122),4,1.,5)
    poly(p,[(296,2960),(464,2960),(436,3080),(380,3170),(324,3080)],ORANGE)
    for q in range(3):p.lines([(310+q*10,2990+q*44,450-q*10,3010+q*44)],p.on((120,40,10)),8)
    W=p.on(WHITE)
    for i,(d,a,b) in enumerate((('0 FT','Ring the bell.','Space is loud. We may not hear you.'),('200 FT','Boots off.','That is forty years of oil.'),('400 FT','Drinks.','Bank your depth before you have a second.'),('600 FT','We hit iron.','Somebody burnt the garlic bread.'),('800 FT','DINNER.','You just saved the planet. Sit down.'))):
        y=1700+i*316;p.lines([(470,y-40,590,y-40)],p.on(YEL),8);p.text(620,y,d,'ShareTechMono',112,p.on(YEL),'ls',360);p.text(1010,y,a,'ArchivoBlack',126 if i<4 else 170,W,'ls',1340);p.text(1010,y+96,b,'BarlowCondensed-Medium',84,p.on((226,220,212)),'ls',1360)
    p.block(0,3240,2480,3508,(16,14,18),0,1.);p.text(1240,3410,'ARMAGEDDON TONIGHT, WITH DINNER','SairaStencilOne',124,p.on(ORANGE),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else FORM,4403,low,amt=.9,folds=(1754,));p.CREDIT=CREDIT;B=p.on(FBLUE)
    for i in range(5):p.draw(lambda d:d.ellipse((70,240+i*760,130,300+i*760),outline=255,width=5),(150,150,146))
    p.text(210,250,'DAILY DRILLING REPORT','Oswald',150,B,'ls',1500,wt=600);p.text(210,330,'OFFSHORE RIG. FILL IN EVERY LINE. NO EXCUSES','CourierPrime-Bold',48,B,'ls',1500)
    p.box(1800,130,2360,340,B,5);p.text(1830,185,'DEPTH TODAY','CourierPrime-Bold',38,B,'ls');p.hand(2080,310,'all of it',size=130,a='m',seed=1,w=480)
    p.lines([(210,380,2360,380),(210,392,2360,392)],B,5)
    p.hand(230,560,'What the crew wants before we save the world',size=170,seed=4,w=2080,col=(26,25,30),bold=3)
    p.lines([(x,640,x,2110) for x in(210,340,1780,2360)],B,4);p.lines([(210,y,2360,y) for y in(640,730)],B,4)
    for x,t in((228,'NO.'),(364,'REMARKS'),(1804,'HEAD OFFICE SAYS')):p.text(x,704,t,'CourierPrime-Bold',46,B,'ls')
    L=(('56 parking tickets wiped. seven states','DONE'),('bring back eight track tapes','WHY?'),('a week at Caesars Palace. the Emperor package','DONE'),('the White House for summer. Lincoln bedroom','ASKING'),('two lady friends made citizens. no questions','DONE'),('no more taxes. any of us','SEE BELOW'))
    for i,(a,s) in enumerate(L):
        y=730+i*230;p.lines([(210,y+230,2360,y+230)],B,3);p.text(275,y+150,str(i+1),'CourierPrime-Bold',70,B,'ms');p.hand(370,y+150,a,size=128,seed=i+7,w=1370,rot=.4);p.stamp(s,2070,y+116,(-5,3,-3,4,-4,2)[i],84,RED if s in('WHY?','ASKING','SEE BELOW') else (30,110,60))
    p.block(210,2200,2360,2440,ORANGE,0,1.);p.text(1285,2362,'"None of them want to pay taxes again. Ever."','SairaStencilOne',130,p.on(WHITE),'ms',2050)
    p.photo(S('crew'),(.04,.12,.92,1),1120,650,830,2890,-2,.98,border=32,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.photo(S('suit'),(.2,0,.86,1),620,540,1980,2830,2.6,1.05,border=30,tapes=((-.9,-.97,-36),(.9,-.97,36)))
    p.hand(850,3350,'the walk. nobody told us to do it slow',size=112,a='m',seed=30,w=1150);p.hand(1960,3260,'signed, the boss',size=120,a='m',seed=31,w=640);p.hand(1960,3380,'PS. bring snacks',size=104,a='m',seed=32,w=640)
    coffee(p,1560,3290,140,seed=3)
    for x,y,w,h,s in((160,1500,220,330,2),(2380,1240,200,260,5),(180,3300,300,220,8)):smudge(p,x,y,w,h,(44,36,30),s,.55)
    return p.out('show-black' if low else 'show')
def wheel(p,x,y,r):
    p.cut_dot(x,y,r,YEL,INK,6);p.lines([(x+(r-8)*np.cos(a),y+(r-8)*np.sin(a),x-(r-8)*np.cos(a),y-(r-8)*np.sin(a)) for a in np.linspace(0,np.pi,5)[:4]],INK,5);p.cut_dot(x,y,14,CARTON if not p.low else WHITE,INK,5)
def front(p,k,c):
    Y=p.on(YEL);W=p.on(WHITE)
    p.block(0,0,CW,24,YEL,0,1.,0);p.block(0,F-92,CW,F,NAVY,0,1.,4)
    p.draw(lambda d:d.arc((330,-150,850,44),0,180,fill=255,width=10),p.on((246,240,226)));
    p.block(60,64,440,430,YEL,26,1.);p.cut(S(c['st']),face(c['f'],1.),336,322,250,247,lambda d,w,h:d.rounded_rectangle((0,0,w,h),32,fill=255),0,c.get('g',1.06));p.box(82,86,418,408,INK,4,16)
    p.text(810,126,'SPACE CRACKERS','LuckiestGuy',70,Y,'ms',560);p.block(520,160,1110,330,WHITE,14,1.);p.box(520,160,1110,330,INK,4,14)
    p.text(815,410,c['n'].upper(),'LuckiestGuy',62,W,'ms',560)
    for x in(150,350,830,1030):wheel(p,x,F-62,52)
    p.text(590,F-34,SHORT,'CourierPrime-Regular',14,W,'ms')
def back(p,k,c):
    p.block(0,0,CW,F,(250,246,234),0,1.,0);p.box(40,30,CW-40,F-30,INK,7);p.text(66,122,'Mission facts','ArchivoBlack',84,INK,'ls',640);p.text(CW-66,118,c['n'],'BarlowCondensed-Bold',50,INK,'rs',380);p.block(60,144,CW-60,164,INK,0,1.);job(p,c,66,190,1050,57,'BarlowCondensed-Medium',lead=1.24);p.block(60,436,CW-60,444,INK,0,1.);p.text(66,494,'Serving size: one secret. Contains 0% of what you tell the table.','BarlowCondensed-Medium',42,INK,'ls',1050)
def invite(k):
    p=Page(IW,IH,NEWS,4440+k,tex='Paper006',amt=.8);p.CREDIT=SHORT;K=(24,22,24)
    p.text(540,150,'The Daily Crater','PlayfairSC-Black',118,K,'ms',960);p.lines([(50,186,1030,186),(50,240,1030,240)],K,4);p.text(54,226,'FINAL EDITION. WE MEAN IT','CourierPrime-Bold',32,K,'ls',600);p.text(1026,226,'FREE WITH DINNER','CourierPrime-Bold',32,K,'rs',380)
    p.text(540,450,'IT IS THE SIZE','ArchivoBlack',200,K,'ms',980);p.text(540,610,'OF TEXAS','ArchivoBlack',230,K,'ms',980)
    c=CAST[k];p.photo(S(c['st']),face(c['f'],1.22),650,534,381,914,0,c.get('g',1.06),border=6)
    p.text(740,700,'INSIDE','ArchivoBlack',58,K,'ls',290);p.lines([(740,722,1030,722)],K,5)
    for i,t in enumerate(('Rock, pages 2 to 40','What to wear in space','Drilling: a how to','Chilli for eight','Crossword, if there is time')):p.para(740,744+i*92,t,'BarlowCondensed-Bold',38,290,K,1.06)
    p.block(50,1340,1030,1420,ORANGE,0,1.);p.text(540,1400,'IS THE ONLY ONE WHO CAN HELP','Oswald',62,WHITE,'ms',930,wt=600)
    for y,s in((1536,'Mission boss'),(1646,'Lift off')):p.text(60,y,s,'PlayfairSC-Black',50,K,'ls',310);p.lines([(390,y+20,1020,y+20)],K,3)
    p.lines([(50,1712,1030,1712),(50,1722,1030,1722)],K,4);p.text(540,1800,'ARMAGEDDON, AFTER DINNER','ArchivoBlack',58,K,'ms',960);p.text(540,1866,'Weather: one very big rock, clearing by dessert.','BarlowCondensed-Medium',46,K,'ms',960);return p
TABLE=(40,30,26);ORDER="animal crackers|jerky|chilli and cornbread|rib eye|crackers and cream|whiskey ginger";ORDER="animal crackers|jerky|chilli and cornbread|rib eye|crackers and cream|whiskey ginger"
META={'host':'the boss of the oil rig crew','door':('Door sign: eight hundred feet to dinner','The drillers in their orange suits from the film, over a cut through solid rock with the drill going down and a stop at every two hundred feet'),'show':("The crew's demands",'What the crew wants before they save the world, handwritten on a greasy rig report with a reply stamped against each one'),'place':('Cracker box place cards','Six little red cracker boxes on wheels with the photo in the window, and mission facts on the back'),'game':('Drill deep','A push your luck dice race to 800 feet, where a 1 hits iron, then drill bits for the food'),'whole':"The Armageddon kit laid out flat: an eight hundred feet to dinner door sign, the crew's demands, cracker box place cards, a drill deep game card and a front page invite",'inside':['A cut through the rock for the door',"The crew's list of demands",'A cracker box and mission facts for each guest','A drill deep card for the table',"The front page for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
