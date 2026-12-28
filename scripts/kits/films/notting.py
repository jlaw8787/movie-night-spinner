"""Notting Hill (1999). William Thacker runs a travel bookshop on Portobello Road that nobody buys from, until the most famous film star in the world walks in, and later gets orange juice down her top.
Showpiece: the travel bookshop till receipt for that day, takings and all. Door: the shop's hand-lettered back in five minutes sign. Place: the blue front door. Game: the last brownie, saddest story wins it. Invite: a press junket schedule, five minutes each."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Notting Hill (1999)";KEY='notting-hill-1999';PRE='nh'
STILLS={
 'will':(29,),
 'anna':(20,),
 'rufus':(41,),
 'shop':(46,),
 'bench':(17,),
 'press':(7,),
 'beret':(40,),
 'counter':(31,),
 'kitchen':(22,),
 'junket':(39,),
 'girl':(24,),
 'savoy':(43,)
}
CREDIT="Notting Hill (1999), PolyGram Filmed Entertainment and Working Title Films. Still via TMDB.";SHORT='Notting Hill (1999). Still via TMDB.'
INK=(28,30,38);BLUE=(32,70,140);DBLUE=(22,48,96);BRASS=(196,158,72);CREAM=(248,244,234);PINK=(226,150,160);MINT=(170,210,190);CARD=(206,172,122);CHOC=(92,54,34);ORANGE=(232,130,30);STUCCO=(244,240,230)
S=lambda i:f'nh-{i}'
CAST=[dict(n='William Thacker',st='will',crop=(0.5,0.0,0.95,0.8),g=1.05,job='You run a travel bookshop that sells almost nothing. Apologise for things that were not your fault. Offer one guest everything in your kitchen, one thing at a time.'),
 dict(n='Anna Scott',st='anna',crop=(0.18,0.04,0.7,0.96),g=1.05,job='You are the most famous person at this table and you would rather not talk about it. If anyone asks about your work, change the subject to books.'),
 dict(n='Rufus the Thief',st='rufus',crop=(0.56,0.02,0.92,0.66),g=1.1,job='You are a very bad shoplifter. Try to take something small off the table without anyone seeing. If you are caught, put it back and say sorry.'),
 dict(n='The Travel Bookshop',st='shop',crop=(0.02,0.04,0.56,1.0),g=1.05,job='You sell travel books, not many. Recommend a holiday to everyone at the table. Whatever guide they want, say this other one is better.'),
 dict(n='The Garden Bench',st='bench',crop=(0.06,0.2,0.94,1.0),g=1.05,job='You sit in a private garden that people climb into at night. Every time someone gets up from the table, ask if they had permission.'),
 dict(n='The Press',st='press',crop=(0.0,0.0,0.46,0.86),g=1.1,job='You want a quote. Ask one guest how long they are staying. Whatever they say, ask the question again, a bit louder.')]
stock=lambda k:STUCCO
NAME=dict(x=640,y=320,w=470,s=104)
GSTOCK=[CREAM,(244,240,246)]
DISH=dict(x=130,y=(2156,2246),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1222,w=600,s=96,f='felt',rot=-1,col=[22,48,96],a='m'),host=dict(x=330,y=1530,w=560,s=72),day=dict(x=330,y=1640,w=300,s=72),time=dict(x=780,y=1640,w=180,s=72))
def brownie(p,x,y,s=30):
    """a square of brownie, a little crackled on top"""
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-s,y-s*.8,x+s,y+s*.8),5,fill=255),CHOC,1.)
    p.draw(lambda d:d.rounded_rectangle((x-s,y-s*.8,x+s,y+s*.8),5,outline=255,width=4),p.on((60,34,20),TONER))
    p.draw(lambda d:[d.line((x-s*.6,y-s*.3,x-s*.1,y-s*.1),fill=255,width=3),d.line((x+s*.1,y+s*.2,x+s*.6,y),fill=255,width=3),d.line((x-s*.3,y+s*.4,x,y+s*.2),fill=255,width=3)],p.on((150,100,70),TONER))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (176,206,196),1101,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.draw(lambda d:d.ellipse((1220,90,1260,130),fill=255),p.on((90,90,96),TONER))
    p.lines([(1240,110,560,420),(1240,110,1920,420)],p.on((120,96,70),TONER),5)
    def sign(q):
        q.box(14,14,q.W-14,q.H-14,q.on((150,116,74),TONER),3,8)
        for x in(320,1480):q.draw(lambda d,x=x:d.ellipse((x-22,40,x+22,84),outline=255,width=5),(90,70,50))
        q.hand(900,370,'BACK IN',font='PermanentMarker',size=230,col=INK,seed=3,a='m',w=1500)
        q.hand(900,640,'5 MINUTES',font='PermanentMarker',size=230,col=INK,seed=4,a='m',w=1560)
        q.hand(900,830,'gone to get orange juice. sorry. W.',font='PermanentMarker',size=84,col=(170,40,40),seed=5,a='m',w=1500)
    p.slip(1240,880,1800,960,-2,CARD,sign,1103)
    p.photo(S('counter'),(.0,.0,1,1),1800,1012,1240,2060,1.2,1.05,border=24,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Travel books. Very few customers.','Shoplifters will be asked, nicely, to stop.','Orange juice is for drinking, not wearing.')):p.text(1240,2800+i*130,t,'IMFell',96,INK,'ms',2100)
    p.text(1240,3360,'NOTTING HILL TONIGHT, WITH DINNER','Cinzel',84,p.on(DBLUE,TONER),'ms',2200,wt=700,sp=10)
    return p.out('door-black' if low else 'door')
REC=[('1','TRAVEL GUIDE, THE GOOD ONE','12.99'),('1','THE OTHER GUIDE','NO SALE'),('1','BOOK, NEARLY STOLEN','PUT BACK'),('','',''),('','PAID OUT: ORANGE JUICE','1.00'),('','PAID OUT: NEW SHIRT','N/A'),('','',''),('','CUSTOMERS TODAY','2'),('','OF WHICH FAMOUS','1'),('','OF WHICH THIEVES','1')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (30,60,118),1103,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    def rec(q):
        q.text(450,170,'THE TRAVEL','IMFell',112,INK,'ma',820);q.text(450,290,'BOOKSHOP','IMFell',124,INK,'ma',820)
        q.text(450,450,'PORTOBELLO ROAD, LONDON W11','CourierPrime-Regular',40,INK,'ma',820)
        q.text(450,510,'TRAVEL BOOKS ONLY. NO GUIDES TO','CourierPrime-Regular',38,INK,'ma',820);q.text(450,560,'ANYWHERE NOBODY WANTS TO GO.','CourierPrime-Regular',38,INK,'ma',820)
        q.lines([(70,640,830,640)],INK,3);q.text(70,700,'TILL 1   ASST: WILL','CourierPrime-Bold',42,INK,'la');q.text(830,700,'SAT','CourierPrime-Bold',42,INK,'ra')
        q.lines([(70,780,830,780)],INK,3)
        y=850
        for n,a,b in REC:
            if a:q.text(70,y,n,'CourierPrime-Regular',42,INK,'la');q.text(120,y,a,'CourierPrime-Regular',40,INK,'la',520);q.text(830,y,b,'CourierPrime-Bold',40,INK,'ra',190)
            y+=88
        q.lines([(70,y+10,830,y+10)],INK,3)
        q.text(70,y+100,'TAKINGS','CourierPrime-Bold',60,INK,'la');q.text(830,y+100,'£12.99','CourierPrime-Bold',60,INK,'ra')
        q.text(70,y+180,'CASH','CourierPrime-Regular',42,INK,'la');q.text(830,y+180,'15.00','CourierPrime-Regular',42,INK,'ra')
        q.text(70,y+250,'CHANGE','CourierPrime-Regular',42,INK,'la');q.text(830,y+250,'2.01','CourierPrime-Regular',42,INK,'ra')
        q.lines([(70,y+320,830,y+320)],INK,3)
        for i,t in enumerate(('NO REFUNDS. NO EXCHANGES.','NO SIGNED COPIES, SORRY.','THANK YOU FOR SHOPPING.','PLEASE COME BACK. ANY TIME.')):q.text(450,y+400+i*64,t,'CourierPrime-Regular',40,INK,'ma',820)
        q.hand(450,y+820,'she came back.',size=130,col=(170,40,40),seed=21,w=760,a='m')
    p.slip(720,1560,900,2800,-2.5,(250,249,244),rec,1111,torn=True)
    p.photo(S('beret'),(.0,.0,1,1),1060,596,1780,820,3,1.05,border=18,tapes=((0,-1,88),))
    p.hand(1760,1250,'the first visit. one guide sold.',size=74,col=p.on((236,232,220),TONER),seed=7,a='m',w=1000)
    p.photo(S('shop'),(.0,.0,1,1),1000,1140,1760,2060,-2.5,1.05,border=18,tapes=((0,-1,92),))
    p.hand(1760,2780,'the last visit. no sale.',size=74,col=p.on((236,232,220),TONER),seed=8,a='m',w=1000)
    p.text(1240,3360,'One travel guide, one orange juice, a great deal of apologising.','IMFell',72,p.on((236,232,220),TONER),'ms',2200)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    B=p.on(BLUE,TONER)
    if not p.low:p.block(40,0,560,F,BLUE,0,1.)
    else:p.box(40,4,560,F-4,TONER,5)
    p.box(80,30,520,F-30,p.on(DBLUE,TONER),5,4)
    p.photo(S(c['st']),c['crop'],300,300,300,215,(-1.5,1,-1,1.5,-1,1)[k],c['g'],border=10,credit=False)
    p.box(120,400,480,500,p.on(DBLUE,TONER),4,4)
    if not p.low:p.block(220,430,380,458,BRASS,5,1.)
    p.box(220,430,380,458,p.on((120,90,40),TONER),3,5)
    p.draw(lambda d:d.ellipse((488,250,512,274),fill=255),p.on(BRASS,TONER))
    p.text(640,150,'NOTTING HILL, W11','Cinzel',36,p.on(DBLUE,TONER),'ls',470,wt=700,sp=4)
    p.lines([(640,350,CW-60,350)],INK,3)
    p.text(640,412,c['n'].upper(),'Cinzel',34,INK,'ls',470,wt=700,sp=2)
    p.text(640,466,'Please knock. The bell is broken.','IMFell',34,INK,'ls',470)
def back(p,k,c):
    p.text(60,128,'Through the blue door','IMFell',64,p.on(BLUE,TONER),'ls',720);p.text(CW-60,124,c['n'].upper(),'Cinzel',28,INK,'rs',380,wt=700,sp=2)
    p.lines([(60,158,CW-60,158)],INK,3)
    job(p,c,60,236,1060,46,'IMFell')
    p.text(60,505,'Keep it quiet. There may be photographers outside.','IMFell',34,p.on(BLUE,TONER),'ls',1060)
PR=[('Your worst haircut','Say who did it, if you dare.'),('A holiday that went wrong','Weather, food or people.'),('The worst present you ever got','Bonus point if you still own it.'),('A time you got soaked','Rain, sprinklers or a drink.'),('The worst job you ever had','Include the hat, if there was one.'),('Something you said to the wrong person','Keep it kind.')]
def card(p,n):
    c1=(BLUE,(170,60,80))[n];c2=((170,60,80),BLUE)[n]
    p.text(830,230,'The Last Brownie','Yellowtail',190,c1,'ms',1500)
    p.text(830,310,'THE SADDEST STORY WINS IT. FOR THE WHOLE TABLE','Cinzel',38,INK,'ms',1480,wt=700,sp=3)
    p.para(110,400,'Six rounds. Read the prompt out. Everyone tells a short true story that fits, a minute at most. On three, the table points at the saddest. Write the winner on the line. Ring the circle if it was you. Most rings wins the last brownie.','IMFell',46,1440,INK,1.3)
    y=700
    for r,(a,b) in enumerate(PR):
        yy=y+r*215
        p.text(110,yy+70,str(r+1),'Cinzel',90,c2,'ls',wt=700)
        p.text(220,yy+50,a,'IMFell',54,INK,'ls',1000);p.text(220,yy+110,b,'IMFell',38,(90,90,96),'ls',1000)
        p.text(220,yy+165,'WINNER','Cinzel',28,INK,'ls',wt=700,sp=3);p.lines([(400,yy+170,1180,yy+170)],(130,130,130),2)
        p.draw(lambda d,yy=yy:d.ellipse((1340,yy+20,1520,yy+180),outline=255,width=4),c1)
        p.text(1430,yy+110,'MINE?','Cinzel',28,(160,160,160),'ms',wt=700,sp=3)
        if r<5:p.lines([(110,yy+205,1550,yy+205)],(200,200,200),2)
    p.box(100,2040,1560,2300,INK,4,12)
    p.text(130,2094,'BROWNIES FOR THE FOOD, OUT OF FIVE','Cinzel',30,c1,'ls',900,wt=700,sp=3)
    for i in(0,1):
        for q in range(5):brownie(p,1110+q*88,DISH['y'][i]-12,30)
IST=['junket','beret','kitchen','bench','girl','savoy'];ICR=[(.0,.0,1,.8),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.05,1.05,1.05,1.05,1.05]
INT=['five minutes each, strictly','no photographs, please','we have apricots in honey','bring a jumper for the garden','tea or something stronger','you may ask one question']
def invite(k):
    p=Page(IW,IH,(236,232,222),1140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(0,0,IW,150,DBLUE,0,1.)
    p.text(540,100,'PRESS JUNKET','Cinzel',64,CREAM,'ms',900,wt=700,sp=14)
    p.text(540,240,'Interviews in the hotel suite','IMFell',58,INK,'ms',900)
    p.text(540,300,'FIVE MINUTES EACH. PLEASE DO NOT OVERRUN','JosefinSans',30,(170,60,80),'ms',900,wt=700,sp=4)
    p.photo(S(IST[k]),ICR[k],640,360,540,580,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,880,'Dinner and a film. Nobody has seen it yet.','IMFell',46,INK,'ms',860)
    p.lines([(120,950,960,950)],INK,2)
    for y,a,b in((1030,'6.45','Television, then radio'),(1100,'6.50','Horse and Hound')):p.text(140,y,a,'CourierPrime-Bold',40,INK,'ls');p.text(300,y,b,'CourierPrime-Regular',40,INK,'ls',640)
    p.text(140,1240,'7.00','CourierPrime-Bold',40,INK,'ls')
    p.lines([(300,1250,940,1250)],INK,2)
    p.text(540,1330,'APPEARING AS '+CAST[k]['n'].upper(),'JosefinSans',32,(170,60,80),'ms',860,wt=700,sp=3)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(140,y,s,'JosefinSans',30,INK,'ls',140,wt=700);p.lines([(320,y+16,940,y+16)],INK,2)
    p.hand(540,1780,INT[k],'WaitingfortheSunrise',48,PENCIL,.5,k,760,'m')
    return p
TABLE=(30,52,86);ORDER='brownie|orange juice|tarragon|spike|brie'
META={'host':'the one who owns the bookshop','door':('Door sign: back in five minutes','The bookshop\'s hand-lettered cardboard sign hanging on a string: back in 5 minutes, gone to get orange juice. Travel books, very few customers. Notting Hill tonight.'),'show':('The bookshop till receipt','The travel bookshop\'s till receipt from that Saturday: one good guide sold, one book put back by a thief, one orange juice paid out, two customers, one of them famous, and a note at the bottom: she came back'),'place':('Blue door place cards with a secret job','Six blue front doors with the photo in the glass and a brass letterbox, the name on the wall beside it, and your instructions on the back'),'game':('The last brownie','Six rounds of sad but true stories, the table points at the saddest, most rounds gets the real last brownie, with brownies for the food'),'whole':'The Notting Hill kit laid out flat: the back in five minutes sign, the bookshop till receipt, blue door place cards, the last brownie card and a press junket invite','inside':['A back in five minutes sign for the door','The travel bookshop till receipt','A blue door and a secret job for each guest','A last brownie card for every two guests','A press junket schedule for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
