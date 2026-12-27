"""Goodfellas (1990). A kid who always wanted to be a gangster, and the dinners along the way, even inside.
Showpiece: the prison dinner recipe card. Door: the kitchen entrance. Place: a cash envelope. Game: the cut, take your share but not too much. Invite: a table reservation at the club."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Goodfellas (1990)";KEY='goodfellas-1990';PRE='gf'
STILLS={
 'trio':(11,),
 'paulie':(12,),
 'karen':(51,),
 'copa':(27,),
 'diner':(30,),
 'watch':(58,),
 'bar':(54,),
 'henry':(37,)
}
CREDIT="Goodfellas (1990), Warner Bros. Still via TMDB.";SHORT='Goodfellas (1990). Still via TMDB.'
INK=(30,26,24);RED=(150,24,30);CARD=(246,240,224);GRN=(60,90,60);GOLD=(190,150,70)
S=lambda i:f'gf-{i}'
CAST=[dict(n='Henry Hill',st='trio',crop=(0.27,0.0,0.62,1),g=1.0,job='You always wanted to be part of this. Walk in through the kitchen. Tip everyone at the table, even if it is only a compliment.'),
 dict(n='Tommy DeVito',st='trio',crop=(0.0,0.0,0.32,1),g=1.0,job='You tell a great story. Tell one, then ask someone what was so funny about it. Keep a straight face as long as you can.'),
 dict(n='Jimmy Conway',st='trio',crop=(0.58,0.0,1.0,1),g=1.0,job='You never forget a favour. Hand out a little something to everyone. Do not share the last of anything.'),
 dict(n='Paulie Cicero',st='paulie',crop=(0.6,0.0,1.0,1),g=1.0,job='You move slowly because you do not have to move for anybody. Slice the garlic very thin. Never pick up a phone.'),
 dict(n='Karen Hill',st='karen',crop=(0.33,0.0,0.62,0.8),g=1.0,job='Nobody tells you what is going on, so ask. Keep track of who brought what. Find out where the host keeps the good plates.'),
 dict(n='The Funny Story',st='copa',crop=(0.38,0.0,0.82,1),g=1.0,job='You are the story everybody remembers. Get the table laughing once. Then go very quiet and see who gets nervous.')]
stock=lambda k:CARD
NAME=dict(x=560,y=400,w=540,s=100)
GSTOCK=[CARD,(240,236,226)]
DISH=dict(x=90,y=(2180,2280),w=560,s=44)
FIELDS=dict(guest=dict(x=540,y=1260,w=640,s=100,f='felt',rot=-1,col=[30,26,24],a='m'),host=dict(x=330,y=1490,w=560,s=80),day=dict(x=330,y=1600,w=330,s=80),time=dict(x=780,y=1600,w=200,s=80))
def door(low):
    p=Page(2480,3508,(40,34,32) if not low else (250,250,250),371,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    W=p.on((240,232,214),TONER)
    p.text(1240,360,'KITCHEN','DMSerifDisplay',300,p.on((210,60,60),TONER),'ms',2200)
    p.text(1240,520,'ENTRANCE FOR FRIENDS OF THE HOUSE','Oswald',90,W,'ms',2200,500)
    p.photo(S('copa'),(.0,.0,1,1),1900,1068,1240,1260,-1.5,1.0,border=30,tapes=((-.9,-1,-30),(.9,-1,30)))
    for i,t in enumerate(('Down the stairs, through the kitchen, past the cooks.','A table will be brought out and put right at the front.','Tip everybody on the way in. It is good manners.')):p.text(1240,2040+i*130,t,'DMSerifDisplay',80,W,'ms',2200)
    p.lines([(400,2500,2080,2500)],p.on(GOLD,TONER),5)
    p.text(1240,2720,'GOODFELLAS TONIGHT, WITH DINNER','Oswald',120,p.on(GOLD,TONER),'ms',2200,600)
    p.hand(1240,3080,'the sauce has been on since this morning',size=104,col=p.on((220,214,200),PENCIL),rot=-1.5,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(96,70,52) if not low else (250,250,250),373,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def rc(q):
        q.lines([(0,y,1960,y) for y in range(330,2600,96)],q.on((170,200,220),(200,200,200)),3);q.lines([(0,250,1960,250)],q.on((200,90,90),TONER),5)
        q.hand(80,190,'Dinner, inside.  Serves the whole crew',font='PermanentMarker',size=96,col=INK,seed=1,w=1800)
        L=[('the gravy','tomato sauce. vinnie in charge. a few too many onions.'),('the meatballs','three kinds of meat. veal, beef and pork.'),('the garlic','paulie, with a razor blade. thin enough to melt.'),('the meat','johnny dio. steaks in the pan.'),('salami','hang it up to dry. slice it thick.'),('wine','whatever came in this week.')]
        y=410
        for h,t in L:q.hand(80,y,h+':',font='ReenieBeanie',size=90,col=RED,seed=len(h),w=700);q.hand(560,y,t,font='ReenieBeanie',size=82,col=BIRO,seed=len(t),w=1340);y+=192
        q.hand(80,y+60,'method:',font='ReenieBeanie',size=90,col=RED,seed=50)
        M=['slice the garlic so thin it goes to nothing in the oil.','onions, then meat, then tomato. low and slow, all day.','meatballs go in the gravy at the end. do not crowd them.','dinner always comes first. even in here.','everybody eats. nobody does the dishes.']
        for i,t in enumerate(M):q.hand(80,y+170+i*96,str(i+1)+'. '+t,font='ReenieBeanie',size=78,col=BIRO,seed=60+i,w=1800)
    p.slip(1240,1390,1960,2600,-1.2,(250,248,240),rc,11)
    p.photo(S('paulie'),(.0,.0,1,1),760,430,800,3040,-4,1.0,border=16,tapes=((0,-1,90),))
    p.photo(S('diner'),(.0,.0,1,1),760,430,1680,3060,3,1.0,border=16,tapes=((0,-1,80),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(40,40,CW-40,F-40,(236,226,196),4)
    p.box(40,40,CW-40,F-40,p.on((160,140,100),TONER),4,4)
    p.draw(lambda d:d.polygon([(40,40),(CW//2,240),(CW-40,40)],outline=255,width=4),p.on((160,140,100),TONER))
    p.photo(S(c['st']),c['crop'],270,330,250,320,-4,c['g'],border=10,credit=False)
    if not p.low:p.block(470,90,CW-90,150,GRN,4)
    p.text(480,138,'FOR '+c['n'].upper()+'. YOUR END.','Oswald',32,p.on((236,226,196),TONER),'ls',CW-580,600)
    p.lines([(560,420,CW-90,420)],INK,3)
    p.text(560,470,'Count it later. Not at the table.','DMSerifDisplay',30,INK,'ls',540)
def back(p,k,c):
    p.text(60,120,'Between us','DMSerifDisplay',64,RED,'ls',500);p.text(CW-60,120,c['n'],'Oswald',46,INK,'rs',560,600)
    p.lines([(60,150,CW-60,150)],INK,4)
    job(p,c,60,220,1060,48,'DMSerifDisplay');p.text(60,505,'Never tell anyone your job. Ever. Not even after pudding.','DMSerifDisplay',30,GRN,'ls',1060)
def card(p,n):
    c1=(RED,GRN)[n]
    p.text(90,220,'The Cut','DMSerifDisplay',170,c1,'ls',1480);p.text(90,300,'THE WHOLE TABLE PLAYS. EVERYBODY WANTS THEIR END','Oswald',40,INK,'ls',1480,500)
    p.para(90,370,'Each round there is a pot of 100. Everyone secretly writes how much they take, then shows at once. If the takes add up to 100 or less, everybody keeps what they took. If it goes over, the greediest person gets nothing that round, and everyone else keeps theirs. Six rounds, one or two a course.','DMSerifDisplay',44,1480,INK,1.32)
    p.text(200,900,'ROUND','Oswald',40,INK,'ms',None,600);p.text(620,900,'I TOOK','Oswald',40,INK,'ms',None,600);p.text(1060,900,'I KEPT','Oswald',40,INK,'ms',None,600)
    for i in range(6):
        y=950+i*140;p.text(200,y+80,str(i+1),'DMSerifDisplay',70,c1,'ms')
        p.box(500,y,740,y+110,INK,4);p.box(940,y,1180,y+110,INK,4)
    p.text(820,1830,'TOTAL','Oswald',44,INK,'rs',None,600);p.box(940,1770,1180,1880,INK,5)
    p.text(90,1970,'Most kept picks the film. The greediest player does the dishes.','DMSerifDisplay',42,INK,'ls',1480)
    p.lines([(90,2030,1570,2030)],INK,4)
    p.text(90,2100,'MEATBALLS FOR THE FOOD, OUT OF FIVE','Oswald',40,c1,'ls',760,600)
    for i in(0,1):
        for q in range(5):
            x=880+q*130;y=DISH['y'][i]-18
            if p.low:p.draw(lambda d,x=x,y=y:d.ellipse((x-32,y-32,x+32,y+32),outline=255,width=5),TONER)
            else:p.draw(lambda d,x=x,y=y:d.ellipse((x-32,y-32,x+32,y+32),fill=255),(130,60,40));p.draw(lambda d,x=x,y=y:d.chord((x-34,y-34,x+34,y+34),200,340,fill=255),(190,40,30))
IST=['copa','watch','bar','henry','diner','paulie'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['come in through the kitchen','be on time','wear the good suit','we will be at the diner after','bring an appetite','sunday dinner rules']
def invite(k):
    p=Page(IW,IH,(30,26,26),430+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(110,110,970,1810,(240,232,214),8);p.box(130,130,950,1790,GOLD,4,6);p.box(146,146,934,1774,GOLD,2,4)
    p.text(540,280,'Reserved','DMSerifDisplay',120,RED,'ms',760);p.text(540,350,'A TABLE RIGHT AT THE FRONT','Oswald',36,INK,'ms',760,500)
    p.photo(S(IST[k]),ICR[k],640,360,540,620,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,900,'Dinner, a show and a film.','DMSerifDisplay',44,INK,'ms',760)
    p.hand(540,1000,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m')
    p.lines([(220,1270,860,1270)],INK,3)
    p.text(540,1350,'A FRIEND OF '+CAST[k]['n'].upper(),'Oswald',36,RED,'ms',760,600)
    for y,s in((1490,'HOST'),(1600,'WHEN')):p.text(200,y,s,'Oswald',30,INK,'ls',200,600);p.lines([(320,y+16,880,y+16)],INK,3)
    p.text(540,1720,'COMPLIMENTS OF THE HOUSE','Oswald',30,GOLD,'ms',760,500);return p
TABLE=(44,34,30);ORDER='meatball|pizzaiola|bruschetta|salami|shrimp|lemon'
META={'host':'the man who runs the club','door':('Door sign: kitchen entrance','Kitchen entrance for friends of the house: down the stairs, through the kitchen, a table at the front. Goodfellas tonight.'),'show':('The prison dinner recipe card','Dinner inside, written out: Vinnie on the gravy with a few too many onions, three kinds of meat in the meatballs, Paulie on the garlic with a razor blade'),'place':('Cash envelope place cards with a secret job','Six cash envelopes with a photo on the front and a secret job on the back'),'game':('The cut','Everybody takes a share of 100, but go over and the greediest gets nothing, then meatballs for the food'),'whole':'The Goodfellas kit laid out flat: the kitchen entrance door sign, the prison dinner recipe card, cash envelope place cards, the cut card and a reserved table invite','inside':['A kitchen entrance sign for the door','The prison dinner recipe card','A cash envelope and a secret job for each guest','A card for the cut, for every two guests','A reserved table invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
