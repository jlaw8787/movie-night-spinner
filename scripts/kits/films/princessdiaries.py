"""The Princess Diaries (2001). A shy San Francisco teenager finds out she is heir to the throne of Genovia, and gets lessons in being a princess.
Showpiece: the Genovian Order of the Rose, awarded at the kerb to get out of a cable car prang. Door: Fat Louie's royal cushion. Place: a keyboard with lollies on the keys. Game: princess lessons. Invite: the red leather diary with its lock."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Princess Diaries (2001)";KEY='the-princess-diaries-2001';PRE='pdi'
STILLS={'mia':(16,),'queen':(32,),'joe':(9,),'princess':(31,),'louie':(27,),'lilly':(17,),'ball':(31,)
}
CREDIT="The Princess Diaries (2001), Walt Disney Pictures. Still via TMDB.";SHORT='The Princess Diaries (2001). Still via TMDB.'
INK=(40,30,40);ROSE=(206,72,118);GREEN=(46,104,76);GOLD=(196,156,64);CREAM=(252,246,240);BLUSH=(250,228,232)
S=lambda i:f'pdi-{i}'
CAST=[dict(n='Mia',st='mia',f=(.35,.36,.68),job='You are new at all this. Drop a fork on purpose, then pick it up with great dignity.'),
 dict(n='Queen Clarisse',st='queen',f=(.21,.28,.44),job='You run the lessons. Remind people, kindly, to sit up straight.'),
 dict(n='Joe',st='joe',f=(.68,.22,.4),g=1.15,job='You guard the queen and say very little. Keep watch over the dessert.'),
 dict(n='Princess Mia',st='princess',f=(.69,.27,.46),job='You made it to the throne. Give a short speech before the main course.'),
 dict(n='Fat Louie',st='louie',f=(.7,.56,.5),g=1.3,job='You are the cat of the house. Claim the comfiest seat before the film.'),
 dict(n='Lilly',st='lilly',f=(.74,.34,.52),job='You host your own TV show. Interview someone about the food, and tell them to shut up and listen.')]
stock=lambda k:(38,36,44)
NAME=dict(x=560,y=264,w=520,s=118)
GSTOCK=[CREAM,BLUSH]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1290,w=640,s=108,f='felt',rot=-1,col=[40,30,40],a='m'),host=dict(x=400,y=1446,w=470,s=92),day=dict(x=400,y=1552,w=300,s=92),time=dict(x=730,y=1552,w=150,s=92))
def crown(p,x,y,s=1.,col=INK,fill=False):
    P=[(x-30*s,y+14*s),(x-30*s,y-12*s),(x-15*s,y+2*s),(x,y-20*s),(x+15*s,y+2*s),(x+30*s,y-12*s),(x+30*s,y+14*s)]
    p.draw(lambda d:d.polygon(P,fill=255) if fill else d.polygon(P,outline=255,width=3),col,1.)
def bigcrown(p,x,y,s):
    G=p.on(GOLD);q=lambda L:[(x+a*s,y+b*s) for a,b in L]
    poly(p,q([(-30,12),(-36,-16),(-20,0),(-13,-24),(0,-3),(13,-24),(20,0),(36,-16),(30,12)]),GOLD,1.,7);puff(p,q([(-30,12),(-36,-16),(-20,0),(-13,-24),(0,-3),(13,-24),(20,0),(36,-16),(30,12)]),.4,0)
    p.block(x-32*s,y+11*s,x+32*s,y+20*s,(176,132,48),int(3*s),1.,6)
    for a,b,z in((-36,-19,3.6),(-13,-28,4.4),(13,-28,4.4),(36,-19,3.6)):ball(p,x+a*s,y+b*s,z*s,(250,240,220))
    for i,a in enumerate((-22,-11,0,11,22)):
        if p.low:p.draw(lambda d:d.ellipse((x+a*s-2*s,y+13.5*s,x+a*s+2*s,y+17.5*s),outline=255,width=4),TONER)
        else:ball(p,x+a*s,y+15.5*s,2.6*s,((190,30,60),(40,130,90))[i%2])
LOLLY=((206,44,40),(240,180,30),(40,120,70),(60,90,180),(230,120,30),(110,60,40))
def lolly(p,x,y,r,col):
    """a sugar coated chocolate button"""
    if p.low:wipe(p,x-r,y-r*.8,x+r,y+r*.8);p.draw(lambda d:d.ellipse((x-r,y-r*.8,x+r,y+r*.8),outline=255,width=4),TONER);return
    p.draw(lambda d:d.ellipse((x-r+4,y-r*.8+7,x+r+6,y+r*.8+9),fill=255),(0,0,0),.5,5);P=ring(x,y,r,r*.8);poly(p,P,col,1.);puff(p,P,.5,0);p.draw(lambda d:d.ellipse((x-r*.5,y-r*.5,x-r*.05,y-r*.22),fill=255),(255,255,255),.65,2)
def rose(p,x,y,r,col,line=5,fill=None):
    """a rose engraved in line: petals in turning rings, each one over the last"""
    for j,(q,n) in enumerate(((1.,7),(.78,6),(.57,5),(.37,4),(.2,3))):
        for i in range(n):
            a=2*np.pi*i/n+j*.52;cx,cy=x+r*q*.52*np.cos(a),y+r*q*.52*np.sin(a);z=r*q*.56;P=[(cx+z*(1+.08*np.cos(2*t))*np.cos(t+a),cy+z*.86*np.sin(t+a)) for t in np.linspace(0,6.283,30)]
            if fill and not p.low:k=.72+.07*j+.05*(i%2);poly(p,P,tuple(min(255,int(v*k*1.3)) for v in fill),1.);p.draw(lambda d:d.line(P,fill=255,width=line),col,.9)
            else:
                if p.low:p.draw(lambda d:d.line(P,fill=255,width=line),TONER)
                else:p.draw(lambda d:d.line(P,fill=255,width=line),col)
VIO=(84,44,120)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,216,232),7201,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    if not low:                                         # damask on the wall
        for j in range(-1,10):
            for i in range(-1,8):
                x,y=i*400+(j%2)*200,j*400+60
                for a in range(0,360,60):t=np.radians(a);poly(p,[(x+110*np.cos(t)+58*np.cos(t)*np.cos(u)-26*np.sin(t)*np.sin(u),y+110*np.sin(t)+58*np.sin(t)*np.cos(u)+26*np.cos(t)*np.sin(u)) for u in np.linspace(0,6.28,20)],(214,202,222),.8)
                p.draw(lambda d:d.ellipse((x-34,y-34,x+34,y+34),fill=255),(214,202,222),.8)
    x0,y0,x1,y1=170,560,2310,2460;b=46
    C=curve([(x0-30,y0-30),(x0+b*.6,(y0+y1)/2-500),(x0+b,(y0+y1)/2),(x0+b*.6,(y0+y1)/2+500),(x0-30,y1+30),(x0+600,y1-b),(1240,y1-b-10),(x1-600,y1-b),(x1+30,y1+30),(x1-b*.6,(y0+y1)/2+500),(x1-b,(y0+y1)/2),(x1-b*.6,(y0+y1)/2-500),(x1+30,y0-30),(x1-600,y0+b),(1240,y0+b+10),(x0+600,y0+b)],16,True)
    if not low:p.draw(lambda d:d.polygon([(x+20,y+46) for x,y in C],fill=255),(40,16,60),.55,30)
    poly(p,C,VIO,1.,8);puff(p,C,.75,.02,5)
    path(p,C,p.on(GOLD),30)
    if not low:path(p,C,(250,224,140),8,26)
    for x,y,sx in((x0-30,y0-30,-1),(x1+30,y0-30,1),(x0-30,y1+30,-1),(x1+30,y1+30,1)):   # tassels
        sy=-1 if y<1500 else 1;a=np.arctan2(sy*1.,sx*.45)
        for q in np.linspace(-.2,.2,13):p.draw(lambda d:d.line([(x+30*np.cos(a),y+30*np.sin(a)),(x+150*np.cos(a+q),y+150*np.sin(a+q))],fill=255,width=9),p.on((214,172,70)),1.)
        p.draw(lambda d:d.ellipse((x-34,y-34,x+34,y+34),fill=255),p.on((236,198,96)),1.)
    R=(1560,1010)
    if not low:p.block(1240-R[0]//2-26,1560-R[1]//2-26,1240+R[0]//2+26,1560+R[1]//2+26,GOLD,160,1.)
    p.cut(S('louie'),(.2,.16,.98,.98),R[0],R[1],1240,1560,lambda d,w,h:d.rounded_rectangle((0,0,w,h),280,fill=255),0,1.45);p.box(1240-R[0]//2,1560-R[1]//2,1240+R[0]//2,1560+R[1]//2,p.on((110,70,20)),6,140)
    p.text(1240,930,'FAT LOUIE','Cinzel',170,p.on((250,222,130)),'ms',1600,wt=800,sp=8);p.text(1240,2240,'is not to be disturbed','PinyonScript',180,p.on((250,222,130)),'ms',1600)
    p.text(2060,2370,CREDIT,'CourierPrime-Regular',20,p.on((214,190,230)),'rs')
    bigcrown(p,1240,330,7.4);p.text(1240,2820,'He outranks you','Cinzel',210,p.on(VIO),'ms',2100,wt=800)
    p.text(1240,2990,'Kindly step over the cat. Curtsies are optional. Fish is not.','IMFell',88,INK,'ms',2050);p.lines([(700,3060,1780,3060)],p.on(GOLD),5)
    p.text(1240,3240,'The Princess Diaries tonight, with dinner','PinyonScript',150,p.on(ROSE),'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (252,247,234),7203,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    for k,(c,w) in enumerate(((GREEN,16),(GOLD,5),(GREEN,4))):p.box(90+k*34,90+k*34,2390-k*34,3418-k*34,p.on(c),w)
    def guil(n,x0,x1,y,vert=False):                    # banknote work
        t=np.linspace(0,1,1400);L=x1-x0
        for a in range(6):
            u=x0+L*t;v=y+30*np.sin(2*np.pi*n*t+a*np.pi/6)*np.cos(2*np.pi*n/2*t);path(p,list(zip(v,u)) if vert else list(zip(u,v)),p.on((120,160,130),(150,150,150)),2)
    guil(26,210,2270,230);guil(26,210,2270,3278);guil(38,210,3298,230,True);guil(38,210,3298,2250,True)
    for x,y in((230,230),(2250,230),(230,3278),(2250,3278)):
        if not low:p.draw(lambda d:d.ellipse((x-62,y-62,x+62,y+62),fill=255),(252,247,234),1.)
        else:wipe(p,x-62,y-62,x+62,y+62)
        rose(p,x,y,58,p.on(ROSE),3)
    bigcrown(p,1240,425,4);p.text(1240,590,'THE KINGDOM OF GENOVIA','Cinzel',86,p.on(GREEN),'ms',1700,wt=700,sp=8)
    p.text(1240,850,'Order of the Rose','PinyonScript',300,p.on(ROSE),'ms',1800)
    p.text(1240,1010,'AWARDED ON THE SPOT, WHICH WAS A STEEP HILL','Cinzel',56,INK,'ms',1700,wt=600)
    W,H=1240,640;cx,cy=1240,1440
    if not low:p.draw(lambda d:d.ellipse((cx-W/2-34,cy-H/2-34,cx+W/2+34,cy+H/2+34),fill=255),GOLD,1.)
    p.cut(S('ball'),(.05,.04,.95,.9),W,H,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.06);p.draw(lambda d:d.ellipse((cx-W/2,cy-H/2,cx+W/2,cy+H/2),outline=255,width=7),INK)
    p.draw(lambda d:d.ellipse((cx-W/2-34,cy-H/2-34,cx+W/2+34,cy+H/2+34),outline=255,width=5),INK);p.text(2170,1822,CREDIT,'CourierPrime-Regular',20,(120,110,100),'rs')
    p.text(1240,1920,'For outstanding calm shown by','IMFell',84,INK,'ms',1700)
    for x,a,b in((780,'the police officer','who was about to write a ticket'),(1700,'the cable car conductor','who was parked there first')):p.text(x,2070,a,'PinyonScript',140,p.on(GREEN),'ms',860);p.text(x,2176,b,'IMFell',58,INK,'ms',840)
    L=(('THE INCIDENT','One old car, one hill, one cable car, in that order'),('DAMAGE','Mostly to pride'),('THE TICKET','No longer needed'),('CEREMONY','Brief. There was traffic'))
    for i,(a,b) in enumerate(L):y=2320+i*100;p.text(330,y,a,'Cinzel',46,p.on(ROSE),'ls',420,wt=700);p.text(800,y,b,'IMFell',74,INK,'ls',1340);p.lines([(330,y+28,2150,y+28)],(190,180,150),3)
    # the rosette
    x,y=560,2960
    for s,c in((-1,GREEN),(1,GOLD)):poly(p,[(x+s*20,y),(x+s*110-46,y+230),(x+s*110+6,y+196),(x+s*110+54,y+226),(x+s*110,y)],c,1.,5)
    for i in range(28):
        a,b=i*np.pi/14,(i+1)*np.pi/14;q=(156,180)[i%2];poly(p,[(x+60*np.cos(a),y+60*np.sin(a)),(x+q*np.cos(a),y+q*np.sin(a)),(x+q*np.cos(b),y+q*np.sin(b)),(x+60*np.cos(b),y+60*np.sin(b))],(GREEN,(70,136,102))[i%2],1.,3)
    if not low:p.draw(lambda d:d.ellipse((x-104,y-104,x+104,y+104),fill=255),(252,240,220),1.)
    else:wipe(p,x-100,y-100,x+100,y+100);p.draw(lambda d:d.ellipse((x-104,y-104,x+104,y+104),outline=255,width=5),TONER)
    rose(p,x,y,92,(150,30,70),3,ROSE)
    p.text(1660,2880,'Clarisse','PinyonScript',190,INK,'ms',900);p.lines([(1260,2916,2100,2916)],INK,4);p.text(1680,2972,'QUEEN OF GENOVIA, AND PASSENGER','Cinzel',42,INK,'ms',840,wt=600)
    p.hand(1680,3080,'is this even a real thing?? grandma will not say.','Schoolbell',66,(200,50,120),-2,4,980,'m');p.hand(1680,3166,'so cool.  Mia','Schoolbell',66,(200,50,120),-2,5,980,'m')
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F)
    if p.low:p.box(6,6,CW-6,F-6,TONER,5,20)
    else:tone(p,(1+.05*streak(F,CW,k+2,3,40,False)).astype(np.float32));p.lines([(0,8,CW,8)],(90,88,98),5)
    p.block(40,40,430,F-40,(250,248,240),6,1.,5);p.bleed(S(c['st']),crop(c,366/441),52,52,366,441,c.get('g',1.06),credit=False)
    p.text(470,90,c['n'].upper(),'Cinzel',54,p.on((250,222,130)),'ls',560,wt=700)
    for i,q in enumerate(((220,60,60),(240,180,60),(80,180,120))):p.block(1040+i*34,58,1064+i*34,82,q,4,1.,3)
    p.block(540,130,1130,296,(252,246,236),8,1.,5);p.text(506,232,'F#','Cinzel',30,p.on((170,166,180)),'ms',60)
    # the keys
    n=10;x0=462;w=(CW-x0)/n
    for i in range(n):
        a=x0+i*w;p.block(a,330,a+w-4,F+20,(248,246,238),6,1.,4)
        if not p.low:shade(p,a,330,a+w-4,F,.14)
    for i in range(n-1):
        if i%7 in(2,6):continue
        a=x0+(i+1)*w-24;wipe(p,a,330,a+46,450);p.block(a,330,a+44,448,(24,22,28),4,1.,5)
        if not p.low:p.draw(lambda d:d.line((a+10,338,a+10,430),fill=255,width=5),(110,108,120),.8,2)
    r=np.random.default_rng(k+4)
    for i in range(n):
        a=x0+i*w+w/2
        if r.uniform()<.86:lolly(p,a+r.uniform(-8,8),492+r.uniform(-14,14),24,LOLLY[int(r.integers(6))])
    p.text(CW-20,318,SHORT,'CourierPrime-Regular',12,p.on((170,166,180)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,118,GREEN,0,1.,5);p.text(60,84,'A royal duty','PinyonScript',96,p.on((250,222,130)),'ls',680);p.text(CW-60,80,c['n'],'Cinzel',42,p.on(CREAM),'rs',400,wt=700);job(p,c,60,160,1060,58,'IMFell',lead=1.2);p.text(60,506,'Chin up. Tell nobody.','PinyonScript',76,p.on(ROSE),'ls',1060)
def card(p,n):
    c1=(ROSE,GREEN)[n];c2=(GREEN,ROSE)[n]
    p.text(90,240,'Princess lessons','PinyonScript',150,c1,'ls',1480)
    p.text(90,360,'POISE, PLEASE. STRIKES FOR SLIPS','Cinzel',42,INK,'ls',1480,wt=700)
    p.para(90,440,'Take turns being the queen. Read out a lesson below, and everyone does it until the queen says stop, about twenty seconds. Anyone who wobbles, giggles or slouches gets a strike. Fewest strikes by the end picks the film.','IMFell',48,1480,INK,1.28)
    L=['Walk round your chair with a napkin on your head','Sit perfectly still with your hands folded','Smile and wave like a parade, without a sound','Curtsy or bow, and hold it','Sip a drink with your little finger out','Stand up straight with a spoon on your nose']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'IMFell',42,INK,'ls',1440)
    p.text(90,1450,'STRIKES','Cinzel',38,c1,'ls',900,wt=700)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'CROWNS FOR THE FOOD, OUT OF FIVE','Cinzel',36,c2,'ls',1480,wt=700)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(170,150,150),2)
        for q in range(5):crown(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Most strikes clears the royal table.','IMFell',44,INK,'ls',1480)
def invite(k):
    RED=(140,22,34);p=Page(IW,IH,RED,7240+k,tex='Paper006',amt=1.3);p.CREDIT=SHORT;c=CAST[k]
    tone(p,(1+.05*noise(IH,IW,7,k+3)+.07*noise(IH,IW,120,k+5)).astype(np.float32));G=(226,182,84)
    if not p.low:p.block(0,0,96,IH,(112,14,26),0,1.);p.draw(lambda d:d.line((100,0,100,IH),fill=255,width=10),(60,4,12),.8,4)
    for o,w in((134,8),(156,3)):p.box(o,o-60,IW-o+70,IH-o+60,G,w,16)
    for x,y in((222,182),(962,182),(222,1792),(962,1792)):rose(p,x,y,54,G,3)
    p.text(590,236,'DIARY','Cinzel',120,G,'ms',560,wt=800,sp=14);p.text(590,304,'PRINCESSES ONLY. AND GUESTS','Cinzel',34,G,'ms',560,wt=600)
    def page(q):
        for y in range(90,q.H,106):q.lines([(40,y+4,q.W-40,y+4)],(206,190,200),3)
        q.text(46,86,'Dear diary, tonight I am having','IMFell',54,INK,'ls',610)
        for y,s in((350,'WITH'),(456,'ON')):q.text(50,y,s,'Cinzel',38,p.on(ROSE),'ls',200,wt=700)
        q.text(q.W//2,566,'The Princess Diaries, with dinner','IMFell',46,INK,'ms',700)
    p.slip(590,1400,800,640,0,(252,246,232),page,7250+k)
    p.photo(S(c['st']),crop(c,700/600,True),700,600,590,712,(1.5,-1.5,1,-1,1.5,-1)[k],c.get('g',1.06),border=22)
    # the strap and its lock, off the edge of the page
    p.block(990,1120,IW,1260,(112,14,26),0,1.);P=[(1000+u,1190+v) for u,v in((-66,0),(-44,-84),(30,-104),(80,-104),(80,104),(30,104),(-44,84))];poly(p,P,G,1.);puff(p,P,.5,.02,3);p.draw(lambda d:(d.ellipse((1002,1160,1034,1192),fill=255),d.polygon([(1012,1184),(1024,1184),(1032,1230),(1004,1230)],fill=255)),(60,30,6),1.)
    return p
TABLE=(46,40,52);ORDER="corn dogs|pear crostini|garlic bites|state chicken|fish tacos|sorbet|pear fizz"
META={'host':'the queen of a small European country','door':("Door sign: Fat Louie's cushion",'A purple velvet cushion with gold tassels and Fat Louie in his crown. He is not to be disturbed, and he outranks you'),'show':('The Order of the Rose','A very grand Genovian honour handed out on a steep hill to a police officer and a cable car conductor, with a note from Mia'),'place':('Keyboard place cards','Six keyboards with coloured lollies on the keys and a photo, and a royal duty on the back'),'game':('Princess lessons','Take turns being the queen and set a poise lesson, strikes for anyone who slips, then crowns for the food'),'whole':"The Princess Diaries kit laid out flat: Fat Louie's cushion for the door, the Order of the Rose, keyboard place cards, a princess lessons game card and a red leather diary invite",'inside':["Fat Louie's cushion for the door",'The Order of the Rose','A keyboard with lollies and a royal duty for each guest','A princess lessons card for the table',"A red leather diary for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
