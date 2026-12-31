"""Police Academy (1984). A city lowers its entry rules and a bunch of misfits sign up for police training, to the horror of their instructors.
Showpiece: the mess hall menu board. Door: academy sign in for new recruits. Place: cadet name badges. Game: sound check, make the noise and the table guesses. Invite: an acceptance letter."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Police Academy (1984)";KEY='police-academy-1984';PRE='pa'
STILLS={
 'mahoney':(17,),
 'lassard':(20,),
 'harris':(11,),
 'karen':(19,),
 'cadets':(0,),
 'parade':(18,)
}
CREDIT="Police Academy (1984), Warner Bros. Still via TMDB.";SHORT='Police Academy (1984). Still via TMDB.'
INK=(20,24,34);BLUE=(30,50,110);LIGHT=(110,170,220);CREAM=(246,244,236);RED=(190,36,40);GOLD=(214,168,60)
S=lambda i:f'pa-{i}'
CAST=[dict(n='Mahoney',st='mahoney',crop=(0.1,0.0,0.55,1.0),g=1.05,job='You love a harmless prank. Pull one tiny, kind prank on the host tonight, then own up.'),
 dict(n='Commandant Lassard',st='lassard',crop=(0.12,0.1,0.48,0.85),g=1.05,job='You are kind but not paying attention. Give a little speech welcoming everyone, and get one name wrong.'),
 dict(n='Lieutenant Harris',st='harris',crop=(0.05,0.0,0.6,1.0),g=1.05,job='You love rules. Inspect everyone\'s plate tonight and award a point for the cleanest one.'),
 dict(n='Karen Thompson',st='karen',crop=(0.3,0.0,0.75,1.0),g=1.05,job='You are here to prove yourself. Take on the hardest job at the table tonight and nail it.'),
 dict(n='The Cadets',st='cadets',crop=(0.05,0.0,0.95,1.0),g=1.05,job='You are a team. Get everyone at the table to raise a glass together, at the same time.'),
 dict(n='The Parade Ground',st='parade',crop=(0.05,0.0,0.95,1.0),g=1.05,job='You keep everyone in line. Organise the queue for seconds, nice and tidy.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(240,240,232)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[20,24,34]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def whistle(p,x,y,s=1.):
    """a whistle, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-12*s,x+6*s,y+16*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.rectangle((x-4*s,y-12*s,x+24*s,y-2*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-12*s,y-2*s,x-4*s,y+6*s),outline=255,width=2),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,232,236),3001,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,BLUE,10);p.box(150,190,2330,1010,p.on(GOLD,TONER),6,8)
    p.text(1240,440,'POLICE ACADEMY','Bevan',210,p.on(CREAM,TONER),'ms',2000)
    p.text(1240,680,'NEW RECRUITS SIGN IN HERE','Oswald',110,p.on(GOLD,TONER),'ms',2000,wt=600)
    p.text(1240,880,'ALL SHAPES, ALL SIZES, ALL WELCOME','Oswald',80,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.photo(S('cadets'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'TONIGHT\'S DRILL: DINNER','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Uniforms optional. Manners required.','The mess hall opens at the whistle.','Police Academy tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,242,240),3003,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,420,BLUE,0)
    p.text(1240,290,'MESS HALL','Bevan',180,p.on(CREAM,TONER),'ms',2200)
    p.text(1240,540,'TODAY\'S RATIONS. EAT UP, CADETS','Oswald',80,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('parade'),(.0,0,1,1),1060,600,1240,1020,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('0600','Cornbread'),('0700','Chicken noodle soup'),('1200','Meatloaf'),('1800','Chicken parmigiana'),('2000','Graduation cake'),('ALL DAY','Blue lemonade')]
    for i,(a,b) in enumerate(L):
        y=1500+i*150;p.text(280,y,a,'CourierPrime-Bold',70,p.on(BLUE,TONER),'ls',420);p.text(760,y,b,'BarlowCondensed-Medium',86,INK,'ls',1450)
        p.lines([(280,y+30,2200,y+30)],(214,216,214),2)
    p.text(1240,2500,'SECONDS ONLY AFTER INSPECTION','Oswald',80,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2740,'Lights out after the film. No pranks. Probably.',font='GochiHand',size=86,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):whistle(p,560+i*270,3120,2.6)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(212,226,242),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'CADET','Oswald',34,p.on(BLUE,TONER),'ls',600,wt=600);p.text(CW-70,110,'SQUAD '+'ABCDEF'[k],'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'FIRST WEEK. PLEASE BE PATIENT','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,BLUE,0)
    p.text(60,86,'Orders from the commandant','BarlowCondensed-Bold',46,p.on(GOLD,TONER),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',36,p.on(CREAM,TONER),'rs',380)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Top secret. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
SND=['A helicopter','A dripping tap','A car that will not start','A kettle boiling','A dog that wants a walk','Popcorn popping','A busy fax machine','A squeaky door','A motorbike','A goose','A washing machine','Rain on a tin roof']
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Sound check','Bevan',140,c1,'ls',1480)
    p.text(90,360,'MOUTH NOISES ONLY. NO WORDS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Secretly pick a sound from the list, then make it with your mouth, no words and no actions. First to guess it scores a point, and so do you. If nobody gets it in thirty seconds, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,780,'SOUNDS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(SND):
        x=110+(i%2)*740;y=860+(i//2)*85
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'WHISTLES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):whistle(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points gets kitchen duty.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['mahoney','lassard','harris','karen','cadets','parade'];ICR=[(0,0,.6,1),(.05,0,.6,1),(0,0,.7,1),(.2,0,.85,1),(0,0,1,1),(0,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(246,244,236),3040+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,BLUE,0)
    p.text(540,130,'YOU\'RE ACCEPTED','Bevan',70,CREAM,'ms',960)
    p.text(80,320,'INTAKE '+str(84+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'REPORT FOR DINNER','CourierPrime-Bold',34,RED,'rs',480)
    p.text(80,450,'CADET','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'TRAINING','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in your squad: '+CAST[k]['n'],'BarlowCondensed-Medium',42,BLUE,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Police Academy, with dinner. Welcome, cadet.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(30,40,70);ORDER="cornbread|soup|meatloaf|chicken parmigiana|cake|lemonade"
META={'host':'the commandant who runs the academy','door':('Door sign: academy sign in','A navy Police Academy sign, new recruits sign in here, with the cadets from the film. Police Academy tonight.'),'show':('The mess hall menu board','A mess hall menu with the night\'s dishes on a cadet\'s timetable, from 0600 cornbread to graduation cake'),'place':('Cadet badge place cards','Six cadet badges with the photo and a squad letter, and orders from the commandant on the back'),'game':('Sound check','Make a sound with your mouth only and the table races to guess it, then whistles for the food'),'whole':'The Police Academy kit laid out flat: an academy door sign, the mess hall menu, cadet badge place cards, a sound check game card and an acceptance letter invite','inside':['An academy sign for the door','The mess hall menu board','A cadet badge and a secret job for each guest','A sound check card for the table',"An acceptance letter for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
