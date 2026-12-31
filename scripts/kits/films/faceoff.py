"""Face/Off (1997). An agent and the man he is hunting end up wearing each other's faces, and everyone has to work out who is who.
Showpiece: the prison canteen menu board. Door: the high security prison, boots on. Place: face on file ID cards. Game: mix and match faces, a fold and pass drawing game. Invite: a clinic appointment card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Face/Off (1997)";KEY='face-off-1997';PRE='fo'
STILLS={
 'castor':(11,),
 'sasha':(24,),
 'scan':(13,),
 'boat':(26,),
 'faces':(9,),
 'church':(19,)
}
CREDIT="Face/Off (1997), Paramount Pictures. Still via TMDB.";SHORT='Face/Off (1997). Still via TMDB.'
INK=(20,22,26);RED=(200,32,40);CREAM=(244,242,236);STEEL=(70,90,110);ORANGE=(236,120,40);GREY=(150,154,160)
S=lambda i:f'fo-{i}'
CAST=[dict(n='Castor Troy',st='castor',crop=(0.2,0.05,0.6,0.95),g=1.05,job='You are the life of the party. Burst into a little dance once tonight, for no reason at all.'),
 dict(n='Sasha',st='sasha',crop=(0.25,0.0,0.8,1.0),g=1.05,job='You can tell when someone is not quite themselves. Call out anyone who acts out of character tonight.'),
 dict(n='The Face Scan',st='scan',crop=(0.45,0.0,0.95,1.0),g=1.05,job='You check who people really are. Ask each guest one question only the real them would know.'),
 dict(n='The Speedboat',st='boat',crop=(0.1,0.1,0.95,0.95),g=1.05,job='You are fast. Be first to clear your plate tonight, then help someone else clear theirs.'),
 dict(n='The Two Faces',st='faces',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You see both sides. Whenever there is an argument tonight, argue for the other side once.'),
 dict(n='The Church',st='church',crop=(0.55,0.0,1.0,1.0),g=1.05,job='You keep the peace. Calm the table down if things get too loud, and say grace before dessert.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(238,236,230)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[20,22,26]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def peach(p,x,y,s=1.):
    """a peach, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-18*s,x+20*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-6*s,y-18*s,x+14*s,y+22*s),110,250,fill=255,width=2),INK,1.)
    p.draw(lambda d:d.ellipse((x+2*s,y-30*s,x+18*s,y-20*s),outline=255,width=2),INK,1.)
def face(p,x,y,w,h):
    p.draw(lambda d:d.ellipse((x-w//2,y-h//2,x+w//2,y+h//2),outline=255,width=4),INK,1.)
    for i in range(x-w//2-40,x+w//2+40,40):p.lines([(i,y,i+20,y)],GREY,3)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (226,228,230),2801,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,STEEL,10);p.box(120,160,2360,1040,p.on(INK,TONER),8,10)
    if not p.low:
        for i in range(124,2356,90):p.block(i,940,i+45,1036,ORANGE,0)
    p.text(1240,420,'HIGH SECURITY PRISON','Oswald',170,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.text(1240,640,'MAGNETIC BOOTS ON PAST THIS DOOR','Oswald',100,p.on(ORANGE,TONER),'ms',2100,wt=600)
    p.text(1240,840,'NO FACE, NO ENTRY','Oswald',80,p.on(CREAM,TONER),'ms',2100,wt=600)
    p.photo(S('faces'),(.1,.0,.9,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'DINNER IN THE CANTEEN','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Come as yourself. Probably.','Two faces, one table.','Face/Off tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (236,236,232),2803,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.block(160,140,2320,3360,(40,44,50) if not p.low else (255,255,255),10);p.box(160,140,2320,3360,p.on(GREY,TONER),10,10)
    W=p.on(CREAM,INK)
    p.text(1240,360,'CANTEEN','Oswald',190,p.on(ORANGE,TONER),'ms',2000,wt=600)
    p.text(1240,540,'TODAY\'S TRAYS. ONE PER INMATE','Oswald',76,W,'ms',2000,wt=600)
    p.photo(S('scan'),(.0,0,1,1),1060,600,1240,1020,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('Cheddar, apple and chutney stacks','TRAY 1'),('Grilled cheese and tomato soup','TRAY 2'),('Peach slices','TRAY 3'),('Lemon thyme roast chicken','TRAY 4'),('Sloppy joes','TRAY 5'),('Peach cobbler','TRAY 6'),('Peach Bellini','VISITORS')]
    for i,(a,b) in enumerate(L):
        y=1460+i*140;p.text(300,y,a,'BarlowCondensed-Medium',80,W,'ls',1500);p.text(2180,y,b,'Oswald',58,p.on(ORANGE,TONER),'rs',360,wt=600)
    p.text(1240,2540,'BOOTS STAY ON DURING MEALS','Oswald',74,p.on(RED,TONER),'ms',1900,wt=600)
    p.hand(1240,2780,'Seconds for anyone who can prove who they are.',font='GochiHand',size=84,col=p.on(CREAM,BIRO),seed=5,a='m',w=1900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(220,224,230),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'FACE ON FILE','Oswald',34,p.on(RED,TONER),'ls',600,wt=600);p.text(CW-70,110,'ID '+str(4400+k*73),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'IS THIS REALLY YOU? TICK ONE: YES  NO','CourierPrime-Bold',24,INK,'ls',700)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,STEEL,0)
    p.text(60,86,'Behind the face','BarlowCondensed-Bold',50,p.on(ORANGE,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep a straight face. Tell nobody.','BarlowCondensed-Medium',34,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,STEEL)[n];c2=(STEEL,RED)[n]
    p.text(90,240,'Mix and match faces','Oswald',120,c1,'ls',1480,wt=600)
    p.text(90,360,'EVERYONE NEEDS A PEN AND A SCRAP OF PAPER','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone draws the top half of a face, down to the nose, then folds the paper over so nobody can see it. Pass it left. Without peeking, draw the bottom half: mouth, chin, maybe a beard. Unfold them all. Everyone votes for the best new face. Each vote is a point to both artists.','BarlowCondensed-Medium',46,1480,INK,1.28)
    face(p,450,1100,400,500);face(p,1150,1100,400,500)
    p.text(450,790,'TOP HALF','Oswald',34,c2,'ms',300,wt=600);p.text(1150,790,'TRY IT HERE FIRST','Oswald',34,c2,'ms',500,wt=600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PEACHES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):peach(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes, with somebody else\'s hands.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['castor','sasha','scan','boat','faces','church'];ICR=[(.15,0,.7,1),(.15,0,.85,1),(.4,0,1,1),(.1,.1,.95,.95),(.15,0,.85,1),(.45,0,1,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(244,244,240),2840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,STEEL,0)
    p.text(540,130,'APPOINTMENT CARD','Oswald',76,CREAM,'ms',960,wt=600)
    p.text(80,320,'ROOM '+str(7+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'THE CLINIC','CourierPrime-Bold',40,RED,'rs',400)
    p.text(80,450,'PATIENT','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'PROCEDURE','CourierPrime-Bold',36,INK,'ls',320);p.text(420,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',580)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also booked in: '+CAST[k]['n'],'BarlowCondensed-Medium',42,STEEL,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Face/Off, with dinner. Come as yourself.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(40,44,50);ORDER="cheddar stacks|grilled cheese|peach slices|roast chicken|sloppy joes|peach cobbler|bellini"
META={'host':'the warden who checks every face','door':('Door sign: the high security prison','A steel grey prison sign, magnetic boots on past this door, with the two faces from the film. Face/Off tonight.'),'show':('The canteen menu board','A dark prison canteen board with the night\'s dishes as numbered trays and a Bellini for visitors'),'place':('Face on file ID place cards','Six face on file ID cards with the photo and an ID number, and what is behind the face on the back'),'game':('Mix and match faces','Draw the top half of a face, fold, pass, and the next person draws the bottom half, then peaches for the food'),'whole':'The Face/Off kit laid out flat: a prison door sign, the canteen menu board, face on file place cards, a mix and match faces game card and a clinic appointment card invite','inside':['A prison sign for the door','The canteen menu board','A face on file card and a secret job for each guest','A mix and match faces card for the table',"An appointment card for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
