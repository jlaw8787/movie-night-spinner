"""Office Space (1999). A fed up software engineer stops caring about his job, and he and his mates plot against the company in their own very small way.
Showpiece: the office lunch menu on a memo. Door: the open plan office sign. Place: staff ID lanyards with a job on the back. Game: out of office, write the best excuse to skip work and guess whose is whose. Invite: a meeting request."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Office Space (1999)";KEY='office-space-1999';PRE='os'
STILLS={
 'peter':(8,),
 'joanna':(27,),
 'boss':(25,),
 'milton':(31,),
 'bobs':(30,),
 'mates':(3,),
 'floor':(1,),
 'diner':(5,)
}
CREDIT="Office Space (1999), 20th Century Fox. Still via TMDB.";SHORT='Office Space (1999). Still via TMDB.'
INK=(30,34,40);GREY=(92,110,130);RED=(196,40,40);MEMO=(246,214,72);CREAM=(246,244,238);DARK=(40,46,56)
S=lambda i:f'os-{i}'
CAST=[dict(n='Peter',st='peter',crop=(0.45,0.0,0.9,1.0),g=1.05,job='You have stopped caring about deadlines. Be the most relaxed person at the table all night.'),
 dict(n='Joanna',st='joanna',crop=(0.25,0.0,0.8,1.0),g=1.05,job='You work in a restaurant and you have seen it all. Rate everyone\'s table manners out of ten.'),
 dict(n='The Boss',st='boss',crop=(0.3,0.0,0.75,1.0),g=1.05,job='You love a quick chat that lasts forever. Ask someone to stay back after dessert to help with the dishes.'),
 dict(n='Milton',st='milton',crop=(0.2,0.0,0.7,1.0),g=1.05,job='You are very attached to your things. Guard your plate, cutlery and glass all night.'),
 dict(n='The Bobs',st='bobs',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You review everyone. Ask each person to explain their job in one sentence.'),
 dict(n='Michael and Samir',st='mates',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You are always together. Back up whatever your neighbour says, loudly.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,238,240)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[30,34,40]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def note(p,x,y,s=1.):
    """a little sticky note, for scores"""
    p.draw(lambda d:d.polygon([(x-20*s,y-20*s),(x+20*s,y-20*s),(x+20*s,y+8*s),(x+8*s,y+20*s),(x-20*s,y+20*s)],outline=255,width=3),INK,1.)
    p.lines([(x+20*s,y+8*s,x+8*s,y+8*s),(x+8*s,y+8*s,x+8*s,y+20*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,230,234),6601,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(250,250,248),10);p.box(120,160,2360,1040,p.on(GREY,TONER),10,10)
    p.text(1240,440,'OPEN PLAN DINNER','Oswald',210,p.on(INK,TONER),'ms',2000,wt=600)
    p.text(1240,680,'PLEASE LEAVE YOUR CUBICLE AT THE DOOR','Oswald',90,p.on(RED,TONER),'ms',2000,wt=600)
    p.text(1240,880,'NO MEETINGS AFTER FIVE','Oswald',80,p.on(GREY,TONER),'ms',2000,wt=600)
    p.photo(S('floor'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'CLOCKED OFF','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Another long week. Have a snack.','Phones on silent, feet up.','Office Space tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (250,240,196),6603,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.text(260,260,'MEMO','Oswald',200,p.on(RED,TONER),'ls',1000,wt=600)
    for i,(a,b) in enumerate((('TO','Everyone'),('FROM','The cook'),('RE','Dinner, please read'))):p.text(260,400+i*80,a,'CourierPrime-Bold',50,INK,'ls',200);p.text(500,400+i*80,b,'CourierPrime-Bold',50,INK,'ls',1200)
    p.lines([(260,600,2220,600)],INK,4)
    p.photo(S('diner'),(.0,0,1,1),1060,600,1240,1080,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('ITEM 1','Loaded potato skins'),('ITEM 2','Cheese and crackers'),('ITEM 3','Roast pepper bruschetta'),('ITEM 4','Fish of the day'),('ITEM 5','Sticky barbecue ribs'),('ITEM 6','Office birthday cake'),('ITEM 7','Vanilla iced coffee')]
    for i,(a,b) in enumerate(L):
        y=1520+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(GREY,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(220,206,150),2)
    p.text(1240,2580,'CAKE WILL BE SHARED EQUALLY. IN THEORY','Oswald',74,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2820,'Please do not take more than one slice. Thanks.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):note(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(224,228,234),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'STAFF ID','Oswald',34,p.on(RED,TONER),'ls',700,wt=600);p.text(CW-70,110,'DESK '+str(10+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'DEPARTMENT: SNACKS','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your job tonight','BarlowCondensed-Bold',50,p.on(MEMO,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Confidential. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,GREY)[n];c2=(GREY,RED)[n]
    p.text(90,240,'Out of office','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'THE BEST EXCUSE TO SKIP WORK','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone writes the most ridiculous excuse they can think of for not coming in to work tomorrow, on a scrap of paper. Fold them into a bowl. Read them out one by one. Everyone guesses who wrote each one, then the table votes for the best. A point for each right guess, two for the best excuse.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'TIMESHEET','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Employee '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(150,156,166),2)
    p.text(90,1450,'EMPLOYEE OF THE MONTH','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'STICKY NOTES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,166),2)
        for q in range(5):note(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points works the weekend. On the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['peter','joanna','boss','milton','bobs','mates'];ICR=[(.4,0,.95,1),(.2,0,.85,1),(.25,0,.8,1),(.15,0,.75,1),(0,0,1,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(246,244,238),6640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'MEETING REQUEST','Oswald',80,MEMO,'ms',960,wt=600)
    p.text(80,320,'ROOM '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'REQUIRED','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'ATTENDEE','CourierPrime-Bold',38,INK,'ls',340);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'AGENDA','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also attending: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GREY,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Office Space, with dinner. Casual dress.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(40,46,56);ORDER="potato skins|crackers|bruschetta|fish|ribs|birthday cake|iced coffee"
META={'host':'the person who always organises the office lunch','door':('Door sign: open plan dinner','An open plan office sign with a still of the staff crowding the cubicles from the film. Please leave your cubicle at the door.'),'show':('The office lunch memo','A typed office memo with the night\'s dishes as items to read'),'place':('Staff ID place cards','Six staff ID cards with a photo, and a job for the night on the back'),'game':('Out of office','Write the most ridiculous excuse to skip work, guess whose is whose and vote for the best, then sticky notes for the food'),'whole':'The Office Space kit laid out flat: an open plan door sign, the office lunch memo, staff ID place cards, an out of office game card and a meeting request invite','inside':['An open plan office sign for the door','The office lunch memo','A staff ID and a job for each guest','An out of office card for the table',"A meeting request for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
