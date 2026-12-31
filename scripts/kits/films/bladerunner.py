"""Blade Runner (1982). A tired cop hunts escaped replicants through a rainy Los Angeles of the future.
Showpiece: the White Dragon noodle bar menu. Door: a rainy Los Angeles 2019 street sign. Place: empathy test subject files with a secret on the back. Game: spot the replicant, everyone shares a secret word except one. Invite: a rain soaked police call slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Blade Runner (1982)";KEY='blade-runner-1982';PRE='br'
STILLS={
 'deckard':(24,),
 'rachael':(39,),
 'roy':(41,),
 'bar':(45,),
 'street':(38,),
 'eye':(4,)
}
CREDIT="Blade Runner (1982), Warner Bros. Still via TMDB.";SHORT='Blade Runner (1982). Still via TMDB.'
INK=(14,18,24);NEON=(230,60,110);CYAN=(40,170,190);AMBER=(232,160,60);CREAM=(232,236,238);DARK=(10,16,26)
S=lambda i:f'br-{i}'
CAST=[dict(n='Deckard',st='deckard',crop=(0.45,0.0,0.95,1.0),g=1.05,job='You are tired but you notice everything. Quietly point out one thing that changed on the table since dinner started.'),
 dict(n='Rachael',st='rachael',crop=(0.1,0.0,0.6,1.0),g=1.05,job='You are calm and very elegant. Ask someone a hard question, then wait patiently for the answer.'),
 dict(n='Roy',st='roy',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You love a big speech. Give a short, very dramatic toast before dessert.'),
 dict(n='The Noodle Bar',st='bar',crop=(0.5,0.0,1.0,1.0),g=1.05,job='You run the counter. Decide how many of everything each person gets.'),
 dict(n='The Rainy Street',st='street',crop=(0.1,0.0,0.75,1.0),g=1.05,job='You are busy and crowded. Start two conversations at once and keep both going.'),
 dict(n='The Test',st='eye',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You are always testing. Watch people\'s eyes and guess who likes the food most.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(222,228,232)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[14,18,24]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def brolly(p,x,y,s=1.):
    """a little umbrella, for scores"""
    p.draw(lambda d:d.chord((x-26*s,y-22*s,x+26*s,y+20*s),180,360,outline=255,width=3),INK,1.)
    p.lines([(x,y-1*s,x,y+20*s)],INK,3)
    p.draw(lambda d:d.arc((x-8*s,y+14*s,x,y+26*s),0,180,fill=255,width=3),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (204,210,216),3601,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(NEON,TONER),10,10)
    p.text(1240,460,'LOS ANGELES','Oswald',230,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'NOVEMBER 2019. THE RAIN NEVER STOPS','Oswald',96,p.on(CYAN,TONER),'ms',2000,wt=600)
    p.text(1240,900,'NOODLE BAR OPEN TONIGHT','Oswald',80,p.on(NEON,TONER),'ms',2000,wt=600)
    p.photo(S('street'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(CYAN,TONER),6,6)
    p.text(1240,2600,'COME IN OUT OF THE RAIN','Oswald',120,p.on(CYAN,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Wet streets outside, hot noodles inside.','Humans and replicants both welcome.','Blade Runner tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (226,232,236),3603,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'WHITE DRAGON','Oswald',190,p.on(NEON,TONER),'ms',2200,wt=600)
    p.text(1240,560,'NOODLE BAR. COUNTER SEATS ONLY','Oswald',76,p.on(CYAN,TONER),'ms',2200,wt=600)
    p.photo(S('bar'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('ONE','Gyoza'),('TWO','Origami crackers'),('THREE','Salmon and avocado rolls'),('FOUR','Shrimp tempura udon'),('FIVE','Rain soaked ramen'),('SIX','Origami cookies'),('SEVEN','Whisky highball')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',58,p.on(CYAN,TONER),'ls',420);p.text(700,y,b,'BarlowCondensed-Medium',84,INK,'ls',1500)
        p.lines([(260,y+30,2220,y+30)],(200,206,212),2)
    p.text(1240,2560,'POINT AT THE MENU. THE COOK DECIDES','Oswald',74,p.on(NEON,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Shake off your umbrella before you sit down.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):brolly(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(206,214,222),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'EMPATHY TEST. SUBJECT FILE','Oswald',34,p.on(CYAN,TONER),'ls',700,wt=600);p.text(CW-70,110,'N'+str(6+k)+'-'+str(19+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'RESULT: STILL TESTING','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your secret','BarlowCondensed-Bold',50,p.on(NEON,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Restricted file. Tell nobody.','BarlowCondensed-Medium',34,p.on(NEON,TONER),'ls',1060)
WORDS=['Umbrella','Noodles','Owl','Chess','Neon','Rooftop','Snake','Photograph','Piano','Toy']
def card(p,n):
    c1=(NEON,CYAN)[n];c2=(CYAN,NEON)[n]
    p.text(90,240,'Spot the replicant','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'EVERYONE SHARES A WORD. ONE DOES NOT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person is the tester. They pick a word below in secret and write it on folded slips for everyone, except one slip that says replicant. Deal them out. Going round, each person says one word linked to the secret word. Then everyone points at who they think the replicant is. Catch them and everyone else scores. Miss, and the replicant scores two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SECRET WORDS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(WORDS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'UMBRELLAS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,162),2)
        for q in range(5):brolly(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the night shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['deckard','rachael','roy','bar','street','eye'];ICR=[(.4,0,.95,1),(.05,0,.65,1),(.2,0,.75,1),(.4,0,1,1),(0,0,.8,1),(.15,0,.9,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(224,230,234),3640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'CALL SLIP','Oswald',84,NEON,'ms',960,wt=600)
    p.text(80,320,'CASE '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'LOS ANGELES','CourierPrime-Bold',40,CYAN,'rs',400)
    p.text(80,450,'REPORT TO','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'ASSIGNMENT','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the case: '+CAST[k]['n'],'BarlowCondensed-Medium',42,CYAN,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Blade Runner, with dinner. Bring an umbrella.','BarlowCondensed-Medium',40,NEON,'ms',940)
    return p
TABLE=(16,22,32);ORDER="gyoza|origami crackers|salmon rolls|tempura udon|ramen|origami cookies|whisky highball"
META={'host':'the cook at the White Dragon noodle bar','door':('Door sign: Los Angeles 2019','A dark rainy Los Angeles street sign with a still of the crowded street from the film. Noodle bar open tonight.'),'show':('The White Dragon noodle bar menu','A neon noodle bar counter menu with the night\'s dishes numbered one to seven'),'place':('Subject file place cards','Six empathy test subject files with a photo, and a secret on the back'),'game':('Spot the replicant','Everyone shares a secret word except the replicant, give clues and vote, then umbrellas for the food'),'whole':'The Blade Runner kit laid out flat: a rainy Los Angeles door sign, the White Dragon noodle bar menu, subject file place cards, a spot the replicant game card and a call slip invite','inside':['A Los Angeles 2019 sign for the door','The White Dragon noodle bar menu','A subject file and a secret for each guest','A spot the replicant card for the table',"A call slip for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
