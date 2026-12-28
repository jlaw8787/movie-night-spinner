"""Jumanji (1995). In 1969 young Alan Parrish vanishes into a board game. In 1995 two kids find it, roll the dice, and let him out, along with most of the jungle.
Showpiece: the 1969 missing boy notice for Alan Parrish, still on a Brantford noticeboard. Door: a carved plaque for the Parrish house. Place: a carved game token medallion. Game: the jungle run, a board game round the card with two dice. Invite: a Parrish Shoes pay slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Jumanji (1995)";KEY='jumanji-1995';PRE='jm'
STILLS={
 'alan':(6,),
 'sarah':(2,),
 'kids':(35,),
 'carl':(33,),
 'lion':(38,),
 'young':(20,),
 'board':(21,),
 'box':(40,),
 'rhino':(30,),
 'elephant':(41,),
 'floor':(29,)
}
CREDIT="Jumanji (1995), TriStar Pictures. Still via TMDB.";SHORT='Jumanji (1995). Still via TMDB.'
INK=(30,26,22);JG=(36,74,46);DJG=(22,46,30);WOOD=(120,76,42);DWOOD=(70,42,22);PARCH=(238,224,188);RED=(168,38,34);IVORY=(240,232,210);GOLD=(196,150,60);LEAF=(70,120,60)
S=lambda i:f'jm-{i}'
CAST=[dict(n='Alan Parrish',st='alan',crop=(0.28,0.04,0.72,0.84),g=1.15,job='You have been away for a very long time. Ask what year it is. Be amazed by anything modern on the table, especially the phones.'),
 dict(n='Sarah Whittle',st='sarah',crop=(0.42,0.04,0.66,0.46),g=1.05,job='You swore you would never play again. Refuse the first game anyone offers. Then play anyway, and say you knew this would happen.'),
 dict(n='Judy Shepherd',st='kids',crop=(0.45,0.0,0.73,0.5),g=1.1,job='You tell tall stories with a straight face. Tell the table one thing that is not true. Only confess if someone catches you.'),
 dict(n='Peter Shepherd',st='kids',crop=(0.17,0.34,0.43,0.8),g=1.1,job='You are the brave one who says very little. Roll for anyone who is too scared to. Never drop the dice on purpose. You know why.'),
 dict(n='Carl Bentley',st='carl',crop=(0.53,0.12,0.8,0.62),g=1.0,job='You were a shoe designer before you were a police officer. Compliment someone on their shoes. Then ask who did this to your car.'),
 dict(n='The Lion',st='lion',crop=(0.3,0.08,0.75,0.88),g=1.1,job='You came out of a board game and you are hungry. Give one big roar when the food arrives. Then settle down somewhere warm.')]
stock=lambda k:PARCH
NAME=dict(x=560,y=300,w=560,s=110)
GSTOCK=[PARCH,(232,232,214)]
DISH=dict(x=270,y=(1915,1995),w=560,s=40)
FIELDS=dict(guest=dict(x=560,y=1260,w=560,s=96,f='felt',rot=-1,col=[30,26,22]),host=dict(x=560,y=1380,w=420,s=70),day=dict(x=560,y=1500,w=250,s=70),time=dict(x=830,y=1500,w=100,s=70))
def leaves(p,x0,y0,x1,y1,n,seed=1,col=LEAF,sz=(60,140)):
    """flat jungle leaves scattered in a box"""
    r=np.random.default_rng(seed)
    for i in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1);L=r.uniform(*sz);a=r.uniform(0,np.pi*2);c=tuple(int(v*r.uniform(.8,1.15)) for v in col)
        t=np.linspace(0,np.pi,14);P=[(x+np.cos(a)*L*(1-np.cos(u))/2-np.sin(a)*L*.28*np.sin(u),y+np.sin(a)*L*(1-np.cos(u))/2+np.cos(a)*L*.28*np.sin(u)) for u in t]+[(x+np.cos(a)*L*(1-np.cos(u))/2+np.sin(a)*L*.28*np.sin(u),y+np.sin(a)*L*(1-np.cos(u))/2-np.cos(a)*L*.28*np.sin(u)) for u in t[::-1]]
        if p.low:continue
        p.draw(lambda d,P=P:d.polygon(P,fill=255),c,.95);p.lines([(x,y,x+np.cos(a)*L*.9,y+np.sin(a)*L*.9)],tuple(int(v*.7) for v in c),3)
def drum(p,x,y,r=30):
    """a jungle drum, side on"""
    col=p.on((178,110,58),(250,250,250))
    if not p.low:p.block(x-r,y-r*.7,x+r,y+r*1.1,col,6)
    p.box(x-r,y-r*.7,x+r,y+r*1.1,p.on(DWOOD,TONER),3,6)
    p.draw(lambda d:d.ellipse((x-r,y-r*1.05,x+r,y-r*.35),fill=255),p.on(IVORY,(250,250,250)),1.)
    p.draw(lambda d:d.ellipse((x-r,y-r*1.05,x+r,y-r*.35),outline=255,width=3),p.on(DWOOD,TONER))
    z=[(x-r+i*r/3,y-r*.5+(i%2)*r*1.4) for i in range(7)];p.lines([(*a,*b) for a,b in zip(z,z[1:])],p.on(RED,TONER),3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else DJG,701,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    if not low:leaves(p,-100,-100,2580,3600,170,3,LEAF,(160,360))
    p.block(170,180,2310,1060,WOOD,40,1.);p.box(210,220,2270,1020,p.on(GOLD,TONER),8,30);p.box(240,250,2240,990,p.on(DWOOD,TONER),3,24)
    p.text(1240,500,'THE PARRISH HOUSE','Bevan',170,p.on(IVORY,TONER),'ms',1900)
    p.text(1240,660,'BRANTFORD, NEW HAMPSHIRE','IMFellSC',90,p.on(GOLD,TONER),'ms',1900)
    p.text(1240,880,'Dinner, a film and one game we probably should not play','IMFell',76,p.on(IVORY,TONER),'ms',1900)
    p.photo(S('lion'),(.0,.0,1,1),1800,1012,1240,1700,1.2,1.15,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.block(260,2380,2220,3280,PARCH,10,1.);p.box(290,2410,2190,3250,p.on(RED,TONER),5,6)
    p.text(1240,2550,'BEFORE YOU COME IN','IMFellSC',100,p.on(RED,TONER),'ms',1800)
    for i,t in enumerate(('If you hear drums, leave the box closed.','Monkeys are not allowed in the kitchen.','Mind the floorboards. Some of them are new.','Nobody leaves until somebody wins.')):p.text(1240,2710+i*120,t,'IMFell',82,INK,'ms',1800)
    p.text(1240,3190,'JUMANJI TONIGHT, WITH DINNER','Bevan',72,p.on(JG,TONER),'ms',1800)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (150,112,72),703,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    if not low:                                         # a cork noticeboard, flat
        r=np.random.default_rng(4);[p.draw(lambda d,x=r.uniform(0,2480),y=r.uniform(0,3508),s=r.uniform(3,7):d.ellipse((x,y,x+s,y+s),fill=255),(90,62,36),.6) for _ in range(900)]
    def notice(q):
        q.text(1050,250,'MISSING','Bevan',260,q.on(RED,TONER),'ms',1900)
        q.text(1050,360,'HAVE YOU SEEN THIS BOY?','IMFellSC',90,INK,'ms',1900)
        q.lines([(120,420,1980,420),(120,436,1980,436)],INK,4)
        q.text(1460,560,'ALAN PARRISH','Bevan',100,INK,'ms',960)
        R=[('Home','The Parrish house, Brantford'),('Last seen','At home, one evening in 1969'),('Hair','Brown, cut short'),('Wearing','A blue check shirt'),('Father','Sam Parrish, of Parrish Shoes'),('Mother','Carol Parrish')]
        for i,(a,b) in enumerate(R):y=700+i*112;q.text(1000,y,a.upper(),'IMFellSC',48,q.on(RED,TONER),'ls',300);q.text(1310,y,b,'IMFell',50,INK,'ls',690);q.lines([(1000,y+24,1990,y+24)],(170,160,140),2)
        q.photo(S('young'),(.66,.1,.98,.78),620,760,520,890,-1.5,1.15,border=20,credit=True)
        q.para(140,1460,'A school friend says he was last seen playing a board game at home. She says the game took him. Police have found no sign of him leaving the house.','IMFell',58,1820,INK,1.3)
        q.text(1050,1790,'A REWARD IS OFFERED BY THE FAMILY','Bevan',72,q.on(RED,TONER),'ms',1820)
        q.text(1050,1900,'Any news, call Brantford Police Department, or ask at the Parrish Shoes factory.','IMFell',52,INK,'ms',1820)
        q.lines([(120,1960,1980,1960)],INK,3)
        q.text(1050,2040,'Please leave this notice up.','IMFell',46,(100,90,80),'ms',1820)
    p.slip(1240,1360,2100,2120,-1.2,(236,226,196),notice,77)
    for x,y in((300,380),(2180,380),(300,2340),(2180,2340)):p.draw(lambda d,x=x,y=y:[d.rectangle((x-34,y-5,x+34,y+5),fill=255)],(140,140,150),1.)
    def later(q):
        q.lines([(0,y,1300,y) for y in range(170,900,92)],q.on((150,180,210),(200,200,200)),2)
        q.hand(70,140,'pinned up again, 1995',font='GochiHand',size=78,col=BIRO,seed=2,w=1150)
        q.hand(70,252,'twenty six years and nobody',font='GochiHand',size=70,col=BIRO,seed=3,w=1150)
        q.hand(70,344,'ever found him. so the town says.',font='GochiHand',size=70,col=BIRO,seed=4,w=1150)
        q.hand(70,436,'the new kids in the Parrish house',font='GochiHand',size=70,col=BIRO,seed=5,w=1150)
        q.hand(70,528,'hear drums at night.',font='GochiHand',size=70,col=BIRO,seed=6,w=1150)
        q.hand(70,700,'DO NOT open the game',font='PermanentMarker',size=84,col=RED,seed=7,w=1150,rot=-1.5)
    p.slip(900,2960,1300,860,2.5,(246,244,236),later,81)
    p.photo(S('board'),(.0,.0,1,1),760,428,1900,3000,-4,1.15,border=16,tapes=((0,-1,90),))
    p.hand(1900,3330,'found in the attic',font='GochiHand',size=64,col=p.on((246,238,220),TONER),seed=9,a='m',w=700)
    return p.out('show-black' if low else 'show')
def medallion(p,cx,cy,w,h,st,crop,g):
    """an oval medallion like the corners of the game box, the still inside"""
    if not p.low:p.draw(lambda d:d.ellipse((cx-w/2-34,cy-h/2-34,cx+w/2+34,cy+h/2+34),fill=255),WOOD,1.);p.draw(lambda d:d.ellipse((cx-w/2-18,cy-h/2-18,cx+w/2+18,cy+h/2+18),fill=255),RED,1.)
    p.draw(lambda d:d.ellipse((cx-w/2-34,cy-h/2-34,cx+w/2+34,cy+h/2+34),outline=255,width=5),p.on(DWOOD,TONER))
    p.cut(S(st),crop,w,h,cx,cy,lambda d,ww,hh:d.ellipse((0,0,ww,hh),fill=255),0,g)
    p.draw(lambda d:d.ellipse((cx-w/2,cy-h/2,cx+w/2,cy+h/2),outline=255,width=5),p.on(IVORY,TONER))
    for a in np.linspace(0,2*np.pi,24,endpoint=False):x,y=cx+(w/2+26)*np.cos(a),cy+(h/2+26)*np.sin(a);p.draw(lambda d,x=x,y=y:d.ellipse((x-5,y-5,x+5,y+5),fill=255),p.on(GOLD,TONER))
def front(p,k,c):
    p.box(28,28,CW-28,F-28,p.on(DWOOD,TONER),6,14);p.box(44,44,CW-44,F-44,p.on(RED,TONER),2,10)
    if not p.low:p.block(130,430,420,500,WOOD,10)
    p.box(130,430,420,500,p.on(DWOOD,TONER),4,10)
    medallion(p,275,250,230,290,c['st'],c['crop'],c['g'])
    p.lines([(560,370,CW-90,370)],INK,3)
    p.text(560,430,'TOKEN '+str(k+1)+' OF 6. '+c['n'].upper(),'IMFellSC',42,p.on(RED,TONER),'ls',540)
    p.text(560,482,'Roll the dice to move your token','IMFell',34,INK,'ls',540)
def back(p,k,c):
    leaves(p,CW-260,-20,CW+40,170,9,40+k,LEAF,(70,120))
    p.text(60,110,'Your move','Bevan',62,p.on(JG,TONER),'ls',560);p.text(CW-300,105,c['n'],'IMFellSC',40,p.on(RED,TONER),'rs',380)
    p.lines([(60,140,CW-60,140)],INK,4)
    job(p,c,60,215,1060,48,'IMFell');p.text(60,505,'Doubles get another turn. Secrets do not.','IMFell',34,p.on(RED,TONER),'ls',1060)
EV={3:('MOSQUITOES','back 2'),7:('MONKEYS','back 3'),11:('VINES','miss a turn'),14:('THE LION','back to 9'),18:('STAMPEDE','both back 3'),21:('PELICAN','swap places'),25:('MONSOON','back 2'),29:('QUICKSAND','wait for a 5'),32:('SPIDERS','back 4'),35:('CROCODILE','back 3'),38:('VAN PELT','miss 2 turns')}
def card(p,n):
    c1=(JG,RED)[n];c2=(RED,JG)[n]
    leaves(p,1300,0,1700,300,16,60+n,LEAF,(80,160))
    p.text(90,190,'THE JUNGLE RUN','Bevan',112,c1,'ls',1120)
    p.text(90,268,'A BOARD GAME FOR TWO. BRING TWO DICE AND TWO TOKENS','IMFellSC',38,INK,'ls',1150)
    p.lines([(90,300,1150,300)],c2,4)
    gx,gy,cw,ch=70,350,152,163;cols,rows=10,12;sq=[]
    sq=[]
    for i in range(rows-1,0,-1):sq.append((gx,gy+i*ch))
    for i in range(cols-1):sq.append((gx+i*cw,gy))
    for i in range(rows-1):sq.append((gx+(cols-1)*cw,gy+i*ch))
    for i in range(cols-1,0,-1):sq.append((gx+i*cw,gy+(rows-1)*ch))
    for k,(x,y) in enumerate(sq):
        e=EV.get(k+1);col=(c2 if e else (250,246,232))
        if not p.low:p.block(x+4,y+4,x+cw-4,y+ch-4,(234,214,170) if e else (250,246,232),8)
        p.box(x+4,y+4,x+cw-4,y+ch-4,INK,3 if not e else 5,8)
        p.text(x+16,y+50,str(k+1),'Bevan',36,c1 if not e else c2,'ls')
        if e:p.text(x+cw/2,y+104,e[0],'BarlowCondensed-Bold',30,INK,'ms',cw-20);p.text(x+cw/2,y+140,e[1],'BarlowCondensed-Medium',29,INK,'ms',cw-20)
    x,y=sq[0];p.text(x+cw/2,y+120,'START','BarlowCondensed-Bold',34,c2,'ms')
    ix0,iy0,ix1,iy1=gx+cw+30,gy+ch+30,gx+(cols-1)*cw-30,gy+(rows-1)*ch-30
    p.para(ix0+20,iy0+60,'Roll both dice and move your token clockwise. Doubles get another turn. Land on a jungle square and do what it says. Drop the dice on purpose and you go back to the start, and you talk like a monkey until your next go.','IMFell',46,ix1-ix0-40,INK,1.3)
    p.text((ix0+ix1)/2,iy0+530,'Pass square 40 and step into the middle to win.','IMFell',42,c2,'ms',ix1-ix0-40)
    cx,cy=(ix0+ix1)/2,iy0+810
    p.draw(lambda d:d.ellipse((cx-230,cy-150,cx+230,cy+150),outline=255,width=8),p.on(DJG,TONER));p.draw(lambda d:d.ellipse((cx-200,cy-120,cx+200,cy+120),outline=255,width=3),p.on(GOLD,TONER))
    p.text(cx,cy-20,'FINISH','Bevan',64,c1,'ms');p.text(cx,cy+50,'shout the name of the game','IMFell',36,INK,'ms',360)
    leaves(p,ix0+10,iy0+700,ix0+240,iy0+1000,6,90+n,LEAF,(70,120));leaves(p,ix1-240,iy0+700,ix1-10,iy0+1000,6,95+n,LEAF,(70,120))
    p.box(ix0,1770,ix1,2040,INK,4,12)
    p.text(ix0+40,1845,'JUNGLE DRUMS FOR THE FOOD, OUT OF FIVE','IMFellSC',34,c2,'ls',ix1-ix0-80)
    for i in(0,1):
        for q in range(5):drum(p,880+q*110,DISH['y'][i]-12,28)
IST=['elephant','rhino','board','floor','box','kids'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.0,1.2,1.15,1.05,1.1,1.0]
DEPT=['Factory floor','Design office','Shipping','The boardroom','Night shift','Front desk']
def invite(k):
    p=Page(IW,IH,DJG,740+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    leaves(p,-60,-60,1140,1980,60,80+k,LEAF,(120,260))
    MAN=(222,190,132);p.block(90,150,990,1830,MAN,8,1.)
    p.draw(lambda d:d.polygon([(90,150),(990,150),(540,420)],fill=255),(206,172,114),1.);p.draw(lambda d:d.line([(90,150),(540,420),(990,150)],fill=255,width=3),(150,120,80))
    p.text(540,250,'PAY ENVELOPE','CourierPrime-Bold',34,INK,'ms',600)
    p.text(540,520,'PARRISH SHOES','Bevan',92,RED,'ms',760)
    p.text(540,580,'BRANTFORD, NEW HAMPSHIRE','CourierPrime-Bold',32,INK,'ms',740)
    p.photo(S(IST[k]),ICR[k],600,338,540,820,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.box(150,1040,930,1590,INK,3,4)
    R=[('DEPARTMENT',DEPT[k]),('WORKING AS',CAST[k]['n'].upper()),('PAY','One dinner and a film'),('DEDUCTIONS','None. Bring the dice')]
    for i,(a,b) in enumerate(R[:2]):p.text(180,1100+i*60,a,'CourierPrime-Bold',32,INK,'ls',300);p.text(470,1100+i*60,b,'CourierPrime-Regular',32,RED if i==1 else INK,'ls',440)
    for y,s in((1260,'EMPLOYEE'),(1380,'FOREMAN'),(1500,'PAYDAY')):p.text(180,y,s,'CourierPrime-Bold',32,INK,'ls',340);p.lines([(550,y+14,900,y+14)],INK,2)
    for i,(a,b) in enumerate(R[2:]):p.text(180,1645+i*52,a,'CourierPrime-Bold',32,INK,'ls',300);p.text(470,1645+i*52,b,'CourierPrime-Regular',32,INK,'ls',440)
    p.stamp('PAID',840,1785,-10,50,RED)
    return p
TABLE=(28,52,34);ORDER='pot roast|venison|banana|nachos|dumpling|fudge|punch'
META={'host':'the one who heard the drums','door':('Door sign: the Parrish house','A carved plaque for the Parrish house in Brantford, New Hampshire, with the house rules: if you hear drums, leave the box closed. Jumanji tonight.'),'show':('Alan Parrish missing notice, 1969','The 1969 missing boy notice for Alan Parrish, still pinned to a Brantford noticeboard, with a note from 1995 and the game found in the attic'),'place':('Game token place cards with a secret job','Six carved medallion tokens with a photo inside and a secret move on the back'),'game':('The jungle run','A board game round the edge of the card for two, with dice, monkeys, a stampede and quicksand, then jungle drums for the food'),'whole':'The Jumanji kit laid out flat: the Parrish house door plaque, the missing boy notice, game token place cards, a jungle run board and a Parrish Shoes pay slip invite','inside':['A Parrish house plaque for the door','The missing boy notice for Alan Parrish','A game token and a secret move for each guest','A jungle run board for every two guests','A Parrish Shoes pay slip invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
