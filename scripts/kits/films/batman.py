"""Batman (1989). A masked vigilante works the rooftops of Gotham City while a gangster fished out of a chemical vat comes back as the Joker, poisons the city's beauty products and plans a parade for its 200th anniversary.
Showpiece: the Axis Chemicals drum label for Smylex, the Joker's laughing chemical. Door: the Flugelheim Museum, members' dining room. Place: a utility belt pouch. Game: bad jokes, score when anyone smiles. Invite: the Gotham 200th anniversary parade notice."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Batman (1989)";KEY='batman-1989';PRE='bm'
STILLS={
 'batman':(38,),
 'joker':(68,),
 'vicki':(35,),
 'bruce':(69,),
 'dent':(45,),
 'grin':(41,),
 'parade':(58,),
 'balloon':(53,),
 'float':(6,),
 'car':(67,),
 'cave':(19,),
 'museum':(75,),
 'city':(47,),
 'wall':(31,)
}
CREDIT="Batman (1989), Warner Bros. Still via TMDB.";SHORT='Batman (1989). Still via TMDB.'
INK=(22,22,28);PURP=(92,44,138);DPURP=(52,26,80);JGRN=(36,140,78);ORNG=(226,116,36);GOLD=(212,168,58);NIGHT=(26,30,40);CREAM=(246,240,224);GREY=(108,108,116);STEEL=(200,204,206)
S=lambda i:f'bm-{i}'
CAST=[dict(n='Batman',st='batman',crop=(0.36,0.0,0.7,0.6),g=1.5,tag='NIGHT SHIFT',job='You work nights and you do not explain yourself. Stand very still whenever anyone talks to you. If asked where you got your toys, change the subject.'),
 dict(n='The Joker',st='joker',crop=(0.4,0.02,0.84,0.8),g=1.0,tag='AXIS CHEMICALS',job='You think everything is funny. Laugh a beat too long at every joke tonight. Compliment someone\'s smile, then ask which products they use.'),
 dict(n='Vicki Vale',st='vicki',crop=(0.34,0.16,0.56,0.55),g=1.0,tag='PHOTOJOURNALIST',job='You came to Gotham for a story and you will get it. Ask the host one hard question. Take one photo of the table that nobody asked for.'),
 dict(n='Bruce Wayne',st='bruce',crop=(0.36,0.06,0.78,0.8),g=1.3,tag='WAYNE MANOR',job='You are very rich and a little odd. Lose track of the conversation once. Leave the table suddenly, then come back as if you never went.'),
 dict(n='Harvey Dent',st='dent',crop=(0.44,0.2,0.62,0.52),g=1.1,tag='DISTRICT ATTORNEY',job='You are the new district attorney and you promise to clean up this town. Make a short speech before dessert. Promise everyone something you cannot deliver.'),
 dict(n='Commissioner Gordon',st='dent',crop=(0.71,0.66,0.85,0.9),g=1.15,tag='GOTHAM POLICE',job='You run the police and you have heard every excuse. Ask the person on your right where they were last night. Glance at the window whenever someone mentions bats.')]
stock=lambda k:CREAM
NAME=dict(x=500,y=250,w=620,s=112)
GSTOCK=[CREAM,(238,236,228)]
DISH=dict(x=360,y=(1860,1985),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1222,w=620,s=96,f='felt',rot=-1,col=[22,22,28],a='m'),host=dict(x=400,y=1400,w=520,s=72),day=dict(x=400,y=1520,w=300,s=72),time=dict(x=800,y=1520,w=150,s=72))
def bat(p,x,y,s,col=INK,fill=True,w=3):
    """a plain flying bat seen from below: no oval, no badge"""
    P=[(0,-16),(6,-30),(10,-14),(22,-18),(42,-34),(70,-26),(62,-6),(52,2),(46,20),(34,8),(24,24),(12,10),(0,22)]
    Q=P+[(-a,b) for a,b in P[::-1][1:-1]]
    Q=[(x+a*s/70,y+b*s/70) for a,b in Q]
    if fill and not p.low:p.draw(lambda d:d.polygon(Q,fill=255),col,1.)
    else:p.draw(lambda d:d.polygon(Q,outline=255,width=w),col if not p.low else TONER)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (232,222,200),1001,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.box(110,110,2370,3398,INK,10);p.box(140,140,2340,3368,INK,3)
    for x0 in(140,2240):p.block(x0,140,x0+100,3368,DPURP,0,1.,0)
    p.text(1240,420,'FLUGELHEIM','Limelight',260,INK,'ms',1900)
    p.text(1240,560,'MUSEUM OF ART. GOTHAM CITY','PlayfairSC-Black',80,p.on(PURP,TONER),'ms',1900)
    p.lines([(400,630,2080,630)],INK,4)
    p.text(1240,780,'Members\' dining room','DMSerifDisplay',120,INK,'ms',1900)
    p.photo(S('museum'),(.0,.0,1,1),1700,956,1240,1460,-1,1.05,border=24,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.text(1240,2130,'Lunch is served. A film follows.','DMSerifDisplay',96,INK,'ms',1900)
    for i,t in enumerate(('Please do not touch, paint over or improve the art.','Guests arriving through the skylight, use the stairs next time.','Gas masks are not required. Probably.','Any orders from a man in purple may be ignored.')):p.text(1240,2350+i*130,t,'DMSerifDisplay',78,INK,'ms',1900)
    p.lines([(400,2930,2080,2930)],INK,4)
    p.block(400,3000,2080,3220,DPURP,12,1.)
    p.text(1240,3140,'BATMAN TONIGHT, WITH DINNER','Limelight',100,p.on(GOLD,TONER),'ms',1560)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (62,70,76),1003,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    def lab(q):
        W,H=q.W,q.H
        q.block(0,0,W,300,PURP,0,1.);q.text(W/2,130,'AXIS CHEMICAL CO.','PlayfairSC-Black',96,q.on(CREAM,TONER),'ms',W-160);q.text(W/2,220,'GOTHAM CITY. INDUSTRIAL USE ONLY','BarlowCondensed-Bold',56,q.on(GOLD,TONER),'ms',W-160)
        q.text(W/2,560,'SMYLEX','FugazOne',300,q.on(JGRN,TONER),'ms',W-160)
        q.text(W/2,660,'Batch 200. Net contents 55 gallons. Keep this side up','BarlowCondensed-Medium',60,INK,'ms',W-160)
        q.lines([(80,720,W-80,720)],INK,5)
        cx,cy,r=370,1060,250
        if not q.low:q.draw(lambda d:d.polygon([(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)],fill=255),(250,250,246),1.)
        q.draw(lambda d:d.polygon([(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)],outline=255,width=22),q.on(ORNG,TONER))
        q.draw(lambda d:[d.ellipse((cx-70,cy-80,cx-30,cy-30),fill=255),d.ellipse((cx+30,cy-80,cx+70,cy-30),fill=255),d.arc((cx-120,cy-120,cx+120,cy+100),20,160,fill=255,width=22)],INK)
        q.text(cx,cy+r+80,'CAUSES SMILING','BarlowCondensed-Bold',52,INK,'ms',460)
        x=720;q.text(x,820,'DANGER','BarlowCondensed-Bold',110,q.on(ORNG,TONER),'ls',900)
        for i,t in enumerate(('Harmless on its own. Do not combine with any other product in your bathroom cabinet.','Side effects include a fixed grin, fits of giggling and a sudden interest in the colour purple.','Do not put it on your face, your hair or your parade balloons, whatever the advertisement says.')):
            q.para(x,910+i*190,t,'BarlowCondensed-Medium',54,W-x-90,INK,1.2)
        q.lines([(80,1500,W-80,1500)],INK,5)
        q.text(80,1590,'FIRST AID','BarlowCondensed-Bold',66,q.on(JGRN,TONER),'ls',600)
        for i,t in enumerate(('If you catch yourself smiling, stop.','Keep a straight face for ten minutes. Breathe through your nose.','Do not accept free money from a parade float.','Call the police. Then call someone who can fly.')):
            q.text(80,1690+i*84,str(i+1)+'.','BarlowCondensed-Bold',56,INK,'ls');q.text(160,1690+i*84,t,'BarlowCondensed-Medium',56,INK,'ls',W-260)
        q.block(80,2050,W-80,2210,JGRN,8,1.);q.text(W/2,2150,'COMBINATIONS KNOWN TO THE GOTHAM GLOBE ONLY','BarlowCondensed-Bold',62,q.on(CREAM,TONER),'ms',W-220)
        Y=2260;q.text(80,Y+60,'Shift supervisor','BarlowCondensed-Medium',46,GREY,'ls',400);q.hand(450,Y+60,'J. Napier','ReenieBeanie',96,PURP,-3,4,w=500)
        q.hand(W-90,Y+70,'ha!','PermanentMarker',110,PURP,-12,6,w=300,a='r')
    p.slip(1240,1300,1900,2380,-1.5,CREAM,lab,41)
    p.photo(S('grin'),(.1,.0,.9,1),760,500,640,2930,-4,1.0,border=20,tapes=((0,-1,90),))
    p.photo(S('balloon'),(.0,.0,1,1),760,428,1620,2990,3,1.0,border=20,tapes=((0,-1,86),))
    def note(q):
        q.text(260,90,'GOTHAM GLOBE','PlayfairSC-Black',40,INK,'ms',460);q.hand(260,190,'who made this?','ReenieBeanie',80,BIRO,-2,3,w=460,a='m')
    p.slip(2100,2560,520,250,7,(248,244,214),note,43)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,p.on(DPURP,TONER),4,10)
    by=400
    p.block(30,by,CW-30,by+90,GOLD,0,1.)
    if p.low:p.lines([(30,by,CW-30,by),(30,by+90,CW-30,by+90)],INK,4)
    p.lines([(30,by+14,CW-30,by+14),(30,by+76,CW-30,by+76)],p.on((160,120,30),TONER),3)
    x0,x1,y0,y1=80,440,70,500
    p.block(x0,y0,x1,y1,(60,60,66),22,1.);p.box(x0,y0,x1,y1,INK,5,22)
    p.lines([(x0+16,y0+16,x1-16,y0+16)],p.on((110,110,118),TONER),3)
    p.cut(S(c['st']),c['crop'],280,280,260,300,lambda d,w,h:d.rounded_rectangle((0,0,w,h),20,fill=255),0,c['g'])
    p.box(120,160,400,440,p.on(GOLD,TONER),5,20)
    p.block(x0-6,y0-6,x1+6,140,(44,44,50),22,1.);p.box(x0-6,y0-6,x1+6,140,INK,4,22)
    p.draw(lambda d:d.ellipse((260-24,115-24,260+24,115+24),fill=None if p.low else 255,outline=255,width=5),p.on(GOLD,TONER),1.)
    p.lines([(500,300,CW-80,300)],INK,3)
    p.text(500,360,c['tag']+'. '+c['n'].upper(),'BarlowCondensed-Bold',38,p.on(PURP,TONER),'ls',600)
    p.text(CW-80,460,'POUCH No. '+str(k+1),'BarlowCondensed-Bold',36,p.on(INK,TONER) if p.low else INK,'rs',400)
def back(p,k,c):
    p.block(0,0,CW,30,PURP,0);p.block(0,30,CW,44,GOLD,0)
    p.text(60,150,'In the pouch tonight','Limelight',62,INK,'ls',700);p.text(CW-60,146,c['n'],'BarlowCondensed-Bold',40,p.on(PURP,TONER),'rs',360)
    p.lines([(60,178,CW-60,178)],INK,4)
    job(p,c,60,250,1060,48,'BarlowCondensed-Medium');p.text(60,515,'Tell no one. Not even the butler.','DMSerifDisplay',34,p.on(PURP,TONER),'ls',1060)
JK=[[('Why did the bat miss the train?','It spent too long hanging around.'),('Why did the tomato blush?','It saw the salad dressing.'),('What do you call cheese that is not yours?','Nacho cheese.'),('Why don\'t eggs tell jokes?','They would crack each other up.'),('What did the grape do when it got stepped on?','Let out a little wine.'),('Why are skeletons so calm?','Nothing gets under their skin.'),('What do you call a sleeping bull?','A bulldozer.'),('Why did the biscuit go to the doctor?','It was feeling crummy.')],
 [('Why don\'t scientists trust atoms?','They make up everything.'),('What do you call a fish with no eyes?','A fsh.'),('What did the ocean say to the beach?','Nothing. It just waved.'),('Why did the bicycle fall over?','It was two tired.'),('What do you call a belt made of watches?','A waist of time.'),('Why couldn\'t the pony sing?','It was a little hoarse.'),('What do you call a dinosaur having a nap?','A dino-snore.'),('Why did the golfer pack two pairs of trousers?','In case he got a hole in one.')]]
def card(p,n):
    c1=(PURP,JGRN)[n]
    p.block(0,0,250,GH,c1,0,1.,0)
    if p.low:p.lines([(250,0,250,GH)],INK,5)
    p.text(150,GH-120,'BAD JOKES','Limelight',150,p.on(CREAM,TONER),'ls',GH-300,rot=90)
    x=330
    p.text(x,170,'If they smile, you score','DMSerifDisplay',84,INK,'ls',1250)
    p.text(x,240,'A GAME FOR TWO. NO LAUGHING ALLOWED. GOOD LUCK','BarlowCondensed-Bold',40,c1,'ls',1250)
    p.para(x,320,'Take turns reading one joke out to your partner, face perfectly straight. If they smile, even a little, you score one. If they laugh out loud, you score two. First to five picks the film. The Joker always scores double.','DMSerifDisplay',42,1240,INK,1.3)
    y=640
    for i,(a,b) in enumerate(JK[n]):
        yy=y+i*128;p.text(x,yy,str(i+1),'Limelight',54,c1,'ls');p.text(x+70,yy,a,'BarlowCondensed-Bold',46,INK,'ls',1180);p.text(x+70,yy+52,b,'DMSerifDisplay',40,GREY,'ls',1180)
    p.box(x-10,1700,GW-80,2040,INK,4,10)
    p.text(x+20,1770,'BATS FOR THE FOOD. FILL THEM IN, ONE TO FIVE','BarlowCondensed-Bold',40,c1,'ls',1200)
    for i in(0,1):
        for q in range(5):bat(p,966+q*126,DISH['y'][i]-14,54,INK,False,3)
    p.text(x,2130,'SCORE','Limelight',56,INK,'ls')
    for j,s in enumerate(('YOU','THEM')):
        yy=2130+j*110 if False else 2130;xx=620+j*520;p.text(xx,yy,s,'BarlowCondensed-Bold',40,INK,'ls',160)
        for q in range(5):p.box(xx+130+q*64,yy-44,xx+180+q*64,yy+6,INK,3,6)
    p.text(x,2290,'Keep a straight face. It is harder than it looks.','DMSerifDisplay',40,c1,'ls',1250)
IST=['parade','float','balloon','car','cave','city'];ICR=[(.0,.0,1,1),(.0,.05,1,.95),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.25,1.0,1.0,1.3,1.3,1.4]
NB=['Float number one','Float number two','Balloon number three','Float number four','Float number five','Float number six']
def invite(k):
    p=Page(IW,IH,NIGHT,1040+k,tex='Paper006',amt=.5);p.CREDIT=SHORT
    def n(q):
        q.block(0,0,900,190,DPURP,0,1.);q.text(450,90,'CITY OF GOTHAM','PlayfairSC-Black',70,q.on(GOLD,TONER),'ms',820);q.text(450,155,'PUBLIC NOTICE','BarlowCondensed-Bold',44,q.on(CREAM,TONER),'ms',820)
        q.text(450,300,'200th anniversary','DMSerifDisplay',84,INK,'ms',820);q.text(450,390,'PARADE AND DINNER','Limelight',78,q.on(PURP,TONER),'ms',820)
        q.photo(S(IST[k]),ICR[k],720,405,450,650,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
        q.text(450,900,'Dinner and a film. Free money not guaranteed.','DMSerifDisplay',38,INK,'ms',820)
        q.lines([(140,1030,760,1030)],INK,3)
        for y,s in((1210,'HOST'),(1330,'WHEN')):q.text(60,y,s,'BarlowCondensed-Bold',34,GREY,'ls',200);q.lines([(200,y+12,840,y+12)],INK,3)
        q.text(450,1420,'RIDING ON '+NB[k].upper()+' AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',30,q.on(JGRN,TONER),'ms',820)
        q.text(450,1490,'By order of the Mayor. Balloons at your own risk.','DMSerifDisplay',34,GREY,'ms',820)
    p.slip(540,970,900,1560,-1,CREAM,n,1050+k)
    for i in range(6):bat(p,140+i*160,1850,52,(170,170,190),True)
    return p
TABLE=(30,30,40);ORDER='joker|gin sour|flugelheim|manor|popcorn|reuben|bat-shaped'
META={'host':'the one who keeps a straight face','door':('Door sign: the Flugelheim Museum','The Flugelheim Museum of Art, members\' dining room: please do not paint over the art, guests arriving through the skylight use the stairs. Batman tonight.'),'show':('The Smylex drum label','The Axis Chemicals drum label for Smylex: harmless on its own, deadly in combination, side effects a fixed grin, first aid keep a straight face'),'place':('Utility belt pouch place cards with a secret job','Six utility belt pouches with a photo on the front and a secret job inside'),'game':('Bad jokes','Read a terrible joke to your partner with a straight face and score if they smile, then bats for the food'),'whole':'The Batman kit laid out flat: the Flugelheim Museum door sign, the Smylex drum label, utility belt pouch place cards, a bad jokes card and a Gotham 200th anniversary parade notice','inside':['A Flugelheim Museum sign for the door','The Smylex drum label from Axis Chemicals','A utility belt pouch and a secret job for each guest','A bad jokes card for every two guests','A Gotham parade notice for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
