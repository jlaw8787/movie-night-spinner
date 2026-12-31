"""Cool Runnings (1993). Four Jamaican sprinters take up bobsledding and head to the 1988 Winter Olympics in Calgary, with a lot of snow and a lot of heart.
Showpiece: the team's island kitchen menu. Door: the bobsled track start house. Place: team bib cards with a secret on the back. Game: bobsled run, the whole table leans together on the corners the phone calls out. Invite: a race day bib."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Cool Runnings (1993)";KEY='cool-runnings-1993';PRE='cr'
STILLS={
 'driver':(4,),
 'frost':(3,),
 'tub':(1,),
 'cart':(12,),
 'sled':(7,),
 'team':(13,),
 'finish':(6,),
 'suits':(2,)
}
CREDIT="Cool Runnings (1993), Walt Disney Pictures. Still via TMDB.";SHORT='Cool Runnings (1993). Still via TMDB.'
INK=(22,24,20);GREEN=(20,140,70);GOLD=(250,200,30);ICE=(140,190,230);CREAM=(246,244,232);DARK=(14,30,22)
S=lambda i:f'cr-{i}'
CAST=[dict(n='The Driver',st='driver',crop=(0.12,0.0,0.68,1.0),g=1.05,job='You are always in front. Lead the way to the table and steer the talk.'),
 dict(n='The Frozen One',st='frost',crop=(0.22,0.0,0.78,1.0),g=1.05,job='You have never been this cold. Ask for a blanket and complain about the weather, warmly.'),
 dict(n='The Bathtub',st='tub',crop=(0.25,0.0,0.95,1.0),g=1.05,job='You practise anywhere. Show the table your best bobsled crouch on your chair.'),
 dict(n='The Push Cart',st='cart',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You are old but you still work. Offer to push in everyone\'s chair.'),
 dict(n='The Sled Crew',st='sled',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You carry the heavy stuff. Bring the biggest dish to the table.'),
 dict(n='The Team',st='team',crop=(0.0,0.0,1.0,1.0),g=1.05,job='You stick together. Start a team chant before dessert.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,240,226)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,24,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def sled(p,x,y,s=1.):
    """a little bobsled, for scores"""
    p.draw(lambda d:d.rounded_rectangle((x-26*s,y-12*s,x+22*s,y+8*s),8*s,outline=255,width=3),INK,1.)
    p.lines([(x-24*s,y+16*s,x+26*s,y+16*s),(x+26*s,y+16*s,x+30*s,y+10*s),(x-16*s,y+8*s,x-16*s,y+16*s),(x+12*s,y+8*s,x+12*s,y+16*s)],INK,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (220,232,226),5101,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(GOLD,TONER),10,10)
    p.text(1240,460,'START HOUSE','Oswald',250,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.text(1240,700,'CALGARY, 1988. FOUR MAN BOBSLED','Oswald',92,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,900,'SNOW OUTSIDE. SUNSHINE AT THE TABLE','Oswald',80,p.on((110,210,140),TONER),'ms',2000,wt=600)
    p.photo(S('finish'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(GREEN,TONER),6,6)
    p.text(1240,2600,'ISLAND COOKING, ICE COLD NIGHT','Oswald',110,p.on(GREEN,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Jerk chicken on the table, bobsleds in the snow.','Coats on the hook, hearts on your sleeve.','Cool Runnings tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (244,242,228),5103,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE TEAM KITCHEN','Oswald',190,p.on(GOLD,TONER),'ms',2200,wt=600)
    p.text(1240,560,'FOOD FROM HOME, FOR A LONG WAY FROM HOME','Oswald',72,p.on(GREEN,TONER),'ms',2200,wt=600)
    p.photo(S('suits'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('WARM UP','Beef patties'),('WARM UP','Jerk devilled eggs'),('WARM UP','Plantain chips, lime chilli mayo'),('THE RUN','Jerk chicken'),('THE RUN','Curry goat with roti'),('THE PODIUM','Coconut toto cake'),('THE PODIUM','Sorrel ginger punch')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(GREEN,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(214,216,204),2)
    p.text(1240,2560,'EAT UP. IT IS COLD OUT THERE','Oswald',74,p.on(GREEN,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Kiss the lucky egg before the first bite.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):sled(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(214,234,214),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'TEAM BIB','Oswald',34,p.on(GREEN,TONER),'ls',700,wt=600);p.text(CW-70,110,'NO. '+str(18+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'EVENT: FOUR MAN DINNER','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your race plan','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Team secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(GREEN,TONER),'ls',1060)
def card(p,n):
    DG=(176,128,0);c1=(GREEN,DG)[n];c2=(DG,GREEN)[n]
    p.text(90,240,'Bobsled run','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'THE WHOLE TABLE IS THE SLED','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person is the driver and calls out the run. Everyone else sits in a line and leans together. When the driver calls a turn, lean that way. Lean the wrong way, or too late, and you crash out of this run. Last rider still in the sled becomes the next driver.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'DRIVER CALLS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(['Left','Right','Duck','Push','Left left','Right right','Hold steady','Finish line']):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'RUNS WON','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'SLEDS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,160,150),2)
        for q in range(5):sled(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Most crashes pushes the dishes to the finish.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['driver','frost','tub','cart','sled','team'];ICR=[(.1,0,.7,1),(.2,0,.8,1),(.2,0,1,1),(0,0,1,1),(.05,0,.95,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(244,242,228),5140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'RACE DAY BIB','Oswald',84,GOLD,'ms',960,wt=600)
    p.text(80,320,'HEAT '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'CALGARY','CourierPrime-Bold',40,GREEN,'rs',400)
    p.text(80,450,'RIDER','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'EVENT','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in the sled: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GREEN,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Cool Runnings, with dinner. Wrap up warm.','BarlowCondensed-Medium',40,GREEN,'ms',940)
    return p
TABLE=(18,40,28);ORDER="beef patties|jerk eggs|plantain chips|jerk chicken|curry goat|toto cake|sorrel punch"
META={'host':'the coach of the bobsled team','door':('Door sign: the start house in Calgary','A dark bobsled start house sign with a still of the team at the finish line from the film. Snow outside, sunshine at the table.'),'show':('The team kitchen menu','A team kitchen menu with food from home and the night\'s dishes'),'place':('Team bib place cards','Six team bibs with a photo, and a race plan on the back'),'game':('Bobsled run','The whole table leans together on the corners the driver calls out, then sleds for the food'),'whole':'The Cool Runnings kit laid out flat: a start house door sign, the team kitchen menu, team bib place cards, a bobsled run game card and a race day bib invite','inside':['A start house sign for the door','The team kitchen menu','A team bib and a race plan for each guest','A bobsled run card for the table',"A race day bib for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
