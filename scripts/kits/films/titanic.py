"""Titanic (1997). Dinner upstairs, the party downstairs, and a door with room for two.
Showpiece: the last dinner menu, water stained. Door: third class, dinner below. Place: luggage tags. Game: draw them like one of your French girls. Invite: a wireless telegram."""
import sys;sys.path.insert(0,'.')
from kit import *
import os,shutil
if os.path.isdir('full') and not os.path.exists('full/titanic-suite.jpg'):shutil.copy(os.path.join(os.path.dirname(os.path.realpath(__file__)),'extra','titanic-suite.jpg'),'full/titanic-suite.jpg')  # Josh's own frame of Rose in the suite, not in the TMDB set
SRC='Titanic (1997)';KEY='titanic-1997';PRE='titanic'
STILLS={
 'sketch':(77,),
 'sketchtable':(54,),
 'jack':(93,),
 'rose':(14,),
 'cal':(46,),
 'fab':(108,),
 'ruth':(74,),
 'ship':(13,),
 'bow':(124,),
 'dine':(45,),
 'party':(136,),
 'stairs':(7,),
 'tux':(23,),
 'boats':(121,)
}
CREDIT='Titanic (1997), Paramount Pictures and 20th Century Fox. Still via TMDB.';SHORT='Titanic (1997). Still via TMDB.'
NAVY=(22,40,72);INK=(34,30,28);RD=(156,32,34);GOLD=(170,128,60);CREAM=(246,238,218);TAG=(232,212,170);SEPIA=(120,82,44)
S=lambda i:f'titanic-{i}'
CAST=[dict(n='Jack Dawson',st='jack',crop=(0.2,0.0,0.75,1),g=1.05,cl='THIRD CLASS',job='You won your seat in a card game. Tell everyone you are the luckiest person here. Draw something on a napkin.'),
 dict(n='Rose DeWitt Bukater',st='rose',crop=(0.0,0.0,0.75,1),g=1.05,cl='FIRST CLASS',job='You are bored of polite talk. Sneak off to the noisiest end of the table for one course, then come back.'),
 dict(n='Cal Hockley',st='cal',crop=(0.24,0.0,0.52,0.42),g=1.1,cl='FIRST CLASS',job='You have bought something very expensive. Mention it twice. Keep checking your coat pocket.'),
 dict(n='Fabrizio',st='fab',crop=(0.6,0.55,1,1),g=1.05,cl='THIRD CLASS',job='You are going to America! Say so whenever there is a quiet moment. Cheer for every course.'),
 dict(n='Ruth DeWitt Bukater',st='ruth',crop=(0.0,0.25,0.24,0.8),g=1.1,cl='FIRST CLASS',job='You are terribly worried about appearances. Straighten one guest\'s collar. Disapprove of the dancing.'),
 dict(n='The Necklace',st='cal',crop=(0.42,0.6,0.74,0.95),g=1.15,cl='IN THE SAFE',job='You are worth more than the ship. Disappear from one pocket and turn up in another before dessert.')]
stock=lambda k:CREAM
NAME=dict(x=150,y=356,w=520,s=118)
GSTOCK=[CREAM,(240,232,214)]
DISH=dict(x=90,y=(2136,2240),w=640,s=44)
FIELDS=dict(guest=dict(x=230,y=740,w=760,s=120,f='felt',rot=.4,col=[30,28,30]),host=dict(x=250,y=1520,w=740,s=96),day=dict(x=250,y=1640,w=440,s=96),time=dict(x=790,y=1640,w=200,s=96))
def stains(p,seed,n=7,box=(0,0,2480,3508),k=1.):
    r=np.random.default_rng(seed)
    for i in range(n):
        x,y=r.uniform(box[0],box[2]),r.uniform(box[1],box[3]);R=r.uniform(90,320)*k
        p.draw(lambda d:d.ellipse((x-R,y-R*.9,x+R,y+R*.9),outline=255,width=int(r.uniform(5,12))),SEPIA,.22 if not p.low else .12,3.5)
        p.draw(lambda d:d.ellipse((x-R*.9,y-R*.8,x+R*.9,y+R*.8),fill=255),SEPIA,.05 if not p.low else .03,30)
def door(low):
    p=Page(2480,3508,CREAM,101,low);p.CREDIT=CREDIT
    p.block(0,0,2480,520,NAVY,low=0)
    if p.low:p.lines([(0,520,2480,520)],TONER,10)
    p.text(1240,250,'THIRD CLASS','PlayfairSC-Black',230,p.on(CREAM),'ms',2200);p.text(1240,420,'PASSENGERS ONLY. FIRST CLASS VERY WELCOME','IMFell',78,p.on((220,196,140)),'ms',2200)
    p.bleed(S('party'),(.0,.0,1,1),0,520,2480,1440,1.08)
    p.text(1240,2240,'DINNER BELOW','PlayfairSC-Black',250,NAVY,'ms',2240);p.lines([(240,2320,2240,2320)],GOLD,6)
    for i,t in enumerate(('Mind the stairs on the way down.','Dancing on the table is allowed. So is a little spitting off the back.','Lifebelts under the bed. Coats on the hook.')):p.text(1240,2470+i*120,t,'IMFell',78,INK,'ms',2160)
    p.text(1240,2920,'TITANIC TONIGHT, WITH DINNER','PlayfairSC-Black',110,RD,'ms',2200)
    p.hand(1240,3180,'come as you are, you look fine',size=170,col=BIRO,rot=-2,seed=4,a='m',w=2000);p.hand(1240,3360,'no need to bring a door',size=130,col=BIRO,rot=1,seed=8,a='m',w=1600);return p.out('door-black' if low else 'door')
MENU=['Hors d\'Oeuvre Variés','Oysters','Consommé Olga','Cream of Barley','Poached Salmon, Mousseline Sauce, Cucumber','Filet Mignons Lili','Sauté of Chicken, Lyonnaise','Lamb, Mint Sauce','Roast Duckling, Apple Sauce','Sirloin of Beef, Château Potatoes','Punch Romaine','Roast Squab and Cress','Cold Asparagus Vinaigrette','Pâté de Foie Gras','Waldorf Pudding','Peaches in Chartreuse Jelly','Chocolate and Vanilla Éclairs','French Ice Cream']
def show(low):
    p=Page(2480,3508,(244,236,212),103,low,folds=(1754,),amt=.75);p.CREDIT=CREDIT
    if not low:                                     # the sea got to the bottom of it
        g=np.clip((np.arange(3508)[:,None]-2700-90*noise(1,2480,260,4)[0][None]-30*noise(1,2480,40,5)[0][None])/260,0,1);p.C*=(1-.16*g)[...,None]*np.array([.94,.97,1.0],np.float32)
        e=np.exp(-((np.arange(3508)[:,None]-2700-90*noise(1,2480,260,4)[0][None]-30*noise(1,2480,40,5)[0][None])/8)**2);p.C*=(1-.18*e)[...,None]
    stains(p,7,6,(200,200,2300,2600))
    p.box(110,110,2370,3398,GOLD,8);p.box(140,140,2340,3368,GOLD,3)
    p.text(1240,330,'R.M.S. TITANIC','PlayfairSC-Black',170,NAVY,'ms',1900);p.text(1240,440,'April 14, 1912','IMFell',84,INK,'ms');p.text(1240,580,'Dinner','CinzelDecorative',130,GOLD,'ms')
    p.lines([(900,630,1580,630)],GOLD,4)
    for i,m in enumerate(MENU):
        y=740+i*112;p.text(1240,y,m,'IMFell',66,INK,'ms',1500)
        if i in(1,3,5,9,13):p.text(1240,y+56,'~','IMFell',50,GOLD,'ms')
    p.hand(1790,1000,'start from the',size=86,col=PENCIL,rot=-5,seed=3,w=470);p.hand(1800,1090,'outside, work in',size=86,col=PENCIL,rot=-5,seed=2,w=470);p.hand(200,1900,'J.D. ate',size=96,col=PENCIL,rot=4,seed=5,w=440);p.hand(210,1995,'everything',size=96,col=PENCIL,rot=4,seed=9,w=440)
    p.hand(1780,2520,'ice. we had',size=92,col=PENCIL,rot=-3,seed=6,w=500);p.hand(1800,2610,'plenty',size=92,col=PENCIL,rot=-3,seed=7,w=500);p.strike([(860,2668),(1620,2650)],RD,6)
    p.photo(S('tux'),(.1,.0,.9,1),640,420,560,2960,-3.5,1.1,border=26,tapes=((0,-1,90),))
    p.text(1240,2900,'A la Carte','CinzelDecorative',70,GOLD,'ls');p.para(1240,2960,'Ask your steward. The band will play until it is all gone.','IMFell',56,980)
    p.text(2330,3330,'please excuse the damp','IMFell',40,SEPIA,'rs');return p.out('show-black' if low else 'show')
def front(p,k,c):
    def tag(d,w=CW,h=F):d.polygon([(70,20),(w-20,20),(w-20,h-20),(70,h-20),(20,h-80),(20,80)],fill=255)
    if not p.low:p.draw(tag,TAG,1.,.6)
    p.draw(lambda d:d.polygon([(70,20),(CW-20,20),(CW-20,F-20),(70,F-20),(20,F-80),(20,80)],outline=255,width=5),SEPIA)
    p.draw(lambda d:[d.ellipse((60,F//2-36,132,F//2+36),outline=255,width=10)],GOLD if not p.low else TONER)
    p.text(150,90,'PASSENGER','PlayfairSC-Black',48,NAVY,'ls');p.text(150,140,c['cl'],'IMFell',38,RD,'ls',520)
    p.text(150,236,c['n'],'IMFell',66,INK,'ls',520);p.lines([(150,376,690,376)],SEPIA,3);p.text(150,450,'NOT WANTED ON THE VOYAGE. WANTED AT DINNER','IMFell',26,SEPIA,'ls',540)
    p.photo(S(c['st']),c['crop'],330,370,930,272,(2.5,-2,1.8,-2.4,2,-1.6)[k],c['g'],border=20,tapes=((0,-1,90),))
def back(p,k,c):
    p.box(30,30,CW-30,F-30,SEPIA,4);p.text(64,120,"Tonight you're",'IMFell',48,INK,'ls');p.text(CW-64,122,c['n'],'PlayfairSC-Black',62,RD,'rs',640)
    job(p,c,64,168,1050,50,'IMFell');p.text(64,500,'Keep this one out of the water.','IMFell',34,NAVY,'ls')
MO=[('Somebody wins a ticket at cards','a playing card'),('Arms out at the front of the ship','a pair of wings'),('Somebody spits over the side','a puddle'),('A blue stone on a necklace','a necklace'),('A hand slides down a steamy window','a handprint'),
    ('An iceberg','an iceberg, anywhere'),('The band keeps playing','a violin'),('Somebody blows a whistle','a whistle'),('A door floats','a door'),('Somebody is king of the world','a crown')]
def buoy(p,x,y,r=40):
    p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=int(r*.42)),(236,232,224) if not p.low else (250,250,250),1.)
    if not p.low:p.draw(lambda d:[d.arc((x-r+8,y-r+8,x+r-8,y+r-8),a,a+40,fill=255,width=int(r*.42)) for a in(20,110,200,290)],RD,.95)
    p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=4),d.ellipse((x-r*.58,y-r*.58,x+r*.58,y+r*.58),outline=255,width=4)],INK)
def card(p,n):
    c1=(NAVY,RD)[n]
    p.text(90,170,'Draw them like one of','IMFell',96,c1,'ls',1480);p.text(90,290,'your French girls','PlayfairSC-Black',118,c1,'ls',1480)
    p.para(90,360,'Draw the guest opposite you, as nicely as you can. Each time one of these happens, add the thing to your drawing. Pencils only.','IMFell',42,1480)
    if not p.low:p.block(90,520,1110,1260,(250,247,238),6,low=0)
    p.box(90,520,1110,1260,SEPIA,4,6);p.text(1090,1240,'sketched aboard, April 1912','IMFell',30,SEPIA,'rs')
    keep=p.CREDIT;p.CREDIT='Titanic (1997). Paramount, Fox. Still via TMDB.'
    p.photo(S('sketch'),(.0,.0,1,1),430,300,1350,690,2.5,1.1,border=18,tapes=((0,-1,80),))
    p.CREDIT='Titanic (1997). Paramount, Fox.'
    p.photo('titanic-suite',(.2,.0,1,1),430,300,1350,1050,-2,1.05,border=18);p.CREDIT=keep
    for i,(a,b) in enumerate(MO):
        x=90+i//5*760;y=1340+i%5*104;p.box(x,y-30,x+44,y+14,INK,4);p.text(x+64,y-8,a,'IMFell',38,INK,'ls',660);p.text(x+64,y+34,'add '+b,'IMFell',32,c1,'ls',660)
    p.text(90,1910,'At the end, everybody votes. Best drawing picks the next film.','IMFell',46,c1,'ls',1480);p.text(90,1966,'Worst drawing has to keep it. Framed.','IMFell',40,INK,'ls',1480)
    p.lines([(90,2010,1570,2010)],GOLD,5)
    for i in(0,1):
        for q in range(5):buoy(p,820+q*116,DISH['y'][i]-16,40)
    p.text(90,2310,'HOW WELL DID THE FOOD STAY AFLOAT?','PlayfairSC-Black',40,INK,'ls',1480)
IST=['bow','stairs','dine','party','ship','fab'];ICR=[(.1,.0,.9,1),(.0,.0,1,.95),(.0,.0,1,1),(.0,.0,1,1),(.05,.15,.95,.85),(.0,.0,1,1)];IG=[1.05,1.05,1.05,1.05,1.1,1.05]
INT=['wear something to fly in','dress for the staircase','first class, if you can bluff it','bring dancing shoes','bring a warm coat','bring your best English']
def invite(k):
    p=Page(IW,IH,(240,232,208),160+k);p.CREDIT=SHORT
    p.box(40,40,IW-40,IH-40,SEPIA,4);p.text(540,140,'WIRELESS TELEGRAM','PlayfairSC-Black',74,NAVY,'ms',940);p.text(540,200,'RECEIVED AT SEA, NOT FAR FROM ANYWHERE','SpecialElite',28,SEPIA,'ms',940)
    p.photo(S(IST[k]),ICR[k],860,340,540,425,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=20)
    p.stamp('RECEIVED',860,1290,-8,52,RD)
    p.text(80,740,'TO','SpecialElite',52,INK,'ls');p.lines([(220,762,1000,762)],INK,3)
    for i,t in enumerate(('DINNER AND A FILM ABOARD STOP','FIRST CLASS FOOD STOP','THIRD CLASS PARTY AFTER STOP','DRESS FOR BOTH STOP')):p.text(80,880+i*92,t,'SpecialElite',56,INK,'ls',920)
    p.text(80,1290,'YOU SAIL AS','SpecialElite',44,INK,'ls');p.text(80,1400,CAST[k]['n'],'PlayfairSC-Black',80,RD,'ls',920)
    for y,s in((1520,'FROM'),(1640,'WHEN')):p.text(80,y,s,'SpecialElite',48,INK,'ls');p.lines([(240,y+20,1000,y+20)],INK,3)
    p.hand(80,1790,INT[k],'WaitingfortheSunrise',62,PENCIL,.5,k,900);return p
TABLE=(30,46,70);ORDER='salmon|beef|duck|lamb|oyster'
META={'host':'the purser','door':('Door sign: third class, dinner below','Third class passengers only, first class very welcome. Dinner below. Titanic tonight, with dinner.'),'show':('The last dinner menu, water stained','The first class dinner menu for April 14, 1912, water stained at the bottom, with pencil notes in the margins'),'place':('Luggage tag place cards with a secret job','Six luggage tags to cut and fold, a photo on the front and a secret job on the back'),'game':('Draw them like one of your French girls','Draw the guest opposite, add a thing for each moment you spot, then vote and score the food in lifebuoys'),'whole':'The Titanic kit laid out flat: the third class door sign, the water stained dinner menu, luggage tags, a drawing game and a wireless telegram invite','inside':['A third class sign for the door, dinner below','The last first class dinner menu, water stained','A luggage tag and a secret job for each guest','A drawing game card each','A wireless telegram invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
