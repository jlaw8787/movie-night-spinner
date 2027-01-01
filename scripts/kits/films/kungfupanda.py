"""Kung Fu Panda (2008). A noodle shop panda who loves kung fu is unexpectedly chosen as the Dragon Warrior and has to protect the Valley of Peace.
Showpiece: the Dragon Scroll, which is blank and gold, because that is the whole point. Door: the steps up to the Jade Palace. Place: a bamboo steamer. Game: chopstick challenge. Invite: the silk banner for the day the Dragon Warrior is chosen."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Kung Fu Panda (2008)";KEY='kung-fu-panda-2008';PRE='kp'
STILLS={'po':(33,),'shifu':(23,),'tigress':(31,),'oogway':(34,),'tailung':(26,),'five':(44,),'soup':(28,),'palace':(10,)
}
CREDIT="Kung Fu Panda (2008), DreamWorks Animation. Still via TMDB.";SHORT='Kung Fu Panda (2008). Still via TMDB.'
INK=(36,24,18);GOLD=(230,168,40);RED=(186,40,30);JADE=(40,128,98);CREAM=(250,242,224);DARK=(48,22,16)
S=lambda i:f'kp-{i}'
GSTOCK=[CREAM,(246,234,206)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def dumpling(p,x,y,s=1.):
    """a little dumpling, for scores"""
    p.draw(lambda d:d.chord((x-24*s,y-20*s,x+24*s,y+26*s),180,360,outline=255,width=3),INK,1.)
    p.lines([(x-24*s,y+3*s,x+24*s,y+3*s),(x-8*s,y-14*s,x-6*s,y-4*s),(x,y-17*s,x,y-6*s),(x+8*s,y-14*s,x+6*s,y-4*s)],INK,2)
def card(p,n):
    c1=(RED,JADE)[n];c2=(JADE,RED)[n]
    p.text(90,240,'Chopstick challenge','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'THIRTY SECONDS. ONE BOWL TO ANOTHER','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Put a bowl of peanuts, or dried beans, in front of you and an empty bowl beside it. When the timer starts, move as many as you can into the empty bowl using only chopsticks. Thirty seconds on a phone timer. Count what made it across. Most moved is the master.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'HOW MANY MOVED','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Student '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,148,126),2)
    p.text(90,1450,'MASTER OF THE NIGHT','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'DUMPLINGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,148,126),2)
        for q in range(5):dumpling(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest moved washes the bowls. With chopsticks.','BarlowCondensed-Medium',42,INK,'ls',1480)
LAC=(138,24,22);FOIL=(232,186,74);SILK=(168,30,28);BAM=(222,186,120);NIGHT=(40,20,30)
stock=lambda k:(LAC,(30,92,74),(150,60,24),(44,60,96),(84,40,90),(120,88,24))[k]
NAME=dict(x=640,y=318,w=430,s=112)
FIELDS=dict(guest=dict(x=540,y=1352,w=720,s=118,f='felt',rot=-1,col=[40,20,16],a='m'),host=dict(x=430,y=1488,w=430,s=92,col=[40,20,16]),day=dict(x=430,y=1596,w=290,s=92,col=[40,20,16]),time=dict(x=740,y=1596,w=150,s=92,col=[40,20,16]))
CAST=[dict(n='Po',st='po',f=(.43,.36,.74),job='You are always hungry and always cheerful. Get excited about every dish like it is the best you have ever had.'),
 dict(n='Shifu',st='shifu',f=(.73,.45,.86),job="You are a strict teacher. Correct everyone's chopstick technique."),
 dict(n='Tigress',st='tigress',f=(.47,.24,.46),g=1.3,job='You are tough and focused. Do not smile until dessert, no matter what.'),
 dict(n='Oogway',st='oogway',f=(.66,.45,.78),g=1.2,job='You are very old and very calm. Say something wise and slightly confusing once during dinner.'),
 dict(n='Tai Lung',st='tailung',f=(.52,.5,.94),job='You want what everyone else has. Try to swap your plate for a better one.'),
 dict(n='The Furious Five',st='five',f=(.47,.5,1.),job='You are a team of five. Get the whole table to do a group pose for a photo.')]
def rod(p,y,x0,x1,h=92):
    """a turned wooden scroll rod with gold caps"""
    wipe(p,x0-90,y-h,x1+90,y+h);p.block(x0,y-h//2,x1,y+h//2,LAC,14,1.,6)
    if not p.low:
        v=np.linspace(-1,1,h);tone(p,np.repeat((1.22-.5*(v+.35)**2)[:,None],x1-x0,1).astype(np.float32),x0,y-h//2)
    for x,s in((x0,-1),(x1,1)):
        a,b=sorted((x,x+s*34));p.block(a,y-h//2-14,b,y+h//2+14,FOIL,8,1.,6);a,b=sorted((x+s*34,x+s*84));p.block(a,y-30,b,y+30,LAC,22,1.,6)
def cloud(p,x,y,s,col,f=1,w=7):
    """a cloud curl, the sort woven into silk"""
    for cx,cy,r,a,b in((0,0,54,150,395),(78,-34,70,170,380),(166,0,54,145,390)):
        t=np.radians(np.linspace(a,b,40));k=np.linspace(1,1,40);P=[(x+f*s*(cx+r*q*np.cos(u)),y+s*(cy+r*q*np.sin(u))) for u,q in zip(t,k)];path(p,P,col,w)
    for cx,cy,r in((0,0,54),(166,0,54)):
        t=np.radians(np.linspace(0,500,60));q=np.linspace(.62,.12,60);path(p,[(x+f*s*(cx+r*a*np.cos(u)),y+s*(cy+r*a*np.sin(u))) for u,a in zip(t,q)],col,w-2)
    path(p,[(x-f*s*130,y+s*52),(x+f*s*290,y+s*52)],col,w)
def fret(p,x0,y0,x1,y1,col,g=84,w=8):
    """a border of square spirals"""
    U=[(0,1),(0,0),(.82,0),(.82,.8),(.28,.8),(.28,.3),(.56,.3),(.56,.54)]
    def run_(ax,ay,bx,by):
        L=np.hypot(bx-ax,by-ay);n=round(L/g);ux,uy=(bx-ax)/L,(by-ay)/L;vx,vy=-uy,ux;k=L/n
        for i in range(n):path(p,[(ax+ux*(i+u)*k+vx*v*g*.72,ay+uy*(i+u)*k+vy*v*g*.72) for u,v in U],col,w)
    run_(x0,y0,x1,y0);run_(x1,y0,x1,y1);run_(x1,y1,x0,y1);run_(x0,y1,x0,y0)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (236,150,86),7201,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    p.bleed(S('palace'),(0,0,1,1),0,0,2480,1395,1.1)
    T=('BOW AS YOU ENTER','SHOES OFF, PLEASE','ONE THOUSAND STEPS','THE DUMPLINGS ARE','AT THE TOP');n=len(T);ys=[1395,1560,1790,2090,2470,2930,3508];cx=1240;hw=lambda y:470+(y-1395)*.43
    if not low:p.block(0,1395,2480,3508,(96,40,34),0,1.)
    for i in range(6):
        a,b=ys[i],ys[i+1];m=a+(b-a)*.24
        poly(p,[(cx-hw(a),a),(cx+hw(a),a),(cx+hw(m),m),(cx-hw(m),m)],(246,214,160),1.,5);poly(p,[(cx-hw(m),m),(cx+hw(m),m),(cx+hw(b)-14,b),(cx-hw(b)+14,b)],((214,164,104),(206,154,96),(198,146,90),(192,140,86),(186,134,80),(180,126,74))[i],1.,5)
        if i<5:z=(b-m);p.text(cx,m+z*.5,T[i],'LilitaOne',z*.74,LAC if not low else TONER,'mm',2*hw(m)-150)
    p.text(cx,3256,'KUNG FU PANDA TONIGHT','LilitaOne',200,LAC if not low else TONER,'ms',2100);p.text(cx,3410,'WITH DINNER. STRETCH FIRST','LilitaOne',116,LAC if not low else TONER,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else NIGHT,7203,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    x0,x1,y0,y1=230,2250,250,3270
    p.block(x0,y0,x1,y1,SILK,0,1.,6)
    if not low:
        for y in range(y0+140,y1-60,230):
            for i,x in enumerate(range(x0+60,x1-60,420)):cloud(p,x+(y//230%2)*190,y,.62,(186,48,40),1,5)
        p.block(0,0,x0,3508,NIGHT,0,1.);p.block(x1,0,2480,3508,NIGHT,0,1.)
    X0,X1,Y0,Y1=400,2080,470,2330;wipe(p,X0-30,Y0-30,X1+30,Y1+30);p.block(X0-26,Y0-26,X1+26,Y1+26,LAC,0,1.,0);p.block(X0,Y0,X1,Y1,FOIL,0,1.,7)
    if not low:
        h,w=Y1-Y0,X1-X0;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u=(xx*.8+yy*.6)/900;m=.94+.13*np.sin(u*3.1+.4*noise(h,w,520,4))+.22*np.exp(-((u-1.25+.05*noise(h,w,300,5))/.16)**2)+.012*noise(h,w,7,6);tone(p,m,X0,Y0)
    fret(p,X0+50,Y0+50,X1-50,Y1-50,p.on((176,120,30)),84,8)
    p.text(1240,1240,'this space left blank','IMFell',92,p.on((150,100,26)),'ms',1200);p.text(1240,1350,'on purpose','IMFell',92,p.on((150,100,26)),'ms',1200)
    p.hand(1240,1830,'Hold it up. See who is looking back?','GochiHand',100,(96,40,20),-1,4,1380,'m',bold=3);p.hand(1240,1960,'That is all of it. That is the secret.','GochiHand',100,(96,40,20),-1,5,1380,'m',bold=3)
    wipe(p,360,2400,2120,3210);p.block(360,2420,2120,3190,(252,240,212),0,1.,6);p.photo(S('soup'),face((.47,.45,.9),780/640),780,640,810,2805,-1.5,1.08,border=26,tapes=((-.9,-.95,34),(.9,-.95,-34)))
    p.para(1290,2460,['THE','DRAGON','SCROLL'],'LilitaOne',150,780,p.on(LAC),1.02);p.text(1290,3050,'"There is no','LilitaOne',88,INK,'ls',770);p.text(1290,3136,'secret ingredient."','LilitaOne',88,INK,'ls',770)
    rod(p,250,150,2330);rod(p,3290,150,2330)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F)
    if not p.low:
        for y in range(40,F,120):
            for x in range(40,CW,300):cloud(p,x+(y//120%2)*130,y,.4,tuple(min(255,v+18) for v in stock(k)),1,4)
    cx,cy,R=292,F//2+2,232;O=lambda r,col,w=0:p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),**(dict(fill=255) if not w else dict(outline=255,width=w))),col,1.)
    if p.low:O(R,TONER,8)
    else:
        p.draw(lambda d:d.ellipse((cx-R+10,cy-R+14,cx+R+12,cy+R+16),fill=255),(0,0,0),.4,9);O(R,BAM);[O(r,(176,136,74),4) for r in(R-3,R-18,R-34)]
        for a in range(0,360,15):t=np.radians(a);p.lines([(cx+(R-34)*np.cos(t),cy+(R-34)*np.sin(t),cx+(R-4)*np.cos(t),cy+(R-4)*np.sin(t))],(190,150,86),3)
    p.cut(S(c['st']),crop(c,1),388,388,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06));O(194,(150,106,50),6)
    p.text(832,122,'STEAMED FRESH FOR','LilitaOne',54,p.on(FOIL),'ms',560)
    p.block(590,166,1096,368,(252,240,212),8,1.,6);p.box(606,182,1080,352,p.on((196,140,60)),3,4)
    p.text(842,436,c['n'],'LilitaOne',62,p.on((252,240,212)),'ms',530);p.text(842,488,'DO NOT LIFT THE LID EARLY','LilitaOne',32,p.on(FOIL),'ms',530);p.text(CW-16,F-10,SHORT,'CourierPrime-Regular',12,p.on((240,220,200)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(252,240,212),0,1.,0);p.block(0,0,CW,118,stock(k),0,1.,5);p.text(60,84,'Your secret technique','LilitaOne',62,p.on(FOIL),'ls',680);p.text(CW-60,82,c['n'],'LilitaOne',46,p.on((252,240,212)),'rs',380);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'Inner peace. Outer silence. Tell nobody.','LilitaOne',42,p.on(LAC),'ls',1060)
def invite(k):
    p=Page(IW,IH,(44,62,84),7240+k,tex='Paper006',amt=.7);p.CREDIT=SHORT;c=CAST[k]
    P=[(70,90),(1010,90),(1010,1760),(540,1870),(70,1760)];p.draw(lambda d:d.polygon([(x+10,y+16) for x,y in P],fill=255),(0,0,0),.45,12);poly(p,P,SILK,1.)
    for y in range(190,1740,150):
        for x in range(150,960,330):
            if x<820 or y//150%2==0:cloud(p,x+(y//150%2)*150 if x+(y//150%2)*150<790 else 150,y,.5,(184,44,38),1,4)
    path(p,[(96,120),(984,120),(984,1740),(540,1842),(96,1740),(96,120)],FOIL,7)
    p.block(20,44,1060,112,LAC,20,1.);tone(p,np.repeat((1.25-.5*(np.linspace(-1,1,68)+.35)**2)[:,None],1040,1).astype(np.float32),20,44);p.block(8,34,46,122,FOIL,8,1.);p.block(1034,34,1072,122,FOIL,8,1.)
    p.text(540,226,'TODAY AT THE JADE PALACE','LilitaOne',62,(252,226,160),'ms',800);p.text(540,346,'THE DRAGON WARRIOR','LilitaOne',110,FOIL,'ms',830);p.text(540,436,'WILL BE CHOSEN','LilitaOne',82,FOIL,'ms',800)
    p.photo(S(c['st']),crop(c,780/620,True),780,620,540,800,(1,-1,.8,-.8,1,-1)[k],c.get('g',1.06),border=18)
    p.block(130,1180,950,1640,(252,240,212),0,1.);p.box(146,1196,934,1624,(196,140,60),4);p.text(540,1240,'IT COULD BE','LilitaOne',36,LAC,'ms');p.lines([(190,1374,890,1374)],LAC,4)
    for y,s in((1484,'MASTER'),(1592,'GONG AT')):p.text(180,y,s,'LilitaOne',46,LAC,'ls',230);p.lines([(420,y+16,890,y+16)],(196,140,60),3)
    p.text(540,1722,'Kung Fu Panda, with dumplings','LilitaOne',50,(252,226,160),'ms',760);p.text(540,1784,'Bring chopsticks','LilitaOne',40,FOIL,'ms',420);return p
TABLE=(52,26,18);ORDER="dumplings|peaches|red bean buns|noodle soup|kung pao chicken|almond cookies|peach tea"
META={'host':'the noodle cook in a peaceful valley','door':('Door sign: the thousand steps','The Jade Palace in the clouds from the film, with the steps running down the door and a word on every one'),'show':('The Dragon Scroll','The Dragon Scroll unrolled: gold foil, silk and lacquered rods, and blank on purpose, because that is the secret'),'place':('Bamboo steamer place cards','Six bamboo steamers with the photo inside, and a secret technique on the back'),'game':('Chopstick challenge','Move as many peanuts as you can between bowls with chopsticks in thirty seconds, then dumplings for the food'),'whole':'The Kung Fu Panda kit laid out flat: a thousand steps door sign, the Dragon Scroll, bamboo steamer place cards, a chopstick challenge game card and a silk banner invite','inside':['The thousand steps for the door','The Dragon Scroll','A bamboo steamer and a secret technique for each guest','A chopstick challenge card for the table',"A silk banner for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
