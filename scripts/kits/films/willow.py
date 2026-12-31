"""Willow (1988). A farmer and would-be sorcerer from a village of little people sets out to protect a baby from an evil queen, helped by a boastful swordsman.
Showpiece: the sorcerer's spell scroll. Door: the Nelwyn village gate. Place: magic acorn tags. Game: shape shift. Invite: a sealed summons."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Willow (1988)";KEY='willow-1988';PRE='wlw'
STILLS={'willow':(24,),'mad':(26,),'sorsha':(15,),'kael':(19,),'baby':(30,),'village':(36,),'valley':(17,),'snow':(10,),'fire':(33,)
}
CREDIT="Willow (1988), Lucasfilm. Still via TMDB.";SHORT='Willow (1988). Still via TMDB.'
INK=(34,28,22);MOSS=(70,100,50);BARK=(110,74,44);GOLD=(200,150,50);BLOOD=(150,34,30);VELLUM=(240,228,198)
S=lambda i:f'wlw-{i}'
CAST=[dict(n='Willow',st='willow',f=(.53,.4,.68),job='You are learning magic. Make one thing disappear from the table, then bring it back.'),
 dict(n='Madmartigan',st='mad',f=(.44,.4,.66),job='You are the greatest swordsman who ever lived. Say so, at least twice.'),
 dict(n='Sorsha',st='sorsha',f=(.45,.44,.54),job='You switch sides when it is right to. Swap seats with someone before dessert.'),
 dict(n='General Kael',st='kael',f=(.64,.32,.56),job='You are the scariest person here. Guard the last bread roll with a stern look.'),
 dict(n='Willow and the Baby',st='baby',f=(.42,.42,.72),job='You are very important and very small. Everyone must pass you the food first.'),
 dict(n='The Nelwyn Village',st='village',f=(.36,.4,.65),job='You are the whole village. Throw a little harvest cheer when the bread comes out.')]
stock=lambda k:((234,226,204),(226,220,196),(234,226,204),(226,220,196),(234,226,204),(226,220,196))[k]
NAME=dict(x=600,y=330,w=510,s=118)
GSTOCK=[VELLUM,(232,226,206)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=548,w=640,s=96,f='felt',rot=-1,col=[34,28,22],a='m'),host=dict(x=380,y=1500,w=560,s=70),day=dict(x=380,y=1610,w=320,s=70),time=dict(x=800,y=1610,w=180,s=70))
def acorn(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.ellipse((x-14*s,y-6*s,x+14*s,y+24*s),outline=255,width=3),d.chord((x-18*s,y-20*s,x+18*s,y+4*s),180,360,outline=255,width=3),d.line((x,y-20*s,x+4*s,y-28*s),fill=255,width=3)),col,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (60,80,48),8001,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    for x in range(160,2400,220):
        if not low:p.block(x,240,x+190,3360,(124,84,50) if (x//220)%2 else (112,76,46),18)
        else:p.box(x,240,x+190,3360,TONER,4,18)
    p.block(260,520,2220,1300,VELLUM,20);p.box(260,520,2220,1300,INK,8,20)
    p.text(1240,800,'NELWYN VILLAGE','MedievalSharp',190,INK,'ms',1800)
    p.text(1240,1000,'Tall folk, mind your heads','MedievalSharp',90,p.on(BLOOD,TONER),'ms',1800)
    p.text(1240,1180,'Harvest supper tonight','MedievalSharp',80,p.on(MOSS,TONER),'ms',1800)
    p.photo(S('valley'),(0,0,1,1),1500,844,1240,1980,-1.2,1.05,border=22,tapes=((-.9,-1,-20),(.9,-1,20)))
    p.block(460,2620,2020,3180,VELLUM,16);p.box(460,2620,2020,3180,INK,5,16)
    p.text(1240,2800,'Pigs out of the kitchen.','MedievalSharp',90,INK,'ms',1450);p.text(1240,2950,'Swords by the door.','MedievalSharp',90,INK,'ms',1450);p.text(1240,3110,'Willow tonight, with dinner','MedievalSharp',70,p.on(BLOOD,TONER),'ms',1450)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (60,44,30),8003,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    p.block(220,120,2260,3390,(250,250,250) if low else VELLUM,4)
    for y in(120,3390):p.draw(lambda d:d.rounded_rectangle((160,y-70,2320,y+70),60,fill=255),INK if low else BARK,1.)
    p.text(1240,420,'A Scroll of','MedievalSharp',110,INK,'ms',1900);p.text(1240,640,'Kitchen Enchantments','MedievalSharp',170,p.on(BLOOD,TONER),'ms',2000)
    p.text(1240,780,'FOR THE APPRENTICE SORCERER. HANDLE WITH CLEAN HANDS','MedievalSharp',60,INK,'ms',1900)
    if not p.low:p.block(330,900,610,1180,GOLD,10)
    p.box(330,900,610,1180,INK,6,10);p.text(470,1120,'T','UncialAntiqua',260,p.on(BLOOD,TONER),'ms',260)
    p.para(660,950,'o be read aloud at the table, one spell per course. Wave a fork in a small circle. If nothing happens, eat it anyway.','IMFell',64,1580,INK,1.25)
    L=[('The First Spell','Magic acorn bites'),('The Second Spell','Warm harvest bread'),('The Third Spell','Tavern beef and root vegetable stew'),('The Fourth Spell','Crackling pork, no pigs harmed in the casting'),('The Fifth Spell','Castle blackberry tart'),('The Sixth Spell','Berry tartlets, for the small folk'),('The Last Spell','Warm spiced apple punch')]
    for i,(a,b) in enumerate(L):
        y=1360+i*190;p.text(360,y,a,'MedievalSharp',60,p.on(MOSS,TONER),'ls',620);p.text(1000,y,b,'IMFell',72,INK,'ls',1180)
    p.photo(S('fire'),(0,0,1,1),820,461,780,2930,-2.5,1.05,border=14,tapes=((0,-1,-5),));p.photo(S('snow'),(0,0,1,1),820,461,1700,2960,2,1.05,border=14,tapes=((0,-1,6),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    cx,cy=280,F//2+30
    if not p.low:p.draw(lambda d:(d.ellipse((cx-190,cy-190,cx+190,cy+230),fill=255)),(176,124,70),1.)
    p.draw(lambda d:d.ellipse((cx-190,cy-190,cx+190,cy+230),outline=255,width=6),INK,1.)
    if not p.low:p.draw(lambda d:d.chord((cx-230,cy-330,cx+230,cy-30),180,360,fill=255),(100,70,40),1.)
    p.draw(lambda d:(d.chord((cx-230,cy-330,cx+230,cy-30),180,360,outline=255,width=6),d.line((cx,cy-330,cx+30,cy-380),fill=255,width=10)),INK,1.)
    p.cut(S(c['st']),face(c['f']),280,280,cx,cy+30,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.block(570,190,1120,360,VELLUM,8)
    p.text(570,140,'A MAGIC ACORN FOR','MedievalSharp',46,INK,'ls',540);p.text(570,440,c['n'],'MedievalSharp',42,INK,'ls',560)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,4,10);p.text(CW/2,120,'A spell for '+c['n'],'MedievalSharp',54,p.on(BLOOD,TONER),'ms',1040);job(p,c,80,170,1020,58,'IMFell');p.text(CW/2,496,'Whisper it to nobody.','IMFell',46,INK,'ms',1000)
def card(p,n):
    c1=(BLOOD,MOSS)[n];c2=(MOSS,BLOOD)[n]
    p.text(90,240,'Shape shift','MedievalSharp',130,c1,'ls',1480)
    p.text(90,360,'CHANGE INTO AN ANIMAL, SLOWLY. GUESS WHAT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the sorcerer\'s mistake. Pick an animal from the list in secret and turn into it slowly, a little more each second, with no words. The first person to guess it scores, and so do you. Nobody gets it in a minute and nobody scores.','IMFell',48,1480,INK,1.28)
    L=['A goat','An owl','A pig','A crow','A tortoise','A possum']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'IMFell',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'ACORNS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,140,120),2)
        for q in range(5):acorn(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points scrubs the cauldron.','IMFell',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,(64,48,34),8040+k,tex='Paper006',amt=.5);p.CREDIT=SHORT
    def note(q):
        q.text(430,150,'You are summoned','MedievalSharp',70,BLOOD,'ms',780);q.lines([(110,300,750,300)],INK,3)
        q.text(430,400,'to a harvest supper in the village','IMFell',44,INK,'ms',780)
    p.slip(540,520,880,520,-1,VELLUM,note,8050+k,True)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f'],.85),420,500,540,1080,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.05)
    p.draw(lambda d:d.ellipse((330,830,750,1330),outline=255,width=10),GOLD,1.)
    p.draw(lambda d:d.ellipse((800,1250,980,1430),fill=255),BLOOD,1.);p.text(890,1370,'W','MedievalSharp',110,(250,220,200),'ms',140)
    def lines(q):
        for y,s in((120,'HOST'),(230,'WHEN')):q.text(50,y,s,'MedievalSharp',38,INK,'ls',200);q.lines([(240,y+14,800,y+14)],INK,3)
    p.slip(540,1540,880,320,1,VELLUM,lines,8060+k)
    p.text(540,1820,'With '+CAST[k]['n']+'. Willow, after dinner.','IMFell',48,(240,220,180),'ms',900)
    return p
TABLE=(60,44,30);ORDER="acorn bites|harvest bread|beef stew|crackling pork|blackberry tart|berry tartlets|apple punch"
META={'host':'a farmer and apprentice sorcerer from a village of little people','door':('Door sign: the Nelwyn village gate','A wooden gate with a still of the green valley: tall folk, mind your heads. Harvest supper tonight.'),'show':("The sorcerer's spell scroll",'A scroll of kitchen enchantments with an illuminated letter, one spell per course, and two stills'),'place':('Magic acorn place cards','Six acorn cards with a photo, and a spell on the back'),'game':('Shape shift','Turn slowly into a secret animal with no words until someone guesses, then acorns for the food'),'whole':"The Willow kit laid out flat: a village gate door sign, the sorcerer's spell scroll, magic acorn place cards, a shape shift game card and a sealed summons invite",'inside':['A Nelwyn village sign for the door',"The sorcerer's spell scroll",'A magic acorn and a spell for each guest','A shape shift card for the table',"A sealed summons for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
