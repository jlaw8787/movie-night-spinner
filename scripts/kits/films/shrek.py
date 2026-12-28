"""Shrek (2001). An ogre whose swamp fills up with fairy tale creatures, evicted by Lord Farquaad, makes a deal to rescue a princess from a dragon's castle to get his swamp back.
Showpiece: Lord Farquaad's eviction notice to the fairy tale creatures. Door: the swamp's keep out board. Place: an onion cut in half, with the photo at its heart. Game: twenty questions, fairy tale characters. Invite: a scroll."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Shrek (2001)";KEY='shrek-2001';PRE='sk'
STILLS={
 'shrek':(37,),
 'donkey':(42,),
 'fiona':(50,),
 'duloc':(6,),
 'dragon':(5,),
 'outhouse':(48,),
 'door':(4,),
 'town':(14,),
 'carriage':(33,),
 'sunset':(0,),
 'moon':(31,),
 'keepout':(40,)
}
CREDIT="Shrek (2001), DreamWorks Pictures. Still via TMDB.";SHORT='Shrek (2001). Still via TMDB.'
INK=(40,32,24);SWAMP=(70,92,36);OGRE=(150,178,62);MUD=(104,76,44);WOOD=(132,96,58);PARCH=(242,228,192);RED=(156,30,32);GOLD=(196,156,60);CREAM=(250,244,226);ONION=(236,226,214);SKIN=(196,150,120)
S=lambda i:f'sk-{i}'
CAST=[dict(n='Shrek',st='shrek',crop=(0.26,0.0,0.72,0.82),g=1.0,job='You are an ogre and you would rather eat alone. Tell the table you have layers. If anyone asks what you mean, say onions, and leave it there.'),
 dict(n='Donkey',st='donkey',crop=(0.12,0.08,0.56,0.92),g=1.0,job='You talk. A lot. Ask the person next to you a question every few minutes. If it goes quiet, ask if you are there yet.'),
 dict(n='Princess Fiona',st='fiona',crop=(0.4,0.0,0.76,0.64),g=1.0,job='You are a princess with a secret you keep until sunset. Be very polite all night. Then, once, burp and say pardon me.'),
 dict(n='Lord Farquaad',st='duloc',crop=(0.37,0.38,0.56,0.74),g=1.0,job='You run a perfect kingdom and you would like a perfect dinner. Sit up as tall as you can. Order someone else to fetch the salt for you.'),
 dict(n='Dragon',st='dragon',crop=(0.56,0.16,0.86,0.86),g=1.0,job='You guard a castle and you have a soft spot for a certain donkey. Be fierce to everyone else. Bat your eyelashes at whoever talks the most.'),
 dict(n='The Swamp',st='outhouse',crop=(0.28,0.04,0.66,0.86),g=1.0,job='You are the swamp and you want your peace and quiet back. Shush anyone who gets loud. Look pleased whenever someone leaves the table.')]
stock=lambda k:CREAM
NAME=dict(x=470,y=300,w=600,s=112)
GSTOCK=[PARCH,(236,232,206)]
DISH=dict(x=300,y=(1580,1660),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1245,w=620,s=104,f='felt',rot=-1,col=[40,32,24],a='m'),host=dict(x=330,y=1450,w=560,s=74),day=dict(x=330,y=1560,w=330,s=74),time=dict(x=790,y=1560,w=200,s=74))
def plank(p,x0,y0,x1,y1,seed=1,col=WOOD,n=3):
    """a rough board: planks, grain and nails"""
    p.block(x0,y0,x1,y1,col,10)
    import random;r=random.Random(seed);h=(y1-y0)/n
    p.lines([(x0+8,y0+h*i,x1-8,y0+h*i+r.uniform(-4,4)) for i in range(1,n)],p.on((80,56,30),TONER),5)
    if not p.low:
        G=[]
        for i in range(n):
            for _ in range(5):
                y=y0+h*i+r.uniform(.2,.8)*h;a=r.uniform(x0+40,x1-400);G.append((a,y,a+r.uniform(150,500),y+r.uniform(-6,6)))
        p.lines(G,(110,78,46),3)
    p.draw(lambda d:[d.ellipse((x-9,y-9,x+9,y+9),fill=255) for x in(x0+40,x1-40) for y in(y0+h*.5+h*i for i in range(n))],p.on((60,50,40),TONER))
def onion(p,x,y,r,cut=False):
    """an onion: a bulb with a little tip, lines down it"""
    P=[(x+r*np.sin(t)*(1-.18*np.cos(t)) ,y+r*.15-r*np.cos(t)*(1.05 if np.cos(t)>0 else .8)) for t in np.linspace(0,2*np.pi,60)]
    tip=[(x-r*.16,y-r*.88),(x,y-r*1.5),(x+r*.16,y-r*.88)]
    if not p.low:p.draw(lambda d:[d.polygon(P,fill=255),d.polygon(tip,fill=255)],(214,170,110),1.)
    w=max(3,int(r*.08));p.draw(lambda d:[d.line(P+P[:1],fill=255,width=w),d.line(tip,fill=255,width=w)],p.on((120,80,40),TONER))
    p.draw(lambda d:[d.arc((x-r*k,y-r*.9,x+r*k,y+r*1.0),200,340,fill=255,width=max(2,w-1)) for k in(.35,.7)],p.on((160,110,60),TONER))
    p.draw(lambda d:d.line([(x-r*.3,y+r*.98),(x,y+r*1.12),(x+r*.3,y+r*.98)],fill=255,width=max(2,w-1)),p.on((120,80,40),TONER))
def door(low):
    p=Page(2480,3508,(54,72,34) if not low else (250,250,250),711,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    plank(p,190,170,2290,1050,3)
    p.hand(1240,560,'KEEP OUT','PermanentMarker',330,p.on(CREAM,TONER),-2,3,1900,'m')
    p.hand(1240,900,'beware ogre. dinner inside.','PermanentMarker',130,p.on((230,210,150),TONER),1,4,1900,'m')
    p.photo(S('door'),(.0,.0,1,1),1720,967,1240,1700,1.5,1.05,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Wipe your feet. It is a swamp.','Fairy tale creatures by invitation only.','Knights, please wait outside.','Onions are on the menu. Layers too.')):p.text(1240,2450+i*150,t,'Almendra-Bold',96,p.on(CREAM,TONER),'ms',2100)
    p.lines([(400,3100,2080,3100)],p.on(OGRE,TONER),5)
    p.text(1240,3300,'SHREK TONIGHT, WITH DINNER','MedievalSharp',130,p.on(OGRE,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(70,84,46) if not low else (250,250,250),713,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def notice(q):
        W,H=2160,3240
        q.box(50,50,W-50,H-50,RED,8,0);q.box(74,74,W-74,H-74,GOLD,3,0)
        q.text(W/2,250,'BY ORDER OF','IMFellSC',90,INK,'ms',1800,sp=10)
        q.text(W/2,400,'LORD FARQUAAD','IMFellSC',150,RED,'ms',1900,sp=8)
        q.lines([(300,470,W-300,470)],GOLD,4)
        q.text(W/2,700,'Notice of Eviction','UnifrakturCook',220,INK,'ms',1900)
        q.para(170,860,'To all fairy tale creatures residing in the Kingdom of Duloc. You are hereby removed from your homes, by order of His Lordship, and resettled at no cost to yourselves in a swamp, some distance away.','IMFell',62,1820,INK,1.32)
        q.text(170,1215,'TO BE RESETTLED','IMFellSC',60,RED,'ls',900,sp=4)
        L=['Three little pigs','The Big Bad Wolf','Three blind mice','Pinocchio','Seven dwarfs','Snow White, in glass','Tinker Bell','A gingerbread man','Assorted witches','Any talking donkey']
        for i,t in enumerate(L):
            c,rw=divmod(i,5);x=170+c*960;y=1335+rw*100
            q.box(x,y-48,x+48,y,INK,4,4);q.text(x+80,y-4,t,'IMFell',58,INK,'ls',820)
            if i in(0,1,3,4,6,9):q.hand(x+4,y-6,'x','CaveatBrush',90,RED,0,i)
        q.text(170,1930,'TERMS','IMFellSC',60,RED,'ls',900,sp=4)
        T=['One. Leave by sundown. Take only what you can carry.','Two. Payment on delivery. Five shillings for a possessed toy.','Three. No refunds for creatures that turn out not to talk.','Four. Duloc is to be kept clean, tidy and fairy tale free.']
        for i,t in enumerate(T):q.text(170,2040+i*90,t,'IMFell',56,INK,'ls',1820)
        q.photo(S('town'),(.0,.0,1,1),720,405,560,2730,-3,1.0,border=12,tapes=((0,-1,90),))
        q.hand(950,2600,'two unauthorised visitors,','Tangerine',120,INK,-2,8,760)
        q.hand(950,2700,'seen in the square. see to it.','Tangerine',120,INK,-2,9,760)
        q.text(1900,2860,'Signed','IMFell',48,INK,'rs')
        q.hand(1480,2980,'Lord Farquaad','PinyonScript',120,INK,-3,11,560,'m')
        q.lines([(1200,3010,1900,3010)],INK,3)
        sx,sy=W-280,2620
        q.draw(lambda d:[d.ellipse((sx-120+a,sy-115+b,sx+120+a,sy+120+b),fill=255) for a,b in((0,0),(10,-8),(-8,6))],q.on(RED,TONER))
        q.draw(lambda d:d.ellipse((sx-78,sy-78,sx+78,sy+78),outline=255,width=6),q.on((110,16,20),(250,250,250)))
        q.text(sx,sy+42,'F','UnifrakturCook',130,q.on((110,16,20),(250,250,250)),'ms')
        q.stamp('DELIVERED: SWAMP',1420,2440,-5,80,(60,90,30))
    p.slip(1240,1754,2160,3240,-.8,PARCH,notice,41)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(36,36,CW-36,F-36,SWAMP,5,12)
    cx,cy,R=235,292,180
    def shape(d,s,fill=255):
        P=[(cx+R*s*np.sin(t)*(1-.15*np.cos(t)),cy+R*.12-R*s*np.cos(t)*(1.12 if np.cos(t)>0 else .85)) for t in np.linspace(0,2*np.pi,80)];d.polygon(P,fill=fill)
    if not p.low:
        for i,s in enumerate((1,.86,.72,.58)):p.draw(lambda d,s=s:shape(d,s),((198,140,90),(250,244,238),(236,222,232),(250,244,238))[i],1.)
    p.draw(lambda d:[d.line([(cx+R*s*np.sin(t)*(1-.15*np.cos(t)),cy+R*.12-R*s*np.cos(t)*(1.12 if np.cos(t)>0 else .85)) for t in np.linspace(0,2*np.pi,80)],fill=255,width=5) for s in(1,.86,.72,.58)],p.on((150,100,60),TONER))
    p.draw(lambda d:d.line([(cx-36,cy-R*1.0),(cx,cy-R*1.32),(cx+36,cy-R*1.0)],fill=255,width=6),p.on((150,100,60),TONER))
    p.draw(lambda d:[d.line((cx+o,cy+R*.98,cx+o*1.6,cy+R*1.12),fill=255,width=4) for o in(-30,-15,0,15,30)],p.on((150,100,60),TONER))
    p.cut(S(c['st']),c['crop'],190,200,cx,cy+18,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((cx-96,cy+18-101,cx+96,cy+18+101),outline=255,width=5),p.on((150,100,60),TONER))
    p.text(470,170,'A GUEST WITH LAYERS','MedievalSharp',40,SWAMP,'ls',600)
    p.lines([(470,330,CW-80,330)],INK,3)
    p.text(470,395,c['n'].upper(),'MedievalSharp',44,RED,'ls',600)
    p.text(470,455,'Layer '+str(k+1)+' of 6. Peel with care.','IMFell',36,INK,'ls',600)
def back(p,k,c):
    p.text(60,125,'Your secret layer','UnifrakturCook',76,RED,'ls',640);p.text(CW-60,120,c['n'],'MedievalSharp',40,SWAMP,'rs',420)
    p.lines([(60,152,CW-60,152)],INK,4)
    job(p,c,60,225,1060,48,'IMFell');p.text(60,505,'Keep it to yourself. It is nobody\'s business.','Almendra-Bold',32,SWAMP,'ls',1060)
NAMES_FT=['Cinderella','Snow White','Rapunzel','Sleeping Beauty','Little Red Riding Hood','The Big Bad Wolf','Goldilocks','Jack and the beanstalk','The giant','Rumpelstiltskin','Hansel','Gretel','The Gingerbread Man','Pinocchio','Peter Pan','Tinker Bell','The Frog Prince','The Little Mermaid','The Pied Piper','Puss in Boots','The Ugly Duckling','Humpty Dumpty','Prince Charming','The Fairy Godmother']
def card(p,n):
    c1=(RED,(40,84,40))[n]
    p.box(60,60,GW-60,GH-60,c1,6,0);p.box(84,84,GW-84,GH-84,GOLD,3,0)
    p.block(130,140,330,370,c1,8);p.text(230,330,'T','UnifrakturCook',230,p.on(PARCH,TONER),'ms')
    p.text(370,250,'wenty','UnifrakturCook',150,INK,'ls',1100);p.text(370,350,'QUESTIONS. FAIRY TALE CHARACTERS, FOR TWO','IMFellSC',44,c1,'ls',1150)
    p.para(130,460,'Once upon a time there were two players. One picks a character from the list and keeps it secret. The other asks yes or no questions, up to twenty, ticking a box for each. Guess it in five or fewer for three points, ten or fewer for two, twenty for one. Not guessed? The picker takes two. Swap after each round. Highest after five rounds each picks the film.','IMFell',46,1400,INK,1.3)
    for i,t in enumerate(NAMES_FT):
        c,r=divmod(i,8);x=130+c*480;y=900+r*66
        p.draw(lambda d,x=x,y=y:star(d,x+14,y-14,16,4,.3),c1);p.text(x+44,y,t,'IMFell',42,INK,'ls',420)
    yb=1500;pts=[(130,yb),(1530,yb),(1490,yb+100),(1530,yb+200),(130,yb+200),(170,yb+100)]
    if not p.low:p.draw(lambda d:d.polygon(pts,fill=255),(250,242,220),1.)
    p.draw(lambda d:d.line(pts+pts[:1],fill=255,width=5),c1)
    p.text(GW/2,yb-24,'ONIONS FOR THE FOOD, OUT OF FIVE','IMFellSC',44,c1,'ms',1300,sp=3)
    for i in(0,1):
        for q in range(5):onion(p,1000+q*100,DISH['y'][i]-16,28)
    y0=1800;p.text(130,y0,'ROUND','IMFellSC',38,c1,'ls');p.text(1530,y0,'POINTS','IMFellSC',38,c1,'rs')
    for r in range(5):
        y=y0+70+r*84;p.text(150,y+40,str(r+1),'UnifrakturCook',56,INK,'ls')
        for q in range(20):x=250+q*52;p.box(x,y,x+40,y+40,INK,3,4)
        p.box(1400,y-6,1530,y+46,INK,4,6)
IST=['carriage','sunset','duloc','donkey','dragon','moon'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['bring an onion','come at sunset','duloc is not invited','donkey will talk the whole way','the dragon sends her love','follow the moon to the swamp']
def invite(k):
    p=Page(IW,IH,(54,72,34),740+k,tex='Paper006',amt=.4);p.CREDIT=SHORT
    def roll(y):
        if True:p.block(90,y-50,990,y+50,(214,192,140),50)
        p.lines([(130,y-20,950,y-20),(130,y+18,950,y+18)],(170,140,90),3)
    p.block(140,150,940,1770,PARCH,4);roll(150);roll(1770)
    p.text(540,330,'Hear ye','UnifrakturCook',120,RED,'ms',760)
    p.text(540,400,'YOU ARE SUMMONED TO THE SWAMP','IMFellSC',38,INK,'ms',740,sp=2)
    p.photo(S(IST[k]),ICR[k],660,371,540,650,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,910,'for dinner and a film. A note from the swamp:','IMFell',40,INK,'ms',740)
    p.text(540,1130,'This summons is for','IMFell',40,INK,'ms',740)
    p.hand(540,1010,INT[k],'Tangerine',80,(60,90,30),.5,k,720,'m')
    p.lines([(230,1270,850,1270)],INK,3)
    p.text(540,1340,'ATTENDING AS '+CAST[k]['n'].upper(),'IMFellSC',40,RED,'ms',740,sp=2)
    for y,s in((1450,'HOST'),(1560,'WHEN')):p.text(200,y,s,'IMFellSC',32,INK,'ls',140);p.lines([(330,y+16,860,y+16)],INK,3)
    p.text(540,1680,'Ogres welcome. Knights, not so much.','IMFell',40,INK,'ms',740)
    return p
TABLE=(56,78,36);ORDER='onion ring|bog|stew|waffle|onion dip|chicken|gingerbread'
META={'host':'the ogre who wants his swamp back','door':('Door sign: keep out, beware ogre','The swamp\'s keep out board: beware ogre, dinner inside, wipe your feet, knights please wait outside. Shrek tonight.'),'show':('Lord Farquaad\'s eviction notice','Lord Farquaad\'s notice of eviction to every fairy tale creature in Duloc: who is to be resettled in the swamp, the terms, his seal and signature'),'place':('Onion place cards with a secret job','Six onions cut in half with the photo at the heart, the guest\'s name beside it and a secret layer on the back'),'game':('Twenty questions','Twenty questions on fairy tale characters, a storybook page with five rounds of twenty boxes, then onions for the food'),'whole':'The Shrek kit laid out flat: the keep out door sign, Lord Farquaad\'s eviction notice, onion place cards, a twenty questions card and a scroll invite','inside':['A keep out board for the door','Lord Farquaad\'s eviction notice','An onion and a secret layer for each guest','A twenty questions card for every two guests','A scroll invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
