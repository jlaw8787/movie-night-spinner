"""Romancing the Stone (1984). A shy romance novelist flies to Colombia to save her sister and ends up in the jungle with a rough-edged adventurer, chasing a huge emerald.
Showpiece: Joan Wilder's newest paperback. Door: the Cartagena bus stop. Place: lost luggage tags. Game: pulp novel. Invite: a postcard from Colombia."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Romancing the Stone (1984)";KEY='romancing-the-stone-1984';PRE='rts'
STILLS={'joan':(8,),'jack':(14,),'ralph':(16,),'pair':(10,),'stone':(9,),'river':(15,),'hide':(13,),'town':(18,)
}
CREDIT="Romancing the Stone (1984), 20th Century Fox. Still via TMDB.";SHORT='Romancing the Stone (1984). Still via TMDB.'
INK=(32,30,26);JUNGLE=(34,84,56);EMERALD=(30,150,100);ROSE=(200,60,90);TAN=(226,204,160);CREAM=(250,244,230)
S=lambda i:f'rts-{i}'
CAST=[dict(n='Joan Wilder',st='joan',f=(.3,.38,.62),job='You write romance novels. Narrate the meal as if it were the big ending of a book.'),
 dict(n='Jack Colton',st='jack',f=(.69,.3,.6),job='You live off the land. Offer to carry any plate that looks heavy.'),
 dict(n='Ralph',st='ralph',f=(.5,.42,.62),job='You are always one step behind. Arrive late to every course, very sure of yourself.'),
 dict(n='Joan and Jack',st='pair',f=(.52,.4,.75),job='You are a team now. Pick a partner and clear the table together.'),
 dict(n='El Corazon',st='stone',f=(.36,.4,.8),job='You are the biggest emerald in the world. Shine. Compliment the green food.'),
 dict(n='The River',st='river',f=(.43,.38,.7),job='You sweep everyone along. Keep the conversation flowing when it goes quiet.')]
stock=lambda k:((236,220,184),(226,210,174),(236,220,184),(226,210,174),(236,220,184),(226,210,174))[k]
NAME=dict(x=600,y=320,w=500,s=116)
GSTOCK=[CREAM,(238,232,214)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=800,y=1215,w=380,s=80,f='felt',rot=-2,col=[32,30,26],a='m'),host=dict(x=620,y=1350,w=380,s=66),day=dict(x=620,y=1470,w=230,s=62),time=dict(x=900,y=1470,w=140,s=62))
def gem(p,x,y,s=1.,col=INK):
    p.draw(lambda d:d.polygon([(x-16*s,y-8*s),(x-8*s,y-18*s),(x+8*s,y-18*s),(x+16*s,y-8*s),(x,y+20*s)],outline=255,width=3),col,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (214,226,206),7701,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    p.block(1180,0,1300,2440,(250,250,250) if low else (120,120,116),0)
    p.block(240,220,2240,1020,(250,250,250) if low else (40,110,70),40);p.box(240,220,2240,1020,INK,8,40)
    p.text(1240,480,'PARADA','Oswald',110,p.on(CREAM,TONER),'ms',1800,wt=700);p.text(1240,720,'BUS STOP','Oswald',200,p.on(CREAM,TONER),'ms',1800,wt=700)
    p.text(1240,900,'CARTAGENA, SOMEDAY','Oswald',80,p.on((250,220,120),TONER),'ms',1800,wt=600)
    p.photo(S('town'),(0,0,1,1),1500,844,1240,1720,-1.2,1.05,border=22,tapes=((-.9,-1,-20),(.9,-1,20)))
    def note(q):
        q.text(700,130,'Notice','Lobster',110,ROSE,'ms',1300)
        for i,t in enumerate(('The next bus may be some time.','Dinner is served while you wait.','Wrong bus? Stay anyway. It is an adventure.')):q.hand(80,280+i*130,t,font='CaveatBrush',size=80,col=INK,seed=i+2,w=1250)
    p.slip(1240,2780,1400,700,1.5,CREAM,note,7705,True)
    p.text(1240,3380,'Romancing the Stone tonight, with dinner','Lobster',100,INK,'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (24,40,30),7703,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    p.bleed(S('hide'),(.05,0,.95,1),140,140,2200,1500,1.05)
    p.text(1240,1880,'Joan Wilder','PinyonScript',170,p.on((250,220,120),TONER),'ms',2100)
    p.text(1240,2140,'DINNER IN THE JUNGLE','Bevan',150,p.on(CREAM,TONER),'ms',2200)
    p.text(1240,2280,'HER NEWEST NOVEL. CHAPTER ONE, TONIGHT','Oswald',70,p.on(EMERALD,TONER),'ms',2100,wt=600)
    p.lines([(400,2360,2080,2360)],p.on((250,220,120),TONER),4)
    L=['She arrived starving. There were arepas, cheese pulled warm,','and little empanadas from the port, and fruit cups with chilli and lime.','Then the sancocho, a stew that could heal anything,','and snapper with coconut rice, as the rain came down.','For dessert, a green jelly that shone like a stone.','Then iced coffee, sweet with panela cream. And a film.']
    for i,t in enumerate(L):p.text(1240,2470+i*110,t,'IMFell',70,p.on(CREAM,TONER),'ms',2100)
    p.text(1240,3260,'"I could not put it down." A very hungry reader','IMFell',62,p.on((250,220,120),TONER),'ms',2100)
    p.stamp('AS SEEN AT DINNER',1900,320,8,70,ROSE)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    P=[(40,90),(150,30),(CW-40,30),(CW-40,F-30),(150,F-30),(40,F-90)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),(206,170,110),1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=5),INK,1.);p.draw(lambda d:d.ellipse((80,F//2-24,128,F//2+24),outline=255,width=6),INK,1.)
    p.photo(S(c['st']),face(c['f'],.8),280,350,350,F//2,-2,1.05,border=10,credit=False)
    p.block(570,190,1110,360,CREAM,6)
    p.text(570,140,'LOST LUGGAGE','Oswald',46,INK,'ls',520,wt=700);p.text(1110,140,'CTG','Oswald',46,p.on(ROSE,TONER),'rs',200,wt=700)
    p.text(570,440,'Claimed by '+c['n'],'Oswald',38,INK,'ls',560,wt=600)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,4,10);p.text(CW/2,120,'Inside the bag: '+c['n'],'Lobster',62,p.on(JUNGLE,TONER),'ms',1040);job(p,c,80,170,1020,58,'IMFell');p.text(CW/2,496,'Keep it zipped. Tell nobody.','IMFell',46,INK,'ms',1000)
def card(p,n):
    c1=(ROSE,JUNGLE)[n];c2=(JUNGLE,ROSE)[n]
    p.text(90,240,'Pulp novel','Lobster',150,c1,'ls',1480)
    p.text(90,360,'TELL THE CLIFFHANGER. THE TABLE VOTES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick an opening line below and carry on the story for thirty seconds, as dramatic as you can, and stop on a cliffhanger. The table votes thumbs up or down. Thumbs up from most of the table and you score.','IMFell',48,1480,INK,1.28)
    L=['The bus stopped in the middle of nowhere...','The map was folded inside the menu...','Someone at the next table was watching...','The river was rising fast...','The crocodile was not alone...','The last bite of cake held a secret...']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'IMFell',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'EMERALDS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,140,120),2)
        for q in range(5):gem(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes, then writes the sequel.','IMFell',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,CREAM,7740+k,amt=.3);p.CREDIT=SHORT
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'],1.0),60,60,960,860,1.05)
    p.text(80,1000,'Greetings from','Lobster',70,ROSE,'ls',600);p.text(80,1120,'COLOMBIA','Bevan',100,JUNGLE,'ls',440)
    p.lines([(560,960,560,1780)],INK,3)
    p.box(880,980,1000,1100,INK,3,0);p.text(940,1055,'AIR','Oswald',30,INK,'ms',100)
    p.text(600,1150,'TO','Oswald',36,INK,'ls',100,wt=600);p.lines([(600,1230,1000,1230),(600,1370,1000,1370),(600,1490,1000,1490)],INK,2)
    p.text(600,1300,'HOST','Oswald',30,INK,'ls',150,wt=600);p.text(600,1420,'WHEN','Oswald',30,INK,'ls',150,wt=600)
    p.hand(80,1300,'Dinner, then a film.',font='CaveatBrush',size=64,col=INK,seed=k,w=440)
    p.hand(80,1420,'Come as you are.',font='CaveatBrush',size=64,col=INK,seed=k+3,w=440)
    p.hand(80,1540,'Shoes you can walk in.',font='CaveatBrush',size=64,col=INK,seed=k+5,w=440)
    p.text(540,1860,'With '+CAST[k]['n']+'. Romancing the Stone, after dinner.','IMFell',42,JUNGLE,'ms',940)
    return p
TABLE=(24,40,30);ORDER="arepas|empanadas|fruit cups|sancocho|snapper|emerald jelly|iced coffee"
META={'host':'a romance novelist who has just come back from the jungle','door':('Door sign: the Cartagena bus stop','A jungle bus stop sign with a still from the film and a note: the next bus may be some time, dinner is served while you wait.'),'show':("Joan Wilder's newest paperback",'The cover of a jungle romance paperback, with the night\'s dinner told as chapter one'),'place':('Lost luggage tag place cards','Six luggage tags with a photo, and what is inside the bag on the back'),'game':('Pulp novel','Carry on a dramatic opening line for thirty seconds and stop on a cliffhanger, the table votes, then emeralds for the food'),'whole':'The Romancing the Stone kit laid out flat: a bus stop door sign, a paperback cover, luggage tag place cards, a pulp novel game card and a postcard invite','inside':['A Cartagena bus stop sign for the door',"Joan Wilder's newest paperback",'A luggage tag and a secret for each guest','A pulp novel card for the table',"A postcard from Colombia for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
