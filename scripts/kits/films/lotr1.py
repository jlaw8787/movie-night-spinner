"""The Lord of the Rings: The Fellowship of the Ring (2001). A birthday party in the Shire, a ring left on the mantelpiece, and a long walk.
Showpiece: the notice for Bilbo's eleventy-first birthday party. Door: the gate sign. Place: an elven leaf brooch. Game: who bears it, a ring hidden at the table. Invite: a firework wrapper."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Lord of the Rings: The Fellowship of the Ring (2001)";KEY='the-lord-of-the-rings-the-fellowship-of-the-ring-2001';PRE='lotr1'
STILLS={
 'frodo':(36,),
 'samfrodo':(10,),
 'gandalf':(39,),
 'strider':(52,),
 'legolas':(51,),
 'council':(24,),
 'cart':(37,),
 'hobbits':(77,),
 'pipe':(61,),
 'lady':(27,),
 'shire':(73,)
}
CREDIT="The Lord of the Rings: The Fellowship of the Ring (2001), New Line Cinema. Still via TMDB.";SHORT='The Fellowship of the Ring (2001). Still via TMDB.'
INK=(46,34,22);GRN=(52,84,44);LEAF=(84,120,60);GOLD=(186,146,58);RED=(150,40,30);PARCH=(238,228,200);NIGHT=(28,34,58)
S=lambda i:f'lotr1-{i}'
CAST=[dict(n='Frodo Baggins',st='frodo',crop=(0.28,0.0,0.62,1),g=1.0,job='Something in your pocket is nobody\'s business. Check it twice during dinner. Volunteer for the one job nobody else wants.'),
 dict(n='Samwise Gamgee',st='samfrodo',crop=(0.02,0.0,0.46,1),g=1.0,job='You were caught listening under a window. Overhear one thing tonight and repeat it. Never let your Frodo out of your sight.'),
 dict(n='Gandalf',st='gandalf',crop=(0.24,0.08,0.66,1),g=1.05,job='You are never late. Arrive exactly when you mean to. Light the candles. Stop one guest going down the wrong path to the bathroom.'),
 dict(n='Strider',st='strider',crop=(0.28,0.0,0.82,1),g=1.15,job='Sit in the darkest corner and say nothing for ten minutes. Then offer to show everyone the way to the kitchen.'),
 dict(n='Legolas',st='legolas',crop=(0.3,0.0,0.82,1),g=1.05,job='Notice everything first. Announce the pudding before anyone else can see it coming. Never look messy, even after the gravy.'),
 dict(n='Boromir',st='council',crop=(0.855,0.0,1.0,0.5),g=1.1,job='Explain at length why something simple is not simple. Then offer to carry it yourself. Keep looking at the salt.')]
stock=lambda k:PARCH
NAME=dict(x=520,y=330,w=600,s=112)
GSTOCK=[PARCH,(232,226,204)]
DISH=dict(x=90,y=(2160,2262),w=560,s=44)
FIELDS=dict(guest=dict(x=540,y=1270,w=720,s=110,f='felt',rot=-1,col=[46,34,22],a='m'),host=dict(x=360,y=1480,w=620,s=88),day=dict(x=360,y=1600,w=360,s=88),time=dict(x=800,y=1600,w=200,s=88))
def door(low):
    p=Page(2480,3508,(226,216,190),281,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    p.photo(S('shire'),(.0,.0,1,1),2040,1150,1240,860,-1,1.05,border=36,tapes=((-.9,-1,-30),(.9,-1,30)))
    W=p.on((120,82,46),TONER)
    if not p.low:p.block(260,1620,2220,2520,(132,92,52),30)
    p.box(260,1620,2220,2520,p.on((86,58,30),TONER),10,30)
    for y in(() if p.low else (1760,1940,2120,2300)):p.lines([(300,y+40,2180,y+46)],p.on((112,76,40),(200,200,200)),3)
    for i,t in enumerate(('NO ADMITTANCE','EXCEPT ON','PARTY BUSINESS')):p.text(1240,1820+i*250,t,'UncialAntiqua',(170,130,170)[i],p.on((246,236,210),TONER),'ms',1820)
    for i,t in enumerate(('Wipe your feet. It is a very nice floor.','Mind the hedge. Someone is usually in it.','If a wizard is late, he is not. He meant to be.')):p.text(1240,2740+i*120,t,'IMFell',78,INK,'ms',2240)
    p.lines([(380,3080,2100,3080)],GOLD,5)
    p.text(1240,3230,'THE FELLOWSHIP OF THE RING TONIGHT, WITH DINNER','UncialAntiqua',74,GRN,'ms',2200)
    p.hand(1240,3410,'all are welcome. even the sackville-bagginses',size=96,col=p.on(BIRO,BIRO),rot=-1.5,seed=8,a='m',w=2000);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(236,226,196),283,low,tex='Paper006',amt=.85);p.CREDIT=CREDIT
    p.box(140,140,2340,3360,p.on(GRN,TONER),8,6);p.box(170,170,2310,3330,GOLD,3,4)
    p.text(1240,360,'A Party','UncialAntiqua',220,GRN,'ms',2000)
    p.text(1240,500,'OF SPECIAL MAGNIFICENCE','UncialAntiqua',70,INK,'ms',2000)
    p.para(1240,600,['Mr Bilbo Baggins of Bag End, Hobbiton, on the occasion','of his eleventy-first birthday, invites the whole of','the Shire to the party field, under the party tree.'],'IMFell',66,1900,INK,1.35,'m')
    L=[('There will be','food, a great deal of it, and more after that'),('There will be','music, dancing, and a pavilion if it rains'),('There will be','fireworks, by Gandalf the Grey'),('There will be','a speech. Mr Baggins says it will be short')]
    y=980
    for a,b in L:
        p.text(380,y,a,'Tangerine',110,RED,'ls');p.text(830,y,b,'IMFell',62,INK,'ls',1300);y+=150
    p.photo(S('cart'),(.0,.0,1,1),880,500,760,1860,-3,1.08,border=24,tapes=((0,-1,90),))
    p.photo(S('pipe'),(.0,.0,1,1),880,500,1700,1900,3,1.1,border=24,tapes=((0,-1,80),))
    p.text(1240,2290,'Please note','Tangerine',120,RED,'ms')
    for i,t in enumerate(('The firework cart is not to be climbed on, looked into or borrowed from.','The Sackville-Bagginses will be seated at the far end of the field.','Gifts will be given by the birthday hobbit, not to him. It is the custom.')):p.text(1240,2400+i*100,t,'IMFell',58,INK,'ms',1950)
    p.hand(330,2830,'the speech was short. so was he, after.',size=96,col=BIRO,rot=-2,seed=3,w=1800)
    p.hand(330,2990,'one big firework missing. merry and pippin say nothing.',size=90,col=BIRO,rot=1,seed=5,w=1900)
    p.hand(330,3150,'a ring was left on the mantelpiece. not ours.',size=90,col=PENCIL,rot=-1,seed=9,w=1800)
    p.stamp('BAG END',1980,3120,8,80,GRN);return p.out('show-black' if low else 'show')
def leaf(d,w,h):
    P=[];n=60
    for i in range(n+1):t=i/n;P.append((w/2+(w/2)*np.sin(np.pi*t)**.75*(1+.06*np.sin(2*np.pi*t)),h*t))
    for i in range(n,-1,-1):t=i/n;P.append((w/2-(w/2)*np.sin(np.pi*t)**.75*(1-.06*np.sin(2*np.pi*t)),h*t))
    d.polygon(P,fill=255)
def front(p,k,c):
    if not p.low:p.block(30,30,CW-30,F-30,(222,214,186),16)
    p.box(30,30,CW-30,F-30,p.on(GRN,TONER),4,16)
    L=lambda d,w,h:leaf(d,w,h)
    p.cut(S(c['st']),c['crop'],300,450,250,300,L,-22,c['g'],credit=False,shadow=.3)
    p.draw(lambda d:[d.polygon(leafpts(250,300,300,450,-22),outline=255,width=10)],p.on(LEAF,TONER))
    p.draw(lambda d:[d.ellipse((150,40,200,90),outline=255,width=8),d.line((200,66,300,88),fill=255,width=8)],p.on((150,150,140),TONER))
    p.text(520,130,'A GUEST OF THE FELLOWSHIP','UncialAntiqua',38,GRN,'ls',600)
    p.lines([(520,360,CW-80,360)],INK,3)
    p.text(520,420,c['n'],'IMFell',40,INK,'ls',600);p.text(520,470,'one of six. no more will be admitted.','IMFell',28,INK,'ls',600)
def leafpts(cx,cy,w,h,rot):
    P=[];n=60;a=np.radians(-rot)
    for s in(1,-1):
        for i in(range(n+1) if s==1 else range(n,-1,-1)):t=i/n;P.append((s*(w/2)*np.sin(np.pi*t)**.75,h*t-h/2))
    return [(cx+x*np.cos(a)-y*np.sin(a),cy+x*np.sin(a)+y*np.cos(a)) for x,y in P]
def back(p,k,c):
    p.draw(lambda d:d.polygon(leafpts(CW-110,120,90,150,30),fill=255),LEAF)
    p.text(60,120,'Your part in this','Tangerine',96,GRN,'ls');p.text(60,190,c['n'].upper(),'UncialAntiqua',48,RED,'ls',900)
    p.lines([(60,220,CW-60,220)],GOLD,4)
    job(p,c,60,282,1060,50,'IMFell');p.text(60,505,'Second breakfast is not a course tonight. Ask anyway.','IMFell',32,GRN,'ls',1060)
T=['Look over your shoulder at the door, for no reason.','Put your hand in your pocket whenever someone says ring.','Refuse to pass one thing, then pass it after a pause.','Go quiet whenever jewellery comes up.','Ask, very casually, if anyone has seen your pocket.','Offer to hold something for someone. Hold it too long.']
def card(p,n):
    c1=(GRN,RED)[n];B=p.on(c1,TONER)
    p.draw(lambda d:[d.ellipse((90,110,250,270),outline=255,width=22)],p.on(GOLD,TONER))
    p.text(290,220,'Who Bears It?','UncialAntiqua',112,c1,'ls',1280);p.text(290,290,'A RING IS HIDDEN SOMEWHERE AT THIS TABLE','UncialAntiqua',32,INK,'ls',1280)
    p.para(90,370,'Before the starter, the host slips a ring, or a coin, to one guest in secret. That guest is the bearer and must do one tell from the list below in every course. Anyone else may do a tell too, to throw people off. At the end of each course, write who you think has it.','IMFell',42,1480,INK)
    y=770;p.text(90,y,'THE TELLS','UncialAntiqua',44,c1,'ls')
    for i,t in enumerate(T):p.text(90,y+80+i*72,str(i+1)+'.  '+t,'IMFell',42,INK,'ls',1480)
    y=1330
    for i,h in enumerate(('After the starter','After the main','After pudding')):
        p.text(90,y+i*150,h,'Tangerine',84,c1,'ls');p.lines([(560,y+i*150+10,1360,y+i*150+10)],INK,3);p.box(1420,y+i*150-60,1500,y+i*150+20,INK,3)
    p.text(1460,y-100,'RIGHT?','UncialAntiqua',24,INK,'ms')
    p.para(90,1830,'A point for every right guess. The bearer gets two points if nobody got it by pudding. The bearer then puts the ring on the table and walks away from it, if they can.','IMFell',40,1480,INK)
    p.lines([(90,2030,1570,2030)],GOLD,5)
    p.text(90,2090,'MUSHROOMS, OUT OF FIVE','UncialAntiqua',38,c1,'ls',900)
    for i in(0,1):
        for q in range(5):
            x=900+q*130;y=DISH['y'][i]-20
            if p.low:p.draw(lambda d,x=x,y=y:[d.chord((x-44,y-40,x+44,y+30),180,360,outline=255,width=5),d.rectangle((x-14,y-5,x+14,y+34),outline=255,width=5)],TONER)
            else:p.draw(lambda d,x=x,y=y:[d.pieslice((x-44,y-40,x+44,y+30),180,360,fill=255),d.rectangle((x-14,y-6,x+14,y+34),fill=255)],(170,120,80))
IST=['frodo','cart','hobbits','pipe','lady','council'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.1,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.05,1.05,1.1,1.0,1.15]
INT=['wipe your feet','there may be fireworks','bring a cloak','come hungry. hobbit hungry','elves are always welcome','no rings at the table, please']
def invite(k):
    p=Page(IW,IH,NIGHT,340+k,tex='Paper006',amt=.5);p.CREDIT=SHORT
    for i in range(70):
        r=np.random.default_rng(k*100+i);x,y,s=r.uniform(0,IW),r.uniform(0,IH),r.uniform(2,6);p.draw(lambda d,x=x,y=y,s=s:d.ellipse((x-s,y-s,x+s,y+s),fill=255),(220,210,170),.7)
    p.block(170,120,910,1860,(236,226,196),10)
    p.block(170,120,910,250,(160,42,34),10);p.block(170,1730,910,1860,(160,42,34),10)
    p.draw(lambda d:[d.line((260+x,140,200+x,230),fill=255,width=10) for x in range(0,700,70)],(214,170,70),.8)
    p.draw(lambda d:[d.line((260+x,1750,200+x,1840),fill=255,width=10) for x in range(0,700,70)],(214,170,70),.8)
    p.text(540,360,'A Firework','UncialAntiqua',86,(40,60,120),'ms',700);p.text(540,420,'LIGHT AT ARM\'S LENGTH. STAND WELL BACK FROM THE TENTS.','IMFell',26,INK,'ms',700)
    p.photo(S(IST[k]),ICR[k],640,400,540,680,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=14)
    p.text(540,1000,'Dinner and a film, at a party of special magnificence.','IMFell',34,INK,'ms',700)
    p.text(540,1100,'FOR','UncialAntiqua',34,INK,'ms');p.lines([(220,1290,860,1290)],INK,3)
    p.text(540,1380,'COMING AS '+CAST[k]['n'].upper(),'UncialAntiqua',40,(160,42,34),'ms',700)
    for y,s in((1480,'HOST'),(1600,'WHEN')):p.text(220,y,s,'UncialAntiqua',30,INK,'ls');p.lines([(350,y+16,870,y+16)],INK,3)
    p.hand(540,1690,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,700,'m');return p
TABLE=(52,40,28);ORDER='mushroom|crackling|seed|fry|shortbread|pork'
META={'host':'the birthday hobbit','door':('Door sign: no admittance except on party business','The gate sign at Bag End: no admittance except on party business. The Fellowship of the Ring tonight.'),'show':("The notice for Bilbo's eleventy-first birthday party","Bilbo Baggins invites the Shire to his eleventy-first birthday: food, fireworks by Gandalf and a short speech"),'place':('Elven leaf place cards with a secret job','Six elven leaf brooch cards with a photo on the front and a secret job on the back'),'game':('Who bears it','A ring is hidden at the table. Spot the bearer by their tells, then mushrooms for the food'),'whole':'The Fellowship of the Ring kit laid out flat: the party business door sign, the birthday party notice, elven leaf place cards, a hidden ring game and a firework wrapper invite','inside':['A party business sign for the door',"The notice for Bilbo's eleventy-first birthday party",'An elven leaf card and a secret job for each guest','A hidden ring card for every two guests','A firework wrapper invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
