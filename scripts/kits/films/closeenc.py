"""Close Encounters of the Third Kind (1977). After a night time encounter with a UFO, a power line worker cannot stop picturing a strange mountain, and finds his way to the place where visitors will land.
Showpiece: the survey map the numbers led to, marked up by Roy. Door: the front door, glowing. Place: the light board. Game: five notes, hum the opening of a well known tune. Invite: the evacuation notice nobody believed."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Close Encounters of the Third Kind (1977)";KEY='close-encounters-of-the-third-kind-1977';PRE='ce'
STILLS={'roy':(6,),'lacombe':(21,),'jillian':(23,),'ship':(3,),'model':(31,),'sky':(35,),'door':(13,)
}
CREDIT="Close Encounters of the Third Kind (1977), Columbia Pictures. Still via TMDB.";SHORT='Close Encounters (1977). Still via TMDB.'
INK=(18,20,30);GLOW=(240,190,80);VIOLET=(110,80,170);SKYB=(60,110,180);CREAM=(242,240,232);DARK=(10,12,26)
S=lambda i:f'ce-{i}'
TONES=((226,60,50),(244,140,40),(150,90,190),(246,212,70),(236,240,236));MAPG=(226,232,208);CONT=(160,110,60);WARN=(248,206,40)
stock=lambda k:(16,18,28)
NAME=dict(x=560,y=330,w=530,s=112)
FIELDS=dict(guest=dict(x=540,y=1160,w=880,s=132,f='felt',rot=-1,col=[20,20,20],a='m'),host=dict(x=360,y=1440,w=640,s=90),day=dict(x=360,y=1565,w=340,s=90),time=dict(x=750,y=1565,w=250,s=90))
CAST=[dict(n='Roy',st='roy',f=(.66,.42,.82),job='You cannot stop building things. Sculpt something out of your food before you eat it.'),
 dict(n='Lacombe',st='lacombe',f=(.59,.36,.66),job='You are a scientist who loves a mystery. Ask everyone what they would say to a visitor from space.'),
 dict(n='Jillian',st='jillian',f=(.43,.45,.72),fi=(.39,.45,.6),job='You know something is out there. Keep glancing at the window all dinner.'),
 dict(n='The Mothership',st='ship',f=(.5,.46,.9),job='You arrive with a big light show. Make a grand entrance when you bring out dessert.'),
 dict(n='The Mountain',st='model',f=(.55,.46,.88),job="You are always on someone's mind. Shape your mashed potato into a mountain and say it means something."),
 dict(n='The Night Sky',st='sky',f=(.78,.28,.52),job='You are full of strange lights. Hum five notes whenever someone asks you a question.')]
GSTOCK=[CREAM,(226,228,238)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def ufo(p,x,y,s=1.):
    """a little flying saucer, for scores"""
    p.draw(lambda d:d.ellipse((x-26*s,y-6*s,x+26*s,y+10*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.chord((x-12*s,y-20*s,x+12*s,y+4*s),180,360,outline=255,width=3),INK,1.)
    p.lines([(x-14*s,y+12*s,x-20*s,y+24*s),(x,y+12*s,x,y+26*s),(x+14*s,y+12*s,x+20*s,y+24*s)],INK,2)
TUNES=['Happy Birthday','Twinkle Twinkle Little Star','Row Row Row Your Boat','Ode to Joy','Old MacDonald','Auld Lang Syne','The Wedding March','Mary Had a Little Lamb','Frere Jacques','Yankee Doodle']
def card(p,n):
    c1=(VIOLET,SKYB)[n];c2=(SKYB,VIOLET)[n]
    p.text(90,240,'Five notes','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TALK TO THE TABLE IN MUSIC','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a tune below in secret. Hum only the first five notes, no words. If nobody gets it, hum five more. The first person to name the tune scores a point, and so do you. Nobody gets it after three tries, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'TUNES TO HUM','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(TUNES):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SAUCERS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,152,166),2)
        for q in range(5):ufo(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points cleans the kitchen, mash and all.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(30,10,4),4401,low,amt=.2);p.CREDIT=CREDIT
    p.bleed(S('door'),(.15,0,.55,1),0,0,2480,3508,1.12)
    lw=p.low;p.low=False;W=(255,246,214)
    q=p.C[0:760];q[:]=q*(np.linspace(.18,1,760)[:,None,None])
    p.text(1240,300,'LEAVE THE','Michroma',150,W,'ms',2000,sp=10);p.text(1240,530,'DOOR OPEN','Michroma',240,W,'ms',2200,sp=6)
    q=p.C[2840:3440];q[:]=q*(np.r_[np.linspace(1,.25,200),np.full(400,.25)][:,None,None])
    for i,c in enumerate(TONES):p.block(560+i*280,2990,800+i*280,3110,c,10,1.)
    p.text(1240,3250,'VISITORS WELCOME. MASHED POTATO PROVIDED','Oswald',96,W,'ms',2150,wt=600);p.text(1240,3385,'CLOSE ENCOUNTERS OF THE THIRD KIND TONIGHT, WITH DINNER','Oswald',74,W,'ms',2100,wt=600);p.low=lw
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else MAPG,4403,low,folds=(1170,2340));p.CREDIT=CREDIT
    x0,y0,x1,y1=130,520,2350,2560;w,h=(x1-x0)//4,(y1-y0)//4
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);cx,cy=w*.54,h*.44
    r=np.hypot((xx-cx)*1.,(yy-cy)*1.12);z=150/(1+np.exp((r-62)/9))+70*np.exp(-(r/150)**2)+30*np.exp(-((xx-60)**2+(yy-400)**2)/9000)+44*np.exp(-((xx-500)**2+(yy-430)**2)/6500)+11*noise(h,w,46,5)+4*noise(h,w,17,8)
    Z=cv2.resize(z,(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC);k=np.floor(Z/9);e=(np.abs(np.diff(k,axis=0,append=k[-1:]))+np.abs(np.diff(k,axis=1,append=k[:,-1:]))>0).astype(np.float32);m5=((k%5==0)|(np.roll(k,1,0)%5==0))
    if not low:p.paint((Z<8).astype(np.float32)*.5,(176,206,166),.8,x0,y0);p.paint((np.clip((Z-110)/70,0,1)).astype(np.float32),(214,184,140),.5,x0,y0)
    p.paint(np.clip(blur(e,1.),0,1)*(1.15+.9*m5),p.c(CONT),.95,x0,y0,False)
    riv=[(x0+20+i*46,y1-190+70*np.sin(i*.42)-i*4) for i in range(49)];riv=[q for q in riv if q[0]<x1];path(p,riv,p.on((80,140,180)),16);path(p,[(x0+260,y1),(x0+330,y1-420),(x0+520,y1-820),(x0+640,y1-1250),(x0+980,y1-1500)],p.on((190,60,50)),9,60)
    p.lines([(x,y0,x,y1) for x in range(x0+370,x1,370)]+[(x0,y,x1,y) for y in range(y0+340,y1,340)],(120,130,120),2);p.box(x0,y0,x1,y1,INK,8)
    p.text(130,250,'SURVEY MAP','Michroma',130,INK,'ls',1300);p.text(130,350,'WYOMING. ONE BIG ROCK AND NOT MUCH ELSE','Oswald',62,INK,'ls',1300,wt=600);p.text(130,450,'CONTOURS EVERY 40 FEET','CourierPrime-Bold',46,INK,'ls')
    p.block(1500,120,2350,460,DARK,14,1.);p.text(1925,235,'104 44 30','VT323',150,p.on((255,120,70)),'ms',780);p.text(1925,370,'40 36 10','VT323',150,p.on((255,120,70)),'ms',780);p.text(1925,435,'COUNTED IN PULSES. NOT A PHONE NUMBER','Oswald',34,p.on(CREAM),'ms',800,wt=600)
    X,Y=x0+int(cx*4),y0+int(cy*4);R=(200,30,34)
    p.strike([(X+430*np.cos(a),Y+400*np.sin(a)) for a in np.linspace(.2,6.9,40)],R,20)
    p.hand(X+80,y0+190,'I have this in my living room',size=140,col=R,rot=2,seed=3,w=900)
    p.hand(x0+1330,y0+1420,'same shape as the mash',size=125,col=R,rot=-2,seed=8,w=790)
    p.photo(S('model'),(0,0,1,1),1180,664,760,2900,-3,1.35,border=28,tapes=((-.9,-.97,-38),(.9,-.97,38)))
    p.photo(S('jillian'),(.2,0,1,1),800,560,1870,2820,3,1.05,border=28,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    for i,c in enumerate(TONES):
        x=1540+i*160;p.block(x,3220,x+134,3340,c,10,1.)
    p.text(1540,3420,'IF IT SINGS, SING BACK','Oswald',62,INK,'ls',780,wt=600);p.hand(170,3405,'drove through three roadblocks for this',size=112,col=BIRO,seed=4,w=1180)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    for i in range(12):
        x=34+i*94;q=TONES[(i*3+k)%5];on=(i+k)%3!=1
        p.block(x,28,x+80,84,q if on else tuple(int(v*.28) for v in q),6,1.,3)
    p.block(34,108,490,F-34,(8,9,16),10,1.,4);p.cut(S(c['st']),face(c['f'],1.09),420,370,262,310,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,1.15)
    p.text(530,166,c['n'].upper(),'Michroma',50,p.on((255,210,110)),'ls',590);p.block(530,196,1140,372,CREAM,6,1.);p.box(530,196,1140,372,INK,3,6)
    for i,q in enumerate(TONES):p.block(530+i*124,404,530+i*124+110,466,q,6,1.,4)
    p.text(CW-40,F-24,SHORT,'CourierPrime-Regular',15,p.on(CREAM),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0)
    for i,q in enumerate(TONES):p.block(60+i*70,46,60+i*70+58,104,q,6,1.,3)
    p.text(440,98,'What you saw','Michroma',42,INK,'ls',400);p.text(1120,98,c['n'],'BarlowCondensed-Bold',46,INK,'rs',260);p.lines([(60,130,1120,130)],INK,5);job(p,c,60,180,1060,60,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Classified. Tell nobody at the table.','BarlowCondensed-Medium',48,p.on(VIOLET),'ls',1060)
def invite(k):
    p=Page(IW,IH,WARN,4440+k,amt=.5);p.CREDIT=SHORT;B=(22,20,18)
    p.draw(lambda d:hazard(d,0,0,IW,76,54),B,1.);p.draw(lambda d:hazard(d,0,IH-76,IW,IH,54),B,1.)
    p.text(540,250,'EVACUATION','ArchivoBlack',150,B,'ms',960);p.text(540,340,'EVERYBODY OUT, EXCEPT FOR ONE GUEST','ArchivoBlack',50,B,'ms',960)
    p.photo(S(CAST[k]['st']),face(CAST[k].get('fi',CAST[k]['f']),1.6),900,562,540,690,0,1.12,border=16)
    p.lines([(100,1200,980,1200)],B,6);p.text(540,1300,'The gas leak is made up. Dinner is real.','BarlowCondensed-Bold',58,B,'ms',940)
    for y,s in((1440,'HOST'),(1565,'WHEN')):p.text(80,y,s,'ArchivoBlack',52,B,'ls');p.lines([(340,y+24,1000,y+24)],B,4)
    p.text(540,1700,'CLOSE ENCOUNTERS, AFTER DINNER','ArchivoBlack',50,B,'ms',940);p.text(540,1785,'If the canary is still singing, stay for dessert.','BarlowCondensed-Medium',50,B,'ms',940);return p
TABLE=(14,16,36);ORDER="five note crackers|sweetcorn fritters|mashed potato mountain|roast chicken|rock cake|saucer meringues|strawberry lemonade"
META={'host':'the man building a mountain in his living room','door':('Door sign: leave the door open','The glowing front door from the film, filling your own. Visitors welcome, mashed potato provided.'),'show':('The survey map','A contour map of the big rock with the numbers from space, marked up in red pen, with the mountain in the living room taped on'),'place':('Light board place cards','Six dark consoles with a row of coloured lights and the photo on the screen, and a secret on the back'),'game':('Five notes','Hum the first five notes of a well known tune while the table guesses, then saucers for the food'),'whole':'The Close Encounters kit laid out flat: a glowing door sign, the survey map, light board place cards, a five notes game card and an evacuation notice invite','inside':['A glowing front door for your front door','The survey map, marked up in red pen','A light board and a secret for each guest','A five notes card for the table',"An evacuation notice for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
