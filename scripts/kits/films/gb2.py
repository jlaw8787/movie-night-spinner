"""Ghostbusters II (1989). Five years on, a river of pink slime runs under New York, it reacts to bad moods, and a painted tyrant in a museum wants Dana's baby.
Showpiece: Egon's slime lab report, mood readings and all. Door: a museum notice, gallery closed for restoration. Place: a jar of slime with the photo inside. Game: good vibes only, say something nice before the slime rises. Invite: a ferry ticket to Liberty Island."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Ghostbusters II (1989)";KEY='ghostbusters-ii-1989';PRE='g2'
STILLS={
 'peter':(18,),
 'dana':(37,),
 'egon':(45,),
 'winston':(17,),
 'louis':(16,),
 'vigo':(24,),
 'ray':(22,),
 'statue':(10,),
 'lab':(9,),
 'car':(8,)
}
CREDIT="Ghostbusters II (1989), Columbia Pictures. Still via TMDB.";SHORT='Ghostbusters II (1989). Still via TMDB.'
INK=(28,26,34);PINK=(236,84,150);DPINK=(170,40,100);SLIME=(250,150,196);CREAM=(248,244,234);GREY=(214,214,210);GOLD=(196,156,70);DRED=(130,30,30);GRN=(120,200,90)
S=lambda i:f'g2-{i}'
CAST=[dict(n='Peter Venkman',st='peter',crop=(0.05,0.0,0.55,1.0),g=1.1,job='You charm your way through everything. Flirt shamelessly with the dessert, then claim you were only being polite.'),
 dict(n='Dana Barrett',st='dana',crop=(0.0,0.0,0.48,1.0),g=1.1,job='You have had a strange week. Whenever anyone tells a spooky story, raise one eyebrow and ask if they have tried turning it off and on.'),
 dict(n='Egon Spengler',st='egon',crop=(0.15,0.0,0.6,1.0),g=1.1,job='You measure everything. Ask someone to rate the mood at the table out of ten every hour, and write it down.'),
 dict(n='Winston Zeddemore',st='winston',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You are the steady one. When things get loud, say something calm and reasonable, then pass the bread.'),
 dict(n='Louis Tully',st='louis',crop=(0.25,0.05,0.62,1.0),g=1.15,job='You are the lawyer tonight, and also the accountant. Offer free advice to anyone who mentions money, whether they want it or not.'),
 dict(n='Vigo',st='vigo',crop=(0.1,0.0,0.9,1.0),g=1.15,job='You are the painting on the wall. Stare at people across the table very seriously, then smile the moment they notice.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(246,240,242)]
DISH=dict(x=110,y=(1920,2010),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=560,w=760,s=110,f='felt',rot=-1,col=[28,26,34],a='m'),host=dict(x=330,y=1520,w=560,s=70),day=dict(x=330,y=1630,w=320,s=70),time=dict(x=790,y=1630,w=200,s=70))
def drop(p,x,y,s=1.):
    """a drop of pink slime, for scores"""
    P=[(x,y-40*s),(x+22*s,y-6*s),(x+26*s,y+14*s),(x+12*s,y+30*s),(x-12*s,y+30*s),(x-26*s,y+14*s),(x-22*s,y-6*s)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),SLIME,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=3),p.on(DPINK,TONER))
def ooze(p,y,amp=60,seed=1):
    """a pink slime edge along the top"""
    if p.low:return
    r=np.random.default_rng(seed);xs=np.arange(0,p.W+40,40);ys=y+amp*np.abs(np.sin(xs/170+seed))+r.uniform(0,30,len(xs))
    P=[(0,0)]+list(zip(xs,ys))+[(p.W,0)];p.draw(lambda d:d.polygon(P,fill=255),PINK,.9)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,220,208),1301,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    ooze(p,220,120,2)
    p.box(200,480,2280,3300,p.on(GOLD,TONER),10,0);p.box(240,520,2240,3260,p.on(GOLD,TONER),3,0)
    p.text(1240,700,'MANHATTAN MUSEUM OF ART','PlayfairSC-Black',100,p.on(INK,TONER),'ms',1900)
    p.text(1240,880,'GALLERY CLOSED FOR RESTORATION','Oswald',90,p.on(DRED,TONER),'ms',1900,wt=600)
    p.photo(S('ray'),(.0,.0,1,1),1500,1130,1240,1640,-1,1.05,border=26,tapes=((-.9,-1,-26),(.9,-1,26)))
    for i,t in enumerate(('Please do not touch the paintings.','Do not make eye contact with the paintings.','Good moods only past this door.','Dinner in the main hall. Ghostbusters II after.')):p.text(1240,2440+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    p.text(1240,3140,'The management thanks you for staying cheerful.','PlayfairSC-Black',60,p.on(DPINK,TONER),'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (238,240,236),1303,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.text(140,260,'LAB REPORT','Oswald',190,INK,'ls',1500,wt=600);p.text(2340,250,'SAMPLE: PINK','CourierPrime-Bold',70,DPINK,'rs',800)
    p.text(140,370,'Psychomagnotheric slime. Reacts to how people feel.','BarlowCondensed-Medium',72,INK,'ls',2200)
    p.photo(S('lab'),(.0,.0,1,1),1000,560,1780,780,3,1.05,border=20,tapes=((0,-1,-4),))
    T=[('Shouting at it','grows, fast'),('Singing to it','calms down'),('Toaster, playing music','dances'),('Bad joke','grows a little'),('Good joke','glows'),('Compliment','shrinks back')]
    p.text(140,600,'TEST','Oswald',60,DPINK,'ls',600,wt=600);p.text(800,600,'RESULT','Oswald',60,DPINK,'ls',600,wt=600)
    for i,(a,b) in enumerate(T):y=720+i*130;p.text(140,y,a,'CourierPrime-Regular',62,INK,'ls',640);p.text(800,y,b,'CourierPrime-Bold',62,INK,'ls',500);p.lines([(140,y+30,1260,y+30)],(190,190,190),2)
    p.text(140,1640,'MOOD READINGS AT THE TABLE','Oswald',80,INK,'ls',1500,wt=600)
    x0,y0,x1,y1=200,1720,2280,2700;p.box(x0,y0,x1,y1,INK,4,0)
    for i in range(1,5):p.lines([(x0,y0+i*196,x1,y0+i*196)],(200,200,200),2)
    P=[(x0+i*(x1-x0)/9,y1-60-v) for i,v in enumerate((60,140,320,280,520,700,640,860,900,880))]
    p.draw(lambda d:d.line(P,fill=255,width=12),p.on(PINK,TONER))
    for t,x in zip(('ARRIVE','DRINKS','STARTERS','MAIN','FILM','DESSERT'),np.linspace(x0+60,x1-160,6)):p.text(x,y1+60,t,'Oswald',44,INK,'ls',300,wt=600)
    p.hand(1240,3020,'Keep it up and nothing gets slimed. E.S.',font='GochiHand',size=96,col=BIRO,seed=3,a='m',w=2100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    J=(100,40,440,F-30)
    if not p.low:p.block(J[0]+30,J[1]-10,J[2]-30,J[1]+30,GREY,6)
    p.cut(S(c['st']),c['crop'],J[2]-J[0]-30,J[3]-J[1]-80,(J[0]+J[2])//2,(J[1]+J[3])//2+30,lambda d,w,h:d.rounded_rectangle((0,0,w,h),50,fill=255),0,c['g'])
    if not p.low:p.block(J[0]+15,F-150,J[2]-15,J[3]-12,SLIME,40,.7)
    p.box(J[0],J[1]+30,J[2],J[3],p.on((150,160,170),TONER),6,50)
    p.text(520,400,c['n'].upper(),'Oswald',42,p.on(DPINK,TONER),'ls',600,wt=600)
    p.text(520,450,'Sample, handle with good vibes','BarlowCondensed-Medium',32,INK,'ls',600)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,PINK,0)
    p.text(60,86,'Your instructions, in confidence','BarlowCondensed-Bold',48,p.on(CREAM,TONER),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(INK,TONER),'rs',360)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Stay positive. The slime is listening.','BarlowCondensed-Medium',34,p.on(DPINK,TONER),'ls',1060)
VIBE=['Cold soup','A parking ticket','Monday mornings','A wet sock','Traffic on a bridge','A haunted painting','The last slice taken','A slow lift','Rain on your birthday','An overdue library book','A toaster that burns everything','A film with no ending']
def card(p,n):
    c1=(DPINK,INK)[n];c2=(INK,DPINK)[n]
    p.text(90,250,'Good vibes only','Oswald',150,c1,'ls',1480,wt=600)
    p.text(90,360,'FOR THE WHOLE TABLE. KEEP THE SLIME DOWN','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,430,'Take turns. The person on your left picks a line and reads it out. You have ten seconds to say something nice about it. Manage it and the table cheers. Freeze, frown or complain, and you shade a drop in your slime jar. First to fill five drops loses. Fewest drops picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(VIBE):
        x=90+(i%2)*740;y=830+(i//2)*110;p.text(x,y,f'{i+1}.','Oswald',44,c1,'ls',wt=600);p.text(x+80,y,t,'BarlowCondensed-Medium',46,INK,'ls',620)
    p.text(90,1560,'SLIME JARS','Oswald',40,c1,'ls',600,wt=600)
    for j in range(6):
        x=150+j*240;p.box(x-70,1600,x+70,1760,INK,4,20)
        for q in range(5):p.lines([(x-60,1740-q*28,x+60,1740-q*28)],(200,200,200),2)
    p.text(90,1830,'SLIME FOR THE FOOD, OUT OF FIVE. MORE IS BETTER, JUST THIS ONCE','Oswald',34,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):drop(p,960+q*130,DISH['y'][i]-8,1.)
    p.text(90,2200,'Write names under the jars. No complaining about the rules.','BarlowCondensed-Medium',40,INK,'ls',1480)
IST=['peter','dana','egon','winston','louis','vigo'];ICR=[(0,0,0.8,0.8),(0,0,0.65,0.65),(0.1,0,0.85,0.75),(0.05,0,1,0.95),(0.1,0.05,0.75,0.7),(0,0,1,1)];IG=[1.1,1.1,1.05,1.05,1.15,1.15]
def invite(k):
    p=Page(IW,IH,(220,232,226),1340+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    p.block(60,60,1020,1860,CREAM,10);p.box(60,60,1020,1860,p.on((60,110,90),TONER),5,10)
    p.lines([(x,1180,x+14,1180) for x in range(80,1000,28)],(120,120,120),3)
    p.text(540,190,'LIBERTY ISLAND FERRY','Oswald',64,(60,110,90),'ms',900,wt=600)
    p.text(540,270,'ONE WAY. NEW YEAR\'S EVE SAILING','Oswald',38,INK,'ms',900,wt=500)
    p.text(120,400,'PASSENGER','CourierPrime-Bold',38,INK,'ls',400);p.lines([(120,600,960,600)],INK,3)
    p.text(540,700,'GHOSTBUSTERS II. DINNER AND A FILM','Oswald',40,DPINK,'ms',900,wt=600)
    p.photo(S(IST[k]),ICR[k],660,360,540,950,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1290,'STUB. BOARDING AS '+CAST[k]['n'].upper(),'Oswald',34,INK,'ms',900,wt=600)
    for y,s in((1520,'HOST'),(1630,'WHEN')):p.text(120,y,s,'CourierPrime-Bold',38,INK,'ls',200);p.lines([(330,y+14,960,y+14)],INK,3)
    p.text(540,1780,'Good moods only on board.','BarlowCondensed-Medium',40,INK,'ms',900)
    return p
TABLE=(90,40,70);ORDER="goulash|hot dogs|bagel|slime|crumpets|jell|lemonade"
META={'host':'the one keeping everyone cheerful','door':('Door sign: gallery closed for restoration','A museum notice: gallery closed for restoration, please do not make eye contact with the paintings, good moods only. Ghostbusters II tonight.'),'show':("Egon's slime lab report","A lab report on the pink slime: what makes it grow and what calms it down, and a chart of the table's mood through the night"),'place':('Slime jar place cards with instructions','Six jars of pink slime with the photo inside and instructions in confidence on the back'),'game':('Good vibes only','Ten seconds to say something nice about something awful, or shade a drop in your slime jar, then slime for the food'),'whole':'The Ghostbusters II kit laid out flat: a museum restoration door sign, the slime lab report, slime jar place cards, a good vibes only game card and a Liberty Island ferry ticket invite','inside':['A museum restoration notice for the door',"Egon's slime lab report",'A slime jar and secret instructions for each guest','A good vibes only card for the table','A ferry ticket invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
