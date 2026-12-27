"""Ferris Bueller's Day Off (1986). Nobody is sick. Everybody is late back.
Showpiece: the attendance printout. Door: save me a seat. Place: hall passes. Game: write your own excuse. Invite: a note from your mother."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Ferris Bueller's Day Off (1986)";KEY='ferris-bueller-s-day-off-1986';PRE='ferris'
STILLS={
 'tower':(17,),
 'jump':(37,),
 'dog':(79,),
 'car':(24, 0, 0, 0.54, 1),
 'jersey':(10, 0.53, 0.53, 0.95, 1),
 'fringe':(15, 0, 0.61, 0.35, 1),
 'float':(27, 0.25, 0.33, 0.85, 1),
 'howe':(60, 0, 0.36, 0.5, 0.91),
 'screen':(92, 0.32, 0, 0.88, 1),
 'city':(63, 0.2, 0, 0.76, 1),
 'vest':(25, 0.32, 0.44, 0.82, 1)
}
CREDIT="Ferris Bueller's Day Off (1986), Paramount Pictures. Still via TMDB.";SHORT="Ferris Bueller's Day Off (1986). Still via TMDB."
INK=(30,30,36);RD=(204,36,36);SKY=(94,160,212);YE=(250,208,70);PINK=(246,196,196);BARG=(216,236,214);BLUE=(30,66,130);PAPER=(252,250,242)
S=lambda i:f'ferris-{i}'
CAST=[dict(n='Ferris',st='vest',crop=(.1,.0,.85,1),g=1.05,job='You are extremely unwell. Cough whenever anyone looks at you. Have the best night of anybody here.'),
 dict(n='Cameron',st='jersey',crop=(.0,.0,1,1),g=1.0,job='You did not want to come. Stare at one thing on the wall until somebody asks. Loosen up by dessert.'),
 dict(n='Sloane',st='fringe',crop=(.0,.0,1,1),g=1.0,job='Your lift is outside. Leave the table looking terribly sad, then come straight back in and carry on.'),
 dict(n='Ed Rooney',st='dog',crop=(.12,.0,.8,1),g=1.7,job='You know they are up to something. Peer around corners. Check on one person all night. Get it wrong.'),
 dict(n='The Ferrari',st='car',crop=(.0,.2,1,1),g=1.05,job='Nobody is allowed to touch you. Remind them. If somebody does, count your miles out loud.'),
 dict(n='The Garage Attendants',st='jump',crop=(.1,.0,.9,1),g=1.05,job='You are a professional. Offer to look after something valuable. Come back with it a little warmer.')]
stock=lambda k:(PINK,YE,(190,220,240),BARG,(250,214,170),(224,210,238))[k]
NAME=dict(x=64,y=286,w=560,s=132)
GSTOCK=[PAPER,(255,248,214)]
DISH=dict(x=230,y=(1886,1992),w=560,s=46)
FIELDS=dict(guest=dict(x=430,y=850,w=560,s=130,f='bob',rot=.4,col=[26,48,142]),day=dict(x=400,y=1010,w=360,s=108,col=[26,48,142]),time=dict(x=800,y=1010,w=200,s=112,col=[26,48,142]),host=dict(x=560,y=1570,w=440,s=120,col=[26,48,142]))
def door(low):
    p=Page(2480,3508,YE,81,low);p.CREDIT=CREDIT;p.bleed(S('tower'),(.12,.0,.98,1),0,0,2480,1650,1.0);p.lines([(0,1654,2480,1654)],INK,14)
    p.text(1240,2010,'GONE FOR THE DAY','AlfaSlabOne',300,INK,'ms',2240);p.text(1240,2230,'BACK FOR DINNER','AlfaSlabOne',300,RD,'ms',2240)
    p.lines([(120,2310,2360,2310)],INK,8)
    for i,t in enumerate(('He is very sick. You can come in if you brought something.','If this is the school, he is asleep. Listen, that is him.','If this is the florist, leave it with the others.')):p.text(1240,2450+i*130,t,'Graduate',84,INK,'ms',2200)
    p.lines([(120,2780,2360,2780)],INK,8);p.text(1240,2950,"FERRIS BUELLER'S DAY OFF TONIGHT, WITH DINNER",'AlfaSlabOne',110,INK,'ms',2240)
    p.hand(1240,3180,'nine times.',size=190,col=BLUE,rot=-2,seed=2,a='m');p.hand(1240,3360,'please do not ring the bell, it barks',size=140,col=BLUE,rot=1,seed=5,a='m',w=2000);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,244),83,low);p.CREDIT=CREDIT
    if not low:
        for i in range(0,3508//176+1,2):p.block(150,i*176,2330,i*176+176,BARG,low=0,op=.9)
    p.draw(lambda d:[d.ellipse((x-22,y-22,x+22,y+22),outline=255,width=4) for x in(74,2406) for y in range(44,3508,88)],(120,120,120));p.lines([(150,0,150,3508),(2330,0,2330,3508)],(150,150,150),3)
    t=lambda x,y,s,z=92,a='ls',w=None,c=INK:p.text(x,y,s,'VT323',z,c,a,w)
    t(210,150,'STUDENT ATTENDANCE RECORD',150);t(210,240,'NAME: BUELLER, FERRIS     GRADE: 12     SEMESTER: 2',84,w=2060);t(210,320,'-'*66,84,w=2060)
    for x,s in((210,'DATE'),(560,'STATUS'),(960,'REASON GIVEN'),(1890,'NOTE FROM')):t(x,410,s,92)
    R=[('ABSENT','sick','mother'),('ABSENT','sick again','mother'),('ABSENT','funeral. a second funeral','mother'),('ABSENT','clammy hands','mother'),('ABSENT','car trouble. does not have a car','father'),('ABSENT','the lead in a parade','nobody'),('ABSENT','lunch ran over','a restaurant'),('ABSENT','sick, but tanned','mother'),('ABSENT','museum','nobody')]
    for i,(a,b,c) in enumerate(R):y=530+i*122;t(210,y,f'DAY {i+1}',100);t(560,y,a,100,c=RD);t(960,y,b,100,w=890);t(1890,y,c,100,w=430)
    t(210,1610,'-'*66,84,w=2060);t(210,1720,'TOTAL DAYS ABSENT:',130);p.text(1230,1740,'9','VT323',260,RD,'ls')
    p.strike([(1290+130*np.cos(a),1670+110*np.sin(a)) for a in np.linspace(-2.2,4.7,34)],RD,13);p.hand(1500,1690,'NINE TIMES. E.R.',size=170,col=RD,rot=4,seed=3,w=780)
    t(210,1880,'* RECORD UPDATED JUST NOW',92);t(210,1990,'TOTAL DAYS ABSENT:',130);p.text(1230,2010,'2','VT323',260,INK,'ls');p.hand(1500,1980,'this said nine a minute ago',size=130,col=RD,rot=2,seed=6,w=780)
    p.photo(S('screen'),(.0,.05,1,1),700,640,590,2460,-2.4,1.05,border=34,tapes=((0,-1,88),));p.photo(S('howe'),(.0,.0,1,1),1000,620,1660,2470,1.8,1.35,border=34,tapes=((-.95,-.95,42),(.95,-.95,-42)))
    p.hand(1200,2920,'one of these three is Cameron',size=120,rot=1,seed=8,w=1100)
    y=3080;t(210,y,'ALSO MISSING TODAY:  PETERSON, S.   FRYE, C.   ONE FERRARI',96,w=2060);t(210,y+110,'LUNCH: TABLE FOR THREE UNDER FROMAN',96,w=2060);t(210,y+220,'LIFE MOVES PRETTY FAST. DINNER DOES NOT. PLEASE SIT DOWN',96,w=2060);return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.text(60,92,'HALL PASS','AlfaSlabOne',84,INK,'ls');p.text(62,136,'THE HOLDER IS EXCUSED FROM EVERYTHING','Graduate',30,RD,'ls',560);p.lines([(60,318,640,318)],INK,5)
    p.text(60,380,'SEEN TODAY AS','Graduate',30,INK,'ls');p.text(60,470,c['n'],'AlfaSlabOne',80,RD,'ls',580)
    p.photo(S(c['st']),c['crop'],400,370,915,268,(3,-2.6,2.4,-3,2.6,-2.2)[k],c['g'],border=24)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,6);p.text(64,122,"Tonight you're",'Graduate',46,INK,'ls');p.text(CW-64,124,c['n'],'AlfaSlabOne',76,RD,'rs',620);job(p,c,64,166,1052,52);p.text(64,492,'If the principal asks, you never got this.','Graduate',34,BLUE,'ls')
def blank(p,L,x,y,w,size=54,lead=112):
    """a note with gaps. _word_ is a gap with what goes in it printed underneath"""
    f='SpecialElite';xx=x
    for t in L.split():
        if t.startswith('_'):
            s=t.strip('_.,').replace('~',' ');W=max(300,width(s,'Oswald',30,500)+40);end='.' if t.endswith('.') else ',' if t.endswith(',') else ''
            if xx+W>x+w:xx=x;y+=lead
            p.lines([(xx,y+6,xx+W,y+6)],INK,4);p.text(xx+W/2,y+42,s,'Oswald',30,RD,'ms',wt=500)
            if end:p.text(xx+W+4,y,end,f,size,INK,'ls')
            xx+=W+(48 if end else 30)
        else:
            W=width(t,f,size)
            if xx+W>x+w:xx=x;y+=lead
            p.text(xx,y,t,f,size,INK,'ls');xx+=W+24
    return y
def card(p,n):
    c1=(BLUE,RD)[n]
    p.lines([(180,0,180,GH)],(222,110,110),5)
    if not p.low:p.lines([(0,y,GW,y) for y in range(330,GH,112)],(176,204,226),3)
    p.draw(lambda d:[d.ellipse((60,y,124,y+64),outline=255,width=5) for y in(260,1150,2040)],(130,130,130))
    p.text(230,190,'Write your excuse','AlfaSlabOne',150,c1,'ls',1340);p.text(230,266,'Fill the gaps before the film. Tell nobody. Read them out after, straight face.','CourierPrime-Regular',40,INK,'ls',1340)
    y=blank(p,'To the principal, Please excuse _your~name_ from everything today. They woke up with a very bad case of _something~in~the~fridge_ and cannot feel their _body~part_. The doctor, who is also a _job_, says the only cure is a fast _vehicle_, a day in _city_ and a large _tonight\'s~dinner_. Do not ring the house. If you do, a _animal_ will answer. They were NOT seen at the _place_ singing _song_ on top of a _thing~with~wheels_. That was somebody else. They will be back on _day~of~the~week_, or whenever it stops being fun. Yours, _a~parent\'s~name_.',230,420,1330)
    p.lines([(230,1726,1560,1726)],INK,6);p.text(230,1784,'Laughs win. Best excuse picks the next film. Worst one washes up, and that is final.','Oswald',44,c1,'ls',1340,500)
    for i in(0,1):
        for q in range(5):
            x=880+q*160;yy=DISH['y'][i]-16;p.box(x-50,yy-40,x+50,yy+40,INK,5,8);p.text(x,yy+2,('F','D','C','B','A')[q],'AlfaSlabOne',58,INK,'mm')
    p.text(230,2096,'THE FOOD, GRADED','Graduate',46,INK,'ls')
    p.text(230,2200,'It is over. You can stop reading.','SpecialElite',62,INK,'ls');p.text(230,2290,'Go home.','SpecialElite',62,INK,'ls')
IST=['tower','howe','float','city','car','jump'];ICR=[(.12,.0,.98,1),(.0,.05,1,.95),(.0,.0,1,1),(.0,.2,1,.85),(.0,.25,1,1),(.0,.0,1,1)];IG=[1.,1.35,1.05,1.15,1.05,1.05]
INT=['bring a clarinet','bring a jumper, you run cold','sunglasses, please','do not wear good shoes','keep off the kerb','full tank, both ways']
def invite(k):
    p=Page(IW,IH,(255,250,226),130+k);p.CREDIT=SHORT;p.lines([(0,y,IW,y) for y in range(740,1920,80)],(176,204,226),3);p.lines([(130,560,130,IH)],(222,110,110),4)
    p.photo(S(IST[k]),ICR[k],900,470,540,300,(1.4,-1.2,1,-1.5,1.2,-1)[k],IG[k],border=26,tapes=((0,-1,90),))
    g=dict(size=88,col=BLUE);h=lambda x,y,t,**q:p.hand(x,y,t,rot=.4,seed=int(y),**{**g,**q})
    p.text(170,680,'To whom it may concern','AlfaSlabOne',62,INK,'ls',830)
    h(170,850,'Please let',w=240);h(170,1010,'out on');p.lines([(420,872,1000,872),(390,1032,1000,1032)],BLUE,3)
    h(170,1140,'They have a dinner and a film to get to',w=850);h(170,1230,'and it cannot be moved.',w=600)
    h(170,1390,'They are not faking it. Feel their hands.',w=850);h(170,1570,'Yours, a parent,',w=370);p.lines([(550,1592,1000,1592)],BLUE,3)
    p.text(170,1690,'PS THEY ARE COMING AS','Graduate',38,INK,'ls');p.text(170,1784,CAST[k]['n'],'AlfaSlabOne',84,RD,'ls',840);p.hand(170,1874,INT[k],'WaitingfortheSunrise',62,PENCIL,.5,k,800);return p
TABLE=(94,140,172);ORDER='steak frites|sausages|deep dish|pretzel'
META={'host':'a parent, honestly','door':('Door sign: gone for the day','Gone for the day, back for dinner. He is very sick. Ferris Bueller tonight.'),'show':('The attendance printout','A school computer printout with nine absences on it, then two, two photos and some angry red pen'),'place':('Hall pass place cards with a secret job','Six hall passes to cut and fold, a photo on the front and a secret job on the back'),'game':('Write your own excuse','A sick note with gaps to fill in and read out, then grades for the food'),'whole':'The Ferris Bueller kit laid out flat: the gone for the day sign, the attendance printout, hall passes, a sick note to fill in and a phone invite','inside':['A gone for the day sign, back for dinner','The attendance printout. Nine times','A hall pass and a secret job for each guest','A sick note each to fill in and read out','A note from a parent for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
