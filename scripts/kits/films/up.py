"""Up (2009). A grumpy widower ties thousands of balloons to his house and floats off to South America with a keen young explorer on the porch.
Showpiece: two pages of the adventure book. Door: the house in the air. Place: the grape soda badge. Game: badge hunt. Invite: a travel poster for the falls."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Up (2009)";KEY='up-2009';PRE='up'
STILLS={'carl':(13,),'russell':(24,),'dug':(16,),'kevin':(10,),'ellie':(38,),'home':(36,),'flying':(1,),'falls':(8,),'map':(29,),'porch':(9,),'chairs':(50,),'couple':(3,)
}
CREDIT="Up (2009), Pixar Animation Studios. Still via TMDB.";SHORT='Up (2009). Still via TMDB.'
INK=(30,30,36);SKY=(60,150,210);RED=(220,70,60);SUN=(244,190,50);CREAM=(250,246,236);DARK=(34,44,64)
S=lambda i:f'up-{i}'
CAST=[dict(n='Carl',st='carl',f=(.6,.5,.78),job='You are grumpy, but secretly soft. Grumble about the noise, then laugh the loudest.'),
 dict(n='Russell',st='russell',f=(.56,.42,.84),job='You want every badge going. Offer to help with everything, even things nobody asked for.'),
 dict(n='Dug',st='dug',f=(.55,.62,.6),job='You love everyone at once. Tell each person you only just met them and you like them.'),
 dict(n='Kevin',st='kevin',f=(.28,.36,.72),job='You love chocolate more than anything. Guard the dessert until it is served.'),
 dict(n='Ellie',st='ellie',f=(.52,.46,.86),job='You are the adventurous one. Plan the next movie night before this one ends.'),
 dict(n='The House',st='home',f=(.52,.48,.86),job='You hold everyone together. Make sure nobody floats off before dessert.')]
stock=lambda k:((252,226,140),(186,222,244),(250,200,176),(200,230,184),(226,206,240),(250,214,150))[k]
NAME=dict(x=630,y=285,w=470,s=124)
GSTOCK=[CREAM,(236,244,250)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1350,w=820,s=130,f='felt',rot=-1,col=[30,30,36],a='m'),host=dict(x=330,y=1520,w=600,s=80),day=dict(x=330,y=1640,w=340,s=80),time=dict(x=800,y=1640,w=200,s=80))
def balloon(p,x,y,s=1.):
    """a little balloon, for scores"""
    p.draw(lambda d:d.ellipse((x-16*s,y-26*s,x+16*s,y+10*s),outline=255,width=3),INK,1.)
    p.lines([(x,y+10*s,x-4*s,y+18*s),(x-4*s,y+18*s,x+2*s,y+26*s)],INK,2)
BADGES=['First to finish a plate','Makes the cook laugh','Names five birds','Balances a spoon on their nose','Tells the best travel story','Spots something blue first','Does the best animal noise','Remembers everyone\'s name','Stacks the most bread rolls','Wins a thumb war']
def card(p,n):
    c1=(SKY,RED)[n];c2=(RED,SKY)[n]
    p.text(90,240,'Badge hunt','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'BE FIRST TO EARN EACH BADGE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Each badge below goes to the first person at the table to earn it. When you think you have earned one, say so, and the table decides. Write your name next to it. Badges can be earned any time during dinner. Most badges by dessert wins.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'BADGES','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(BADGES):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',40,INK,'ls',700)
    p.text(90,1450,'BADGES WON','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'BALLOONS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,166),2)
        for q in range(5):balloon(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest badges earns the washing up badge.','BarlowCondensed-Medium',42,INK,'ls',1480)
CR=((214,60,50),(40,120,200),(60,150,80),(230,140,30),(140,80,170))
def crayon(p,x,y,t,size,a='ls',w=None,seed=0,rot=0):
    if w:size=shrink(t,'GochiHand',size,w)
    W=width(t,'GochiHand',size);x=x-(W/2 if a[0]=='m' else 0)
    for i,c in enumerate(t.split(' ')):p.hand(x,y,c,font='GochiHand',size=size,col=CR[(i+seed)%5],seed=seed+i,rot=rot,bold=3);x+=width(c+' ','GochiHand',size)
def door(low):
    p=Page(2480,3508,(252,246,230),3901,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.bleed(S('flying'),(.04,0,.96,1),0,0,2480,1516,1.05)
    p.hand(1240,1920,'GONE ADVENTURING',font='GochiHand',size=330,col=(214,60,50),seed=3,a='m',w=2200,bold=5);p.hand(1240,2200,'(back for dinner)',font='GochiHand',size=230,col=(40,120,200),seed=5,a='m',w=1700,bold=4)
    for i,t in enumerate(('Mind the garden hose. It is holding the house.','Dogs may talk at the table. Squirrels may not.','No salesmen. Small explorers, all right, fine.')):p.text(1240,2520+i*150,t,'PatrickHand',120,INK,'ms',2200)
    p.lines([(200,3040,2280,3040)],p.on(SUN),12);p.text(1240,3250,'Up tonight, with dinner','GochiHand',220,(60,150,80),'ms',2100)
    return p.out('door-black' if low else 'door')
def corners(p,cx,cy,w,h):
    for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):
        x,y=cx+sx*w/2,cy+sy*h/2
        if not p.low:p.draw(lambda d:d.polygon([(x+sx*14,y+sy*14),(x-sx*110,y+sy*14),(x+sx*14,y-sy*110)],fill=255),(60,46,40),1.)
        else:p.draw(lambda d:d.polygon([(x+sx*14,y+sy*14),(x-sx*110,y+sy*14),(x+sx*14,y-sy*110)],outline=255,width=4),TONER)
def show(low):
    p=Page(2480,3508,(232,210,168),3903,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    crayon(p,1240,330,'STUFF WE DID TONIGHT',250,'ms',2200,1)
    p.photo(S('map'),(0,0,1,1),1000,562,680,790,-2,1.1,border=16);p.photo(S('porch'),(0,0,1,1),1000,562,1800,850,1.8,1.05,border=16)
    p.hand(680,1190,'the plan. it is lost in time',font='PatrickHand',size=80,col=INK,seed=2,a='m');p.hand(1800,1250,'we brought the house',font='PatrickHand',size=80,col=INK,seed=3,a='m')
    L=('Trail mix, for the climb','Cheese puffs, floating off the plate','Sirloin, the size of my hand','Chocolate. Do NOT tell the bird','Grape soda, at the very top')
    for i,t in enumerate(L):y=1450+i*150;p.box(210,y-84,300,y+6,INK,7,6);p.strike([(222,y-46),(256,y-6),(330,y-120)],p.on(CR[i]),18);p.hand(370,y,t,font='GochiHand',size=126,col=p.on(CR[(i+1)%5]),seed=i+4,w=1900,bold=3)
    p.photo(S('couple'),(0,0,1,1),1040,585,720,2590,1.6,1.05,border=16);p.photo(S('chairs'),(0,0,1,1),1000,562,1800,2540,-2.2,1.05,border=16)
    p.hand(720,3000,'best seats in the park',font='PatrickHand',size=80,col=INK,seed=6,a='m');p.hand(1800,2950,'second best seats',font='PatrickHand',size=80,col=INK,seed=7,a='m')
    p.hand(1240,3250,'the rest of this page is yours. go and fill it in',font='GochiHand',size=150,col=p.on((40,90,170)),seed=9,a='m',w=2150,bold=2)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    # a bottle cap with a pin on the back, the best badge there is
    cx,cy=300,F//2;P=[(cx+(256 if i%2 else 234)*np.cos(i*np.pi/24),cy+(256 if i%2 else 234)*np.sin(i*np.pi/24)) for i in range(48)]
    if not p.low:
        p.draw(lambda d:d.polygon([(x+7,y+9) for x,y in P],fill=255),(120,100,80),.35,7);p.draw(lambda d:d.polygon(P,fill=255),(104,62,140),1.)
        p.draw(lambda d:[d.line((cx+214*np.cos(i*np.pi/24),cy+214*np.sin(i*np.pi/24),cx+250*np.cos(i*np.pi/24),cy+250*np.sin(i*np.pi/24)),fill=255,width=5) for i in range(1,48,2)],(160,120,190),.7)
    else:p.draw(lambda d:d.polygon(P,outline=255,width=6),TONER)
    p.cut(S(c['st']),face(c['f']),400,400,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05);p.draw(lambda d:d.ellipse((cx-204,cy-204,cx+204,cy+204),outline=255,width=9),p.on((250,236,190)),1.)
    p.block(596,140,1136,335,(255,252,242),14,1.);p.text(600,110,'THE HIGHEST HONOUR','Sniglet-ExtraBold',46,p.on((104,62,140)),'ls',530)
    p.text(600,424,c['n'],'GochiHand',104,p.on((190,50,44)),'ls',520);p.text(600,490,'Pinned on at dinner','PatrickHand',52,INK,'ls',520)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,4,30);p.text(CW/2,116,'Explorer orders for '+c['n'],'GochiHand',82,p.on((190,50,44)),'ms',1040);job(p,c,80,165,1020,66,'PatrickHand');p.text(CW/2,496,'Cross your heart. Tell nobody.','GochiHand',56,p.on((40,100,180)),'ms',1000)
def invite(k):
    p=Page(IW,IH,(250,238,206),3940+k,amt=.4);p.CREDIT=SHORT;N=(40,70,110)
    p.box(36,36,IW-36,IH-36,N,8);p.bleed(S('falls'),(.12,0,.88,1),60,60,960,720,1.05)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f']),380,380,820,760,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05);p.draw(lambda d:d.ellipse((630,570,1010,950),outline=255,width=12),(250,238,206),1.)
    p.text(90,900,'FLY BY HOUSE','Oswald',74,(214,60,50),'ls',520,wt=700);p.text(90,1090,'PARADISE FALLS','Limelight',130,N,'ls',900);p.text(90,1160,'A LAND LOST IN TIME. DINNER INCLUDED','Oswald',44,N,'ls',900,wt=600)
    p.lines([(120,1384,960,1384)],N,4)
    for y,s in((1520,'HOST'),(1640,'LIFT OFF')):p.text(90,y,s,'Oswald',46,(214,60,50),'ls',220,wt=600);p.lines([(330,y+16,1000,y+16)],N,3)
    p.text(540,1760,'Travelling with '+CAST[k]['n'].replace('The ','the ')+'. Up, after dinner.','PatrickHand',56,INK,'ms',920);p.text(540,1836,'Bring a balloon. Bring thousands.','PatrickHand',50,N,'ms',900);return p
TABLE=(34,44,64);ORDER="trail mix bars|cheese puffs|sirloin|arepas|chocolate|soda jellies|grape soda floats"
META={'host': 'a retired balloon seller with a house that flies', 'door': ('Door sign: gone adventuring', 'A still of the house in the air under its balloons, over a hand lettered sign: gone adventuring, back for dinner. Up tonight.'), 'show': ('The adventure book page', 'A page of the adventure book in crayon: stuff we did tonight, ticked off, with four photos and room for more'), 'place': ('Grape soda badge place cards', 'Six grape soda bottle cap badges with a photo, and explorer orders on the back'), 'game': ('Badge hunt', 'Race to earn silly table badges during dinner, then balloons for the food'), 'whole': 'The Up kit laid out flat: a gone adventuring door sign, the adventure book page, grape soda badge place cards, a badge hunt game card and a travel poster for the falls', 'inside': ['A gone adventuring sign for the door', 'A page of the adventure book', 'A grape soda badge and explorer orders for each guest', 'A badge hunt card for the table', "A travel poster for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
