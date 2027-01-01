"""Fletch (1985). An undercover reporter with a name for every occasion gets a very strange offer from a millionaire.
Showpiece: his yellow legal pad, who he has been this week. Door: the tennis court at the club, seen from above. Place: a driver's licence in a name that is not yours. Game: alias. Invite: a charge slip signed to somebody else's account."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Fletch (1985)";KEY='fletch-1985';PRE='fl'
STILLS={'fletch':(2,),'pair':(1,),'patient':(7,),'scrubs':(3,)
}
CREDIT="Fletch (1985), Universal Pictures. Still via TMDB.";SHORT='Fletch (1985). Still via TMDB.'
INK=(24,28,34);GREEN=(30,96,64);NAVY=(32,54,104);RED=(190,44,44);CREAM=(246,242,230);DARK=(22,40,32)
S=lambda i:f'fl-{i}'
LEGAL=(250,232,136);COURT=(44,122,84);OUTER=(28,86,62);BALL=(214,232,70);SEA=(120,190,210);SUN=(250,176,90)
stock=lambda k:((214,232,236),(246,226,206),(220,232,214),(226,222,238),(246,234,200),(214,226,240))[k]
NAME=dict(x=560,y=292,w=540,s=116)
FIELDS=dict(guest=dict(x=540,y=1240,w=840,s=138,f='felt',rot=-1,col=[24,34,90],a='m'),host=dict(x=400,y=1400,w=570,s=98,col=[24,40,120]),day=dict(x=400,y=1520,w=330,s=98,col=[24,40,120]),time=dict(x=780,y=1520,w=190,s=98,col=[24,40,120]))
CAST=[dict(n='Fletch',st='fletch',f=(.57,.27,.54),g=1.45,job='You have a fake name for every occasion. Use a different one each time somebody speaks to you.'),
 dict(n='Gail',st='pair',f=(.42,.36,.56),fi=(.41,.36,.5),job='You are sharp and you do not buy any of it. Ask everyone a question they did not see coming.'),
 dict(n='Mr Babar',st='patient',f=(.62,.33,.64),job='You are not really sick, just nosy. Spell your name for anyone who asks, and get it slightly wrong.'),
 dict(n='Dr Rosenrosen',st='scrubs',f=(.4,.35,.68),job='You are definitely a doctor. Inspect each plate before anyone eats, and say hmm.'),
 dict(n='The Real Doctor',st='scrubs',f=(.72,.42,.78),fi=(.7,.42,.7),job='You are the only one here who knows what they are doing. Let it show on your face.'),
 dict(n='The Underhills\' Guest',st='pair',f=(.66,.28,.54),fi=(.68,.28,.5),job='You are with the Underhills. Order like it is free and thank them by name.')]
GSTOCK=[CREAM,(236,234,220)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def pad(p,x,y,s=1.):
    """a little reporter's notepad, for scores"""
    p.draw(lambda d:d.rectangle((x-16*s,y-22*s,x+16*s,y+22*s),outline=255,width=3),INK,1.)
    p.lines([(x-10*s,y-8*s,x+10*s,y-8*s),(x-10*s,y+2*s,x+10*s,y+2*s),(x-10*s,y+12*s,x+6*s,y+12*s)],INK,2)
COVERS=['A pilot on a day off','A tennis coach','A visiting surgeon','A health inspector','A famous chef','A lost tourist','A golf pro','A plumber','A museum guide','A lifeguard']
def card(p,n):
    c1=(GREEN,NAVY)[n];c2=(NAVY,GREEN)[n]
    p.text(90,240,'Alias','Oswald',150,c1,'ls',1480,wt=600)
    p.text(90,360,'STAY IN CHARACTER OR GET CAUGHT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a cover story from the list without saying it, and make up a fake name to go with it. The table gets five questions to work out who you are pretending to be. If nobody guesses, you score a point. Whoever guesses right scores the point instead.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'COVER STORIES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(COVERS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',700)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'NOTEPADS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,150,140),2)
        for q in range(5):pad(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points signs for the bill. Under their real name.','BarlowCondensed-Medium',42,INK,'ls',1480)
def ball(p,x,y,r):
    if not p.low:p.draw(lambda d:d.ellipse((x-r+r*.5,y-r+r*.6,x+r+r*.5,y+r+r*.6),fill=255),(14,50,36),.5,r*.16)
    p.cut_dot(x,y,r,BALL,p.on((150,170,30)),5)
    if not p.low:p.draw(lambda d:d.ellipse((x-r*.7,y-r*.75,x+r*.15,y),fill=255),(244,250,170),.6,r*.2)
    for s in(-1,1):p.draw(lambda d:d.line([(x+s*r*(.36+.24*abs(t)**2),y+t*r*.76) for t in np.linspace(-1,1,20)],fill=255,width=max(5,int(r*.07)),joint='curve'),p.on(WHITE))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else OUTER,6201,low,tex='Paper006',amt=1.4);p.CREDIT=CREDIT;W=p.on(CREAM)
    if not low:
        p.block(240,220,2240,3290,COURT,0,1.);r=np.random.default_rng(3)
        for i in range(5):smudge(p,int(r.uniform(400,2000)),int(r.choice((420,3080))),int(r.integers(300,700)),int(r.integers(90,200)),(210,220,190),i+3,.12)
    L=[(240,220,2240,220),(240,3290,2240,3290),(240,220,240,3290),(2240,220,2240,3290),(490,220,490,3290),(1990,220,1990,3290),(490,1010,1990,1010),(490,2500,1990,2500),(1240,1010,1240,1090),(1240,2340,1240,2500),(1240,220,1240,260),(1240,3250,1240,3290)]
    p.lines(L,W,16)
    p.text(1240,490,'MEMBERS','AlfaSlabOne',280,W,'ms',1400);p.text(1240,780,'ONLY','AlfaSlabOne',320,W,'ms',1400)
    p.hand(1240,920,'and anyone with a good story','PermanentMarker',104,p.on(BALL),-2,4,1380,'m')
    p.photo(S('pair'),(.385,0,1,1),1480,1120,1240,1750,1.2,1.06,border=28,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.text(1240,2660,'Sign in under any name','AlfaSlabOne',116,W,'ms',1400);p.text(1240,2800,'CHARGE IT TO THE UNDERHILLS','AlfaSlabOne',80,p.on(BALL),'ms',1400);p.text(1240,2960,'TENNIS WHITES. MOUSTACHE OPTIONAL','Oswald',80,W,'ms',1400,wt=600)
    p.text(1240,3170,'FLETCH TONIGHT, WITH DINNER','AlfaSlabOne',90,W,'ms',1400)
    ball(p,2110,2800,92);ball(p,366,640,70);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else LEGAL,6203,low,tex='Paper001',amt=.6);p.CREDIT=CREDIT;BL=(150,186,206)
    p.block(0,0,2480,190,(150,40,36),0,1.,0);
    if not low:
        p.draw(lambda d:d.rectangle((0,186,2480,206),fill=255),(120,100,40),.5,7);p.lines([(x,70,x+46,70) for x in range(120,2400,400)],(210,210,214),12)
    else:p.lines([(0,190,2480,190)],TONER,6)
    p.lines([(0,y,2480,y) for y in range(440,3508,124)],BL,4);p.lines([(330,190,330,3508),(350,190,350,3508)],(214,96,90),4)
    H=lambda x,y,t,z,s,w=None,a='l',c=BIRO:p.hand(x,y,t,'covered-by-your-grace',z,c,0,s,w,a,bold=3)
    H(400,420,'Who I have been this week',210,1,1700,c=FELT)
    E=(('Harry S Truman','insurance man','The S is just an S'),('Arnold Babar','bad kidneys','one B, then another B'),('Dr Rosenrosen','surgeon','could not find the records room'),('Ted Nugent','passing by','nobody even blinked'),('Gordon Liddy','plane mechanic','pointed at a wing. nodded'),('Mr Poon','watches the money','needs better glasses'),('a friend of the Underhills','very hungry','steak sandwich, and a steak sandwich'),('Jane Doe','my own column','my editor knows. I think'))
    for i,(a,b,c) in enumerate(E):
        y=672+i*248;H(290,y,str(i+1)+'.',120,20+i,None,'r',RED);H(400,y,a,122,30+i,860,c=FELT);H(400,y+122,b,90,40+i,520);H(980,y+122,c,90,50+i,760 if i<3 else 1280 if i>4 else 740)
        if i in(0,1,4,7):H(1290 if i!=7 else 960,y,('worked','worked','worked','works')[(0,1,4,7).index(i)],92,60+i,300,c=(30,110,60))
        if i==2:p.strike([(396,y-50),(760,y-40),(1180,y-56)],RED,10)
    p.photo(S('patient'),(.22,0,1,.98),640,520,2070,830,3,1.06,border=26,tapes=((-.88,-.97,-34),))
    p.photo(S('scrubs'),(.08,0,1,1),640,480,2070,1480,-3,1.05,border=26,tapes=((.88,-.97,34),))
    def sticky(q):
        q.hand(40,120,'FRANK RANG','covered-by-your-grace',90,FELT,0,3,q.W-80,bold=3);q.hand(40,235,'where is the','covered-by-your-grace',96,BIRO,0,4,q.W-80);q.hand(40,345,'beach story?','covered-by-your-grace',96,BIRO,0,5,q.W-80)
    p.slip(2110,1970,480,420,4,(255,176,196),sticky,8)
    p.lines([(396,2730,2300,2722)],FELT,7);H(400,2900,'Real name: Irwin. Tell nobody.',150,70,1880,c=FELT);H(400,3030,'Expenses: one moustache, one tooth, roller skates, lunch',110,71,1880)
    H(400,3152,'(lunch was on the Underhills)',104,72,1300);H(400,3276,'TO DO: find a clean shirt. find out why a rich man wants to hire me',104,73,1900,c=RED);H(400,3400,'ask Gail to dinner. use own name',120,74,1900,c=RED)
    coffee(p,2160,2560,140,seed=5);return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F)
    if not p.low:
        for i in range(0,F,16):p.draw(lambda d:d.line([(x,i+7*np.sin(x/46+i/30)) for x in range(0,CW+10,10)],fill=255,width=2),tuple(int(v*.86) for v in stock(k)),.5)
    p.block(0,0,CW,104,NAVY,0,1.,5);p.text(40,78,'CALIFORNIA. MORE OR LESS','BarlowCondensed-Bold',66,p.on(CREAM),'ls',700);p.text(CW-40,78,"DRIVER'S LICENCE",'BarlowCondensed-Bold',58,p.on(SUN),'rs',390)
    p.cut(S(c['st']),face(c['f'],400/390),400,390,246,318,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c.get('g',1.06));p.box(46,123,446,513,p.on(NAVY),5)
    p.text(500,160,'LN','BarlowCondensed-Bold',38,p.on(RED),'ls');p.block(545,168,1120,324,WHITE,6,1.);p.box(545,168,1120,324,p.on(NAVY),4,6)
    p.text(500,382,'AKA','BarlowCondensed-Bold',38,p.on(RED),'ls');p.text(580,384,c['n'],'CourierPrime-Bold',56,INK,'ls',540)
    p.text(500,438,'HAIR  '+('OWN','OWN','OWN','UNDER A HAT','UNDER A HAT','COMBED')[k]+'     EYES  SHIFTY','CourierPrime-Bold',36,INK,'ls',620);p.text(500,486,'EXPIRES  WHEN SOMEBODY CHECKS','CourierPrime-Bold',36,INK,'ls',620);p.text(CW-40,F-24,SHORT,'CourierPrime-Regular',14,INK,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,LEGAL,0,1.,0);p.low or p.lines([(0,y,CW,y) for y in range(200,F,71)],(150,186,206),3);p.block(0,0,CW,118,(150,40,36),0,1.,5);p.text(60,88,'Your cover story','AlfaSlabOne',66,p.on(CREAM),'ls',640);p.text(CW-60,84,c['n'],'BarlowCondensed-Bold',46,p.on(CREAM),'rs',420);job(p,c,60,146,1060,57,'BarlowCondensed-Medium',lead=1.246);p.text(60,500,'Off the record. Tell nobody.','BarlowCondensed-Bold',48,p.on(RED),'ls',1060)
def invite(k):
    p=Page(IW,IH,(250,246,236),6240+k,tex='Paper001',amt=.5);p.CREDIT=SHORT;c=CAST[k]
    p.block(0,0,IW,250,GREEN,0,1.);p.text(540,130,'Charge slip','AlfaSlabOne',130,CREAM,'ms',940);p.text(540,214,'THE RACQUET CLUB. MEMBERS SIGN, OTHERS PAY','Oswald',46,BALL,'ms',940,wt=600)
    p.photo(S(c['st']),face(c.get('fi',c['f']),860/640),860,640,540,630,0,c.get('g',1.06),border=18)
    p.text(70,1040,'ACCOUNT OF:','CourierPrime-Bold',46,INK,'ls');p.text(400,1040,'THE UNDERHILLS','CourierPrime-Bold',56,RED,'ls',600)
    p.text(70,1110,'SIGNED FOR BY','CourierPrime-Bold',40,INK,'ls');p.lines([(70,1270,1010,1270)],INK,4)
    for y,s in((1396,'WAITER'),(1516,'TABLE FOR')):p.text(70,y,s,'CourierPrime-Bold',46,INK,'ls',300);p.lines([(390,y+24,1010,y+24)],INK,3)
    for i,(a,b) in enumerate((('1 dinner','not yours to worry about'),('1 film: Fletch','on the house'))):p.text(70,1630+i*64,a,'CourierPrime-Bold',46,INK,'ls',440);p.text(1010,1630+i*64,b,'CourierPrime-Regular',42,INK,'rs',520)
    p.block(0,1750,IW,IH,GREEN,0,1.);p.text(540,1832,'FLETCH, WITH DINNER','AlfaSlabOne',70,CREAM,'ms',940);p.text(540,1890,'Come as anyone you like','BarlowCondensed-Bold',46,BALL,'ms',940);return p
TABLE=(24,40,32);ORDER="shrimp cocktail|fish bites|steak sandwiches|cobb salad|sundaes|bloody marys"
META={'host':'the head waiter at a very fancy country club','door':('Door sign: members only','The tennis court at the club seen from above, with Gail and Fletch from the film at the net. Charge it to the Underhills'),'show':("Fletch's legal pad",'A yellow legal pad listing everyone he has been this week, what it was for and whether anyone fell for it'),'place':("Driver's licence place cards",'Six licences that will not fool anybody, with the photo and a name that may not be yours, and a cover story on the back'),'game':('Alias','Pick a secret cover story and a fake name, and the table gets five questions to catch you, then notepads for the food'),'whole':"The Fletch kit laid out flat: a tennis court door sign, his yellow legal pad, driver's licence place cards, an alias game card and a charge slip invite",'inside':['A tennis court sign for the door',"Fletch's legal pad",'A licence and a cover story for each guest','An alias card for the table',"A charge slip for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
