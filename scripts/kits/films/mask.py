"""The Mask (1994). A shy bank clerk puts on an old wooden mask and turns into a wild, green faced trickster who loves a big entrance.
Showpiece: the police property sheet for what was in his pockets, which will not fit on one sheet. Door: a hole burst through a yellow door with polka dots behind. Place: the top pocket of the suit. Game: big face. Invite: a prescription from the man who wrote the book on masks."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Mask (1994)";KEY='the-mask-1994';PRE='mk'
STILLS={'mask':(6,),'stanley':(24,),'tina':(14,),'charlie':(24,),'doctor':(33,),'dance':(31,),'hat':(4,),'money':(12,)
}
CREDIT="The Mask (1994), New Line Cinema. Still via TMDB.";SHORT='The Mask (1994). Still via TMDB.'
INK=(24,20,20);GREEN=(90,170,40);YELLOW=(244,186,30);PINK=(214,50,120);CREAM=(246,240,226);DARK=(28,18,40)
S=lambda i:f'mk-{i}'
GSTOCK=[CREAM,(236,240,222)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def hat(p,x,y,s=1.):
    """a little brimmed hat, for scores"""
    p.draw(lambda d:d.ellipse((x-28*s,y+4*s,x+28*s,y+16*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.rounded_rectangle((x-15*s,y-20*s,x+15*s,y+10*s),6*s,outline=255,width=3),INK,1.)
    p.lines([(x-15*s,y+2*s,x+15*s,y+2*s)],INK,4)
FEELINGS=['Shocked','In love','Furious','Smug','Terrified','Disgusted','Very sleepy','Over the moon','Confused','Starving']
def card(p,n):
    c1=(GREEN,PINK)[n];c2=(PINK,GREEN)[n]
    p.text(90,240,'Big face','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'THE BIGGER THE FACE, THE BETTER','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a feeling below in secret. Show it with the biggest, wildest face you can pull, plus your arms if you like, but no words or sounds. The first person to guess the feeling scores a point, and so do you. Nobody gets it in thirty seconds, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'FEELINGS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(FEELINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'HATS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(156,150,150),2)
        for q in range(5):hat(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes, with a straight face.','BarlowCondensed-Medium',42,INK,'ls',1480)
SUIT=(250,204,20);SHADE=(206,150,10);ACID=(104,196,34);BLK=(20,18,22);MANI=(226,208,160);SLATE=(70,76,92)
stock=lambda k:SUIT
NAME=dict(x=624,y=402,w=420,s=112)
FIELDS=dict(guest=dict(x=560,y=1118,w=720,s=116,f='felt',rot=-1,col=[24,20,20],a='m'),host=dict(x=440,y=1590,w=480,s=92,col=[26,48,142]),day=dict(x=440,y=1694,w=300,s=92,col=[26,48,142]),time=dict(x=770,y=1694,w=150,s=92,col=[26,48,142]))
CAST=[dict(n='The Mask',st='mask',f=(.53,.37,.74),g=1.15,job='You are loud, fast and full of tricks. Do a big entrance every time you come back to the table.'),
 dict(n='Stanley',st='stanley',f=(.72,.4,.74),g=1.15,job='You are kind but a bit shy. Say yes to everything tonight, then look worried about it.'),
 dict(n='Tina',st='tina',f=(.44,.33,.66),job='You are the star of the show. Sing one line of any song when dessert arrives.'),
 dict(n='Charlie',st='charlie',f=(.22,.44,.7),g=1.15,job='You are the best mate who always has a plan for the weekend. Talk someone into a night out.'),
 dict(n='Dr Neuman',st='doctor',f=(.75,.34,.62),job='You are sure that everybody wears a mask. Ask one person who they really are, then nod for far too long.'),
 dict(n='The Big Number',st='dance',f=(.36,.44,.86),job='You love a show. Get the whole table clapping along to something.')]
def dots(p,x0,y0,x1,y1,r,g,col=(250,248,240),mask=None):
    def fn(d):
        for j,y in enumerate(np.arange(y0,y1+g,g*.5)):
            for x in np.arange(x0+(j%2)*g*.5,x1+g,g):
                if mask is None or mask(x,y):d.ellipse((x-r,y-r,x+r,y+r),fill=255)
    p.draw(fn,col,1.)
def burst(x,y,rx,ry,n,seed,k=.74):
    r=np.random.default_rng(seed);P=[]
    for i in range(2*n):a=np.pi*i/n+r.normal(0,.035);q=(1+r.uniform(-.05,.09)) if i%2==0 else k+r.uniform(-.05,.05);P.append((x+rx*q*np.cos(a),y+ry*q*np.sin(a)))
    return P
def door(low):
    p=Page(2480,3508,(250,250,250) if low else SUIT,4301,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    B=burst(1240,1790,1230,1000,19,3);M=Image.new('L',(2480,3508),0);ImageDraw.Draw(M).polygon(B,fill=255);M=np.asarray(M)
    for k,(a,b) in enumerate(((0,1),)):
        if not low:p.draw(lambda d:d.polygon([(x+22,y+30) for x,y in B],fill=255),(120,80,0),.55,14)
    poly(p,B,BLK,1.,10)
    if not low:dots(p,0,400,2480,3000,34,190,mask=lambda x,y:0<=x<2480 and 0<=y<3508 and all(0<=x+u<2480 and M[int(min(max(y+v,0),3507)),int(x+u)] for u,v in((-62,0),(62,0),(0,-62),(0,62),(44,44),(-44,44),(44,-44),(-44,-44))));path(p,B+B[:1],(255,238,150),16)
    p.photo(S('hat'),(0,0,1,1),1560,980,1240,1790,-3,1.25,border=30)
    r=np.random.default_rng(6)
    for i in range(16):
        a=r.uniform(0,6.28);d=r.uniform(1.03,1.14);x,y=1240+1230*d*np.cos(a),1790+1000*d*np.sin(a);z=r.uniform(24,60)
        if 760<y<2780:poly(p,[(x+z*np.cos(a+q),y+z*np.sin(a+q)*r.uniform(.5,1)) for q in(0,1.9,3.9)],SHADE,1.,4)
    p.text(1240,330,'"SOMEBODY','Bangers',330,p.on(BLK),'ms',2050,rot=2);p.text(1240,620,'STOP ME!"','Bangers',330,p.on((40,120,10)),'ms',1700,rot=2)
    p.text(1240,3050,'USE THE DOOR. HE DID NOT','Bangers',190,p.on(BLK),'ms',2100);p.text(1240,3205,'Loud suits only. Leave the shy one at home.','Oswald',104,BLK,'ms',2000,wt=500);p.text(1240,3375,'THE MASK TONIGHT, WITH DINNER','Bangers',150,p.on((40,120,10)),'ms',2000)
    return p.out('door-black' if low else 'door')
ITEMS=('Sunglasses, one pair','Bike horn, one','Bass, small mouth','Bowling pin','Mouse trap, loaded','Rubber chicken','Joke glasses, eyes on springs','Bazooka. Says he has a permit','Photo of the lieutenant\'s wife')
SAYS=('fine','loud','still wet','just the one?','OW','why','ha ha','ask to see it','DO NOT SHOW HIM')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else SLATE,4303,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    def sheet(q):
        q.text(90,150,'EDGE CITY POLICE. PROPERTY FORM','Oswald',96,INK,'ls',1060,wt=600);q.lines([(90,190,q.W-90,190)],INK,7)
        q.text(90,290,'CONTENTS OF ONE PAIR OF TROUSERS','Oswald',76,(200,40,40) if not low else TONER,'ls',1060,wt=600)
        for i,(a,b) in enumerate((('FOUND ON','a man in a yellow suit'),('FACE','green'),('ATTITUDE','see photo'))):q.text(90,410+i*96,a,'CourierPrime-Bold',50,INK,'ls');q.hand(480,410+i*96,b,'ReenieBeanie',106,BIRO,0,i+2,760)
        q.lines([(90,690,q.W-90,690)],INK,5);q.text(90,750,'ITEM','CourierPrime-Bold',42,INK,'ls');q.text(1230,750,'REMARKS','CourierPrime-Bold',42,INK,'ls')
        for i,(a,b) in enumerate(zip(ITEMS[:6],SAYS)):
            y=880+i*128;q.text(90,y,f'{i+1}','CourierPrime-Bold',60,INK,'ls');q.text(190,y,a,'SpecialElite',66,INK,'ls',980);q.hand(1230,y+4,b,'ReenieBeanie',116,BIRO,-1,i+12,520);q.lines([(90,y+36,q.W-90,y+36)],(150,146,140),3)
        q.text(q.W//2,1650,'IF MORE THAN SIX ITEMS, USE ANOTHER FORM','CourierPrime-Bold',46,INK,'ms')
    def more(q):
        q.text(80,120,'SHEET 2. HE HAD MORE','SpecialElite',66,(200,40,40) if not low else TONER,'ls',1400)
        for i in(6,7,8):y=250+(i-6)*128;q.text(80,y,f'{i+1}','CourierPrime-Bold',58,INK,'ls');q.text(180,y,ITEMS[i],'SpecialElite',62,INK,'ls',960);q.hand(1180,y+4,SAYS[i],'ReenieBeanie',108,BIRO if i<8 else ((200,30,34)),-1,i+22,480);q.lines([(80,y+34,q.W-80,y+34)],(150,146,140),3)
    def last(q):q.hand(70,140,'sheet 3: we stopped counting.','ReenieBeanie',118,BIRO,-1,40,1300);q.hand(70,270,'He did the whole street dance. I joined in. Do not tell the boss.','ReenieBeanie',100,BIRO,-1,41,1480)
    p.slip(1260,2960,1620,380,1.6,(250,240,170),last,24);p.slip(1200,2390,1720,660,-1.4,(244,246,238),more,23);p.slip(1230,1120,1880,1760,.7,(248,243,226),sheet,22)
    p.photo(S('mask'),face((.55,.4,.84),560/520),560,520,1830,560,5,1.2,border=24,tapes=((-.88,-.95,34),(.88,-.95,-34)))
    p.text(1240,3360,'THE MASK, WITH DINNER. PLEASE EMPTY YOUR POCKETS','Oswald',70,p.on((250,214,60)),'ms',2200,wt=600)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F)
    if not p.low:
        yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);tone(p,(1+.035*np.sin((xx+yy)*.9)*np.sin((xx-yy)*.9)+.03*noise(F,CW,160,k+2)).astype(np.float32))
    # the pocket square
    Q=[(604,196),(640,92),(728,34),(806,116),(912,14),(986,106),(1056,78),(1076,196)];poly(p,Q,(250,248,240),1.,6)
    G=Image.new('L',(CW,F),0);ImageDraw.Draw(G).polygon(Q,fill=255);G=np.asarray(G)
    dots(p,600,20,1080,190,11,50,BLK if not p.low else TONER,lambda x,y:0<y<186 and all(G[int(min(max(y+b,0),F-1)),int(x+a)] for a,b in((-15,0),(15,0),(0,-15),(0,15))))
    wipe(p,566,186,1110,F);p.block(566,186,1110,F+30,SUIT,0,1.,8);p.block(566,186,1110,258,(244,190,10),0,1.,6)
    if not p.low:p.draw(lambda d:d.line((566,262,1110,262),fill=255,width=8),SHADE,.8,3);p.draw(lambda d:d.line([(566,190),(566,F)],fill=255,width=8),SHADE,.8,3);p.draw(lambda d:d.line([(1110,190),(1110,F)],fill=255,width=8),SHADE,.8,3)
    p.lines([(x,248,x+14,248) for x in range(578,1096,26)],p.on((150,100,0)),4);p.text(838,238,c['n'],'Bangers',54,p.on(BLK),'ms',500,sp=2)
    p.block(600,286,1076,424,(252,250,242),6,1.,5);p.text(838,484,'SMOOTH. SMART. SLIGHTLY GREEN','Oswald',33,p.on(BLK),'ms',480,wt=600)
    p.cut(S(c['st']),crop(c,1),420,420,292,278,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06));p.draw(lambda d:d.ellipse((72,58,512,498),outline=255,width=12),p.on(BLK),1.)
    p.text(540,F-12,SHORT,'CourierPrime-Regular',12,p.on(BLK),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(252,250,242),0,1.,0);p.block(0,0,CW,118,BLK,0,1.,5)
    p.text(60,86,'Your wild side','Bangers',76,p.on(ACID),'ls',680,sp=2);p.text(CW-60,84,c['n'],'Bangers',54,p.on(SUIT),'rs',380);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,504,'Behind the mask. Tell nobody.','Bangers',52,p.on((40,120,10)),'ls',1060)
def invite(k):
    p=Page(IW,IH,(36,96,48),4340+k,tex='Paper006',amt=.9);p.CREDIT=SHORT;c=CAST[k]
    def pad(q):
        q.text(q.W//2,112,'Dr Neuman','DMSerifDisplay',96,(30,90,40),'ms');q.text(q.W//2,172,'WROTE THE BOOK ON MASKS. CALL ABOUT YOURS','Oswald',38,INK,'ms',800,wt=500);q.lines([(60,204,q.W-60,204)],(30,90,40),5)
        q.text(70,1000-70,'PATIENT','Oswald',36,(30,90,40),'ls',wt=600);q.lines([(70,1046,q.W-70,1046)],INK,3)
        q.text(64,1230,'Rx','DMSerifDisplay',170,(30,90,40),'ls')
        q.hand(290,1160,'one big night out','ReenieBeanie',116,BIRO,0,3,600);q.hand(290,1270,'take with dinner','ReenieBeanie',116,BIRO,0,4,600);q.hand(290,1380,'do not take with the dog','ReenieBeanie',100,BIRO,0,5,600)
        for y,s in((1490,'DOCTOR'),(1594,'TAKE AT')):q.text(70,y,s,'Oswald',42,(30,90,40),'ls',260,wt=600);q.lines([(350,y+18,q.W-70,y+18)],INK,3)
        q.text(q.W//2,1716,'The Mask, with dinner. Side effects: dancing','Oswald',46,INK,'ms',820,wt=500)
    p.slip(540,970,940,1770,0,(244,250,240),pad,k+5)
    p.photo(S(c['st']),crop(c,760/600,True),760,600,540,650,(1,-1,.8,-.8,1,-1)[k],c.get('g',1.06),border=18)
    return p
TABLE=(34,24,48);ORDER="coconut shrimp|cheese crackers|cheese puffs|cheeseburger|steak|bananas Foster|club cocktail"
META={'host':'the owner of the Coco Bongo club','door':('Door sign: somebody stop me','A bright yellow door with a hole burst through it, polka dots behind, and The Mask tipping his hat'),'show':("What was in his pockets",'The police property form for one pair of trousers, which runs to three sheets, with his photo'),'place':('Suit pocket place cards','Six yellow suit pockets with a polka dot pocket square and a photo, and a wild side on the back'),'game':('Big face','Show a secret feeling with the biggest face you can pull while the table guesses, then hats for the food'),'whole':'The Mask kit laid out flat: a burst open door sign, the police property form, yellow suit place cards, a big face game card and a prescription invite','inside':['A burst open door for the door','The police list of what was in his pockets','A yellow suit pocket and a wild side for each guest','A big face card for the table',"A doctor's prescription for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
