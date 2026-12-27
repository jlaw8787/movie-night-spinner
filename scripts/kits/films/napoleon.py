"""Napoleon Dynamite (2004). An Idaho teenager with a lot of claimed skills helps his friend Pedro run for class president.
Showpiece: the class election poster. Door: a school locker. Place: a student ID card. Game: animal mixes, like a liger. Invite: a homemade flyer with tear-off tabs."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Napoleon Dynamite (2004)";KEY='napoleon-dynamite-2004';PRE='nd'
STILLS={
 'napoleon':(27,),
 'pedro':(3,),
 'deb':(47,),
 'kip':(32,),
 'rex':(22,),
 'tina':(7,),
 'hall':(9,),
 'field':(33,),
 'stage':(59,),
 'van':(13,),
 'kitchen':(21,)
}
CREDIT="Napoleon Dynamite (2004), Fox Searchlight Pictures. Still via TMDB.";SHORT='Napoleon Dynamite (2004). Still via TMDB.'
INK=(30,28,26);MUST=(232,196,70);BLUE=(120,170,206);RED=(212,54,40);ORG=(228,120,50);CREAM=(250,244,226)
S=lambda i:f'nd-{i}'
CAST=[dict(n='Napoleon Dynamite',st='napoleon',crop=(0.3,0.0,0.76,1),g=1.0,job='You have a lot of skills. Tell the table about three of them. Do not prove any. Save a little of your dinner for later.'),
 dict(n='Pedro Sanchez',st='pedro',crop=(0.06,0.0,0.48,1),g=1.0,job='You are running for something. Give a very short speech before the food. Mention your cousins have a really nice car.'),
 dict(n='Deb',st='deb',crop=(0.6,0.08,0.93,1),g=1.0,job='You run a small business on the side. Offer everyone a glamour photo, done with a phone, and a homemade key chain.'),
 dict(n='Kip',st='kip',crop=(0.4,0.0,1.0,1),g=1.0,job='You chat online with the love of your life. Check your phone often. Sigh and say she is really the one.'),
 dict(n='Rex',st='rex',crop=(0.5,0.0,0.86,1),g=1.0,job='You run a self-defence class. Show someone one move at the table. Promise it will make them a champion.'),
 dict(n='Tina the Llama',st='tina',crop=(0.5,0.0,1.0,1),g=1.0,job='You are a llama and a very fussy eater. Refuse one thing on your plate. Eat it anyway when someone tells you to.')]
stock=lambda k:MUST
NAME=dict(x=540,y=330,w=580,s=108)
GSTOCK=[CREAM,(240,244,246)]
DISH=dict(x=110,y=(2170,2270),w=520,s=40)
FIELDS=dict(guest=dict(x=540,y=1170,w=640,s=104,f='felt',rot=-1,col=[30,28,26],a='m'),host=dict(x=330,y=1380,w=560,s=78),day=dict(x=330,y=1490,w=330,s=78),time=dict(x=780,y=1490,w=200,s=78))
def door(low):
    p=Page(2480,3508,(226,196,96) if not low else (250,250,250),431,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    p.box(140,100,2340,3408,p.on((150,120,40),TONER),10,10)
    for y in(260,):
        for i in range(6):p.draw(lambda d,y=y,i=i:d.rounded_rectangle((900,y+i*60,1580,y+i*60+26),12,fill=255),p.on((150,124,48),TONER))
    p.draw(lambda d:d.rectangle((1040,700,1440,840),outline=255,width=8),p.on((150,124,48),TONER))
    p.text(1240,805,'107','ArchivoBlack',110,INK,'ms')
    p.text(1240,1000,'PRESTON HIGH','ArchivoBlack',150,INK,'ms',2000)
    p.photo(S('hall'),(.0,.0,1,1),1560,878,1220,1640,2,1.0,border=24,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.draw(lambda d:d.rounded_rectangle((2120,1500,2230,2100),40,fill=255),p.on((150,124,48),TONER))
    def note(q):
        q.text(500,130,'Dinner is inside.','GochiHand',90,INK,'ms',920);q.text(500,250,'Tots, probably.','GochiHand',90,INK,'ms',920)
        q.text(500,400,'Napoleon Dynamite tonight','PermanentMarker',70,RED,'ms',920)
    p.slip(1240,2620,1000,520,-3,(250,250,240),note,5)
    p.hand(1240,3200,'vote for pedro',font='PermanentMarker',size=120,col=p.on(RED,TONER),rot=-4,seed=3,a='m',w=1600)
    return p.out('door-black' if low else 'door')
def liger(d,x,y,s):
    d.ellipse((x+s*.95,y+s*.05,x+s*1.35,y+s*.45),outline=255,width=10)
    for a in range(0,360,30):
        r=np.radians(a);cx,cy=x+s*1.15,y+s*.25;d.line((cx+np.cos(r)*s*.2,cy+np.sin(r)*s*.2,cx+np.cos(r)*s*.32,cy+np.sin(r)*s*.32),fill=255,width=10)
    d.rounded_rectangle((x,y+s*.3,x+s,y+s*.7),40,outline=255,width=10)
    for q in range(5):d.line((x+s*(.15+q*.16),y+s*.32,x+s*(.1+q*.16),y+s*.62),fill=255,width=10)
    for q in(.1,.3,.7,.9):d.line((x+s*q,y+s*.7,x+s*q,y+s*.95),fill=255,width=10)
    d.arc((x-s*.3,y+s*.1,x+s*.1,y+s*.5),120,260,fill=255,width=10)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (234,220,190),433,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def po(q):
        if not q.low:
            for i,c in enumerate((RED,MUST,BLUE)):q.draw(lambda d,i=i:d.rectangle((0,i*30,2100,i*30+22),fill=255),c)
        q.hand(1050,420,'VOTE FOR',font='PermanentMarker',size=260,col=q.on(RED,TONER),rot=-2,seed=1,a='m',w=1900)
        q.hand(1050,780,'PEDRO',font='PermanentMarker',size=380,col=q.on((40,80,150),TONER),rot=1.5,seed=2,a='m',w=1900)
        q.hand(1050,920,'for class president',font='GochiHand',size=110,col=INK,rot=-1,seed=3,a='m',w=1600)
        P=['he has a really sweet bike','only guy in school with a moustache','his cousins have a very nice car','he will make all your dreams come true, probably','nobody else is even trying this hard']
        for i,t in enumerate(P):q.hand(820,1150+i*150,'* '+t,font='GochiHand',size=82,col=INK,rot=(-1,1,-.5,.8,-1)[i],seed=10+i,w=1220)
        q.draw(lambda d:liger(d,260,1900,640),q.on(ORG,TONER))
        q.hand(720,2620,'a liger. vote pedro.',font='GochiHand',size=80,col=q.on(ORG,TONER),rot=-2,seed=20,a='m',w=800)
        for x,y,r in((1640,1980,90),(1900,2260,64),(1560,2440,76),(1960,2560,52)):q.draw(lambda d,x=x,y=y,r=r:star(d,x,y,r,5,.45,rot=.3),q.on(MUST,TONER))
        q.hand(1700,2640,'paid for by napoleon',font='GochiHand',size=60,col=PENCIL,rot=-1,seed=21,a='m',w=700)
    p.slip(1240,1660,2100,2980,-1.5,(252,250,244),po,19)
    p.photo(S('pedro'),(.0,.0,1,1),620,350,560,1500,-5,1.0,border=14,tapes=((0,-1,80),))
    p.photo(S('stage'),(.0,.0,1,1),760,428,1240,3120,2,1.0,border=14,tapes=((-.8,-1,-30),(.8,-1,30)))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(50,50,CW-50,F-50,(250,232,140),20)
    p.box(50,50,CW-50,F-50,p.on((180,140,40),TONER),4,20)
    if not p.low:p.block(50,50,CW-50,150,(40,80,150),20);p.block(50,110,CW-50,150,(40,80,150),0)
    p.text(90,128,'Preston High','DMSerifDisplay',62,p.on(CREAM,TONER),'ls',600)
    p.text(CW-90,128,'STUDENT ID','ArchivoBlack',40,p.on(MUST,TONER),'rs',400)
    p.photo(S(c['st']),c['crop'],250,280,250,330,0,c['g'],border=8,credit=False,tapes=())
    p.lines([(540,380,CW-100,380)],INK,3)
    p.text(540,440,c['n'].upper()+'. VALID 2004 TO 2005','ArchivoBlack',28,(40,80,150),'ls',540)
    p.text(540,480,'Lose this and you go to the back of the dinner line.','DMSerifDisplay',26,INK,'ls',540)
def back(p,k,c):
    p.text(60,115,'Your skills','PermanentMarker',64,RED,'ls',600);p.text(CW-60,115,c['n'],'ArchivoBlack',40,INK,'rs',500)
    p.lines([(60,145,CW-60,145)],INK,4)
    job(p,c,60,220,1060,50,'GochiHand');p.text(60,505,'Keep your job secret. Gosh.','GochiHand',36,(40,80,150),'ls',1060)
A=[('Zorse','striped, but rides like one'),('Wholphin','lives in the sea, both halves'),('Beefalo','a farm one and a prairie one'),('Geep','woolly and stubborn'),('Cama','two that spit'),('Tigon','the other way round from a liger'),('Leopon','spots and a mane'),('Jaglion','big cats, two continents'),('Mule','works hard, cannot be bred'),('Pizzly bear','one white, one brown'),('Zonkey','stripes and long ears'),('Dzo','a mountain one and a farm one')]
ANS='Zorse: zebra and horse. Wholphin: false killer whale and dolphin. Beefalo: cow and bison. Geep: goat and sheep. Cama: camel and llama. Tigon: tiger and lioness. Leopon: leopard and lion. Jaglion: jaguar and lion. Mule: donkey and horse. Pizzly bear: polar bear and grizzly. Zonkey: zebra and donkey. Dzo: yak and cow.'
def card(p,n):
    c1=(RED,(40,80,150))[n]
    p.draw(lambda d:liger(d,1240,120,240),p.on(ORG,TONER))
    p.text(90,230,'Ligers','PermanentMarker',180,c1,'ls',1100);p.text(90,310,'AND OTHER MIXES. FOR TWO','ArchivoBlack',42,INK,'ls',1100)
    p.para(90,390,'Every animal below is real, and each is two animals mixed. Take turns reading a name and a clue to your partner. Name both animals for a point. Then make up your own mix of two animals and draw it in the box. Your partner has to guess both.','GochiHand',50,1480,INK,1.3)
    y=830
    for i,(a,b) in enumerate(A):
        yy=y+(i%6)*92;x=90+(i//6)*740;p.text(x,yy,a,'ArchivoBlack',42,c1,'ls',300);p.text(x+300,yy,b,'GochiHand',40,INK,'ls',420)
    p.text(90,1450,'YOUR OWN MIX','ArchivoBlack',40,c1,'ls');p.box(90,1480,780,1830,INK,4);p.box(880,1480,1570,1830,INK,4)
    p.text(110,1810,'Name:','GochiHand',36,INK,'ls');p.text(900,1810,'Name:','GochiHand',36,INK,'ls')
    p.lines([(90,2050,1570,2050)],INK,4)
    p.text(90,2110,'TOTS FOR THE FOOD, OUT OF FIVE','ArchivoBlack',36,c1,'ls',900)
    for i in(0,1):
        for q in range(5):
            x=920+q*110;y=DISH['y'][i]-16
            if not p.low:p.draw(lambda d,x=x,y=y:d.rounded_rectangle((x-34,y-20,x+34,y+20),16,fill=255),MUST)
            p.draw(lambda d,x=x,y=y:d.rounded_rectangle((x-34,y-20,x+34,y+20),16,outline=255,width=4),p.on((170,120,30),TONER))
    L=wrap(ANS,'GochiHand',30,1480)
    for i,l in enumerate(L):p.text(GW-90,2010-i*40,l,'GochiHand',30,(120,120,120),'la',rot=180)
IST=['hall','field','stage','van','kitchen','tina'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['bring your skills','wear your moon boots','vote pedro','we have a time machine, sort of','bring your own tots','feed the llama']
def invite(k):
    p=Page(IW,IH,(120,170,206),490+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    p.block(100,90,980,1830,(252,250,240),2)
    p.text(540,250,'DINNER','PermanentMarker',140,RED,'ms',760);p.text(540,330,'and a film. by appointment','GochiHand',56,INK,'ms',760)
    p.photo(S(IST[k]),ICR[k],620,350,540,580,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12,tapes=((0,-1,90),))
    p.hand(540,910,INT[k],'GochiHand',60,BIRO,.5,k,720,'m')
    p.lines([(220,1200,860,1200)],INK,3)
    p.text(540,1260,'COMING AS '+CAST[k]['n'].upper(),'ArchivoBlack',32,RED,'ms',760)
    for y,s in((1380,'HOST'),(1490,'WHEN')):p.text(180,y,s,'ArchivoBlack',28,INK,'ls',140);p.lines([(320,y+16,880,y+16)],INK,3)
    for i in range(7):
        x=100+i*125.7;p.lines([(x,1580,x,1830)],(150,150,150),2)
        p.text(int(x+64),1705,'dinner tonight','GochiHand',30,INK,'mm',rot=90)
    p.lines([(100,1580,980,1580)],(150,150,150),2);return p
TABLE=(120,170,206);ORDER='tot|quesadilla|potato|steak|cake|shake'
META={'host':'the guy with the skills','door':('Door sign: locker 107','A Preston High locker door with a note taped on: dinner is inside, tots, probably. Napoleon Dynamite tonight. Vote for Pedro.'),'show':('The class election poster','A homemade Vote for Pedro poster: he has a really sweet bike, the only guy in school with a moustache, and a drawing of a liger'),'place':('Student ID place cards with a secret job','Six Preston High student ID cards with a photo on the front and a secret job on the back'),'game':('Ligers and other mixes','Guess the two animals in a zorse, a geep or a cama, then draw your own mix, then tots for the food'),'whole':'The Napoleon Dynamite kit laid out flat: a locker door sign, the Vote for Pedro poster, student ID place cards, a ligers card and a homemade flyer invite','inside':['A locker door sign','The class election poster','A student ID and a secret job for each guest','A ligers card for every two guests','A homemade flyer invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
