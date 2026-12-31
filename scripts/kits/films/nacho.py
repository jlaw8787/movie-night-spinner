"""Nacho Libre (2006). A monastery cook in Oaxaca secretly wrestles in a mask to win prize money for the orphans' dinners.
Showpiece: the lucha libre fight poster. Door: the monastery kitchen. Place: wrestling mask cards. Game: ring name. Invite: a holy card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Nacho Libre (2006)";KEY='nacho-libre-2006';PRE='ncl'
STILLS={'nacho':(16,),'esq':(15,),'sister':(27,),'masked':(25,),'team':(34,),'mon':(26,),'leap':(13,),'ring':(4,),'run':(19,)
}
CREDIT="Nacho Libre (2006), Paramount Pictures. Still via TMDB.";SHORT='Nacho Libre (2006). Still via TMDB.'
INK=(32,24,22);RED=(200,36,40);SKY=(120,200,220);GOLD=(222,172,52);PINK=(232,90,140);CREAM=(250,242,226);BROWN=(110,70,44)
S=lambda i:f'ncl-{i}'
CAST=[dict(n='Nacho',st='nacho',f=(.55,.38,.6),job='You cook for the whole monastery. Insist on serving everyone yourself.'),
 dict(n='Esqueleto',st='esq',f=(.63,.3,.46),job='You are fast and very thin. Grab the first bite of every dish, quick as you can.'),
 dict(n='Sister Encarnacion',st='sister',f=(.48,.36,.5),job='You are kind and calm. Bring peace whenever the table gets too rowdy.'),
 dict(n='The Masked Cook',st='masked',f=(.37,.62,.5),job='Nobody knows who you are. Wear your napkin over your face for one whole course.'),
 dict(n='The Tag Team',st='team',f=(.5,.45,.9),job='You are two wrestlers in one seat. High five your neighbour after every bite.'),
 dict(n='The Monastery',st='mon',f=(.6,.5,.95),job='You are the old stone walls. Ring a pretend bell to start dinner.')]
stock=lambda k:(SKY,(250,214,226),(250,230,170),SKY,(250,214,226),(250,230,170))[k]
NAME=dict(x=600,y=330,w=510,s=118)
GSTOCK=[CREAM,(236,246,248)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1360,w=700,s=110,f='felt',rot=-1,col=[32,24,22],a='m'),host=dict(x=380,y=1560,w=560,s=70),day=dict(x=380,y=1670,w=320,s=70),time=dict(x=800,y=1670,w=180,s=70))
def mask(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.ellipse((x-16*s,y-20*s,x+16*s,y+20*s),outline=255,width=3),d.ellipse((x-10*s,y-8*s,x-3*s,y),fill=255),d.ellipse((x+3*s,y-8*s,x+10*s,y),fill=255)),col,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (204,170,128),7901,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    P=[(260,3300),(260,900),(400,560),(760,320),(1240,240),(1720,320),(2080,560),(2220,900),(2220,3300)]
    if not low:p.draw(lambda d:d.polygon(P,fill=255),(132,84,50),1.)
    p.draw(lambda d:d.line(P+P[:1],fill=255,width=10),INK,1.)
    p.text(1240,620,'COCINA','Rye',160,p.on(CREAM,TONER),'ms',1500)
    p.text(1240,800,'MONASTERY KITCHEN','Oswald',90,p.on(GOLD,TONER),'ms',1600,wt=600)
    p.photo(S('mon'),(0,0,1,1),1400,788,1240,1430,-1,1.05,border=22,tapes=((-.9,-1,-20),(.9,-1,20)))
    p.block(460,2000,2020,2900,CREAM,10);p.box(460,2000,2020,2900,INK,5,10)
    p.text(1240,2180,'The orphans eat first','Rye',90,p.on(RED,TONER),'ms',1450)
    for i,t in enumerate(('Wrestlers wash their hands.','Capes off at the table.','Masks may stay on.')):p.text(1240,2380+i*150,t,'Oswald',84,INK,'ms',1450)
    p.text(1240,3140,'Nacho Libre tonight, with dinner','Rye',90,p.on(CREAM,TONER),'ms',1800)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (250,236,96),7903,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,500,RED,0);p.block(0,3100,2480,3508,(40,150,190),0)
    p.text(1240,190,'ARENA OAXACA PRESENTS','Oswald',90,p.on(CREAM,TONER),'ms',2200,wt=700)
    p.text(1240,420,'LUCHA LIBRE','AlfaSlabOne',250,p.on((252,230,96),TONER),'ms',2300)
    p.text(1240,700,'A NIGHT OF DINNER AND MAYHEM','AlfaSlabOne',100,INK,'ms',2200)
    p.photo(S('ring'),(0,0,1,1),980,551,720,1140,-3,1.05,border=14);p.photo(S('leap'),(0,0,1,1),980,551,1760,1180,2.5,1.05,border=14)
    L=[('FIRST BOUT','Corn chips versus the salsa'),('SECOND BOUT','Grilled corn, no holds barred'),('TAG TEAM','Black bean tostadas'),('MAIN EVENT','Chorizo and potato tacos'),('TITLE MATCH','Chicken mole with sesame rice'),('THE FINISH','Cinnamon churros, chocolate dip'),('AFTER PARTY','Horchata')]
    for i,(a,b) in enumerate(L):
        y=1620+i*190;p.text(1240,y,a,'Oswald',58,p.on(RED,TONER),'ms',2000,wt=700);p.text(1240,y+90,b,'AlfaSlabOne',84,INK,'ms',2100)
    p.text(1240,3260,'NO REFUNDS. NO SECONDS FOR THE OTHER TEAM','Oswald',74,p.on(CREAM,TONER),'ms',2200,wt=700)
    p.text(1240,3400,'All proceeds to the orphans','Oswald',64,p.on((252,230,96),TONER),'ms',2200,wt=600)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    cx,cy=280,F//2
    P=[(cx-200,cy-120),(cx-150,cy-230),(cx,cy-260),(cx+150,cy-230),(cx+200,cy-120),(cx+180,cy+140),(cx,cy+250),(cx-180,cy+140)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),(RED,(40,150,190),(60,140,80),RED,(40,150,190),(60,140,80))[k],1.)
    p.cut(S(c['st']),face(c['f'],.85),300,350,cx,cy+10,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.draw(lambda d:d.polygon(P,outline=255,width=6),INK,1.)
    p.draw(lambda d:d.ellipse((cx-150,cy-165,cx+150,cy+185),outline=255,width=8),p.on(CREAM,TONER),1.)
    p.block(570,190,1120,360,CREAM,8)
    p.text(570,140,'IN THIS CORNER','AlfaSlabOne',44,INK,'ls',540);p.text(570,440,c['n'],'AlfaSlabOne',40,INK,'ls',560)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,4,10);p.text(CW/2,120,'Secret move: '+c['n'],'AlfaSlabOne',50,p.on(RED,TONER),'ms',1040);job(p,c,80,170,1020,58,'BarlowCondensed-Medium');p.text(CW/2,496,'Keep it under the mask. Tell nobody.','BarlowCondensed-Medium',42,INK,'ms',1000)
def card(p,n):
    c1=(RED,(40,150,190))[n];c2=((40,150,190),RED)[n]
    p.text(90,240,'Ring name','AlfaSlabOne',130,c1,'ls',1480)
    p.text(90,360,'GIVE IT A WRESTLER NAME AND AN ENTRANCE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick something from the list below and give it a wrestling name and a big ring entrance, announced like a real lucha night, in thirty seconds. The table votes thumbs up or down. Most of the table says up and you score.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['The salt shaker','The host','Tomorrow morning','The last churro','Your left shoe','The family cat or dog']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'MASKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,140,130),2)
        for q in range(5):mask(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points scrubs the pots for the orphans.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,(160,120,80),7940+k,tex='Paper006',amt=.6);p.CREDIT=SHORT
    p.block(80,80,IW-80,IH-80,CREAM,20)
    p.draw(lambda d:(d.rounded_rectangle((110,110,IW-110,IH-110),20,outline=255,width=10),d.rounded_rectangle((140,140,IW-140,IH-140),14,outline=255,width=3)),GOLD,1.)
    m=Image.new('L',(1520,1840),0);ImageDraw.Draw(m).pieslice((0,0,1520,1520),180,360,fill=255);ImageDraw.Draw(m).rectangle((0,760,1520,1840),fill=255)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f'],.83),760,920,540,690,lambda d,w,h:(d.pieslice((0,0,w,w),180,360,fill=255),d.rectangle((0,w//2,w,h),fill=255)),0,1.05)
    p.text(540,1240,'Please join us at the monastery table','Rye',52,RED,'ms',820)
    p.lines([(220,1380,860,1380)],INK,3)
    for y,s in((1570,'HOST'),(1680,'WHEN')):p.text(200,y,s,'Rye',36,INK,'ls',180);p.lines([(380,y+14,880,y+14)],INK,3)
    p.text(540,1780,'With '+CAST[k]['n']+'. Nacho Libre, after dinner.','BarlowCondensed-Medium',44,BROWN,'ms',760)
    return p
TABLE=(110,70,44);ORDER="corn chips|grilled corn|tostadas|chorizo tacos|chicken mole|churros|horchata"
META={'host':'the cook at a monastery in Oaxaca','door':('Door sign: the monastery kitchen','An arched kitchen door with a still of the old monastery: the orphans eat first, masks may stay on.'),'show':('The lucha libre fight poster','A bright fight night poster with the dinner as the card, bout by bout, and two stills'),'place':('Wrestling mask place cards','Six wrestling mask cards with a photo, and a secret move on the back'),'game':('Ring name','Give something on the table a wrestling name and a big entrance, the table votes, then masks for the food'),'whole':'The Nacho Libre kit laid out flat: a monastery kitchen door sign, a lucha libre fight poster, wrestling mask place cards, a ring name game card and a holy card invite','inside':['A monastery kitchen sign for the door','A lucha libre fight poster','A wrestling mask card and a secret move for each guest','A ring name card for the table',"A holy card invitation for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
