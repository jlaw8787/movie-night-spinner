"""Groundhog Day (1993). The second of February. Then the second of February.
Showpiece: the calendar where every day is the 2nd. Door: the forecast. Place: Channel 9 press passes. Game: how many times. Invite: tomorrow's page, same as today's."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Groundhog Day (1993)';KEY='groundhog-day-1993';PRE='hog'
CREDIT='Groundhog Day (1993), Columbia Pictures. Still via TMDB.';SHORT='Groundhog Day (1993). Still via TMDB.'
SKY=(72,132,178);PALE=(214,230,240);BR=(96,58,36);RD=(200,44,38);CREAM=(251,246,232);NAVY=(26,48,84)
S=lambda i:f'hog-{i}'
CAST=[dict(n='Phil Connors',st=22,crop=(.38,.0,1,.95),g=1.0,job='You have done this night before. Tell two people what they are about to say next.'),
 dict(n='Rita',st=28,crop=(.20,.0,.88,1),g=1.2,job='You always drink to world peace. Make that toast twice tonight, and mean it both times.'),
 dict(n='Larry',st=27,crop=(.60,.0,1,.72),g=1.1,job='Nobody thanks the cameraman. Take five photos and complain about the light in every one.'),
 dict(n='Ned Ryerson',st=19,crop=(.48,.06,.86,.74),g=1.15,job='You know everybody from school. Greet three people like old friends. Then sell them something.'),
 dict(n='The Mayor',st=9,crop=(.50,.0,1,.90),g=1.05,job='Every announcement is official. Introduce the next dish to the crowd. Unroll something first.'),
 dict(n='The Groundhog',st=9,crop=(.08,.14,.50,.95),g=1.1,job='If you see your shadow, leave the room and count to six. Come back in and start the night again.')]
stock=lambda k:CREAM
NAME=dict(x=604,y=300,w=470,s=136)
GSTOCK=[PALE,(250,236,206)]
DISH=dict(x=110,y=(2112,2206),w=870,s=46)
FIELDS=dict(guest=dict(x=540,y=1186,w=800,s=170,f='felt',rot=1,col=[26,25,30],a='m'),day=dict(x=330,y=1396,w=400,s=108,a='m'),time=dict(x=800,y=1396,w=240,s=108,a='m'),host=dict(x=540,y=1558,w=640,s=108,a='m'))
def flake(d,x,y,r,w=6):
    for a in np.arange(0,np.pi,np.pi/3):
        c,s_=np.cos(a),np.sin(a);d.line((x-r*c,y-r*s_,x+r*c,y+r*s_),fill=255,width=w)
        for t in(-1,1):
            for b in(-.6,.6):d.line((x+t*r*.6*c,y+t*r*.6*s_,x+t*r*.95*np.cos(a+b*.6),y+t*r*.95*np.sin(a+b*.6)),fill=255,width=w)
def door(low):
    p=Page(2480,3508,CREAM,15,low);p.CREDIT=CREDIT
    p.block(0,0,2480,700,NAVY,low=0);p.text(1240,360,'TODAY: DINNER','BarlowCondensed-Bold',380,p.on(WHITE),'ms',2160);p.text(1240,590,'TOMORROW: SAME AGAIN','BarlowCondensed-Bold',240,p.on((250,204,84)),'ms',2160)
    p.bleed(S(1),(.0,.0,1,1),0,700,2480,1395,1.25)
    p.block(0,2095,2480,2215,RD,low=0);p.text(1240,2158,'YOUR FIVE DAY FORECAST, PUNXSUTAWNEY','BarlowCondensed-Bold',92,p.on(WHITE),'mm',2200,sp=3)
    if low:p.lines([(0,2215,2480,2215)],TONER,8)
    w=444;x0=130
    for i in range(5):
        x=x0+i*w;p.block(x+12,2270,x+w-12,2960,PALE,24,low=5);p.text(x+w/2,2380,'FEB','BarlowCondensed-Bold',100,NAVY,'ms');p.text(x+w/2,2660,'2','AbrilFatface',330,RD,'ms');p.draw(lambda d:flake(d,x+w/2,2752,52),SKY);p.text(x+w/2,2908,'Dinner','BarlowCondensed-Bold',96,NAVY,'ms')
    p.text(1240,3190,'GROUNDHOG DAY TONIGHT, WITH DINNER','BarlowCondensed-Bold',170,NAVY,'ms',2180,sp=3)
    p.hand(1240,3370,'watch out for that first step',size=150,rot=-1,seed=4,a='m');return p.out('door-black' if low else 'door')
NOTE=['met Ned','puddle','Ned again','puddle again','no tomorrow','ate it all','flat tyre','stole Phil','more winter','bad snowman','world peace','slapped','slapped','slapped','piano lesson','French poetry','piano lesson','Ned (hugged)','caught a kid','piano lesson','ice sculpture','fixed a tyre','caught him','no thank you','piano (good)','Rita smiled','insurance','']
def show(low):
    p=Page(2480,3508,(252,250,242),27,low);p.CREDIT=CREDIT
    p.bleed(S(34),(.0,.0,1,1),0,0,2480,1290,1.05);p.block(0,1290,2480,1620,RD,low=0)
    p.text(130,1540,'February','AbrilFatface',300,p.on(WHITE),'ls',1130);p.text(2350,1470,'PUNXSUTAWNEY, PENNSYLVANIA','BarlowCondensed-Bold',84,p.on(WHITE),'rs',960,sp=2);p.text(2350,1560,'WEATHER CAPITAL OF THE WORLD','BarlowCondensed-Bold',62,p.on((255,222,170)),'rs',960,sp=2)
    if not low:
        for x in range(70,2480,117):p.draw(lambda d:d.ellipse((x-15,18,x+15,48),fill=255),(250,250,250))
    X0_,w=80,(2480-160)/7;y=1650
    for i,t in enumerate(('MON','TUE','WED','THU','FRI','SAT','SUN')):p.text(X0_+w*(i+.5),y+66,t,'BarlowCondensed-Bold',72,NAVY,'ms')
    y=1750;h=400;p.lines([(X0_,y+i*h,2400,y+i*h) for i in range(5)]+[(X0_+i*w,y,X0_+i*w,y+4*h) for i in range(8)],NAVY,5)
    for i in range(28):
        x=X0_+i%7*w;yy=y+i//7*h;last=i==27
        p.text(x+w/2,yy+250,'3' if last else '2','AbrilFatface',250,RD if last else NAVY,'ms')
        t=NOTE[i];
        if t:p.hand(x+w/2,yy+356,t,size=96,col=BIRO if i<20 else (30,104,60),rot=(-3,2,-1,3)[i%4],seed=i,w=w-34,a='m')
        if i in(11,12,13):p.strike([(x+70,yy+70),(x+w-70,yy+250)],BIRO,8)
    x=X0_+6.5*w;yy=y+3.5*h-45;p.strike([(x+145*np.cos(a),yy+138*np.sin(a)) for a in np.linspace(-2,4.9,34)],RD,14);p.hand(x,yy+222,'finally',size=100,col=RED,seed=8,a='m',w=300)
    p.text(1240,3440,'If you lose a page, do not worry. There is another one just like it.','CourierPrime-Regular',52,TONER,'ms',2200);return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.bleed(S(c['st']),c['crop'],0,0,520,F,c['g']);p.block(520,0,CW,140,NAVY,low=0);p.text(560,74,'CHANNEL 9','BarlowCondensed-Bold',96,p.on(WHITE),'lm',330);p.text(CW-40,50,'PITTSBURGH','BarlowCondensed-Bold',44,p.on(WHITE),'rm',sp=2);p.text(CW-40,98,'WEATHER','BarlowCondensed-Bold',44,p.on((250,204,84)),'rm',sp=2)
    if p.low:p.lines([(520,140,CW,140),(522,0,522,F)],TONER,6)
    p.lines([(570,326,1130,326)],NAVY,5);p.text(570,180,'PRESS PASS, GOBBLER\'S KNOB','BarlowCondensed-Bold',40,RD,'lm',560,sp=2);p.text(570,360,'TODAY, AND TODAY, AND TODAY','BarlowCondensed-Bold',30,NAVY,'lm',560,sp=2)
    p.text(570,460,c['n'].upper(),'BarlowCondensed-Bold',100,NAVY,'ls',560);p.text(570,515,'VALID 2 FEBRUARY ONLY','BarlowCondensed-Medium',36,TONER,'ls',sp=2);p.draw(lambda d:flake(d,1096,496,32,5),SKY)
def back(p,k,c):
    p.block(0,0,CW,130,RD,low=0);p.text(56,68,"TONIGHT YOU'RE",'BarlowCondensed-Bold',50,p.on(WHITE),'lm',sp=2);p.text(CW-56,68,c['n'].upper(),'BarlowCondensed-Bold',96,p.on(WHITE),'rm',660)
    if p.low:p.lines([(56,130,CW-56,130)],TONER,6)
    job(p,c,60,178,1060);p.text(60,506,'You got the same card yesterday.','BarlowCondensed-Medium',38,NAVY,'ls')
CT=['The clock flips to six','Ned Ryerson says hello','A foot goes in the puddle','Phil gets slapped','A groundhog gets held up','Phil plays the piano','Somebody throws a snowball','Phil orders at the diner','Someone sings about the sun or the rain','Phil is nice to someone']
CT[8]='That song on the radio'
def card(p,n):
    p.block(0,0,GW,368,(NAVY,BR)[n],low=0);p.text(96,180,'How many times?','AbrilFatface',190,p.on(WHITE),'ls',1470);p.text(100,318,'GROUNDHOG DAY. GUESS FIRST, THEN COUNT','BarlowCondensed-Bold',72,p.on((250,204,84)),'ls',1470,sp=2)
    p.text(96,452,'WEATHER WATCHER','BarlowCondensed-Bold',52,TONER,'ls');p.lines([(460,456,1564,456)])
    y=510;[p.text(x,y+40,t,'BarlowCondensed-Bold',48,TONER,a) for x,t,a in((120,'HOW MANY TIMES...','lm'),(890,'GUESS','mm'),(1170,'COUNT AS YOU GO','mm'),(1480,'TOTAL','mm'))]
    y=590;h=122
    for i,t in enumerate(CT):
        yy=y+i*h
        if i%2==0:p.block(96,yy,1564,yy+h,WHITE,low=0,op=.75)
        L=wrap(t,'BarlowCondensed-Bold',58,650);p.text(120,yy+h/2,t,'BarlowCondensed-Bold',58,TONER,'lm',680)
    p.lines([(96,y+i*h,1564,y+i*h) for i in range(11)]+[(x,y,x,y+10*h) for x in(96,820,960,1396,1564)],TONER,4)
    p.text(96,1892,'CLOSEST GUESS ON EACH LINE TAKES THE POINT','BarlowCondensed-Bold',62,RD,'ls',1470);p.text(96,1958,'Most points picks the next film. It cannot be this one again.','CourierPrime-Regular',40,TONER,'ls',1470)
    p.lines([(96,2134,1564,2134),(96,2228,1564,2228)],TONER,3);p.lines([(96,2000,1564,2000)],TONER,8);p.text(1564,2032,'THE FOOD, OUT OF FIVE','BarlowCondensed-Bold',38,TONER,'rm');rate(p,sys.modules[__name__],1530,128,62,'BarlowCondensed-Bold');p.text(GW/2,2316,'Do it all again tomorrow.','CourierPrime-Regular',40,TONER,'ms')
IST=[33,28,27,19,18,9];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.22,.0,1,1),(.12,.0,.88,.92),(.0,.0,1,1),(.0,.0,.9,1)];IG=[1.1,1.2,1.1,1.15,1.05,1.1]
INT=['skip the puddle','bring a toast','bring the good camera','bring your policy','bring the scroll','do not look behind you']
def invite(k):
    p=Page(IW,IH,(120,160,190),70+k,tex='Paper006');p.CREDIT=SHORT;p.draw(lambda d:[flake(d,x,y,r,5) for x,y,r in((60,840,44),(1020,900,54),(40,1500,50),(1040,1420,40),(70,1860,40),(1000,1870,46))],WHITE,.7)
    p.photo(S(IST[k]),ICR[k],920,640,540,390,(1.4,-1.2,1.6,-1,1.2,-1.6)[k],IG[k],border=30)
    q=Page(900,1080,(253,251,243),40+k);q.block(0,0,900,200,RD);q.text(450,110,'February','AbrilFatface',150,WHITE,'mm');q.draw(lambda d:[d.ellipse((x-13,14,x+13,40),fill=255) for x in range(60,900,98)],(120,160,190))
    q.lines([(60,470,840,470),(60,668,840,668),(60,828,840,828)],NAVY,3)
    q.text(450,250,'THE SAME AGAIN, WITH','BarlowCondensed-Bold',44,NAVY,'mm',sp=4)
    q.text(450,534,'DINNER AND A MOVIE. AGAIN','BarlowCondensed-Bold',46,RD,'mm',sp=3);q.text(230,698,'THE DAY','BarlowCondensed-Bold',34,NAVY,'mm',sp=4);q.text(700,698,'THE TIME','BarlowCondensed-Bold',34,NAVY,'mm',sp=4);q.text(450,858,'YOU KNOW THE HOST','BarlowCondensed-Bold',34,NAVY,'mm',sp=4)
    q.text(450,934,"TONIGHT, AS ALWAYS, YOU'RE",'BarlowCondensed-Bold',36,NAVY,'mm',sp=2);q.text(450,1036,CAST[k]['n'].upper(),'BarlowCondensed-Bold',96,RD,'ms',800)
    p.place(np.clip(q.C,0,255),np.ones((1080,900),np.float32),540,1290,0,.4,9);p.hand(540,1890,INT[k],'covered-by-your-grace',66,NAVY,-1,k,800,'m');return p
TABLE=(150, 178, 198);ORDER='feast|roast chicken|pancakes|eggs'
META={'host': 'same as last night', 'door': ('Door sign: the five day forecast', 'Today, dinner. Tomorrow, same again. Groundhog Day tonight.'), 'show': ('The calendar where every day is the 2nd', 'A February calendar where every day is the 2nd, with notes in pen, until the last square says 3'), 'place': ('Press pass place cards with a secret job', 'Six Channel 9 press passes to cut and fold, a photo on the front and a secret job on the back'), 'game': ('How many times counting cards', 'A counting card. Guess how many times ten things happen, then count, then score the food'), 'whole': 'The Groundhog Day kit laid out flat: the forecast door sign, the February calendar, press passes, a counting card and a phone invite', 'inside': ['A five day forecast for the door', 'The February calendar, all of it the 2nd', 'A Channel 9 press pass and a secret job for each guest', 'A counting card each: guess first, then count', 'A phone invite for each guest, same as yesterday']}
if __name__=='__main__':run(sys.modules[__name__])
