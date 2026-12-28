"""The Karate Kid (1984). A new kid in town learns karate from the handyman at his apartment block, by way of a great many chores, to stand up to the bullies from the Cobra Kai dojo.
Showpiece: Mr Miyagi's chores list for Daniel, pinned to the fence, with the hand moves drawn in. Door: the handyman's wooden sign. Place: a headband with the name written on it. Game: crane stance, answer on one leg. Invite: a tournament entry slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Karate Kid (1984)";KEY='the-karate-kid-1984';PRE='kk'
STILLS={
 'daniel':(18,),
 'miyagi':(1,),
 'ali':(24,),
 'johnny':(17,),
 'ref':(21,),
 'crane':(15,),
 'beach':(3,),
 'catcher':(5,),
 'sunset':(11,),
 'night':(20,),
 'practice':(22,)
}
CREDIT="The Karate Kid (1984), Columbia Pictures. Still via TMDB.";SHORT='The Karate Kid (1984). Still via TMDB.'
INK=(28,26,30);NAVY=(30,42,74);RED=(178,40,36);SUN=(222,118,48);WOOD=(150,104,64);DWOOD=(104,70,40);LEAF=(66,110,62);CREAM=(248,241,226);RICE=(246,240,226);BAND=(246,244,238)
S=lambda i:f'kk-{i}'
CAST=[dict(n='Daniel LaRusso',st='daniel',crop=(0.04,0.0,0.48,0.78),g=1.02,role='THE NEW KID',job='You are new in town and trouble keeps finding you. Ask someone to teach you something useful. Every time you pass a dish, do a slow wax on, wax off with your hand.'),
 dict(n='Mr Miyagi',st='miyagi',crop=(0.0,0.02,0.4,0.7),g=1.05,role='THE HANDYMAN',job='You say very little and you notice everything. Try to pick up something small with your chopsticks or fork, slowly. Tell one guest that balance is key.'),
 dict(n='Ali Mills',st='ali',crop=(0.46,0.04,0.9,0.86),g=1.0,role='THE GIRL FROM THE BEACH',job='You are kind to everyone and you cannot stand a bully. Stick up for the quietest guest. Tell one person you are their whole cheering section.'),
 dict(n='Johnny Lawrence',st='johnny',crop=(0.48,0.0,0.84,0.62),g=1.04,role='THE CHAMPION',job='You have won this tournament before and you mean to win it again. Be slightly too competitive about every game tonight. Lose the last one with good grace.'),
 dict(n='The Referee',st='ref',crop=(0.4,0.32,0.6,0.7),g=1.15,role='FAIR PLAY',job='You are in charge of fair play. Call point whenever someone makes a good joke. Call a warning on anyone who starts eating before everyone is served.'),
 dict(n='The Crane',st='crane',crop=(0.42,0.0,0.86,0.82),g=1.0,role='THE MOVE',job='You are the most famous move in the film. Once during dinner, stand on one leg with your arms up, hold it, then sit down as if nothing happened.')]
stock=lambda k:CREAM
NAME=dict(x=470,y=262,w=470,s=112)
GSTOCK=[CREAM,(242,240,232)]
DISH=dict(x=130,y=(1010,1115),w=560,s=38)
FIELDS=dict(guest=dict(x=180,y=1092,w=700,s=96,f='felt',rot=-1,col=[30,42,74]),host=dict(x=330,y=1500,w=560,s=70),day=dict(x=330,y=1610,w=300,s=70),time=dict(x=780,y=1610,w=170,s=70))
def solid(p,fn,fill,edge,w=5):
    im=Image.new('L',(p.W,p.H),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255
    if not p.low:p.draw(fn,fill,1.)
    else:p.paint(blur(m,.7),(252,252,252),1.,wear=False)
    kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on(edge,TONER),.95)
def bonsai(p,x,y,s=1.):
    """a little bonsai in a pot. x,y is the middle of the pot's foot. s=1 is about 100 wide"""
    solid(p,lambda d:d.polygon([(x-40*s,y-24*s),(x+40*s,y-24*s),(x+30*s,y),(x-30*s,y)],fill=255),NAVY,INK,max(3,int(3*s)))
    p.draw(lambda d:d.line([(x-4*s,y-24*s),(x-10*s,y-44*s),(x+6*s,y-58*s),(x-2*s,y-74*s)],fill=255,width=max(3,int(7*s)),joint='curve'),p.on(DWOOD,TONER))
    for a,b,w,h in((-26,-66,36,20),(14,-58,40,20),(-6,-88,40,22)):solid(p,lambda d,a=a,b=b,w=w,h=h:d.ellipse((x+(a-w/2)*s,y+(b-h/2)*s,x+(a+w/2)*s,y+(b+h/2)*s),fill=255),LEAF,INK,max(3,int(3*s)))
def enso(p,cx,cy,r,col,w=60):
    """a brush circle with its gap at the top right"""
    a=np.linspace(np.radians(70),np.radians(70+330),220);t=np.linspace(0,1,220);ww=w*(.35+.65*np.sin(np.pi*np.clip(t*1.1,0,1))**.6)
    o=[(cx+(r+ww[i]/2)*np.cos(a[i]),cy-(r+ww[i]/2)*np.sin(a[i])) for i in range(220)];n=[(cx+(r-ww[i]/2)*np.cos(a[i]),cy-(r-ww[i]/2)*np.sin(a[i])) for i in range(220)]
    p.draw(lambda d:d.polygon(o+n[::-1],fill=255),col,.85,1.4)
def planks(p,x0,y0,x1,y1,w=230,col=WOOD):
    if p.low:return
    p.block(x0,y0,x1,y1,col,0,1.)
    p.lines([(x,y0,x,y1) for x in range(x0+w,x1,w)],DWOOD,8)
    for x in range(x0,x1,w):
        for y in(y0+260,y1-260):p.draw(lambda d,x=x,y=y:d.ellipse((x+w/2-9,y-9,x+w/2+9,y+9),fill=255),(70,60,54),1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (232,220,196),2201,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    planks(p,170,150,2310,1160,240)
    if p.low:p.box(170,150,2310,1160,INK,8,0)
    p.text(1240,700,'MIYAGI','Bevan',360,p.on(CREAM,TONER),'ms',1900)
    p.text(1240,900,'HANDYMAN. KNOCK ONCE.','Oswald',96,p.on(CREAM,TONER),'ms',1900,wt=600,sp=14)
    p.text(1240,1050,'Repairs, bonsai, and other lessons','CaveatBrush',90,p.on((250,226,170),TONER),'ms',1900)
    p.photo(S('sunset'),(.0,.06,1,.94),1900,1000,1240,1800,-1.2,1.0,border=26,tapes=((-.92,-1,-30),(.92,-1,30)))
    for i,t in enumerate(('Shoes off at the door.','Mind the bonsai.','Balance is key. Dinner is too.')):p.text(1240,2560+i*140,t,'CaveatBrush',120,INK,'ms',2100)
    for k in range(5):bonsai(p,740+k*250,3200,1.5)
    p.text(1240,3410,'THE KARATE KID TONIGHT, WITH DINNER','Oswald',80,p.on(RED,TONER),'ms',2200,wt=600,sp=12)
    return p.out('door-black' if low else 'door')
def circ(q,cx,cy,r,col,cw=True):
    q.draw(lambda d:d.arc((cx-r,cy-r,cx+r,cy+r),20,330,fill=255,width=8),col)
    a=np.radians(20 if cw else 330);x,y=cx+r*np.cos(a),cy+r*np.sin(a);s=1 if cw else -1
    q.draw(lambda d:d.polygon([(x+14,y-18*s),(x-18,y-4*s),(x+10,y+16*s)],fill=255),col)
def arrows(q,cx,cy,vert,col):
    L=90
    if vert:q.lines([(cx,cy-L,cx,cy+L)],col,8);q.draw(lambda d:[d.polygon([(cx-22,cy-L+20),(cx+22,cy-L+20),(cx,cy-L-14)],fill=255),d.polygon([(cx-22,cy+L-20),(cx+22,cy+L-20),(cx,cy+L+14)],fill=255)],col)
    else:q.lines([(cx-L,cy,cx+L,cy)],col,8);q.draw(lambda d:[d.polygon([(cx-L+20,cy-22),(cx-L+20,cy+22),(cx-L-14,cy)],fill=255),d.polygon([(cx+L-20,cy-22),(cx+L-20,cy+22),(cx+L+14,cy)],fill=255)],col)
CH=[('Wash the cars. Then wax them.','Wax on, right hand. Wax off, left hand. Breathe.','all of the cars??'),
 ('Sand the floor.','Small circles. Right hand, left hand.','my arms'),
 ('Paint the fence.','Up, down. Both sides.','both sides??'),
 ('Paint the house.','Side to side. Long strokes.','when do I learn to punch?'),
 ('Catch fly with chopsticks.','Patience.','has he ever caught one?'),
 ('Trim the bonsai.','Close your eyes. Picture the tree first.','')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (214,196,160),2203,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    planks(p,0,0,2480,3508,248,(160,116,74))
    def sheet(q):
        enso(q,330,260,170,RED,56)
        q.text(560,330,'Chores','CaveatBrush',230,INK,'ls',900)
        q.text(1950,230,'FOR DANIEL-SAN','Oswald',54,q.on(NAVY,TONER),'rs',wt=600,sp=10);q.text(1950,300,'IN THIS ORDER. NO QUESTIONS.','Oswald',40,q.on(RED,TONER),'rs',wt=600,sp=4)
        q.lines([(90,470,1950,470)],INK,5)
        y=640
        for i,(a,b,c) in enumerate(CH):
            cx=230;cy=y-30
            if i==0:circ(q,cx-60,cy,60,NAVY,True);circ(q,cx+70,cy,60,RED,False)
            elif i==1:[circ(q,cx-80+k*80,cy,34,NAVY,k%2==0) for k in range(3)]
            elif i==2:arrows(q,cx,cy,True,NAVY)
            elif i==3:arrows(q,cx,cy,False,NAVY)
            elif i==4:q.lines([(cx-110,cy+40,cx+100,cy-20),(cx-110,cy+60,cx+100,cy+6)],DWOOD,9);q.draw(lambda d:d.ellipse((cx+104,cy-30,cx+124,cy-14),fill=255),INK)
            else:bonsai(q,cx,cy+60,1.3)
            q.box(430,y-70,494,y-6,INK,5,6)
            if i<4:q.strike([(438,y-40),(458,y-12),(502,y-92)],BIRO,10)
            q.text(540,y-20,f'{i+1}. {a}','Oswald',60,INK,'ls',1400,wt=600)
            q.text(540,y+56,b,'CaveatBrush',62,q.on(NAVY,TONER),'ls',1400)
            if c:q.hand(1250,y+140,c,size=70,col=BIRO,seed=60+i,w=700,rot=-2)
            y+=300
        q.lines([(90,y-80,1950,y-80)],INK,2)
        q.text(1020,y+20,'"Man who catch fly with chopstick accomplish anything."','CaveatBrush',74,INK,'ms',1840)
        q.text(1020,y+100,'MR MIYAGI','Oswald',40,q.on(RED,TONER),'ms',wt=600,sp=10)
    p.slip(1240,1440,2040,2660,-1,RICE,sheet,2211)
    for x,y in((300,160),(2180,170)):
        if not p.low:p.draw(lambda d,x=x,y=y:d.ellipse((x-22,y-22,x+22,y+22),fill=255),(140,140,146),1.)
        p.draw(lambda d,x=x,y=y:d.ellipse((x-22,y-22,x+22,y+22),outline=255,width=5),INK)
    p.photo(S('daniel'),(.0,.0,1,1),920,518,700,3080,-3,1.02,border=16,tapes=((0,-1,90),))
    p.photo(S('catcher'),(.0,.0,1,1),920,518,1780,3110,3,1.0,border=16,tapes=((0,-1,86),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    B=[(-10,150),(1000,128),(1010,318),(-10,330)]
    solid(p,lambda d:d.polygon(B,fill=255),BAND if not p.low else (255,255,255),NAVY,6)
    p.draw(lambda d:[d.ellipse((x-7,y-7,x+7,y+7),fill=255) for x in range(30,990,44) for y in(168+(990-x)*.02,310-(990-x)*.0) ],p.on(NAVY,TONER),.9)
    solid(p,lambda d:d.polygon([(990,140),(1060,190),(1150,430),(1100,470),(1020,300)],fill=255),BAND if not p.low else (255,255,255),NAVY,5)
    solid(p,lambda d:d.polygon([(1000,230),(1090,300),(1170,520),(1110,530),(1030,330)],fill=255),BAND if not p.low else (255,255,255),NAVY,5)
    solid(p,lambda d:d.ellipse((960,180,1060,290),fill=255),BAND if not p.low else (255,255,255),NAVY,5)
    solid(p,lambda d:d.ellipse((90,90,430,430),fill=255),(250,250,246) if not p.low else (255,255,255),NAVY,6)
    p.cut(S(c['st']),c['crop'],300,300,260,260,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((110,110,410,410),outline=255,width=4),NAVY)
    p.text(470,410,c['role'],'Oswald',36,p.on(RED,TONER),'ls',480,wt=600,sp=4)
    p.text(470,470,c['n'].upper(),'Oswald',40,INK,'ls',480,wt=600,sp=3)
def back(p,k,c):
    p.text(60,140,'Your training','CaveatBrush',90,p.on(RED,TONER),'ls',620);p.text(CW-60,126,c['n'].upper(),'Oswald',32,INK,'rs',420,wt=600,sp=3)
    p.lines([(60,165,CW-60,165)],INK,4)
    job(p,c,60,240,1060,50,'PatrickHand')
    p.text(60,505,'Keep it secret. You say, they do.','Oswald',32,p.on(NAVY,TONER),'ls',1060,wt=500,sp=2)
QS=[['Name five fruits.','Count down from twenty in twos.','Spell your first name backwards.','Name four things that are yellow.','Say the months backwards from December.','Name five animals that can fly.','Say six words that rhyme with fly.','Name three things you can wax.','Count to ten in any other language.','Name the guests at this table, in order.'],
 ['Name five vegetables.','Count down from thirty in threes.','Spell your street name backwards.','Name four things that are red.','Say the days backwards from Sunday.','Name five countries starting with S.','Say six words that rhyme with wax.','Name three things you can paint.','Name five things in a garage.','Name every dish on the table tonight.']]
def card(p,n):
    c1=(RED,NAVY)[n];c2=(NAVY,RED)[n]
    enso(p,1360,260,170,c1,52)
    p.text(90,260,'Crane','CaveatBrush',230,INK,'ls',1000);p.text(110,420,'stance','CaveatBrush',190,c1,'ls',1000)
    p.text(1360,280,'AB'[n],'Bevan',120,c2,'mm')
    p.para(90,560,'For two. Your partner reads you a line from their card. Stand up, lift one knee and raise your arms like the crane. Answer before your foot touches down. Hold a chair if you need to.','PatrickHand',52,1480,INK,1.22)
    p.box(90,880,1570,1190,INK,4,10)
    p.text(130,935,'BONSAI FOR THE FOOD, OUT OF FIVE','Oswald',32,c1,'ls',600,wt=600,sp=3)
    for i in(0,1):
        for q in range(5):bonsai(p,860+q*150,DISH['y'][i]+14,.82)
    p.text(90,1280,'READ THESE TO YOUR PARTNER','Oswald',40,c2,'ls',900,wt=600,sp=5)
    p.text(1570,1280,'0    1    2','Oswald',40,c2,'rs',wt=600)
    p.lines([(90,1305,1570,1305)],INK,3)
    for r,t in enumerate(QS[n]):
        y=1375+r*80
        p.text(90,y,f'{r+1}.','Oswald',44,c1,'ls',wt=600);p.text(160,y,t,'PatrickHand',50,INK,'ls',1100)
        for j in range(3):x=1340+j*86;p.box(x,y-44,x+48,y+4,INK,3,6)
    y=2160
    p.lines([(90,y-40,1570,y-40)],INK,3)
    p.para(90,y+20,'Two for an answer on one leg. One if your foot went down. Most points picks the film.','PatrickHand',44,1050,INK,1.2)
    p.text(1340,y+50,'TOTAL','Oswald',36,INK,'rs',wt=600);p.box(1370,y-10,1570,y+70,INK,5,8)
    p.text(830,2330,'Balance first. Then dinner. Then the film.','CaveatBrush',58,c1,'ms',1480)
IST=['beach','daniel','miyagi','ref','sunset','practice'];ICR=[(.12,.0,.88,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.1,1,1),(.0,.06,1,.94),(.05,.0,.95,1)];IG=[1.0,1.02,1.05,1.05,1.0,1.08]
BELT=['white','yellow','orange','green','brown','black']
def invite(k):
    p=Page(IW,IH,(178,46,44),2240+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.lines([(0,1880,IW,1840),(60,0,40,IH)],p.on((240,236,226),TONER),14)
    p.block(90,90,990,1830,(250,250,246),8,1.);p.box(115,115,965,1805,NAVY,4,6)
    p.text(540,220,'ALL VALLEY','Bevan',100,p.on(NAVY,TONER),'ms',780)
    p.text(540,290,'KARATE CHAMPIONSHIP. DINNER DIVISION','Oswald',34,INK,'ms',780,wt=600,sp=3)
    p.text(540,360,'ENTRY FORM','Oswald',44,p.on(RED,TONER),'ms',780,wt=600,sp=16)
    p.photo(S(IST[k]),ICR[k],600,338,540,610,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,850,'Dinner and a film. Bring your appetite.','CaveatBrush',56,INK,'ms',780)
    p.text(170,1000,'COMPETITOR','Oswald',30,INK,'ls',wt=600,sp=3);p.lines([(170,1110,910,1110)],INK,2)
    p.text(170,1190,'FIGHTING AS '+CAST[k]['n'].upper(),'Oswald',32,p.on(RED,TONER),'ls',740,wt=600,sp=2)
    p.text(170,1280,'BELT','Oswald',30,INK,'ls',wt=600,sp=3)
    for j,b in enumerate(BELT):
        x=280+j*110;p.box(x,1250,x+34,1284,INK,3,4);p.text(x+17,1320,b,'Oswald',28,INK,'ma',100,wt=500)
    for y,s in((1500,'SENSEI'),(1610,'BOUT')):p.text(170,y,s,'Oswald',30,INK,'ls',150,wt=600,sp=2);p.lines([(330,y+16,910,y+16)],INK,2)
    p.stamp('ENTRY ACCEPTED',540,1740,-4,64,RED,'Oswald',600,.8)
    return p
TABLE=(150,60,40);ORDER='soba|honey ginger|mochi|spaghetti|bonsai|chips'
META={'host':'the one who says you do, no questions','door':('Door sign: the handyman','The handyman\'s wooden sign: Miyagi, knock once, repairs, bonsai and other lessons, over a sunset training session. Shoes off at the door, mind the bonsai, balance is key.'),'show':('Mr Miyagi\'s chores list','Chores for Daniel-san, pinned to the fence: wax the cars, sand the floor, paint the fence, paint the house, catch a fly with chopsticks, trim the bonsai, with the hand moves drawn in and Daniel\'s notes'),'place':('Headband place cards with a secret job','Six headbands with a round photo and the guest\'s name written on the band, and their training on the back'),'game':('Crane stance','Stand on one leg and answer ten quick lines your partner reads out, two points on one leg, with bonsai for the food'),'whole':'The Karate Kid kit laid out flat: the handyman\'s door sign, Mr Miyagi\'s chores list, headband place cards, a crane stance card and a tournament entry invite','inside':['The handyman\'s sign for the door','Mr Miyagi\'s chores list','A headband and a secret job for each guest','A crane stance card for every two guests','A tournament entry form invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
