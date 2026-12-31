"""Mission: Impossible (1996). An agent framed for the deaths of his team goes rogue, putting together a new crew to break into the most secure vault in the world and find the real traitor.
Showpiece: the safe house menu. Door: the restricted area sign. Place: agent dossiers with a job on the back. Game: the vault, sneak a prize away from a blindfolded guard. Invite: a sealed briefing."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Mission: Impossible (1996)";KEY='mission-impossible-1996';PRE='mi'
STILLS={
 'ethan':(30,),
 'claire':(6,),
 'crew':(16,),
 'sarah':(27,),
 'vault':(26,),
 'room':(8,),
 'aquarium':(47,)
}
CREDIT="Mission: Impossible (1996), Paramount Pictures. Still via TMDB.";SHORT='Mission: Impossible (1996). Still via TMDB.'
INK=(22,24,30);RED=(200,36,40);STEEL=(120,132,148);ICE=(80,150,210);CREAM=(242,242,240);DARK=(16,18,24)
S=lambda i:f'mi-{i}'
CAST=[dict(n='Ethan',st='ethan',crop=(0.15,0.0,0.7,1.0),g=1.05,job='You always have a plan B. Have a backup plan for everything tonight, even where to sit.'),
 dict(n='Claire',st='claire',crop=(0.05,0.0,0.45,1.0),g=1.05,job='You are hard to read. Answer every question with a question.'),
 dict(n='Luther',st='crew',crop=(0.1,0.0,0.5,1.0),g=1.05,job='You are the tech expert. Fix anything that goes wrong, like the remote or the lights.'),
 dict(n='Krieger',st='crew',crop=(0.5,0.0,0.95,1.0),g=1.05,job='You do not trust anyone. Check your food has not been swapped before each bite.'),
 dict(n='Sarah',st='sarah',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You are calm under pressure. Keep the conversation going if it ever goes quiet.'),
 dict(n='The Vault',st='vault',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You are impossible to get into. Guard the dessert until it is time.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(232,236,240)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[22,24,30]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def scope(p,x,y,s=1.):
    """a little crosshair, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-20*s,x+20*s,y+20*s),outline=255,width=3),INK,1.)
    p.lines([(x-26*s,y,x-8*s,y),(x+8*s,y,x+26*s,y),(x,y-26*s,x,y-8*s),(x,y+8*s,x,y+26*s)],INK,2)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,230,236),7401,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(RED,TONER),10,10)
    p.text(1240,440,'RESTRICTED AREA','Oswald',220,p.on(CREAM,TONER),'ms',2000,wt=600)
    p.text(1240,680,'AUTHORISED AGENTS AND DINNER GUESTS ONLY','Oswald',86,p.on(RED,TONER),'ms',2000,wt=600)
    p.text(1240,880,'SILENCE PLEASE. THE FLOOR IS LISTENING','Oswald',80,p.on((150,190,230),TONER),'ms',2000,wt=600)
    p.photo(S('room'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'THE BRIEFING','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Your target: a very good dinner.','Agents arrive on time.','Mission: Impossible tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,240,238),7403,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE SAFE HOUSE','Oswald',210,p.on(CREAM,TONER),'ms',2200,wt=600)
    p.text(1240,560,'RATIONS FOR AGENTS ON THE RUN','Oswald',80,p.on(RED,TONER),'ms',2200,wt=600)
    p.photo(S('aquarium'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('PRAGUE','Open sandwiches'),('PRAGUE','Bubble crackers'),('LANGLEY','Cheese stacks'),('PRAGUE','Goulash'),('THE AQUARIUM','Snapper, caper butter'),('THE TRAIN','Cinnamon walnut pastry'),('THE ESCAPE','Ginger shandy')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(ICE,TONER),'ls',460);p.text(780,y,b,'BarlowCondensed-Medium',84,INK,'ls',1420)
        p.lines([(260,y+30,2220,y+30)],(214,218,222),2)
    p.text(1240,2560,'EVERY PLATE CLEARED BY DAWN','Oswald',74,p.on(RED,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Do not touch the dessert. It is alarmed.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):scope(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(222,226,232),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'AGENT DOSSIER','Oswald',34,p.on(RED,TONER),'ls',700,wt=600);p.text(CW-70,110,'FILE '+str(96+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'CLEARANCE: DESSERT LEVEL','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your assignment','BarlowCondensed-Bold',50,p.on(RED,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Eyes only. Tell nobody.','BarlowCondensed-Medium',34,p.on(ICE,TONER),'ls',1060)
def card(p,n):
    c1=(RED,ICE)[n];c2=(ICE,RED)[n]
    p.text(90,240,'The vault','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'SNEAK THE PRIZE AWAY WITHOUT A SOUND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the guard. The guard sits blindfolded with a prize in front of them, like a set of keys. The host silently points to one agent, who has to creep up and take the prize. If the guard hears them and points right at them, they are caught. Get away clean and you score a point.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SUCCESSFUL HEISTS','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Agent '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(150,154,160),2)
    p.text(90,1450,'BEST GUARD','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'TARGETS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,154,160),2)
        for q in range(5):scope(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points cleans up. Quietly.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['ethan','claire','crew','crew','sarah','vault'];ICR=[(.15,0,.75,1),(0,0,.5,1),(.05,0,.5,1),(.5,0,1,1),(.2,0,.8,1),(.15,0,.85,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(240,240,238),7440+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'SEALED BRIEFING','Oswald',84,RED,'ms',960,wt=600)
    p.text(80,320,'AGENT '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'EYES ONLY','CourierPrime-Bold',40,ICE,'rs',400)
    p.text(80,450,'CODENAME','CourierPrime-Bold',38,INK,'ls',340);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'TARGET','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the team: '+CAST[k]['n'],'BarlowCondensed-Medium',42,RED,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Mission: Impossible, with dinner. Come in disguise.','BarlowCondensed-Medium',40,ICE,'ms',940)
    return p
TABLE=(20,22,30);ORDER="open sandwiches|crackers|cheese stacks|goulash|snapper|pastry|ginger shandy"
META={'host':'the quartermaster of a secret safe house','door':('Door sign: restricted area','A restricted area sign with a still of the white vault room from above, from the film. Silence please, the floor is listening.'),'show':('The safe house menu','A safe house menu of rations for agents on the run'),'place':('Agent dossier place cards','Six agent dossiers with a photo, and an assignment on the back'),'game':('The vault','Sneak a prize away from a blindfolded guard without being heard, then targets for the food'),'whole':'The Mission: Impossible kit laid out flat: a restricted area door sign, the safe house menu, agent dossier place cards, a vault game card and a sealed briefing invite','inside':['A restricted area sign for the door','The safe house menu','An agent dossier and an assignment for each guest','A vault card for the table',"A sealed briefing for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
