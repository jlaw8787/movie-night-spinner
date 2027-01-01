"""City Slickers (1991). Three city friends sign up for a two week cattle drive and find more than they bargained for on the trail.
Showpiece: Mitch's charcoal lesson on how to tape a show while watching another one, four hours in. Door: one thing, burnt into leather. Place: a cattle ear tag. Game: best day, worst day, guess whose story it is. Invite: the brochure for the drive, with a rope round it."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="City Slickers (1991)";KEY='city-slickers-1991';PRE='sl'
STILLS={'mitch':(10,),'curly':(9,),'friends':(1,),'camp':(7,)
}
CREDIT="City Slickers (1991), Castle Rock Entertainment. Still via TMDB.";SHORT='City Slickers (1991). Still via TMDB.'
INK=(36,26,18);BLUE=(40,78,128);RUST=(176,78,38);SAND=(232,196,140);CREAM=(246,238,222);DARK=(44,30,20)
S=lambda i:f'sl-{i}'
BAG=(200,164,116);COAL=(40,32,28);HIDE=(152,94,52);TAGS=((250,206,60),(240,130,50),(120,190,120),(120,180,226),(244,150,170),(250,206,60));SKY=(120,184,214)
stock=lambda k:((214,188,150),(120,84,56),(196,176,150),(150,112,78),(226,206,176),(134,98,68))[k]
NAME=dict(x=650,y=300,w=450,s=118)
FIELDS=dict(guest=dict(x=540,y=1290,w=860,s=138,f='felt',rot=-1,col=[36,26,18],a='m'),host=dict(x=430,y=1454,w=540,s=96,col=[26,48,142]),day=dict(x=430,y=1574,w=330,s=96,col=[26,48,142]),time=dict(x=800,y=1574,w=190,s=96,col=[26,48,142]))
CAST=[dict(n='Mitch',st='mitch',f=(.5,.47,.84),job='You are not sure what you want from life yet. Ask the table what their best day ever was.'),
 dict(n='Curly',st='curly',f=(.42,.3,.6),job='You are the tough old trail boss. Say very little, then hold up one finger and say something wise about the food.'),
 dict(n='Phil',st='friends',f=(.24,.27,.54),job='You still do not get how the TV works. Ask somebody to explain the remote, then ask them again.'),
 dict(n='Ed',st='friends',f=(.8,.42,.5),job='You love a challenge. Dare someone to try the hottest dish on the table.'),
 dict(n='Norman',st='camp',f=(.776,.865,.27),fi=(.81,.83,.34),job='You are the calf everybody loves. Look hungry until somebody shares, then follow them about.'),
 dict(n='The Chuckwagon',st='camp',f=(.74,.2,.38),job='You feed the whole drive. Round up the plates between courses and ring for the next one.')]
GSTOCK=[CREAM,(240,230,212)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def shoe(p,x,y,s=1.):
    """a little horseshoe, for scores"""
    p.draw(lambda d:d.arc((x-20*s,y-24*s,x+20*s,y+22*s),150,390,fill=255,width=int(7*s)),INK,1.)
def card(p,n):
    c1=(RUST,BLUE)[n];c2=(BLUE,RUST)[n]
    p.text(90,240,'Best day, worst day','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'GUESS WHOSE STORY IT IS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone writes their best day ever and their worst day ever on two scraps of paper, no names. Drop them all in a hat. The trail boss pulls one out and reads it aloud. Everyone guesses whose day it was. One point for each right guess. Owner gets a point for each person they fooled.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SCORES','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Trail hand '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(150,140,126),2)
    p.text(90,1450,'BEST STORY OF THE NIGHT','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'HORSESHOES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,148,130),2)
        for q in range(5):shoe(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score washes the camp pots.','BarlowCondensed-Medium',42,INK,'ls',1480)
def burn(p,x,y,t,font,size,w,a='ms'):
    """letters pressed in with a hot iron"""
    size=shrink(t,font,size,w)
    if not p.low:
        g=ft(font,size);p.draw(lambda d:d.text((x,y),t,font=g,fill=255,anchor=a,stroke_width=16),(70,34,14),.55,16);p.draw(lambda d:d.text((x+5,y+7),t,font=g,fill=255,anchor=a,stroke_width=5),(224,170,116),.35,3)
    p.text(x,y,t,font,size,(38,18,8),a);return size
def door(low):
    p=Page(2480,3508,(250,250,250) if low else HIDE,5801,low,tex='Paper006',amt=2.4);p.CREDIT=CREDIT
    if not low:
        n=noise(3508,2480,9,4);c=noise(3508,2480,300,5);p.C*=np.clip(1+.045*n+.07*c-.05*(n>1.6),.6,1.3)[...,None]
        yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);d=np.minimum.reduce([xx,yy,2480-xx,3508-yy]);p.C*=(1-.4*np.exp(-d/90))[...,None]
    ST=[(90,y,90,y+62) for y in range(110,3400,104)]+[(2390,y,2390,y+62) for y in range(110,3400,104)]+[(x,90,x+62,90) for x in range(110,2370,104)]+[(x,3418,x+62,3418) for x in range(110,2370,104)]
    if not low:p.lines([(a+4,b+6,c+4,d+6) for a,b,c,d in ST],(70,38,18),16)
    p.lines(ST,p.on((240,214,164)),12)
    burn(p,1240,560,'ONE THING.','Rye',390,2080)
    p.photo(S('curly'),(.12,0,1,1),1900,1230,1240,1330,-1.2,1.05,border=30,tapes=())
    for x,y in((262,660),(2246,696),(236,1968),(2218,2006)):
        p.cut_dot(x,y,30,(196,150,70),(80,46,20),6)
    burn(p,1240,2420,'DINNER.','Rye',470,2000)
    burn(p,1240,2660,'Work out the rest after dessert.','Rye',130,1960)
    P=ring(1240,3010,190,190,125,415);
    for w,c,o,s in((74,(70,34,14),.55,14),(46,(38,18,8),.95,1)):
        if not low or w==46:p.draw(lambda d:d.line(P,fill=255,width=w,joint='curve'),c,o,s)
    burn(p,560,3060,'CITY SLICKERS','Rye',110,760);burn(p,1920,3060,'TONIGHT','Rye',110,700);burn(p,1240,3370,'WIPE YOUR BOOTS','Rye',84,900)
    return p.out('door-black' if low else 'door')
def cow(p,x,y,s,seed,col=COAL):
    Q=lambda L:[(x+a*s,y+b*s) for a,b in L]
    sketch(p,Q([(-90,-40),(-20,-48),(60,-44),(92,-58),(104,-84),(134,-80),(160,-46),(152,-28),(122,-30),(104,-8),(96,22),(-84,24),(-96,-6)]),col,6,seed,True,2)
    for a in(-76,-56,66,84):sketch(p,Q([(a,22),(a-2,74)]),col,6,seed+int(a),False,1.5)
    sketch(p,Q([(-92,-34),(-114,-8),(-110,30)]),col,5,seed+3);sketch(p,Q([(108,-82),(100,-104)]),col,5,seed+4);sketch(p,Q([(126,-82),(134,-104)]),col,5,seed+5)
    p.draw(lambda d:(d.ellipse((x-50*s,y-34*s,x-6*s,y-6*s),fill=255),d.ellipse((x+22*s,y-20*s,x+54*s,y+8*s),fill=255),d.ellipse((x+128*s,y-62*s,x+136*s,y-54*s),fill=255)),col,.8,1.4)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else BAG,5803,low,tex='Paper006',amt=1.5,folds=(1160,2330));p.CREDIT=CREDIT
    H=lambda x,y,t,z,seed,w=None,a='l',col=COAL,rot=0:p.hand(x,y,t,'PermanentMarker',z,col if not low else TONER,rot,seed,w,a)
    if not low:
        for x in(60,2420):p.draw(lambda d:d.line((x,0,x,3508),fill=255,width=5),(150,112,70),.6,2)
        for i,(x,y,w,h) in enumerate(((2100,300,600,420),(300,2100,500,600),(1700,3200,900,400))):smudge(p,x,y,w,h,(60,46,36),i+4,.26)
    H(150,250,'How to tape a show',190,1,2180);H(150,440,'while you watch a different show',150,2,2180)
    H(150,560,'for Phil. drawn on the lunch bag, with a burnt stick',84,3,1900,col=RUST)
    # the TV
    for q in([(230,760),(1010,752),(1018,1290),(224,1300)],[(290,820),(820,814),(824,1236),(286,1242)]):sketch(p,q,COAL,11,q[0][0],True,4)
    for y in(880,980):sketch(p,ring(915,y,34),COAL,8,y)
    sketch(p,[(480,752),(360,620)],COAL,8,7);sketch(p,[(500,752),(660,610)],COAL,8,8)
    H(555,1010,'THE GAME',96,9,480,'m');H(555,1130,'you watch this',66,10,480,'m',RUST);H(610,1390,'THE TV',90,11,None,'m')
    # the recorder
    for q in([(1430,960),(2280,950),(2286,1270),(1424,1280)],[(1500,1020),(1920,1014),(1922,1110),(1498,1116)]):sketch(p,q,COAL,11,q[0][0]+1,True,4)
    H(2090,1110,'12:00',110,12,280,'m',(170,30,24));H(1710,1206,'THE MOVIE',72,13,520,'m');H(1860,1390,'THE MACHINE',90,14,None,'m');H(1860,890,'it tapes this. you do NOT watch this',74,15,980,'m',RUST)
    sketch(p,[(1018,1160),(1130,1220),(1250,1080),(1424,1130)],COAL,9,16);H(1222,1010,'?',150,17,None,'m',(170,30,24))
    p.lines([(150,1470,2330,1462)],COAL,7)
    for i,(h,a,b) in enumerate((('HOUR 1','You do not need the TV on to tape.','Phil: then how do I see it?'),('HOUR 2','To see it, you need the TV.','Phil: you just said I do not.'),('HOUR 3','Forget the TV. There is no TV.','Phil: somebody took my TV?'),('HOUR 4','Ed has stopped talking to us.','Phil: how do you do the clock?'))):
        y=1600+i*230;H(150,y,h,100,20+i,340,col=RUST);H(560,y,a,96,30+i,1110);H(560,y+94,b,82,40+i,1080,col=(70,56,44))
        if i<3:p.hand(500,y,'x','PermanentMarker',90,(170,30,24) if not low else TONER,0,50+i)
    p.photo(S('friends'),(0,0,1,1),620,420,2020,1860,2.4,1.04,border=26,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    H(2020,2190,'hour 2. still friends',70,60,600,'m')
    p.block(150,2560,2330,2760,COAL,16,.92);p.hand(1240,2700,'"The cows can tape something by now!"','PermanentMarker',130,p.on((244,226,190)),-.4,61,2060,'m')
    for i in range(6):cow(p,330+i*365,3040+(-1)**i*14,1.15,70+i)
    for i,t in enumerate(('gets it','gets it','gets it','gets it','gets it','has a video shop')):H(330+i*365,3220,t,62,80+i,330,'m',RUST)
    H(1240,3400,'if this makes sense to you, you do the dishes',84,90,2000,'m')
    return p.out('show-black' if low else 'show')
def tagshape(x0,y0,x1,y1):
    c=(y0+y1)/2;return [(x0+30,c-96)]+ring(x0+60,c,60,66,230,130,16)[::-1][:0]+[(x0,c-60),(x0,c+60),(x0+30,c+96),(x0+110,c+110),(x0+190,y1-20),(x0+240,y1),(x1-40,y1),(x1-10,y1-12),(x1,y1-40),(x1,y0+40),(x1-10,y0+12),(x1-40,y0),(x0+240,y0),(x0+190,y0+20),(x0+110,c-110)]
def front(p,k,c):
    T=TAGS[k];G=tagshape(30,46,1140,488)
    if not p.low:
        h=noise(F,CW,5,k+3);p.C*=(1+.05*h)[...,None];p.draw(lambda d:d.polygon([(a+8,b+12) for a,b in G],fill=255),(30,18,10),.4,9)
    wipe(p,30,46,1140,488);poly(p,G,T,1.,7,tuple(int(v*.62) for v in T) if not p.low else INK)
    p.cut_dot(104,267,40,(60,46,36) if not p.low else WHITE,INK,6);p.cut_dot(104,267,20,(196,190,180) if not p.low else WHITE,INK,4)
    p.cut(S(c['st']),face(c['f'],1.),370,370,410,267,lambda d,w,h:d.rounded_rectangle((0,0,w,h),40,fill=255),0,c.get('g',1.06));p.box(225,82,595,452,INK,5,20)
    p.text(640,150,'HERD NO. '+str(39+k),'Bevan',62,INK,'ls',470);p.block(630,176,1110,336,WHITE,14,1.);p.box(630,176,1110,336,INK,5,14)
    p.text(640,412,c['n'],'Bevan',62,INK,'ls',470);p.text(640,462,SHORT,'CourierPrime-Regular',14,INK,'ls')
def back(p,k,c):
    T=TAGS[k];p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,130,T,0,1.,5);p.text(60,94,'Your one thing','Rye',78,INK,'ls',640);p.text(CW-60,90,c['n'],'BarlowCondensed-Bold',48,INK,'rs',400);job(p,c,60,166,1060,58,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Trail secret. Tell nobody, not even the cows.','BarlowCondensed-Medium',46,p.on(RUST),'ls',1060)
def rope(p,x0,y0,x1,y1,w=30):
    L=[(x,y0) for x in range(x0,x1,19)]+[(x1,y) for y in range(y0,y1,19)]+[(x,y1) for x in range(x1,x0,-19)]+[(x0,y) for y in range(y1,y0,-19)]
    p.draw(lambda d:d.rounded_rectangle((x0-w//2,y0-w//2,x1+w//2,y1+w//2),20,outline=255,width=w),(206,164,98),1.)
    p.draw(lambda d:[d.line((x-9,y+11,x+9,y-11),fill=255,width=6) for x,y in L],(122,82,40),.9)
    p.draw(lambda d:d.rounded_rectangle((x0-w//2,y0-w//2,x1+w//2,y1+w//2),20,outline=255,width=4),(110,72,34),.8)
def invite(k):
    p=Page(IW,IH,CREAM,5840+k,tex='Paper006',amt=.8);p.CREDIT=SHORT;c=CAST[k]
    p.block(0,0,IW,330,RUST,0,1.);p.text(540,150,'TWO WEEKS','Rye',150,CREAM,'ms',900);p.text(540,272,'DRIVING REAL COWS','Rye',96,SAND,'ms',900)
    p.bleed(S(c['st']),face(c.get('fi',c['f']),940/690),70,360,940,690,c.get('g',1.06))
    rope(p,70,360,1010,1050);p.text(540,1150,'NO EXPERIENCE NEEDED. OBVIOUSLY','Bevan',44,RUST,'ms',900)
    p.lines([(110,1316,970,1316)],INK,4)
    for y,s in((1450,'TRAIL BOSS'),(1570,'SADDLE UP')):p.text(90,y,s,'Bevan',42,INK,'ls',310);p.lines([(420,y+22,990,y+22)],INK,3)
    p.lines([(70,1640,1010,1640),(70,1652,1010,1652)],RUST,4)
    p.text(540,1748,'City Slickers, after dinner','Rye',74,INK,'ms',920)
    p.text(540,1830,'Sore backsides, birthing cows and Curly:','BarlowCondensed-Medium',46,INK,'ms',920);p.text(540,1884,'none of that was in the brochure.','BarlowCondensed-Medium',46,INK,'ms',920);return p
TABLE=(50,34,22);ORDER="brisket rolls|cornbread|bagel bites|chilli|rib eye|s'mores|coffee"
META={'host':'the cook on a two week cattle drive holiday','door':('Door sign: one thing','Curly and Mitch from the film on stitched leather, with one thing, dinner, burnt in by a hot iron'),'show':("Mitch's TV lesson",'How to tape a show while you watch a different one, drawn for Phil on a lunch bag with a burnt stick. Hour four, and the cows have it sorted'),'place':('Ear tag place cards','Six bright cattle ear tags with the photo and a herd number, and your one thing for the night on the back'),'game':('Best day, worst day','Write your best and worst day on scraps, then guess whose story is whose, then horseshoes for the food'),'whole':"The City Slickers kit laid out flat: a burnt leather door sign, Mitch's TV lesson, ear tag place cards, a best day worst day game card and a cattle drive brochure invite",'inside':['A burnt leather sign for the door',"Mitch's TV lesson for Phil",'An ear tag and a trail secret for each guest','A best day, worst day card for the table',"A cattle drive brochure for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
