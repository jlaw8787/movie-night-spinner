"""Grease (1978). Senior year, one car, two very different summers.
Showpiece: a page out of the Rydell yearbook, signed. Door: the drive-in board. Place: school pennants. Game: most likely to. Invite: a drive-in ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Grease (1978)';KEY='grease-1978';PRE='grease'
STILLS={
 'car':(23, 0, 0.44, 0.5, 1),
 'wreck':(32, 0, 0.53, 0.42, 1),
 'stands':(36, 0, 0.44, 0.5, 1),
 'track':(33, 0, 0.33, 0.6, 1),
 'soda':(26, 0.65, 0.61, 1, 1),
 'floor':(20, 0, 0.36, 0.5, 0.91),
 'garage':(21, 0.53, 0.53, 0.95, 1),
 'jacket':(40, 0.26, 0.53, 0.68, 1),
 'sea':(39, 0, 0, 0.35, 0.39)
}
CREDIT='Grease (1978), Paramount Pictures. Still via TMDB.';SHORT='Grease (1978). Still via TMDB.'
INK=(28,26,34);PINK=(238,96,146);PALE=(252,222,230);TURQ=(62,176,178);RD=(204,36,44);CREAM=(252,246,232);YE=(250,206,78);BLUE=(36,64,128);PUR=(120,64,140)
S=lambda i:f'grease-{i}'
CAST=[dict(n='Danny',st='jacket',crop=(.05,.0,1,1),g=1.1,job='You are very cool in front of your friends and very sweet when they are not looking. Get caught once.'),
 dict(n='Sandy',st='sea',crop=(.0,.0,1,1),g=1.0,job='Be polite to everyone until dessert. Then come back to the table a completely different person.'),
 dict(n='Kenickie',st='wreck',crop=(.0,.0,1,1),g=1.15,job='You see potential in things. Pick the worst thing in the room and tell everyone what you could do with it.'),
 dict(n='The Dance Floor',st='floor',crop=(.1,.0,1,1),g=1.05,job='Everyone ends up on you. Get three people dancing before dessert. Ten seconds in a doorway counts.'),
 dict(n='Coach Calhoun',st='track',crop=(.0,.0,.9,1),g=1.05,job='This table needs a sport. Suggest four. Blow an imaginary whistle whenever somebody sits down.'),
 dict(n="Greased Lightnin'",st='car',crop=(.2,.0,1,1),g=1.05,job='You used to be a wreck. Accept compliments all night. Make an engine noise when you get up.')]
stock=lambda k:(PALE,CREAM)[k%2]
NAME=dict(x=60,y=276,w=560,s=130)
GSTOCK=[PALE,(214,238,236)]
DISH=dict(x=110,y=(2030,2146),w=640,s=46)
FIELDS=dict(guest=dict(x=540,y=1034,w=780,s=122,f='felt',rot=1,col=[26,25,30],a='m'),day=dict(x=360,y=1210,w=420,s=108,a='m'),time=dict(x=790,y=1210,w=220,s=108,a='m'),host=dict(x=540,y=1396,w=700,s=108,a='m'))
def check(p,x0,y0,x1,y1,s,col):p.draw(lambda d:[d.rectangle((x,y,min(x+s,x1)-1,min(y+s,y1)-1),fill=255) for i,x in enumerate(range(x0,x1,s)) for j,y in enumerate(range(y0,y1,s)) if (i+j)%2==0],col)
def door(low):
    p=Page(2480,3508,TURQ,101,low);p.CREDIT=CREDIT;check(p,0,3268,2480,3508,120,INK)
    if not low:
        p.draw(lambda d:d.polygon([(140,620),(700,180),(1780,180),(2340,620)],fill=255),PINK);p.block(140,600,2340,1960,INK,30)
    else:p.draw(lambda d:d.line([(140,620),(700,180),(1780,180),(2340,620)],fill=255,width=9),TONER);p.box(140,600,2340,1960,TONER,10,30)
    p.text(1240,520,'Drive-in','Pacifico',300,p.on(WHITE),'ms',1300)
    P=[(x,640) for x in range(180,2320,86)]+[(x,1920) for x in range(180,2320,86)]+[(180,y) for y in range(726,1900,86)]+[(2300,y) for y in range(726,1900,86)];p.draw(lambda d:[d.ellipse((x-17,y-17,x+17,y+17),fill=255) for x,y in P],p.on(YE))
    p.block(240,700,2240,1860,CREAM,low=0)
    if low:p.C[700:1860,240:2240]=250
    p.lines([(240,700+i*290,2240,700+i*290) for i in range(1,4)],(170,166,158),5)
    for i,(t,c) in enumerate((('TONIGHT',RD),('GREASE',INK),('AND DINNER',INK),('PARK ANYWHERE',RD))):p.text(1240,700+i*290+236,t,'BarlowCondensed-Bold',290,c,'ms',1860,sp=14)
    p.photo(S('car'),(.0,.0,1,1),1000,630,680,2500,-3,1.0,border=36);p.photo(S('stands'),(.0,.0,1,1),1000,630,1790,2520,2.4,1.05,border=36)
    p.text(1240,3060,'No jackets on the good chairs. No racing before dessert.','FugazOne',96,p.on(WHITE),'ms',2200);p.hand(1240,3210,'so how did you two meet?','covered-by-your-grace',130,p.on(INK),-1,4,1700,'m');return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,CREAM,103,low,folds=());p.CREDIT=CREDIT
    p.text(190,310,'Rydell High','Pacifico',240,RD,'ls',1300);p.text(2290,240,'SENIORS','Graduate',110,INK,'rs');p.text(2290,340,'CLASS OF 1959','Graduate',74,INK,'rs');p.lines([(190,440,2290,440),(190,456,2290,456)],INK,6)
    B=[('jacket',(.0,.0,1,1),'DANNY ZUKO','Track, briefly. Cars, mostly.','see you round, stud',BLUE),('sea',(.0,.0,1,1),'SANDY OLSSON','New this year. Voted nicest. Then came the last day.','how was your summer?',RD),('soda',(.0,.0,1,1),'FROSTY PALACE','Where everybody is when they say they are studying.','get the malt',PUR),('wreck',(.0,.0,1,1),'KENICKIE','Shop class. Asked us to print the before picture.','it runs now I swear',BLUE)]
    for i,(s_,cr,n,t,h,c) in enumerate(B):
        x=190+i%2*1080;y=500+i//2*980;p.bleed(S(s_),cr,x,y,1020,640,1.12);p.box(x,y,x+1020,y+640,INK,6);p.text(x,y+720,n,'Graduate',68,INK,'ls',1020);p.para(x,y+742,t,'CourierPrime-Regular',44,1020)
        p.hand(x+1010,y+708,h,'covered-by-your-grace',84,c,2,i+3,490,'r',bold=2)
    p.lines([(190,2460,2290,2460)],INK,6);p.text(190,2560,'SPRING, IN SHOP CLASS','Graduate',64,INK,'ls');p.bleed(S('car'),(.0,.05,1,.95),190,2600,1160,660,1.0);p.box(190,2600,1350,3260,INK,6)
    for i,(t,f,s_,c,rot) in enumerate((('best seats all year','covered-by-your-grace',130,RD,3),('better than the dance contest','covered-by-your-grace',104,RD,3),('stay cool this summer. K.','ReenieBeanie',110,BLUE,-2),('do NOT cut class again. Coach','NothingYouCouldDo',66,(40,100,60),1),('have a bite, you look thin. Frenchy','GochiHand',72,PUR,-1),('who took my jacket','WaitingfortheSunrise',84,PENCIL,2))):p.hand(1400,[2620,2740,2890,3000,3110,3240][i],t,f,s_,c,rot,20+i,890,'l',bold=2 if i<2 else 0)
    p.text(1240,3400,'RYDELL HIGH. PAGE 12','Graduate',52,INK,'ms');return p.out('show-black' if low else 'show')
def pen(d,w,h):d.polygon([(0,0),(w,h*.5),(0,h)],fill=255)
def front(p,k,c):
    C_=(INK,PINK,BLUE,PUR,RD,TURQ)[k];W=p.on(WHITE)
    if p.low:p.lines([(0,F-150,CW,F-150)],TONER,6)
    else:p.block(0,F-150,CW,F,C_,low=0)
    w,h=530,350;p.draw(lambda d:d.polygon([(CW-28,8),(CW-28,h+48),(CW-28-w-60,(h+56)/2)],fill=255) if not p.low else d.line([(CW-28,8),(CW-28,h+48),(CW-28-w-60,(h+56)/2),(CW-28,8)],fill=255,width=6),C_)
    p.cut(S(c['st']),c['crop'],w,h,CW-46-w/2,28+h/2,lambda d,w,h:d.polygon([(w,0),(w,h),(0,h/2)],fill=255),gain=c['g'])
    p.text(CW-52,F-164,SHORT,'CourierPrime-Regular',13,(100,100,100),'rd') if 0 else p.text(CW-30,F-10,SHORT,'CourierPrime-Regular',13,W,'rs')
    p.text(60,92,'Rydell High','Pacifico',74,C_,'ls');p.text(62,134,'SAVE THIS SEAT FOR','Graduate',28,INK,'ls');p.lines([(60,306,560,306)],INK,5)
    p.text(56,F-52,c['n'],'Pacifico',92,W,'ls',820);p.text(CW-50,F-72,'SENIOR','Graduate',44,W,'rs')
def back(p,k,c):
    C_=(INK,PINK,BLUE,PUR,RD,TURQ)[k];check(p,0,0,CW,40,40,INK);p.text(60,136,"Tonight you're",'FugazOne',56,INK,'ls');p.text(CW-60,140,c['n'],'Pacifico',84,C_,'rs',620);job(p,c,60,186,1060,52);p.text(60,514,'Not a word to the others. Especially not on the bleachers.','FugazOne',32,C_,'ls')
MO=['have seconds','know every single word','fix a car with what is in this room','fall asleep before the big race','drop out of beauty school','cry at the drive-in','come back in completely different clothes','start a food fight','get told to put it out','own the most hair product','say they do not dance, then dance']
def card(p,n):
    c1=(RD,BLUE)[n];check(p,0,GH-90,GW,GH,45,INK)
    p.text(GW/2,250,'Most likely to','Pacifico',210,c1,'ms',1420);p.text(110,356,'RYDELL HIGH SENIOR VOTE','Graduate',58,INK,'ls',900)
    p.lines([(110,396,1550,396)],INK,5);p.para(110,420,'Write one name from this table on each line. No ties, no voting for yourself. Read them out at the end and count who got what.','CourierPrime-Regular',42,1440)
    y=600;h=106
    for i,t in enumerate(MO):
        yy=y+i*h;w=p.text(110,yy+h-24,'... '+t,'FugazOne',50,INK,'ls',980);x=110+width('... '+t,'FugazOne',w)+30;p.lines([(int(x),yy+h-18,1550,yy+h-18)],c1,4)
    p.text(110,1836,'MOST VOTES PICKS THE NEXT FILM','Graduate',50,c1,'ls',1440);p.text(110,1900,'Fewest votes needs to get out more. Start with the bins.','FugazOne',46,INK,'ls',1440)
    p.lines([(110,1934,1550,1934)],INK,5)
    for i in(0,1):
        for q in range(5):
            x=860+q*160;yy=DISH['y'][i]-14;p.cut_dot(x,yy,50,INK,INK);p.cut_dot(x,yy,27,(PINK,YE)[n],INK,3);p.text(x,yy+2,str(q+1),'FugazOne',38,INK,'mm')
    p.text(110,2240,'The food. Five records is a hit.','FugazOne',46,INK,'ls')
IST=['jacket','sea','garage','floor','track','car'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.1,1.05,1.05,1.0,1.05,1.05]
INT=['leave the comb at home','bring a cardigan','bring a spanner','bring the other shoes','bring a whistle','fuel is on us']
def invite(k):
    C_=(INK,PINK,BLUE,PUR,RD,TURQ)[k];p=Page(IW,IH,C_,150+k);p.CREDIT=SHORT;check(p,0,0,IW,90,45,WHITE);check(p,0,1830,IW,1920,45,WHITE)
    p.photo(S(IST[k]),ICR[k],900,520,540,420,(-1.6,1.4,-1,1.8,-1.4,1)[k],IG[k],border=30)
    q=Page(960,1060,CREAM,50+k);q.text(480,112,'One carload','Pacifico',96,C_ if k else RD,'ms',820);q.lines([(90,298,870,298),(90,504,870,504),(130,690,830,690)],INK,3) if 0 else None
    q.text(480,182,'DINNER, THEN GREASE','Graduate',42,INK,'ms',840);q.lines([(90,312,870,312),(90,508,870,508),(130,694,830,694)],INK,3);q.text(480,350,'GATES OPEN','Graduate',34,C_ if k else RD,'mm');q.text(480,548,'ASK AT THE BOOTH FOR','Graduate',34,C_ if k else RD,'mm')
    q.text(480,766,"YOU'RE COMING AS",'Graduate',36,INK,'ms');q.text(480,892,CAST[k]['n'],'Pacifico',110,C_ if k else RD,'ms',820);q.hand(480,1000,INT[k],size=88,rot=.6,seed=k,w=780,a='m')
    A=np.ones((1060,960),np.float32);yy,xx=np.mgrid[0:1060,0:960]
    for x in(0,960):
        for y in range(60,1060,94):A*=np.clip(np.hypot(xx-x,yy-y)-20,0,1)
    p.place(np.clip(q.C,0,255),A,540,1270,0,.45,9)
    return p
TABLE=(196,112,134);ORDER='frosty palace burger|chicken basket|chilli fries|popcorn'
META={'host':'the booth','door':('Door sign: the drive-in board','Drive-in. Tonight, Grease and dinner. Park anywhere.'),'show':('A page from the Rydell yearbook','A signed yearbook page with five photos and messages in different pens'),'place':('School pennant place cards with a secret job','Six cards with a pennant shaped photo to cut and fold, and a secret job on the back'),'game':('Most likely to','A senior vote. Put a name from the table on each line, then give the food its records'),'whole':'The Grease kit laid out flat: the drive-in door sign, a signed yearbook page, pennant cards, a senior vote and a phone invite','inside':['The drive-in board for the door','A page of the Rydell yearbook, signed by everyone','A school pennant and a secret job for each guest','A senior vote each: most likely to','A drive-in ticket for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
