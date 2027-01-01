"""Commando (1985). A retired colonel has eleven hours to get his kidnapped daughter back.
Showpiece: his watch, counting down the eleven hours with what he did in each. Door: the boiler room, pipe, valve and steam. Place: a tin of face paint with the photo in the mirror. Game: eleven seconds, name five things. Invite: an airline bag tag to Val Verde."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Commando (1985)";KEY='commando-1985';PRE='co'
STILLS={'home':(4,),'hill':(10,0,0,1,.68),'launcher':(12,),'close':(18,),'motel':(14,)
}
CREDIT="Commando (1985), 20th Century Fox. Still via TMDB.";SHORT='Commando (1985). Still via TMDB.'
INK=(28,30,20);OLIVE=(84,100,52);FIRE=(214,104,30);KHAKI=(206,188,140);CREAM=(242,238,226);DARK=(30,34,22)
S=lambda i:f'co-{i}'
LCD=(176,188,150);STEEL=(112,124,120);TIN=(92,104,62);SAGE=(202,204,178)
stock=lambda k:((214,204,170),(176,184,146),(226,216,184),(190,190,160),(206,198,160),(168,176,138))[k]
NAME=dict(x=650,y=392,w=440,s=112)
FIELDS=dict(guest=dict(x=540,y=1170,w=860,s=138,f='felt',rot=-1,col=[28,26,24],a='m'),host=dict(x=400,y=1330,w=570,s=98,col=[26,48,142]),day=dict(x=400,y=1450,w=330,s=98,col=[26,48,142]),time=dict(x=790,y=1450,w=190,s=98,col=[26,48,142]))
CAST=[dict(n='Matrix',st='launcher',f=(.64,.27,.5),job='You are on a mission and nothing slows you down. Finish your plate first, then go back for more.'),
 dict(n='Jenny',st='home',f=(.5,.5,1.),fi=(.5,.5,.86),job='You are the brave one. Tease the toughest person at the table until they laugh.'),
 dict(n='General Kirby',st='hill',f=(.72,.4,.8),job='You give the orders. Tell everyone when the next course is coming out.'),
 dict(n='The Launcher',st='launcher',f=(.415,.35,.48),fi=(.415,.35,.4),job='You are the loudest thing in the room. Announce every dish as if it is about to go off.'),
 dict(n='The Woodsman',st='hill',f=(.36,.42,.8),job='You live up a mountain and you like it quiet. Answer every question with one word only.'),
 dict(n='The Face Paint',st='close',f=(.58,.42,.84),job='You blend in. Hide something small on the table and see who spots that it is gone.')]
GSTOCK=[CREAM,(234,230,212)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def star(p,x,y,s=1.):
    """a little army star, for scores"""
    import math
    pts=[]
    for i in range(10):
        r=(24 if i%2==0 else 10)*s;a=-math.pi/2+i*math.pi/5;pts.append((x+r*math.cos(a),y+r*math.sin(a)))
    p.draw(lambda d:d.polygon(pts,outline=255,width=3),INK,1.)
CATS=['Things in a toolbox','Islands','Breakfast foods','Things that float','Action films','Things in a backpack','Hot sauces','Things that are green','Boats','Camping gear']
def card(p,n):
    c1=(OLIVE,FIRE)[n];c2=(FIRE,OLIVE)[n]
    p.text(90,240,'Eleven seconds','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'FIVE THINGS BEFORE THE CLOCK RUNS OUT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. The person on your left picks a category from the list and starts a phone timer for eleven seconds. Name five things in that category before it beeps. Five in time scores a star. Fewer than five, the next person can steal it by naming the missing ones.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'CATEGORIES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(CATS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',700)
    p.text(90,1450,'STARS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'STARS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,146,126),2)
        for q in range(5):star(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest stars is on dish duty, at double time.','BarlowCondensed-Medium',42,INK,'ls',1480)
def rivet(p,x,y,r=17):
    if p.low:p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=4),(120,120,120));return
    p.draw(lambda d:d.ellipse((x-r+4,y-r+6,x+r+4,y+r+6),fill=255),(40,46,44),.5,4);p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),fill=255),(142,152,148),1.);p.draw(lambda d:d.ellipse((x-r*.6,y-r*.7,x+r*.1,y),fill=255),(196,204,200),.7,3)
def pipe(p,x0,y0,x1,y1,col=(136,92,58)):
    """a round pipe, up or across, shaded from the lamp top left"""
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1));v=y1-y0>x1-x0;n=(x1-x0) if v else (y1-y0)
    if p.low:p.C[max(y0,0):y1,max(x0,0):x1]=250;p.box(x0,y0,x1,y1,TONER,6);return
    t=np.linspace(-1,1,n);sh=.42+.72*np.exp(-((t+.38)/.42)**2)+.12*np.exp(-((t-.8)/.15)**2);X0,Y0_=max(x0,0),max(y0,0);q=p.C[Y0_:y1,X0:x1];h,w=q.shape[:2];s=sh[X0-x0:X0-x0+w][None,:,None] if v else sh[Y0_-y0:Y0_-y0+h][:,None,None]
    r=noise(h,w,40,x0+y0+3)*.05+noise(h,w,5,x0+7)*.03;q[:]=np.array(col[::-1],np.float32)*s*(1+r)[...,None]
def door(low):
    p=Page(2480,3508,(250,250,250) if low else STEEL,6001,low,tex='Paper006',amt=1.2);p.CREDIT=CREDIT;W=p.on(CREAM)
    if not low:p.C*=(1+.08*noise(3508,2480,500,3)+.02*noise(3508,2480,4,8))[...,None];p.lines([(0,1240,2480,1240),(0,3090,2480,3090)],(60,70,68),9)
    for y in(60,1190,1290,3040,3140,3450):
        for x in range(520,2480,190):rivet(p,x,y)
    pipe(p,120,0,370,3508);pipe(p,370,2410,2480,2610)
    for a in((80,560,410,640),(80,2330,410,2430),(80,2590,410,2690),(1040,2370,1130,2650),(1980,2370,2070,2650)):pipe(p,*a,(96,70,50))
    # the valve
    if not low:p.draw(lambda d:d.ellipse((1370,2330,1750,2710),outline=255,width=52),(40,34,30),.5,12)
    p.draw(lambda d:(d.ellipse((1360,2310,1740,2690),outline=255,width=46),[d.line((1550,2500,1550+170*np.cos(a),2500+170*np.sin(a)),fill=255,width=34) for a in np.linspace(.3,.3+2*np.pi,6)[:5]],d.ellipse((1500,2450,1600,2550),fill=255)),p.on((190,34,26)),1.)
    # the gauge
    p.cut_dot(2230,2400,150,WHITE,INK,16);p.lines([(2230+118*np.cos(a),2400+118*np.sin(a),2230+138*np.cos(a),2400+138*np.sin(a)) for a in np.linspace(2.4,7.0,12)],INK,6);p.lines([(2230,2400,2230+104*np.cos(6.9),2400+104*np.sin(6.9))],RED,12);p.cut_dot(2230,2400,16,INK,INK,2);p.text(2230,2492,'HUNGER','Oswald',40,INK,'ms',wt=600)
    if not low:
        r=np.random.default_rng(4);x,y=0.,0.;m=np.zeros((1200,900),np.float32);yy,xx=np.mgrid[0:1200,0:900].astype(np.float32)
        for i in range(70):t=i/69;cx,cy=90+330*t**1.6,1130-900*t;R=34+230*t;m=np.maximum(m,(1-.5*t)*np.exp(-(((xx-cx)**2+(yy-cy)**2)/(R*R))))
        m*=np.clip(.72+.3*noise(1200,900,90,5)+.12*noise(1200,900,26,6),0,1.2);p.paint(np.clip(m,0,1),(240,244,242),.9,330,1190,False)
    p.text(1425,480,'LET OFF','SairaStencilOne',400,W,'ms',1900);p.text(1425,800,'SOME STEAM','SairaStencilOne',400,W,'ms',1900);p.text(1425,1050,'THEN SIT DOWN AND EAT','SairaStencilOne',170,p.on((250,206,90)),'ms',1900)
    p.photo(S('launcher'),(.24,0,1,.98),1300,930,1630,1760,1.2,1.04,border=26,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.block(470,2790,2380,3010,(24,28,26),12,1.);p.text(1425,2942,'ELEVEN HOURS UNTIL DESSERT','SairaStencilOne',150,p.on((250,206,90)),'ms',1780)
    p.text(1425,3330,'COMMANDO TONIGHT, WITH DINNER','SairaStencilOne',130,W,'ms',1850)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else SAGE,6003,low,tex='Paper006',amt=1.);p.CREDIT=CREDIT;G=p.on((30,34,30))
    # the strap
    wipe(p,900,0,1580,3508)
    if not low:
        p.draw(lambda d:d.rectangle((916,0,1590,3508),fill=255),(40,44,30),.45,14);p.block(910,0,1570,3508,(34,38,36),0,1.);p.block(960,0,1520,3508,(48,53,50),0,1.);p.lines([(975,y,1505,y) for y in range(20,3508,44)],(28,32,30),12)
    else:p.lines([(910,0,910,3508),(1570,0,1570,3508)],TONER,7)
    # the watch
    if not low:p.draw(lambda d:d.rounded_rectangle((800,70,1700,930),120,fill=255),(30,34,24),.5,18)
    wipe(p,790,50,1690,910);p.block(790,50,1690,910,(26,28,28),110,1.,10);p.box(830,90,1650,870,p.on((96,104,100)),10,84)
    for y in(260,640):p.block(1690,y,1750,y+120,(70,76,74),14,1.,6);p.block(730,y,790,y+120,(70,76,74),14,1.,6)
    p.text(1240,190,'TIME UNTIL THE PLANE LANDS','Oswald',52,p.on(CREAM),'ms',700,wt=600);p.block(890,230,1590,650,LCD,26,1.,7)
    p.text(1240,515,'11:00:00','ShareTechMono',300,(24,30,20),'ms',660);p.text(1240,760,'STAY CALM. EAT LATER','Oswald',64,p.on((250,206,90)),'ms',680,wt=600);p.text(1240,836,'WATER RESISTANT. SO IS HE','Oswald',42,p.on(CREAM),'ms',680,wt=600)
    p.text(90,240,'ONE DAD','SairaStencilOne',150,p.on(OLIVE),'ls',580);p.text(90,400,'ONE WATCH','SairaStencilOne',130,G,'ls',580);p.para(90,460,'What happened after he stepped off the plane to Val Verde. While it was taking off.','BarlowCondensed-Bold',62,570,G,1.12)
    p.photo(S('hill'),(.5,0,.98,1),560,600,2120,440,2.2,1.06,border=24,tapes=((.88,-.97,34),))
    E=(('10:40','Off the plane','Did not use the stairs.'),('09:50','Went to the mall','Picked up a phone box. A man was still in it.'),('08:30','Let Sully go','He asked nicely.'),('07:15','Called at a motel','The wall is now a door.'),('05:40','Shopping','Found the shop shut. Drove in the front.'),('04:20','Cindy reads the manual','Second go, she held it the right way round.'),('03:00','Borrowed a seaplane','Cindy says she can fly it. We will see.'),('01:10','Rowed ashore','Face paint first. Always.'))
    for i,(t,a,b) in enumerate(E):
        y=1100+i*215;p.block(990,y-78,1490,y+66,LCD,16,1.,6);p.text(1240,y+44,t,'ShareTechMono',136,(24,30,20),'ms',460)
        L=i%2==0;x=90 if L else 1640;p.lines([(870,y,910,y) if L else (1570,y,1610,y)],G,8);p.text(x,y-10,a.upper(),'SairaStencilOne',84,p.on(OLIVE),'ls',760);p.para(x,y+14,b,'BarlowCondensed-Medium',68,750,G,1.06)
    p.block(880,2830,1600,3330,(26,28,28),40,1.,8);p.block(930,2880,1550,3100,LCD,16,1.,6);p.text(1240,3052,'00:00:00','ShareTechMono',210,(24,30,20),'ms',580)
    p.text(1240,3200,'JENNY. HOME.','SairaStencilOne',92,p.on((250,206,90)),'ms',640);p.text(1240,3295,'DINNER.','SairaStencilOne',92,p.on(CREAM),'ms',640)
    p.photo(S('home'),(.1,0,.95,1),700,560,440,3080,-1.6,1.03,border=24,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.para(1660,2900,'Asked if he had left anything for the army to do, he said just the bodies. Then went home for tea.','BarlowCondensed-Medium',68,720,G,1.12)
    p.text(1660,3400,'NO GREEN BERETS WERE EATEN','SairaStencilOne',50,p.on(OLIVE),'ls',720)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    M=((92,104,62),(60,66,50),(120,100,66))[k%3]
    if not p.low:p.draw(lambda d:d.rounded_rectangle((44,46,CW-26,F-22),60,fill=255),(40,40,24),.45,9)
    wipe(p,36,34,CW-36,F-34)
    for x0,x1 in((36,574),(606,CW-36)):
        p.block(x0,34,x1,F-34,M,44,1.,7);p.box(x0+14,48,x1-14,F-48,p.on(tuple(int(v*1.35) for v in M)),4,34)
    for y in(130,400):p.block(560,y,620,y+70,(150,154,140),8,1.,5)
    # the mirror
    p.block(74,72,536,F-72,(206,216,216),26,1.,5);p.cut(S(c['st']),face(c['f'],434/372),434,372,305,F//2,lambda d,w,h:d.rounded_rectangle((0,0,w,h),44,fill=255),0,c.get('g',1.06))
    for i,(q,n) in enumerate((((70,86,44),'LEAF'),((104,76,44),'MUD'),((34,34,30),'NIGHT'))):
        x=640+i*160;p.block(x,74,x+146,232,(168,172,156),12,1.,5);p.block(x+9,83,x+137,223,q,8,1.,4)
        if not p.low:p.draw(lambda d:d.line([(x+24,190-i*8),(x+60,120),(x+90,180),(x+122,108)],fill=255,width=24,joint='curve'),tuple(min(255,int(v*1.45)+10) for v in q),.75,7)
        p.text(x+73,272,n,'Oswald',34,p.on(CREAM),'ms',140,wt=600)
    p.block(640,290,1106,430,WHITE,10,1.);p.box(640,290,1106,430,INK,4,10);p.text(873,480,c['n'].upper(),'SairaStencilOne',46,p.on(CREAM),'ms',450);p.text(305,F-52,SHORT,'CourierPrime-Regular',14,p.on(CREAM),'ms')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,126,OLIVE,0,1.,5);p.text(60,92,'YOUR MISSION','SairaStencilOne',76,p.on(CREAM),'ls',640);p.text(CW-60,88,c['n'],'BarlowCondensed-Bold',48,p.on(KHAKI),'rs',400);job(p,c,60,162,1060,59,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Apply face paint. Tell nobody.','BarlowCondensed-Bold',48,p.on(FIRE),'ls',1060)
def bars(p,x,y,w,h,seed,col=INK):
    r=np.random.default_rng(seed);q=x
    while q<x+w-14:n=int(r.integers(4,15));p.block(q,y,q+n,y+h,col,0,1.);q+=n+int(r.integers(5,13))
def invite(k):
    p=Page(IW,IH,(248,248,244),6040+k,tex='Paper001',amt=.4);p.CREDIT=SHORT;c=CAST[k]
    p.block(0,0,IW,150,FIRE,0,1.);p.text(540,108,'CARRY ON','SairaStencilOne',110,WHITE,'ms',900);p.cut_dot(120,75,34,(120,60,20),INK,4);p.cut_dot(960,75,34,(120,60,20),INK,4)
    p.text(70,420,'VVD','ArchivoBlack',330,INK,'ls',680);p.text(1010,250,'TO','Oswald',60,INK,'rs',wt=600);p.text(1010,330,'VAL VERDE','Oswald',66,INK,'rs',250,wt=600);p.text(1010,410,'11 HOURS','Oswald',60,FIRE,'rs',250,wt=600)
    p.photo(S(c['st']),face(c.get('fi',c['f']),1.42),760,520,540,740,0,c.get('g',1.06),border=14);p.text(70,1072,'PASSENGER','Oswald',46,INK,'ls',wt=600);p.lines([(70,1196,1010,1196)],INK,4)
    for y,s in((1326,'CAPTAIN'),(1446,'DEPARTS')):p.text(70,y,s,'Oswald',56,INK,'ls',300,wt=600);p.lines([(390,y+24,1010,y+24)],INK,3)
    bars(p,70,1520,940,170,k+3);p.text(540,1742,'MY FRIEND IS DEAD TIRED. DO NOT DISTURB HIM','Oswald',44,INK,'ms',940,wt=600)
    p.block(0,1776,IW,IH,OLIVE,0,1.);p.text(540,1868,'COMMANDO, WITH DINNER','SairaStencilOne',72,CREAM,'ms',940);return p
TABLE=(34,36,24);ORDER="club sandwiches|pork buns|mojo chicken|huevos rancheros|tres leches|rum punch"
META={'host':'the cook in a jungle mess tent','door':('Door sign: let off some steam','A boiler room door with a hissing pipe, a red valve and a hunger gauge, and the big moment with the launcher from the film'),'show':('Eleven hours on his watch','His watch, strap and all, counting down from eleven hours with what one dad got done in each'),'place':('Face paint place cards','Six tins of face paint with the photo in the mirror, and your mission on the back'),'game':('Eleven seconds','Name five things in a category before an eleven second timer runs out, then stars for the food'),'whole':'The Commando kit laid out flat: a boiler room door sign, the eleven hour watch, face paint place cards, an eleven seconds game card and a bag tag invite','inside':['A boiler room sign for the door','The eleven hour watch','A face paint tin and a mission for each guest','An eleven seconds card for the table',"A Val Verde bag tag for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
