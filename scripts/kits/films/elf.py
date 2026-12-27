"""Elf (2003). A very tall elf finds his dad in New York, and syrup goes on everything.
Showpiece: Buddy's letter to Santa, marked by the workshop. Door: sing loud. Place: nice list tags. Game: ninny muggins, banned words. Invite: a snow globe."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Elf (2003)';KEY='elf-2003';PRE='elf'
STILLS={
 'buddy':(44,),
 'jovie':(43,),
 'walter':(41,),
 'michael':(16,),
 'santa':(51,),
 'manager':(45,),
 'street':(28,),
 'shop':(3,),
 'bed':(12,),
 'date':(8,),
 'narwhal':(53,),
 'syrup':(22,),
 'toys':(36,)
}
CREDIT='Elf (2003), New Line Cinema. Still via TMDB.';SHORT='Elf (2003). Still via TMDB.'
INK=(30,34,30);GRN=(24,110,62);RED=(200,30,44);YEL=(238,190,40);SNOW=(246,248,250);CREAM=(250,246,236)
S=lambda i:f'elf-{i}'
CAST=[dict(n='Buddy',st='buddy',crop=(0.28,0.0,0.75,1),g=1.0,job='Smile at everyone, it is your favourite. Put syrup on one thing that should not have syrup. Shout when Santa is mentioned.'),
 dict(n='Jovie',st='jovie',crop=(0.1,0.0,0.62,1),g=1.05,job='You do not like Christmas much. By dessert, sing one line of a carol, loud, for all to hear.'),
 dict(n='Walter Hobbs',st='walter',crop=(0.25,0.0,0.75,1),g=1.05,job='You are very busy and slightly on the naughty list. Check your phone once, then put it away for good.'),
 dict(n='Michael Hobbs',st='michael',crop=(0.0,0.2,0.4,1),g=1.1,job='You are the only one who believes the tall elf. Back him up in every argument.'),
 dict(n='Santa',st='santa',crop=(0.3,0.0,0.75,1),g=1.15,job='Your sleigh runs on Christmas spirit and it is low. Ask each guest to tell you one nice thing.'),
 dict(n='The Store Manager',st='manager',crop=(0.55,0.0,1.0,1),g=1.1,job='Santa is coming tomorrow and everything must be perfect. Inspect the table. Straighten one thing.')]
stock=lambda k:CREAM
NAME=dict(x=80,y=420,w=580,s=118)
GSTOCK=[CREAM,SNOW]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1220,w=820,s=118,f='felt',rot=-1,col=[24,110,62],a='m'),host=dict(x=330,y=1580,w=670,s=92),day=dict(x=330,y=1700,w=400,s=92),time=dict(x=790,y=1700,w=220,s=92))
def door(low):
    p=Page(2480,3508,SNOW,221,low);p.CREDIT=CREDIT
    p.bleed(S('street'),(.0,.0,1,1),0,0,2480,1480,1.05)
    p.text(1240,1720,'"The best way to spread','LuckiestGuy',150,GRN,'ms',2300)
    p.text(1240,1900,'Christmas cheer is singing','LuckiestGuy',150,GRN,'ms',2300)
    p.text(1240,2080,'loud for all to hear."','LuckiestGuy',150,RED,'ms',2300)
    for i,t in enumerate(('Ring the bell. Then sing.','Syrup is on the table. It goes on everything.','If the door spins, go around once more.')):p.text(1240,2330+i*120,t,'Oswald',72,INK,'ms',2240)
    p.lines([(300,2740,2180,2740)],RED,6)
    p.text(1240,2900,'ELF TONIGHT, WITH DINNER','LuckiestGuy',130,INK,'ms',2240)
    p.hand(1240,3210,'son of a nutcracker, you made it',size=140,col=p.on(RED,TONER),rot=-2,seed=4,a='m',w=2100,font='Schoolbell');return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,CREAM,223,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    for y in range(520,3200,110):p.lines([(200,y,2280,y)],(160,190,220),3)
    if not p.low:
        for i in range(0,2480,120):p.draw(lambda d,i=i:d.polygon([(i,0),(i+60,0),(i,60)],fill=255),RED,.9);p.draw(lambda d,i=i:d.polygon([(i+60,0),(i+120,0),(i+60,60)],fill=255),GRN,.9)
    H=lambda y,t,s=100,r=-.6,sd=1,c=INK:p.hand(240,y,t,size=s,col=c,rot=r,seed=sd,w=1900,font='Schoolbell')
    H(300,'Dear Santa,',130,-1,1)
    L=['This year I am about thirty. I would like:','1. To find my dad. He lives in New York.','2. Syrup. On everything. Spaghetti too.','3. To build Etch A Sketches faster.','4. For Papa Elf to stop being sad about it.','I have been good. I have been very good.','I am also the tallest one in the workshop.','Is it true I am a human? Write back.','Love, Buddy']
    for i,t in enumerate(L):H(520+i*220,t,80,-.4+(i%3)*.3,i+3)
    M=lambda x,y,t,s=86,r=-4,sd=1:p.hand(x,y,t,size=s,col=p.on(RED,TONER),rot=r,seed=sd,font='GochiHand')
    M(1560,720,'big job, ask Santa',70,-5,21);M(1600,950,'not a toy',80,4,22)
    M(1600,1170,'85 built. quota 1000.',68,-3,23);M(1620,1280,'see me. Ming Ming',62,-2,24)
    M(1720,1840,'by miles',80,3,26);M(1600,2050,'yes. sorry.',84,-4,27)
    p.lines([(240,1210,1380,1200)],p.on(RED,TONER),5)
    p.stamp('NICE LIST',1880,2470,-8,140,GRN);p.stamp('PROVISIONAL',1880,2650,-8,80,RED,frame=False)
    M(300,2600,'Cheer: A+',120,-2,30);M(300,2760,'Etch A Sketch: needs work',100,-1,31);M(300,2920,'Height: concerning',100,2,32)
    p.photo(S('toys'),(.0,.0,1,1),620,400,1860,3040,-3,1.05,border=22,tapes=((0,-1,80),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:
        for i in range(-F,CW,70):p.draw(lambda d,i=i:d.polygon([(i,0),(i+30,0),(i+30+F,F),(i+F,F)],fill=255),RED,.85)
        p.block(34,34,CW-34,F-34,CREAM)
    else:p.box(34,34,CW-34,F-34,TONER,6)
    p.photo(S(c['st']),c['crop'],280,320,960,272,(2,-2.5,1.5,-2,2.5,-1.5)[k],c['g'],border=14)
    p.text(80,140,'NICE LIST','LuckiestGuy',80,GRN,'ls',600);p.text(80,195,'CONFIRMED BY THE WORKSHOP','Oswald',32,INK,'ls',600,500,3)
    p.lines([(80,440,780,440)],INK,3);p.text(80,495,'TONIGHT AS '+c['n'].upper(),'Oswald',30,RED,'ls',680,500,2)
def back(p,k,c):
    p.text(56,110,"Tonight you're",'Schoolbell',52,INK,'ls');p.text(CW-56,120,c['n'],'LuckiestGuy',62,GRN,'rs',660);p.lines([(56,150,CW-56,150)],RED,5)
    job(p,c,56,206,1070,50,'Schoolbell');p.text(56,505,'Smile. It is everybody\'s favourite here.','Schoolbell',34,RED,'ls')
def card(p,n):
    c1=(GRN,RED)[n]
    p.text(90,200,'Ninny Muggins','LuckiestGuy',140,c1,'ls',1480);p.text(90,265,'FOR TWO. PLAY IT ALL THROUGH DINNER','Oswald',38,INK,'ls',1480,500,3)
    p.para(90,330,'Before dinner, write three ordinary words your partner must not say until dessert. Fold the strip under so they cannot see. Every time they say one, make a mark and say son of a nutcracker. Then swap cards and do it to them.','Schoolbell',42,1480,INK)
    p.lines([(90,640,1570,640)],INK,3)
    p.text(90,720,'WORDS MY PARTNER MUST NOT SAY','LuckiestGuy',50,c1,'ls')
    for i in range(3):p.text(90,830+i*120,str(i+1),'LuckiestGuy',56,INK,'ls');p.lines([(160,840+i*120,900,840+i*120)],INK,3);[p.lines([(960+q*70,780+i*120,960+q*70,840+i*120)],(180,180,180),2) for q in range(8)]
    p.text(960,760,'MARKS','Oswald',30,INK,'ls',500,500,3)
    p.lines([(90,1210,1570,1210)],c1,4);p.text(830,1260,'FOLD HERE, WORDS UNDERNEATH','Oswald',30,c1,'ms',1400,500,3)
    p.text(90,1380,'GOOD WORDS TO PICK','LuckiestGuy',46,INK,'ls')
    for i,t in enumerate(('yes, no, okay, sorry, really','the name of the film','the name of anyone at the table','delicious, which is hard at dinner')):p.text(120,1460+i*80,'- '+t,'Schoolbell',42,INK,'ls',1400)
    p.text(90,1840,'Fewest marks at dessert picks the next film.','Schoolbell',46,c1,'ls',1480)
    p.text(90,1920,'Most marks has to sing.','Schoolbell',46,INK,'ls',1480)
    p.lines([(90,2010,1570,2010)],INK,5)
    for i in(0,1):
        for q in range(5):
            x=820+q*120;y=DISH['y'][i]-20
            p.draw(lambda d,x=x,y=y:[d.rounded_rectangle((x-22,y-24,x+22,y+40),10,fill=255),d.rectangle((x-9,y-46,x+9,y-22),fill=255)],(150,90,30) if not p.low else TONER)
    p.text(90,2320,'HOW MANY BOTTLES OF SYRUP IS THE FOOD WORTH?','LuckiestGuy',42,INK,'ls',1480)
IST=['buddy','jovie','street','michael','santa','narwhal'];ICR=[(.2,.0,.8,1),(.05,.0,.65,1),(.15,.0,.75,1),(.0,.1,.55,1),(.25,.0,.8,1),(.2,.0,.8,1)];IG=[1.0,1.05,1.05,1.1,1.15,1.05]
INT=['come in green, or yellow tights','bring your singing voice','bring a coat, it is cold out','believe in something','bring one nice thing to say','say bye to the narwhal']
def invite(k):
    p=Page(IW,IH,(214,232,244),280+k);p.CREDIT=SHORT
    if True:
        for i,(x,y) in enumerate(((120,140),(940,240),(200,980),(880,860),(150,1500),(960,1600),(540,120))):p.draw(lambda d,x=x,y=y:[d.line((x-24,y,x+24,y),fill=255,width=5),d.line((x,y-24,x,y+24),fill=255,width=5),d.line((x-17,y-17,x+17,y+17),fill=255,width=4),d.line((x-17,y+17,x+17,y-17),fill=255,width=4)],(255,255,255),.9)
    p.text(540,220,'YOU ARE INVITED','LuckiestGuy',92,GRN,'ms',900);p.text(540,290,'TO THE NORTH POLE, BY WAY OF THE DINING ROOM','Oswald',34,INK,'ms',900)
    p.cut(S(IST[k]),ICR[k],620,620,540,700,lambda d,w,h:d.ellipse((0,0,w-1,h-1),fill=255),0,IG[k])
    p.draw(lambda d:d.ellipse((230,390,850,1010),outline=255,width=14),(240,248,252))
    p.draw(lambda d:d.polygon([(300,960),(780,960),(840,1080),(240,1080)],fill=255),RED);p.text(540,1050,'NEW YORK, CHRISTMAS','Oswald',34,(255,255,255),'ms',560,500,3)
    p.text(1040,1100,SHORT,'CourierPrime-Regular',16,INK,'rs')
    p.text(540,1150,'FOR','Oswald',34,INK,'ms',860,500,4)
    p.lines([(150,1260,930,1260)],GRN,4)
    p.text(540,1350,'COMING AS','Oswald',34,INK,'ms',860,500,4);p.text(540,1450,CAST[k]['n'],'LuckiestGuy',80,RED,'ms',860)
    for y,s in((1580,'FROM'),(1700,'WHEN')):p.text(150,y,s,'Oswald',44,INK,'ls',wt=500);p.lines([(320,y+20,930,y+20)],GRN,4)
    p.hand(540,1820,INT[k],'Schoolbell',56,INK,.5,k,820,'m');return p
TABLE=(30,60,40);ORDER='spaghetti|syrup|pancake|candy|marshmallow|cookie'
META={'host':'the head elf','door':('Door sign: sing loud','The best way to spread Christmas cheer is singing loud for all to hear. Syrup is on the table. Elf tonight.'),'show':("Buddy's letter to Santa, marked","Buddy's letter to Santa asking to find his dad, marked in red by the workshop: 85 Etch A Sketches, quota 1000"),'place':('Nice list place cards with a secret job','Six striped nice list cards with a photo on the front and a secret job on the back'),'game':('Ninny Muggins','Write three words your partner must not say before dessert, mark every slip, then syrup bottles for the food'),'whole':'The Elf kit laid out flat: the sing loud door sign, the marked letter to Santa, nice list cards, a banned words game and a snow globe invite','inside':['A sing loud sign for the door',"Buddy's letter to Santa, marked",'A nice list card and a secret job for each guest','A Ninny Muggins card for every two guests','A snow globe invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
