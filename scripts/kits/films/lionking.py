"""The Lion King (1994). A young lion prince flees his kingdom after his father's death, grows up on bugs with a meerkat and a warthog, and comes home to claim it.
Showpiece: Timon and Pumbaa's bug menu. Door: Pride Rock at sunrise. Place: a rock ledge with the photo as the rising sun. Game: knockout quiz, last one standing. Invite: a royal birth announcement."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Lion King (1994)";KEY='the-lion-king-1994';PRE='lk'
STILLS={
 'simba':(18,),
 'mufasa':(23,),
 'scar':(39,),
 'timon':(37,),
 'pumbaa':(34,),
 'rafiki':(41,),
 'present':(8,),
 'gather':(11,),
 'log':(22,),
 'elephant':(29,),
 'bugs':(33,),
 'walk':(36,),
 'ledge':(19,),
 'nala':(20,)
}
CREDIT="The Lion King (1994), Walt Disney Pictures. Still via TMDB.";SHORT='The Lion King (1994). Still via TMDB.'
INK=(44,26,18);SUN=(242,156,40);DUSK=(190,70,36);SAND=(236,204,140);EARTH=(118,72,42);ROCK=(150,120,104);LEAF=(74,128,56);DLEAF=(40,84,40);CREAM=(250,242,222);SKY=(246,196,120);GOLD=(206,150,50)
S=lambda i:f'lk-{i}'
CAST=[dict(n='Simba',st='simba',crop=(0.22,0.36,0.48,0.82),g=1.0,job='You are the prince and you want to be king tonight. Tell the host how you would run dinner. Then run off before anyone asks you to do the dishes.'),
 dict(n='Mufasa',st='mufasa',crop=(0.22,0.14,0.52,0.66),g=1.0,job='You are the king and everyone listens when you speak. Point at the far end of the table and say it is all part of the kingdom. Speak slowly. Very slowly.'),
 dict(n='Scar',st='scar',crop=(0.5,0.0,0.95,0.8),g=1.0,job='You are the king\'s brother and you are not happy about it. Sigh at every toast. Tell someone, very nicely, that they should try sitting at the edge.'),
 dict(n='Timon',st='timon',crop=(0.6,0.06,0.86,0.52),g=1.0,job='You are small and you talk a lot. Offer everyone a bug from your plate. When anyone looks worried, teach them two words that mean no worries.'),
 dict(n='Pumbaa',st='pumbaa',crop=(0.1,0.0,0.6,0.88),g=1.0,job='You are a warthog with a big heart. Eat whatever is left on anyone\'s plate. Never let anyone call you a pig without a word from you.'),
 dict(n='Rafiki',st='rafiki',crop=(0.33,0.2,0.66,0.8),g=1.0,job='You are wise and a little odd. Tap someone lightly on the head with a bread roll. When they ask why, tell them it does not matter, it is in the past.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=398,w=520,s=104)
GSTOCK=[CREAM,(246,238,226)]
DISH=dict(x=340,y=(1170,1260),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1240,w=660,s=104,f='felt',rot=-1,col=[44,26,18],a='m'),host=dict(x=330,y=1450,w=560,s=76),day=dict(x=330,y=1560,w=330,s=76),time=dict(x=780,y=1560,w=200,s=76))
def grub(p,x,y,s=1.,col=(240,226,190)):
    """a fat grub, flat: a curl of round segments"""
    P=[(x+np.cos(a)*22*s,y+np.sin(a)*22*s,(7.5+i*1.1)*s) for i,a in enumerate(np.linspace(-.9*np.pi,.3*np.pi,8))]
    if not p.low:p.draw(lambda d:[d.ellipse((a-r,b-r,a+r,b+r),fill=255) for a,b,r in P],col,1.)
    p.draw(lambda d:[d.ellipse((a-r,b-r,a+r,b+r),outline=255,width=max(2,int(3*s))) for a,b,r in P],p.on((150,110,60),TONER))
    a,b,r=P[-1];p.draw(lambda d:d.ellipse((a+r*.1-2*s,b-r*.4-2*s,a+r*.1+2*s,b-r*.4+2*s),fill=255),p.on(INK,TONER))
def beetle(p,x,y,s=1.,col=(60,110,90)):
    p.lines([(x-26*s,y+dy*s,x+26*s,y+dy*s+8*s) for dy in(-12,0,12)],p.on(INK,TONER),max(3,int(4*s)))
    if not p.low:p.draw(lambda d:d.ellipse((x-16*s,y-24*s,x+16*s,y+24*s),fill=255),col,1.)
    p.draw(lambda d:[d.ellipse((x-16*s,y-24*s,x+16*s,y+24*s),outline=255,width=max(3,int(4*s))),d.line((x,y-14*s,x,y+24*s),fill=255,width=3),d.ellipse((x-9*s,y-36*s,x+9*s,y-20*s),fill=255)],p.on(INK,TONER))
def leaf(d,x,y,L,W,rot):
    a=np.radians(rot);t=np.linspace(0,1,40);up=[(L*u,W*np.sin(np.pi*u)**.8) for u in t];P=up+[(L*u,-w) for u,w in up[::-1]]
    d.polygon([(x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a)) for u,v in P],fill=255)
def door(low):
    p=Page(2480,3508,(250,226,170) if not low else (250,250,250),1001,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:
        for i,c in enumerate(((248,206,130),(244,180,96),(236,150,70))):p.block(0,2700+i*270,2480,3508,c,0)
        p.draw(lambda d:d.pieslice((640,560,1840,1760),180,360,fill=255),SUN,1.)
        for a in np.linspace(np.pi*1.05,np.pi*1.95,11):p.draw(lambda d,a=a:d.polygon([(1240+np.cos(a-.035)*680,1160+np.sin(a-.035)*680),(1240+np.cos(a)*900,1160+np.sin(a)*900),(1240+np.cos(a+.035)*680,1160+np.sin(a+.035)*680)],fill=255),(246,186,90),1.)
    p.text(1240,640,'PRIDE ROCK','CinzelDecorative',250,p.on(INK,TONER),'ms',2200)
    p.text(1240,800,'THE ROYAL DINNER. ALL ANIMALS WELCOME','BarlowCondensed-Bold',90,p.on(DUSK,TONER),'ms',2100)
    p.photo(S('present'),(.0,.0,1,1),1900,1069,1240,1640,-1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.text(1240,2460,'\u201cEverything the light touches is our kingdom.\u201d','IMFell',96,INK,'ms',2200)
    p.text(1240,2560,'MUFASA','BarlowCondensed-Bold',56,DUSK,'ms')
    for i,t in enumerate(('The shadowy place is out of bounds. So is the kitchen.','Hyenas eat out the back.','No worries at the table.')):p.text(1240,2790+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',2100)
    p.text(1240,3330,'THE LION KING TONIGHT, WITH DINNER','CinzelDecorative',100,p.on(INK,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
MENU=[('CRUNCHY',[('Beetle bites','piquant, with a very pleasant crunch','2 leaves'),('Red ants, spicy','eat them before they eat you','1 leaf'),('Crickets, two ways','hopping, then not','2 leaves')]),
 ('SLIMY',[('Grubs, plain','the house favourite','1 leaf'),('Slugs on a leaf','slow food','2 leaves'),('Worm noodles','long, very long','3 leaves')]),
 ('CREAM-FILLED',[('The little cream-filled kind','Timon\'s pick. ask nicely','3 leaves'),('Caterpillar puffs','soft centre, hairy outside','2 leaves')])]
def show(low):
    p=Page(2480,3508,DLEAF if not low else (250,250,250),1003,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    if not p.low:
        for i,(x,y,L,W,r) in enumerate(((-100,200,900,180,-20),(2580,400,900,190,200),(-80,3200,800,170,-40),(2560,3000,860,180,195),(1200,-80,700,150,100))):p.draw(lambda d,x=x,y=y,L=L,W=W,r=r:leaf(d,x,y,L,W,r),(60,108,50),1.)
    def menu(q):
        q.text(1000,170,'TIMON AND PUMBAA\'S','LuckiestGuy',96,DUSK,'ms',1800)
        q.text(1000,330,'BUG MENU','LuckiestGuy',190,LEAF,'ms',1800,sp=8)
        q.text(1000,420,'UNDER THE BIG LOG. OPEN ALL DAY. NO RESERVATIONS, NO RULES, NO WORRIES','BarlowCondensed-Bold',46,INK,'ms',1800)
        q.lines([(120,470,1880,470)],q.on(EARTH,TONER),5);q.lines([(120,484,1880,484)],q.on(EARTH,TONER),2)
        y=600
        for sec,items in MENU:
            q.text(120,y,sec,'LuckiestGuy',76,DUSK,'ls',900);q.lines([(120+width(sec,'LuckiestGuy',76)+30,y-24,1740,y-24)],q.on((200,170,120),TONER),3)
            (beetle if sec!='SLIMY' else grub)(q,1820,y-30,1.8);y+=100
            for a,b,c in items:
                q.text(150,y,a,'IMFell',66,INK,'ls',1300);q.text(1860,y,c,'BarlowCondensed-Bold',54,DUSK,'rs',300)
                q.hand(170,y+70,b,size=64,col=BIRO,seed=y,w=1300,rot=-.6);y+=170
            y+=50
        q.text(1000,y+20,'TO DRINK','LuckiestGuy',64,DUSK,'ms');q.text(1000,y+110,'Puddle water. Dew off a leaf, when in season.','IMFell',60,INK,'ms',1700)
        q.text(1000,y+250,'\u201cSlimy, yet satisfying.\u201d','IMFell',80,LEAF,'ms',1700);q.text(1000,y+330,'SIMBA, FIRST VISIT','BarlowCondensed-Bold',44,INK,'ms')
    p.slip(1240,1620,2000,2900,-1,CREAM,menu,41)
    p.photo(S('bugs'),(.0,.0,1,1),780,439,560,3200,-4,1.0,border=16,tapes=((0,-1,90),))
    p.photo(S('walk'),(.0,.0,1,1),780,439,1920,3220,3,1.0,border=16,tapes=((0,-1,80),))
    def tip(q):q.hand(30,110,'chef\'s tip: shut your eyes.',size=72,col=INK,seed=7,w=600);q.text(30,180,'TIMON','BarlowCondensed-Bold',36,INK,'ls')
    p.slip(1240,3290,660,230,-2,(250,226,120) if not low else (250,250,250),tip,43)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(30,30,CW-30,F-30,SKY,10);p.block(30,F-170,CW-30,F-30,(236,170,90),0)
    p.box(30,30,CW-30,F-30,p.on(EARTH,TONER),5,10)
    if not p.low:
        for a in np.linspace(np.pi*1.0,np.pi*2,13):p.draw(lambda d,a=a:d.line((250+np.cos(a)*200,300+np.sin(a)*200,250+np.cos(a)*260,300+np.sin(a)*260),fill=255,width=10),(250,220,150),1.)
    
    if not p.low:p.draw(lambda d:d.ellipse((60,110,440,490),fill=255),SUN,1.)
    p.draw(lambda d:d.ellipse((60,110,440,490),outline=255,width=6),p.on(DUSK,TONER))
    p.cut(S(c['st']),c['crop'],340,340,250,300,lambda d,w,h:d.ellipse((0,0,w,h),fill=255))
    R=[(380,F-30),(380,300),(470,250),(1060,215),(CW-30,250),(CW-30,F-30)]
    if not p.low:p.draw(lambda d:d.polygon(R,fill=255),(216,190,166),1.)
    p.draw(lambda d:d.line(R,fill=255,width=6),p.on(EARTH,TONER))
    p.lines([(480,282,1050,250),(560,312,900,298)],p.on((170,140,120),(150,150,150)),3)
    p.text(560,170,'PRESENTED AT PRIDE ROCK','CinzelDecorative',36,INK,'ls',560)
    p.lines([(560,425,CW-80,425)],p.on(EARTH,TONER),3)
    p.text(560,478,'AS '+c['n'].upper(),'CinzelDecorative',36,p.on(DUSK,TONER),'ls',560)
def back(p,k,c):
    p.text(60,125,'Your royal duty','CinzelDecorative',58,DUSK,'ls',700);p.text(CW-60,120,c['n'],'BarlowCondensed-Bold',44,LEAF,'rs',360)
    p.lines([(60,152,CW-60,152)],INK,4)
    job(p,c,60,230,1060,48,'IMFell');p.text(60,508,'Remember who you are. Keep it to yourself.','BarlowCondensed-Bold',34,LEAF,'ls',1060)
QZ=[[('What is the name of Simba\'s mother?','Sarabi'),('What kind of animal is Pumbaa?','A warthog'),('What does Zazu bring the king every morning?','The morning report'),('Name all three hyenas.','Shenzi, Banzai, Ed'),('Who voices grown-up Simba?','Matthew Broderick'),('Where are the cubs told never to go?','The elephant graveyard'),('Who voices Mufasa?','James Earl Jones'),('What kind of animal is Rafiki?','A mandrill'),('What do Timon and Pumbaa eat instead of meat?','Bugs'),('In what year did the film come out?','1994')],
    [('What kind of animal is Timon?','A meerkat'),('Who is Simba\'s uncle?','Scar'),('What stampedes through the gorge?','Wildebeest'),('Who voices Timon?','Nathan Lane'),('What is the name of the king\'s great rock?','Pride Rock'),('Who voices Scar?','Jeremy Irons'),('What kind of bird is Zazu?','A hornbill'),('Who finds Simba lying in the desert?','Timon and Pumbaa'),('What does Rafiki paint on his tree?','Simba'),('Where does grown-up Simba see his father?','In the clouds')]]
def card(p,n):
    c1=(DUSK,LEAF)[n]
    if not p.low:
        p.draw(lambda d:d.pieslice((530,120,1130,720),180,360,fill=255),SUN,1.)
        for a in np.linspace(np.pi*1.08,np.pi*1.92,9):p.draw(lambda d,a=a:d.line((830+np.cos(a)*330,420+np.sin(a)*330,830+np.cos(a)*420,420+np.sin(a)*420),fill=255,width=12),SUN,1.)
    else:p.draw(lambda d:d.arc((530,120,1130,720),180,360,fill=255,width=6),TONER)
    p.lines([(90,420,GW-90,420)],p.on(EARTH,TONER),6)
    p.text(830,530,'Last One Standing','CinzelDecorative',110,c1,'ms',1480)
    p.text(830,600,'A KNOCKOUT QUIZ FOR THE WHOLE TABLE','BarlowCondensed-Bold',44,INK,'ms',1480)
    p.para(90,690,'Everyone stands. The quiz master reads a question and points at someone. Get it wrong and you sit down. Last one standing is king of the table and picks the next film.','IMFell',46,1480,INK,1.3)
    R=[(90,1050),(260,990),(1560,990),(1580,1310),(90,1310)]
    
    if not p.low:p.draw(lambda d:d.polygon(R,fill=255),(230,210,190),1.)
    p.draw(lambda d:d.line(R+R[:1],fill=255,width=5),p.on(EARTH,TONER))
    p.text(130,1120,'GRUBS','LuckiestGuy',46,c1,'ls',200);p.text(130,1170,'FOR THE','BarlowCondensed-Bold',34,INK,'ls',200);p.text(130,1210,'FOOD','BarlowCondensed-Bold',34,INK,'ls',200)
    for i in(0,1):
        for q in range(5):grub(p,1030+q*112,DISH['y'][i]-16,1.25)
    y=1430
    for i,(qq,a) in enumerate(QZ[n]):
        yy=y+i*80;p.text(110,yy,str(i+1),'CinzelDecorative',44,c1,'ms');p.text(170,yy,qq,'IMFell',46,INK,'ls',1300)
        p.box(1500,yy-44,1560,yy+8,INK,3,4)
    p.text(1530,y-70,'OUT','BarlowCondensed-Bold',30,c1,'ms')
    A=[str(i+1)+' '+a for i,(_,a) in enumerate(QZ[n])]
    p.text(GW-90,2345,'Answers: '+'. '.join(A[:5])+'.','IMFell',36,(120,100,90),'la',rot=180);p.text(GW-90,2295,'. '.join(A[5:])+'.','IMFell',36,(120,100,90),'la',rot=180)
IST=['present','gather','mufasa','elephant','ledge','log'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['come at sunrise','all animals welcome','mind the cliff edge','bring an appetite','the whole pride is coming','no hyenas, please']
def invite(k):
    p=Page(IW,IH,DUSK,1020+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(80,80,1000,1840,CREAM,8);p.box(110,110,970,1810,GOLD,8,6);p.box(136,136,944,1784,GOLD,3,4)
    p.text(540,270,'A Royal Birth','CinzelDecorative',86,DUSK,'ms',780)
    p.text(540,340,'MUFASA AND SARABI PRESENT THEIR SON, SIMBA','BarlowCondensed-Bold',38,INK,'ms',780)
    p.photo(S(IST[k]),ICR[k],700,394,540,630,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,940,'The presentation dinner and a film.','IMFell',46,INK,'ms',780);p.text(540,1010,'Invited, by royal order:','IMFell',46,INK,'ms',780)
    p.lines([(200,1270,880,1270)],INK,3)
    p.text(540,1340,'ATTENDING AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',40,DUSK,'ms',780)
    for y,s in((1450,'HOST'),(1560,'WHEN')):p.text(180,y,s,'CinzelDecorative',30,INK,'ls',150);p.lines([(330,y+16,890,y+16)],INK,3)
    p.hand(540,1680,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,760,'m')
    return p
TABLE=(150,70,36);ORDER='grub|punch|maharagwe|kuku|pilau|mishkaki|fruit|mandazi'
META={'host':'the king of Pride Rock','door':('Door sign: Pride Rock at sunrise','Pride Rock at sunrise: the royal dinner, all animals welcome. The shadowy place is out of bounds, hyenas eat out the back. The Lion King tonight.'),'show':('Timon and Pumbaa\'s bug menu','The bug menu from under the big log: crunchy, slimy and cream-filled, priced in leaves, with Simba\'s verdict on his first grub'),'place':('Rock ledge place cards with a secret job','Six cards with a rock ledge and the photo as the rising sun, and a secret royal duty on the back'),'game':('Last one standing','A knockout quiz for the whole table: everyone stands, get one wrong and sit down, answers upside down. Grubs for the food'),'whole':'The Lion King kit laid out flat: the Pride Rock door sign, Timon and Pumbaa\'s bug menu, rock ledge place cards, a last one standing quiz card and a royal birth announcement invite','inside':['A Pride Rock sign for the door','Timon and Pumbaa\'s bug menu','A rock ledge and a secret job for each guest','A last one standing quiz card for every two guests','A royal birth announcement for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
