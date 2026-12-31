"""Braveheart (1995). A Scottish commoner leads his country in a rebellion against the English king.
Showpiece: the Highland village feast menu. Door: the Highlands, a gathering of the clans. Place: clan cards with a secret on the back. Game: Highland games at the table, a napkin toss, a coin slide and a long hum. Invite: a clan gathering call."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Braveheart (1995)";KEY='braveheart-1995';PRE='bh'
STILLS={
 'wallace':(44,),
 'murron':(41,),
 'isabelle':(12,),
 'king':(42,),
 'thistle':(20,),
 'village':(31,)
}
CREDIT="Braveheart (1995), Icon Productions and The Ladd Company. Still via TMDB.";SHORT='Braveheart (1995). Still via TMDB.'
INK=(22,26,24);BLUE=(40,80,150);HEATHER=(130,70,130);MOSS=(70,100,60);CREAM=(242,238,226);DARK=(20,28,30);LBLUE=(150,186,236);LHEATH=(214,170,220)
S=lambda i:f'bh-{i}'
CAST=[dict(n='Wallace',st='wallace',crop=(0.3,0.0,0.85,1.0),g=1.05,job='You inspire the troops. Give the table a rousing speech about how good dessert is going to be.'),
 dict(n='Murron',st='murron',crop=(0.3,0.0,0.8,1.0),g=1.05,job='You are kind and brave. Make sure the quietest person at the table gets heard.'),
 dict(n='Isabelle',st='isabelle',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You are royal but on the people\'s side. Quietly pass the best bits to someone who deserves them.'),
 dict(n='The King',st='king',crop=(0.35,0.0,0.95,1.0),g=1.05,job='You love being in charge. Make one silly royal rule for the table and stick to it.'),
 dict(n='The Thistle',st='thistle',crop=(0.1,0.0,0.65,1.0),g=1.05,job='You are small but tough. Refuse help with anything tonight, politely.'),
 dict(n='The Village',st='village',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You are the whole village. Cheer loudly every time a new dish arrives.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(232,236,224)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,26,24]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def thistle(p,x,y,s=1.):
    """a little thistle, for scores"""
    p.draw(lambda d:d.ellipse((x-10*s,y-8*s,x+10*s,y+12*s),outline=255,width=3),INK,1.)
    p.lines([(x-10*s,y-8*s,x-12*s,y-24*s),(x-4*s,y-8*s,x-4*s,y-26*s),(x+4*s,y-8*s,x+4*s,y-26*s),(x+10*s,y-8*s,x+12*s,y-24*s),(x,y+12*s,x,y+28*s),(x,y+20*s,x+10*s,y+14*s),(x,y+22*s,x-10*s,y+16*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (222,228,222),4801,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(BLUE,TONER),10,10)
    p.text(1240,460,'THE HIGHLANDS','Oswald',240,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,700,'A GATHERING OF THE CLANS. ALL WELCOME','Oswald',92,p.on(LBLUE,TONER),'ms',2000,wt=600)
    p.text(1240,900,'PLEASE LEAVE YOUR SWORD AT THE DOOR','Oswald',80,p.on(LHEATH,TONER),'ms',2000,wt=600)
    p.photo(S('village'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(MOSS,TONER),6,6)
    p.text(1240,2600,'A FEAST FOR THE CLANS','Oswald',120,p.on(MOSS,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Haggis, oatcakes and something warm to drink.','Face paint optional, appetite required.','Braveheart tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,238,228),4803,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE VILLAGE FEAST','Oswald',190,p.on(CREAM,TONER),'ms',2200,wt=600)
    p.text(1240,560,'COOKED OVER THE FIRE. SERVED TO EVERY CLAN','Oswald',72,p.on(HEATHER,TONER),'ms',2200,wt=600)
    p.photo(S('thistle'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('THE GLEN','Haggis bon bons, mustard cream'),('THE GLEN','Oatcakes and cheddar'),('THE LOCH','Smoked salmon'),('THE FIRE','Scotch broth and lamb'),('THE FIRE','Venison with barley and kale'),('THE HEATH','Bramble crowdie, toasted oats'),('THE HEATH','Hot spiced heather drink')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(BLUE,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(214,214,204),2)
    p.text(1240,2560,'NOBODY LEAVES THE TABLE HUNGRY','Oswald',74,p.on(HEATHER,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Kilts on, elbows off the table.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):thistle(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,224,232),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'CLAN OF THE TABLE','Oswald',34,p.on(BLUE,TONER),'ls',700,wt=600);p.text(CW-70,110,'GLEN '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'COLOURS: BLUE AND WHITE','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your clan secret','BarlowCondensed-Bold',50,p.on(HEATHER,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Clan business. Tell nobody.','BarlowCondensed-Medium',34,p.on(HEATHER,TONER),'ls',1060)
EV=[('Napkin toss','Screw up a napkin and throw it. Furthest throw that stays on the table wins.'),('Coin slide','Flick a coin along the table. Closest to the edge without falling off wins.'),('The long hum','Hum one note like a set of bagpipes. Longest hum wins.'),('Oatcake stack','Stack crackers one handed. Tallest tower in thirty seconds wins.')]
def card(p,n):
    c1=(BLUE,HEATHER)[n];c2=(HEATHER,BLUE)[n]
    p.text(90,240,'Highland games','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'FOUR EVENTS. ONE CHAMPION','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone takes part in every event. The winner of each event scores three points, second place scores one. Play all four events. The highest score is the champion of the clans.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,(t,d) in enumerate(EV):
        y=760+i*150;p.text(110,y,t,'Oswald',44,c2,'ls',600,wt=600);p.para(110,y+20,d,'BarlowCondensed-Medium',38,1400,INK,1.2)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'THISTLES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,160,150),2)
        for q in range(5):thistle(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score washes up for the whole clan.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['wallace','murron','isabelle','king','thistle','village'];ICR=[(.25,0,.9,1),(.25,0,.85,1),(.2,0,.8,1),(.3,0,1,1),(.05,0,.7,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(240,238,228),4840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'CLAN GATHERING','Oswald',80,CREAM,'ms',960,wt=600)
    p.text(80,320,'CLAN '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'THE HIGHLANDS','CourierPrime-Bold',40,BLUE,'rs',460)
    p.text(80,450,'CLANSMAN','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'GATHERING','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also at the gathering: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Braveheart, with dinner. Bring a warm coat.','BarlowCondensed-Medium',40,HEATHER,'ms',940)
    return p
TABLE=(26,34,40);ORDER="haggis bon bons|oatcakes|smoked salmon|Scotch broth|venison|bramble crowdie|heather drink"
META={'host':'the clan chief in the Highlands','door':('Door sign: a gathering of the clans','A dark Highlands sign with a still of the village from the film. A gathering of the clans, all welcome.'),'show':('The village feast menu','A Highland village feast menu with the night\'s dishes from the glen, the loch, the fire and the heath'),'place':('Clan place cards','Six clan cards with a photo, and a clan secret on the back'),'game':('Highland games','Four silly table events, a napkin toss, a coin slide, a long hum and a cracker stack, then thistles for the food'),'whole':'The Braveheart kit laid out flat: a Highlands door sign, the village feast menu, clan place cards, a Highland games card and a clan gathering invite','inside':['A Highlands sign for the door','The village feast menu','A clan card and a clan secret for each guest','A Highland games card for the table',"A clan gathering call for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
