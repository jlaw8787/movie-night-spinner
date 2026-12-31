"""Night at the Museum (2006). A new night guard at a natural history museum finds that every exhibit, from a dinosaur skeleton to a tiny cowboy, comes alive after closing.
Showpiece: the after hours cafe menu. Door: the staff entrance sign. Place: exhibit labels with a job on the back. Game: freeze, statues by torchlight. Invite: an after hours tour ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Night at the Museum (2006)";KEY='night-at-the-museum-2006';PRE='nm'
STILLS={
 'guards':(1,),
 'minis':(13,),
 'rex':(12,),
 'hall':(15,),
 'corridor':(4,),
 'bones':(16,)
}
CREDIT="Night at the Museum (2006), 20th Century Fox. Still via TMDB.";SHORT='Night at the Museum (2006). Still via TMDB.'
INK=(34,26,18);GOLD=(214,160,60);NAVY=(46,74,130);BROWN=(110,70,36);CREAM=(248,240,224);DARK=(30,22,16)
S=lambda i:f'nm-{i}'
CAST=[dict(n='Larry',st='guards',crop=(0.14,0.0,0.48,0.65),g=1.05,job='You are the new night guard and nothing makes sense. Act shocked every time a new dish arrives.'),
 dict(n='Teddy',st='guards',crop=(0.58,0.0,0.92,0.62),g=1.05,job='You are bold and full of speeches. Give a short rousing speech before dessert.'),
 dict(n='Jedediah',st='minis',crop=(0.0,0.0,0.5,1.0),g=1.05,job='You are tiny but loud. Complain that your plate is far too big.'),
 dict(n='Octavius',st='minis',crop=(0.5,0.0,1.0,1.0),g=1.05,job='You lead a tiny army. Organise everyone to pass the dishes in a neat line.'),
 dict(n='Rexy',st='rex',crop=(0.1,0.0,0.75,1.0),g=1.05,job='You are a giant skeleton who just wants to play. Ask someone to throw you a bread roll.'),
 dict(n='The Exhibits',st='hall',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You all come alive at night. Freeze whenever someone looks at you.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(242,232,212)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[34,26,18]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def bone(p,x,y,s=1.):
    """a little dinosaur bone, for scores"""
    p.lines([(x-14*s,y+14*s,x+14*s,y-14*s)],INK,5)
    for a,b in((-18,18),(-12,22),(18,-18),(12,-22)):
        p.draw(lambda d,a=a,b=b:d.ellipse((x+a*s-6*s,y+b*s-6*s,x+a*s+6*s,y+b*s+6*s),outline=255,width=3),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (236,222,196),7301,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(GOLD,TONER),10,10)
    p.text(1240,440,'STAFF ENTRANCE','Oswald',220,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.text(1240,680,'THE MUSEUM IS CLOSED. DINNER IS NOT','Oswald',92,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,880,'PLEASE DO NOT FEED THE EXHIBITS','Oswald',80,p.on((140,170,230),TONER),'ms',2000,wt=600)
    p.photo(S('corridor'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(NAVY,TONER),6,6)
    p.text(1240,2600,'AFTER HOURS DINNER','Oswald',120,p.on(NAVY,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('The exhibits wake up hungry after dark.','Bring a torch.','Night at the Museum tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (248,240,224),7303,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE MUSEUM CAFE','Oswald',210,p.on(GOLD,TONER),'ms',2200,wt=600)
    p.text(1240,560,'OPEN FROM SUNSET TO SUNRISE ONLY','Oswald',80,p.on(NAVY,TONER),'ms',2200,wt=600)
    p.photo(S('bones'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('ANCIENT ROME','Warm olives and focaccia'),('THE FOSSILS','Bone breadsticks'),('THE ISLANDS','Watermelon and feta skewers'),('THE CITY','Hot dog cart'),('THE WILD WEST','Barbecue sliders'),('THE MONKEYS','Banana bread'),('NIGHT SHIFT','Hot chocolate')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(BROWN,TONER),'ls',460);p.text(780,y,b,'BarlowCondensed-Medium',84,INK,'ls',1420)
        p.lines([(260,y+30,2220,y+30)],(228,214,190),2)
    p.text(1240,2560,'ALL FOOD MUST BE EATEN BEFORE SUNRISE','Oswald',76,p.on(NAVY,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Keys go back on the hook. Monkeys love keys.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):bone(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(238,222,192),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'EXHIBIT LABEL','Oswald',34,p.on(BROWN,TONER),'ls',700,wt=600);p.text(CW-70,110,'HALL '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'ON DISPLAY: DAYTIME ONLY','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your night shift job','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'After hours only. Tell nobody.','BarlowCondensed-Medium',34,p.on(NAVY,TONER),'ls',1060)
def card(p,n):
    c1=(NAVY,BROWN)[n];c2=(BROWN,NAVY)[n]
    p.text(90,240,'Freeze!','Oswald',150,c1,'ls',1480,wt=600)
    p.text(90,360,'STATUES BY TORCHLIGHT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the night guard. Dim the lights. Everyone else wiggles, dances or pulls a pose while the guard looks away. When the guard turns round with a phone torch, everyone freezes like an exhibit. Anyone the guard catches moving is out. Last exhibit standing scores a point and becomes the next guard.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'ROUNDS SURVIVED','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Exhibit '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,148,126),2)
    p.text(90,1450,'BEST FROZEN POSE','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BONES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,148,126),2)
        for q in range(5):bone(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points mops the museum floor. And the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['guards','guards','minis','minis','rex','hall'];ICR=[(.08,0,.56,.45),(.5,0,.98,.43),(0,0,.5,1),(.5,0,1,1),(.1,0,.85,1),(.05,0,.95,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(248,240,224),7340+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'AFTER HOURS TOUR','Oswald',82,GOLD,'ms',960,wt=600)
    p.text(80,320,'TOUR '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'SUNSET START','CourierPrime-Bold',40,NAVY,'rs',500)
    p.text(80,450,'VISITOR','CourierPrime-Bold',38,INK,'ls',340);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PLAN','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the tour: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BROWN,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Night at the Museum, with dinner. Bring a torch.','BarlowCondensed-Medium',40,NAVY,'ms',940)
    return p
TABLE=(36,26,18);ORDER="olives and focaccia|breadsticks|watermelon skewers|hot dogs|sliders|banana bread|hot chocolate"
META={'host':'the cook in a museum cafe that only opens at night','door':('Door sign: staff entrance','A museum staff entrance sign with a still of the guard walking the golden corridor from the film. Please do not feed the exhibits.'),'show':('The museum cafe menu','A night only museum cafe menu with a dish from every hall'),'place':('Exhibit label place cards','Six exhibit labels with a photo, and a night shift job on the back'),'game':('Freeze!','Statues by torchlight, where anyone caught moving is out, then bones for the food'),'whole':'The Night at the Museum kit laid out flat: a staff entrance door sign, the museum cafe menu, exhibit label place cards, a freeze game card and an after hours tour invite','inside':['A staff entrance sign for the door','The museum cafe menu','An exhibit label and a night shift job for each guest','A freeze card for the table',"An after hours tour ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
