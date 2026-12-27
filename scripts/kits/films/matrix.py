"""The Matrix (1999). Nothing is real except dinner, and even that is up for discussion.
Showpiece: the phone bill with one very odd call. Door: knock, knock. Place: load the program, capsule photos. Game: who said it first. Invite: a greenbar printout."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='The Matrix (1999)';KEY='the-matrix-1999';PRE='matrix'
STILLS={
 'neo':(67,),
 'trinity':(56,),
 'morpheus':(15,),
 'smith':(99,),
 'cat':(48,),
 'pills':(84,),
 'phone':(97,),
 'construct':(57,),
 'bullet':(6,),
 'tunnel':(102,),
 'dojo':(70,)
}
CREDIT='The Matrix (1999), Warner Bros. Still via TMDB.';SHORT='The Matrix (1999). Still via TMDB.'
INK=(18,22,20);GR=(26,128,62);RD=(190,30,34);BL=(36,84,178);GBAR=(218,238,220);PAPER=(248,248,242)
S=lambda i:f'matrix-{i}'
CAST=[dict(n='Neo',st='neo',crop=(0.1,0.0,0.85,0.75),g=1.05,job='You do not believe any of this yet. Say whoa once, at exactly the right moment. Dodge one thing tonight, anything.'),
 dict(n='Trinity',st='trinity',crop=(0.35,0.0,0.85,0.65),g=1.05,job='You get everybody where they need to be. Answer any phone that rings. Leave the table before anyone sees how.'),
 dict(n='Morpheus',st='morpheus',crop=(0.2,0.0,0.85,0.6),g=1.1,job='Hold something in each hand all night. At some point, offer both to one guest and make them choose.'),
 dict(n='Agent Smith',st='smith',crop=(0.25,0.05,0.75,0.6),g=1.15,job='Call one guest by their surname all night. Adjust your glasses. Find the smell of the room slightly upsetting.'),
 dict(n='The Black Cat',st='cat',crop=(0.3,0.25,0.75,0.75),g=1.15,job='Walk past the table twice, exactly the same way. If anyone points it out, look completely innocent.'),
 dict(n='The Red Pill',st='pills',crop=(0.12,0.1,0.95,0.85),g=1.2,job='You only work once. Pick one guest and tell them how deep the rabbit hole goes, in one sentence.')]
stock=lambda k:(GBAR,PAPER)[k%2]
NAME=dict(x=50,y=336,w=560,s=118)
GSTOCK=[PAPER,GBAR]
DISH=dict(x=90,y=(2128,2232),w=620,s=44)
FIELDS=dict(guest=dict(x=96,y=478,w=880,s=126,f='felt',rot=.5,col=[18,22,20]),host=dict(x=330,y=1448,w=660,s=96),day=dict(x=330,y=1566,w=420,s=96),time=dict(x=800,y=1566,w=200,s=96))
def code(p,x0,y0,x1,y1,col,size=40,seed=3,op=.35):
    """faint columns of falling characters, typed, not glowing"""
    r=np.random.default_rng(seed);ch='0123456789ABCDEFZ:.=*+<>'
    for x in range(int(x0),int(x1),int(size*.9)):
        y=y0+r.uniform(0,size*6);n=int(r.uniform(4,(y1-y0)/size))
        for i in range(n):
            if y+i*size>y1:break
            p.text(x,y+i*size,ch[r.integers(len(ch))],'VT323',size,col,'ls',op=op*(1-i/n*.7))
def door(low):
    p=Page(2480,3508,PAPER,91,low);p.CREDIT=CREDIT
    p.block(0,0,2480,1560,INK,low=0)
    if p.low:p.box(30,30,2450,1530,TONER,8)
    else:code(p,40,40,2440,1500,GR,46,4,.28)
    L=p.on((120,220,140))
    for i,t in enumerate(('Wake up, Neo...','The Matrix has you...','Follow the white rabbit.','Knock, knock, Neo.')):p.text(170,340+i*300,t,'ShareTechMono',150,L if i<3 else p.on((240,250,240)),'ls',2140)
    p.bleed(S('cat'),(.18,.05,.82,1),0,1560,2480,1150,1.15)
    p.text(1240,2900,'KNOCK, KNOCK.','Orbitron',240,INK,'ms',2240,wt=900)
    p.text(1240,3060,'If the cat walks past twice, come in anyway.','ShareTechMono',80,INK,'ms',2200)
    p.text(1240,3200,'THE MATRIX TONIGHT, WITH DINNER','Orbitron',96,GR,'ms',2240,wt=800)
    p.hand(1240,3400,'there is no spoon. bring a fork.',size=150,col=RD,rot=-1.5,seed=3,a='m',w=2100);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,PAPER,93,low,folds=(1170,2340));p.CREDIT=CREDIT;t=lambda x,y,s,z=56,c=INK,a='ls',w=None,f='CourierPrime-Regular':p.text(x,y,s,f,z,c,a,w)
    p.block(120,130,2360,330,INK,low=6);p.text(170,250,'METRO TELEPHONE','Orbitron',110,p.on(WHITE),'ls',1300,wt=900);p.text(2310,214,'STATEMENT OF ACCOUNT','ShareTechMono',50,p.on(WHITE),'rs');p.text(2310,284,'PAGE 1 OF 1','ShareTechMono',40,p.on((150,220,160)),'rs')
    t(140,450,'ACCOUNT HOLDER',40,GR,f='CourierPrime-Bold');t(140,530,'T. A. ANDERSON',76,f='CourierPrime-Bold');t(140,600,'APARTMENT 101',50);t(140,660,'ALSO KNOWN AS: SEE OVER',50)
    p.block(1420,400,2360,690,GBAR,low=5);t(1460,470,'AMOUNT DUE',44,GR,f='CourierPrime-Bold');t(2320,630,'$0.00',170,INK,'rs',f='ShareTechMono');t(1460,660,'PAY BY: WHENEVER YOU WAKE UP',34)
    p.lines([(120,760,2360,760)],INK,6)
    for x,s in((140,'TIME'),(390,'FROM / TO'),(1290,'WHAT HAPPENED'),(2330,'MINS')):t(x,840,s,44,GR,'rs' if s=='MINS' else 'ls',f='CourierPrime-Bold')
    p.lines([(120,870,2360,870)],INK,3)
    R=[('09:14','Your employer','Punctuality discussed. Again.','2'),('09:31','A courier','Delivered one phone. Signed for.','0'),('09:32','A caller who knew your name','Told to go out the window. Declined.','4'),
       ('23:40','A hotel, room 303','Line traced. Caller already gone.','1'),('00:02','A payphone','Caller vanished. Truck hit the booth.','1'),('00:30','A man in a suit','Reverse charges refused. He insisted.','9'),
       ('01:15','An old exit','Missed. Train arrived instead.','3')]
    for i,(a,b,c,d) in enumerate(R):
        y=960+i*150;t(140,y,a,54);t(390,y,b,54,w=860);t(1290,y,c,48,w=1000);t(2330,y,d,54,a='rs')
        if not low and i%2==0:p.block(120,y-62,2360,y+50,GBAR,low=0,op=.55)
    y=960+7*150;p.box(120,y-80,2360,y+150,RD,8,14);t(140,y,'03:00',60,RD,f='CourierPrime-Bold');t(390,y,'A payphone, to the system itself',58,RD,w=860,f='CourierPrime-Bold');t(1290,y,'One speech. Caller hung up',50,RD,w=880,f='CourierPrime-Bold');t(1290,y+76,'and flew off. Not walked.',50,RD,w=880,f='CourierPrime-Bold');t(2330,y,'??',60,RD,'rs',f='CourierPrime-Bold')
    p.hand(1300,y+290,'who were you even talking to?',size=120,col=RD,rot=-2,seed=4,w=1060)
    p.photo(S('phone'),(.0,.0,1,1),860,500,640,2420+150,-2.5,1.1,border=30,tapes=((0,-1,90),));p.photo(S('tunnel'),(.0,.05,1,1),760,440,1770,2800,2.4,1.25,border=30,tapes=((-.9,-.95,40),(.9,-.95,-40)))
    p.lines([(120,3160,2360,3160)],INK,4);t(140,3240,'Calls to numbers that do not exist are still charged. Calls from inside a dream are charged at the usual rate.',40,w=2200)
    t(140,3320,'Questions about this bill? Take the red one. Paid already? Take the blue one and forget we wrote.',40,w=2200)
    p.hand(1240,3450,'Mr Anderson. We have been expecting payment.',size=110,col=BL,rot=1,seed=7,w=1500,a='m');return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.text(50,84,'OPERATOR','Orbitron',46,GR,'ls',wt=900);p.text(50,130,'LOAD PROGRAM:','ShareTechMono',36,INK,'ls')
    p.text(50,206,c['n'].upper(),'Orbitron',62,RD,'ls',560,wt=900);p.lines([(50,356,610,356)],INK,3)
    p.text(50,436,'IS THIS REAL?   [  ] YES   [  ] NO','ShareTechMono',34,INK,'ls',560)
    p.cut(S(c['st']),c['crop'],500,290,880,268,lambda d,w,h:d.rounded_rectangle((0,0,w-1,h-1),h//2,fill=255),(1.5,-1.2,1,-1.6,1.3,-1)[k],c['g'])
    p.draw(lambda d:d.rounded_rectangle((630,123,1130,413),145,outline=255,width=7),INK)
    p.text(1124,464,SHORT,'CourierPrime-Regular',17,(90,90,90),'rs')
def back(p,k,c):
    p.text(50,110,"TONIGHT YOU'RE",'ShareTechMono',44,GR,'ls');p.text(CW-50,114,c['n'].upper(),'Orbitron',66,RD,'rs',640,wt=900);p.lines([(50,140,CW-50,140)],INK,4)
    job(p,c,50,180,1080,52);p.text(50,505,'Anyone at this table could be an Agent.','ShareTechMono',34,BL,'ls')
Q=[('"I know kung fu."','Neo'),('"Ignorance is bliss."','Cypher'),('"Dodge this."','Trinity'),('"There is no spoon."','Spoon Boy'),('"Welcome to the real world."','Morpheus'),
   ('"Not like this."','Switch'),('"Guns. Lots of guns."','Neo'),('"Never send a human to do a machine\'s job."','Smith'),('"Free your mind."','Morpheus'),('"Whoa. Déjà vu."','Neo')]
def pill(p,x,y,w=96,h=46,half=None):
    p.draw(lambda d:d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),h//2,outline=255,width=5),INK);p.lines([(x,y-h/2,x,y+h/2)],INK,4)
def card(p,n):
    c1=(GR,RD)[n]
    if not p.low:code(p,1480,60,1640,2330,GR,34,7+n,.22)
    p.text(90,200,'Who said it','Orbitron',120,c1,'ls',1300,wt=900);p.text(90,330,'first?','Orbitron',120,c1,'ls',1300,wt=900)
    p.para(90,400,'Ten lines from the film. Before it starts, write who you think says each one first. Mark them as you watch. No changing answers, the Agents are watching.','CourierPrime-Regular',38,1320)
    p.text(90,610,'NEO  TRINITY  MORPHEUS  SMITH  CYPHER  SWITCH  SPOON BOY','ShareTechMono',36,GR,'ls',1340)
    for i,(q,a) in enumerate(Q):
        y=720+i*112;p.text(90,y,f'{i+1:02d}','ShareTechMono',50,c1,'ls');p.text(180,y,q,'CourierPrime-Bold',44,INK,'ls',940);p.lines([(1150,y+10,1400,y+10)],INK,3)
    p.text(GW-40,1220,'ANSWERS: '+'  '.join(f'{i+1} {a.upper()}' for i,(q,a) in enumerate(Q)),'ShareTechMono',24,(110,110,110),'ms',rot=90)
    p.text(90,1900,'A point a line. Ten out of ten, you are the One.','Oswald',50,c1,'ls',1340,600);p.text(90,1966,'Most points picks the next film. Fewest takes the blue pill and does the dishes.','Oswald',38,INK,'ls',1340,500)
    p.lines([(90,2010,1400,2010)],INK,5)
    for i in(0,1):
        for q in range(5):pill(p,790+q*130,DISH['y'][i]-16)
    p.text(90,2306,'HOW REAL WAS THE FOOD? ONE PILL TO FIVE','ShareTechMono',38,INK,'ls',1340)
IST=['bullet','phone','dojo','smith','construct','pills'];ICR=[(.0,.0,1,1),(.0,.0,1,.9),(.0,.1,1,1),(.0,.0,1,.85),(.0,.05,1,1),(.05,.05,.95,.95)];IG=[1.05,1.1,1.1,1.15,1.0,1.2]
INT=['wear sunglasses inside','answer when it rings','bring a red chair','wear a suit, sadly','bring a long coat','come hungry, it is real']
def invite(k):
    p=Page(IW,IH,(250,250,244),150+k);p.CREDIT=SHORT
    for y in range(80,IH,240):p.block(60,y,IW-60,y+120,GBAR,low=0,op=.9)
    p.draw(lambda d:[d.ellipse((x-14,y-14,x+14,y+14),outline=255,width=4) for x in(30,IW-30) for y in range(40,IH,80)],(120,120,120))
    p.text(96,200,'INCOMING  /  1 NEW MESSAGE','VT323',62,GR,'ls',880)
    p.text(96,340,'Wake up,','ShareTechMono',110,INK,'ls');p.lines([(96,500,990,500)],INK,3)
    p.text(96,600,'The Matrix has you...','ShareTechMono',62,INK,'ls',900);p.text(96,690,'Follow the white rabbit.','ShareTechMono',62,INK,'ls',900)
    p.photo(S(IST[k]),ICR[k],860,420,540,1000,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=22,tapes=((0,-1,90),))
    p.text(96,1320,'Knock, knock.','ShareTechMono',86,INK,'ls')
    for y,s in((1448,'FROM'),(1566,'WHEN')):p.text(96,y,s,'ShareTechMono',50,GR,'ls');p.lines([(320,y+20,990,y+20)],INK,3)
    p.text(96,1670,'YOU ARE LOADED AS','ShareTechMono',42,INK,'ls');p.text(96,1770,CAST[k]['n'].upper(),'Orbitron',84,RD,'ls',900,wt=900);p.hand(96,1868,INT[k],'WaitingfortheSunrise',60,PENCIL,.5,k,880);return p
TABLE=(38,56,46);ORDER='steak|noodle|tasty|cracker'
META={'host':'the operator','door':('Door sign: knock, knock','Wake up, Neo. Follow the white rabbit. Knock, knock. If the cat walks past twice, come in anyway. The Matrix tonight.'),'show':('The phone bill with one very odd call','A phone bill for T. A. Anderson: a courier, a hotel, a payphone hit by a truck, and one last call circled in red'),'place':('Load the program place cards with a secret job','Six operator cards to cut and fold, a capsule photo on the front and a secret job on the back'),'game':('Who said it first?','Ten real lines from the film to match to who says them first, then pills for the food'),'whole':'The Matrix kit laid out flat: the knock, knock door sign, the phone bill, operator cards, a who said it quiz and a greenbar invite','inside':['A knock, knock sign for the door','The phone bill, with one very odd call','A program and a secret job for each guest','A who said it first card each','A greenbar printout invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
