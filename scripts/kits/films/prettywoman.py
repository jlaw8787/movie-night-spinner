"""Pretty Woman (1990). A week in the penthouse, a lot of shopping, and a very long bath.
Showpiece: the hotel bill. Door: do not disturb, bath in progress. Place: brass room key tags. Game: the place setting lesson, which fork is which. Invite: an opera ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Pretty Woman (1990)';KEY='pretty-woman-1990';PRE='prettywoman'
STILLS={
 'vivian':(47,),
 'pair':(24,),
 'wig':(11,),
 'bags':(44,),
 'bath':(37,),
 'shop':(16,),
 'polo':(45,),
 'opera':(32,),
 'street':(3,),
 'robe':(17,),
 'flowers':(49,)
}
CREDIT='Pretty Woman (1990), Touchstone Pictures. Still via TMDB.';SHORT='Pretty Woman (1990). Still via TMDB.'
INK=(28,24,26);RED=(176,28,40);GOLD=(184,144,66);CREAM=(248,244,234);BRASS=(214,182,108);NAVY=(30,36,64)
S=lambda i:f'prettywoman-{i}'
CAST=[dict(n='Vivian',st='vivian',crop=(0.2,0.0,0.8,1),g=1.15,job='You say exactly what you think. Laugh far too loud at one thing. Tell one guest they work on commission.'),
 dict(n='Edward',st='pair',crop=(0.6,0.0,1,1),g=1.1,job='You are very rich and slightly afraid of heights. Be on the phone at the start. Take your shoes off by dessert.'),
 dict(n='The Blonde Wig',st='wig',crop=(0.5,0.0,0.95,1),g=1.05,job='You are only here for the first ten minutes. Make a big entrance, then be put away in a drawer.'),
 dict(n='The Necklace',st='vivian',crop=(0.33,0.7,0.67,1.0),g=1.2,job='You are on loan and everybody knows it. Snap shut on one guest\'s finger. Be returned by the end of the night.'),
 dict(n='The Shopping Bags',st='bags',crop=(0.38,0.25,0.95,1),g=1.05,job='Walk past the people who were rude to you. Say one word: huge. Then go and get dessert.'),
 dict(n='The Bubble Bath',st='bath',crop=(0.2,0.0,0.8,1),g=1.05,job='You take a long time. Hum something with your eyes closed. Do not come out when you are called.')]
stock=lambda k:CREAM
NAME=dict(x=430,y=372,w=560,s=118)
GSTOCK=[CREAM,(246,238,232)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1150,w=820,s=120,f='felt',rot=.3,col=[28,24,26],a='m'),host=dict(x=330,y=1560,w=670,s=96),day=dict(x=330,y=1680,w=400,s=96),time=dict(x=790,y=1680,w=220,s=96))
def door(low):
    p=Page(2480,3508,CREAM,161,low);p.CREDIT=CREDIT
    p.block(0,0,2480,560,RED,low=0)
    if not low:p.draw(lambda d:d.ellipse((1240-300,120-300,1240+300,120+300),fill=255),CREAM,1.)
    p.draw(lambda d:d.ellipse((1240-300,120-300,1240+300,120+300),outline=255,width=8),GOLD)
    if low:p.lines([(0,560,2480,560)],TONER,8)
    p.text(1240,820,'Do Not','Tangerine',330,INK,'ms',2200);p.text(1240,1080,'DISTURB','PlayfairSC-Black',260,RED,'ms',2200)
    p.text(1240,1220,'BATH IN PROGRESS. IT MAY BE A WHILE','Oswald',80,INK,'ms',2200,500,4)
    p.bleed(S('bath'),(.1,.0,.95,1),240,1330,2000,1200,1.05);p.box(240,1330,2240,2530,GOLD,10)
    for i,t in enumerate(('Room service, leave it by the door.','Strawberries, yes. Champagne, also yes.','Dinner is at eight. The forks are in order.')):p.text(1240,2720+i*120,t,'DMSerifDisplay',84,INK,'ms',2200)
    p.text(1240,3130,'PRETTY WOMAN TONIGHT, WITH DINNER','PlayfairSC-Black',104,RED,'ms',2240)
    p.hand(1240,3360,'knock and you can come in. sing and you can stay',size=120,col=BIRO,rot=-1.5,seed=4,a='m',w=2150);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(252,250,244),163,low,folds=(1170,2340));p.CREDIT=CREDIT;t=lambda x,y,s,z=54,c=INK,a='ls',w=None,f='CourierPrime-Regular':p.text(x,y,s,f,z,c,a,w)
    p.text(1240,260,'The Penthouse','Tangerine',230,RED,'ms',2000);p.text(1240,360,'BEVERLY HILLS. GUEST ACCOUNT','PlayfairSC-Black',62,INK,'ms',2000,sp=0)
    p.lines([(160,420,2320,420)],GOLD,5);p.lines([(160,436,2320,436)],GOLD,2)
    t(180,520,'GUEST: MR E. LEWIS AND GUEST',50,f='CourierPrime-Bold');t(2300,520,'STAY: ONE WEEK',50,a='rs',f='CourierPrime-Bold');t(180,590,'ROOM: PENTHOUSE. THE STAIRS ARE AT THE BACK',44)
    p.lines([(160,640,2320,640)],INK,3)
    I=[('Strawberries and champagne','They bring out the flavour.'),('Breakfast, in a robe','Eaten very fast. No complaints.'),('Bath, very long','Singing heard through the door.'),
       ('Etiquette lesson with the manager','Salad fork, dinner fork. No charge.'),('Black cocktail dress','Found with help from the manager.'),('Shopping, one street','An obscene amount. Shoes included.'),
       ('Necklace','On loan from the jeweller. Returned.'),('Polo, one afternoon','Brown polka dots. Very well received.'),('Opera, out of town','By private jet. Cried at the end.'),('Sports car, borrowed','Driven by the passenger. He cannot drive it.')]
    for i,(a,b) in enumerate(I):
        y=740+i*150;t(180,y,a,52,w=1100,f='CourierPrime-Bold');t(180,y+56,b,40,(110,100,100),w=1200);p.lines([(1500,y,2160,y)],(200,190,180),2);t(2300,y,('$','$$','$$','0','$$','$$$$$','LOAN','$','$$$','0')[i],52,a='rs',f='CourierPrime-Bold')
    p.lines([(160,2260,2320,2260)],INK,4);t(180,2350,'TOTAL',60,f='CourierPrime-Bold');t(2300,2350,'PAID IN FULL',60,RED,'rs',f='CourierPrime-Bold')
    p.photo(S('opera'),(.0,.0,1,1),760,500,620,2830,-3,1.15,border=28,tapes=((0,-1,90),))
    p.hand(1200,2690,'Sir, she is welcome back',size=96,col=BIRO,rot=-2,seed=3,w=1000);p.hand(1220,2800,'any time. B. Thompson,',size=96,col=BIRO,rot=-2,seed=4,w=1000);p.hand(1240,2910,'Manager',size=96,col=BIRO,rot=-2,seed=5,w=1000)
    p.hand(1200,3120,'please return the roses to the fire escape',size=80,col=RED,rot=2,seed=6,w=1100)
    t(1240,3380,'We hope you enjoyed your stay. Please leave the robe.',38,a='ms');return p.out('show-black' if low else 'show')
def front(p,k,c):
    def tag(d,w=CW,h=F):d.rounded_rectangle((40,40,w-40,h-40),210,fill=255)
    if not p.low:p.draw(tag,BRASS,1.,1.5)
    p.draw(lambda d:d.rounded_rectangle((40,40,CW-40,F-40),210,outline=255,width=7),GOLD if not p.low else TONER)
    p.draw(lambda d:d.ellipse((90,F//2-34,158,F//2+34),outline=255,width=10),INK)
    p.cut(S(c['st']),c['crop'],230,300,310,272,lambda d,w,h:d.ellipse((0,0,w-1,h-1),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((195,122,425,422),outline=255,width=6),INK)
    p.text(430,150,'PENTHOUSE','PlayfairSC-Black',58,INK,'ls',600);p.text(430,206,'as '+c['n'],'DMSerifDisplay',44,RED,'ls',600)
    p.lines([(430,392,1050,392)],INK,3);p.text(470,450,'IF FOUND, RETURN TO THE FRONT DESK','Oswald',26,INK,'ls',600,500,2)
    p.text(305,446,SHORT,'CourierPrime-Regular',12,(60,50,40),'ms',170)
def back(p,k,c):
    p.text(70,120,"Tonight you're",'DMSerifDisplay',50,INK,'ls');p.text(CW-70,124,c['n'],'PlayfairSC-Black',60,RED,'rs',640);p.lines([(70,150,CW-70,150)],GOLD,4)
    job(p,c,70,196,1040,52,'DMSerifDisplay');p.text(70,505,'Keep this between you and the front desk.','Oswald',32,GOLD,'ls',wt=500)
U=['Salad fork','Dinner fork','Dinner knife','Soup spoon','Oyster fork','Dessert spoon','Water glass','Wine glass']
POS=[(-560,0,'f',300),(-440,0,'f',380),(440,0,'k',400),(560,0,'s',360),(680,0,'f',260),(0,-470,'sh',360),(470,-470,'g',110),(640,-430,'gs',90)]
def cutlery(p,x,y,kind,L,col):
    if kind=='f':p.draw(lambda d:[d.line((x,y-L/2+70,x,y+L/2),fill=255,width=12)]+[d.line((x+dx,y-L/2,x+dx,y-L/2+70),fill=255,width=6) for dx in(-15,-5,5,15)]+[d.line((x-16,y-L/2+70,x+16,y-L/2+70),fill=255,width=8)],col)
    elif kind=='k':p.draw(lambda d:[d.line((x,y-L/2+120,x,y+L/2),fill=255,width=12),d.polygon([(x-14,y-L/2+130),(x-14,y-L/2+20),(x+4,y-L/2),(x+14,y-L/2+130)],fill=255)],col)
    elif kind in('s','sh'):
        if kind=='s':p.draw(lambda d:[d.line((x,y-L/2+90,x,y+L/2),fill=255,width=12),d.ellipse((x-30,y-L/2,x+30,y-L/2+100),fill=255)],col)
        else:p.draw(lambda d:[d.line((x-L/2+90,y,x+L/2,y),fill=255,width=12),d.ellipse((x-L/2,y-28,x-L/2+100,y+28),fill=255)],col)
    else:p.draw(lambda d:d.ellipse((x-L/2,y-L/2,x+L/2,y+L/2),outline=255,width=8),col)
def card(p,n):
    c1=(RED,NAVY)[n];cx,cy=830,1180
    p.text(90,210,'Which fork?','PlayfairSC-Black',140,c1,'ls',1480);p.text(90,290,'THE MANAGER\'S LESSON, BEFORE THE BIG DINNER','Oswald',40,INK,'ls',1480,500,3)
    p.para(90,350,'Write the right number beside each name before the film. When the lesson comes on, check your answers. A point for each one right.','DMSerifDisplay',42,1480)
    if not p.low:p.draw(lambda d:d.ellipse((cx-300,cy-300,cx+300,cy+300),fill=255),(255,255,255),1.)
    p.draw(lambda d:[d.ellipse((cx-300,cy-300,cx+300,cy+300),outline=255,width=8),d.ellipse((cx-220,cy-220,cx+220,cy+220),outline=255,width=4)],GOLD if not p.low else TONER)
    for i,(dx,dy,kind,L) in enumerate(POS):
        x,y=cx+dx,cy+dy;cutlery(p,x,y,kind,L,INK)
        lx,ly=(x,y+L/2+60) if kind in('f','k','s') else (x,y-L/2-40 if kind!='sh' else y-60)
        p.cut_dot(lx,ly,30,WHITE,INK,5);p.text(lx,ly+2,str(i+1),'PlayfairSC-Black',34,INK,'mm')
    for i,u in enumerate(sorted(U)):
        x=90+i%2*760;y=1640+i//2*80;p.box(x,y-44,x+60,y+12,INK,4);p.text(x+90,y,u,'DMSerifDisplay',46,INK,'ls',620)
    p.text(GW-36,1400,'ANSWERS: '+'  '.join(f'{u.upper()} {U.index(u)+1}' for u in sorted(U)),'Oswald',24,(120,110,110),'ms',rot=90)
    p.text(90,1990,'Most points picks the next film. Fewest uses the wrong fork for dessert.','DMSerifDisplay',40,c1,'ls',1480)
    p.lines([(90,2030,1570,2030)],GOLD,4)
    for i in(0,1):
        for q in range(5):x=800+q*120;y=DISH['y'][i]-16;p.cut_dot(x,y,30,(246,242,232),INK,5);p.draw(lambda d:d.arc((x-18,y-18,x+8,y+8),190,280,fill=255,width=4),INK)
    p.text(90,2320,'HOW MANY PEARLS DOES THE FOOD DESERVE?','PlayfairSC-Black',44,INK,'ls',1480)
IST=['polo','opera','shop','flowers','robe','street'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.15,1.0,1.0,1.05,1.1]
INT=['wear brown polka dots','wear the red dress','bring a credit card, for show','bring a flower','robe optional','come by limousine, or bus']
def invite(k):
    p=Page(IW,IH,(250,246,236),220+k);p.CREDIT=SHORT
    p.block(0,0,IW,IH,RED,low=0);p.block(50,50,IW-50,IH-50,(250,246,236),low=0)
    p.box(80,80,IW-80,IH-80,GOLD,5)
    p.text(540,230,'The Opera','Tangerine',190,RED,'ms',880);p.text(540,310,'ONE NIGHT ONLY. DINNER FIRST','Oswald',40,INK,'ms',860,500,4)
    p.photo(S(IST[k]),ICR[k],800,480,540,640,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=20)
    p.text(540,1000,'ADMIT ONE','PlayfairSC-Black',52,GOLD,'ms');p.lines([(150,1170,930,1170)],INK,3)
    p.text(540,1270,'IN THE BOX AS','Oswald',40,INK,'ms',860,500,3);p.text(540,1380,CAST[k]['n'],'PlayfairSC-Black',80,RED,'ms',860)
    for y,s in((1560,'FROM'),(1680,'WHEN')):p.text(150,y,s,'Oswald',44,INK,'ls',wt=500);p.lines([(320,y+20,930,y+20)],INK,3)
    p.hand(540,1810,INT[k],'WaitingfortheSunrise',60,PENCIL,.5,k,820,'m');return p
TABLE=(70,30,40);ORDER='chocolate-dipped|escargot|snail|club sandwich|salmon|filet'
META={'host':'the hotel manager','door':('Door sign: do not disturb, bath in progress','Do not disturb. Bath in progress. Strawberries yes, champagne also yes. Pretty Woman tonight.'),'show':('The hotel bill','The penthouse bill for one week: strawberries, a very long bath, a fork lesson, a necklace on loan and an opera by private jet, paid in full'),'place':('Brass room key place cards with a secret job','Six penthouse key tags to cut and fold, a round photo on the front and a secret job on the back'),'game':('Which fork?','Number the place setting from the manager\'s lesson, check it during the film, then pearls for the food'),'whole':'The Pretty Woman kit laid out flat: the do not disturb sign, the hotel bill, brass key tags, a which fork card and an opera ticket invite','inside':['A do not disturb sign for the door','The penthouse hotel bill, paid in full','A room key tag and a secret job for each guest','A which fork card each','An opera ticket invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
