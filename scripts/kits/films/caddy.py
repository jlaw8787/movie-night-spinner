"""Caddyshack (1980). Summer at Bushwood Country Club: caddies, a judge, a rich loudmouth, a zen golfer and a groundskeeper at war with one gopher.
Showpiece: Carl's battle plan against the gopher, on a shed clipboard. Door: the club's members and guests sign. Place: a golf ball on a tee with the photo as the ball. Game: gopher holes, find the other player's three gophers. Invite: a scorecard."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Caddyshack (1980)";KEY='caddyshack-1980';PRE='cs'
STILLS={
 'ty':(11,),
 'carl':(8,),
 'gopher':(2,),
 'green':(4,),
 'spray':(10,),
 'card':(7,),
 'hunt':(12,)
}
CREDIT="Caddyshack (1980), Orion Pictures and Warner Bros. Still via TMDB.";SHORT='Caddyshack (1980). Still via TMDB.'
INK=(26,34,28);GRN=(30,96,56);DGRN=(18,60,34);FAIR=(150,196,110);SAND=(232,214,170);CREAM=(248,244,230);RED=(196,40,40);BROWN=(120,80,46);NAVY=(28,40,82)
S=lambda i:f'cs-{i}'
CAST=[dict(n='Ty Webb',st='ty',crop=(0.0,0.12,0.32,1.0),g=1.05,job='You never keep score and you always win. Give one person a calm piece of advice that makes no sense, then refuse to explain it.'),
 dict(n='Judge Smails',st='ty',crop=(0.32,0.08,0.62,0.82),g=1.05,job='You are a terrible loser. If anyone beats you at anything tonight, demand a rematch, then lose that too.'),
 dict(n='Carl Spackler',st='carl',crop=(0.29,0,0.57,0.5),g=1.15,job='You are the groundskeeper and the garden is yours. Keep an eye on the floor all night and report any movement under the table.'),
 dict(n='The Gopher',st='gopher',crop=(0.3,0.2,0.74,0.96),g=1.1,job='Nobody can catch you. Every time someone looks away, move one small thing on the table. Never get caught doing it.'),
 dict(n='The Sprinkler',st='spray',crop=(0.3,0.0,0.82,1.0),g=1.1,job='You come on at the worst moment. Top up every water glass at the table, whether they want it or not.'),
 dict(n='The Caddy',st='green',crop=(0.3,0.05,0.72,0.9),g=1.05,job='You carry everything and say nothing. Pass every dish that needs passing, and hold the flag for anyone telling a long story.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,246,236)]
DISH=dict(x=110,y=(1830,1920),w=600,s=40)
FIELDS=dict(guest=dict(x=600,y=520,w=420,s=96,f='felt',rot=-1,col=[26,34,28],a='m'),host=dict(x=600,y=640,w=420,s=70),day=dict(x=600,y=760,w=420,s=70),time=dict(x=600,y=880,w=420,s=70))
def flag(p,x,y,s=1.,col=RED):
    """a pin flag in a hole, for scores"""
    p.lines([(x,y-60*s,x,y+40*s)],INK,max(3,int(5*s)))
    p.draw(lambda d:d.polygon([(x,y-60*s),(x+44*s,y-46*s),(x,y-32*s)],fill=255),p.on(col,TONER),1.)
    p.draw(lambda d:d.ellipse((x-22*s,y+32*s,x+22*s,y+46*s),outline=255,width=3),INK)
def ballr(p,cx,cy,r):
    """a white golf ball ring with dimples around a round photo"""
    p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=int(r*.12)),(236,236,232) if not p.low else TONER,1.)
    for a in range(0,360,24):x=cx+r*.94*np.cos(np.radians(a));y=cy+r*.94*np.sin(np.radians(a));p.draw(lambda d,x=x,y=y:d.ellipse((x-5,y-5,x+5,y+5),fill=255),(190,190,186))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else DGRN,801,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(170,170,2310,3338,CREAM,26);p.box(210,210,2270,3298,p.on(GRN,TONER),10,20);p.box(250,250,2230,3258,p.on((180,150,60),TONER),3,16)
    p.text(1240,520,'Bushwood','PinyonScript',300,p.on(GRN,TONER),'ms',1800)
    p.text(1240,700,'COUNTRY CLUB','PlayfairSC-Black',110,p.on(DGRN,TONER),'ms',1800)
    p.photo(S('green'),(.0,.0,1,1),1700,956,1240,1400,-1.2,1.05,border=26,tapes=((-.9,-1,-26),(.9,-1,26)))
    p.text(1240,2120,'MEMBERS AND GUESTS ONLY','PlayfairSC-Black',90,p.on(RED,TONER),'ms',1800)
    for i,t in enumerate(('Collared shirts at the table.','Caddies eat after the members. Not tonight.','No gophers in the dining room.','Shoes off on the carpet. Spikes too.')):p.text(1240,2360+i*130,t,'BarlowCondensed-Medium',88,INK,'ms',1800)
    p.text(1240,3060,'Dinner, a film and eighteen holes','PinyonScript',120,p.on(GRN,TONER),'ms',1800)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (176,132,82),803,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    p.block(820,40,1660,200,(150,150,154),20);p.box(820,40,1660,200,p.on(INK,TONER),6,20)
    p.slip(1240,1830,2140,3300,-.6,(246,240,222),lambda q:sheet(q),seed=805)
    return p.out('show-black' if low else 'show')
def sheet(q):
    P=(40,40,40);R=(170,30,30)
    q.hand(110,280,'OPERATION GOPHER',font='PermanentMarker',size=170,col=P,seed=1,w=1900)
    q.hand(120,400,'Carl. Head of grounds. Bushwood. Do not touch this clipboard.',font='GochiHand',size=70,col=BIRO,seed=2,w=1900)
    q.photo(S('carl'),(.1,.0,.95,1),900,620,620,860,-3,1.12,border=22,tapes=((0,-1,6),))
    q.photo(S('gopher'),(.2,.1,.85,1),620,440,1600,780,4,1.08,border=18,tapes=((0,-1,-6),))
    q.hand(1300,1110,'THE ENEMY',font='PermanentMarker',size=90,col=R,seed=3,rot=3)
    L=[('PLAN A','A hose down every hole.',1),('PLAN B','Plastic gophers, lots of them. Make it think it has friends.',1),('PLAN C','Lie very still by the hole. Wait. Talk to it.',1),('PLAN D','Feed the guests first. Then think of a plan D.',0)]
    for i,(a,b,x) in enumerate(L):
        y=1430+i*330;q.hand(140,y,a,font='PermanentMarker',size=110,col=R,seed=10+i);q.hand(660,y,b,font='GochiHand',size=82,col=P,seed=20+i,w=1500)
        if x:q.strike([(640,y-24),(1150,y-34),(1700,y-20),(2050,y-30)],BIRO,8)
    q.hand(140,2860,'NOTE: it is a gopher. It is not going anywhere.',font='GochiHand',size=80,col=BIRO,seed=40,w=1900)
    q.hand(1980,3120,'C.S.',font='PermanentMarker',size=120,col=P,seed=41,a='r')
def front(p,k,c):
    if not p.low:p.block(0,F-150,CW,F,(FAIR,GRN,FAIR,GRN,FAIR,GRN)[k],0)
    p.lines([(250,F-150,250,F-20),(300,F-150,300,F-20)][:0],INK,3)
    p.draw(lambda d:d.polygon([(250,F-170),(300,F-170),(286,F-40),(264,F-40)],fill=255),p.on((220,190,120),TONER),1.)
    p.cut(S(c['st']),c['crop'],290,290,275,F//2-90+24,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    ballr(p,275,F//2-66,150)
    p.text(520,330,c['n'].upper(),'PlayfairSC-Black',40,p.on(DGRN,TONER),'ls',600)
    p.text(520,375,'Bushwood Country Club','BarlowCondensed-Medium',32,INK,'ls',600)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DGRN,0)
    p.text(60,88,'From the pro shop, for your eyes only','BarlowCondensed-Bold',46,p.on(CREAM,TONER),'ls',800);p.text(CW-60,88,c['n'],'BarlowCondensed-Bold',38,p.on(SAND,TONER),'rs',360)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Be the guest. Do not tell anyone what you are up to.','BarlowCondensed-Medium',34,p.on(GRN,TONER),'ls',1060)
def card(p,n):
    c1=(GRN,RED)[n];c2=(RED,GRN)[n]
    p.text(90,250,'Gopher holes','PinyonScript',210,c1,'ls',1300)
    p.text(90,380,'FOR TWO. A PENCIL EACH. NO PEEKING AT THE OTHER CARD','BarlowCondensed-Bold',42,INK,'ls',1480)
    p.para(90,450,'Before you start, shade three holes in YOUR LAWN where your gophers live. Keep your card hidden. Take turns calling a hole, like B3. The other player says dirt or gopher. Mark it on YOUR HUNT. First to find all three of the other gophers picks the film. The loser rakes the bunker, which means clears the plates.','BarlowCondensed-Medium',44,1480,INK,1.26)
    for gx,t in((110,'YOUR LAWN'),(870,'YOUR HUNT')):
        p.text(gx+300,960,t,'BarlowCondensed-Bold',44,c1,'ms',600)
        if not p.low:p.block(gx+60,1000,gx+620,1560,FAIR,10,.6)
        for i in range(5):
            p.text(gx+30,1060+i*110,'ABCDE'[i],'BarlowCondensed-Bold',40,INK,'ms')
            p.text(gx+115+i*110,1640,str(i+1),'BarlowCondensed-Bold',40,INK,'ms')
            for j in range(5):x=gx+115+j*110;y=1055+i*110;p.draw(lambda d,x=x,y=y:d.ellipse((x-36,y-30,x+36,y+30),outline=255,width=4),BROWN)
    p.text(90,1750,'LITTLE FLAGS FOR THE FOOD, OUT OF FIVE','BarlowCondensed-Bold',40,c2,'ls',1480)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):flag(p,960+q*130,DISH['y'][i]-10,.8,c2)
    p.text(90,2060,'Hit nothing three turns running? Say a kind word to the gopher.','BarlowCondensed-Medium',40,INK,'ls',1480)
    p.text(90,2140,'Shade lightly. You may want to play again.','BarlowCondensed-Medium',40,INK,'ls',1480)
IST=['ty','ty','carl','gopher','spray','green'];ICR=[(0,0.3,0.55,0.85),(0.2,0,0.75,0.55),(0.2,0,0.9,0.7),(0.2,0.15,0.9,0.85),(0.1,0.1,1,1),(0.05,0,0.85,0.8)];IG=[1.05,1.05,1.15,1.1,1.1,1.0]
def invite(k):
    p=Page(IW,IH,DGRN,840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(50,50,1030,1870,CREAM,14);p.box(80,80,1000,1840,p.on(GRN,TONER),4,8)
    p.text(540,220,'Bushwood','PinyonScript',150,GRN,'ms',880);p.text(540,300,'GUEST SCORECARD. DINNER AND A FILM','BarlowCondensed-Bold',40,INK,'ms',860)
    for i,(t,y) in enumerate((('PLAYER',520),('HOST',640),('DATE',760),('TEE OFF',880))):
        p.text(120,y,t,'BarlowCondensed-Bold',40,RED,'ls',220);p.lines([(330,y+14,960,y+14)],INK,3)
    p.photo(S(IST[k]),ICR[k],720,420,540,1220,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    y=1520;p.text(120,y,'HOLE','BarlowCondensed-Bold',34,INK,'ls')
    for j in range(9):x=330+j*70;p.box(x,y-40,x+62,y+60,INK,2,2);p.text(x+31,y+40,str(j+1),'BarlowCondensed-Bold',34,INK,'ms')
    p.text(540,1700,'PLAYING AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',38,GRN,'ms',860)
    p.text(540,1780,'Collared shirts. No gophers. Be the guest.','BarlowCondensed-Medium',34,INK,'ms',860)
    return p
TABLE=(40,86,52);ORDER="prime rib|surf|club|gopher|dogs|sundae|lemonade"
META={'host':'the club captain','door':('Door sign: members and guests only','A club sign for Bushwood Country Club, members and guests only, with the ninth green and the house rules: no gophers in the dining room. Caddyshack tonight.'),'show':("Carl's plan against the gopher","Carl the groundskeeper's battle plan against the gopher on a shed clipboard: plans A to C crossed out, plan D is feed the guests first."),'place':('Golf ball place cards with a secret job','Six golf balls on tees with the photo as the ball and a secret job from the pro shop on the back'),'game':('Gopher holes','A two player hunt: hide three gophers in your lawn, find the other three first, then little flags for the food'),'whole':'The Caddyshack kit laid out flat: a members and guests door sign, Carl\'s plan against the gopher, golf ball place cards, a gopher holes game card and a scorecard invite','inside':['A members and guests sign for the door',"Carl's battle plan against the gopher",'A golf ball and a secret job for each guest','A gopher holes card for every two guests','A scorecard invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
