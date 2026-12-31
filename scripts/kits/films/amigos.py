"""Three Amigos! (1986). Three silent film stars mistake a real call for help from a Mexican village for a booking, and ride down to put on a show.
Showpiece: the telegram. Door: the Santo Poco welcome. Place: silent film lobby cards. Game: silent picture. Invite: a fiesta invitation."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Three Amigos! (1986)";KEY='three-amigos-1986';PRE='amg'
STILLS={'trio':(1,),'carmen':(8,),'ride':(5,),'wall':(2,),'town':(4,),'desert':(9,),'guns':(7,)
}
CREDIT="Three Amigos! (1986), Orion Pictures. Still via TMDB.";SHORT='Three Amigos! (1986). Still via TMDB.'
INK=(34,28,24);RED=(196,36,40);SILVER=(176,176,180);SAND=(236,214,170);TEAL=(30,120,124);PINK=(222,70,130);CREAM=(250,244,228)
S=lambda i:f'amg-{i}'
CAST=[dict(n='Lucky Day',st='trio',f=(.3,.24,.38),job='You are the leader. Make a big speech before anyone eats.'),
 dict(n='Dusty Bottoms',st='trio',f=(.5,.22,.36),job='You love a song. Start one up when the dessert comes out.'),
 dict(n='Ned Nederlander',st='trio',f=(.7,.29,.38),job='You are the fastest draw in the room. Be first to pass every plate.'),
 dict(n='Carmen',st='carmen',f=(.5,.24,.46),job='You sent for help and got a show. Keep the night on track, no matter what.'),
 dict(n='The Amigos, Riding In',st='ride',f=(.5,.4,.9),job='You are three riders at once. Make the sound of hooves when food arrives.'),
 dict(n='The Village',st='town',f=(.6,.5,.95),job='You are the whole town of Santo Poco. Cheer for every person who sits down.')]
stock=lambda k:(CREAM,(240,236,226),CREAM,(240,236,226),CREAM,(240,236,226))[k]
NAME=dict(x=590,y=330,w=520,s=118)
GSTOCK=[CREAM,(244,232,210)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=900,w=760,s=110,f='felt',rot=-1,col=[34,28,24],a='m'),host=dict(x=380,y=1480,w=560,s=74),day=dict(x=380,y=1600,w=320,s=74),time=dict(x=800,y=1600,w=180,s=74))
def hat(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.ellipse((x-26*s,y,x+26*s,y+12*s),outline=255,width=3),d.chord((x-12*s,y-22*s,x+12*s,y+14*s),180,360,outline=255,width=3)),col,1.)
def flags(p,y,low):
    C=(PINK,TEAL,(240,180,40),RED,(120,70,170))
    for i in range(12):
        x=i*214;col=C[i%5]
        if low:p.draw(lambda d:d.polygon([(x,y),(x+200,y),(x+200,y+150),(x+100,y+200),(x,y+150)],outline=255,width=4),TONER,1.)
        else:p.draw(lambda d:d.polygon([(x,y),(x+200,y),(x+200,y+150),(x+100,y+200),(x,y+150)],fill=255),col,1.)
    p.lines([(0,y,2480,y)],INK,5)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else SAND,7501,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    flags(p,120,low)
    p.text(1240,620,'BIENVENIDOS A','Rye',120,p.on(RED,TONER),'ms',2100)
    p.text(1240,880,'SANTO POCO','Rye',260,INK,'ms',2200)
    p.text(1240,1040,'POPULATION: SMALL. APPETITE: LARGE','Oswald',80,INK,'ms',2100,wt=600)
    p.photo(S('desert'),(0,0,1,1),1500,844,1240,1680,-1.2,1.05,border=22,tapes=((-.9,-1,-20),(.9,-1,20)))
    p.text(1240,2370,'Tonight: a fiesta','Rye',150,p.on(TEAL,TONER),'ms',2100)
    for i,t in enumerate(('Hats are welcome. Big hats are very welcome.','Horses wait outside.','Three Amigos! tonight, with dinner')):p.text(1240,2620+i*170,t,'Oswald',88,INK,'ms',2100)
    flags(p,3180,low)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (232,224,190),7503,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    p.block(160,160,2320,3360,(250,250,250) if low else (244,236,204),6);p.box(160,160,2320,3360,INK,4,6)
    p.text(300,380,'TELEGRAM','Rye',190,INK,'ls',1300)
    p.text(2180,330,'NO. 1916','CourierPrime-Bold',60,INK,'rs',600);p.text(2180,420,'SANTO POCO, MEXICO','CourierPrime-Bold',50,INK,'rs',900)
    p.lines([(260,480,2220,480),(260,494,2220,494)],INK,4)
    p.text(300,600,'TO: THE THREE AMIGOS, HOLLYWOOD','CourierPrime-Bold',64,INK,'ls',1900)
    if not p.low:
        for i in range(9):p.block(300,780+i*150,2180,860+i*150,(252,250,240),2)
    L=['YOU ARE INVITED TO DINNER STOP','BRING YOUR BIG HATS STOP','FIRST BLACK BEAN TOSTADAS AND GRILLED CORN STOP','SALSA FROM THE BUSH THAT SINGS STOP','BIRTHDAY TACOS AND RED CHILLI ENCHILADAS STOP','A GREAT MANY CHURROS STOP','LIME COOLERS FOR THE THIRSTY STOP','THEN A FILM WITH YOU IN IT STOP','PAYMENT IN APPLAUSE STOP CARMEN']
    for i,t in enumerate(L):p.text(320,840+i*150,t,'CourierPrime-Bold',62,INK,'ls',1840)
    p.photo(S('carmen'),(0,0,1,1),800,450,800,2680,-2.5,1.05,border=16,tapes=((0,-1,-5),))
    p.photo(S('wall'),(0,0,1,1),800,450,1700,2700,2,1.05,border=16,tapes=((0,-1,6),))
    p.stamp('RECEIVED. MISREAD COMPLETELY',1240,3170,-5,90,RED)
    return p.out('show-black' if low else 'show')
def scroll(p,x0,y0,x1,y1):
    p.box(x0,y0,x1,y1,p.on(SILVER,TONER),10,4);p.box(x0+18,y0+18,x1-18,y1-18,INK,3,4)
    for cx,cy in((x0,y0),(x1,y0),(x0,y1),(x1,y1)):p.draw(lambda d:d.ellipse((cx-22,cy-22,cx+22,cy+22),outline=255,width=6),INK,1.)
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(28,24,22),0)
    p.cut(S(c['st']),face(c['f'],.8),300,375,260,F//2+10,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,1.05,sat=.0)
    scroll(p,100,F//2-190,420,F//2+210)
    p.block(520,190,1130,360,CREAM,4)
    p.text(825,130,'NOW SHOWING, STARRING','Rye',38,p.on(SILVER,TONER),'ms',600)
    p.text(825,440,c['n'],'Rye',40,p.on(CREAM,TONER),'ms',600)
def back(p,k,c):
    p.box(26,26,CW-26,F-26,INK,4,4);p.text(CW/2,120,'Stage directions: '+c['n'],'Rye',46,p.on(RED,TONER),'ms',1040);job(p,c,80,170,1020,58,'CourierPrime-Regular');p.text(CW/2,496,'Not in the script. Tell nobody.','CourierPrime-Regular',40,INK,'ms',1000)
def card(p,n):
    c1=(RED,TEAL)[n];c2=(TEAL,RED)[n]
    p.text(90,240,'Silent picture','Rye',120,c1,'ls',1480)
    p.text(90,360,'ACT THE SCENE. NO WORDS. THE TABLE GUESSES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the star. Pick a scene from the list in secret and act it like an old silent film: big faces, big arms, no sound at all. The first person to guess the scene scores, and so do you. Nobody gets it in a minute and nobody scores.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['A cowboy whose horse will not move','Someone tied to the train tracks','A bank robber who trips on the way out','A rider who falls asleep in the saddle','A singer who forgets the words','A shootout where nobody can aim']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'HATS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,140,120),2)
        for q in range(5):hat(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes. In costume.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,CREAM,7540+k,amt=.25);p.CREDIT=SHORT
    C=(PINK,TEAL,(240,180,40),RED,(120,70,170))
    for i in range(6):x=i*180;p.draw(lambda d:d.polygon([(x,0),(x+180,0),(x+180,150),(x+90,200),(x,150)],fill=255),C[(i+k)%5],1.)
    p.text(540,400,'FIESTA','Rye',170,RED,'ms',960);p.text(540,520,'You are invited to Santo Poco','Oswald',52,INK,'ms',960,wt=600)
    p.lines([(160,920,920,920)],INK,3)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],.8),360,450,540,1180,(1.5,-1.5,1,-1,1.5,-1)[k],1.05,border=12,credit=False)
    for y,s in((1480,'HOST'),(1600,'WHEN')):p.text(110,y,s,'Rye',40,INK,'ls',220);p.lines([(330,y+14,980,y+14)],INK,3)
    p.text(540,1780,'With '+CAST[k]['n']+'. Three Amigos!, after dinner.','Oswald',46,TEAL,'ms',920)
    return p
TABLE=(60,40,30);ORDER="tostadas|grilled corn|salsa|birthday tacos|enchiladas|churros|lime coolers"
META={'host':'a brave young woman from a small Mexican village','door':('Door sign: welcome to Santo Poco','A village welcome with paper flags and a still of the three amigos in the desert. Tonight: a fiesta.'),'show':('The telegram','The telegram that started it all, with the night\'s dinner as the message, stop by stop'),'place':('Silent film lobby place cards','Six lobby cards with a black and white still in a silver frame, and stage directions on the back'),'game':('Silent picture','Act out a silent film scene with no words until someone guesses, then hats for the food'),'whole':'The Three Amigos! kit laid out flat: a Santo Poco door sign, the telegram, lobby card place cards, a silent picture game card and a fiesta invitation','inside':['A Santo Poco welcome for the door','The telegram','A lobby card and stage directions for each guest','A silent picture card for the table',"A fiesta invitation for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
