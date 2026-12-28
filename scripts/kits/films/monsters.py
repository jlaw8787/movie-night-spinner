"""Monsters, Inc. (2001). The top scarer at a monster power company and his one-eyed best friend accidentally let a little girl into their world.
Showpiece: the scare floor leaderboard. Door: the scare floor's stand by, scare lights. Place: a closet door. Game: push your luck dice, fill the scream canister. Invite: a sushi restaurant booking at Harryhausen's."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Monsters, Inc. (2001)";KEY='monsters-inc-2001';PRE='mi'
STILLS={
 'sulley':(8,),
 'mike':(36,),
 'boo':(34,),
 'randall':(25,),
 'celia':(51,),
 'fungus':(50,),
 'walk':(57,),
 'vault':(59,),
 'pair':(74,),
 'lobby':(22,),
 'boo2':(46,),
 'hug':(35,),
 'flat':(2,)
}
CREDIT="Monsters, Inc. (2001), Disney and Pixar Animation Studios. Still via TMDB.";SHORT='Monsters, Inc. (2001). Still via TMDB.'
INK=(24,30,36);TEAL=(22,58,72);DTEAL=(14,36,46);BLUE=(70,170,196);LIME=(140,196,52);PURP=(112,82,170);YEL=(240,196,40);GREY=(150,158,164);RED=(206,44,40);CREAM=(246,244,236);ORNG=(236,130,40)
DOORS=[(120,180,210),(236,190,70),(200,100,150),(130,190,110),(170,140,214),(226,120,90)]
S=lambda i:f'mi-{i}'
CAST=[dict(n='Sulley',st='sulley',crop=(0.3,0.08,0.68,0.82),g=1.0,job='You are the top scarer on the floor and a big softie. Roar once, properly, when the main course comes out. Then apologise to whoever jumped.'),
 dict(n='Mike Wazowski',st='mike',crop=(0.28,0.24,0.66,0.94),g=1.0,job='You do all the talking and none of the paperwork. Tell one long story about how great you are. Lose a napkin and blame someone else.'),
 dict(n='Boo',st='boo',crop=(0.34,0.1,0.72,0.82),g=1.0,job='You are not scared of anybody. Give everyone at the table a nickname. Hide behind the biggest person whenever anyone says your name.'),
 dict(n='Randall Boggs',st='randall',crop=(0.24,0.0,0.84,0.66),g=1.0,job='You come second and you hate it. Turn the colour of the tablecloth and go very quiet. Count everyone\'s plates and point out you finished first.'),
 dict(n='Celia',st='celia',crop=(0.24,0.1,0.52,0.6),g=1.0,job='You are on the front desk and tonight is your birthday dinner. Answer anyone who calls your name with a very bright hello. Expect a reservation.'),
 dict(n='Fungus',st='fungus',crop=(0.84,0.4,1.0,0.68),g=1.0,job='You are Randall\'s nervous assistant. Agree with whoever spoke last. Whisper the time to the person on your left every so often.')]
stock=lambda k:CREAM
NAME=dict(x=520,y=330,w=580,s=110)
GSTOCK=[CREAM,(238,244,242)]
DISH=dict(x=380,y=(560,650),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1170,w=660,s=104,f='felt',rot=-1,col=[24,30,36],a='m'),host=dict(x=330,y=1420,w=560,s=76),day=dict(x=330,y=1530,w=330,s=76),time=dict(x=780,y=1530,w=200,s=76))
def canister(p,x,y,w,h,fill=True,lw=5):
    """a scream canister, flat: a yellow tube with grey caps"""
    c=h*.13
    if fill and not p.low:p.draw(lambda d:d.rounded_rectangle((x,y+c*.6,x+w,y+h-c*.6),int(w*.12),fill=255),YEL,1.)
    p.draw(lambda d:d.rounded_rectangle((x,y+c*.6,x+w,y+h-c*.6),int(w*.12),outline=255,width=lw),p.on((120,90,20),TONER))
    for yy in(y,y+h-c):
        if not p.low:p.draw(lambda d,yy=yy:d.rounded_rectangle((x-w*.08,yy,x+w*1.08,yy+c),int(c*.3),fill=255),GREY,1.)
        p.draw(lambda d,yy=yy:d.rounded_rectangle((x-w*.08,yy,x+w*1.08,yy+c),int(c*.3),outline=255,width=lw),p.on((70,76,80),TONER))
def hazard_bar(p,x0,y0,x1,y1,col=YEL):
    if not p.low:p.block(x0,y0,x1,y1,col,0);p.draw(lambda d:hazard(d,x0,y0,x1,y1,int((y1-y0)*.7)),(30,30,30),1.)
    else:p.box(x0,y0,x1,y1,TONER,4)
def door(low):
    p=Page(2480,3508,DTEAL if not low else (250,250,250),901,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    hazard_bar(p,0,0,2480,90)
    for i,(t,c,lit) in enumerate((('STAND BY',RED,True),('SCARE',(60,140,90),False))):
        x=330+i*940;p.block(x,200,x+880,520,(30,30,34),20);p.box(x,200,x+880,520,p.on((90,96,100),TONER),8,20)
        p.block(x+40,240,x+840,480,c if lit else (36,60,50),12)
        p.text(x+440,420,t,'Bungee',150,p.on(CREAM if lit else (120,170,140),TONER),'ms',760)
    p.text(1240,780,'SCARE FLOOR F','Bungee',230,p.on(CREAM,TONER),'ms',2100)
    p.text(1240,900,'DINNER SHIFT. SCREAMERS WELCOME, LAUGHERS PREFERRED','BarlowCondensed-Bold',80,p.on(YEL,TONER),'ms',2100)
    p.photo(S('pair'),(.0,.0,1,1),1880,1057,1240,1600,-1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Check your back for socks before you come in.','A sock on your back is a 2319. Nobody panic.','Leave your door open. The light means dinner.')):p.text(1240,2420+i*140,t,'BarlowCondensed-Medium',96,p.on(CREAM,TONER),'ms',2100)
    p.text(1240,2960,'"I\'m watching you, Wazowski. Always watching. Always."','BarlowCondensed-Medium',72,p.on((170,210,220),TONER),'ms',2100)
    p.text(1240,3040,'ROZ, DISPATCH','BarlowCondensed-Bold',50,p.on((170,210,220),TONER),'ms',2100)
    p.text(1240,3290,'MONSTERS, INC. TONIGHT, WITH DINNER','Bungee',110,p.on(YEL,TONER),'ms',2200)
    hazard_bar(p,0,3418,2480,3508)
    return p.out('door-black' if low else 'door')
BOARD=[('SULLIVAN','99,479'),('RANDALL','99,351'),('RANFT','79,012'),('LUCKEY','68,306'),('RIVERA','67,992'),('PETERSON','67,236'),('JONES','66,153'),('SANDERSON','58,986'),('PLESUSKI','55,764'),('SCHMIDT','44,433'),('PAULEY','41,918')]
def show(low):
    p=Page(2480,3508,(30,44,56) if not low else (250,250,250),903,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    p.text(1240,200,'TONIGHT\'S SCARE TOTALS','Bungee',130,p.on(CREAM,TONER),'ms',2200)
    def board(q):
        q.block(0,0,2100,1900,(36,40,44),0,low=0)
        q.block(30,30,560,300,LIME,10);q.text(70,140,'SCARE','Bungee',70,q.on(CREAM,TONER),'ls');q.text(70,220,'FLOOR','Bungee',70,q.on(CREAM,TONER),'ls')
        q.draw(lambda d:d.ellipse((370,80,520,230),outline=255,width=14),q.on(CREAM,TONER));q.text(445,200,'F','Bungee',100,q.on(CREAM,TONER),'ms')
        q.block(590,30,1330,300,CREAM,10);q.text(960,215,'SCARE','Bungee',150,INK,'ms',700,sp=8)
        q.block(1360,30,2070,300,CREAM,10);q.text(1715,215,'TOTALS','Bungee',150,INK,'ms',680,sp=6)
        for r,(nm,sc) in enumerate(BOARD):
            y=340+r*140;top=r<2
            q.block(30,y,560,y+124,(52,58,64) if not top else (60,70,76),8)
            q.text(70,y+86,str(r+1),'Bungee',64,q.on(YEL if top else GREY,TONER),'ls')
            q.box(180,y+44,520,y+80,q.on(GREY,TONER),3,6);q.block(186,y+50,186+int(328*int(sc.replace(',',''))/100000),y+74,YEL if top else LIME,4)
            q.block(590,y,1330,y+124,CREAM,8);q.text(630,y+92,nm,'BarlowCondensed-Bold',86,INK,'ls',660)
            q.block(1360,y,2070,y+124,CREAM,8);q.text(2020,y+92,sc,'Oswald',84,INK,'rs',640,wt=500)
            q.block(600,y+108,1320,y+118,LIME,0,low=0);q.block(1370,y+108,2060,y+118,LIME,0,low=0)
    p.slip(1240,1340,2100,1900,0,(36,40,44) if not low else (250,250,250),board,31)
    def note(q):
        q.text(50,90,'SHIFT NOTES. FLOOR F','BarlowCondensed-Bold',52,RED,'ls',900);q.lines([(50,112,950,112)],INK,3)
        N=['sulley and randall: 128 apart. watch this.','sanderson: 2319 again. decon done.','wazowski: paperwork. again.','scream shortage. every canister counts.']
        for i,t in enumerate(N):q.hand(50,215+i*100,t,size=70,col=BIRO if i!=1 else RED,seed=40+i,w=900,rot=(-1,.6,-.4,.8)[i])
    p.slip(1900,2720,1000,640,3,(250,250,244),note,33)
    p.photo(S('walk'),(.0,.0,1,1),1060,530,690,2600,-3,1.0,border=18,tapes=((0,-1,90),))
    p.photo(S('vault'),(.0,.0,1,1),860,484,960,3170,2.5,1.0,border=16,tapes=((-.9,-1,-30),))
    def stub(q):
        canister(q,40,24,110,190)
        q.text(190,110,'CANISTER 0917','BarlowCondensed-Bold',46,INK,'ls',420);q.text(190,180,'FULL. HANDLE GENTLY.','BarlowCondensed-Medium',40,INK,'ls',420)
    p.slip(1980,3260,700,240,-2,(250,226,120) if not low else (250,250,250),stub,35)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,TEAL,4,8)
    if not p.low:p.block(70,50,440,F-40,(70,78,84),8)
    p.box(70,50,440,F-40,p.on((70,78,84),TONER),5,8)
    p.draw(lambda d:d.ellipse((235,60,275,100),fill=255),p.on(RED,TONER))
    p.block(110,112,400,F-60,DOORS[k],6);p.box(110,112,400,F-60,p.on((40,40,40),TONER),5,6)
    p.photo(S(c['st']),c['crop'],226,214,255,240,0,c['g'],border=8,credit=False,seed=60+k)
    p.box(140,370,370,F-80,p.on((40,40,40),TONER),4,4)
    p.draw(lambda d:d.ellipse((356,396,384,424),fill=255),p.on((200,170,60),TONER))
    p.text(500,140,'DOOR ASSIGNED TO','Bungee',38,TEAL,'ls',560)
    p.lines([(500,385,CW-80,385)],INK,3)
    p.text(500,445,'SCARER: '+c['n'].upper(),'BarlowCondensed-Bold',38,RED,'ls',580)
    p.text(500,492,'DOOR ID '+('00112','00572','47920','09132','82470','31508')[k]+'. LIGHT ON MEANS GO.','BarlowCondensed-Medium',32,INK,'ls',580)
def back(p,k,c):
    hazard_bar(p,0,0,CW,34)
    p.text(60,135,'Your scare assignment','Bungee',50,TEAL,'ls',700);p.text(CW-60,130,c['n'],'BarlowCondensed-Bold',42,RED,'rs',380)
    p.lines([(60,160,CW-60,160)],INK,4)
    job(p,c,60,238,1060,48,'BarlowCondensed-Medium');p.text(60,510,'Keep it quiet. Roz is watching.','BarlowCondensed-Bold',34,TEAL,'ls',1060)
def card(p,n):
    c1=(TEAL,PURP)[n]
    hazard_bar(p,0,0,GW,60)
    p.block(70,110,GW-70,380,c1,12)
    p.text(110,250,'FILL THE','Bungee',90,p.on(CREAM,TONER),'ls',900)
    p.text(110,350,'CANISTER','Bungee',90,p.on(YEL,TONER),'ls',900)
    canister(p,1330,140,110,210)
    p.text(1290,230,'PUSH YOUR LUCK','BarlowCondensed-Bold',40,p.on(CREAM,TONER),'rs',380);p.text(1290,290,'ONE DIE. FOR TWO','BarlowCondensed-Bold',40,p.on(CREAM,TONER),'rs',380)
    p.box(70,430,GW-70,700,INK,4,10);p.block(70,430,340,700,(36,40,44),10)
    for j,t in enumerate(('SCREAMS','FOR THE','FOOD')):p.text(205,530+j*60,t,'Bungee',36,p.on(YEL,TONER),'ms',240)
    for i in(0,1):
        for q in range(5):canister(p,1000+q*110,DISH['y'][i]-62,44,80,lw=3)
    p.para(90,790,'Take turns. Roll as many times as you dare and add up the screams. Stop whenever you like and shade that many boxes in your canister. Roll a 1 and a sock is stuck to your back: that is a 2319, the turn is over and you shade nothing. First to fill all 50 wins the dinner shift.','BarlowCondensed-Medium',48,1480,INK,1.3)
    for j,(who,x) in enumerate((('YOU',150),('THEM',900))):
        y0,w,h=1130,610,990;cw,ch=w*.84/5,h*.70/10
        canister(p,x,y0,w,h,False)
        if not p.low:p.block(x+w*.08,y0+h*.13,x+w*.92,y0+h*.87,(252,236,170),6)
        p.box(x+w*.08,y0+h*.13,x+w*.92,y0+h*.87,p.on((120,90,20),TONER),4,6)
        for r in range(10):
            for q in range(5):
                xx=x+w*.08+q*cw;yy=y0+h*.15+r*ch;p.box(xx+8,yy+6,xx+cw-8,yy+ch-6,INK,3,4)
            p.text(x+w*.08-14,y0+h*.15+(r+.5)*ch+12,str(50-r*5),'BarlowCondensed-Bold',30,c1,'rs')
        p.text(x+w/2,y0+h+60,who,'Bungee',56,c1,'ms')
    p.text(90,2330,'Rolled a 6 three times in one turn? Shade one more for luck.','BarlowCondensed-Medium',40,INK,'ls',1480)
IST=['lobby','hug','pair','boo2','walk','flat'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['booked under wazowski','birthday dinner','no socks, please','bring a friend, any size','smart dress, all fur welcome','we got the good table']
def invite(k):
    p=Page(IW,IH,(30,44,56),920+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(90,90,990,1830,CREAM,10)
    p.block(90,90,990,370,RED,10);p.block(90,330,990,370,RED,0)
    p.text(540,240,'HARRYHAUSEN\'S','Bungee',88,p.on(CREAM,TONER),'ms',820)
    p.text(540,320,'SUSHI. DOWNTOWN MONSTROPOLIS','BarlowCondensed-Bold',40,p.on(CREAM,TONER),'ms',820)
    p.text(540,450,'RESERVATION CARD','Bungee',46,INK,'ms',800)
    p.photo(S(IST[k]),ICR[k],720,405,540,710,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,1010,'A table for dinner and a film, for','BarlowCondensed-Medium',46,INK,'ms',800)
    p.lines([(200,1190,880,1190)],INK,3)
    p.text(540,1270,'SEATED AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',40,RED,'ms',800)
    for y,s in((1420,'HOST'),(1530,'WHEN')):p.text(170,y,s,'Bungee',30,INK,'ls',150);p.lines([(330,y+16,900,y+16)],INK,3)
    p.hand(540,1650,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,760,'m')
    p.text(540,1760,'The CDA may close the dining room without notice.','BarlowCondensed-Medium',34,TEAL,'ms',800)
    return p
TABLE=(30,44,56);ORDER='sushi|slushie|gyoza|ramen|teriyaki|cookie|snow'
META={'host':'the top scarer on floor F','door':('Door sign: stand by, scare','The scare floor lights: stand by, scare. Scare Floor F, dinner shift. Check your back for socks, a sock is a 2319. Monsters, Inc. tonight.'),'show':('The scare floor leaderboard','The Scare Floor F scare totals board, Sullivan just ahead of Randall, with the shift notes: a 2319 for Sanderson, Wazowski\'s paperwork and a scream shortage'),'place':('Closet door place cards with a secret job','Six closet doors, each in its own colour with its red light, a photo in the top panel and a secret scare assignment on the back'),'game':('Fill the canister','Push your luck with one die: roll and add up the screams, stop and bank them, roll a 1 and it is a 2319. First to fill 50 wins. Scream canisters for the food'),'whole':'The Monsters, Inc. kit laid out flat: the stand by, scare door sign, the scare floor leaderboard, closet door place cards, a fill the canister card and a Harryhausen\'s reservation invite','inside':['A stand by, scare sign for the door','The scare floor leaderboard','A closet door and a secret job for each guest','A fill the canister card for every two guests','A Harryhausen\'s reservation card for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
