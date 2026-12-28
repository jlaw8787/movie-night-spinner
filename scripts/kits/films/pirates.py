"""Pirates of the Caribbean: The Curse of the Black Pearl (2003). Captain Jack Sparrow wants his ship back, Will Turner wants Elizabeth back, and Barbossa's crew want the last gold coin so they can feel anything at all.
Showpiece: the Port Royal harbourmaster's mooring notice and his ledger. Door: the door of the Faithful Bride in Tortuga. Place: an open compass with the photo in the lid. Game: Aztec gold, bluff with coins hidden in your fist. Invite: a message in a bottle."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Pirates of the Caribbean: The Curse of the Black Pearl (2003)";KEY='pirates-of-the-caribbean-the-curse-of-the-black-pearl-2003';PRE='pc'
STILLS={
 'jack':(78,),
 'will':(28,),
 'eliz':(12,),
 'barb':(37,),
 'monkey':(35,),
 'pearl':(90,),
 'arrive':(93,),
 'dock':(40,),
 'mast':(2,),
 'coin':(85,),
 'island':(92,),
 'treasure':(97,),
 'cave':(87,)
}
CREDIT="Pirates of the Caribbean: The Curse of the Black Pearl (2003), Walt Disney Pictures. Still via TMDB.";SHORT='Pirates of the Caribbean (2003). Still via TMDB.'
INK=(34,28,24);SEA=(24,56,74);NAVY=(20,30,46);PARCH=(236,220,182);RUST=(150,58,34);GOLD=(204,160,64);BRASS=(176,130,50);WOOD=(92,62,40);DWOOD=(56,38,26);BONE=(244,236,214)
S=lambda i:f'pc-{i}'
CAST=[dict(n='Captain Jack Sparrow',st='jack',crop=(0.06,0.0,0.46,0.82),g=1.05,to='the Black Pearl',job='You are a captain and you will remind people. Correct anyone who leaves out the word captain. Wander off in the middle of a sentence and come back to finish it.'),
 dict(n='Will Turner',st='will',crop=(0.2,0.02,0.52,0.6),g=1.05,to='Elizabeth Swann',job='You are a blacksmith and you are not a pirate. Say so whenever anyone looks at you. Ask the host, more than once, if anyone has seen Elizabeth.'),
 dict(n='Elizabeth Swann',st='eliz',crop=(0.22,0.0,0.68,0.66),g=1.0,to='a proper adventure',job='You grew up reading about pirates and you know the code. Say parley whenever an argument goes against you. If the rum comes out, quietly move it away from Jack.'),
 dict(n='Captain Barbossa',st='barb',crop=(0.22,0.0,0.74,0.86),g=1.25,to='the last gold coin',job='You are cursed and cannot taste a thing. Ask each guest to describe their food in detail, and sigh at every answer. Mention apples.'),
 dict(n='Jack the Monkey',st='monkey',crop=(0.46,0.34,0.84,0.9),g=1.25,to='anything shiny',job='You are a monkey named after a man nobody here likes. Borrow one shiny thing from the table and give it back at dessert. Look shocked if anyone says Jack.'),
 dict(n='The Black Pearl',st='pearl',crop=(0.14,0.28,0.66,0.86),g=1.2,to='the horizon',job='You are the fastest ship in the Caribbean, with black sails. Join every conversation late and leave before anyone can catch you. Insist that nobody believes you are real.')]
stock=lambda k:PARCH
NAME=dict(x=610,y=300,w=500,s=110)
GSTOCK=[PARCH,(232,226,206)]
DISH=dict(x=150,y=(536,618),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1170,w=640,s=104,f='felt',rot=-1,col=[34,28,24],a='m'),host=dict(x=370,y=1450,w=510,s=74),day=dict(x=370,y=1560,w=290,s=74),time=dict(x=790,y=1560,w=170,s=74))
def compass(p,cx,cy,r,ang=0,ring=True):
    """a pocket compass from above: brass ring, paper face, N E S W, a needle at ang degrees from north"""
    if ring:
        if not p.low:p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),BRASS,1.)
        p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=max(3,int(r/30))),p.on((110,78,30),TONER))
    q=r*.8
    if not p.low:p.draw(lambda d:d.ellipse((cx-q,cy-q,cx+q,cy+q),fill=255),BONE,1.)
    p.draw(lambda d:d.ellipse((cx-q,cy-q,cx+q,cy+q),outline=255,width=max(2,int(r/50))),INK)
    T=[];a=np.radians(np.arange(0,360,15))
    for t in a:k=.86 if int(round(np.degrees(t)))%90 else .74;T.append((cx+q*np.sin(t),cy-q*np.cos(t),cx+q*k*np.sin(t),cy-q*k*np.cos(t)))
    p.lines(T,INK,max(2,int(r/70)))
    if r>60:
        for t,l in zip((0,90,180,270),'NESW'):p.text(cx+q*.56*np.sin(np.radians(t)),cy-q*.56*np.cos(np.radians(t))+r*.08,l,'IMFellSC',r*.2,INK,'ms')
    t=np.radians(ang);u=(np.sin(t),-np.cos(t));v=(-u[1],u[0]);L=q*.82;W=q*.11
    A=[(cx+u[0]*L,cy+u[1]*L),(cx+v[0]*W,cy+v[1]*W),(cx-v[0]*W,cy-v[1]*W)];B=[(cx-u[0]*L,cy-u[1]*L),(cx+v[0]*W,cy+v[1]*W),(cx-v[0]*W,cy-v[1]*W)]
    p.draw(lambda d:d.polygon(A,fill=255),RUST,1.);p.draw(lambda d:d.polygon(B,fill=255),INK,1.)
    p.draw(lambda d:d.ellipse((cx-W*.6,cy-W*.6,cx+W*.6,cy+W*.6),fill=255),p.on(GOLD,TONER),1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else WOOD,1001,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    if not p.low:
        for x in range(120,2480,300):p.block(x,0,x+10,3508,DWOOD,0,.6)
    p.lines([(700,0,880,300),(1780,0,1600,300)],p.on((60,60,64),TONER),10)
    p.block(240,280,2240,1060,BONE,180,1.);p.box(270,310,2210,1030,p.on(RUST,TONER),10,160)
    p.text(1240,580,'The Faithful Bride','PirataOne',260,p.on(RUST,TONER),'ms',1800)
    p.text(1240,760,'TORTUGA. TAVERN AND LODGINGS','IMFellSC',90,INK,'ms',1700)
    p.text(1240,900,'rum served at all hours','PinyonScript',100,INK,'ms',1700)
    p.photo(S('mast'),(.0,.05,1,.95),1600,860,1240,1660,1.5,1.0,border=24,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Parley may be requested at the bar.','The pigs sleep out the back. So does Mr Gibbs.','We take gold. Not the cursed kind.')):p.text(1240,2390+i*140,t,'IMFell',94,p.on(BONE,TONER),'ms',2100)
    p.lines([(640,2830,1840,2830)],p.on(GOLD,TONER),4)
    p.text(1240,3000,'PIRATES OF THE CARIBBEAN','IMFellSC',110,p.on(GOLD,TONER),'ms',2100)
    p.text(1240,3140,'tonight, with dinner','PinyonScript',120,p.on(BONE,TONER),'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (70,48,32),1003,low,tex='Paper006',amt=.9);p.CREDIT=CREDIT
    def notice(q):
        q.box(40,40,1820,1960,INK,6,2);q.box(60,60,1800,1940,INK,2,2)
        q.text(930,250,'PORT ROYAL','IMFellSC',200,INK,'ms',1600)
        q.text(930,370,'A Notice from the Harbourmaster','IMFell',92,q.on(RUST,TONER),'ms',1600)
        q.lines([(300,420,1560,420)],INK,3);q.draw(lambda d:d.polygon([(930,404),(950,420),(930,436),(910,420)],fill=255),INK)
        y=q.para(140,520,'All vessels tying up at the King\'s dock shall pay the mooring fee, and every master shall give his name to the harbourmaster, before any person sets foot ashore.','IMFell',70,1580,INK,1.36)
        R=[('Ships of the Royal Navy','by arrangement'),('Merchant ships','two shillings'),('Fishing boats and skiffs','one shilling'),('Any boat seen to be sinking','one shilling, paid first'),('Names','required. No exceptions')]
        y+=50
        for a,b in R:
            q.text(140,y+60,a,'IMFell',68,INK,'ls',900);q.text(1720,y+60,b,'IMFellSC',62,INK,'rs',760)
            q.draw(lambda d,y=y:[d.ellipse((x-3,y+52,x+3,y+58),fill=255) for x in range(int(140+width(a,'IMFell',68)+30),int(1720-width(b,'IMFellSC',62)-30),22)],INK);y+=122
        y+=50;q.text(930,y+60,'Pirates are not welcome at this dock.','IMFell',80,q.on(RUST,TONER),'ms',1600)
        q.text(930,y+200,'By order of the Governor of Port Royal','IMFell',58,INK,'ms',1600)
        q.stamp('BY ORDER',1480,1866,-6,66,RUST,'IMFellSC',None)
    p.slip(1240,1120,1860,2000,-1,PARCH,notice,61)
    for x,y in((360,170),(2120,170),(360,2070),(2120,2070)):
        p.draw(lambda d,x=x,y=y:d.ellipse((x-22,y-22,x+22,y+22),fill=255),p.on((70,70,74),TONER),1.)
    def ledger(q):
        q.text(60,110,'HARBOUR LEDGER','IMFellSC',64,INK,'ls',800);q.text(1320,110,'Port Royal','PinyonScript',80,INK,'rs',500)
        X=[60,520,900,1320];H=['VESSEL','NAME GIVEN','PAID']
        for i,h in enumerate(H):q.text(X[i]+10,200,h,'IMFellSC',42,q.on(RUST,TONER),'ls',X[i+1]-X[i]-20)
        q.lines([(60,220,1320,220)],INK,3)
        q.draw(lambda d:[d.line((X[i],160,X[i],700),fill=255,width=2) for i in(1,2)],INK,.6)
        E=[('HMS Dauntless','the Navy','no charge'),('HMS Interceptor','the Navy','no charge'),('small boat, sinking','Smith, Mr.','three shillings'),('Black Pearl','none given','did not stop')]
        for r,e in enumerate(E):
            yy=310+r*100;q.lines([(60,yy+26,1320,yy+26)],(150,140,120),2)
            for i,t in enumerate(e):q.hand(X[i]+14,yy,t,size=58,col=BIRO,seed=r*3+i,w=X[i+1]-X[i]-24)
        q.hand(70,800,'Mr Smith\'s boat sank at the berth. Name not taken, as agreed.',size=56,col=RED,seed=40,w=1240,rot=-1)
    p.slip(900,2720,1380,900,-2,BONE,ledger,63)
    p.photo(S('arrive'),(.0,.0,1,1),660,371,2010,2500,4,1.0,border=14,tapes=((0,-1,92),))
    p.photo(S('dock'),(.0,.0,1,1),660,371,1980,3080,-3,1.0,border=14,tapes=((0,-1,86),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(28,28,CW-28,F-28,p.on(BRASS,TONER),4,10)
    cx,cy,r=236,256,182
    if not p.low:p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),BRASS,1.)
    p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=6),p.on((110,78,30),TONER))
    p.cut(S(c['st']),c['crop'],310,310,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((cx-157,cy-157,cx+157,cy+157),outline=255,width=4),p.on((90,64,24),TONER))
    if not p.low:p.block(cx+150,cy+150,cx+200,cy+200,BRASS,8,1.)
    compass(p,cx+230,cy+170,90,70+k*7)
    p.lines([(610,350,CW-70,350)],INK,3)
    p.text(610,410,c['n'].upper(),'IMFellSC',38,p.on(RUST,TONER),'ls',500)
    p.text(610,470,'Points to: '+c['to'],'IMFell',40,INK,'ls',500)
def back(p,k,c):
    p.text(60,130,'Ship\'s articles','PirataOne',84,p.on(RUST,TONER),'ls',600);p.text(CW-60,120,c['n'],'IMFellSC',36,INK,'rs',440)
    p.lines([(60,156,CW-60,156)],INK,4)
    job(p,c,60,232,1060,48,'IMFell');p.text(60,512,'Keep it secret. The code is more like guidelines.','IMFell',34,p.on(RUST,TONER),'ls',1060)
def card(p,n):
    c1=(RUST,SEA)[n]
    p.text(90,250,'Aztec Gold','PirataOne',200,c1,'ls',1100)
    p.text(96,330,'A BLUFFING GAME FOR TWO. THREE COINS EACH','IMFellSC',42,INK,'ls',1100)
    compass(p,1420,190,140,30+n*40)
    if not p.low:p.block(90,390,1570,680,(222,202,156),14,1.)
    p.box(90,390,1570,680,INK,3,14)
    for x in(90,1570):p.draw(lambda d,x=x:d.ellipse((x-32,380,x+32,690),outline=255,width=4),INK)
    p.text(150,456,'COMPASSES FOR THE FOOD, OUT OF FIVE','IMFellSC',40,c1,'ls',1380)
    for i in(0,1):
        for q in range(5):compass(p,940+q*120,DISH['y'][i]-14,40,0)
    p.para(90,780,'Each of you takes three coins, real ones or buttons, and hides none, some or all of them in one closed fist. Take turns to guess how many coins are in both fists together, and no guessing a number already called. Open your hands. Guess right and you win the round, and play the next one with one coin fewer. Nobody right? Go again. First to win with no coins left keeps the gold and picks the film.','IMFell',46,1480,INK,1.32)
    y0=1250;X=[90,290,640,990,1300,1570];H=['ROUND','MY GUESS','THEIR GUESS','COINS SHOWN','WON']
    for i,h in enumerate(H):p.text((X[i]+X[i+1])/2,y0,h,'IMFellSC',38,c1,'ms',X[i+1]-X[i]-20)
    p.lines([(90,y0+24,1570,y0+24)],INK,4)
    for r in range(8):
        y=y0+40+r*96;p.text(190,y+70,str(r+1),'PirataOne',62,INK,'ms')
        for i in(1,2,3):p.box(X[i]+40,y+14,X[i+1]-40,y+82,INK,3,6)
        p.box(1395,y+14,1475,y+82,INK,3,40)
    def coin(x,y,r):
        P=[(x+r*(1 if j%2 else .88)*np.cos(np.pi*j/12),y+r*(1 if j%2 else .88)*np.sin(np.pi*j/12)) for j in range(24)]
        if not p.low:p.draw(lambda d:d.polygon(P,fill=255),GOLD,1.)
        p.draw(lambda d:[d.polygon(P,outline=255),d.ellipse((x-r*.62,y-r*.62,x+r*.62,y+r*.62),outline=255,width=4),d.ellipse((x-r*.2,y-r*.2,x+r*.2,y+r*.2),outline=255,width=4)],p.on((120,88,30),TONER))
    for j in range(6):coin(330+j*200+(j>2)*80,2130,56)
    p.text(530,2240,'YOUR THREE','IMFellSC',36,INK,'ms');p.text(1210,2240,'THEIR THREE','IMFellSC',36,INK,'ms')
    p.text(GW/2,2320,'A pirate may change the rules. Within reason. Mostly.','IMFell',46,c1,'ms',1480)
IST=['island','coin','treasure','pearl','cave','arrive'];ICR=[(.0,.0,1,1)]*6;IG=[1.0,1.0,1.05,1.25,1.3,1.0]
def invite(k):
    p=Page(IW,IH,SEA,1040+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    for y in range(80,IH,120):p.draw(lambda d,y=y:d.arc((-60+(y*13)%200,y,300+(y*13)%200,y+80),200,340,fill=255,width=4),(60,100,120),.6)
    G=(80,130,96);E=(36,76,58)
    body=lambda d,f=255,o=None,w=0:[d.rounded_rectangle((150,110,700,290),80,fill=f,outline=o,width=w),d.polygon([(660,120),(780,176),(780,224),(660,280)],fill=f,outline=o),d.rectangle((770,172,890,228),fill=f,outline=o,width=w)]
    p.draw(body,G,.6)
    p.block(890,166,960,234,(176,136,92),10,1.);p.lines([(905,176,905,224),(930,176,930,224)],(140,104,66),3)
    p.block(250,150,620,250,PARCH,18,1.)
    for x in(250,620):p.draw(lambda d,x=x:d.ellipse((x-16,150,x+16,250),fill=255),(214,196,150),1.)
    p.lines([(430,146,430,254),(436,146,436,254)],(170,30,30),5)
    p.draw(lambda d:[d.rounded_rectangle((150,110,700,290),80,outline=255,width=5),d.line([(660,120),(780,176),(890,176),(890,224),(780,224),(660,280)],fill=255,width=5)],E,.9)
    p.draw(lambda d:d.line((220,138,640,138),fill=255,width=8),(240,250,246),.5)
    p.block(90,320,990,1830,PARCH,6,1.);p.box(118,348,962,1802,RUST,3,4)
    p.text(540,470,'Found at sea','PirataOne',112,RUST,'ms',780)
    p.text(540,540,'To whoever finds this bottle,','IMFell',48,INK,'ms',780)
    p.photo(S(IST[k]),ICR[k],700,394,540,790,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,1060,'you are summoned to dinner and a film.','IMFell',48,INK,'ms',780)
    p.lines([(220,1200,860,1200)],INK,2)
    p.text(540,1280,'COME AS '+CAST[k]['n'].upper(),'IMFellSC',44,RUST,'ms',780)
    for y,s in((1460,'HOST'),(1570,'WHEN')):p.text(200,y,s,'IMFellSC',38,INK,'ls',160);p.lines([(360,y+16,880,y+16)],INK,2)
    p.text(540,1700,'Bring rum. It goes quickly.','PinyonScript',76,INK,'ms',780)
    return p
TABLE=(22,40,52);ORDER='rum|apple|jerk|snapper|plantain|pineapple'
META={'host':'the captain, Captain','door':('Door sign: the Faithful Bride, Tortuga','The door of the Faithful Bride in Tortuga: parley may be requested at the bar, the pigs sleep out the back, and so does Mr Gibbs. Pirates of the Caribbean tonight.'),'show':('The harbourmaster\'s notice and ledger','The Port Royal harbourmaster\'s mooring notice, one shilling and your name, and his ledger with Mr Smith, three shillings, and the Black Pearl, which did not stop'),'place':('Compass place cards with a secret job','Six open compasses with a photo in the lid, pointing to what each guest wants most, and ship\'s articles on the back'),'game':('Aztec gold','Hide up to three coins in your fist and guess the total in both hands, a bluffing game for two, then compasses for the food'),'whole':'The Pirates of the Caribbean kit laid out flat: the Faithful Bride door sign, the harbourmaster\'s notice and ledger, compass place cards, an Aztec gold card and a message in a bottle invite','inside':['A Faithful Bride tavern sign for the door','The Port Royal harbourmaster\'s notice and ledger','A compass and ship\'s articles for each guest','An Aztec gold card for every two guests','A message in a bottle invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
