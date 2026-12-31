"""Bad Boys (1995). Two Miami detectives, one careful family man and one smooth talker, have to swap lives to protect a witness.
Showpiece: the Cuban walk up window menu. Door: Miami narcotics, squad room. Place: swapped name tags. Game: the swap, impersonate another guest. Invite: a Miami case file tag."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Bad Boys (1995)";KEY='bad-boys-1995';PRE='bb'
STILLS={
 'pair':(2,),
 'street':(5,),
 'precinct':(3,),
 'badge':(20,),
 'squad':(10,)
}
CREDIT="Bad Boys (1995), Columbia Pictures. Still via TMDB.";SHORT='Bad Boys (1995). Still via TMDB.'
INK=(22,22,24);SUN=(246,170,40);ORANGE=(232,96,40);CREAM=(250,244,230);TEAL=(22,140,140);LIME=(140,190,60)
S=lambda i:f'bb-{i}'
CAST=[dict(n='Mike',st='pair',crop=(0.48,0.0,0.95,0.8),g=1.05,job='You are smooth. Compliment everyone\'s outfit tonight, and mean it every time.'),
 dict(n='Marcus',st='pair',crop=(0.05,0.15,0.48,0.95),g=1.05,job='You are a family man who worries. Check on everyone\'s plate tonight and make sure nobody goes hungry.'),
 dict(n='The Street',st='street',crop=(0.1,0.0,0.85,1.0),g=1.05,job='You are hot and busy. Keep the drinks cold and the chat moving all night.'),
 dict(n='The Precinct',st='precinct',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You keep the rules. Make one table rule tonight, and keep everyone to it.'),
 dict(n='The Badge',st='badge',crop=(0.35,0.1,0.85,0.9),g=1.15,job='You are proof of who you are. Ask everyone to tell one true fact about themselves nobody knows.'),
 dict(n='The Squad Room',st='squad',crop=(0.2,0.0,0.85,1.0),g=1.05,job='You are loud and busy. Start a debate at the table about the best dish tonight.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(246,240,222)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,22,24]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def lime(p,x,y,s=1.):
    """a lime slice, for scores"""
    import math
    p.draw(lambda d:d.ellipse((x-22*s,y-22*s,x+22*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-16*s,y-16*s,x+16*s,y+16*s),outline=255,width=2),INK,1.)
    p.lines([(x,y,x+16*s*math.cos(math.radians(a)),y+16*s*math.sin(math.radians(a))) for a in range(0,360,60)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (240,236,226),2601,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,TEAL,10);p.box(120,160,2360,1040,p.on(INK,TONER),8,10)
    p.text(1240,440,'MIAMI NARCOTICS','Oswald',190,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.text(1240,680,'SQUAD ROOM, THIRD FLOOR','Oswald',110,p.on(SUN,TONER),'ms',2100,wt=600)
    p.text(1240,890,'PARTNERS SIGN IN AT THE DESK','Oswald',80,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.photo(S('street'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(ORANGE,TONER),6,6)
    p.text(1240,2600,'DINNER DETAIL TONIGHT','Oswald',120,p.on(ORANGE,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Bring your partner and your sunglasses.','Cuban food, cold drinks, hot night.','Bad Boys tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (248,240,224),2603,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:
        for i in range(0,2480,160):p.block(i,0,i+80,300,SUN,0);p.block(i+80,0,i+160,300,CREAM,0)
    p.block(300,240,2180,560,TEAL,10);p.box(300,240,2180,560,p.on(INK,TONER),4,10)
    p.text(1240,460,'WALK UP WINDOW','Bevan',140,p.on(CREAM,TONER),'ms',1800)
    p.photo(S('pair'),(.0,0,1,1),1060,600,1240,1020,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Croquetas','1.25'),('Shrimp fritters, lime mayo','2.95'),('Fried sweet plantains','1.75'),('Cuban sandwich','4.50'),('Jerk chicken, rice and peas','5.95'),('Key lime pie','2.50'),('Mint crush','1.95')]
    for i,(a,b) in enumerate(L):
        y=1460+i*140;p.text(260,y,a,'BarlowCondensed-Medium',82,INK,'ls',1600);p.text(2220,y,b,'Oswald',80,p.on(ORANGE,TONER),'rs',300,wt=600)
        p.lines([(260,y+30,2220,y+30)],(220,210,196),2)
    p.text(1240,2540,'CAFECITO ON THE HOUSE FOR THE BOYS IN BLUE','Oswald',70,p.on(TEAL,TONER),'ms',2000,wt=600)
    p.hand(1240,2780,'Order at the window. Eat on the hood of the car.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):lime(p,520+i*290,3150,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(252,230,196),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    if not p.low:p.block(460,40,CW-60,124,ORANGE,6)
    p.text(CW//2+200,98,'HELLO, MY NAME IS','Oswald',40,p.on(CREAM,INK),'ms',CW-560,wt=600)
    p.text(470,410,'TONIGHT, SWAP SEATS WITH YOUR PARTNER','CourierPrime-Bold',24,INK,'ls',700)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,TEAL,0)
    p.text(60,86,'Your detail','BarlowCondensed-Bold',50,p.on(SUN,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Undercover tonight. Tell nobody.','BarlowCondensed-Medium',34,p.on(ORANGE,TONER),'ls',1060)
def card(p,n):
    c1=(TEAL,ORANGE)[n];c2=(ORANGE,TEAL)[n]
    p.text(90,240,'The swap','Bevan',140,c1,'ls',1480)
    p.text(90,360,'EVERYONE PLAYS SOMEONE ELSE AT THE TABLE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Write everyone\'s name on a scrap of paper, fold them and pull one each. If you pull your own, swap. That is who you are tonight. Take turns: do a short impression of your person, how they sit, talk or order food. Keep it kind. The table guesses who it is. You score a point if someone guesses right, and so does the first guesser.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,900,'IDEAS FOR YOUR IMPRESSION','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(('How they order a coffee','How they answer the phone','How they laugh at a joke','How they walk into a room','Their favourite thing to say','How they react to a surprise')):
        x=110+(i%2)*740;y=980+(i//2)*95;p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',650)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'LIME SLICES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):lime(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points takes the night shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['pair','pair','street','precinct','badge','squad'];ICR=[(.45,0,1,.9),(0,.1,.5,1),(0,0,.9,1),(.1,0,.9,1),(.2,0,.9,1),(.05,0,.95,1)];IG=[1.05,1.05,1.05,1.05,1.15,1.05]
def invite(k):
    p=Page(IW,IH,(248,242,228),2640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,TEAL,0)
    p.text(540,130,'CASE FILE','Bevan',80,CREAM,'ms',960)
    p.text(80,320,'CASE NO. '+str(1995+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'MIAMI PD','CourierPrime-Bold',40,ORANGE,'rs',400)
    p.text(80,450,'DETECTIVE','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'ASSIGNMENT','CourierPrime-Bold',36,INK,'ls',320);p.text(420,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',580)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the case: '+CAST[k]['n'],'BarlowCondensed-Medium',42,TEAL,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Bad Boys, with dinner. Bring your partner.','BarlowCondensed-Medium',40,ORANGE,'ms',940)
    return p
TABLE=(24,60,64);ORDER="croquetas|shrimp fritters|plantains|cuban sandwich|jerk chicken|key lime pie|mint crush"
META={'host':'the captain who runs the squad room','door':('Door sign: Miami narcotics squad room','A teal Miami narcotics squad room sign with Marcus and Mike on the street from the film. Bad Boys tonight.'),'show':('The walk up window menu','A Cuban walk up window menu with the night\'s dishes at 1990s prices and free cafecito'),'place':('Swapped name tag place cards','Six hello my name is tags with the photo, and a secret detail on the back'),'game':('The swap','Everyone secretly plays someone else at the table and the rest guess who, then lime slices for the food'),'whole':'The Bad Boys kit laid out flat: a squad room door sign, the walk up window menu, name tag place cards, a swap game card and a case file invite','inside':['A squad room sign for the door','The walk up window menu','A name tag and a secret job for each guest','A swap card for the table',"A case file for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
