"""Lethal Weapon 2 (1989). Two mismatched police partners take on diplomats hiding behind immunity, while guarding a fast talking witness.
Showpiece: the toilet roll, with Riggs's step by step on how to get Murtaugh off the seat. Door: the house on stilts, for sale, slight lean. Place: a drive thru bag with somebody else's order in it. Game: partners. Invite: a diplomatic pass with the immunity revoked."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Lethal Weapon 2 (1989)";KEY='lethal-weapon-2-1989';PRE='lw'
STILLS={'riggs':(12,),'roger':(13,),'leo':(4,),'rika':(22,),'dog':(9,),'house':(14,),'hands':(23,)
}
CREDIT="Lethal Weapon 2 (1989), Warner Bros. Still via TMDB.";SHORT='Lethal Weapon 2 (1989). Still via TMDB.'
INK=(22,22,26);BLUE=(24,46,96);RED=(204,36,36);CREAM=(246,242,232);YEL=(250,206,40);SKY=(200,218,236)
S=lambda i:f'lw-{i}'
GSTOCK=[CREAM,(240,238,230)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def star(p,x,y,s=1.):
    """a badge star, for scores"""
    import math
    P=[]
    for i in range(10):
        r=(26 if i%2==0 else 11)*s;a=math.radians(-90+i*36);P.append((x+r*math.cos(a),y+r*math.sin(a)))
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),CREAM,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=3),INK)
WORDS=['Cheeseburger','Toilet','Surfboard','Fishing boat','Moving van','Swimming pool','Nail gun','Cupcake','Pickup truck','Golden retriever','Motorbike','Car wash','Diplomat','Shoelace','Tow truck','Hot tub']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Partners','Bevan',140,c1,'ls',1480)
    p.text(90,360,'PAIR UP. THIRTY SECONDS EACH ROUND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One partner describes words from the list without saying them, rhyming or pointing. The other guesses as many as they can in thirty seconds. One point a word. Swap jobs, then the next pair goes. Cross off each word once it is used.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(WORDS):
        x=110+(i%4)*370;y=840+(i//4)*90
        p.box(x,y-44,x+34,y-10,INK,3,4);p.text(x+50,y,t,'BarlowCondensed-Medium',44,INK,'ls',300)
    p.text(90,1450,'TEAM POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(3):p.box(90+i*480,1490,500+i*480,1600,INK,3,6)
    p.text(90,1790,'BADGE STARS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):star(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest team does the washing up, together.','BarlowCondensed-Medium',42,INK,'ls',1480)
TILE=(196,148,148);KRAFT=(202,164,112);DK=(150,112,66);NAVY=(22,38,84);MARK=(28,28,34);SOLD=(200,30,34)
stock=lambda k:((250,214,80),(226,92,60),(250,214,80),(226,92,60),(250,214,80),(226,92,60))[k]
NAME=dict(x=630,y=352,w=400,s=112)
FIELDS=dict(guest=dict(x=540,y=1206,w=760,s=116,f='felt',rot=-1,col=[22,22,26],a='m'),host=dict(x=440,y=1346,w=470,s=92,col=[26,48,142]),day=dict(x=440,y=1452,w=300,s=92,col=[26,48,142]),time=dict(x=770,y=1452,w=150,s=92,col=[26,48,142]))
CAST=[dict(n='Riggs',st='riggs',f=(.66,.4,.78),g=1.5,job='You do things your own way. Eat one course tonight in the strangest order you can, and say it is better.'),
 dict(n='Murtaugh',st='roger',f=(.33,.44,.88),g=1.5,job='You are getting too old for this. Every time someone suggests something lively, groan, then join in.'),
 dict(n='Leo',st='leo',f=(.83,.43,.42),g=1.4,job='You talk a lot. Tell the table everything you know about one topic, until someone kindly stops you.'),
 dict(n='Rika',st='rika',f=(.2,.34,.58),g=1.1,job='You are new in town. Ask everyone at the table for one local tip, and remember the best one.'),
 dict(n='The Dog',st='dog',f=(.22,.68,.5),g=1.3,job='You are loyal and always hungry. Hover near the kitchen and be the first to try every dish.'),
 dict(n='The Stilt House',st='house',f=(.55,.5,1.),job='You stand tall over everything. Keep an eye on the whole table and point out who has not had seconds.')]
def mark(p,x,y,t,z,w=None,rot=0,seed=1,a='m',col=MARK):p.hand(x,y,t,'PermanentMarker',z,col if not p.low else TONER,rot,seed,w,a)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (88,128,84),2401,low,tex='Paper006',amt=1.);p.CREDIT=CREDIT
    if not low:tone(p,(1+.07*noise(3508,2480,16,3)+.06*noise(3508,2480,300,4)).astype(np.float32))
    for x in(300,2180):
        wipe(p,x-45,0,x+45,3508);p.block(x-45,0,x+45,3508,(238,232,218),0,1.,6)
        if not low:p.block(x+18,0,x+45,3508,(196,188,170),0,1.)
    wipe(p,130,190,2350,3220);p.block(146,214,2368,3240,(40,50,36),16,.5,0);p.block(130,190,2350,3220,(250,246,234),16,1.,9);p.block(130,190,2350,760,NAVY,16,1.,7);p.block(130,700,2350,760,NAVY,0,1.,0)
    p.text(1240,540,'FOR SALE','AlfaSlabOne',360,p.on((250,246,234)),'ms',1900);p.text(1240,690,'HILLSIDE HOME. AIRY. SOME STILTS','Oswald',92,p.on((250,210,70)),'ms',1960,wt=600)
    p.photo(S('house'),(0,0,1,1),1840,1180,1240,1480,-7,1.08,border=30,tapes=((-.94,-.95,38),(.94,-.95,-52)))
    for i,(t,f,z,c) in enumerate((('SLIGHT LEAN','AlfaSlabOne',230,SOLD),('Wonderful views, most of them down.','Oswald',112,INK),('Owners left in a hurry. Truck not included.','Oswald',96,INK),('LETHAL WEAPON 2 TONIGHT, WITH DINNER','Oswald',112,NAVY))):p.text(1240,(2530,2710,2850,3040)[i],t,f,z,p.on(c),'ms',2000,wt=500 if f=='Oswald' else None)
    p.text(1240,3150,'NO PARKING FOR DIPLOMATS','Oswald',70,p.on(SOLD),'ms',1900,wt=600)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else TILE,2403,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    if not low:
        for a in range(0,3508,310):p.lines([(0,a,2480,a)],(226,196,192),9);p.lines([(0,a+8,2480,a+8)],(160,112,114),4)
        for a in range(0,2480,310):p.lines([(a,0,a,3508)],(226,196,192),9);p.lines([(a+8,0,a+8,3508)],(160,112,114),4)
    X0,X1=330,2150;Y0,Y1=430,3330;PW=(253,250,244)
    if not low:p.draw(lambda d:d.rectangle((X0+26,300,X1+40,Y1+10),fill=255),(70,34,38),.5,22)
    # the sheets, torn at the bottom
    e=np.linspace(X0,X1,70);r=np.random.default_rng(4);yb=Y1+r.normal(0,11,70)+18*np.sin(e/120);P=[(X0,Y0-40),(X1,Y0-40)]+list(zip(e,yb))[::-1];poly(p,P,PW,1.,6)
    if not low:
        yy,xx=np.mgrid[0:Y1-Y0+60,0:X1-X0].astype(np.float32);u=(xx+yy)%92;v=(xx-yy)%92;q=lambda t:np.exp(-((t-46)/5)**2);m=1-.05*np.maximum(q(u),q(v))+.03*np.maximum(np.exp(-((u-56)/5)**2),np.exp(-((v-56)/5)**2));m*=1-.10*np.exp(-xx/40)-.10*np.exp(-(X1-X0-xx)/40);m[yy>np.interp(xx[0],e-X0,yb-Y0)[None,:]-4]=1;tone(p,m,X0,Y0)
    for y in(1290,2250):p.lines([(x,y,x+24,y) for x in range(X0+8,X1-20,44)],p.on((176,164,156)),6)
    # the roll on top
    wipe(p,X0-110,90,X1+110,Y0);p.block(X0-110,214,X1+110,262,(200,196,190),20,1.,6);wipe(p,X0,110,X1,Y0);p.block(X0,110,X1,Y0,PW,0,1.,7)
    if not low:t=np.linspace(-1,1,Y0-110);tone(p,np.repeat((1.05-.34*np.abs(t+.25)**2.4)[:,None],X1-X0,1).astype(np.float32),X0,110)
    mark(p,1240,320,'DO NOT STAND UP, ROGER',150,1640,-.5,1)
    mark(p,1240,620,'We go on three.',190,1600,-1,2);mark(p,480,850,'1',230,None,0,3,'l',SOLD);mark(p,700,830,'Hold my hands.',140,1300,0,4,'l');mark(p,480,1100,'2',230,None,0,5,'l',SOLD);mark(p,700,1080,'Lean toward the tub.',140,1300,0,6,'l')
    mark(p,480,1510,'3',230,None,0,7,'l',SOLD);mark(p,700,1448,'On three, or one two',120,1300,0,8,'l');mark(p,700,1574,'three and THEN go?',120,1300,0,9,'l')
    p.photo(S('hands'),(.02,.02,1,1),900,500,1480,1985,2.,1.35,border=26,tapes=((-.9,-.95,34),(.9,-.95,-34)))
    p.hand(440,1900,'on three!','GochiHand',130,BLUE,-6,20,440,'l',bold=3);p.hand(440,2040,'(Roger)','GochiHand',96,BLUE,-6,21,360,'l',bold=2)
    mark(p,1240,2440,'If it goes off:',150,1500,-1,11);mark(p,1240,2620,'it was nice knowing you,',130,1560,-1,12);mark(p,1240,2780,'and I am having your boat.',130,1560,-1,13)
    mark(p,1240,2980,'Otherwise, dinner at seven.',124,1560,0,14,col=SOLD);p.hand(1240,3150,'Trish says wash your hands. Both of you.','GochiHand',104,BLUE,-1,23,1560,'m',bold=3)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,60,20,CW-60,F)
    if not p.low:p.block(84,42,CW-44,F,(60,40,20),0,.35)
    e=np.arange(60,CW-59,20);P=[(x,34+(i%2)*18) for i,x in enumerate(e)]+[(CW-60,F),(60,F)];poly(p,P,KRAFT,1.,6)
    if not p.low:
        xx=np.arange(CW-120,dtype=np.float32);m=np.repeat((1-.10*np.exp(-((xx-60)/7)**2)+.06*np.exp(-((xx-70)/7)**2)-.10*np.exp(-((xx-CW+180)/7)**2)+.06*np.exp(-((xx-CW+190)/7)**2))[None,:],F-60,0);m=m*(1+.035*noise(F-60,CW-120,50,k+7));tone(p,m.astype(np.float32),60,56)
    p.text(CW//2,130,'PLEASE DRIVE THRU','Bevan',66,p.on(SOLD),'ms',900)
    p.cut(S(c['st']),crop(c,400/330),400,330,326,332,lambda d,w,h:d.rounded_rectangle((0,0,w,h),12,fill=255),0,c.get('g',1.06));p.box(126,167,526,497,p.on(DK),5,12)
    p.text(826,210,'ORDER UP FOR','Oswald',46,p.on(DK,TONER),'ms',460,wt=600);p.slip(826,318,480,160,-1.2,(252,250,242),lambda q:q.box(8,8,472,152,(190,180,160),3),k+8)
    p.text(826,458,c['n'],'Bevan',56,p.on(NAVY),'ms',460);p.text(826,504,'ASKED FOR A BURGER. GOT TUNA','Oswald',33,p.on(SOLD),'ms',470,wt=600);p.text(CW-78,F-8,SHORT,'CourierPrime-Regular',12,p.on((90,60,30)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(252,250,242),0,1.,0);p.block(0,0,CW,118,SOLD,0,1.,5);p.text(60,84,'Your cover story','Bevan',62,p.on((250,214,80)),'ls',680);p.text(CW-60,82,c['n'],'Oswald',46,p.on(CREAM),'rs',380,wt=600);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'Okay, okay, okay. Tell nobody.','Bevan',42,p.on(NAVY),'ls',1060)
def invite(k):
    p=Page(IW,IH,(40,38,42),2440+k,tex='Paper006',amt=.8);p.CREDIT=SHORT;c=CAST[k]
    p.block(64,84,1040,1858,(0,0,0),30,.5);p.block(50,64,1030,1838,(234,238,226),30,1.)
    for y in range(90,1820,34):
        xx=np.linspace(70,1010,70);path(p,list(zip(xx,y+9*np.sin(xx/46+y/90))),(212,222,206),3)
    p.block(50,64,1030,330,NAVY,30,1.);p.block(50,290,1030,330,NAVY,0,1.);p.text(540,200,'DIPLOMATIC PASS','PlayfairSC-Black',104,(226,190,110),'ms',880);p.text(540,284,'THE BEARER THINKS THE RULES ARE FOR OTHERS','Oswald',40,CREAM,'ms',860,wt=500)
    p.photo(S(c['st']),crop(c,760/620,True),760,620,540,704,(1,-1,.8,-.8,1,-1)[k],c.get('g',1.06),border=18)
    p.text(120,1096,'NAME','Oswald',36,NAVY,'ls',wt=600);p.lines([(120,1232,960,1232)],INK,3)
    for y,s in((1344,'CONSUL'),(1450,'VALID')):p.text(120,y,s,'Oswald',44,NAVY,'ls',280,wt=600);p.lines([(410,y+18,960,y+18)],INK,3)
    p.text(120,1546,'IMMUNE FROM: washing up, tow trucks, small talk','Oswald',44,INK,'ls',840,wt=500)
    p.stamp('REVOKED',540,1660,-3,96,SOLD);p.text(540,1788,'Lethal Weapon 2, with dinner','PlayfairSC-Black',56,NAVY,'ms',860);return p
TABLE=(24,36,70);ORDER="fries|biltong|cheeseburger|boerewors|cupcakes|shandy"
META={'host':'the sergeant who runs the squad room','door':('Door sign: hillside home for sale','A real estate sign for the house on stilts from the film, photo hanging at a tilt. Slight lean'),'show':('The toilet roll','A long run of quilted toilet paper with marker pen instructions for getting Roger off the seat, and the two of them holding hands'),'place':('Drive thru bag place cards','Six brown paper bags from the drive thru with the photo on, and a cover story on the back'),'game':('Partners','Pairs take turns describing words for thirty seconds while their partner guesses, then badge stars for the food'),'whole':'The Lethal Weapon 2 kit laid out flat: a house for sale door sign, the toilet roll instructions, drive thru bag place cards, a partners game card and a revoked diplomatic pass invite','inside':['A for sale sign for the door','The toilet roll instructions','A drive thru bag and a secret job for each guest','A partners card for the table',"A revoked diplomatic pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
