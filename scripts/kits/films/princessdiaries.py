"""The Princess Diaries (2001). A shy San Francisco teenager finds out she is heir to the throne of Genovia, and gets lessons in being a princess.
Showpiece: a page of Mia's diary. Door: the Genovian consulate plate. Place: royal cameo cards. Game: princess lessons. Invite: a state dinner card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Princess Diaries (2001)";KEY='the-princess-diaries-2001';PRE='pdi'
STILLS={'mia':(25,),'queen':(7,),'joe':(9,),'princess':(4,),'louie':(27,),'ball':(32,),'gown':(31,),'diary':(21,),'glasses':(16,)
}
CREDIT="The Princess Diaries (2001), Walt Disney Pictures. Still via TMDB.";SHORT='The Princess Diaries (2001). Still via TMDB.'
INK=(40,30,40);ROSE=(206,72,118);GREEN=(46,104,76);GOLD=(196,156,64);CREAM=(252,246,240);BLUSH=(250,228,232)
S=lambda i:f'pdi-{i}'
CAST=[dict(n='Mia',st='mia',f=(.45,.42,.72),job='You are new at all this. Drop a fork on purpose, then pick it up with great dignity.'),
 dict(n='Queen Clarisse',st='queen',f=(.25,.3,.56),job='You run the lessons. Remind people, kindly, to sit up straight.'),
 dict(n='Joe',st='joe',f=(.73,.3,.5),job='You guard the queen and say very little. Keep watch over the dessert.'),
 dict(n='Princess Mia',st='princess',f=(.66,.26,.46),job='You made it to the throne. Give a short speech before the main course.'),
 dict(n='Fat Louie',st='louie',f=(.7,.55,.55),job='You are the cat of the house. Claim the comfiest seat before the film.'),
 dict(n='The State Ball',st='ball',f=(.22,.36,.8),job='You are a whole ballroom. Start a round of applause when the food arrives.')]
stock=lambda k:(BLUSH,(236,244,236),(252,240,226),BLUSH,(236,244,236),(252,240,226))[k]
NAME=dict(x=590,y=330,w=520,s=118)
GSTOCK=[CREAM,BLUSH]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1000,w=760,s=110,f='felt',rot=-1,col=[40,30,40],a='m'),host=dict(x=380,y=1480,w=560,s=74),day=dict(x=380,y=1600,w=320,s=74),time=dict(x=800,y=1600,w=180,s=74))
def crown(p,x,y,s=1.,col=INK,fill=False):
    P=[(x-30*s,y+14*s),(x-30*s,y-12*s),(x-15*s,y+2*s),(x,y-20*s),(x+15*s,y+2*s),(x+30*s,y-12*s),(x+30*s,y+14*s)]
    p.draw(lambda d:d.polygon(P,fill=255) if fill else d.polygon(P,outline=255,width=3),col,1.)
def crest(p,cx,cy,s=1.):
    P=[(cx-120*s,cy-140*s),(cx+120*s,cy-140*s),(cx+120*s,cy+20*s),(cx,cy+150*s),(cx-120*s,cy+20*s)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),GREEN,1.)
    p.draw(lambda d:d.polygon(P,outline=255,width=int(8*s)),p.on(GOLD),1.)
    crown(p,cx,cy-30*s,2.4*s,p.on(GOLD),True);p.text(cx,cy+90*s,'G','Cinzel',int(80*s),p.on(GOLD),'ms',200)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (240,232,226),7201,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(260,200,2220,1500,(214,190,120) if not low else (250,250,250),40);p.box(300,240,2180,1460,INK,6,30)
    crest(p,1240,520,1.3)
    p.text(1240,960,'CONSULATE OF GENOVIA','Cinzel',140,INK,'ms',1800,wt=700)
    p.text(1240,1110,'SAN FRANCISCO','Cinzel',90,INK,'ms',1800)
    p.text(1240,1290,'Royal guests this way. Shoes on, chins up','IMFell',80,INK,'ms',1700)
    p.photo(S('gown'),(0,0,1,1),1500,844,1240,2240,-1.5,1.05,border=24,tapes=((-.9,-1,-22),(.9,-1,22)))
    p.text(1240,2980,'A royal dinner','PinyonScript',200,p.on(ROSE),'ms',2100)
    p.text(1240,3240,'The Princess Diaries tonight, with dinner','Cinzel',76,INK,'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (252,250,244),7203,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,140,3508,(232,96,130),0)
    p.lines([(200,y,2400,y) for y in range(620,3400,120)],(170,200,226),2);p.lines([(330,0,330,3508)],(230,120,130),3)
    p.hand(400,420,'Dear diary,',font='Schoolbell',size=180,col=p.on((150,40,90)),seed=3,w=1400,bold=2)
    T=['Tonight I have to host a royal dinner. At my house.','Things grandma says to remember:','  napkin on the lap, not tucked in','  sit up. no, straighter than that','  never wave with a full fork','The menu, so I do not forget:','  corn dogs first, because I said so','  pear crostini and garlic bites with clam dip','  state dinner chicken. fish tacos for the beach crowd','  sorbet between courses. it is NOT dessert','  pear fizz to finish','Then the film. In my pyjamas, if nobody minds.']
    for i,t in enumerate(T):p.hand(400 if not t.startswith('  ') else 480,710+i*120,t.strip() if not t.startswith('  ') else '- '+t.strip(),font='Schoolbell',size=78,col=p.on((40,60,140)),seed=10+i,w=1950)
    p.photo(S('glasses'),(0,0,1,1),760,428,860,2480,-3,1.05,border=16,tapes=((0,-1,-6),))
    p.photo(S('diary'),(0,0,1,1),760,428,1820,2560,2.5,1.05,border=16,tapes=((0,-1,5),))
    p.hand(860,2840,'me, before. the hair!',font='Schoolbell',size=62,col=p.on((40,60,140)),seed=21,a='m');p.hand(1820,2920,'the actual diary',font='Schoolbell',size=62,col=p.on((40,60,140)),seed=22,a='m')
    p.hand(1240,3260,'P.S. if anyone asks, a princess can still have seconds.',font='Schoolbell',size=74,col=p.on((150,40,90)),seed=23,a='m',w=2100)
    for i in range(5):crown(p,560+i*340,3390,1.4,p.on(ROSE))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    cx,cy=280,F//2
    if not p.low:p.draw(lambda d:d.ellipse((cx-180,cy-225,cx+180,cy+225),fill=255),GOLD,1.)
    p.cut(S(c['st']),face(c['f'],.8),320,400,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.draw(lambda d:d.ellipse((cx-180,cy-225,cx+180,cy+225),outline=255,width=6),INK,1.)
    crown(p,cx,cy-250,1.6,p.on(GOLD),True)
    p.text(590,140,'BY ROYAL SEATING','Cinzel',44,p.on(GREEN),'ls',560,wt=700);p.lines([(590,170,1120,170)],p.on(GOLD),3)
    p.text(590,440,c['n'],'PinyonScript',64,INK,'ls',520)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,p.on(GOLD),5,20);p.text(CW/2,120,'Royal duty: '+c['n'],'Cinzel',56,p.on(GREEN),'ms',1040,wt=700);job(p,c,80,170,1020,58,'IMFell');p.text(CW/2,496,'By order of the crown. Tell nobody.','IMFell',48,INK,'ms',1000)
def card(p,n):
    c1=(ROSE,GREEN)[n];c2=(GREEN,ROSE)[n]
    p.text(90,240,'Princess lessons','PinyonScript',150,c1,'ls',1480)
    p.text(90,360,'POISE, PLEASE. STRIKES FOR SLIPS','Cinzel',42,INK,'ls',1480,wt=700)
    p.para(90,440,'Take turns being the queen. Read out a lesson below, and everyone does it until the queen says stop, about twenty seconds. Anyone who wobbles, giggles or slouches gets a strike. Fewest strikes by the end picks the film.','IMFell',48,1480,INK,1.28)
    L=['Walk round your chair with a napkin on your head','Sit perfectly still with your hands folded','Smile and wave like a parade, without a sound','Curtsy or bow, and hold it','Sip a drink with your little finger out','Stand up straight with a spoon on your nose']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'IMFell',42,INK,'ls',1440)
    p.text(90,1450,'STRIKES','Cinzel',38,c1,'ls',900,wt=700)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'CROWNS FOR THE FOOD, OUT OF FIVE','Cinzel',36,c2,'ls',1480,wt=700)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(170,150,150),2)
        for q in range(5):crown(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Most strikes clears the royal table.','IMFell',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,CREAM,7240+k,amt=.25);p.CREDIT=SHORT
    p.box(40,40,IW-40,IH-40,GOLD,10,8);p.box(70,70,IW-70,IH-70,GOLD,3,6)
    crest(p,540,270,.9)
    p.text(540,540,'The Royal House of Genovia','Cinzel',52,GREEN,'ms',900,wt=700)
    p.text(540,640,'requests the pleasure of your company','IMFell',46,INK,'ms',900)
    p.text(540,760,'at a state dinner for','IMFell',46,INK,'ms',900);p.lines([(180,1030,900,1030)],INK,3)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f'],.8),240,300,540,1240,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.draw(lambda d:d.ellipse((420,1090,660,1390),outline=255,width=6),GOLD,1.)
    for y,s in((1500,'HOST'),(1620,'WHEN')):p.text(110,y,s,'Cinzel',40,INK,'ls',220,wt=700);p.lines([(330,y+14,980,y+14)],INK,3)
    p.text(540,1760,'With '+CAST[k]['n']+'. The Princess Diaries, after dinner.','IMFell',44,ROSE,'ms',900)
    return p
TABLE=(46,40,52);ORDER="corn dogs|pear crostini|garlic bites|state chicken|fish tacos|sorbet|pear fizz"
META={'host':'the queen of a small European country','door':('Door sign: the Genovian consulate','A brass consulate plate with the Genovian crest, over a still of the queen and the princess at the ball.'),'show':("A page of Mia's diary",'Dear diary: the royal dinner rules and the menu in a teenager\'s handwriting, with two photos taped in'),'place':('Royal cameo place cards','Six cameo cards with a photo and a crown, and a royal duty on the back'),'game':('Princess lessons','Take turns being the queen and set a poise lesson, strikes for anyone who slips, then crowns for the food'),'whole':"The Princess Diaries kit laid out flat: a consulate door plate, a page of Mia's diary, royal cameo place cards, a princess lessons game card and a state dinner invitation",'inside':['A Genovian consulate plate for the door',"A page of Mia's diary",'A royal cameo and a duty for each guest','A princess lessons card for the table',"A state dinner invitation for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
