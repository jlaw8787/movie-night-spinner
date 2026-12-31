"""Superman (1978). A baby from a dying planet grows up on a Kansas farm and becomes a hero in Metropolis, hiding behind a pair of glasses at a newspaper.
Showpiece: Lex Luthor's land map of the new west coast, with Otisburg added in pen. Door: the Fortress of Solitude. Place: a crystal from the Fortress. Game: spot the change. Invite: Lois's interview notebook."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Superman (1978)";KEY='superman-1978';PRE='sp'
STILLS={'clark':(38,),'lois':(37,),'lex':(32,),'jorel':(26,),'hero':(33,),'farm':(23,),'ice':(25,),'lair':(34,),'smile':(35,)
}
CREDIT="Superman (1978), Warner Bros. Still via TMDB.";SHORT='Superman (1978). Still via TMDB.'
INK=(20,22,30);BLUE=(30,70,150);RED=(200,40,40);GOLD=(236,190,50);CREAM=(246,242,230);DARK=(18,28,60)
S=lambda i:f'sp-{i}'
BLUE=(30,70,150);RED=(204,38,36);GOLD=(240,190,50);CREAM=(248,243,228);DARK=(18,28,60);ICE=(206,228,242);LAND=(238,216,160);LEXG=(74,132,84);SEA=(150,190,214)
CAST=[dict(n='Clark',st='clark',f=(.49,.29,.54),job='You are a little clumsy and very polite. Apologise for something tiny at least three times tonight.'),
 dict(n='Lois',st='lois',f=(.54,.4,.62),job='You are a top reporter. Interview the cook about how dinner was made.'),
 dict(n='Lex',st='lex',f=(.59,.38,.72),job='You think you are the cleverest person here. Brag about a big plan you have for this year.'),
 dict(n='Jor-El',st='jorel',f=(.45,.33,.58),g=1.4,job='You are wise and serious. Give a short speech before dessert about why family matters.'),
 dict(n='The Hero',st='hero',f=(.52,.34,.68),job='You are always ready to help. Jump up first whenever something needs doing.'),
 dict(n='The Farm',st='farm',f=(.55,.62,.7),job='You are down to earth. Tell the table about the best home cooked meal you ever had.')]
stock=lambda k:(196,222,238)
NAME=dict(x=640,y=300,w=440,s=112)
FIELDS=dict(guest=dict(x=170,y=500,w=780,s=120,f='felt',rot=-1,col=[20,22,30]),host=dict(x=430,y=672,w=540,s=88),day=dict(x=430,y=784,w=320,s=88),time=dict(x=800,y=784,w=200,s=88))
GSTOCK=[CREAM,(234,236,226)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def specs(p,x,y,s=1.):
    """a little pair of glasses, for scores"""
    p.draw(lambda d:d.rounded_rectangle((x-27*s,y-10*s,x-5*s,y+10*s),5*s,outline=255,width=3),INK,1.)
    p.draw(lambda d:d.rounded_rectangle((x+5*s,y-10*s,x+27*s,y+10*s),5*s,outline=255,width=3),INK,1.)
    p.lines([(x-5*s,y-3*s,x+5*s,y-3*s)],INK,3)
CHANGES=['Take off your glasses','Roll up one sleeve','Swap a ring to another finger','Untuck your shirt','Change your hair parting','Take off a watch','Turn your collar up','Swap seats with your drink','Put your hair up','Tuck a napkin in your collar']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Spot the change','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'A NEW LOOK CAN FOOL ANYONE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Everyone takes a good look at you. Leave the room for thirty seconds and change one thing about how you look, like the ideas below. Come back in. The first person to spot the change scores a point. Nobody spots it in a minute, and you score two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'CHANGE IDEAS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CHANGES):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'GLASSES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,154,164),2)
        for q in range(5):specs(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the late shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def shard(p,x,y,w,h,rot,seed=0,a=.95):
    """an ice crystal: a long six sided spike with lit faces"""
    c,s=np.cos(np.radians(rot)),np.sin(np.radians(rot));T=lambda P:[(x+u*w*c-v*h*s,y+u*w*s+v*h*c) for u,v in P]
    for P,col in(([(-.5,0),(-.5,-.78),(-.12,-1),(-.12,0)],(168,206,230)),([(-.12,0),(-.12,-1),(.22,-.86),(.22,0)],(238,248,254)),([(.22,0),(.22,-.86),(.5,-.7),(.5,0)],(120,170,206))):poly(p,T(P),col,a,5,p.on((92,140,180),TONER))
def door(low):
    p=Page(2480,3508,(16,34,70),7201,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT;W=p.on(WHITE)
    p.bleed(S('ice'),(.08,0,.726,1),0,0,2480,2160,1.25,credit=False)
    r=np.random.default_rng(8)
    for x,h,w,a in((150,1500,190,-13),(2330,1560,200,14),(520,1080,170,-20),(1960,1120,170,19),(330,820,220,6),(2170,800,220,-7)):shard(p,x,2260,w,h,a)
    p.block(0,2160,2480,3508,(16,34,70),0,1.,0)
    p.text(1860,2140,CREDIT,'CourierPrime-Regular',22,(214,226,238),'rs')
    p.text(1240,2440,'FORTRESS OF','Orbitron',170,p.on(ICE),'ms',2100,wt=700);p.text(1240,2690,'SOLITUDE','Orbitron',300,W,'ms',2200,wt=800)
    p.text(1240,2900,'Except tonight. Tonight there are guests.','BarlowCondensed-Medium',128,p.on(ICE),'ms',2100);p.text(1240,3060,'Capes on the hook. Please do not touch the green one.','BarlowCondensed-Medium',104,p.on(ICE),'ms',2100)
    p.text(1240,3320,'SUPERMAN TONIGHT, WITH DINNER','Oswald',124,p.on(GOLD),'ms',2100,wt=600)
    return p.out('door-black' if low else 'door')
CA=[(42,-124.2),(42,-120),(39,-120),(35,-114.63),(34.3,-114.2),(32.72,-114.72),(32.53,-117.12)]
CO=[(32.53,-117.12),(32.85,-117.28),(33.2,-117.4),(33.6,-117.9),(33.75,-118.4),(34,-118.5),(34.05,-118.95),(34.4,-119.5),(34.45,-120.45),(35.15,-120.75),(35.65,-121.2),(36.3,-121.9),(36.6,-121.9),(36.95,-122.05),(37.5,-122.5),(37.8,-122.5),(38.3,-123.05),(38.95,-123.73),(39.75,-123.83),(40.25,-124.35),(40.45,-124.4),(41,-124.1),(42,-124.2)]
FA=[(38.95,-123.73),(38.3,-123.0),(37.7,-122.5),(36.85,-121.4),(35.9,-120.4),(35.1,-119.6),(34.8,-118.9),(34.2,-117.4),(33.4,-115.9),(32.6,-115.3)]
XY=lambda la,lo:(330+(lo+124.9)*.8*230,560+(42.2-la)*230)
def rough(P,seed,n=26,a=7):
    r=np.random.default_rng(seed);P=np.array(P,np.float32);t=np.linspace(0,len(P)-1,len(P)*n);Q=np.stack([np.interp(t,range(len(P)),P[:,i]) for i in(0,1)],1);z=np.stack([blur(r.normal(0,1,(len(Q),1)).astype(np.float32),3)[:,0] for _ in(0,1)],1);z*=a*3;z[:3]=0;z[-3:]=0;return [tuple(q) for q in Q+z]
def show(low):
    p=Page(2480,3508,SEA if not low else WHITE,7203,low,tex='Paper001',amt=.4,folds=(1170,2340));p.CREDIT=CREDIT;N=p.on(DARK)
    if not p.low:
        for i in range(60):
            y=500+i*52;x=np.linspace(0,2480,200);path(p,np.c_[x,y+7*np.sin(x/42+i)],(132,174,202),3)
    co=rough([XY(*q) for q in CO],3);fa=rough([XY(*q) for q in FA],5,26,6);east=[XY(42,-124.2),XY(42,-120),XY(39,-120),XY(35,-114.63),XY(34.3,-114.2),XY(32.72,-114.72)]
    # everything west of the fault goes in the sea, everything east is his
    gone=[q for q in co if True];desert=[(2480,XY(42,0)[1]),(2480,XY(32.4,0)[1]),(XY(0,-115.3)[0],XY(32.6,0)[1])]
    lo=[q for q in fa];top=co[-1:];north=[q for q in co if q[1]<=lo[0][1]]
    mine=lo+[(2480,lo[-1][1]),(2480,XY(42,0)[1])]+[XY(42,-124.2)]+[q for q in north[::-1]]
    poly(p,mine,LAND,1.,8,N);sunk=[q for q in co if q[1]>=lo[0][1]]+lo
    if not p.low:poly(p,sunk,(174,204,220),.9,4)
    path(p,[q for q in co if q[1]>=lo[0][1]],N,6,34);path(p,lo,p.on(RED),20)
    x,y=XY(35.6,-121.9);p.text(x-60,y+60,'THE OLD COAST','Oswald',62,N,'mm',wt=500,rot=-52,sp=6);p.text(985,1590,'THE NEW COAST','Oswald',66,p.on(RED),'mm',wt=600,rot=-49,sp=4)
    p.text(1640,950,'ALL OF THIS','ArchivoBlack',190,p.on((190,150,78)),'ms',1300);p.text(1640,1060,'is mine. desert, bought cheap','BarlowCondensed-Medium',92,N,'ms',1300)
    for x,y,t in((1180,1480,'COSTA DEL LEX'),(1700,1260,'LEX SPRINGS'),(1390,1760,'LUTHORVILLE'),(1700,2330,'MARINA DEL LEX')):p.draw(lambda d:d.polygon([(x-22,y),(x,y-46),(x+22,y)],fill=255),p.on(LEXG));p.text(x+40,y,t,'ArchivoBlack',88,p.on(LEXG),'ls',680)
    p.hand(1610,1970,'otisburg',size=190,col=BIRO,seed=7,rot=-2,w=640);p.strike([(1590,1930),(1880,1900),(2200,1926)],RED,15);p.hand(1700,2130,'Otisburg?!',font='PermanentMarker',size=130,col=RED,seed=5,rot=3,w=680)
    p.hand(2000,2590,'Teschmacher Peaks',size=120,col=(196,50,120),seed=3,w=440)
    p.block(0,0,2480,440,DARK,0,1.);p.text(130,230,'THE NEW WEST COAST','ArchivoBlack',200,p.on(WHITE),'ls',2200);p.text(134,360,'A LEX LUTHOR LAND DEVELOPMENT. EVERY BLOCK A BEACHFRONT, SOON','Oswald',74,p.on(GOLD),'ls',2200,wt=600,sp=2)
    p.photo(S('lex'),(.18,0,.96,.98),720,510,590,2770,-3,1.15,border=28,tapes=((-.86,-.96,-40),));p.slip(600,3240,900,250,1.5,CREAM,lambda q:(q.text(40,110,'LEX LUTHOR','ArchivoBlack',74,INK,'ls',820),q.text(40,196,'Greatest landlord of our time. Ask me','BarlowCondensed-Medium',60,INK,'ls',820)),5)
    p.slip(1720,3130,1330,560,-1,CREAM,lambda q:(q.text(50,110,'THE PLAN','ArchivoBlack',84,p.on(RED),'ls'),[(q.text(50,214+i*92,str(i+1),'ArchivoBlack',60,p.on(RED),'ls'),q.text(130,214+i*92,t,'BarlowCondensed-Medium',74,INK,'ls',1150)) for i,t in enumerate(('Buy the desert. Nobody else wants it.','Move the ocean a bit to the right.','Dinner on the terrace, with a view.','Keep the man in the cape busy.'))]),9)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    for x,h,w,a in((60,330,90,-9),(528,340,84,3),(150,430,90,-4)):shard(p,x,F+10,w,h,a,.9)
    M=[(.5,0),(.95,.2),(1,.62),(.62,1),(.3,.98),(0,.66),(.06,.2)];s=lambda q,cx=320:[(cx+(x-.5)*q*.96,F/2+(y-.5)*q) for x,y in M]
    poly(p,s(524),(246,252,255),1.,8,(80,130,176));p.cut(S(c['st']),face(c['f'],.96),430,452,320,F//2,lambda d,w,h:d.polygon([(x*w,y*h) for x,y in M],fill=255),0,c.get('g',1.1));p.draw(lambda d:d.line([(320+(x-.5)*430,F//2+(y-.5)*452) for x,y in M+M[:1]],fill=255,width=5,joint='curve'),p.on((80,130,176)))
    p.block(610,168,1130,344,WHITE,6,1.);p.box(610,168,1130,344,p.on((80,130,176)),5,6)
    p.text(612,126,'CRYSTAL NO. '+str(k+1),'Orbitron',46,DARK,'ls',510,wt=700);p.text(612,424,c['n'].upper(),'Orbitron',58,DARK,'ls',510,wt=800);p.text(612,486,'Plays a message when you sit down','BarlowCondensed-Medium',44,DARK,'ls',510)
def back(p,k,c):
    p.block(0,0,CW,F,(16,34,70),0,1.,0);W=p.on(WHITE);p.text(60,112,'YOUR SECRET','Orbitron',68,p.on(GOLD),'ls',700,wt=800);p.text(1120,112,c['n'],'Oswald',48,W,'rs',380,wt=600);p.lines([(60,142,1120,142)],p.on(ICE),5);job(p,c,60,182,1060,60,'BarlowCondensed-Medium',W,lead=1.24);p.text(60,500,'Glasses on. Nobody will ever know.','BarlowCondensed-Medium',48,p.on(GOLD),'ls',1060)
ASK=[('do you fly to dinner?','no, but I run late'),('who is asking?','Lois. I ask everything'),('what do you own?','ask me tomorrow'),('any advice, sir?','be good. eat well'),('do you eat?','when I am hungry'),('where are you from?','near a very big paddock')]
def invite(k):
    p=Page(IW,IH,(252,248,226),7240+k,amt=.4);p.CREDIT=SHORT;L=(150,186,220)
    p.block(0,0,IW,96,(60,64,76),0,1.)
    p.draw(lambda d:[d.ellipse((x-19,124-19,x+19,124+19),fill=255) for x in range(60,1060,80)],(60,64,76),1.);p.draw(lambda d:[d.rounded_rectangle((x-8,30,x+8,128),8,fill=255) for x in range(60,1060,80)],(196,200,208),1.)
    p.lines([(0,y,IW,y) for y in range(292,1900,112)],L,3);p.lines([(130,150,130,IH)],(230,130,130),4)
    p.hand(160,276,'Interview. Rooftop. Tonight',size=124,col=BIRO,seed=k+1,w=860);p.hand(160,388,'subject:',size=96,col=BIRO,seed=k+3)
    p.hand(160,672,'host:',size=100,col=BIRO,seed=4);p.hand(160,784,'when:',size=100,col=BIRO,seed=5)
    a,b=ASK[k];p.hand(160,948,'Q. '+a,size=106,col=BIRO,seed=k+6,w=860);p.hand(160,1060,'A. '+b,size=106,col=RED,seed=k+7,w=860)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],720/500),720,500,570,1402,(1.8,-2,1.6,-1.8,2,-1.5)[k],CAST[k].get('g',1.1),border=22)
    p.hand(580,1758,'next to '+the(CAST[k]['n']),size=112,col=BIRO,seed=k+8,a='m',w=820);p.text(580,1862,'SUPERMAN, AFTER DINNER','Oswald',58,RED,'ms',840,wt=600);return p
TABLE=(22,32,64);ORDER="corn on the cob|green jelly|fried chicken|lobster thermidor|meringues|doughnuts|iced coffee malted"
META={'host':'the busiest reporter at the paper','door':('Door sign: the Fortress of Solitude','A Fortress of Solitude sign with ice crystals over a still of the frozen north. Except tonight there are guests.'),'show':("Lex Luthor's land map","Lex Luthor's map of the new west coast with every town named after himself, and Otisburg added in pen and crossed out"),'place':('Crystal place cards','Six crystals from the Fortress with a photo inside, and a secret on the back'),'game':('Spot the change','Leave the room, change one thing about how you look, and the table spots it, then glasses for the food'),'whole':"The Superman kit laid out flat: the Fortress of Solitude door sign, Lex Luthor's land map, crystal place cards, a spot the change game card and a page from Lois's notebook",'inside':['The Fortress of Solitude for the door',"Lex Luthor's land map",'A crystal and a secret for each guest','A spot the change card for the table',"A page from Lois's notebook for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
