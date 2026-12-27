"""Alien (1979). Seven crew, one cat, and a dinner nobody finishes.
Showpiece: the ship's crew meal roster. Door: the galley on C deck. Place: hypersleep pod labels. Game: last one standing, with a folded answer strip. Invite: a signal received."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Alien (1979)';KEY='alien-1979';PRE='alien'
STILLS={
 'ripley':(136,),
 'dallas':(153,),
 'parker':(134,),
 'brett':(126,),
 'jones':(26,),
 'mother':(61,),
 'dinner':(128,),
 'table':(117,),
 'title':(101,),
 'xeno':(12,),
 'tall':(4,),
 'headset':(95,)
}
CREDIT='Alien (1979), 20th Century Fox. Still via TMDB.';SHORT='Alien (1979). Still via TMDB.'
INK=(22,26,28);AMB=(222,146,40);PLAS=(234,232,224);GREY=(150,154,150);RD=(180,40,36);TEAL=(40,96,96)
S=lambda i:f'alien-{i}'
CAST=[dict(n='Ripley',st='ripley',crop=(0.2,0.0,0.8,1),g=1.05,pod=4,job='You follow the rules. Refuse to open one door tonight until the rules say so. Make sure the cat gets home.'),
 dict(n='Dallas',st='dallas',crop=(0.2,0.0,0.8,1),g=1.1,pod=1,job='You are the captain and you would rather not be. Ask Mother one question out loud. Go first into anything dark.'),
 dict(n='Parker',st='parker',crop=(0.15,0.0,0.85,1),g=1.15,pod=6,job='You want full shares or you are not lifting a finger. Bring up money at every course. Then help anyway.'),
 dict(n='Brett',st='brett',crop=(0.35,0.0,0.95,1),g=1.15,pod=7,job='Agree with Parker. Say right at the end of every sentence he says. Go looking for the cat on your own. Do not.'),
 dict(n='Jones',st='jones',crop=(0.12,0.0,0.88,1),g=1.1,pod=8,job='You are the cat. Hiss at one thing nobody else can see. Survive the night, whatever happens to the others.'),
 dict(n='Mother',st='mother',crop=(0.28,0.25,0.72,0.92),g=1.15,pod=0,job='You run the ship. Answer every question with a question. Keep one order secret from the whole table.')]
stock=lambda k:PLAS
NAME=dict(x=56,y=400,w=560,s=118)
GSTOCK=[PLAS,(226,226,218)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=310,y=860,w=690,s=118,f='felt',rot=.4,col=[240,236,226]),host=dict(x=310,y=1560,w=690,s=96,col=[240,200,120]),day=dict(x=310,y=1680,w=400,s=96,col=[240,200,120]),time=dict(x=790,y=1680,w=220,s=96,col=[240,200,120]))
def door(low):
    p=Page(2480,3508,(226,224,216),151,low);p.CREDIT=CREDIT
    p.block(0,0,2480,360,INK,low=6);p.text(170,250,'DECK C','Michroma',170,p.on(PLAS),'ls',1200);p.text(2310,250,'GALLEY','Michroma',170,p.on(AMB),'rs',1200)
    p.bleed(S('dinner'),(.0,.0,1,1),0,360,2480,1400,1.15)
    p.text(1240,2000,'CREW ONLY','Michroma',230,INK,'ms',2300);p.lines([(160,2080,2320,2080)],INK,8)
    for i,(a,b) in enumerate((('MEAL','served after hypersleep'),('SEATING','nobody leaves the table'),('CAT','is fine, let him in'),('VENTS','do not go in the vents'))):y=2240+i*150;p.text(170,y,a,'Michroma',76,INK,'ls');p.text(2310,y,b,'BarlowCondensed-Bold',90,RD if i==3 else INK,'rs',1450);p.lines([(170,y+40,2310,y+40)],GREY,4)
    p.text(1240,2950,'ALIEN TONIGHT, WITH DINNER','Michroma',100,INK,'ms',2240)
    p.hand(1240,3260,'whoever cooks, leave Kane\'s plate alone',size=140,col=BIRO,rot=-1.5,seed=4,a='m',w=2100);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(236,236,228),153,low,folds=(1754,));p.CREDIT=CREDIT;t=lambda x,y,s,z=46,c=INK,a='ls',w=None,f='ShareTechMono':p.text(x,y,s,f,z,c,a,w)
    p.text(140,240,'CREW MEAL ROSTER','Michroma',110,INK,'ls',1700);t(140,320,'COMMERCIAL TOWING VEHICLE, CREW: SEVEN, PLUS CAT',44);t(2340,240,'GALLEY',60,AMB,'rs',f='Michroma')
    p.lines([(120,360,2360,360)],INK,6)
    D=['SHIFT','COOK','WASHES UP','MEAL','NOTES'];X=[140,360,720,1080,1520]
    for x,s in zip(X,D):t(x,450,s,44,TEAL)
    p.lines([(120,480,2360,480)],INK,3)
    R=[('1','Dallas','Kane','Coffee, black','Captain. Would rather not.'),('2','Kane','Lambert','Big breakfast','First up. Very hungry.'),('3','Ripley','Ash','Cereal, again','Checks the rules first.'),
       ('4','Parker','Brett','Only if paid','Will cook for full shares.'),('5','Brett','Parker','See above','Right.'),('6','Lambert','Ripley','Tray dinner','Wants to go home. Fair.'),
       ('7','Ash','Dallas','Milk','Never seems to eat. Hm.'),('8','Jones','nobody','A mouse','Mouse duty. Very good at it.')]
    for i,r in enumerate(R):
        y=580+i*150
        if not low and i%2==0:p.block(120,y-60,2360,y+60,(222,224,214),low=0)
        for x,s,w in zip(X,r,(200,340,340,420,820)):t(x,y,s,48,w=w)
    p.lines([(120,1800,2360,1800)],INK,3)
    p.strike([(350,716),(1060,716)],RD,7);p.hand(1500,800,'Kane is off the roster. Do not ask.',size=80,col=RD,rot=-2,seed=3,w=840)
    p.photo(S('table'),(.0,.0,1,1),820,520,620,2240,-3,1.0,border=30,tapes=((0,-1,90),));p.photo(S('mother'),(.15,.1,.85,.95),620,440,1580,2160,2.5,1.15,border=30,tapes=((0,-1,90),))
    p.block(120,2620,2360,3200,INK,low=6);q=p.on(AMB)
    for i,s in enumerate(('ASK MOTHER FOR TONIGHT\'S MENU','> UNABLE TO CLARIFY','> SPECIAL ORDER 937: SCIENCE OFFICER EYES ONLY','> PRIORITY ONE: DESSERT. ALL OTHER CONSIDERATIONS SECONDARY')):t(180,2730+i*120,s,56,q,w=2120)
    p.hand(1240,3380,'Parker: we want full shares for doing the dishes too',size=100,col=BIRO,rot=-1,seed=7,a='m',w=2100);return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(24,24,CW-24,F-24,GREY,5,30);p.text(56,104,'HYPERSLEEP','Michroma',46,INK,'ls');p.text(56,152,'POD '+str(c['pod']) if c['pod'] else 'NOT IN A POD','Michroma',34,AMB,'ls')
    p.text(56,250,c['n'].upper(),'Michroma',52,TEAL,'ls',560);p.lines([(56,420,620,420)],INK,3)
    p.text(56,490,'WAKE FOR: DINNER. DO NOT WAKE FOR: ANYTHING ELSE','ShareTechMono',26,INK,'ls',580)
    p.cut(S(c['st']),c['crop'],420,400,900,272,lambda d,w,h:d.rounded_rectangle((0,0,w-1,h-1),90,fill=255),0,c['g'])
    p.draw(lambda d:[d.rounded_rectangle((690,72,1110,472),46,outline=255,width=12),d.rounded_rectangle((676,58,1124,486),58,outline=255,width=4)],GREY)
    p.text(1104,462,SHORT,'CourierPrime-Regular',15,(200,200,200),'rs')
def back(p,k,c):
    p.block(0,0,CW,140,INK,low=4);p.text(56,96,"TONIGHT YOU'RE",'Michroma',36,p.on(AMB),'ls');p.text(CW-56,100,c['n'].upper(),'Michroma',58,p.on(PLAS),'rs',640)
    job(p,c,56,196,1070,50,'ShareTechMono');p.text(56,505,'In here, no one can hear you whisper it.','ShareTechMono',32,TEAL,'ls')
CREW=['Dallas','Kane','Ripley','Ash','Lambert','Parker','Brett','Jones']
def card(p,n):
    c1=(TEAL,RD)[n]
    p.text(90,200,'Last one standing','Michroma',100,c1,'ls',1480);p.text(90,270,'FOLD THE STRIP AT THE BOTTOM UNDER BEFORE YOU START','ShareTechMono',38,INK,'ls',1480)
    p.para(90,330,'Eight on board. Before the film, number them in the order you think they leave the story, 1 for first. Anyone still there at the end gets a 9. Score a point for every number you get right.','ShareTechMono',40,1480)
    for i,m in enumerate(CREW):
        y=640+i*130;p.box(90,y-60,210,y+40,INK,5,10);p.text(260,y,m.upper(),'Michroma',64,INK,'ls',800)
        if not p.low:p.lines([(1000,y+20,1570,y+20)],GREY,2)
    p.text(90,1740,'Most points picks the next film. Fewest goes in the vents to get dessert.','ShareTechMono',42,c1,'ls',1480)
    p.lines([(90,1800,1570,1800)],INK,3)
    p.lines([(0,1856,GW,1856)],GREY,2);p.text(GW-40,1846,'fold under','ShareTechMono',28,GREY,'rs')
    p.text(GW/2,1918,'MOTHER\'S FILE: 1 KANE  2 BRETT  3 DALLAS  4 ASH  5 AND 6 PARKER AND LAMBERT, EITHER ORDER  9 RIPLEY AND JONES','ShareTechMono',26,INK,'ms',1500,rot=180)
    p.lines([(90,2010,1570,2010)],INK,5)
    for i in(0,1):
        for q in range(5):x=800+q*124;y=DISH['y'][i]-16;p.box(x-44,y-30,x+44,y+30,INK,5,6);p.block(x+44,y-12,x+54,y+12,INK,low=4)
    p.text(90,2320,'HOW MUCH POWER DID THE FOOD GIVE YOU? FILL THE CELLS','Michroma',32,INK,'ls',1480)
IST=['title','dinner','xeno','tall','headset','jones'];ICR=[(.15,.1,.85,.9),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.1,1.1,1.1,1.1,1.2,1.1]
INT=['wake up hungry','bring a torch','do not touch anything','bring a cap','bring headphones','bring the cat']
def invite(k):
    p=Page(IW,IH,(28,32,34),210+k,amt=.3);p.CREDIT=SHORT;A=(236,170,70);W=(232,228,218)
    p.text(80,170,'SIGNAL RECEIVED','Michroma',72,A,'ls',920);p.text(80,240,'NOT A DISTRESS CALL. AN INVITATION','ShareTechMono',38,W,'ls',920)
    p.lines([(80,280,1000,280)],A,3)
    p.photo(S(IST[k]),ICR[k],880,440,540,520,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=18)
    p.text(80,860,'FOR','ShareTechMono',50,A,'ls');p.lines([(260,882,1000,882)],W,3)
    for i,s in enumerate(('> ORIGIN: YOUR HOST','> CONTENT: DINNER AND A FILM','> CREW REQUIRED: YOU')):p.text(80,1000+i*80,s,'ShareTechMono',50,W,'ls',920)
    p.text(80,1300,'YOU WAKE AS','ShareTechMono',44,A,'ls');p.text(80,1410,CAST[k]['n'].upper(),'Michroma',90,W,'ls',920)
    for y,s in((1560,'FROM'),(1680,'WHEN')):p.text(80,y,s,'ShareTechMono',46,A,'ls');p.lines([(260,y+20,1000,y+20)],W,3)
    p.hand(80,1820,INT[k],'WaitingfortheSunrise',60,(200,200,196),.5,k,900);return p
TABLE=(40,46,48);ORDER='noodle|spaghetti|steak|stew|pasta'
META={'host':'Mother','door':('Door sign: the galley on C deck','Deck C, galley. Crew only. Nobody leaves the table. Do not go in the vents. Alien tonight, with dinner.'),'show':('The crew meal roster','The ship\'s crew meal roster, who cooks and who washes up, with Kane crossed off and a few words from Mother'),'place':('Hypersleep pod place cards with a secret job','Six hypersleep pod labels to cut and fold, a photo in the window and a secret job on the back'),'game':('Last one standing','Number the crew in the order they leave, with the answers on a strip folded under, then power cells for the food'),'whole':'The Alien kit laid out flat: the galley door sign, the crew meal roster, hypersleep pod labels, a last one standing card and a signal received invite','inside':['A galley door sign, crew only','The crew meal roster, with one name crossed off','A hypersleep pod label and a secret job for each guest','A last one standing card each','A signal received invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
