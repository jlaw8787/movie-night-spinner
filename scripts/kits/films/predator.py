"""Predator (1987). Dutch and his team go into a Central American jungle on a rescue job and find something that hunts them, unseen, by their heat.
Showpiece: the mission folder, top secret, with dinner orders inside. Door: a base camp sign. Place: a dog tag with the photo on it. Game: heat vision, find the hidden square by hot and cold. Invite: an air drop crate label."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Predator (1987)";KEY='predator-1987';PRE='pr'
STILLS={
 'dutch':(21,),
 'pred':(45,),
 'shake':(19,),
 'mud':(24,),
 'heat':(29,),
 'team':(36,),
 'dark':(42,)
}
CREDIT="Predator (1987), 20th Century Fox. Still via TMDB.";SHORT='Predator (1987). Still via TMDB.'
INK=(30,32,24);OLIVE=(86,96,52);DOLIVE=(52,60,30);KHAKI=(206,190,140);MANILA=(226,204,150);STEEL=(190,194,196);RED=(190,40,30);ORNG=(236,120,30);HOT=(240,60,40)
S=lambda i:f'pr-{i}'
CAST=[dict(n='Dutch',st='dutch',crop=(0.0,0.0,0.62,1.0),g=1.05,job='You lead the team and you never panic. If anything goes wrong at the table, say calmly that you have a plan, then take a long time to explain it.'),
 dict(n='The Predator',st='pred',crop=(0.2,0.0,0.84,1.0),g=1.2,job='You are a hunter and you play fair. Quietly collect one thing from everyone at the table tonight, a napkin, a fork, a crumb. Show them your trophies at dessert.'),
 dict(n='The Handshake',st='shake',crop=(0.15,0.0,0.85,1.0),g=1.05,job='You are the strongest grip in the room. Greet every new arrival with a long, firm handshake, and never be the first to let go.'),
 dict(n='The Mud',st='mud',crop=(0.2,0.0,0.75,1.0),g=1.4,job='You hide people. If anyone needs to dodge a question tonight, step in and change the subject for them.'),
 dict(n='Heat Vision',st='heat',crop=(0.1,0.1,0.8,1.0),g=1.0,job='You see who is warm. Every time someone laughs, point at them and say you have them on screen.'),
 dict(n='The Team',st='team',crop=(0.1,0.0,0.85,1.0),g=1.3,job='Nobody gets left behind. If someone is left out of a conversation, pull them back in. Count heads before dessert.')]
stock=lambda k:KHAKI
NAME=dict(x=600,y=260,w=500,s=108)
GSTOCK=[(236,228,206),(228,230,214)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=560,w=760,s=110,f='felt',rot=-1,col=[30,32,24],a='m'),host=dict(x=330,y=1520,w=560,s=70),day=dict(x=330,y=1630,w=320,s=70),time=dict(x=790,y=1630,w=200,s=70))
def stencil(p,x,y,t,size,col,a='ms',w=None):return p.text(x,y,t,'SairaStencilOne',size,col,a,w)
def tag(p,x0,y0,x1,y1):
    """a steel dog tag with a notch and a hole, flat"""
    if not p.low:p.block(x0,y0,x1,y1,STEEL,40)
    p.box(x0,y0,x1,y1,p.on((110,114,118),TONER),5,40);r=22
    p.draw(lambda d:d.ellipse((x0+40,(y0+y1)/2-r,x0+40+2*r,(y0+y1)/2+r),outline=255,width=5),p.on((90,94,98),TONER))
def blob(p,x,y,r=30):
    """a heat blob, for scores"""
    for k,c in enumerate((((40,60,200)),(200,40,160),HOT,(250,220,80))):
        q=r*(1-k*.22);p.draw(lambda d,q=q:d.ellipse((x-q,y-q*.9,x+q,y+q*.9),fill=255),p.on(c,TONER) if not p.low else TONER,1. if not p.low else .25)
    p.draw(lambda d:d.ellipse((x-r,y-r*.9,x+r,y+r*.9),outline=255,width=3),INK)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else OLIVE,1001,low,tex='Paper006',amt=.45);p.CREDIT=CREDIT
    p.block(160,200,2320,900,(120,90,56),10);p.box(160,200,2320,900,p.on(INK,TONER),8,10)
    for y in(330,560,790):p.lines([(160,y,2320,y)],p.on((90,66,40),TONER),4)
    stencil(p,1240,520,'BASE CAMP',300,p.on(KHAKI,TONER),'ms',1900)
    stencil(p,1240,800,'DINNER AT 1900 HOURS',120,p.on((240,200,120),TONER),'ms',1900)
    p.photo(S('team'),(.0,.0,1,1),1800,1012,1240,1640,-1.,1.25,border=24,tapes=((-.9,-1,-26),(.9,-1,26)))
    p.block(240,2340,2240,3240,(236,228,206),6);p.box(240,2340,2240,3240,p.on(INK,TONER),5,6)
    stencil(p,1240,2500,'STANDING ORDERS',110,p.on(RED,TONER),'ms',1800)
    for i,t in enumerate(('Wipe the mud off before you come in.','Nobody wanders off into the jungle alone.','Keep the noise down. Something is listening.','Heat in the oven. Heat at the table.')):p.text(1240,2680+i*130,t,'BarlowCondensed-Medium',88,INK,'ms',1850)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (70,78,48),1003,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    p.slip(1240,1754,2160,3200,-.8,MANILA,lambda q:folder(q),seed=1005)
    return p.out('show-black' if low else 'show')
def folder(q):
    q.stamp('TOP SECRET',1760,200,-6,120,RED)
    stencil(q,140,300,'MISSION FOLDER',150,INK,'ls',1300)
    q.text(140,420,'OPERATION: DINNER.  CLASSIFICATION: HUNGRY','CourierPrime-Bold',56,INK,'ls',1900)
    q.photo(S('dutch'),(.0,.0,.7,1),720,720,560,980,-3,1.05,border=20,tapes=((0,-1,4),))
    q.photo(S('heat'),(.05,.1,.8,1),700,520,1560,900,4,1.0,border=20,tapes=((0,-1,-5),))
    q.hand(1250,1290,'target is warm. very warm.',font='GochiHand',size=80,col=BIRO,seed=2,rot=2,w=700)
    L=['1. Team arrives by 1900. Boots at the door.','2. Starters on the table. Eat quickly and quietly.','3. Main course. Nobody leaves the clearing.','4. Film. Lights low. Watch the trees.','5. Dessert. Count heads. Everyone home.']
    for i,t in enumerate(L):q.text(140,1560+i*150,t,'CourierPrime-Regular',60,INK,'ls',1900)
    q.lines([(140,2400,2020,2400)],INK,4)
    q.text(140,2500,'INTEL','CourierPrime-Bold',60,RED,'ls')
    q.para(140,2600,'Something has been watching the kitchen. It takes one thing from each person and leaves no trace. Whoever finds out who it is gets first pick of dessert.','CourierPrime-Regular',54,1880,INK,1.35)
    q.text(2020,3080,'Signed: D.','CourierPrime-Bold',60,INK,'rs')
def front(p,k,c):
    tag(p,40,40,CW-40,F-40)
    p.cut(S(c['st']),c['crop'],320,320,300,F//2,lambda d,w,h:d.rounded_rectangle((0,0,w,h),40,fill=255),0,c['g'])
    p.box(140,F//2-160,460,F//2+160,p.on((110,114,118),TONER),4,40)
    p.text(520,380,c['n'].upper(),'SairaStencilOne',46,p.on(DOLIVE,TONER),'ls',560)
    p.text(520,440,'SERVICE NO. '+str(1987+k*31)+'  BLOOD TYPE: HUNGRY','CourierPrime-Regular',26,INK,'ls',560)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DOLIVE,0)
    stencil(p,60,90,'ORDERS. YOUR EYES ONLY',50,p.on(KHAKI,TONER),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(KHAKI,TONER),'rs',360)
    job(p,c,60,215,1060,46,'CourierPrime-Regular');p.text(60,505,'Burn after reading. Or just fold it back.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,DOLIVE)[n];c2=(DOLIVE,RED)[n]
    stencil(p,90,250,'HEAT VISION',170,c1,'ls',1480)
    p.text(90,370,'FOR TWO. A PENCIL EACH. HIDE YOUR CARD','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Secretly circle one square in YOUR HIDE. Take turns calling a square, like C4. The other player answers HOT if you are on it or touching it, WARM if you are two squares away, COLD if further. Mark it in YOUR SCOPE. Name the exact square to win. Winner picks the film.','BarlowCondensed-Medium',44,1480,INK,1.26)
    for gx,t in((110,'YOUR HIDE'),(870,'YOUR SCOPE')):
        p.text(gx+320,920,t,'SairaStencilOne',50,c1,'ms',600)
        if not p.low:p.block(gx+60,960,gx+620,1520,(206,212,242),6,.9)
        for i in range(7):
            p.text(gx+30,1010+i*80,'ABCDEFG'[i],'Oswald',36,INK,'ms',wt=600);p.text(gx+100+i*80,1590,str(i+1),'Oswald',36,INK,'ms',wt=600)
        for i in range(8):p.lines([(gx+60+i*80,960,gx+60+i*80,1520),(gx+60,960+i*80,gx+620,960+i*80)],p.on((120,130,220),TONER),2)
    p.text(90,1660,'H = HOT   W = WARM   C = COLD','CourierPrime-Bold',44,INK,'ls',1480)
    p.text(90,1800,'HEAT READINGS FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):blob(p,960+q*130,DISH['y'][i]-14,32)
    p.text(90,2120,'Loser clears the clearing. That means the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['dutch','pred','shake','mud','heat','team'];ICR=[(0,0,0.9,0.9),(0,0,1,1),(0,0,1,1),(0.1,0,0.9,0.8),(0,0,1,1),(0,0,1,1)];IG=[1.05,1.2,1.05,1.4,1.0,1.3]
def invite(k):
    p=Page(IW,IH,(160,120,74),1040+k,tex='Paper006',amt=.6);p.CREDIT=SHORT
    for y in range(0,IH,240):p.lines([(0,y,IW,y)],(110,80,48),6)
    p.block(70,90,1010,1840,(236,228,206),4);p.box(70,90,1010,1840,INK,5,4)
    stencil(p,540,250,'AIR DROP',130,RED,'ms',880);p.text(540,330,'HANDLE WITH CARE. THIS WAY UP','CourierPrime-Bold',36,INK,'ms',880)
    p.text(120,440,'DELIVER TO:','CourierPrime-Bold',38,INK,'ls',400);p.lines([(120,600,960,600)],INK,3)
    p.text(540,700,'PREDATOR. DINNER AND A FILM','Oswald',44,DOLIVE,'ms',880,wt=600)
    p.photo(S(IST[k]),ICR[k],720,420,540,1000,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1330,'CONTENTS: ONE '+CAST[k]['n'].upper(),'CourierPrime-Bold',36,INK,'ms',880)
    for y,s in((1520,'FROM'),(1630,'WHEN')):p.text(120,y,s,'CourierPrime-Bold',38,INK,'ls',200);p.lines([(330,y+14,960,y+14)],INK,3)
    p.text(540,1770,'Get to the table. Do not be late.','CourierPrime-Regular',36,RED,'ms',880)
    return p
TABLE=(56,64,36);ORDER="steak|achiote|jerky|bean|plantain|cake|punch"
META={'host':'the one with the plan','door':('Door sign: base camp','A wooden base camp sign in the jungle with the team photo and the standing orders: wipe the mud off, nobody wanders off alone. Predator tonight.'),'show':('The mission folder','A top secret mission folder for Operation Dinner: the night in five steps, a heat camera photo and intel that something is taking one thing from every guest'),'place':('Dog tag place cards with orders','Six steel dog tags with the photo stamped in and secret orders on the back'),'game':('Heat vision','A two player hunt: hide one square, find the other by hot, warm and cold, then heat readings for the food'),'whole':'The Predator kit laid out flat: a base camp door sign, the mission folder, dog tag place cards, a heat vision game card and an air drop crate invite','inside':['A base camp sign for the door','The top secret mission folder','A dog tag and secret orders for each guest','A heat vision card for every two guests','An air drop crate invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
