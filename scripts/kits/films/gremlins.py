"""Gremlins (1984). Three rules, one very cute pet, and a town that did not read the rules.
Showpiece: Gizmo's pet care sheet. Door: the three rules. Place: pet carrier boxes. Game: multiply, dots and boxes. Invite: a Christmas card from Kingston Falls."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Gremlins (1984)';KEY='gremlins-1984';PRE='gremlins'
STILLS={
 'billy':(54,),
 'gizmo':(66,),
 'kitchen':(73,),
 'shop':(20,),
 'gang':(61,),
 'cap':(62,),
 'house':(7,),
 'box':(14,),
 'bed':(63,),
 'keys':(57,),
 'fridge':(25,),
 'bar':(4,),
 'ears':(21,)
}
CREDIT='Gremlins (1984), Warner Bros. Still via TMDB.';SHORT='Gremlins (1984). Still via TMDB.'
INK=(30,28,26);RD=(196,36,36);GRN=(40,110,60);KR=(214,190,150);CREAM=(248,244,234);SNOW=(236,242,248)
S=lambda i:f'gremlins-{i}'
CAST=[dict(n='Billy Peltzer',st='billy',crop=(0.15,0.0,0.75,1),g=1.1,job='You are in charge of the pet and you are trying your best. Read the rules out loud once. Break one by accident.'),
 dict(n='Gizmo',st='gizmo',crop=(0.2,0.0,0.85,1),g=1.0,job='You are small and very cute. Hum a little song when you are happy. Cover your eyes whenever someone turns on a light.'),
 dict(n='Lynn Peltzer',st='kitchen',crop=(0.5,0.0,0.95,1),g=1.05,job='You run this kitchen and you are not scared of anything in it. Defend the food from anyone who reaches across.'),
 dict(n='Rand Peltzer',st='shop',crop=(0.5,0.0,0.85,1),g=1.2,job='You are an inventor and none of your inventions work. Pitch one invention to the table. It should help with the dishes.'),
 dict(n='Mr Wing',st='shop',crop=(0.0,0.0,0.4,1),g=1.25,job='You did warn them. Say so, calmly, every time something goes wrong. Refuse to sell anyone anything.'),
 dict(n='A Gremlin',st='cap',crop=(0.18,0.0,0.82,1),g=1.15,job='You were cute before midnight. Now steal one thing off someone\'s plate and laugh about it.')]
stock=lambda k:KR
NAME=dict(x=70,y=430,w=560,s=118)
GSTOCK=[CREAM,(244,240,232)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1230,w=820,s=118,f='felt',rot=-1,col=[196,36,36],a='m'),host=dict(x=330,y=1590,w=670,s=92),day=dict(x=330,y=1710,w=400,s=92),time=dict(x=790,y=1710,w=220,s=92))
def door(low):
    p=Page(2480,3508,(20,22,30),231,low,tex='Paper006',amt=.25);W=p.on((240,236,226),TONER)
    if low:p=Page(2480,3508,(255,255,255),231,low)
    p.CREDIT=CREDIT
    p.bleed(S('house'),(.0,.0,1,1),0,0,2480,1450,1.25)
    p.text(1240,1700,'THREE RULES','BowlbyOne',200,p.on(RD,TONER),'ms',2300)
    for i,(a,b) in enumerate((('ONE','Keep away from bright light.'),('TWO','Do not get it wet.'),('THREE','Never feed it after midnight.'))):
        y=1940+i*260;p.text(300,y,a,'BowlbyOne',90,p.on((240,200,60),TONER),'ls');p.text(760,y,b,'CourierPrime-Bold',86,W,'ls',1600)
    p.lines([(300,2760,2180,2760)],W,4)
    p.text(1240,2920,'GREMLINS TONIGHT, WITH DINNER','BowlbyOne',104,W,'ms',2240)
    p.hand(1240,3220,'dinner is at seven. well before midnight.',size=130,col=p.on((240,200,60),BIRO),rot=-2,seed=4,a='m',w=2100,font='Schoolbell');return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,CREAM,233,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT;t=lambda x,y,s,z=56,c=INK,w=1900,f='CourierPrime-Regular':p.text(x,y,s,f,z,c,'ls',w)
    p.box(140,140,2340,3368,INK,5)
    p.text(1240,300,'PET CARE SHEET','BowlbyOne',150,RD,'ms',2000);p.text(1240,390,'CHINATOWN. ALL SALES FINAL. NO SALES AT ALL, REALLY.','CourierPrime-Bold',48,INK,'ms',2000)
    p.lines([(200,440,2280,440)],INK,4)
    F=[('NAME','Gizmo'),('KIND','Mogwai'),('SOLD BY','The grandson, out the back. Grandfather said no.'),('NEW OWNER','Billy Peltzer, Kingston Falls. A Christmas present.'),('TEMPERAMENT','Sweet. Sings. Likes the television.')]
    for i,(a,b) in enumerate(F):y=560+i*110;t(220,y,a+':',50,f='CourierPrime-Bold');t(820,y,b,52,w=1440)
    p.lines([(200,1120,2280,1120)],INK,4)
    p.text(220,1230,'THE THREE RULES. READ THEM. THEN READ THEM AGAIN.','CourierPrime-Bold',56,RD,'ls',2000)
    R=[('1','Keep him out of the light. Bright light hurts him. Sunlight will kill him.'),('2','Keep him away from water. Do not get him wet. Not even a little.'),('3','Never feed him after midnight. No matter how much he cries. No matter how much he begs.')]
    for i,(n,b) in enumerate(R):
        y=1340+i*250;p.text(220,y+60,n,'BowlbyOne',110,RD,'ls');p.para(400,y,b,'CourierPrime-Regular',52,1180,INK)
    p.photo(S('gizmo'),(.1,.0,.95,1),560,360,1960,1560,4,1.0,border=22,tapes=((0,-1,80),))
    p.lines([(200,2120,2280,2120)],INK,4)
    t(220,2230,'OWNER\'S NOTES:',54,f='CourierPrime-Bold')
    H=lambda y,s,sd,c=BIRO:p.hand(260,y,s,size=92,col=c,rot=-1,seed=sd,w=1300,font='Schoolbell')
    H(2370,'Water got spilled on him. Five more came out.',3);H(2500,'Fed the new ones chicken. The clock had stopped.',4);H(2630,'Mum is handling the kitchen.',5)
    p.photo(S('fridge'),(.0,.0,1,1),560,380,1960,2560,-3,1.05,border=22,tapes=((0,-1,80),))
    p.stamp('WITH A MOGWAI COMES RESPONSIBILITY',1240,3020,-3,76,RD)
    t(220,3240,'Questions? Do not come back to the shop. The shop will find you.',44,w=2000);return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,KR)
    p.box(30,30,CW-30,F-30,(120,90,60),5)
    p.cut(S(c['st']),c['crop'],300,300,960,272,lambda d,w,h:d.rectangle((0,0,w-1,h-1),fill=255),0,c['g'],credit=True)
    p.draw(lambda d:[d.line((810+i*50,122,810+i*50,422),fill=255,width=6) for i in range(7)],(70,60,50))
    for x in (90,150,210):p.draw(lambda d,x=x:d.ellipse((x-14,80-14,x+14,80+14),fill=255),(70,60,50))
    p.text(70,190,'LIVE PET. THIS SIDE UP.','BowlbyOne',48,INK,'ls',700);p.text(70,240,'KEEP DRY. KEEP DARK. NO SNACKS AFTER 12.','CourierPrime-Bold',28,RD,'ls',700)
    p.lines([(70,450,760,450)],INK,3);p.text(70,505,'CONTENTS: '+c['n'].upper(),'CourierPrime-Bold',30,INK,'ls',700)
def back(p,k,c):
    p.text(56,110,"Tonight you're",'CourierPrime-Bold',46,INK,'ls');p.text(CW-56,118,c['n'],'BowlbyOne',58,RD,'rs',660);p.lines([(56,150,CW-56,150)],INK,4)
    job(p,c,56,206,1070,50,'CourierPrime-Regular');p.text(56,505,'Do not get this card wet.','CourierPrime-Bold',34,RD,'ls')
def card(p,n):
    c1=(RD,GRN)[n]
    p.text(90,200,'Multiply','BowlbyOne',150,c1,'ls',1480);p.text(90,265,'FOR TWO. PLAY IT OVER DINNER, BEFORE THE FILM','CourierPrime-Bold',36,INK,'ls',1480)
    p.para(90,330,'Take turns drawing one line between two dots that sit side by side. Close a box and draw a gremlin face in it, then go again. When the grid is full, count your gremlins. Spill a drink on the card and you start again.','CourierPrime-Regular',38,1480,INK)
    x0,y0,g=190,700,170
    for r in range(8):
        for q in range(8):p.draw(lambda d,x=x0+q*g,y=y0+r*g:d.ellipse((x-13,y-13,x+13,y+13),fill=255),INK)
    p.text(90,1980,'Most gremlins picks the film. Fewest feeds them, before midnight.','CourierPrime-Bold',36,c1,'ls',1480)
    for i in(0,1):
        for q in range(5):
            x=830+q*120;y=DISH['y'][i]-14
            p.draw(lambda d,x=x,y=y:[d.polygon([(x-30,y-26),(x+30,y-26),(x+20,y+40),(x-20,y+40)],outline=255,width=5),d.line((x-10,y-26,x-10,y+40),fill=255,width=3),d.line((x+10,y-26,x+8,y+40),fill=255,width=3)],RD if not p.low else TONER)
            p.draw(lambda d,x=x,y=y:[d.ellipse((x-30+j*14,y-46,x-6+j*14,y-22),fill=255) for j in range(4)],(240,210,120) if not p.low else TONER)
    p.lines([(90,2020,1570,2020)],INK,5)
    p.text(90,2320,'HOW MANY BUCKETS OF POPCORN IS THE FOOD WORTH?','BowlbyOne',40,INK,'ls',1480)
IST=['house','gizmo','bed','keys','kitchen','ears'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.1,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.25,1.0,1.1,1.1,1.05,1.05]
INT=['wrap up, it is snowing','bring nothing wet','pyjamas are fine','bring a song to hum','eat before midnight','no flash photos, please']
def invite(k):
    p=Page(IW,IH,(190,30,36),290+k);p.CREDIT=SHORT
    p.block(60,60,IW-60,IH-60,SNOW,20)
    p.text(540,220,'Merry Christmas','Lobster',110,GRN,'ms',900);p.text(540,300,'FROM KINGSTON FALLS, WHERE IT IS QUIET. FOR NOW.','CourierPrime-Bold',30,INK,'ms',900)
    p.photo(S(IST[k]),ICR[k],800,470,540,620,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=20)
    p.text(540,990,'Dinner and a film. Everyone home by midnight.','CourierPrime-Regular',40,INK,'ms',880)
    p.text(540,1090,'TO','BowlbyOne',36,INK,'ms',860)
    p.lines([(150,1270,930,1270)],RD,4)
    p.text(540,1360,'COMING AS','BowlbyOne',34,INK,'ms',860);p.text(540,1460,CAST[k]['n'],'BowlbyOne',76,RD,'ms',860)
    for y,s in((1590,'FROM'),(1710,'WHEN')):p.text(150,y,s,'BowlbyOne',40,INK,'ls');p.lines([(320,y+20,930,y+20)],RD,4)
    p.hand(540,1830,INT[k],'Schoolbell',56,INK,.5,k,820,'m');return p
TABLE=(40,30,30);ORDER='chicken|popcorn|gingerbread|cookie|pie|fried'
META={'host':'the Peltzers','door':('Door sign: three rules','Three rules: keep away from bright light, do not get it wet, never feed it after midnight. Gremlins tonight.'),'show':("Gizmo's pet care sheet","Gizmo's pet care sheet with the three rules and the owner's notes on what went wrong"),'place':('Pet carrier box place cards with a secret job','Six pet carrier boxes, this side up, with a photo on the front and a secret job on the back'),'game':('Multiply','Dots and boxes where every box you close gets a gremlin, then popcorn buckets for the food'),'whole':'The Gremlins kit laid out flat: the three rules door sign, the pet care sheet, carrier box place cards, a dots and boxes game and a Christmas card invite','inside':['A three rules sign for the door',"Gizmo's pet care sheet",'A pet carrier box and a secret job for each guest','A Multiply card for every two guests','A Christmas card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
