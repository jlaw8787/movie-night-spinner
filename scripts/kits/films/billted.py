"""Bill & Ted's Excellent Adventure (1989). Two San Dimas students about to flunk history borrow a time travelling phone booth and bring famous figures from history to their final oral report.
Showpiece: Mr Ryan's marking sheet for the final oral report, on a clipboard. Door: the school auditorium sign for the report. Place: a phone booth with the photo in its door. Game: excellent or bogus, history true or false, with a bonus for fixing the bogus ones. Invite: a phone booth dial card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Bill & Ted's Excellent Adventure (1989)";KEY='bill-ted-s-excellent-adventure-1989';PRE='bt'
STILLS={
 'pair':(2,),
 'rufus':(28,),
 'napoleon':(21,),
 'joan':(15,),
 'beethoven':(14,),
 'stage':(12,),
 'win':(19,),
 'socrates':(22,),
 'booth':(26,),
 'night':(20,),
 'hello':(0,)
}
CREDIT="Bill & Ted's Excellent Adventure (1989), Orion Pictures. Still via TMDB.";SHORT="Bill & Ted's Excellent Adventure (1989). Still via TMDB."
INK=(30,26,44);PURP=(98,52,150);TEAL=(18,150,160);PINK=(226,60,130);YEL=(250,206,60);BLUE=(36,64,150);SILV=(196,200,208);NIGHT=(36,30,70);PAPER=(250,250,244);LAV=(240,236,248);REDPEN=(200,36,46)
S=lambda i:f'bt-{i}'
CAST=[dict(n='Bill S. Preston, Esquire',st='pair',crop=(0.06,0.1,0.5,1.0),g=1.1,era='San Dimas, 1988',job='You are one half of Wyld Stallyns. Agree, loudly, with everything Ted says. Play a short air guitar solo whenever something good happens.'),
 dict(n='Ted Theodore Logan',st='pair',crop=(0.56,0.0,1.0,1.0),g=1.1,era='San Dimas, 1988',job='You are the other half of the band, and you are in danger of flunking. Say excellent at least five times tonight, and mean it every time.'),
 dict(n='Rufus',st='rufus',crop=(0.12,0.0,0.82,1.0),g=1.05,era='The year 2688',job='You are from the future and you know how tonight ends. Give one guest a slow, knowing nod. Refuse to explain it, however hard they ask.'),
 dict(n='Napoleon',st='napoleon',crop=(0.34,0.0,0.8,0.95),g=1.0,era='Austria, 1805',job='You are a great general and a terrible loser. Take every game very seriously. If you lose, sulk for one full minute, then ask about dessert.'),
 dict(n='Joan of Arc',st='joan',crop=(0.2,0.0,0.84,0.66),g=1.05,era='Orleans, 1429',job='You are brave, direct and used to being in charge. If the talk goes quiet, get the table on its feet for a short warm up, then sit down.'),
 dict(n='Beethoven',st='beethoven',crop=(0.5,0.0,1.0,1.0),g=1.05,era='The year 1810',job='You are a great composer who has just found the electric keyboard. Drum a tune on the table between courses, louder each time.')]
stock=lambda k:LAV
NAME=dict(x=430,y=320,w=680,s=116)
GSTOCK=[PAPER,(244,246,250)]
DISH=dict(x=150,y=(2222,2304),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1010,w=660,s=100,f='felt',rot=-1,col=[30,26,44],a='m'),host=dict(x=360,y=1190,w=520,s=66),day=dict(x=360,y=1285,w=300,s=66),time=dict(x=790,y=1285,w=160,s=66))
def solid(p,fn,fill,edge,w=5):
    """a flat shape: filled in colour, and an ink edge that also prints on the black only version"""
    if not p.low:p.draw(fn,fill,1.)
    im=Image.new('L',(p.W,p.H),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on(edge,TONER),.95)
def guitar(p,cx,cy,s,fill=PINK,rot=-35):
    """an electric guitar for air guitar scores: a double cutaway body, a long neck and a headstock, drawn flat and tilted"""
    n=int(130*s)+8;o=n/2;k=s
    def mk(fn):
        im=Image.new('L',(n*2,n*2),0);fn(ImageDraw.Draw(im),lambda x,y:((o+(x-16)*k)*2,(o+y*k)*2));m=np.asarray(im.resize((n,n),Image.LANCZOS),np.float32)/255
        M=cv2.getRotationMatrix2D((o,o),-rot,1);return cv2.warpAffine(m,M,(n,n),flags=cv2.INTER_LINEAR)
    E=lambda d,T,x,y,rx,ry:d.ellipse((*T(x-rx,y-ry),*T(x+rx,y+ry)),fill=255)
    body=mk(lambda d,T:[E(d,T,-22,0,20,22),E(d,T,0,0,14,17),E(d,T,11,-13,9,5),E(d,T,9,13,7,4.5)])
    neck=mk(lambda d,T:d.rectangle((*T(8,-3.5),*T(60,3.5)),fill=255))
    head=mk(lambda d,T:d.polygon([T(58,-5),T(72,-9),T(76,-3),T(72,4),T(58,5)],fill=255))
    trim=mk(lambda d,T:[d.line([T(-30,-6),T(-30,6)],fill=255,width=max(2,int(3*k))),d.line([T(-12,-7),T(-12,7)],fill=255,width=max(2,int(2.4*k))),d.line([T(-4,-7),T(-4,7)],fill=255,width=max(2,int(2.4*k)))])
    kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(3,int(1.4*k)),)*2)
    for m,col in((neck,(150,104,60)),(head,(44,38,54)),(body,fill)):
        if not p.low:p.paint(m,col,1.,cx-o,cy-o,False)
        e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(e,p.on(INK,TONER),.95,cx-o,cy-o,False)
    p.paint(trim*body,p.on(WHITE,TONER),.9,cx-o,cy-o,False)
def booth(p,x0,y0,x1,y1,photo=None,sign=46):
    """a phone booth seen from the front: a blue PHONE sign on top, a silver frame, the door glass holding a photo"""
    sh=int((y1-y0)*.13)
    solid(p,lambda d:d.rounded_rectangle((x0,y0,x1,y0+sh),8,fill=255),BLUE,INK,4)
    p.text((x0+x1)/2,y0+sh*.74,'PHONE','Bungee',sign,p.on(WHITE,TONER),'ms',x1-x0-30,sp=6)
    solid(p,lambda d:d.rectangle((x0,y0+sh,x1,y1),fill=255),SILV,INK,4)
    gx0,gy0,gx1,gy1=x0+26,y0+sh+22,x1-26,y1-22
    if photo:st,cr,g=photo;p.cut(st,cr,int(gx1-gx0),int(gy1-gy0),(gx0+gx1)/2,(gy0+gy1)/2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,g)
    else:solid(p,lambda d:d.rectangle((gx0,gy0,gx1,gy1),fill=255),(170,200,220),INK,3)
    p.box(gx0,gy0,gx1,gy1,INK,4)
    hy=(gy0+gy1)/2;p.draw(lambda d:d.rounded_rectangle((x1-18,hy-40,x1-8,hy+40),4,fill=255),p.on((90,94,104),TONER))
def door(low):
    p=Page(2480,3508,PURP if not low else (250,250,250),881,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.block(120,120,2360,1040,YEL,18);p.box(150,150,2330,1010,p.on(INK,TONER),8,12)
    p.text(1240,340,'SAN DIMAS HIGH SCHOOL','Bungee',120,p.on(PURP,TONER),'ms',2000,sp=6)
    p.text(1240,500,'AUDITORIUM','Bungee',170,p.on(INK,TONER),'ms',2000,sp=10)
    p.lines([(380,570,2100,570)],p.on(INK,TONER),6)
    p.text(1240,700,'TONIGHT: THE FINAL ORAL HISTORY REPORT','Oswald',84,p.on(INK,TONER),'ms',2000,wt=600,sp=4)
    p.text(1240,830,'by Bill S. Preston, Esquire, and Ted Theodore Logan','DMSerifDisplay',76,p.on(INK,TONER),'ms',1960)
    p.text(1240,950,'Special guests from history. Seats are first come, first served.','DMSerifDisplay',60,p.on(PURP,TONER),'ms',1960)
    p.photo(S('stage'),(.0,.04,1,1),1900,1068,1240,1720,-1.2,1.15,border=28,tapes=((-.92,-1,-30),(.92,-1,30)))
    p.text(1240,2550,'"Be excellent to each other."','DMSerifDisplay',120,p.on(YEL,TONER),'ms',2100)
    R=('Historical figures sit up the front.','Phone booths park out the back.')
    for i,t in enumerate(R):p.text(1240,2760+i*130,t,'DMSerifDisplay',90,p.on(WHITE,TONER),'ms',2100)
    for k,x in enumerate((360,2120)):guitar(p,x,3060,4.4,(TEAL,PINK)[k],(-28,-152)[k])
    p.text(1240,3330,"BILL & TED'S EXCELLENT ADVENTURE TONIGHT, WITH DINNER",'Bungee',70,p.on(YEL,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
ROWS=[('Napoleon','Austria, 1805',8,'Arrived late. Very keen on water slides.'),('Billy the Kid','New Mexico, 1879',9,'Polite. Kept his hat on.'),('Socrates','Greece, 410 BC',9,'Asked a lot of questions. Answered none.'),('Sigmund Freud','Vienna, 1901',8,'Wanted to know how we all felt about it.'),('Beethoven','1810',10,'Brought his own keyboard. Very loud.'),('Joan of Arc','Orleans, 1429',9,'Took charge of the warm up.'),('Genghis Khan','Mongolia, 1209',8,'Hard on the furniture.'),('Abraham Lincoln','The White House, 1863',10,'A most excellent speech.')]
def show(low):
    p=Page(2480,3508,TEAL if not low else (250,250,250),883,low,tex='Paper006',amt=.45);p.CREDIT=CREDIT
    solid(p,lambda d:d.rounded_rectangle((170,150,2310,3380),40,fill=255),(150,110,70),INK,6)
    def sheet(q):
        q.text(80,130,'SAN DIMAS HIGH SCHOOL. HISTORY','Oswald',52,INK,'ls',1800,wt=600,sp=4)
        q.text(80,230,'Final oral report: marking sheet','DMSerifDisplay',92,INK,'ls',1800)
        q.lines([(80,270,1880,270)],INK,4)
        for i,(a,b) in enumerate((('Students','Bill S. Preston, Esquire, and Ted Theodore Logan'),('Task','How a figure from history would view San Dimas'),('Marked by','Mr Ryan'))):
            y=350+i*74;q.text(80,y,a.upper(),'Oswald',38,PURP,'ls',300,wt=600,sp=3);q.text(380,y,b,'SpecialElite',44,INK,'ls',1500)
        y0=620;X=[80,620,1100,1250]
        for i,t in enumerate(('GUEST SPEAKER','COLLECTED FROM','MARK','COMMENTS')):q.text(X[i],y0,t,'Oswald',38,PURP,'ls',460,wt=600,sp=3)
        q.lines([(80,y0+24,1880,y0+24)],INK,4)
        for r,(n,f,m,c) in enumerate(ROWS):
            yy=y0+130+r*160;q.text(X[0],yy,n,'SpecialElite',50,INK,'ls',520);q.text(X[1],yy,f,'SpecialElite',40,INK,'ls',460)
            q.hand(X[2]+20,yy+6,str(m)+'/10',font='covered-by-your-grace',size=74,col=REDPEN,seed=10+r,w=150,bold=2)
            L=wrap(c,'covered-by-your-grace',58,620)
            for j,l in enumerate(L):q.hand(X[3],yy-8+j*62-(len(L)-1)*24,l,font='covered-by-your-grace',size=58,col=REDPEN,seed=30+r*3+j,w=640)
            q.lines([(80,yy+54,1880,yy+54)],(190,190,200),2)
        yy=y0+130+8*160+40
        q.text(80,yy,'RESULT','Oswald',46,PURP,'ls',300,wt=600,sp=3)
        q.hand(300,yy+10,'Standing ovation. Please take the phone booth off the stage.',font='covered-by-your-grace',size=62,col=REDPEN,seed=90,w=1560)
        q.stamp('PASSED',1500,yy+220,-8,150,REDPEN,'Bungee',None,.85)
    p.slip(1240,1760,1960,2500,-.8,PAPER,sheet,71)
    solid(p,lambda d:d.rounded_rectangle((900,90,1580,330),26,fill=255),SILV,INK,6)
    solid(p,lambda d:d.rounded_rectangle((1000,140,1480,250),18,fill=255),(150,154,164),INK,4)
    p.photo(S('win'),(.0,.0,1,1),860,484,720,3060,-4,1.05,border=16,tapes=((0,-1,88),))
    def note(q):
        q.hand(40,120,'Ted.',font='covered-by-your-grace',size=72,col=BIRO,seed=5,w=400)
        q.hand(40,220,'No Alaska.',font='covered-by-your-grace',size=72,col=BIRO,seed=6,w=500)
        q.hand(40,320,'Unpack. Bill',font='covered-by-your-grace',size=72,col=BIRO,seed=7,w=500)
    p.slip(2010,560,520,400,6,(250,226,120),note,73)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(24,24,CW-24,F-24,PURP,5,12)
    booth(p,60,40,360,F-40,(S(c['st']),c['crop'],c['g']),44)
    p.text(430,128,'NOW ARRIVING FROM','Oswald',36,p.on(TEAL,TONER),'ls',680,wt=600,sp=5)
    p.text(430,190,c['era'],'DMSerifDisplay',46,INK,'ls',680)
    p.lines([(430,360,CW-80,360)],INK,3)
    p.text(430,428,c['n'].upper(),'Bungee',40,p.on(PINK,TONER),'ls',680)
    p.text(430,484,'For the final oral history report','DMSerifDisplay',32,INK,'ls',680)
def back(p,k,c):
    p.box(24,24,CW-24,F-24,PURP,5,12)
    p.text(64,122,'Your part in the report','Righteous',54,p.on(PURP,TONER),'ls',660);p.text(CW-64,120,c['n'],'Oswald',34,INK,'rs',400,wt=600)
    p.lines([(64,150,CW-64,150)],INK,4)
    job(p,c,64,228,1050,48,'DMSerifDisplay',rows=3);p.text(64,500,'Keep it secret. "Be excellent to each other."','DMSerifDisplay',32,p.on(TEAL,TONER),'ls',1050)
Q=[[('1805','Bill and Ted first pick up Napoleon in Austria.',1,''),('1879','Billy the Kid is collected from New Mexico.',1,''),('410 BC','Socrates is collected from Rome.',0,'Greece'),('1901','Sigmund Freud is collected from Vienna.',1,''),('1429','Joan of Arc is collected from Paris.',0,'Orleans'),('1209','Genghis Khan is collected from Mongolia.',1,''),('1863','Abraham Lincoln is collected from the White House.',1,''),('2688','Rufus comes from the year 2001.',0,'2688')],
 [('1770','Beethoven was born in Bonn, in Germany.',1,''),('1769','Napoleon was born on the island of Corsica.',1,''),('400s BC','Socrates wrote many famous books.',0,'he wrote none'),('1429','Joan of Arc was a teenager when she led the French army.',1,''),('1861','Abraham Lincoln was the first president of the United States.',0,'the sixteenth'),('1206','Genghis Khan founded the Mongol Empire.',1,''),('1859','Billy the Kid was born in New York City.',1,''),('1856','Sigmund Freud was born in Paris.',0,'Moravia')]]
def card(p,n):
    c1,c2=((TEAL,PINK),(PINK,PURP))[n]
    p.text(100,230,'EXCELLENT','Bungee',176,c1,'ls',1180)
    p.text(130,380,'OR BOGUS?','Bungee',130,c2,'ls',1100,rot=2)
    guitar(p,1400,250,3.4,c2,-38)
    p.text(100,470,'FOR TWO. HISTORY, TRUE OR TOTALLY FALSE','Oswald',42,INK,'ls',1460,wt=600,sp=4)
    p.para(100,550,'Take turns reading one of your lines out loud. Your partner answers with a pose: air guitar for excellent (it is true), thumbs down for bogus (it is false). Right answer, one point. If it is bogus and they can fix it, one bonus point. Answers upside down at the bottom.','DMSerifDisplay',42,1460,INK,1.27)
    y=880;p.text(100,y,'WHEN','Oswald',36,c1,'ls',300,wt=600,sp=3);p.text(370,y,'WHAT HAPPENED','Oswald',36,c1,'ls',600,wt=600,sp=3);p.text(1350,y,'RIGHT','Oswald',32,c1,'ms',120,wt=600,sp=1);p.text(1450,y,'FIX','Oswald',32,c1,'ms',90,wt=600,sp=1)
    p.lines([(100,y+22,1560,y+22)],INK,4)
    for r,(yr,t,a,fx) in enumerate(Q[n]):
        yy=y+110+r*120;p.block(100,yy-62,330,yy+24,(c1 if r%2==0 else c2),10)
        p.text(215,yy-2,yr,'Bungee',44,p.on(WHITE,TONER),'ms',210)
        L=wrap(t,'DMSerifDisplay',42,900)
        for j,l in enumerate(L):p.text(370,yy-6+j*48-(len(L)-1)*24,l,'DMSerifDisplay',42,INK,'ls')
        for x in(1350,1450):p.box(x-34,yy-58,x+34,yy+10,INK,3)
        p.lines([(100,yy+46,1560,yy+46)],(190,190,200),2)
    yy=y+110+8*120
    p.text(100,yy,'YOUR POINTS','Oswald',44,c1,'ls',400,wt=600,sp=3);p.box(450,yy-66,630,yy+16,INK,5)
    p.text(690,yy-24,'Most points picks the film.','DMSerifDisplay',40,INK,'ls',860);p.text(690,yy+28,'A tie is settled by air guitar.','DMSerifDisplay',40,INK,'ls',860)
    ans='Answers: '+', '.join(f'{i+1} '+('excellent' if a else 'bogus, '+fx) for i,(yr,t,a,fx) in enumerate(Q[n]))+'.'
    p.text(1560,yy+100,ans,'DMSerifDisplay',30,(120,116,130),'la',rot=180,w=1460)
    p.box(100,2080,1560,2340,INK,4,10)
    p.text(140,2140,'AIR GUITARS FOR THE FOOD, OUT OF FIVE','Oswald',38,c1,'ls',900,wt=600,sp=3)
    for i in(0,1):
        for q in range(5):guitar(p,960+q*124,DISH['y'][i]-14,.95,(c1,c2)[q%2],-28)
IST=['hello','socrates','napoleon','booth','win','night'];ICR=[(.0,.0,1,1)]*6;IG=[1.05,1.05,1.0,1.05,1.1,1.0]
CAP=['Bill and Ted, most excellent hosts.','Bill and Ted meet Socrates.','Napoleon, out on the town in San Dimas.','Rufus and the phone booth.','The final report, a standing ovation.','Bill and Ted, a most unusual day.']
INT=['bring your air guitar','come as someone from history','dessert is a challenge','dial carefully','dress for the big stage','study first, party after']
def invite(k):
    p=Page(IW,IH,NIGHT,880+k,tex='Paper001',amt=.25);p.CREDIT=SHORT
    r=np.random.default_rng(k+3);P=[(r.uniform(0,IW),r.uniform(0,IH),r.uniform(1.5,4)) for _ in range(140)]
    p.draw(lambda d:[d.ellipse((x-s,y-s,x+s,y+s),fill=255) for x,y,s in P],(230,226,250),.8)
    solid(p,lambda d:d.rounded_rectangle((90,90,990,1830),30,fill=255),SILV,INK,5)
    solid(p,lambda d:d.rounded_rectangle((90,90,990,250),30,fill=255),BLUE,INK,5)
    p.text(540,212,'PHONE','Bungee',120,WHITE,'ms',760,sp=14)
    p.photo(S(IST[k]),ICR[k],800,450,540,530,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,800,CAP[k],'DMSerifDisplay',36,INK,'ms',800)
    p.text(540,880,'INCOMING CALL FOR','Oswald',38,PURP,'ms',800,wt=600,sp=6)
    p.lines([(200,1040,880,1040)],INK,3)
    p.text(540,1100,'PLAYING AS '+CAST[k]['n'].upper(),'Oswald',32,PINK,'ms',800,wt=600,sp=2)
    for y,s in((1190,'FROM'),(1285,'WHEN')):p.text(160,y,s,'Oswald',32,INK,'ls',180,wt=600,sp=2);p.lines([(340,y+16,920,y+16)],INK,3)
    p.text(710,1285,'AT','Oswald',30,INK,'ls',wt=600)
    p.text(540,1390,'DIAL FOR SAN DIMAS, TONIGHT','Oswald',34,INK,'ms',800,wt=600,sp=4)
    K=['1','2','3','4','5','6','7','8','9','*','0','#'];lit={'1','9','8'}
    for i,t in enumerate(K):
        x=330+i%3*150;y=1420+i//3*76;on=t in lit
        solid(p,lambda d,x=x,y=y:d.rounded_rectangle((x-56,y,x+56,y+62),14,fill=255),(YEL if on else (232,234,240)),INK,4)
        p.text(x,y+47,t,'Bungee',38,INK,'ms')
    p.hand(800,1520,'1 9 8 8',font='covered-by-your-grace',size=56,col=PINK,rot=-6,seed=k,w=200,a='m')
    p.hand(540,1790,INT[k],'WaitingfortheSunrise',44,PENCIL,.5,k,760,'m')
    return p
TABLE=(70,40,110);ORDER='ziggy|marengo|turkey|souvlaki|pretzel|float|feta'
META={'host':'the time traveller from 2688','door':('Door sign: the school auditorium','The San Dimas High School auditorium sign for the final oral history report, special guests from history, be excellent to each other. Bill and Ted tonight.'),'show':('Mr Ryan\'s marking sheet','The final oral report marking sheet on a clipboard: eight guest speakers from Napoleon to Lincoln, each with a mark and a comment in red pen, a standing ovation and a PASSED stamp'),'place':('Phone booth place cards with a secret job','Six phone booths with a photo in the door and the time each guest arrives from, and a secret job on the back'),'game':('Excellent or bogus','Eight history lines each: your partner answers with air guitar for excellent or thumbs down for bogus, a bonus for fixing the bogus ones, then air guitars for the food'),'whole':'The Bill and Ted kit laid out flat: the school auditorium door sign, Mr Ryan\'s marking sheet, phone booth place cards, an excellent or bogus card and a phone booth dial card invite','inside':['A school auditorium sign for the door','Mr Ryan\'s marking sheet for the report','A phone booth and a secret job for each guest','An excellent or bogus card for every two guests','A phone booth dial card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
