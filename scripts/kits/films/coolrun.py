"""Cool Runnings (1993). Four Jamaican sprinters take up bobsledding and head to the 1988 Winter Olympics in Calgary, with a lot of snow and a lot of heart.
Showpiece: the bathtub track map, every turn learned by heart. Door: the freezer window. Place: the lucky egg. Game: bobsled run. Invite: a team pass for Calgary."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Cool Runnings (1993)";KEY='cool-runnings-1993';PRE='cr'
STILLS={'driver':(4,),'frost':(3,),'tub':(1,),'cart':(12,),'sled':(7,),'team':(13,),'suits':(2,)
}
CREDIT="Cool Runnings (1993), Walt Disney Pictures. Still via TMDB.";SHORT='Cool Runnings (1993). Still via TMDB.'
INK=(22,24,20);GREEN=(20,140,70);GOLD=(250,200,30);ICE=(140,190,230);CREAM=(246,244,232);DARK=(14,30,22)
S=lambda i:f'cr-{i}'
SNOW=(226,238,246);BLK=(26,26,28);RED_=(206,44,40);DEEP=(40,96,150)
stock=lambda k:SNOW
NAME=dict(x=560,y=300,w=530,s=116)
FIELDS=dict(guest=dict(x=540,y=1130,w=820,s=128,f='felt',rot=-1,col=[22,24,20],a='m'),host=dict(x=340,y=1330,w=620,s=84),day=dict(x=340,y=1450,w=330,s=84),time=dict(x=750,y=1450,w=210,s=84))
CAST=[dict(n='The Driver',st='driver',f=(0.51, 0.43, 0.86),job='You are always in front. Lead the way to the table and steer the talk.'),
 dict(n='The Frozen One',st='frost',f=(0.6, 0.4, 0.8),job='You have never been this cold. Ask for a blanket and complain about the weather, warmly.'),
 dict(n='The Bathtub',st='tub',f=(0.66, 0.36, 0.72),job='You practise anywhere. Show the table your best bobsled crouch on your chair.'),
 dict(n='The Push Cart',st='cart',f=(0.52, 0.55, 0.9),job="You are old but you still work. Offer to push in everyone's chair."),
 dict(n='The Sled Crew',st='sled',f=(0.79, 0.36, 0.7),job='You carry the heavy stuff. Bring the biggest dish to the table.'),
 dict(n='The Team',st='team',f=(0.8, 0.52, 0.96),job='You stick together. Start a team chant before dessert.')]
GSTOCK=[CREAM,(236,240,226)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def sled(p,x,y,s=1.):
    """a little bobsled, for scores"""
    p.draw(lambda d:d.rounded_rectangle((x-26*s,y-12*s,x+22*s,y+8*s),8*s,outline=255,width=3),INK,1.)
    p.lines([(x-24*s,y+16*s,x+26*s,y+16*s),(x+26*s,y+16*s,x+30*s,y+10*s),(x-16*s,y+8*s,x-16*s,y+16*s),(x+12*s,y+8*s,x+12*s,y+16*s)],INK,3)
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
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,160,150),2)
        for q in range(5):sled(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Most crashes pushes the dishes to the finish.','BarlowCondensed-Medium',42,INK,'ls',1480)
def flake(p,x,y,r,col,w=6,k=0):
    """a paper cut snowflake, six arms"""
    L=[]
    for i in range(6):
        a=np.pi*i/3+k;u=lambda s,b:(x+r*s*np.sin(a+b),y-r*s*np.cos(a+b));L.append((x,y)+u(1,0))
        for s in(.45,.7):
            q=u(s,0)
            for t in(-1,1):L.append(q+(q[0]+r*.26*np.sin(a+t*.95),q[1]-r*.26*np.cos(a+t*.95)))
    p.lines(L,col,w)
def door(low):
    p=Page(2480,3508,(250,246,232),9301,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    for i in range(12):p.block(i*207,0,i*207+207,430,(GREEN,GOLD)[i%2],0,1.)
    p.draw(lambda d:[d.pieslice((i*207,330,i*207+207,530),0,180,fill=255) for i in range(0,12,2)],p.on(GREEN),1.);p.draw(lambda d:[d.pieslice((i*207,330,i*207+207,530),0,180,fill=255) for i in range(1,12,2)],p.on(GOLD),1.) if not p.low else None
    p.block(170,640,2310,2010,(150,162,172),130,1.);p.cut(S('frost'),(.13,.02,.97,.98),2000,1230,1240,1325,lambda d,w,h:d.rounded_rectangle((0,0,w,h),150,fill=255),0,1.25,credit=True)
    for i,(x,y,r) in enumerate(((250,2180,90),(2260,2200,100),(2250,2960,80),(210,2900,100))):flake(p,x,y,r,p.on((120,176,214)),9,i)
    p.text(1240,2390,'JUST CHECKING','LilitaOne',240,p.on(BLK),'ms',1580);p.text(1240,2620,'THE FREEZER','LilitaOne',250,p.on(DEEP),'ms',1650)
    p.text(1240,2830,'Back when I can feel my face.','BarlowCondensed-Medium',124,INK,'ms',2000);p.text(1240,2980,'Come in, it is warm at the table.','BarlowCondensed-Medium',124,INK,'ms',2000)
    p.block(0,3130,2480,3508,GREEN,0,1.);p.block(0,3130,2480,3166,GOLD,0,1.,0);p.text(1240,3380,'COOL RUNNINGS TONIGHT, WITH DINNER','Oswald',128,p.on(WHITE),'ms',2200,wt=600)
    return p.out('door-black' if low else 'door')
TR=[(620,560),(1500,600),(2020,760),(2050,1040),(1600,1180),(980,1130),(520,1300),(560,1600),(1100,1640),(1750,1560),(2080,1780),(1960,2060),(1420,2080),(820,2010),(480,2220),(700,2480),(1240,2470)]
def show(low):
    p=Page(2480,3508,SNOW,9303,low,tex='Paper001',amt=.5,folds=(1754,));p.CREDIT=CREDIT
    t=np.linspace(0,len(TR)-1,900);P=np.array(TR,np.float32);Q=np.stack([np.interp(t,range(len(TR)),P[:,i]) for i in(0,1)],1);Q=np.pad(Q,((60,60),(0,0)),'edge');Q=np.stack([blur(Q[:,i:i+1].copy(),24)[:,0] for i in(0,1)],1)[60:-60][::7]
    path(p,Q,p.on(DEEP),128)
    if p.low:p.low=False;path(p,Q,(250,250,250),112);p.low=True
    else:path(p,Q,WHITE,108);path(p,Q,(196,218,234),40)
    path(p,Q,p.on(RED_),10,60)
    p.text(120,250,'THE WHOLE TRACK','LilitaOne',210,p.on(GREEN),'ls',1700);p.text(126,350,'LEARN IT IN THE BATHTUB. EVERY TURN, EVERY NIGHT','Oswald',66,INK,'ls',1900,wt=600,sp=2);p.lines([(120,390,2360,390)],p.on(GREEN),10)
    N=[(150,'lean left'),(255,'lean right. more'),(330,'breathe'),(420,'heads down'),(520,'lean left'),(585,'hold on'),(690,'right, right, RIGHT'),(790,'nearly there')]
    off=[(80,26,'l'),(0,-100,'m'),(-90,26,'r'),(170,-100,'m'),(-110,-100,'m'),(80,26,'l'),(0,-100,'m'),(130,40,'l')]
    for i,((j,s),(dx,dy,a)) in enumerate(zip(N,off)):
        x,y=map(float,Q[j//7]);p.low,lw=False,p.low;p.cut_dot(x,y,56,GOLD if not lw else WHITE,BLK,8);p.text(x,y+4,str(i+1),'LilitaOne',74,BLK,'mm');p.low=lw;p.hand(x+dx,y+dy,s,size=112,seed=i+2,a=a)
    p.text(180,590,'START','LilitaOne',110,p.on(RED_),'ls');p.text(1400,2510,'FINISH','LilitaOne',110,p.on(RED_),'ls');p.hand(1790,2500,'feet first is fine',size=100,seed=9)
    p.photo(S('tub'),(.12,0,1,.98),1160,700,760,3010,-2.2,1.12,border=32,tapes=((-.88,-.96,-34),(.88,-.96,34)))
    p.hand(1460,2790,'practice run 43',font='PermanentMarker',size=110,col=FELT,seed=4,w=880)
    for i,q in enumerate(('nobody turns the taps on','nobody gets out for the phone','the egg goes in the front','whoever laughs does the towels')):p.text(1470,2930+i*118,str(i+1),'LilitaOne',80,p.on(GREEN),'ls');p.hand(1550,2934+i*118,q,size=106,seed=i+5,w=820)
    return p.out('show-black' if low else 'show')
def egg(cx,cy,w,h):return [(cx+w/2*np.sin(a)*(1-.13*np.cos(a)),cy-h/2*np.cos(a)) for a in np.linspace(0,2*np.pi,80)]
def front(p,k,c):
    E=egg(290,278,440,512);poly(p,E,((GOLD),(GREEN),(RED_))[k%3],1.,8,BLK)
    m=Image.new('L',(CW,F),0);ImageDraw.Draw(m).polygon(E,fill=255);m=np.asarray(m,np.float32)/255
    if not p.low:
        r=Image.new('L',(CW,F),0);d=ImageDraw.Draw(r)
        for y in(70,446):
            for x in range(40,560,60):d.polygon([(x,y),(x+30,y+44),(x+60,y)],fill=255)
        p.paint(np.asarray(r,np.float32)/255*m,BLK,1.)
    p.cut(S(c['st']),face(c['f']),330,330,290,282,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.12);p.draw(lambda d:d.ellipse((121,113,459,451),outline=255,width=9),BLK)
    p.text(562,140,'KISS THE LUCKY EGG','LilitaOne',62,p.on(DEEP),'ls',560);p.block(544,176,1120,356,WHITE,20,1.);p.box(544,176,1120,356,BLK,5,20)
    p.text(562,438,c['n'],'LilitaOne',68,INK,'ls',550);p.text(562,494,'One each. Do not fry them','BarlowCondensed-Medium',46,INK,'ls',550)
def back(p,k,c):
    p.block(0,0,CW,150,GREEN,0,1.,0);p.block(0,150,CW,166,GOLD,0,1.,0);p.text(60,110,'YOUR PART IN THE SLED','LilitaOne',72,p.on(WHITE),'ls',720);p.text(1120,108,c['n'],'Oswald',46,p.on(WHITE),'rs',330,wt=600);job(p,c,60,196,1060,60,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'Lean when everyone leans.','BarlowCondensed-Medium',48,p.on(RED_),'ls',1060)
def invite(k):
    p=Page(IW,IH,(236,244,250),9340+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(0,0,IW,300,DEEP,0,1.);p.block(410,46,670,86,(236,244,250),20,1.);p.text(540,200,'TEAM PASS','LilitaOne',120,WHITE,'ms',900);p.text(540,268,'CALGARY, WINTER 1988','Oswald',46,(200,224,244),'ms',900,wt=600,sp=5)
    for i,(x,y,r) in enumerate(((120,160,60),(960,160,60))):flake(p,x,y,r,WHITE if y<300 else (180,206,226),6,i)
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'],760/600),160,360,760,600,1.14);p.box(160,360,920,960,DEEP,8)
    p.lines([(120,1160,960,1160)],DEEP,4)
    for y,s in((1330,'COACH'),(1450,'WHEN')):p.text(110,y,s,'LilitaOne',50,DEEP,'ls',210);p.lines([(330,y+18,970,y+18)],DEEP,3)
    p.text(540,1580,'SEATED BEHIND '+c_up(k),'Oswald',48,INK,'ms',900,wt=600)
    for i,cc in enumerate((BLK,GOLD,GREEN)):p.block(0,1640+i*22,IW,1662+i*22,cc,0,1.)
    p.text(540,1804,'COOL RUNNINGS','LilitaOne',108,p.on(GREEN),'ms',900);p.text(540,1872,'After dinner. Snow boots optional, rhythm not','BarlowCondensed-Medium',46,INK,'ms',940);return p
c_up=lambda k:CAST[k]['n'].upper()
TABLE=(18,40,28);ORDER="plantain chips|jerk chicken|curry goat|devilled eggs|beef patties|jerk chicken|curry goat|toto cake|sorrel punch"
META={'host': 'the coach of the bobsled team', 'door': ('Door sign: just checking the freezer', 'The serving side of the ice cream truck with a still of the frozen one in the window. Back when I can feel my face.'), 'show': ('The bathtub track map', 'A map of the whole bobsled track with a note at every turn, learned by heart in the bathtub'), 'place': ('Lucky egg place cards', 'Six painted lucky eggs with the photo inside, and a part in the sled on the back'), 'game': ('Bobsled run', 'The whole table leans together on the corners the driver calls out, then sleds for the food'), 'whole': 'The Cool Runnings kit laid out flat: an ice cream truck door sign, the bathtub track map, lucky egg place cards, a bobsled run game card and a team pass', 'inside': ['The freezer window for the door', 'The bathtub track map', 'A lucky egg and a part in the sled for each guest', 'A bobsled run card for the table', "A team pass for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
