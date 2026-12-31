"""Tommy Boy (1995). After his father dies, big hearted Tommy Callahan hits the road with Richard to sell enough brake pads to save the family auto parts plant in Sandusky, Ohio.
Showpiece: the sales sheet for the brake pads, with Tommy's own notes. Door: the Callahan Auto Parts shop sign. Place: a parts box label. Game: sell it, a thirty second pitch the table votes on. Invite: a sales order form."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Tommy Boy (1995)";KEY='tommy-boy-1995';PRE='tb'
STILLS={
 'tommy':(17,),
 'rich':(15,),
 'bigtom':(1,),
 'michelle':(20,),
 'deer':(18,),
 'roll':(11,),
 'car':(2,),
 'pump':(12,)
}
CREDIT="Tommy Boy (1995), Paramount Pictures. Still via TMDB.";SHORT='Tommy Boy (1995). Still via TMDB.'
INK=(26,28,34);YEL=(244,196,40);BLUE=(32,62,130);RED=(196,40,36);CREAM=(248,244,232);GREY=(200,200,196);KRAFT=(206,170,118);DKRAFT=(140,104,62)
S=lambda i:f'tb-{i}'
CAST=[dict(n='Tommy Callahan',st='tommy',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You have the biggest heart at the table. Hug the host when you arrive and again when you leave, whether they see it coming or not.'),
 dict(n='Richard Hayden',st='rich',crop=(0.52,0.1,0.76,0.52),g=1.05,job='You are dry and a little tired of everyone. Roll your eyes at one joke tonight, then laugh at it later when nobody is looking.'),
 dict(n='Big Tom Callahan',st='bigtom',crop=(0.5,0.0,0.92,1.0),g=1.05,job='You are the boss and you love a toast. Stand up before the main course and say something warm about the cook.'),
 dict(n='Michelle',st='michelle',crop=(0.12,0.05,0.62,1.0),g=1.1,job='You keep it real. If anyone tells a tall story tonight, ask one calm question that brings it back down to earth.'),
 dict(n='The Deer',st='deer',crop=(0.3,0.05,0.7,0.95),g=1.3,job='You are a surprise in the back seat. Sit very still all night, then wake up all at once when dessert arrives.'),
 dict(n='The Dinner Roll',st='roll',crop=(0.25,0.0,0.8,1.0),g=1.05,job='You are a sales tool. Pick up a bread roll at some point and use it to explain anything at all to the person next to you.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,240,226)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=420,y=560,w=560,s=96,f='felt',rot=-1,col=[26,28,34]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def plug(p,x,y,s=1.):
    """a spark plug, for scores"""
    p.draw(lambda d:d.rectangle((x-9*s,y-46*s,x+9*s,y-20*s),fill=255),INK,1.)
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-15*s,y-24*s,x+15*s,y+8*s),5,fill=255),CREAM,1.)
    p.draw(lambda d:d.rounded_rectangle((x-15*s,y-24*s,x+15*s,y+8*s),5,outline=255,width=3),INK)
    p.draw(lambda d:d.polygon([(x-17*s,y+8*s),(x+17*s,y+8*s),(x+14*s,y+24*s),(x-14*s,y+24*s)],fill=255),p.on((150,150,150),TONER),1.)
    p.lines([(x,y+24*s,x,y+40*s),(x,y+40*s,x+10*s,y+40*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (220,222,226),1201,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.block(120,160,2360,900,BLUE,14);p.box(120,160,2360,900,p.on(INK,TONER),8,14)
    p.text(1240,480,'CALLAHAN','Bevan',300,p.on(YEL,TONER),'ms',2100)
    p.text(1240,760,'AUTO PARTS. SANDUSKY, OHIO','Oswald',120,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.photo(S('car'),(.0,.0,1,1),1700,956,1240,1570,1.2,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2260,2240,3260,CREAM,6);p.box(240,2260,2240,3260,p.on(INK,TONER),5,6)
    p.text(1240,2430,'NOW OPEN FOR DINNER','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Every guest comes with a guarantee.','Doors close gently. Please.','No deer in the dining room.','Tommy Boy tonight, with dinner.')):p.text(1240,2640+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,244,236),1203,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,320,BLUE,0)
    p.text(140,220,'CALLAHAN BRAKE PADS','Bevan',150,p.on(YEL,TONER),'ls',2200)
    p.text(140,470,'SALES SHEET. HOW TO CLOSE A DEAL','Oswald',90,INK,'ls',2200,wt=600)
    p.photo(S('roll'),(.05,0,.95,1),1000,700,1780,1040,3,1.05,border=22,tapes=((0,-1,-4),))
    L=[('1','Shake hands. Firmly. Not too long.'),('2','Know your product. Then put the book away.'),('3','Tell them about the guarantee.'),('4','If it gets weird, make it a story.'),('5','Never break anything in the client\'s office.'),('6','Close the deal. Then say thank you twice.')]
    for i,(a,b) in enumerate(L):
        y=720+i*170;p.text(140,y,a,'Bevan',96,p.on(RED,TONER),'ls');p.text(260,y,b,'BarlowCondensed-Medium',70,INK,'ls',980)
    p.hand(1260,1700,'Use a bread roll if you have to.',font='GochiHand',size=90,col=BIRO,seed=3,rot=-2,w=1080)
    p.block(140,1900,2340,2900,(232,236,244),8);p.box(140,1900,2340,2900,p.on(BLUE,TONER),5,8)
    p.text(200,2020,'TONIGHT\'S TARGETS','Oswald',80,p.on(BLUE,TONER),'ls',1800,wt=600)
    for i,t in enumerate(('Sell the host on a second helping.','Sell the table on your film pick.','Sell the dishwasher job to somebody else.')):
        y=2180+i*200;p.box(200,y-70,270,y,INK,4,6);p.text(320,y,t,'BarlowCondensed-Medium',76,INK,'ls',1900)
    p.hand(1240,3200,'You can do this. Sandusky is counting on you.',font='GochiHand',size=96,col=RED,seed=5,a='m',w=2100)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,KRAFT,0)
    p.box(30,30,CW-30,F-30,p.on(DKRAFT,TONER),4,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.block(460,330,CW-60,440,CREAM,4);p.box(460,330,CW-60,440,INK,3,4)
    p.text(480,375,'PART NO. CA-'+str(100+k*17),'CourierPrime-Bold',28,INK,'ls',600);p.text(480,425,c['n'].upper(),'Oswald',38,INK,'ls',CW-560,wt=600)
    p.text(480,110,'FRAGILE. HANDLE WITH CARE','Oswald',30,p.on(RED,TONER),'ls',600,wt=600)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,BLUE,0)
    p.text(60,86,'A word from the plant','BarlowCondensed-Bold',50,p.on(YEL,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Guaranteed to stay a secret. Ask nobody.','BarlowCondensed-Medium',34,p.on(BLUE,TONER),'ls',1060)
SELL=['A single dinner roll','A brake pad, used','A deer, very still','A tiny jacket','The last chicken wing','A cassette with one song on it','A box of nothing','A car with no doors','The family dog','An umbrella that is inside out','A fridge magnet','The empty salt shaker']
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,250,'Sell it','Bevan',200,c1,'ls',1300)
    p.text(90,380,'FOR THE WHOLE TABLE. A TIMER AND A STRAIGHT FACE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,450,'Take turns. Pick a number you have not picked, or roll for it. You have thirty seconds to sell that thing to the table. When time is up, everyone votes thumbs up, they would buy it, or thumbs down. A point for each thumbs up. Most points picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(SELL):
        x=90+(i%2)*740;y=830+(i//2)*130
        p.draw(lambda d,x=x,y=y:d.ellipse((x,y-50,x+80,y+30),outline=255,width=4),c1);p.text(x+40,y+12,str(i+1),'Oswald',44,c1,'ms',wt=600)
        p.text(x+110,y+10,t,'BarlowCondensed-Medium',46,INK,'ls',600)
    p.text(90,1660,'SCORES:  _______________________________________','Oswald',46,INK,'ls',1480,wt=500)
    p.text(90,1800,'SPARK PLUGS FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):plug(p,960+q*130,DISH['y'][i]-4,1.)
    p.text(90,2130,'Lowest score pours the next round of lemonade.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['tommy','rich','bigtom','michelle','deer','roll'];ICR=[(0,0,1,1),(0.4,0.1,1,0.7),(0.3,0,1,0.7),(0,0,0.7,0.7),(0.15,0.1,0.9,0.85),(0.1,0,1,0.9)];IG=[1.05,1.05,1.05,1.1,1.3,1.05]
def invite(k):
    p=Page(IW,IH,(250,250,246),1240+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,180,BLUE,0)
    p.text(540,120,'CALLAHAN AUTO PARTS','Bevan',70,YEL,'ms',960)
    p.text(80,290,'SALES ORDER FORM','Oswald',60,INK,'ls',800,wt=600);p.text(1000,290,'NO. '+str(4471+k),'CourierPrime-Bold',40,RED,'rs',300)
    p.text(80,450,'SOLD TO','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,700,'ITEM','CourierPrime-Bold',38,INK,'ls',300);p.text(400,700,'One dinner and one film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.text(80,780,'QTY','CourierPrime-Bold',38,INK,'ls',300);p.text(400,780,'As much as you want','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Your sales rep tonight: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Every guest comes with a guarantee.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(40,64,120);ORDER="barbecue|chilli|wings|pigs|pie|buckeyes|lemonade"
META={'host':'the boss who loves a toast','door':('Door sign: Callahan Auto Parts','The Callahan Auto Parts shop sign from Sandusky, Ohio, now open for dinner, with the beaten up car. Tommy Boy tonight.'),'show':('The brake pad sales sheet','The sales sheet for Callahan brake pads: six steps to close a deal, tonight\'s targets, and Tommy\'s own notes in the margin'),'place':('Parts box label place cards','Six parts box labels with the photo, a part number and a word from the plant on the back'),'game':('Sell it','A thirty second sales pitch for twelve odd things, the table votes thumbs up or down, then spark plugs for the food'),'whole':'The Tommy Boy kit laid out flat: a Callahan Auto Parts door sign, the brake pad sales sheet, parts box place cards, a sell it game card and a sales order form invite','inside':['A Callahan Auto Parts sign for the door','The brake pad sales sheet','A parts label and a secret job for each guest','A sell it card for the table','A sales order form for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
