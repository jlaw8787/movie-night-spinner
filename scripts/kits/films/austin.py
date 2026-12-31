"""Austin Powers: International Man of Mystery (1997). A swinging London spy, frozen in 1967 and thawed in 1997, chases Dr. Evil and his cat with help from Vanessa Kensington.
Showpiece: Dr. Evil's plan for dinner, with a ransom far too small. Door: a cryogenic unit notice, thaw in progress. Place: a sixties daisy with the photo in the middle. Game: freeze, musical statues. Invite: a London club gig poster."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Austin Powers: International Man of Mystery (1997)";KEY='austin-powers-international-man-of-mystery-1997';PRE='ap'
STILLS={
 'austin':(26,),
 'vanessa':(25,),
 'evil':(22,),
 'two':(13,),
 'cat':(43,),
 'dance':(6,),
 'lair':(14,),
 'cart':(18,)
}
CREDIT="Austin Powers: International Man of Mystery (1997), New Line Cinema. Still via TMDB.";SHORT='Austin Powers (1997). Still via TMDB.'
INK=(28,24,40);PINK=(236,60,150);ORNG=(246,130,30);YEL=(250,214,40);BLUE=(30,70,170);RED=(206,34,48);PURP=(120,50,160);CREAM=(250,244,230);STEEL=(196,204,210);DSTEEL=(120,128,140)
S=lambda i:f'ap-{i}'
CAST=[dict(n='Austin Powers',st='austin',crop=(0.24,0.0,0.84,1.0),g=1.05,job='You have been frozen since 1967. Be amazed by one ordinary thing at the table tonight, a phone, a fork, the salad, and say so loudly.'),
 dict(n='Vanessa Kensington',st='vanessa',crop=(0.5,0.0,0.98,1.0),g=1.05,job='You are the professional in the room. Every time someone gets silly, sigh fondly and check your watch.'),
 dict(n='Dr. Evil',st='evil',crop=(0.15,0.0,0.82,1.0),g=1.05,job='You have a plan for everything. Before dessert, announce your demands to the table. Ask for something very small, like one more spoon.'),
 dict(n='Number Two',st='two',crop=(0.29,0,0.515,0.4),g=1.15,job='You run the business side. Quietly suggest a sensible way to share dessert, and be ignored.'),
 dict(n='Mr. Bigglesworth',st='cat',crop=(0.25,0.15,0.85,1.0),g=1.05,job='You are the boss\'s cat and you know it. Sit in the best chair if it is free, and look unimpressed by everything.'),
 dict(n='The Street Dance',st='dance',crop=(0.3,0.05,0.9,1.0),g=1.05,job='You start the party. At some point tonight, get at least two people to do a little dance with you. Ten seconds is enough.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,240,250)]
DISH=dict(x=110,y=(1900,1990),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1290,w=760,s=110,f='felt',rot=-2,col=[28,24,40],a='m'),host=dict(x=330,y=1530,w=560,s=70),day=dict(x=330,y=1640,w=320,s=70),time=dict(x=790,y=1640,w=200,s=70))
def daisy(p,x,y,r=30,col=PINK,mid=YEL):
    """a sixties flower, for scores and corners"""
    for a in range(0,360,60):
        e=np.radians(a);q=(x+r*.62*np.cos(e),y+r*.62*np.sin(e));p.draw(lambda d,q=q:d.ellipse((q[0]-r*.42,q[1]-r*.42,q[0]+r*.42,q[1]+r*.42),fill=255),p.on(col,TONER) if not p.low else TONER,1. if not p.low else .3)
    p.draw(lambda d:d.ellipse((x-r*.36,y-r*.36,x+r*.36,y+r*.36),fill=255),p.on(mid,TONER),1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else STEEL,1401,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    for y in(150,3358):
        for x in(150,2330):p.draw(lambda d,x=x,y=y:d.ellipse((x-28,y-28,x+28,y+28),fill=255),p.on(DSTEEL,TONER),1.)
    p.block(240,240,2240,900,(240,244,248),8);p.box(240,240,2240,900,p.on(INK,TONER),6,8)
    p.text(1240,460,'CRYOGENIC UNIT 1967','Michroma',120,p.on(BLUE,TONER),'ms',1900)
    p.text(1240,640,'THAW IN PROGRESS','Michroma',110,p.on(RED,TONER),'ms',1900)
    p.text(1240,800,'Subject will be ready for dinner shortly.','BarlowCondensed-Medium',80,INK,'ms',1900)
    p.photo(S('austin'),(.1,.0,.95,1),1500,1000,1240,1640,1.,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2340,2240,3240,(240,244,248),8);p.box(240,2340,2240,3240,p.on(INK,TONER),5,8)
    p.text(1240,2500,'ON THAWING, PLEASE','Michroma',80,p.on(BLUE,TONER),'ms',1900)
    for i,t in enumerate(('Give the subject a cup of tea.','Explain that a lot has changed since 1967.','Do not let the subject near the dance floor yet.','Serve dinner. Then Austin Powers.')):p.text(1240,2680+i*130,t,'BarlowCondensed-Medium',90,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (210,214,220),1403,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.slip(1240,1760,2120,3240,.6,(246,246,240),lambda q:plan(q),seed=1405)
    return p.out('show-black' if low else 'show')
def plan(q):
    q.text(1060,230,'THE EVIL PLAN','Michroma',150,INK,'ms',1900);q.text(1060,340,'FOR DINNER. EYES ONLY. EXCEPT THE CAT','Oswald',60,RED,'ms',1900,wt=600)
    q.photo(S('evil'),(.1,.0,.9,1),700,560,560,820,-3,1.05,border=20,tapes=((0,-1,4),))
    q.photo(S('cat'),(.15,.1,.95,1),620,430,1520,760,4,1.05,border=18,tapes=((0,-1,-5),))
    q.hand(1520,1080,'the cat approves',font='GochiHand',size=78,col=BIRO,seed=2,a='m')
    L=[('STEP ONE','Lure the guests to the lair with the promise of food.'),('STEP TWO','Serve the starters before anyone asks questions.'),('STEP THREE','Hold the dessert to ransom.'),('THE DEMAND','One extra spoon. And maybe a napkin.')]
    for i,(a,b) in enumerate(L):
        y=1350+i*310;q.text(110,y,a,'Oswald',72,RED,'ls',500,wt=600);q.para(560,y-58,b,'BarlowCondensed-Medium',70,1400,INK,1.2)
    q.hand(1060,2730,'Number Two says this is not enough. Overruled.',font='GochiHand',size=82,col=BIRO,seed=5,a='m',w=1900)
    q.stamp('CLASSIFIED',1060,3000,-4,120,RED)
def front(p,k,c):
    cols=[(PINK,YEL),(ORNG,PINK),(BLUE,YEL),(PURP,ORNG),(RED,YEL),(YEL,PINK)][k]
    if not p.low:
        for a in range(0,360,45):
            e=np.radians(a);x=270+120*np.cos(e);y=F//2+120*np.sin(e);p.draw(lambda d,x=x,y=y:d.ellipse((x-95,y-95,x+95,y+95),fill=255),cols[0],1.)
    p.cut(S(c['st']),c['crop'],260,260,270,F//2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((270-132,F//2-132,270+132,F//2+132),outline=255,width=10),p.on(cols[1],TONER))
    p.text(540,400,c['n'].upper(),'Michroma',36,p.on(PURP,TONER),'ls',600)
    p.text(540,450,'Thawed for dinner, 1997','BarlowCondensed-Medium',32,INK,'ls',600)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,PURP,0)
    p.text(60,86,'Top secret. Ministry orders','BarlowCondensed-Bold',50,p.on(YEL,TONER),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',380)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Tell nobody. Smile like a spy.','BarlowCondensed-Medium',34,p.on(PINK,TONER),'ls',1060)
POSE=['A spy with a pistol hand','A cat in a lap','Pinky to your lip','Frozen in a block of ice','A sixties dancer mid twist','Number Two adjusting an eye patch','A model on a runway','Someone asleep for thirty years','A golf cart driver','A secret agent behind a newspaper']
def card(p,n):
    c1=(PINK,BLUE)[n];c2=(BLUE,PINK)[n]
    p.text(90,250,'Freeze!','Michroma',170,c1,'ls',1300)
    for x in(1300,1420,1540):daisy(p,x,190,44,(PINK,ORNG,YEL)[(x//120)%3],YEL if x!=1540 else PINK)
    p.text(90,370,'MUSICAL STATUES, SPY STYLE. FOR THE WHOLE TABLE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person runs the music and calls a pose from the list. Everyone else dances, then strikes the pose the moment the music stops. Whoever moves after that is out, and frozen until the next round. Last one dancing wins the round. Most rounds won picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(POSE):
        x=90+(i%2)*740;y=830+(i//2)*120;daisy(p,x+30,y-14,26,(PINK,ORNG,BLUE,PURP)[i%4]);p.text(x+80,y,t,'BarlowCondensed-Medium',46,INK,'ls',640)
    p.text(90,1500,'ROUNDS WON','Oswald',40,c1,'ls',600,wt=600)
    for j in range(6):x=90+j*245;p.lines([(x,1640,x+210,1640)],INK,3);p.box(x,1560,x+210,1620,(170,170,170),2,6)
    p.text(90,1820,'DAISIES FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):daisy(p,960+q*130,DISH['y'][i]-12,30,(PINK,ORNG)[n])
    p.text(90,2160,'Names over the lines. Moving while frozen is very bad form.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['austin','vanessa','evil','two','cat','dance'];ICR=[(0.05,0,1,0.95),(0.35,0.1,1,0.75),(0.02,0,1,0.98),(0.1,0,0.65,0.55),(0.2,0.2,1,1),(0.1,0,1,0.9)];IG=[1.05,1.05,1.05,1.05,1.05,1.05]
def invite(k):
    p=Page(IW,IH,(250,180,40),1440+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    for i,c in enumerate((PINK,ORNG,PURP,PINK,ORNG)):p.draw(lambda d,i=i:d.ellipse((-400+i*120,-300+i*90,1480-i*120,2220-i*90),outline=255,width=50),c,.55)
    p.block(70,80,1010,1840,CREAM,40);p.box(70,80,1010,1840,PURP,6,40)
    p.text(540,250,'LIVE TONIGHT','Michroma',70,PINK,'ms',880);p.text(540,370,'Austin Powers','Pacifico',120,PURP,'ms',880)
    p.text(540,450,'A SWINGING DINNER AND A FILM','Oswald',40,INK,'ms',880,wt=600)
    p.photo(S(IST[k]),ICR[k],700,400,540,780,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1110,'GUEST LIST','Oswald',40,ORNG,'ms',880,wt=600)
    p.text(540,1390,'appearing as '+CAST[k]['n'],'BarlowCondensed-Medium',42,INK,'ms',880)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(110,y,s,'Oswald',38,PURP,'ls',200,wt=600);p.lines([(330,y+14,980,y+14)],INK,3)
    for x in(160,920):daisy(p,x,1770,40,(PINK,ORNG)[x>500])
    return p
TABLE=(110,50,150);ORDER="steak|eggs|hedgehog|trifle|martini"
META={'host':'the one with the evil plan for dessert','door':('Door sign: thaw in progress','A cryogenic unit notice from 1967: thaw in progress, give the subject a cup of tea and explain that a lot has changed. Austin Powers tonight.'),'show':("Dr. Evil's plan for dinner","Dr. Evil's evil plan for dinner, with the cat's approval: lure the guests, serve the starters, hold dessert to ransom for one extra spoon"),'place':('Sixties daisy place cards with ministry orders','Six big sixties daisies with the photo in the middle and top secret orders on the back'),'game':('Freeze!','Musical statues, spy style: dance, then strike the called pose when the music stops, then daisies for the food'),'whole':'The Austin Powers kit laid out flat: a thaw in progress door sign, Dr. Evil\'s plan for dinner, daisy place cards, a freeze game card and a sixties gig poster invite','inside':['A thaw in progress sign for the door',"Dr. Evil's plan for dinner",'A daisy and secret orders for each guest','A freeze card for the table','A sixties gig poster for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
