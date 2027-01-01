"""Police Academy (1984). A city lowers its entry rules and a bunch of misfits sign up for police training, to the horror of their instructors.
Showpiece: the driving test report for a very large cadet and a very small car. Door: the recruiting poster, after the mayor crossed out the rules. Place: a cadet's cap. Game: sound check. Invite: the choice Mahoney was given."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Police Academy (1984)";KEY='police-academy-1984';PRE='pa'
STILLS={'mahoney':(17,),'lassard':(7,),'harris':(11,),'karen':(19,),'joggers':(24,),'parade':(18,),'grad':(1,)
}
CREDIT="Police Academy (1984), Warner Bros. Still via TMDB.";SHORT='Police Academy (1984). Still via TMDB.'
INK=(20,24,34);BLUE=(30,50,110);LIGHT=(110,170,220);CREAM=(246,244,236);RED=(190,36,40);GOLD=(214,168,60)
S=lambda i:f'pa-{i}'
GSTOCK=[CREAM,(240,240,232)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def whistle(p,x,y,s=1.):
    """a whistle, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-12*s,x+6*s,y+16*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.rectangle((x-4*s,y-12*s,x+24*s,y-2*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-12*s,y-2*s,x-4*s,y+6*s),outline=255,width=2),INK,1.)
SND=['A helicopter','A dripping tap','A car that will not start','A kettle boiling','A dog that wants a walk','Popcorn popping','A busy fax machine','A squeaky door','A motorbike','A goose','A washing machine','Rain on a tin roof']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Sound check','Bevan',140,c1,'ls',1480)
    p.text(90,360,'MOUTH NOISES ONLY. NO WORDS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Secretly pick a sound from the list, then make it with your mouth, no words and no actions. First to guess it scores a point, and so do you. If nobody gets it in thirty seconds, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,780,'SOUNDS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(SND):
        x=110+(i%2)*740;y=860+(i//2)*85
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'WHISTLES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):whistle(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points gets kitchen duty.','BarlowCondensed-Medium',42,INK,'ls',1480)
NAVY=(24,36,78);SKYB=(150,186,220);BUFF=(240,228,196);REDP=(206,36,40)
stock=lambda k:((206,220,236),(238,226,196),(206,220,236),(238,226,196),(206,220,236),(238,226,196))[k]
NAME=dict(x=624,y=300,w=400,s=110)
FIELDS=dict(guest=dict(x=420,y=1120,w=500,s=110,f='felt',rot=-1,col=[20,24,34]),host=dict(x=420,y=1560,w=520,s=92,col=[26,48,142]),day=dict(x=420,y=1666,w=320,s=92,col=[26,48,142]),time=dict(x=780,y=1666,w=150,s=92,col=[26,48,142]))
CAST=[dict(n='Mahoney',st='mahoney',f=(.24,.36,.7),g=1.15,job='You love a harmless prank. Pull one tiny, kind prank on the host tonight, then own up.'),
 dict(n='Commandant Lassard',st='lassard',f=(.61,.36,.64),g=1.1,job='You are kind but not paying attention. Give a little speech welcoming everyone, and get one name wrong.'),
 dict(n='Lieutenant Harris',st='harris',f=(.33,.33,.66),job="You love rules. Inspect everyone's plate tonight and award a point for the cleanest one."),
 dict(n='Karen Thompson',st='karen',f=(.58,.3,.48),job='You are here to prove yourself. Take on the hardest job at the table tonight and nail it.'),
 dict(n='The Cadets',st='joggers',f=(.45,.48,.96),g=1.1,job='You are a team. Get everyone at the table to raise a glass together, at the same time.'),
 dict(n='The Parade Ground',st='parade',f=(.44,.48,.9),job='You keep everyone in line. Organise the queue for seconds, nice and tidy.')]
def out(p,x0,x1,y,seed=1,w=22):
    """crossed out with a fat marker"""
    sketch(p,[(x0-30,y+10),((x0+x1)/2,y-14),(x1+34,y-4)],p.c(REDP),w,seed,amp=7);sketch(p,[(x0-10,y+34),((x0+x1)/2,y+14),(x1+20,y+26)],p.c(REDP),w-8,seed+1,amp=7)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else BUFF,3001,low,tex='Paper001',amt=.9);p.CREDIT=CREDIT
    p.box(70,70,2410,3438,p.on(NAVY),16);p.box(110,110,2370,3398,p.on(REDP),6)
    p.text(1240,380,'POLICE ACADEMY','Graduate',230,p.on(NAVY),'ms',2080);p.text(1240,520,'IS LOOKING FOR THE BEST','Graduate',110,p.on(REDP),'ms',1900)
    p.bleed(S('grad'),(0,0,1,1),170,600,2140,1204,1.08);p.box(170,600,2310,1804,p.on(NAVY),8)
    for i,(t,n) in enumerate((('HEIGHT: OVER SIX FEET','any'),('WEIGHT: FIGHTING FIT','sure'),('SCHOOL: TOP OF THE CLASS','went once'),('RECORD: SPOTLESS','ask later'))):
        y=2000+i*190;z=p.text(230,y,t,'Graduate',112,INK,'ls',1380);x1=230+width(t,'Graduate',z);a=230+width(t.split(':')[0]+': ','Graduate',z);out(p,a,x1,y-50,i*3+2);p.hand(max(x1+90,1500),y,n,'PermanentMarker',140,REDP,-3,i+2,2290-max(x1+90,1500))
    p.hand(1240,2830,'we take everybody now. the mayor','PermanentMarker',150,REDP,-1.5,9,2000,'m')
    p.block(70,2960,2410,3438,NAVY,0,1.,8);p.text(1240,3150,'REPORT FOR DINNER','Graduate',200,p.on(BUFF),'ms',2000);p.text(1240,3320,'Police Academy tonight. Cadets, wipe your boots','Oswald',100,p.on(SKYB),'ms',2060,wt=500)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (196,214,200),3003,low,tex='Paper001',amt=.8);p.CREDIT=CREDIT
    p.block(130,130,2350,420,NAVY,0,1.,8);p.text(190,300,'DRIVING TEST REPORT','Graduate',150,p.on(WHITE),'ls',1500);p.text(190,380,'METROPOLITAN POLICE ACADEMY. ONE COPY, PLEASE','Oswald',54,p.on(SKYB),'ls',1500,wt=500);p.text(2290,330,'FORM 84','Graduate',84,p.on(WHITE),'rs',460)
    p.box(130,130,2350,3378,NAVY if not low else TONER,8)
    for i,(a,b) in enumerate((('CADET','Hightower. Quiet. Enormous.'),('OCCUPATION BEFORE','florist'),('LESSONS SO FAR','one. last night. in a borrowed car'),('CAR','small hatchback, belongs to another cadet'))):
        y=560+i*130;p.text(190,y,a,'Oswald',56,p.on(NAVY),'ls',520,wt=600);p.hand(760,y+4,b,'ReenieBeanie',132,BIRO,0,i+2,1500);p.lines([(190,y+34,2290,y+34)],p.on((120,140,124)),3)
    # the car from above, seats and all
    x0,x1,y0,y1=300,1560,1230,2070;cy=(y0+y1)/2;LN=p.on((40,60,90))
    wipe(p,200,1090,2290,2210);p.block(190,1090,2290,2210,(244,246,236),0,1.,5);p.text(230,1170,'CAR AS RETURNED, SEEN FROM ABOVE','Oswald',56,p.on(NAVY),'ls',1100,wt=600)
    p.draw(lambda d:d.rounded_rectangle((x0,y0,x1,y1),150,outline=255,width=12),LN);p.draw(lambda d:d.rounded_rectangle((x0+330,y0+70,x1-150,y1-70),70,outline=255,width=8),LN)
    for x in(x0+170,x1-330):
        for y in(y0-30,y1-20):p.block(x,y,x+210,y+50,(50,54,62),16,1.,6)
    p.lines([(x0+60,y0+180,x0+300,y0+230),(x0+60,y1-180,x0+300,y1-230)],LN,6);p.draw(lambda d:d.ellipse((x0+390,y1-330,x0+470,y1-130),outline=255,width=10),LN)
    for y in(y0+130,y1-340):
        for q in range(0,210,26):p.lines([(x0+520+q,y,x0+520+q+12,y),(x0+520+q,y+210,x0+520+q+12,y+210)],p.on(REDP),6)
        for q in range(0,210,26):p.lines([(x0+520,y+q,x0+520,y+q+12),(x0+730,y+q,x0+730,y+q+12)],p.on(REDP),6)
        sketch(p,[(x0+550,y+30),(x0+700,y+180)],p.c(REDP),14,int(y),amp=3);sketch(p,[(x0+700,y+30),(x0+550,y+180)],p.c(REDP),14,int(y)+2,amp=3)
    p.draw(lambda d:d.rounded_rectangle((x0+830,y0+110,x1-180,y1-110),40,outline=255,width=8),LN)
    p.hand(1640,1330,'front seats: none','PermanentMarker',92,REDP,-2,11,620);p.hand(1640,1450,'he took them out','PermanentMarker',92,REDP,-2,12,620);p.hand(1640,1570,'by hand','PermanentMarker',92,REDP,-2,13,620);p.hand(1640,1810,'drives from the back','ReenieBeanie',120,BIRO,0,14,620);p.hand(1640,1920,'legs in the front','ReenieBeanie',120,BIRO,0,15,620);p.hand(1640,2070,'honestly? comfy','ReenieBeanie',120,BIRO,0,16,620)
    # marks
    for i,(a,b,ok) in enumerate((('MIRROR, SIGNAL','mostly signal',1),('CONES STILL STANDING','two of thirty',0),('USE OF HORN','that was Cadet Jones, with his mouth',0),('REVERSE PARKING','picked it up and put it there',1))):
        y=2340+i*128;p.text(190,y,a,'Oswald',56,p.on(NAVY),'ls',640,wt=600);p.hand(860,y+4,b,'ReenieBeanie',118,BIRO,0,i+30,720);p.box(1600,y-66,1670,y+4,INK,5);q=[(1610,y-30),(1634,y-6),(1690,y-96)] if ok else [(1608,y-60),(1664,y)];sketch(p,q,p.c((30,110,50) if ok else REDP),12,i+50,amp=2)
        if not ok:sketch(p,[(1664,y-60),(1608,y)],p.c(REDP),12,i+60,amp=2)
        p.lines([(190,y+34,1690,y+34)],p.on((120,140,124)),3)
    p.photo(S('harris'),face((.32,.4,.8),430/490),430,490,2060,2540,3,1.1,border=20,tapes=((-1.,-.97,38),(1.,-.97,-38)))
    p.hand(2060,2900,'Lt Harris. not amused','GochiHand',74,INK,3,40,500,'m')
    p.lines([(190,2960,2290,2960)],p.on(NAVY),7);p.text(190,3060,'RESULT','Oswald',60,p.on(NAVY),'ls',300,wt=600);p.stamp('PASSED, SOMEHOW',1180,3090,-3,140,(30,110,50),'Graduate',None)
    p.hand(190,3330,'Lovely drive. Who are you again?','PinyonScript',150,BIRO,0,41,1400);p.text(2290,3330,'E. LASSARD, COMMANDANT','Oswald',56,p.on(NAVY),'rs',640,wt=600)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    NV=(26,34,62)
    if not p.low:p.draw(lambda d:d.ellipse((60,26,CW-60,560),fill=255),(40,44,60),.35,12)
    # crown, band, peak
    P=[(70,214)]+[(x,y) for x,y in zip(np.linspace(90,CW-90,40),214-186*np.sin(np.linspace(.18,np.pi-.18,40))**.55)]+[(CW-70,214),(CW-120,380),(120,380)]
    wipe(p,60,14,CW-60,F-10);poly(p,P,NV,1.,8)
    V=[(112,392)]+[(x,392+128*np.sin(t)**.7) for x,t in zip(np.linspace(112,CW-112,50),np.linspace(0,np.pi,50))]+[(CW-112,392)];poly(p,V,(14,15,20),1.,8);p.block(104,352,CW-104,402,(206,172,84),10,1.,6)
    if not p.low:
        yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);M=Image.new('L',(CW,F),0);ImageDraw.Draw(M).polygon([tuple(q) for q in P],fill=255);M=blur(np.asarray(M,np.float32)/255,2);tone(p,(1+M*(.55*np.exp(-(((xx-CW*.4)/360)**2+((yy-70)/60)**2))+.03*np.sin(xx*.8+yy*.8))).astype(np.float32));p.draw(lambda d:d.arc((240,330,CW-240,500),25,80,fill=255,width=14),(150,160,180),.5,7)
        for x in range(112,CW-112,16):p.lines([(x,358,x+8,396)],(160,126,48),3)
    p.cut_dot(330,208,166,(206,172,84),TONER,6)
    p.cut(S(c['st']),crop(c,1),292,292,330,208,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06));p.draw(lambda d:d.ellipse((182,60,478,356),outline=255,width=6),p.on((120,90,30)),1.)
    wipe(p,590,186,1046,344);p.block(590,186,1046,336,(252,250,242),8,1.,6);p.text(815,160,c['n'],'Graduate',44,p.on(WHITE),'ms',440)
    p.text(CW//2,462,'CADET. PLEASE BE PATIENT','Graduate',44,(226,196,110) if not p.low else TONER,'ms',640);p.text(CW-16,F-10,SHORT,'CourierPrime-Regular',12,INK,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(252,250,242),0,1.,0);p.block(0,0,CW,118,NAVY,0,1.,5);p.text(60,82,'Orders from the top','Graduate',54,p.on((226,196,110)),'ls',580);p.text(CW-60,80,c['n'],'Graduate',36,p.on(WHITE),'rs',400);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'Top secret. Tell nobody, cadet.','Graduate',38,p.on(REDP),'ls',1060)
def invite(k):
    p=Page(IW,IH,NAVY,3040+k,tex='Paper001',amt=.9);p.CREDIT=SHORT;c=CAST[k]
    def slip(q):
        q.text(q.W//2,110,'YOU HAVE A CHOICE','Graduate',86,NAVY,'ms',840);q.text(q.W//2,170,'THE JUDGE IS BEING VERY NICE ABOUT THIS','Oswald',38,INK,'ms',800,wt=500)
        q.text(70,1046,'NAME','Oswald',44,NAVY,'ls',wt=600);q.lines([(340,1066,q.W-70,1066)],INK,3)
        for y,t in((1210,'JAIL'),(1330,'THE ACADEMY, WITH DINNER')):q.box(74,y-74,150,y+2,INK,6);q.text(190,y,t,'Graduate',66,INK,'ls',680)
        sketch(q,[(84,1296),(114,1326),(186,1216)],REDP,18,k+3,amp=3);q.hand(440,1206,'no thanks','PermanentMarker',88,REDP,-3,4,420)
        for y,s in((1480,'SERGEANT'),(1586,'ROLL CALL')):q.text(70,y,s,'Oswald',44,NAVY,'ls',260,wt=600);q.lines([(340,y+18,q.W-70,y+18)],INK,3)
        q.text(q.W//2,1700,'Police Academy, with dinner','Graduate',48,REDP,'ms',800)
    p.slip(540,970,940,1760,0,BUFF,slip,k+5);p.photo(S(c['st']),crop(c,780/620,True),780,620,540,652,(1,-1,.8,-.8,1,-1)[k],c.get('g',1.06),border=18)
    return p
TABLE=(30,40,70);ORDER="cornbread|soup|meatloaf|chicken parmigiana|cake|lemonade"
META={'host':'the commandant who runs the academy','door':('Door sign: the recruiting poster','A police academy recruiting poster with the parade from the film, and every rule crossed out in red marker'),'show':('The driving test report','The driving test form for a very large cadet and a very small car, with a plan of the missing front seats'),'place':('Cadet cap place cards','Six cadet caps with the photo as the badge, and orders from the top on the back'),'game':('Sound check','Make a sound with your mouth only and the table races to guess it, then whistles for the food'),'whole':'The Police Academy kit laid out flat: a recruiting poster door sign, the driving test report, cadet cap place cards, a sound check game card and a choice slip invite','inside':['A recruiting poster for the door','The driving test report','A cadet cap and secret orders for each guest','A sound check card for the table',"A choice to make for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
