"""Ratatouille (2007). Remy, a rat with a chef's nose, hides under a kitchen boy's hat at Gusteau's in Paris and cooks his way to a review from the hardest critic in France.
Showpiece: Anton Ego's review of Gusteau's, typed and marked up. Door: the kitchen door of Gusteau's. Place: a chef's hat with the photo on the band. Game: anyone can cook, roll three dice for a dish, your partner judges it. Invite: a Gusteau's reservation card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Ratatouille (2007)";KEY='ratatouille-2007';PRE='rt'
STILLS={
 'remy':(51,),
 'linguini':(29,),
 'colette':(44,),
 'ego':(17,),
 'skinner':(32,),
 'django':(46,),
 'eats':(18,),
 'plate':(26,),
 'paris':(6,),
 'soup':(56,),
 'omelette':(13,),
 'pair':(7,),
 'picnic':(54,),
 'sign':(22,)
}
CREDIT="Ratatouille (2007), Pixar Animation Studios and Walt Disney Pictures. Still via TMDB.";SHORT='Ratatouille (2007). Still via TMDB.'
INK=(34,28,30);WINE=(120,28,40);DWINE=(70,18,28);NAVY=(28,36,70);CREAM=(250,244,228);COPPER=(184,104,56);GOLD=(200,160,70);CHEESE=(240,196,80);TILE=(236,232,222)
S=lambda i:f'rt-{i}'
CAST=[dict(n='Remy',st='remy',crop=(0.36,0.06,0.66,0.62),g=1.1,job='You have the best nose in Paris. Smell every dish before you taste it. Name one thing in it nobody else noticed, and be right.'),
 dict(n='Alfredo Linguini',st='linguini',crop=(0.6,0.0,0.96,0.64),g=1.0,job='You cannot cook, but somebody under your hat can. Agree with whatever the person on your left says about the food. Trip over nothing once.'),
 dict(n='Colette Tatou',st='colette',crop=(0.36,0.0,0.84,0.86),g=1.0,job='You are the toughest cook in the kitchen. Inspect one person\'s sleeves. Tell them a real chef keeps them clean, whatever the apron looks like.'),
 dict(n='Anton Ego',st='ego',crop=(0.34,0.14,0.62,0.62),g=1.15,job='You are the most feared critic in France. Taste the first dish in silence. Write a score on your napkin, fold it, and tell no one until dessert.'),
 dict(n='Skinner',st='skinner',crop=(0.52,0.02,0.76,0.66),g=1.0,job='You are sure there is a rat in this kitchen. Check under the table once. Suggest a frozen version of every dish that comes out.'),
 dict(n='Django',st='django',crop=(0.55,0.34,0.84,0.92),g=1.0,job='You are the head of a very large family. Eat anything, ask no questions. Bring back extra for the others, and say so loudly.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=300,w=560,s=112)
GSTOCK=[CREAM,(240,236,226)]
DISH=dict(x=110,y=(2150,2250),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1210,w=620,s=104,f='felt',rot=-1,col=[34,28,30],a='m'),host=dict(x=380,y=1440,w=520,s=74),day=dict(x=380,y=1550,w=300,s=74),time=dict(x=800,y=1550,w=160,s=74))
def wedge(p,x,y,s=1.,col=CHEESE):
    """a cheese wedge with holes, side on, flat"""
    P=[(x-30*s,y+20*s),(x+30*s,y+20*s),(x+30*s,y-10*s),(x-30*s,y-22*s)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),col,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=3),p.on((150,110,30),TONER))
    for a,b,r in((-14,4,6),(10,-2,5),(16,12,4),(-2,14,3)):p.draw(lambda d,a=a,b=b,r=r:d.ellipse((x+a*s-r*s,y+b*s-r*s,x+a*s+r*s,y+b*s+r*s),outline=255,width=3),p.on((170,128,40),TONER))
def toque(p,cx,top,w,h,line=INK):
    """a chef's hat drawn flat: a puffed crown with pleats and a tall band"""
    puffs=[(cx-w*.32,top+h*.2,w*.26),(cx,top+h*.14,w*.3),(cx+w*.32,top+h*.2,w*.26)]
    def shape(d,fill=255,out=None,wd=0):
        for x,y,r in puffs:d.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=out,width=wd)
        d.rectangle((cx-w*.46,top+h*.2,cx+w*.46,top+h*.5),fill=fill)
    im=Image.new('L',(p.W,p.H),0);shape(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7));e=np.clip(cv2.dilate(m,k)-cv2.erode(m,k),0,1)
    if not p.low:p.paint(blur(m,.8),(254,253,250),1.,wear=False)
    p.paint(blur(e,.8),p.c(line),.9)
    p.lines([(cx+a*w,top+h*.32,cx+a*w*.9,top+h*.5) for a in(-.3,-.15,0,.15,.3)],(200,196,190) if not p.low else TONER,3)
    if not p.low:p.block(cx-w*.46,top+h*.5,cx+w*.46,top+h,(254,253,250),6)
    p.box(cx-w*.46,top+h*.5,cx+w*.46,top+h,line,5,6)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else WINE,801,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.block(120,120,2360,3388,DWINE,30,1.,0);p.box(150,150,2330,3358,p.on(GOLD,TONER),8,24)
    p.block(330,300,2150,820,CREAM,200,1.);p.box(360,330,2120,790,p.on(GOLD,TONER),6,180)
    p.text(1240,520,'CUISINE','PlayfairSC-Black',230,p.on(WINE,TONER),'ms',1600)
    p.text(1240,690,'Gusteau\'s, Paris. Kitchen staff only','DMSerifDisplay',76,INK,'ms',1600)
    p.photo(S('paris'),(.0,.0,1,1),1840,1035,1240,1530,-1.2,1.05,border=24,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.text(1240,2290,'Dinner and a film tonight','PinyonScript',150,p.on(CREAM,TONER),'ms',1900)
    for i,t in enumerate(('Wash your hands. Keep your sleeves clean.','Taste everything before you season it.','Any rats, please use the back door.','Critics are seated at the best table.')):p.text(1240,2490+i*130,t,'DMSerifDisplay',86,p.on(CREAM,TONER),'ms',1900)
    p.lines([(700,3060,1780,3060)],p.on(GOLD,TONER),4)
    p.text(1240,3190,'RATATOUILLE TONIGHT, WITH DINNER','PlayfairSC-Black',74,p.on(GOLD,TONER),'ms',1900)
    return p.out('door-black' if low else 'door')
REVIEW=['I went back to Gusteau\'s expecting to be proved right. I told the kitchen to surprise me. They sent out ratatouille, a plain dish of country vegetables, and I very nearly sent it back on principle.',
 'One bite and I was a small boy again, at my mother\'s table, and for the first time in years I put down my pen.',
 'For as long as I have written about food I have said that Gusteau\'s famous motto was nonsense. I was wrong about that, and about a few other things.',
 'I asked to meet the chef. I will not tell you who the chef is. I will tell you that I am going back, soon, and often.']
def show(low):
    p=Page(2480,3508,(250,250,250) if low else NAVY,803,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def page(q):
        q.text(80,150,'RESTAURANT REVIEW','PlayfairSC-Black',72,q.on(WINE,TONER),'ls',1400);q.text(1770,150,'by Anton Ego','PinyonScript',92,INK,'rs',600)
        q.lines([(80,190,1770,190),(80,204,1770,204)],INK,4)
        q.text(80,350,'Gusteau\'s, revisited','DMSerifDisplay',160,INK,'ls',1690)
        y=480
        for i,t in enumerate(REVIEW[:3]):y=q.para(80,y,t,'SpecialElite',58,1690,INK,1.4)+44
        q.lines([(300,y+10,1550,y+10)],q.on(WINE,TONER),3)
        q.text(925,y+110,'"Not everyone can become a great artist,','DMSerifDisplay',74,q.on(WINE,TONER),'ms',1690)
        q.text(925,y+210,'but a great artist can come from anywhere."','DMSerifDisplay',74,q.on(WINE,TONER),'ms',1690)
        q.lines([(300,y+270,1550,y+270)],q.on(WINE,TONER),3)
        y=y+360;y=q.para(80,y,REVIEW[3],'SpecialElite',58,1690,INK,1.4)
        q.hand(1700,y+140,'A. Ego',font='PinyonScript',size=120,col=INK,seed=3,a='r',w=600)
        q.hand(1400,y+250,'print it as written. every word.',font='NothingYouCouldDo',size=58,col=RED,seed=4,a='r',w=1200,rot=-1)
    p.slip(1300,1300,1850,2280,1.2,(250,248,240),page,91)
    p.photo(S('eats'),(.0,.0,1,1),860,484,660,2900,-5,1.0,border=16,tapes=((0,-1,92),))
    p.photo(S('ego'),(.1,.0,.9,1),860,484,1640,3060,3,1.1,border=16,tapes=((0,-1,86),))
    def note(q):
        q.text(330,110,'GUSTEAU\'S MOTTO','PlayfairSC-Black',40,q.on(WINE,TONER),'ms',560)
        q.text(330,230,'"Anyone can cook."','PinyonScript',110,INK,'ms',580)
    p.slip(2020,2560,660,300,-6,CREAM,note,93)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,p.on(WINE,TONER),4,10)
    toque(p,275,96,330,420)
    p.cut(S(c['st']),c['crop'],196,196,275,410,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((275-101,410-101,275+101,410+101),outline=255,width=5),p.on(WINE,TONER))
    p.lines([(560,370,CW-90,370)],INK,3)
    p.text(560,432,('CHEF','KITCHEN BOY','ROTISSEUR','CRITIC','HEAD CHEF','FATHER')[k]+'. '+c['n'].upper(),'PlayfairSC-Black',36,p.on(WINE,TONER),'ls',540)
    p.text(560,486,'Gusteau\'s, Paris','DMSerifDisplay',36,INK,'ls',540)
def back(p,k,c):
    if not p.low:
        for i in range(0,CW,60):p.block(i,0,i+30,26,WINE,0)
    p.text(60,135,'Your order from the kitchen','PinyonScript',76,p.on(WINE,TONER),'ls',760);p.text(CW-60,128,c['n'],'PlayfairSC-Black',34,INK,'rs',300)
    p.lines([(60,160,CW-60,160)],INK,3)
    job(p,c,60,232,1060,48,'DMSerifDisplay');p.text(60,510,'Keep it under your hat.','DMSerifDisplay',34,p.on(WINE,TONER),'ls',1060)
A=['Leeks','Mushrooms','Eggs','Zucchini','A baguette','A wedge of cheese'];B=['a strawberry','saffron','thyme','garlic','a truffle','rosemary']
C=['as a soup','folded in an omelette','sliced thin and layered','cooked by lightning','in a copper pot','on a stick, on the roof']
def card(p,n):
    c1=(WINE,NAVY)[n];c2=(NAVY,WINE)[n]
    p.text(GW/2,200,'Anyone can cook','PinyonScript',170,c1,'ms',1480)
    p.lines([(300,250,GW-300,250)],c2,3);p.draw(lambda d:d.polygon([(GW/2,232),(GW/2+18,250),(GW/2,268),(GW/2-18,250)],fill=255),c2)
    p.text(GW/2,330,'A GAME FOR TWO. ONE COOKS, ONE IS THE CRITIC. BRING A DIE','PlayfairSC-Black',36,INK,'ms',1480)
    p.para(90,410,'Roll the die three times: once for each list. Your dish is what you rolled. Give it a name worthy of Paris and describe it in one sentence. Your partner judges it like Anton Ego, out of ten, and must say why. Swap. Best of three rounds picks the film.','DMSerifDisplay',44,1480,INK,1.32)
    cols=[('1. THE BASE',A),('2. THE SURPRISE',B),('3. HOW IT IS COOKED',C)];X=[90,600,1110];W=460
    for j,(h,L) in enumerate(cols):
        x=X[j];p.block(x,750,x+W,830,c1 if j!=1 else c2,8);p.text(x+W/2,805,h,'PlayfairSC-Black',34,p.on(CREAM,TONER),'ms',W-30)
        p.box(x,750,x+W,1280,INK,3,8)
        for i,t in enumerate(L):y=900+i*64;p.text(x+30,y,str(i+1),'PlayfairSC-Black',40,c1,'ls');p.text(x+90,y,t,'DMSerifDisplay',38,INK,'ls',W-110)
    y=1360
    for r in range(3):
        yy=y+r*200;p.text(90,yy+40,'Round '+str(r+1),'PinyonScript',80,c2,'ls',280)
        p.text(400,yy+10,'YOUR DISH','PlayfairSC-Black',28,INK,'ls');p.lines([(400,yy+90,1180,yy+90)],INK,3)
        p.text(1250,yy+10,'SCORE','PlayfairSC-Black',28,INK,'ls');p.box(1250,yy+26,1400,yy+110,INK,3,8);p.text(1460,yy+90,'/10','DMSerifDisplay',44,INK,'ls')
    p.lines([(90,1990,GW-90,1990)],INK,3)
    p.text(90,2075,'CHEESE FOR THE FOOD, OUT OF FIVE, LIKE A PROPER CRITIC','PlayfairSC-Black',36,c1,'ls',1480)
    for i in(0,1):
        for q in range(5):wedge(p,1030+q*112,DISH['y'][i]-16,1.25)
    p.text(GW/2,2350,'Anyone can cook. Not anyone can be the critic.','DMSerifDisplay',38,c2,'ms',1480)
IST=['paris','soup','plate','omelette','pair','picnic'];ICR=[(.0,.0,1,1)]*6;IG=[1.05,1.0,1.0,1.0,1.0,1.0]
TB=['by the window','table one','the critic\'s table','near the kitchen','the corner booth','by the door']
def invite(k):
    p=Page(IW,IH,NAVY,840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    for x in range(0,IW+80,80):p.draw(lambda d,x=x:d.line((x,0,x-400,IH),fill=255,width=2),(40,50,90),.6)
    p.block(110,120,970,1800,CREAM,24,1.);p.box(140,150,940,1770,GOLD,4,18);p.box(156,166,924,1754,GOLD,2,14)
    p.text(540,300,'Gusteau\'s','PinyonScript',150,WINE,'ms',740)
    p.text(540,380,'PARIS. RESERVATION','PlayfairSC-Black',40,INK,'ms',740)
    p.photo(S(IST[k]),ICR[k],700,394,540,700,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,1040,'Dinner and a film, for','DMSerifDisplay',48,INK,'ms',740)
    p.lines([(230,1230,850,1230)],INK,2)
    p.text(540,1300,'DINING AS '+CAST[k]['n'].upper()+'. '+TB[k].upper(),'PlayfairSC-Black',30,WINE,'ms',740)
    for y,s in((1440,'HOST'),(1550,'WHEN')):p.text(220,y,s,'PlayfairSC-Black',30,INK,'ls',150);p.lines([(370,y+16,880,y+16)],INK,2)
    p.text(540,1680,'Jackets optional. Critics welcome.','DMSerifDisplay',38,NAVY,'ms',740)
    return p
TABLE=(30,36,62);ORDER='ratatouille|soup|mushroom|brûlée|spritz|chicken'
META={'host':'the one who says anyone can cook','door':('Door sign: the kitchen door at Gusteau\'s','The kitchen door at Gusteau\'s in Paris: kitchen staff only, keep your sleeves clean, any rats please use the back door. Ratatouille tonight.'),'show':('Anton Ego\'s review','Anton Ego\'s typed review of Gusteau\'s, revisited, with his red pen and Gusteau\'s motto, anyone can cook'),'place':('Chef\'s hat place cards with a secret job','Six chef\'s hats with a photo on the band and an order from the kitchen on the back'),'game':('Anyone can cook','Roll a die three times to build a dish, name it, and your partner judges it like Anton Ego, then cheese for the food'),'whole':'The Ratatouille kit laid out flat: the kitchen door of Gusteau\'s, Anton Ego\'s review, chef\'s hat place cards, an anyone can cook card and a Gusteau\'s reservation invite','inside':['A kitchen door sign from Gusteau\'s','Anton Ego\'s review','A chef\'s hat and a secret order for each guest','An anyone can cook card for every two guests','A Gusteau\'s reservation invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
