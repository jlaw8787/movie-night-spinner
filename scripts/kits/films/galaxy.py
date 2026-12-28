"""Galaxy Quest (1999). The washed-up cast of a cancelled space TV show are taken by real aliens, who think the old episodes are history, and have to fly the ship for real.
Showpiece: the fan convention programme for the day, marked up by a fan. Door: the queue sign for the cast table. Place: a fan club member's rosette badge. Game: find someone who, round the table. Invite: the fan club newsletter."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Galaxy Quest (1999)";KEY='galaxy-quest-1999';PRE='gq'
STILLS={
 'planet':(30,),
 'crew':(31,),
 'bridgecrew':(27,),
 'lazarus':(17,),
 'thermians':(20,),
 'stage':(22,0.0,0.0,1.0,0.8),
 'carpark':(21,),
 'bridge':(14,),
 'brandon':(16,),
 'mirror':(18,),
 'cute':(28,)
}
CREDIT="Galaxy Quest (1999), DreamWorks Pictures. Still via TMDB.";SHORT='Galaxy Quest (1999). Still via TMDB.'
INK=(26,24,34);PURP=(86,58,122);DPURP=(52,34,80);RED=(172,40,50);BLUE=(56,88,160);GREY=(130,134,148);CREAM=(247,244,236);HI=(250,226,80);SILV=(200,204,214)
S=lambda i:f'gq-{i}'
CAST=[dict(n='Jason Nesmith',st='planet',crop=(0.18,0.0,0.44,0.46),g=1.05,role='COMMANDER TAGGART',job='You played the commander for years and you still sign autographs like one. Give a short speech before anyone eats. Arrive slightly late to your own seat.'),
 dict(n='Gwen DeMarco',st='planet',crop=(0.72,0.02,0.98,0.5),g=1.05,role='LIEUTENANT TAWNY MADISON',job='On the show your whole job was repeating what the computer said. Tonight, repeat the last thing the host says, word for word, at least three times.'),
 dict(n='Alexander Dane',st='mirror',crop=(0.12,0.04,0.52,0.66),g=1.05,role='DOCTOR LAZARUS',job='You were a serious stage actor once, and you will mention it. Sigh deeply whenever anyone asks for your catchphrase. Then say it anyway.'),
 dict(n='Fred Kwan',st='bridgecrew',crop=(0.55,0.06,0.77,0.52),g=1.08,role='TECH SERGEANT CHEN',job='You are the chief engineer and nothing worries you. Agree to fix anything at the table, very calmly. Ask what that button does before you press it.'),
 dict(n='Guy Fleegman',st='crew',crop=(0.8,0.12,0.99,0.54),g=1.05,role='CREWMAN NUMBER SIX',job='You were on the show for one episode and you know how this goes for crewmen. Remind the table you have no last name. Keep checking you are still alive.'),
 dict(n='The Thermians',st='thermians',crop=(0.05,0.0,0.95,0.62),g=1.05,role='THEY THINK IT IS ALL REAL',job='You believe every episode of the show really happened. Ask the host serious questions about the plot. Smile very widely at everyone, all night.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=262,w=560,s=112)
GSTOCK=[CREAM,(238,236,244)]
DISH=dict(x=150,y=(2150,2250),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1150,w=620,s=100,f='felt',rot=-1,col=[52,34,80],a='m'),host=dict(x=320,y=1390,w=560,s=70),day=dict(x=320,y=1500,w=300,s=70),time=dict(x=780,y=1500,w=170,s=70))
def raygun(p,x,y,s=1.,fill=SILV,col=INK):
    """an old style ray gun, nose to the right. x,y the back of its grip at the bottom. s=1 is about 110 wide"""
    B=[(x-10*s,y-58*s),(x+72*s,y-58*s),(x+72*s,y-34*s),(x-10*s,y-34*s)]
    G=[(x,y-36*s),(x+26*s,y-36*s),(x+18*s,y),(x-8*s,y)]
    if not p.low:
        p.draw(lambda d:[d.polygon(G,fill=255),d.polygon(B,fill=255)],fill,1.)
        p.draw(lambda d:d.ellipse((x-34*s,y-66*s,x+2*s,y-26*s),fill=255),RED,1.)
    p.draw(lambda d:[d.line(G+G[:1],fill=255,width=max(3,int(3*s))),d.line(B+B[:1],fill=255,width=max(3,int(3*s))),d.ellipse((x-34*s,y-66*s,x+2*s,y-26*s),outline=255,width=max(3,int(3*s)))],col)
    for k in range(3):xx=x+(30+k*14)*s;p.draw(lambda d,xx=xx:d.rectangle((xx-3*s,y-64*s,xx+3*s,y-28*s),fill=255),col)
    p.draw(lambda d:d.polygon([(x+72*s,y-52*s),(x+96*s,y-46*s),(x+72*s,y-40*s)],fill=255),col)
def stars(p,x0,y0,x1,y1,n,col,seed=3,r=(3,8)):
    q=np.random.default_rng(seed);P=[(q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(*r)) for _ in range(n)]
    p.draw(lambda d:[star(d,x,y,s*2,4,.3) for x,y,s in P],col,.85)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else DPURP,5101,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    if not p.low:stars(p,0,0,2480,3508,140,(220,214,240),5)
    p.block(160,150,2320,3360,CREAM,30,1.);p.box(200,190,2280,3320,PURP,8,24)
    p.text(1240,420,'QUEUE HERE','Orbitron',230,p.on(RED,TONER),'ms',1900,wt=900)
    p.text(1240,580,'FOR DINNER WITH THE CAST','Orbitron',96,INK,'ms',1900,wt=700)
    p.lines([(380,660,2100,660)],GREY,6)
    p.photo(S('stage'),(.0,.0,1,1),1800,1012,1240,1260,-1.2,1.05,border=26,tapes=((-.92,-1,-30),(.92,-1,30)))
    for i,t in enumerate(('One autograph per guest, please.','Costumes are welcome. Not required.','Do not ask Doctor Lazarus for the line.')):p.text(1240,1980+i*150,t,'PatrickHand',112,INK,'ms',1950)
    if not p.low:p.block(300,2480,2180,2960,PURP,20,1.)
    else:p.box(300,2480,2180,2960,TONER,7,20)
    p.text(1240,2690,'"Never give up, never surrender!"','Orbitron',96,p.on(CREAM,TONER),'ms',1760,wt=700)
    p.text(1240,2830,'COMMANDER PETER QUINCY TAGGART','BarlowCondensed-Bold',62,p.on(HI,TONER),'ms',1700)
    for k in range(5):raygun(p,700+k*240,3170,1.3)
    p.text(1240,3290,'GALAXY QUEST TONIGHT, WITH DINNER','Orbitron',62,p.on(RED,TONER),'ms',2000,wt=700)
    return p.out('door-black' if low else 'door')
PROG=[('9.00','MAIN HALL','Doors open. Please queue in an orderly fashion.',''),
 ('9.30','TABLE 1','Autographs: the original crew of the Protector.','one each. jason late?'),
 ('10.30','ROOM B','Panel: what does the Omega 13 actually do?','nobody knows!!'),
 ('11.30','MAIN HALL','Costume parade. Best Doctor Lazarus wins.','bring the head'),
 ('12.30','FOOD HALL','Lunch. Chilli and seconds.',''),
 ('1.30','ROOM C','Talk: Crewman Number Six looks back.','who?'),
 ('2.30','ROOM B','Tech workshop: build a beryllium sphere.','not the real one'),
 ('3.30','MAIN HALL','Questions for the commander.','ask about the chompers'),
 ('4.30','MAIN HALL','Closing. The whole hall says the line together.','')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (70,52,104),5103,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    if not p.low:stars(p,0,0,2480,3508,90,(200,190,230),7)
    def sheet(q):
        if not q.low:q.block(0,0,2100,330,PURP,0,1.)
        else:q.lines([(0,330,2100,330)],TONER,6)
        q.text(1050,170,'GALAXY QUEST','Orbitron',130,q.on(CREAM,TONER),'ms',1900,wt=900)
        q.text(1050,270,'FAN CONVENTION. PROGRAMME FOR SATURDAY','BarlowCondensed-Bold',62,q.on(HI,TONER),'ms',1900)
        X=[80,280,560,1460];y=440
        for i,h in enumerate(('TIME','WHERE','WHAT','')):q.text(X[i],y,h,'BarlowCondensed-Bold',48,PURP,'ls')
        q.lines([(80,y+24,2020,y+24)],INK,4)
        for r,(t,w,e,n) in enumerate(PROG):
            yy=y+130+r*205
            if r in(1,2,7) and not q.low:q.block(540,yy-70,1440,yy+76,HI,0,.55)
            if r in(1,2,7) and q.low:q.lines([(560,yy+40,1420,yy+40)],TONER,10)
            q.text(X[0],yy,t,'Orbitron',52,INK,'ls',wt=700)
            q.text(X[1],yy,w,'BarlowCondensed-Bold',44,BLUE,'ls',250)
            q.para(X[2],yy-48,e,'BarlowCondensed-Medium',54,860,INK,1.15)
            if n:q.hand(1500,yy+20,n,size=80,col=BIRO,rot=-3,seed=r,w=520)
            q.lines([(80,yy+120,2020,yy+120)],(190,186,200),3)
        q.text(80,2400,'All times are approximate. The cast may be late. The cast is usually late.','BarlowCondensed-Medium',48,PURP,'ls',1940)
    p.slip(1240,1460,2100,2520,-1,CREAM,sheet,5111)
    p.draw(lambda d:d.ellipse((1215,200,1265,250),fill=255),p.on(RED,TONER),1.)
    p.photo(S('carpark'),(.0,.0,1,1),900,506,690,3140,-3,1.05,border=16,tapes=((0,-1,90),))
    p.photo(S('bridge'),(.0,.0,1,1),900,506,1790,3160,3,1.05,border=16,tapes=((0,-1,86),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    cx,cy=275,272;ring=(RED,BLUE,PURP,RED,BLUE,PURP)[k]
    for sx in(-1,1):
        T=[(cx+sx*40,cy+120),(cx+sx*150,cy+120),(cx+sx*170,F-10),(cx+sx*110,F-50),(cx+sx*60,F-10)]
        if not p.low:p.draw(lambda d,T=T:d.polygon(T,fill=255),ring,1.)
        p.draw(lambda d,T=T:d.line(T+T[:1],fill=255,width=5),INK)
    P=[];n=48
    for i in range(2*n):a=np.pi*i/n;r=250 if i%2==0 else 226;P.append((cx+r*np.cos(a),cy+r*np.sin(a)))
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),HI,1.)
    p.draw(lambda d:d.line(P+P[:1],fill=255,width=4),INK)
    if not p.low:p.draw(lambda d:d.ellipse((cx-205,cy-205,cx+205,cy+205),fill=255),ring,1.)
    p.draw(lambda d:d.ellipse((cx-205,cy-205,cx+205,cy+205),outline=255,width=5),INK)
    t='FAN CLUB * MEMBER * FAN CLUB * MEMBER * '
    for i,ch in enumerate(t):
        a=np.pi*2*i/len(t)-np.pi/2;x=cx+178*np.cos(a);y=cy+178*np.sin(a)
        p.text(int(x),int(y)+11,ch,'Orbitron',32,p.on(CREAM,TONER),'ms',wt=700,rot=-np.degrees(a)-90)
    p.cut(S(c['st']),c['crop'],300,300,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((cx-150,cy-150,cx+150,cy+150),outline=255,width=6),CREAM if not p.low else TONER)
    p.text(560,110,'MEMBER NO. '+str(1999+k*7).zfill(5),'Orbitron',30,p.on(ring,TONER),'ls',560,wt=700)
    p.lines([(560,282,CW-60,282)],INK,3)
    p.text(560,350,c['n'].upper(),'Orbitron',36,INK,'ls',560,wt=700)
    p.text(560,405,c['role'],'BarlowCondensed-Bold',36,p.on(ring,TONER),'ls',560)
def back(p,k,c):
    p.text(60,140,'Your secret mission','Orbitron',54,p.on(PURP,TONER),'ls',700,wt=800);p.text(CW-60,126,c['n'].upper(),'BarlowCondensed-Bold',36,INK,'rs',360)
    p.lines([(60,170,CW-60,170)],INK,4)
    job(p,c,60,245,1060,50,'PatrickHand',rows=3)
    p.text(60,505,'Tell no one. Not even the fan club.','BarlowCondensed-Bold',36,p.on(RED,TONER),'ls',1060)
FIND=[['has been to a fan convention','can do an alien voice','has never seen Galaxy Quest','has dressed up as a character','knows a whole film by heart','can explain the Omega 13','owns a toy still in its box','has watched a show twice through','has cried at a film'],
 ['has met someone famous','can do a robot walk','has been on a stage','stayed up all night for a show','collects something','can hum a theme tune','has built a model kit','has a catchphrase','has asked for an autograph']]
def card(p,n):
    c1=(PURP,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,190,'FIND','Orbitron',150,c1,'ls',900,wt=900)
    p.text(90,330,'someone who','PatrickHand',120,INK,'ls',900)
    if not p.low:p.draw(lambda d:star(d,1440,220,140,5,.42),c2,1.)
    else:
        im=Image.new('L',(p.W,p.H),0);star(ImageDraw.Draw(im),1440,220,140,5,.42);m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9));p.paint(blur(np.clip(m-cv2.erode(m,kk),0,1),.7),TONER)
    p.text(1440,230,'AB'[n],'Orbitron',80,p.on(CREAM,TONER),'mm',wt=900)
    stars(p,900,80,1300,360,8,c1,20+n,(5,10))
    p.para(90,430,'For the whole table, like a convention floor. Ask round the table and find a different guest for each square who can honestly say yes. Write their name in it. Nobody signs your card twice. One point a square, two more for a full row. Most points picks the film.','PatrickHand',50,1480,INK,1.22)
    G0,gw,gh=90,494,400
    for i,t in enumerate(FIND[n]):
        x=G0+i%3*gw;y=780+i//3*gh
        if not p.low and i==4:p.block(x+6,y+6,x+gw-6,y+gh-6,(c1,c2)[n%2],14,.12)
        p.box(x+6,y+6,x+gw-6,y+gh-6,INK,4,14)
        p.text(x+30,y+70,str(i+1),'Orbitron',44,c2,'ls',wt=800)
        p.para(x+30,y+100,t[0].upper()+t[1:]+'.','PatrickHand',52,gw-70,INK,1.15)
        p.lines([(x+30,y+gh-60,x+gw-36,y+gh-60)],GREY,3)
        p.text(x+30,y+gh-24,'NAME','BarlowCondensed-Bold',28,GREY,'ls')
    p.lines([(x,2010,x+20,2010) for x in range(60,1610,36)],(120,120,120),3)
    p.text(130,2080,'RAY GUNS FOR THE FOOD, OUT OF FIVE','Orbitron',30,c1,'ls',900,wt=700)
    for i in(0,1):
        for q in range(5):raygun(p,820+q*150,DISH['y'][i]+14,.95,SILV if q%2==0 else HI)
    p.text(1340,2090,'TOTAL','BarlowCondensed-Bold',36,INK,'rs');p.box(1370,2040,1570,2110,INK,5,10)
IST=['stage','planet','bridge','thermians','crew','mirror'];ICR=[(.0,.0,1,1)]*6;IG=[1.05,1.05,1.05,1.05,1.05,1.05]
def invite(k):
    p=Page(IW,IH,CREAM,5140+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    p.block(60,60,1020,300,PURP,0,1.)
    p.text(540,190,'FAN CLUB NEWS','Orbitron',90,CREAM,'ms',900,wt=900)
    p.text(540,262,'GALAXY QUEST FAN CLUB. SPECIAL EDITION','BarlowCondensed-Bold',36,HI,'ms',900)
    p.lines([(60,330,1020,330),(60,342,1020,342)],INK,3)
    p.text(540,430,'THE CREW IS COMING TO DINNER','Orbitron',50,RED,'ms',920,wt=800)
    p.photo(S(IST[k]),ICR[k],640,360,540,680,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.para(540,890,['Dinner and a film. One autograph','each, and no one gets left on the ship.'],'PatrickHand',46,900,INK,1.2,'m')
    p.text(160,1085,'MEMBER','BarlowCondensed-Bold',32,PURP,'ls');p.lines([(240,1170,840,1170)],INK,3)
    p.text(540,1240,'COMING AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',40,RED,'ms',840)
    for y,s in((1390,'HOST'),(1500,'WHEN')):p.text(170,y,s,'BarlowCondensed-Bold',34,INK,'ls',140);p.lines([(310,y+16,890,y+16)],INK,3)
    p.lines([(60,1620,1020,1620)],INK,3)
    p.text(540,1700,'NEXT ISSUE: WHAT DOES THE OMEGA 13 DO?','BarlowCondensed-Bold',40,PURP,'ms',920)
    for j in range(4):raygun(p,130+j*240,1830,.9,SILV if j%2==0 else HI)
    return p
TABLE=(52,34,80);ORDER='chilli|blue lagoon|brownie|turkey|marshmallow|rock monster|nut mix'
META={'host':'the commander, running late','door':('Door sign: queue here','A convention queue sign: queue here for dinner with the cast, one autograph per guest, over a photo of the crew on stage, and Never give up, never surrender!'),'show':('The fan convention programme','The fan convention programme for Saturday, hour by hour, from autographs with the original crew to a panel on what the Omega 13 actually does, highlighted and noted by a fan'),'place':('Fan club rosette place cards with a secret mission','Six fan club member rosettes with a round photo and the guest\'s name, and a secret mission on the back'),'game':('Find someone who','Find a different guest for each of nine squares, from someone who has been to a fan convention to someone who can explain the Omega 13, with ray guns for the food'),'whole':'The Galaxy Quest kit laid out flat: the queue here door sign, the fan convention programme, fan club rosette place cards, a find someone who card and a fan club newsletter invite','inside':['A queue here sign for the door','The fan convention programme','A fan club rosette and a secret mission for each guest','A find someone who card for every two guests','A fan club newsletter invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
