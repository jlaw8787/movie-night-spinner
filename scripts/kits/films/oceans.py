"""Ocean's Eleven (2001). Danny Ocean gets out of prison and puts together eleven people to rob the vault under three Las Vegas casinos on fight night.
Showpiece: the crew's job sheet on a legal pad. Door: the high limit room sign. Place: a casino chip with the photo in the middle. Game: higher or lower with a deck of cards. Invite: a casino comp voucher."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Ocean's Eleven (2001)";KEY='ocean-s-eleven-2001';PRE='oe'
STILLS={
 'danny':(13,),
 'rusty':(37,),
 'linus':(9,),
 'tess':(42,),
 'benedict':(20,),
 'reuben':(44,),
 'fountain':(15,),
 'bar':(30,),
 'malloys':(10,),
 'saul':(28,),
 'truck':(45,)
}
CREDIT="Ocean's Eleven (2001), Warner Bros. Still via TMDB.";SHORT="Ocean's Eleven (2001). Still via TMDB."
INK=(24,22,26);WINE=(128,22,34);DWINE=(70,12,22);GOLD=(200,160,72);FELT=(22,90,62);DFELT=(14,58,40);CREAM=(248,242,226);PAD=(250,238,150);SKY=(40,70,120)
CHIP=[WINE,(26,40,92),(22,90,62),(20,20,24),(196,112,30),(92,40,120)]
S=lambda i:f'oe-{i}'
CAST=[dict(n='Danny Ocean',st='danny',crop=(0.18,0.03,0.5,0.6),g=1.05,role='THE PLAN',val='$5,000',job='You have just got out and you already have a plan. Hold the room. Answer every question with a question, and smile while you do it.'),
 dict(n='Rusty Ryan',st='rusty',crop=(0.38,0.16,0.72,0.8),g=1.0,role='THE RIGHT HAND',val='$1,000',job='You are never seen without something to eat. Have food in your hand all night. Finish other people\'s sentences, correctly.'),
 dict(n='Linus Caldwell',st='linus',crop=(0.22,0.0,0.5,0.46),g=1.1,role='THE PICKPOCKET',val='$500',job='You are new to the crew and keen to prove it. Ask the host what your job is, twice. Quietly lift a napkin from someone and give it back at dessert.'),
 dict(n='Tess Ocean',st='tess',crop=(0.34,0.1,0.66,0.56),g=1.0,role='THE CURATOR',val='$25,000',job='You run the art gallery and you are nobody\'s prize. Be unimpressed by every plan announced tonight. Then pick the best one.'),
 dict(n='Terry Benedict',st='benedict',crop=(0.14,0.02,0.4,0.44),g=1.1,role='THE HOUSE',val='$100,000',job='You own the place and you know it. Count everything on the table out loud. If anyone leaves the room, ask where they are going.'),
 dict(n='Reuben Tishkoff',st='reuben',crop=(0.36,0.0,0.62,0.46),g=1.0,role='THE MONEY',val='$10,000',job='You are paying for this whole job and you want it on record. Tell one story about the old Las Vegas. Ask what everything costs.')]
stock=lambda k:CREAM
NAME=dict(x=580,y=290,w=540,s=112)
GSTOCK=[CREAM,(240,238,228)]
DISH=dict(x=150,y=(1055,1145),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1215,w=620,s=104,f='felt',rot=-1,col=[24,22,26],a='m'),host=dict(x=380,y=1430,w=500,s=72),day=dict(x=380,y=1535,w=300,s=72),time=dict(x=800,y=1535,w=160,s=72))
def chip(p,cx,cy,r,col,edge=True,line=None):
    """a casino chip seen from above: a coloured disc, six white edge spots and an inner ring"""
    if not p.low:p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),col,1.)
    if edge:
        for i in range(6):
            a=i*np.pi/3+np.pi/6;P=[(cx+r*np.cos(a+t),cy+r*np.sin(a+t)) for t in np.linspace(-.22,.22,8)]+[(cx+r*.76*np.cos(a+t),cy+r*.76*np.sin(a+t)) for t in np.linspace(.2,-.2,8)]
            if not p.low:p.draw(lambda d,P=P:d.polygon(P,fill=255),(248,244,236),1.)
            else:p.draw(lambda d,P=P:d.polygon(P,outline=255,width=3),TONER)
    p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=max(3,int(r*.04))),line or p.on(INK,TONER))
    p.draw(lambda d:d.ellipse((cx-r*.68,cy-r*.68,cx+r*.68,cy+r*.68),outline=255,width=max(2,int(r*.03))),p.on((248,244,236),TONER))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else DWINE,1201,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.box(110,110,2370,3398,p.on(GOLD,TONER),8,20);p.box(140,140,2340,3368,p.on(GOLD,TONER),3,16)
    p.text(1240,430,'HIGH LIMIT','Limelight',250,p.on(GOLD,TONER),'ms',2000)
    p.text(1240,600,'PRIVATE ROOM. PLAYERS ONLY','JosefinSans',80,p.on(CREAM,TONER),'ms',2000,wt=600,sp=8)
    p.photo(S('fountain'),(.0,.0,1,1),1840,1035,1240,1300,-1.2,1.05,border=24,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Minimum bet: one good story.','Phones face down. The cameras are ours tonight.','Nobody leaves before the fountains.','The house does not always win.')):p.text(1240,2110+i*140,t,'DMSerifDisplay',90,p.on(CREAM,TONER),'ms',2000)
    for i,c in enumerate(CHIP[:5]):chip(p,640+i*300,2830,110,c)
    p.lines([(600,3060,1880,3060)],p.on(GOLD,TONER),4)
    p.text(1240,3200,'OCEAN\'S ELEVEN TONIGHT, WITH DINNER','Limelight',86,p.on(GOLD,TONER),'ms',2000)
    return p.out('door-black' if low else 'door')
CREW=[('Danny Ocean','the plan','just out. has his own reasons'),('Rusty Ryan','right hand','teaching poker to celebrities'),('Reuben Tishkoff','the money','has a score to settle with Benedict'),('Frank Catton','inside man','dealing cards on the floor'),('Saul Bloom','the rich foreigner','box of jewels into the vault'),('Basher Tarr','explosives','the pinch. lights out, whole city'),('Livingston Dell','the cameras','sweating already'),('The Amazing Yen','the trolley','small spaces, no talking'),('Virgil Malloy','the van','arguing with Turk'),('Turk Malloy','the van','arguing with Virgil'),('Linus Caldwell','the pickpocket','gaming commission badge')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else DFELT,1203,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def pad(q):
        if not q.low:q.block(0,0,1820,170,(150,30,40),0)
        q.lines([(150,170,150,2700)],q.on((214,110,110),TONER),3)
        q.lines([(0,y,1820,y) for y in range(330,2700,104)],q.on((140,170,210),(210,210,210)),2)
        q.hand(190,300,'THE JOB.  eleven of us',font='PermanentMarker',size=110,col=INK,seed=1,w=1500)
        q.hand(190,422,'bellagio. mirage. mgm grand. one vault under all three.',size=74,col=BIRO,seed=2,w=1560)
        q.hand(190,526,'fight night. over $150 million down there.',size=74,col=BIRO,seed=3,w=1560)
        for i,(n,j,t) in enumerate(CREW):
            y=330+104*(4+i)-12
            q.hand(170,y,f'{i+1}.',size=62,col=PENCIL,seed=10+i,w=90)
            q.hand(270,y,n,size=70,col=INK,seed=20+i,w=560,bold=2)
            q.hand(840,y,j,size=66,col=BIRO,seed=30+i,w=380)
            q.hand(1230,y,t,size=56,col=PENCIL,seed=40+i,w=560)
        q.hand(190,1982,'Stick to the plan. No one gets hurt.',size=84,col=RED,seed=60,w=1400,rot=-1)
        q.hand(190,2086,'If it goes wrong, walk away. Do not run.',size=76,col=RED,seed=61,w=1400,rot=-1)
        q.hand(190,2294,'Tess is not part of the job.',size=70,col=PENCIL,seed=62,w=800)
        q.hand(260,2398,'(she is part of the job)',size=64,col=PENCIL,seed=63,w=700)
    p.slip(1150,1500,1820,2700,-1.5,PAD,pad,1211,torn=True)
    p.photo(S('danny'),(.0,.0,1,1),760,428,1740,2560,5,1.05,border=16,tapes=((0,-1,90),))
    p.photo(S('truck'),(.0,.0,1,1),760,428,700,3150,-3,1.0,border=16,tapes=((-.85,-1,-30),))
    p.photo(S('saul'),(.0,.0,1,1),760,428,1700,3120,3,1.0,border=16,tapes=((.85,-1,30),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,p.on(WINE,TONER),4,10)
    cx,cy,r=290,F//2,215;col=CHIP[k]
    chip(p,cx,cy,r,col)
    p.cut(S(c['st']),c['crop'],250,250,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((cx-127,cy-127,cx+127,cy+127),outline=255,width=6),p.on(GOLD,TONER))
    p.lines([(580,360,CW-90,360)],INK,3)
    p.text(580,425,c['role']+'. '+c['n'].upper(),'JosefinSans',36,p.on(WINE,TONER),'ls',520,wt=700)
    p.text(580,482,'One of eleven. Las Vegas','DMSerifDisplay',36,INK,'ls',520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,30,FELT,0)
    p.text(60,140,'Your part in the job','Limelight',64,p.on(WINE,TONER),'ls',720);p.text(CW-60,134,c['n'].upper(),'JosefinSans',32,INK,'rs',360,wt=700)
    p.lines([(60,168,CW-60,168)],INK,3)
    job(p,c,60,240,1060,48,'DMSerifDisplay');p.text(60,508,'Tell no one. Not even the person next to you.','DMSerifDisplay',34,p.on(FELT,TONER),'ls',1060)
def suit(p,x,y,s,k,col):
    if k==0:P=[(x,y-s),(x+s*.8,y),(x,y+s),(x-s*.8,y)];p.draw(lambda d:d.polygon(P,fill=255),col)
    elif k==1:p.draw(lambda d:[d.ellipse((x-s,y-s*.75,x,y+s*.25),fill=255),d.ellipse((x,y-s*.75,x+s,y+s*.25),fill=255),d.polygon([(x-s*.98,y-s*.15),(x+s*.98,y-s*.15),(x,y+s)],fill=255)],col)
    elif k==2:p.draw(lambda d:[d.ellipse((x-s*.4,y-s,x+s*.4,y-s*.2),fill=255),d.ellipse((x-s*.95,y-s*.35,x-s*.15,y+s*.45),fill=255),d.ellipse((x+s*.15,y-s*.35,x+s*.95,y+s*.45),fill=255),d.polygon([(x,y),(x-s*.3,y+s),(x+s*.3,y+s)],fill=255)],col)
    else:p.draw(lambda d:[d.ellipse((x-s,y-s*.25,x,y+s*.75),fill=255),d.ellipse((x,y-s*.25,x+s,y+s*.75),fill=255),d.polygon([(x-s*.98,y+s*.15),(x+s*.98,y+s*.15),(x,y-s)],fill=255),d.polygon([(x,y+s*.3),(x-s*.3,y+s*1.05),(x+s*.3,y+s*1.05)],fill=255)],col)
def card(p,n):
    c1=(WINE,FELT)[n];c2=(FELT,WINE)[n]
    for i,k in enumerate((3,1,2,0)):suit(p,250+i*110,190,40,k,c1 if i%2==0 else INK)
    p.text(GW/2+130,230,'HIGHER','Limelight',130,c1,'ms',900)
    p.text(GW/2+130,330,'or lower','PinyonScript',110,c2,'ms',700)
    p.text(GW/2,430,'A GAME FOR TWO WITH ONE DECK OF CARDS. ACES ARE HIGH','JosefinSans',36,INK,'ms',1480,wt=700)
    p.para(90,520,'Deal one card face up. Your partner calls higher or lower, then you turn the next card. Right, and they win a chip for this run. Wrong, and the run is gone. They may stop and bank any time. The same card twice goes to the house. Five runs each, then swap who deals.','DMSerifDisplay',44,1480,INK,1.32)
    p.block(90,880,1570,1210,FELT,14,1.);p.box(90,880,1570,1210,p.on(GOLD,TONER),4,14)
    p.text(150,960,'POKER CHIPS FOR THE FOOD, OUT OF FIVE','JosefinSans',36,p.on(GOLD,TONER),'ls',900,wt=700)
    if not p.low:
        for i in(0,1):p.block(140,DISH['y'][i]-48,720,DISH['y'][i]+16,CREAM,8,1.)
    for i in(0,1):
        for q in range(5):chip(p,960+q*118,DISH['y'][i]-16,42,CHIP[(q+i)%6],line=p.on((240,240,240),TONER))
    y=1330;X=[90,330,560,790,1020,1250]
    p.text(X[0],y,'RUN','JosefinSans',36,c1,'ls',wt=700)
    for j in range(5):p.text(X[j+1]+90,y,'CALL '+str(j+1),'JosefinSans',30,c1,'ms',200,wt=700)
    p.text(1520,y,'BANKED','JosefinSans',30,c1,'ms',200,wt=700)
    p.lines([(90,y+22,1570,y+22)],INK,3)
    for r in range(5):
        yy=y+130+r*125;p.text(X[0]+30,yy,str(r+1),'Limelight',60,INK,'ls')
        for j in range(5):p.box(X[j+1]+20,yy-70,X[j+1]+160,yy+20,INK,3,8);p.text(X[j+1]+90,yy-8,'H    L','DMSerifDisplay',40,(150,150,150),'ms')
        chip(p,1520,yy-26,46,p.on(CREAM,(250,250,250)),False)
    yy=y+130+5*125+20;p.lines([(90,yy-60,1570,yy-60)],INK,3);p.text(1400,yy+20,'TOTAL CHIPS','JosefinSans',38,INK,'rs',wt=700);p.box(1440,yy-40,1600,yy+40,INK,5,8)
    p.text(90,yy+120,'Most chips picks the film. Fewest chips clears the table, like a good dealer.','DMSerifDisplay',40,c1,'ls',1480)
IST=['fountain','bar','malloys','saul','reuben','rusty'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.15,.0,.95,1)];IG=[1.05,1.15,1.0,1.0,1.0,1.0]
NO=['No. 0011','No. 0150','No. 0003','No. 1960','No. 2001','No. 0006']
def invite(k):
    p=Page(IW,IH,DWINE,1240+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    for x in range(-40,IW+80,70):p.draw(lambda d,x=x:d.line((x,0,x+300,IH),fill=255,width=3),(96,20,32),.6)
    p.block(100,100,980,1820,CREAM,18,1.);p.box(126,126,954,1794,GOLD,4,12)
    p.text(540,250,'COMPLIMENTARY','Limelight',92,WINE,'ms',760)
    p.text(540,320,'COMP VOUCHER. ONE GUEST. ONE NIGHT ONLY','JosefinSans',32,INK,'ms',760,wt=700)
    p.photo(S(IST[k]),ICR[k],700,394,540,600,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,900,'Dinner, drinks and Ocean\'s Eleven.','DMSerifDisplay',46,INK,'ms',760)
    p.text(540,960,'Charged to the house. Not redeemable for cash.','DMSerifDisplay',38,(90,80,80),'ms',760)
    p.text(540,1040,'ISSUED TO','JosefinSans',30,WINE,'ms',300,wt=700)
    p.lines([(230,1240,850,1240)],INK,3)
    p.text(540,1305,'PLAYING AS '+CAST[k]['n'].upper()+'. '+CAST[k]['role'],'JosefinSans',30,WINE,'ms',760,wt=700)
    for y,s in((1430,'HOST'),(1535,'VALID')):p.text(200,y,s,'JosefinSans',30,INK,'ls',160,wt=700);p.lines([(380,y+16,880,y+16)],INK,3)
    p.lines([(x,1620,x+18,1620) for x in range(130,950,34)],(150,150,150),3)
    rng=np.random.default_rng(k+9);xs=np.cumsum(rng.integers(8,22,46))+200
    p.lines([(x,1660,x,1750) for x in xs if x<700],INK,int(rng.integers(3,7)))
    p.text(900,1740,NO[k],'CourierPrime-Bold',40,INK,'rs',260)
    return p
TABLE=(18,62,44);ORDER='shrimp|martini|rib eye|chips|sundae|soup'
META={'host':'the one with the plan','door':('Door sign: the high limit room','A high limit room sign over the Bellagio fountains: minimum bet one good story, phones face down, nobody leaves before the fountains. Ocean\'s Eleven tonight.'),'show':('The crew\'s job sheet','The job sheet on a yellow legal pad: Bellagio, Mirage and MGM Grand, one vault, fight night, and all eleven of the crew with who does what'),'place':('Casino chip place cards with a secret job','Six casino chips with a photo in the middle and your part in the job on the back'),'game':('Higher or lower','A deck of cards, five runs each, call higher or lower and bank your chips before it goes wrong, then poker chips for the food'),'whole':'The Ocean\'s Eleven kit laid out flat: the high limit room sign, the crew\'s job sheet, casino chip place cards, a higher or lower card and a comp voucher invite','inside':['A high limit room sign for the door','The crew\'s job sheet','A casino chip and a secret part in the job for each guest','A higher or lower card for every two guests','A comp voucher invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
