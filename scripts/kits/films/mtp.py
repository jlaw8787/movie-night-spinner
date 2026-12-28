"""Meet the Parents (2000). A nurse from Chicago spends a weekend on Long Island with his girlfriend's family, hoping to ask her father for his blessing. Her father is retired, says he was a florist, and owns a lie detector.
Showpiece: the lie detector report from Jack's basement, chart and all. Door: the Byrnes family house plaque. Place: a cat collar with its round tag. Game: dream job, guess your partner's in three tries. Invite: a wedding style reply card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Meet the Parents (2000)";KEY='meet-the-parents-2000';PRE='mp'
STILLS={
 'greg':(6,),
 'jack':(3,),
 'pam':(15,),
 'kevin':(12,),
 'detector':(2,),
 'ring':(14,),
 'dark':(16,),
 'shake':(11,)
}
CREDIT="Meet the Parents (2000), Universal Pictures and DreamWorks Pictures. Still via TMDB.";SHORT='Meet the Parents (2000). Still via TMDB.'
INK=(26,30,40);NAVY=(30,46,82);RUST=(170,78,40);MUST=(212,160,60);CREAM=(248,244,234);RED=(176,32,36);GRID=(214,120,110);CHART=(250,246,236);SAGE=(150,164,150);STEEL=(196,200,206)
S=lambda i:f'mp-{i}'
CAST=[dict(n='Greg Focker',st='greg',crop=(0.3,0,0.86,1),g=1.05,role='THE BOYFRIEND',job='You are a nurse and you are proud of it. Agree with anyone older than you, a little too quickly. Tell one story that goes on for slightly too long.'),
 dict(n='Jack Byrnes',st='jack',crop=(0.14,0.0,0.47,0.6),g=1.05,role='THE FATHER',job='You are retired and you used to work with flowers. Watch one guest closely all night. Ask a follow up question to every answer they give.'),
 dict(n='Pam Byrnes',st='pam',crop=(0.44,0.08,0.62,0.4),g=1.05,role='THE GIRLFRIEND',job='You love everyone at this table and you want them all to get along. Change the subject whenever things get tense. Smile at your father.'),
 dict(n='Kevin Rawley',st='kevin',crop=(0.56,0.0,0.92,0.64),g=1.05,role='THE EX',job='You are relaxed, kind and good at everything, which somehow makes it worse. Mention something you built with your own hands.'),
 dict(n='The Lie Detector',st='detector',crop=(0.22,0.32,0.56,0.92),g=1.1,role='THE MACHINE',job='You only ever ask yes or no questions. Ask three guests one each. Raise an eyebrow at every answer, then write something down.'),
 dict(n='The Ring',st='ring',crop=(0.08,0.3,0.36,0.8),g=1.15,role='THE RING',job='You were lost with the luggage and you are waiting for the right moment. Clear your throat whenever anyone says the word love.')]
stock=lambda k:CREAM
NAME=dict(x=600,y=300,w=520,s=112)
GSTOCK=[CREAM,(240,242,244)]
DISH=dict(x=640,y=(345,440),w=540,s=36)
FIELDS=dict(guest=dict(x=540,y=1200,w=620,s=100,f='felt',rot=-1,col=[26,30,40],a='m'),host=dict(x=330,y=1550,w=560,s=70),day=dict(x=330,y=1660,w=300,s=70),time=dict(x=780,y=1660,w=180,s=70))
def solid(p,fn,fill,edge,w=5):
    if not p.low:p.draw(fn,fill,1.)
    im=Image.new('L',(p.W,p.H),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on(edge,TONER),.95)
def cat(p,cx,cy,s=1.,fill=(176,172,170),edge=INK):
    """a fluffy cat sitting, seen from behind its shoulder: body, head, two ears and a curled tail"""
    def f(d):
        d.ellipse((cx-22*s,cy-14*s,cx+22*s,cy+30*s),fill=255)
        d.ellipse((cx-16*s,cy-40*s,cx+16*s,cy-10*s),fill=255)
        d.polygon([(cx-15*s,cy-30*s),(cx-13*s,cy-50*s),(cx-3*s,cy-38*s)],fill=255);d.polygon([(cx+15*s,cy-30*s),(cx+13*s,cy-50*s),(cx+3*s,cy-38*s)],fill=255)
        d.arc((cx+4*s,cy+2*s,cx+44*s,cy+34*s),300,100,fill=255,width=int(8*s))
    solid(p,f,fill,edge,max(3,int(2*s)))
    for a in(-1,1):p.draw(lambda d,a=a:d.ellipse((cx+a*7*s-2.5*s,cy-28*s,cx+a*7*s+2.5*s,cy-23*s),fill=255),p.on((40,120,170),TONER))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (214,206,190),1801,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    solid(p,lambda d:d.rounded_rectangle((300,170,2180,1060),80,fill=255),NAVY,INK,10)
    p.box(350,220,2130,1010,p.on(CREAM,TONER),5,56)
    p.text(1240,480,'THE','DMSerifDisplay',110,p.on(MUST,TONER),'ms',800)
    p.text(1240,760,'Byrnes','DMSerifDisplay',330,p.on(CREAM,TONER),'ms',1600)
    p.text(1240,900,'LONG ISLAND, NEW YORK','JosefinSans',62,p.on(MUST,TONER),'ms',1500,wt=600,sp=14)
    p.photo(S('shake'),(.0,.0,1,1),1960,1102,1240,1760,-1.5,1.05,border=26,tapes=((-.9,-1,-30),(.9,-1,30)))
    for i,t in enumerate(('Please keep the cat inside.','Do not use the downstairs toilet.','Smile. You may be on camera.')):p.text(1240,2600+i*130,t,'DMSerifDisplay',96,INK,'ms',2100)
    for k in range(5):cat(p,760+k*240,3080,2.8,fill=(176,172,170))
    p.text(1240,3360,'MEET THE PARENTS TONIGHT, WITH DINNER','JosefinSans',72,p.on(NAVY,TONER),'ms',2200,wt=700,sp=8)
    return p.out('door-black' if low else 'door')
QS=[('Is your first name Greg?','YES','it is not. see file.'),('Are you a nurse?','YES','male nurse. noted.'),('Do you love my daughter?','YES','steady.'),('Do you like cats?','YES','big spike'),('Have you ever lied to make a good impression?','NO','off the chart'),('Did you pack your own bag?','YES','bag lost. convenient.')]
def trace(q,x0,x1,y,amp,seed,spikes):
    r=np.random.default_rng(seed);xs=np.arange(x0,x1,4);n=len(xs)
    v=np.cumsum(r.normal(0,1,n));v=(v-np.convolve(v,np.ones(41)/41,'same'));v=v/np.abs(v).max()*amp*.35+np.sin(xs/37.)*amp*.4
    for sx,h in spikes:v+=h*amp*np.exp(-((xs-sx)/40.)**2)*np.sin((xs-sx)/9.)
    q.lines([(xs[i],y+v[i],xs[i+1],y+v[i+1]) for i in range(n-1)],INK,4)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (88,74,62),1803,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def rec(q):
        q.text(80,140,'POLYGRAPH EXAMINATION RECORD','CourierPrime-Bold',72,INK,'ls',1840)
        q.lines([(80,180,1920,180)],INK,4)
        for i,(a,b) in enumerate((('SUBJECT','FOCKER, G.'),('EXAMINER','J. BYRNES, RETIRED (FLOWERS)'),('LOCATION','THE BASEMENT'),('PURPOSE','SUITABILITY'))):
            q.text(80+(i%2)*940,270+(i//2)*80,a,'CourierPrime-Bold',42,INK,'ls');q.text(360+(i%2)*940,270+(i//2)*80,b,'CourierPrime-Regular',42,INK,'ls',560)
        q.lines([(80,440,1920,440)],INK,2)
        y=530
        for i,(a,b,c) in enumerate(QS):
            q.text(80,y,f'Q{i+1}.','CourierPrime-Bold',46,INK,'ls');q.text(200,y,a,'CourierPrime-Regular',46,INK,'ls',1080);q.text(1310,y,b,'CourierPrime-Bold',46,INK,'ls')
            q.hand(1450,y+6,c,size=70,col=RED,seed=30+i,w=460);y+=110
        q.text(80,y+40,'RESULT','CourierPrime-Bold',46,INK,'ls')
        q.stamp('OUTSIDE THE CIRCLE OF TRUST',1000,y+150,-4,84,RED,'JosefinSans',700)
    p.slip(1240,880,2040,1500,-1.2,(252,252,248),rec,1811)
    def chart(q):
        if not q.low:
            q.lines([(x,0,x,860) for x in range(0,2300,40)],GRID,1);q.lines([(0,y,2300,y) for y in range(0,860,40)],GRID,1)
            q.lines([(x,0,x,860) for x in range(0,2300,200)],GRID,3)
        for j,(t,y) in enumerate((('PNEUMO',200),('GSR',440),('CARDIO',680))):
            q.text(30,y-120,t,'CourierPrime-Bold',36,INK,'ls')
        X=[330+i*320 for i in range(6)];sp={3:1.6,4:2.4,5:1.2}
        for j,y in enumerate((200,440,680)):trace(q,160,2280,y,90,7+j,[(X[i],sp[i]*(1 if j else .6)) for i in sp])
        for i,x in enumerate(X):
            q.lines([(x,40,x,820)],RED,3);q.text(x+12,80,f'Q{i+1}','CourierPrime-Bold',40,q.on(RED,TONER),'ls')
        q.hand(1950,810,'he is lying.',size=80,col=RED,seed=81,w=330)
    p.slip(1240,2120,2300,860,2,CHART,chart,1813)
    p.photo(S('detector'),(.0,.0,1,1),900,506,720,3070,-3,1.05,border=16,tapes=((0,-1,90),))
    p.photo(S('dark'),(.0,.0,1,1),900,506,1760,3090,3,1.15,border=16,tapes=((0,-1,86),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    solid(p,lambda d:d.rounded_rectangle((-20,60,560,150),20,fill=255),NAVY,INK,5)
    p.lines([(0,78,560,78),(0,132,560,132)],p.on(MUST,(150,150,150)),2)
    solid(p,lambda d:d.rounded_rectangle((380,48,470,162),10,fill=255),STEEL,INK,5)
    p.draw(lambda d:d.ellipse((268,150,312,194),outline=255,width=8),p.on((120,124,130),TONER))
    solid(p,lambda d:d.ellipse((120,190,460,530),fill=255),STEEL,INK,6)
    p.cut(S(c['st']),c['crop'],290,290,290,360,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((145,215,435,505),outline=255,width=5),p.on((120,124,130),TONER))
    p.text(600,190,c['role'],'JosefinSans',36,p.on(RUST,TONER),'ls',520,wt=700,sp=4)
    p.lines([(600,330,CW-60,330)],INK,3)
    p.text(600,398,c['n'].upper(),'JosefinSans',38,INK,'ls',520,wt=700,sp=2)
    p.text(600,456,'If found, return to the Byrnes','DMSerifDisplay',36,INK,'ls',520)
def back(p,k,c):
    p.text(60,130,'For your eyes only','DMSerifDisplay',66,p.on(NAVY,TONER),'ls',700);p.text(CW-60,126,c['n'].upper(),'JosefinSans',30,INK,'rs',380,wt=700,sp=2)
    p.lines([(60,160,CW-60,160)],INK,3)
    job(p,c,60,236,1060,48,'DMSerifDisplay')
    p.text(60,505,'Do not let the cat out. Do not let this out either.','DMSerifDisplay',36,p.on(RUST,TONER),'ls',1060)
RD=[('Your dream job','Pick a real job you would love.'),('Your worst job','The job you would be terrible at.'),('Jack would approve','A job a strict father would like.')]
def card(p,n):
    c1=(NAVY,RUST)[n];c2=(RUST,NAVY)[n]
    p.text(80,230,'Dream','DMSerifDisplay',190,c1,'ls',480);p.text(80,400,'Job','DMSerifDisplay',190,c1,'ls',480)
    p.box(600,180,1610,480,INK,4,18)
    p.text(640,245,'CATS FOR THE FOOD, OUT OF FIVE','JosefinSans',34,c2,'ls',840,wt=700,sp=3)
    for i in(0,1):
        for q in range(5):cat(p,1240+q*70,DISH['y'][i]-10,1.0)
    p.lines([(90,540,1570,540)],INK,3)
    p.text(90,620,'GUESS YOUR PARTNER\'S IN THREE TRIES. FOR TWO','JosefinSans',38,INK,'ls',1480,wt=700,sp=3)
    p.para(90,700,'Each of you writes a secret job for the round and covers it with a hand. Take turns. Before each guess, ask two yes or no questions. Right on the first guess scores three, second scores two, third scores one.','DMSerifDisplay',44,1480,INK,1.3)
    y=1020
    for r,(t,h) in enumerate(RD):
        yy=y+r*350
        p.block(90,yy,1570,yy+310,(255,255,255),14,.55) if not p.low else p.box(90,yy,1570,yy+310,INK,3,14)
        p.text(120,yy+70,f'ROUND {r+1}. {t.upper()}','JosefinSans',40,c1,'ls',900,wt=700,sp=2);p.text(120,yy+125,h,'DMSerifDisplay',40,INK,'ls',900)
        p.text(120,yy+215,'MY SECRET JOB','JosefinSans',32,INK,'ls',wt=700,sp=2);p.lines([(420,yy+222,980,yy+222)],(120,120,120),2)
        for g in range(3):
            x=1060+g*170;p.text(x+60,yy+90,f'GUESS {g+1}','JosefinSans',28,INK,'ms',wt=700);p.box(x+20,yy+120,x+100,yy+200,INK,3,8)
        p.text(1320,yy+270,'POINTS','JosefinSans',28,INK,'ls',wt=700);p.box(1460,yy+215,1540,yy+290,INK,3,8)
    y=2100;p.text(90,y,'TOTAL','JosefinSans',44,c1,'ls',wt=700,sp=3);p.box(300,y-60,420,y+20,INK,5,8)
    p.text(1570,y,'Most points picks the film. The loser asks for the blessing.','DMSerifDisplay',40,INK,'rs',1100)
    p.text(830,2250,'Jack checks every answer. Jack checks it twice.','DMSerifDisplay',40,c2,'ms',1480)
IST=['shake','greg','kevin','jack','pam','ring'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.1,.0,.9,.8),(.0,.0,1,1)];IG=[1.05,1.05,1.05,1.05,1.05,1.15]
INT=['the cat stays inside','bring your own luggage','keep well away from the altar','pam says just be yourself','the pool is for volleyball','do not flush downstairs']
def invite(k):
    p=Page(IW,IH,(208,214,206),1840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(80,120,1000,1820,CREAM,6,1.);p.box(115,155,965,1785,p.on(MUST,TONER),3,4);p.box(130,170,950,1770,p.on(MUST,TONER),2,4)
    p.text(540,320,'Kindly reply','PinyonScript',120,p.on(NAVY,TONER),'ms',780)
    p.text(540,400,'BY THE END OF THE WEEK','JosefinSans',34,INK,'ms',760,wt=600,sp=8)
    p.photo(S(IST[k]),ICR[k],620,350,540,640,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,940,'Dinner and a film with the family','DMSerifDisplay',48,INK,'ms',780)
    p.text(540,1010,'on Long Island, more or less','DMSerifDisplay',40,INK,'ms',780)
    p.text(170,1200,'M','PinyonScript',90,INK,'ls');p.lines([(240,1220,880,1220)],INK,2)
    for j,t in enumerate(('accepts with pleasure','declines, regretfully')):
        y=1300+j*70;p.box(250,y-40,290,y,INK,3);p.text(320,y,t,'DMSerifDisplay',40,INK,'ls')
    p.strike([(256,1280),(270,1300),(300,1250)],BIRO,8)
    p.text(540,1450,'SEATED AS '+CAST[k]['n'].upper(),'JosefinSans',32,p.on(RUST,TONER),'ms',760,wt=700,sp=3)
    for y,s in((1550,'HOST'),(1660,'WHEN')):p.text(170,y,s,'JosefinSans',30,INK,'ls',140,wt=700);p.lines([(320,y+16,900,y+16)],INK,2)
    p.hand(540,1745,INT[k],'WaitingfortheSunrise',46,PENCIL,.5,k,720,'m')
    return p
TABLE=(70,80,72);ORDER='milkshake|sirloin|salmon|tart|nachos|tuna|devilled'
META={'host':'the one who asks the questions','door':('Door sign: the Byrnes house plaque','The Byrnes family plaque over the handshake at the front door: please keep the cat inside, do not use the downstairs toilet, smile, you may be on camera. Meet the Parents tonight.'),'show':('The lie detector report','Jack\'s polygraph record from the basement: six questions for G. Focker, red notes on every answer, a chart with three wobbly traces and a stamp: outside the circle of trust'),'place':('Cat collar place cards with a secret job','Six cat collars with a round tag holding the photo, and your instructions on the back, for your eyes only'),'game':('Dream job','Write a secret job, your partner asks two yes or no questions before each of three guesses, three rounds, with cats for the food at the top'),'whole':'The Meet the Parents kit laid out flat: the Byrnes house plaque, the lie detector report, cat collar place cards, a dream job card and a reply card invite','inside':['The Byrnes house plaque for the door','Jack\'s lie detector report','A cat collar tag and a secret job for each guest','A dream job card for every two guests','A reply card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
