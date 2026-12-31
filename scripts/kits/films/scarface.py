"""Scarface (1983). Tony Montana arrives in Miami from Cuba in 1980, starts at a sandwich stand with his friend Manny, and climbs too high, too fast.
Showpiece: the price board of the Little Havana sandwich stand where Tony and Manny start out. Door: a gold gate sign for the Montana house. Place: a black and gold club pass. Game: coat check, a memory game. Invite: a Babylon Club pass."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Scarface (1983)";KEY='scarface-1983';PRE='sf'
STILLS={
 'tony':(0,),
 'elvira':(15,),
 'manny':(33,),
 'gina':(45,),
 'frank':(14,),
 'blimp':(31,),
 'cigar':(8,),
 'pool':(18,),
 'dusk':(13,)
}
CREDIT="Scarface (1983), Universal Pictures. Still via TMDB.";SHORT='Scarface (1983). Still via TMDB.'
INK=(20,18,20);GOLD=(212,170,80);DGOLD=(150,110,40);BLK=(18,16,18);PINK=(238,110,150);TEAL=(30,150,150);CREAM=(248,240,222);YEL=(246,214,60);RED=(190,40,36)
S=lambda i:f'sf-{i}'
CAST=[dict(n='Tony Montana',st='tony',crop=(0.28,0.0,0.72,0.9),g=1.1,job='You want the biggest of everything. Ask for the largest plate, the tallest glass and the best chair, and be gracious when you do not get them.'),
 dict(n='Elvira Hancock',st='elvira',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You are bored by everything, beautifully. Sigh at the first course, then quietly ask for seconds when nobody is looking.'),
 dict(n='Manny Ribera',st='manny',crop=(0.48,0.05,0.92,0.9),g=1.1,job='You are the charmer. Pay one compliment to every person at the table before the main course comes out.'),
 dict(n='Gina Montana',st='gina',crop=(0.0,0.1,0.44,1.0),g=1.1,job='You have a big brother who worries too much. Every time someone fusses over you, roll your eyes and do it anyway.'),
 dict(n='Frank Lopez',st='frank',crop=(0.66,0.12,1.0,0.96),g=1.15,job='You are the old boss in the white suit. Give one piece of advice about patience, then refuse to wait for dessert.'),
 dict(n='The Blimp',st='blimp',crop=(0.15,0.1,0.85,0.95),g=1.0,job='You float over everything with a message. Once tonight, quietly write a kind note on a napkin and leave it at someone\'s place.')]
stock=lambda k:BLK
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,240,232)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1290,w=760,s=110,f='felt',rot=-1,col=[212,170,80],a='m'),host=dict(x=330,y=1560,w=560,s=70,col=[240,230,210]),day=dict(x=330,y=1670,w=320,s=70,col=[240,230,210]),time=dict(x=790,y=1670,w=200,s=70,col=[240,230,210]))
def palm(p,x,y,s=1.,col=TEAL):
    """a palm tree, for scores"""
    p.draw(lambda d:d.line([(x,y+40*s),(x+6*s,y),(x+2*s,y-30*s)],fill=255,width=int(8*s)),p.on((120,80,40),TONER),1.)
    for a in(-150,-110,-70,-30,10):
        e=np.radians(a);p.draw(lambda d,e=e:d.line([(x+2*s,y-30*s),(x+2*s+44*s*np.cos(e),y-30*s+30*s*np.sin(e)+14*s)],fill=255,width=int(9*s)),p.on(col,TONER),1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else BLK,901,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    p.box(140,140,2340,3368,p.on(GOLD,TONER),12,0);p.box(190,190,2290,3318,p.on(DGOLD,TONER),4,0)
    p.text(1240,560,'MONTANA','PlayfairSC-Black',300,p.on(GOLD,TONER),'ms',1900)
    p.text(1240,720,'MIAMI. TONIGHT ONLY','Oswald',90,p.on(CREAM,TONER),'ms',1800,wt=500,sp=12)
    p.photo(S('pool'),(.0,.0,1,1),1700,956,1240,1430,1.,1.05,border=22)
    p.text(1240,2200,'The table is yours tonight.','PlayfairSC-Black',110,p.on(PINK,TONER),'ms',1900)
    for i,t in enumerate(('Dress up. Way up.','Biggest chair goes to whoever got here first.','Say hello to everyone at the door.','Dinner first, then the film.')):p.text(1240,2440+i*130,t,'BarlowCondensed-Medium',90,p.on(CREAM,TONER),'ms',1900)
    p.text(1240,3150,'SCARFACE, WITH DINNER','Oswald',80,p.on(GOLD,TONER),'ms',1900,wt=600,sp=8)
    return p.out('door-black' if low else 'door')
BOARD=[('MEDIANOCHE','2.25'),('CUBANO','2.50'),('CROQUETAS','.35'),('TOSTONES','.90'),('PASTELITO','.40'),('BATIDO','1.25'),('CAFE','.30'),('FLAN','.75')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (236,230,214),903,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(140,140,2340,2240,YEL,12);p.box(140,140,2340,2240,p.on(INK,TONER),8,12)
    p.text(1240,400,'SANDWICH STAND','Bungee',170,p.on(RED,TONER),'ms',2000)
    p.text(1240,560,'LITTLE HAVANA. FRESH ALL DAY','Oswald',80,p.on(INK,TONER),'ms',2000,wt=600)
    for i,(a,b) in enumerate(BOARD):
        y=800+i*170;p.text(260,y,a,'Bungee',110,p.on(INK,TONER),'ls',1300)
        p.text(2220,y,b,'Bungee',110,p.on(RED,TONER),'rs',400)
        p.lines([(260,y+30,2220,y+30)],p.on((200,170,40),TONER),3)
    p.photo(S('manny'),(.0,.0,1,1),1200,675,760,2800,-2.5,1.08,border=22,tapes=((-.9,-1,-24),))
    p.slip(1840,2780,760,760,3,(252,250,240),lambda q:note(q),seed=905)
    p.text(1240,3360,'Where it all started, with an apron on.','BarlowCondensed-Medium',60,INK,'ms',2100)
    return p.out('show-black' if low else 'show')
def note(q):
    q.hand(60,140,'Tonight:',font='GochiHand',size=96,col=BIRO,seed=1)
    for i,t in enumerate(('two cubanos','extra pickles','one flan, to share','do not burn the bread')):q.hand(80,280+i*110,t,font='GochiHand',size=80,col=BIRO,seed=3+i,w=640)
def front(p,k,c):
    p.box(24,24,CW-24,F-24,p.on(GOLD,TONER),5,0);p.box(40,40,CW-40,F-40,p.on(DGOLD,TONER),2,0)
    p.cut(S(c['st']),c['crop'],330,400,250,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(85,72,415,F-72,p.on(GOLD,TONER),5,0)
    p.block(470,150,CW-70,330,CREAM,6,1.,0);p.box(470,150,CW-70,330,p.on(GOLD,TONER),3,6)
    p.text(480,110,'VIP. ALL NIGHT','Oswald',30,p.on(PINK,TONER),'ls',600,wt=600,sp=4)
    p.text(480,420,c['n'].upper(),'PlayfairSC-Black',42,p.on(GOLD,TONER),'ls',640)
    p.text(480,470,'Admit one to the table','BarlowCondensed-Medium',32,p.on(CREAM,TONER),'ls',640)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,GOLD,0)
    p.text(60,86,'Between you and the boss','PlayfairSC-Black',50,p.on(BLK,TONER),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(BLK,TONER),'rs',380)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium',p.on(CREAM,TONER));p.text(60,505,'Keep it quiet. Keep it classy.','BarlowCondensed-Medium',34,p.on(PINK,TONER),'ls',1060)
COATS=['a white suit jacket','a pink feather boa','a gold watch','a tiger print scarf','a straw hat','sunglasses with gold arms','a red silk shirt','a satin handbag','a pair of loafers','a cigar case','a fur stole','a palm tree umbrella']
def card(p,n):
    c1=(RED,TEAL)[n];c2=(TEAL,RED)[n]
    p.text(90,250,'Coat check','PlayfairSC-Black',170,c1,'ls',1300)
    p.text(90,370,'A MEMORY GAME. FOR TWO, OR FOR TEAMS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'You get one minute to learn the tickets. Then fold the card back along the line. Your partner reads out ticket numbers in any order and you name what was checked. A point for each. Swap over. Most points picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(COATS):
        x=110+(i%2)*740;y=760+(i//2)*150
        if not p.low:p.block(x,y,x+180,y+110,c1,8)
        p.box(x,y,x+180,y+110,INK,3,8);p.text(x+90,y+82,str((7,23,41,12,88,35,64,19,50,9,77,30)[i]),'Bungee',64,p.on(CREAM,TONER),'ms')
        p.text(x+210,y+75,t,'BarlowCondensed-Medium',44,INK,'ls',500)
    p.lines([(x,1700,x+20,1700) for x in range(90,1570,40)],(140,140,140),3);p.text(1570,1680,'FOLD BACK HERE','Oswald',30,(140,140,140),'rs',600,wt=600)
    p.text(90,1800,'PALM TREES FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):palm(p,960+q*130,DISH['y'][i]-6,1.,c2)
    p.text(90,2120,'Score:  YOU _____   THEM _____','Oswald',56,INK,'ls',1480,wt=500)
IST=['tony','elvira','manny','gina','frank','blimp'];ICR=[(0.1,0,0.9,0.8),(0.1,0,1,0.9),(0.45,0.05,1,0.6),(0,0.1,0.6,0.7),(0.5,0.15,1,0.65),(0,0,1,1)];IG=[1.1,1.05,1.1,1.1,1.15,1.0]
def invite(k):
    p=Page(IW,IH,BLK,940+k,tex='Paper001',amt=.25);p.CREDIT=SHORT
    p.box(40,40,1040,1880,p.on(GOLD,TONER),6,30);p.box(70,70,1010,1850,p.on(DGOLD,TONER),2,24)
    p.text(540,260,'BABYLON','PlayfairSC-Black',150,GOLD,'ms',900);p.text(540,340,'CLUB','Oswald',60,CREAM,'ms',900,wt=500,sp=30)
    p.text(540,450,'PRIVATE TABLE. DINNER AND A FILM','Oswald',38,PINK,'ms',880,wt=600)
    p.photo(S(IST[k]),ICR[k],720,420,540,840,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1180,'THIS PASS ADMITS','Oswald',36,CREAM,'ms',880,wt=600)
    for y,s in((1560,'HOST'),(1670,'WHEN')):p.text(110,y,s,'Oswald',36,GOLD,'ls',200,wt=600);p.lines([(330,y+14,980,y+14)],GOLD,3)
    p.text(540,1790,'SEAT: '+CAST[k]['n'].upper(),'Oswald',36,PINK,'ms',880,wt=600)
    return p
TABLE=(30,26,30);ORDER="medianoche|croquetas|ropa|surf|tostones|pastelitos|mojito"
META={'host':'the one in the biggest chair','door':('Door sign: the Montana gate','A black and gold sign for the Montana house in Miami, the pool out back and the house rules: dress up, way up. Scarface tonight.'),'show':('The sandwich stand price board','The yellow price board of the Little Havana sandwich stand where Tony and Manny start out, with Manny in his apron and the night\'s order on a slip'),'place':('Club pass place cards with a secret job','Six black and gold club passes with the photo in a gold frame and a quiet job from the boss on the back'),'game':('Coat check','A memory game: learn twelve coat check tickets in a minute, fold the card, name what each number checked, then palm trees for the food'),'whole':'The Scarface kit laid out flat: a gold gate door sign, the sandwich stand price board, club pass place cards, a coat check game card and a Babylon Club pass invite','inside':['A gold gate sign for the door','The sandwich stand price board','A club pass and a secret job for each guest','A coat check card for every two guests','A Babylon Club pass for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
