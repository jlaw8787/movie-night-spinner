"""Superbad (2007). Two best friends in their last weeks of high school spend one long night trying to get supplies to a party, with Fogell and two very relaxed police officers.
Showpiece: the party shopping list in a school notebook. Door: a party poster. Place: a school locker door. Game: hangman with party words and a cup tower. Invite: a note slipped into a locker."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Superbad (2007)";KEY='superbad-2007';PRE='su'
STILLS={
 'seth':(21,),
 'evan':(13,),
 'fogell':(21,),
 'jules':(8,),
 'michaels':(12,0.0,0.1,0.33,0.7),
 'slater':(12,0.63,0.0,0.97,0.62),
 'couch':(1,),
 'locksmith':(6,),
 'store':(18,0.33,0.0,1.0,1.0),
 'bus':(20,),
 'sleep':(19,),
 'party':(9,)
}
CREDIT="Superbad (2007), Columbia Pictures. Still via TMDB.";SHORT='Superbad (2007). Still via TMDB.'
INK=(30,26,24);ORANGE=(222,106,36);BROWN=(96,58,36);MUSTARD=(228,176,56);NAVY=(36,42,84);CUP=(204,36,40);CREAM=(250,244,228);STEEL=(110,132,150);PAPER=(252,252,246);RULE=(150,186,214)
S=lambda i:f'su-{i}'
CAST=[dict(n='Seth',st='seth',crop=(0.39,0.12,0.61,0.51),g=1.0,job='You have a plan for tonight and you will explain it to everyone, loudly. Insist the evening will be legendary. Panic quietly if it is not.'),
 dict(n='Evan',st='evan',crop=(0.34,0.03,0.68,0.63),g=1.0,job='You are the careful one. Worry about something small all through dinner. Apologise to the host for nothing at all.'),
 dict(n='Fogell',st='fogell',crop=(0.12,0.08,0.34,0.47),g=1.0,job='You have a new name tonight and you will not explain it. Introduce yourself with one name only. Be very confident about everything.'),
 dict(n='Jules',st='jules',crop=(0.25,0.02,0.53,0.52),g=1.0,job='You are throwing the party and you are calm about it. Ask who is bringing what. Thank everyone for coming, twice.'),
 dict(n='Officer Slater',st='slater',crop=(0.0,0.0,1,0.86),g=1.0,job='You take your job very seriously, mostly. Take a statement from someone at the table. Then offer them a lift.'),
 dict(n='Officer Michaels',st='michaels',crop=(0.0,0.0,1,0.86),g=1.0,job='You agree with everything Officer Slater says. Say you are just here to help. Ask the host if there is any more pizza.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=300,w=500,s=104)
GSTOCK=[CREAM,(244,242,236)]
DISH=dict(x=130,y=(855,955),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1240,w=640,s=104,f='felt',rot=-1,col=[36,42,84],a='m'),host=dict(x=380,y=1450,w=500,s=76),day=dict(x=380,y=1560,w=320,s=76),time=dict(x=790,y=1560,w=200,s=76))
def cup(p,x,y,s,col,fill=True,w=4):
    """a red party cup side on. x,y is the middle of its rim"""
    P=[(x-s*.42,y),(x+s*.42,y),(x+s*.32,y+s),(x-s*.32,y+s)]
    if fill and not p.low:p.draw(lambda d:d.polygon(P,fill=255),col,1.)
    p.draw(lambda d:[d.line(P+P[:1],fill=255,width=w),d.line((x-s*.4,y+s*.13,x+s*.4,y+s*.13),fill=255,width=max(2,w-1))],p.on(INK,TONER) if fill else col)
def door(low):
    p=Page(2480,3508,ORANGE,1401,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(120,120,2360,3388,CREAM,20)
    p.box(120,120,2360,3388,p.on(BROWN,TONER),10,20)
    for i,c in enumerate((ORANGE,MUSTARD,BROWN)):p.block(120,180+i*50,2360,215+i*50,c,0)
    p.text(1240,690,'PARTY','FugazOne',400,p.on(ORANGE,TONER),'ms',2000)
    p.text(1240,830,'TONIGHT. THIS HOUSE. EVERYONE IS COMING.','Oswald',86,BROWN,'ms',2000,wt=600)
    p.photo(S('couch'),(.0,.0,1,1),1800,1012,1240,1470,-1.5,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    R=['Snacks in the kitchen. Shoes at the door.','Everyone gets a red cup. Write your name on it.','Be cool. Be very cool.','A police car is not a taxi.']
    for i,t in enumerate(R):p.hand(1240,2220+i*190,t,'GochiHand',112,(NAVY,INK,CUP,NAVY)[i],(-1,.6,-.4,.8)[i],20+i,2000,'m')
    for i in range(7):cup(p,520+i*240,2960,130,CUP)
    p.text(1240,3260,'SUPERBAD TONIGHT, WITH DINNER','FugazOne',110,p.on(BROWN,TONER),'ms',2000)
    return p.out('door-black' if low else 'door')
LIST=[('The stuff for Jules\'s party. She gave us the money!!',NAVY,False),('Something for Becca. Evan is on it.',NAVY,False),('Fogell goes in. We wait outside. Easy.',NAVY,True),('Ice. A lot of ice.',NAVY,False),('Chips and dip. Good dip.',NAVY,False),('Get to the party. Be cool.',NAVY,False)]
def show(low):
    p=Page(2480,3508,(70,86,104),1403,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def page(q):
        q.lines([(0,y,2000,y) for y in range(380,2400,96)],q.on(RULE,(215,215,215)),3);q.lines([(230,0,230,2400)],q.on((220,120,120),(200,200,200)),3)
        for x in range(120,2000,150):q.draw(lambda d,x=x:d.ellipse((x-22,28,x+22,72),fill=255),q.on((70,86,104),(200,200,200)),1.)
        q.hand(270,250,'Jules\'s party. THE LIST','PermanentMarker',110,CUP,-1.5,1,1600)
        q.hand(1960,340,'do NOT lose this','GochiHand',64,INK,2,2,600,'r')
        y=556
        for i,(t,c,x) in enumerate(LIST):
            y+=0 if i==0 else (288 if LIST[i-1][2] else 192)
            q.box(270,y-62,330,y-2,INK,4,4)
            if i in(0,3,4):q.strike([(278,y-34),(296,y-10),(326,y-70)],BIRO,8)
            q.hand(370,y,t,'GochiHand',76,c,(-.6,.4,-.3,.5,-.4,.3)[i],10+i,1560)
            if x:
                w=width(t,'GochiHand',76)*1.02;q.strike([(360,y-24),(370+w/2,y-30),(380+w,y-20)],CUP,8)
                q.hand(400,y+92,'Fogell got a lift with the police instead??','GochiHand',62,CUP,-1,30,1500)
        y+=232
        q.hand(270,y,'Plan B: a different party first.','GochiHand',76,INK,-1,40,1600)
        q.hand(270,y+120,'Plan C: whatever happens, happens.','GochiHand',76,INK,.5,41,1600)
        q.hand(1700,y+300,'best night ever','PermanentMarker',70,CUP,-6,42,700,'m')
        for k in range(5):cup(q,330+k*120,y+300,80,CUP)
    p.slip(1150,1340,2000,2400,-1.5,PAPER,page,41)
    def notes(q):
        q.text(40,90,'OFFICERS\' NOTES','Oswald',58,NAVY,'ls',700,wt=700);q.lines([(40,120,760,120)],INK,3)
        for i,t in enumerate(('Took a statement from','one McLovin. Very cool guy.','Gave him a lift.','Hung out for a bit.','Cruiser: some damage.')):q.hand(40,210+i*88,t,'ReenieBeanie',72,BIRO,-.5,60+i,720)
    p.slip(1960,2900,800,700,5,(246,240,206),notes,43)
    p.photo(S('locksmith'),(.0,.0,1,1),720,405,540,2870,-4,1.0,border=14,tapes=((0,-1,90),))
    p.photo(S('store'),(.0,.0,1,1),720,405,1180,3160,3,1.0,border=14,tapes=((-.8,-1,70),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(30,30,CW-30,F-30,STEEL,10)
    p.box(30,30,CW-30,F-30,p.on((70,86,104),TONER),5,10);p.box(56,56,CW-56,F-56,p.on((140,160,178),TONER),3,8)
    for i in range(6):
        y=80+i*22;
        if not p.low:p.block(600,y,1060,y+10,(60,74,90),5)
        else:p.box(600,y,1060,y+10,TONER,2,5)
    p.photo(S(c['st']),c['crop'],330,330,290,290,-3+k%3*2,c['g'],border=10,credit=False,tapes=((0,-1,(80,95,85,100,88,92)[k]),))
    p.block(530,210,1100,370,(250,248,238),4)
    p.box(530,210,1100,370,p.on((200,196,180),TONER),2,4)
    if not p.low:p.draw(lambda d:d.ellipse((1020,405,1100,485),fill=255),(40,40,44),1.)
    p.draw(lambda d:d.ellipse((1020,405,1100,485),outline=255,width=4),p.on((200,200,206),TONER))
    p.lines([(1060,412,1060,430)],p.on(WHITE,TONER),4)
    p.text(540,430,c['n'].upper(),'FugazOne',40,p.on(CREAM,TONER),'ls',440)
    p.text(540,480,'LOCKER '+str(214+k),'Oswald',32,p.on(MUSTARD,TONER),'ls',440,wt=600)
def back(p,k,c):
    p.text(60,120,'Your secret, tonight only','FugazOne',56,ORANGE,'ls',700);p.text(CW-60,115,c['n'],'Oswald',38,NAVY,'rs',360,wt=600)
    p.lines([(60,150,CW-60,150)],INK,4)
    job(p,c,60,228,1060,48,'PatrickHand');p.text(60,505,'Keep it quiet. Be cool.','PatrickHand',34,ORANGE,'ls',1060)
WORDS=[['SLEEPOVER','DANCE FLOOR','POLICE CAR','BEST FRIENDS','GRADUATION','SHOPPING LIST'],['HOUSE PARTY','HOME ECONOMICS','CORNER STORE','LOCKER ROOM','SCHOOL BUS','LAST DAY OF SCHOOL']]
def card(p,n):
    c1=(ORANGE,NAVY)[n]
    for i,c in enumerate((ORANGE,MUSTARD,BROWN)):p.block(0,40+i*34,GW,64+i*34,c,0,.95,0)
    p.text(90,330,'HANGMAN','FugazOne',200,c1,'ls',1480);p.text(1570,330,'party words','GochiHand',90,CUP,'rs',600)
    p.para(90,420,'For two. Pick a word from your list and draw a dash for each letter. Your partner guesses letters. Each wrong guess, colour in one cup. Ten cups and the tower is done: the word wins. Guess the word first and you win the round. Take turns.','PatrickHand',48,1480,INK,1.22)
    p.box(90,700,1570,1000,INK,4,10)
    p.text(130,770,'RED CUPS FOR THE FOOD. FILL IN ONE TO FIVE','Oswald',40,c1,'ls',1400,wt=600)
    for i in(0,1):
        for q in range(5):cup(p,820+q*160,DISH['y'][i]-58,70,INK,False,4)
    for r in range(3):
        y0=1060+r*320
        for row in range(4):
            for j in range(4-row):cup(p,150+row*38+j*76,y0+235-row*60,54,INK,False,3)
        p.text(560,y0+60,'ROUND '+str(r+1),'Oswald',44,c1,'ls',300,wt=700);p.text(1570,y0+60,'WORD','Oswald',30,(150,150,150),'rs',200,wt=600)
        p.lines([(560,y0+130,1570,y0+130)],(170,170,170),3)
        for a in range(26):p.text(600+(a%13)*76,y0+178+(a//13)*62,chr(65+a),'Oswald',46,INK,'ma',wt=500)
        p.lines([(90,y0+308,1570,y0+308)],(200,200,200),2)
    y=2090;p.text(90,y,'YOUR WORDS. KEEP THEM COVERED','Oswald',38,c1,'ls',900,wt=700)
    for i,w in enumerate(WORDS[n]):p.text(90+(i%3)*500,y+68+(i//3)*58,w,'PatrickHand',44,INK,'ls',470)
    p.text(90,2330,'Most rounds won picks the film. Be cool about it.','PatrickHand',42,c1,'ls',1480)
IST=['couch','locksmith','store','bus','sleep','party'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.06,1,.94),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.1,1.0,1.0,1.05,1.15,1.1]
INT=['bring snacks','we will wait outside','be cool','meet us at the bus stop','sleepovers allowed','it will be legendary']
def invite(k):
    p=Page(IW,IH,STEEL,1430+k,tex='Paper001',amt=.25);p.CREDIT=SHORT
    for i in range(5):
        y=60+i*34;
        if not p.low:p.block(220,y,860,y+14,(70,86,104),7)
    note=[(70,250),(1010,232),(1022,1860),(84,1874)]
    p.draw(lambda d:d.polygon([(x+8,y+10) for x,y in note],fill=255),(60,70,84),.35)
    p.draw(lambda d:d.polygon(note,fill=255),PAPER,1.)
    p.lines([(70,y,1015,y-2) for y in range(420,1860,62)],RULE,2);p.lines([(190,240,190,1870)],(222,130,130),3)
    p.hand(220,380,'You are invited!!','PermanentMarker',96,CUP,-2,1,780)
    p.hand(230,476,'Party at mine. Everyone is coming.','GochiHand',56,NAVY,-.5,2,760)
    p.photo(S(IST[k]),ICR[k],600,338,580,800,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12,tapes=((-.85,-1,-30),(.85,-1,30)))
    p.hand(230,1050,'Dinner and a film. Bring your appetite.','GochiHand',54,NAVY,-.4,3,780)
    p.hand(560,1130,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,720,'m')
    p.lines([(230,1262,860,1262)],INK,3)
    p.hand(230,1340,'you are coming as '+CAST[k]['n'],'GochiHand',52,CUP,-.5,5,780)
    for y,s in((1450,'host'),(1560,'when')):p.hand(230,y,s,'GochiHand',48,INK,0,7,120);p.lines([(370,y+16,890,y+16)],INK,3)
    p.hand(230,1700,'bring a red cup. write your name on it','GochiHand',50,NAVY,-.5,9,780)
    for i in range(3):cup(p,700+i*90,1760,70,CUP)
    return p
TABLE=(70,86,104);ORDER='pizza|float|dip|doughnut|brownie|burrito|snack'
META={'host':'the one with the plan','door':('Door sign: party tonight','A party poster for the door: snacks in the kitchen, everyone gets a red cup, be cool, and a police car is not a taxi. Superbad tonight.'),'show':('The party shopping list','Seth\'s list for Jules\'s party in a school notebook, with plan B, plan C and the officers\' notes on the night'),'place':('Locker door place cards with a secret job','Six school locker doors with a photo taped inside and a secret job on the back'),'game':('Hangman, party words','Hangman with party words and a tower of ten cups, then red cups for the food'),'whole':'The Superbad kit laid out flat: the party poster, the party shopping list, locker door place cards, a hangman card and a note in a locker invite','inside':['A party poster for the door','The party shopping list','A locker door and a secret job for each guest','A hangman card for every two guests','A note in a locker invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
