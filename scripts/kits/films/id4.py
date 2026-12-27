"""Independence Day (1996). Ships fifteen miles wide over the cities, a countdown hidden in a satellite signal, and a crop duster who was right all along.
Showpiece: the evacuation notice. Door: a restricted base. Place: a dog tag. Game: first clean shot, the lowest number nobody else picked. Invite: a Fourth of July barbecue flyer."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Independence Day (1996)";KEY='independence-day-1996';PRE='id4'
STILLS={
 'president':(21,),
 'hiller':(23,),
 'david':(57,),
 'russell':(19,),
 'jasmine':(49,),
 'julius':(41,),
 'city':(12,),
 'camp':(6,),
 'hangar':(11,),
 'jet':(52,),
 'chess':(24,),
 'phone':(10,)
}
CREDIT="Independence Day (1996), 20th Century Fox. Still via TMDB.";SHORT='Independence Day (1996). Still via TMDB.'
INK=(24,26,32);NAVY=(30,46,90);RED=(176,32,40);KHAKI=(198,186,150);STEEL=(176,180,186);PAPER=(244,240,228)
S=lambda i:f'id4-{i}'
CAST=[dict(n='President Whitmore',st='president',crop=(0.1,0.0,0.62,1),g=1.05,job='You used to fly jets and you mention it. Give a short speech before the main. End it with a promise.'),
 dict(n='Captain Steven Hiller',st='hiller',crop=(0.5,0.0,0.94,1),g=1.0,job='Bring a cigar for after the main. Welcome one guest to Earth, loudly. Propose a toast to whoever is sitting closest.'),
 dict(n='David Levinson',st='david',crop=(0.26,0.0,0.76,1),g=1.0,job='You recycle. Sort the rubbish at the end of the night. Work out a pattern nobody else has noticed and explain it.'),
 dict(n='Russell Casse',st='russell',crop=(0.38,0.0,0.82,1),g=1.0,job='You were taken once and nobody believes you. Tell everyone. Offer to fly anything that needs flying.'),
 dict(n='Jasmine Dubrow',st='jasmine',crop=(0.54,0.0,0.98,1),g=1.0,job='You got everyone out in one piece. Save the best seat for someone else. Know where the dog is at all times.'),
 dict(n='Julius Levinson',st='julius',crop=(0.44,0.0,0.82,0.8),g=1.05,job='Complain about the government all night. Tell the host you did not vote for them. Eat everything anyway.')]
stock=lambda k:PAPER
NAME=dict(x=560,y=380,w=520,s=96)
GSTOCK=[PAPER,(236,238,240)]
DISH=dict(x=90,y=(2180,2280),w=560,s=44)
FIELDS=dict(guest=dict(x=540,y=1290,w=720,s=104,f='felt',rot=-1,col=[24,26,32],a='m'),host=dict(x=330,y=1520,w=600,s=84),day=dict(x=330,y=1640,w=360,s=84),time=dict(x=790,y=1640,w=220,s=84))
def door(low):
    p=Page(2480,3508,(216,212,196),321,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    if not p.low:p.block(120,120,2360,1060,RED,10)
    p.box(120,120,2360,1060,p.on((250,240,230),TONER),10,10)
    p.text(1240,420,'RESTRICTED','SairaStencilOne',280,p.on((250,244,236),TONER),'ms',2100)
    p.text(1240,640,'THIS FACILITY DOES NOT EXIST','SairaStencilOne',120,p.on((250,244,236),TONER),'ms',2100)
    p.text(1240,880,'AUTHORISED DINNER GUESTS ONLY BEYOND THIS POINT','BarlowCondensed-Bold',80,p.on((250,244,236),TONER),'ms',2100)
    p.photo(S('hangar'),(.0,.0,1,1),1900,1068,1240,1780,-1,1.1,border=30,tapes=((-.9,-1,-30),(.9,-1,30)))
    for i,t in enumerate(('Do not touch the ship in the hangar.','The President may drop in. Act normal.','Anyone claiming to have been abducted, please sit near the end.')):p.text(1240,2560+i*110,t,'BarlowCondensed-Medium',76,INK,'ms',2200)
    p.text(1240,3000,'INDEPENDENCE DAY TONIGHT, WITH DINNER','SairaStencilOne',96,NAVY,'ms',2200)
    p.hand(1240,3260,'the barbie is lit. no lasers in the kitchen',size=100,col=BIRO,rot=-1.5,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,PAPER,323,low,tex='Paper001',amt=.7);p.CREDIT=CREDIT
    p.text(1240,250,'CIVIL EMERGENCY','SairaStencilOne',120,RED,'ms',2100)
    p.text(1240,460,'NOTICE OF EVACUATION','Graduate',150,INK,'ms',2200)
    p.text(1240,560,'JULY 2. NEW YORK, WASHINGTON, LOS ANGELES. KEEP YOUR RADIO ON.','BarlowCondensed-Bold',62,INK,'ms',2200)
    p.lines([(180,620,2300,620)],INK,6)
    p.photo(S('city'),(.0,.0,1,1),1060,600,760,1000,-2,1.05,border=18,tapes=((0,-1,90),))
    p.para(1360,720,'Large objects, about fifteen miles across, are holding still over a number of cities. They have not said why. Residents are asked to leave now, by road, and to head inland.','BarlowCondensed-Medium',58,920,INK,1.3)
    p.text(180,1440,'WHAT TO DO','Graduate',84,NAVY,'ls',1000)
    L=['Leave early. The freeway will be full by lunchtime.','Do not gather on rooftops with welcome signs.','Bring the dog. Bring a radio. Bring the good cooler.','If you are caught in a tunnel, look for a side door.','Military bases may be busy. Some of them do not exist.','Pilots of any kind, including crop dusters, report in.']
    for i,t in enumerate(L):p.cut_dot(220,1560+i*120-18,18,RED,TONER,4);p.text(280,1560+i*120,t,'BarlowCondensed-Medium',66,INK,'ls',1300)
    p.photo(S('camp'),(.0,.0,1,1),620,380,1900,1840,4,1.05,border=16,tapes=((0,-1,80),))
    p.lines([(180,2340,2300,2340)],INK,4)
    p.hand(180,2520,'roof party cancelled. tell the neighbours.',size=100,col=BIRO,rot=-1,seed=5,w=2000)
    p.hand(180,2680,'david says the signal is a countdown. dad says call your sister.',size=88,col=BIRO,rot=.8,seed=7,w=2100)
    p.hand(180,2840,'grab the bbq stuff. it\'s the fourth on thursday.',size=88,col=PENCIL,rot=-.6,seed=8,w=2000)
    p.stamp('EVACUATE NOW',1240,3180,-3,150,RED);return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.photo(S(c['st']),c['crop'],330,400,250,F//2,-3,c['g'],border=12,credit=False)
    if not p.low:p.block(480,70,CW-70,F-70,STEEL,46)
    p.box(480,70,CW-70,F-70,p.on((120,124,130),TONER),5,46)
    p.draw(lambda d:d.ellipse((520,F//2-22,564,F//2+22),outline=255,width=6),p.on((110,112,118),TONER))
    p.draw(lambda d:d.line((542,F//2,420,40),fill=255,width=6),p.on((150,150,156),TONER))
    p.text(820,150,'MOBILISED. JULY 3','SairaStencilOne',36,INK,'ms',520)
    p.lines([(600,400,CW-110,400)],INK,3)
    p.text(820,450,c['n'].upper(),'SairaStencilOne',30,RED,'ms',520)
def back(p,k,c):
    p.text(60,110,'ORDERS','SairaStencilOne',70,NAVY,'ls',400);p.text(CW-60,110,c['n'],'BarlowCondensed-Bold',48,RED,'rs',620)
    p.lines([(60,140,CW-60,140)],INK,4)
    job(p,c,60,210,1060,50,'BarlowCondensed-Medium');p.text(60,505,'Today we eat. Tomorrow, the film.','BarlowCondensed-Medium',32,NAVY,'ls',1060)
def card(p,n):
    c1=(NAVY,RED)[n]
    p.text(90,200,'FIRST CLEAN SHOT','SairaStencilOne',120,c1,'ls',1480);p.text(90,270,'FOR EVERYONE AT THE TABLE. ONE ROUND PER COURSE, AND MORE IF YOU LIKE','BarlowCondensed-Bold',38,INK,'ls',1480)
    p.para(90,340,'Every pilot secretly writes a number from 1 to 10 in the next box. Everyone shows at once. The lowest number that nobody else picked gets the clean shot and scores a point. Everyone who doubled up on a number has collided and scores nothing. If nobody has a number to themselves, the ship wins that round.','BarlowCondensed-Medium',46,1480,INK,1.3)
    p.text(90,880,'ROUND','SairaStencilOne',36,INK,'ls');p.text(500,880,'YOUR NUMBER','SairaStencilOne',36,INK,'ms');p.text(950,880,'CLEAN SHOT?','SairaStencilOne',36,INK,'ms');p.text(1380,880,'SHIP WON?','SairaStencilOne',36,INK,'ms')
    for i in range(8):
        y=960+i*120;p.text(90,y+70,str(i+1),'SairaStencilOne',60,c1,'ls')
        p.box(420,y,580,y+96,INK,4);p.box(900,y+12,1000,y+88,INK,3);p.box(1330,y+12,1430,y+88,INK,3)
    p.text(90,1990,'Most clean shots picks the film. Collide with the host twice and you do the dishes.','BarlowCondensed-Medium',44,INK,'ls',1480)
    p.lines([(90,2040,1570,2040)],INK,4)
    p.text(90,2110,'JETS FOR THE FOOD, OUT OF FIVE','SairaStencilOne',38,c1,'ls',1000)
    for i in(0,1):
        for q in range(5):
            x=880+q*130;y=DISH['y'][i]-18;P=[(x,y-40),(x+8,y-10),(x+44,y+8),(x+44,y+16),(x+8,y+10),(x+6,y+30),(x+18,y+40),(x-18,y+40),(x-6,y+30),(x-8,y+10),(x-44,y+16),(x-44,y+8),(x-8,y-10)]
            if p.low:p.draw(lambda d,P=P:d.polygon(P,outline=255,width=4),TONER)
            else:p.draw(lambda d,P=P:d.polygon(P,fill=255),(90,98,110))
IST=['jet','chess','phone','camp','city','hangar'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.0,1.05,1.05,1.05,1.0,1.1]
INT=['bring a cigar for later','bring the chessboard','the President might call','the RV is welcome','no rooftop parties','park behind the hangar']
def invite(k):
    p=Page(IW,IH,(250,248,240),380+k,tex='Paper001',amt=.5);p.CREDIT=SHORT
    p.block(0,0,IW,220,NAVY,0)
    for i in range(9):x=60+i*120;p.draw(lambda d,x=x:star(d,x,110,36,5,.42),p.on((250,248,240),TONER))
    for i in range(6):p.block(0,1840+i*14,IW,1847+i*14,RED if i%2==0 else (250,248,240),0,low=0)
    p.text(540,360,'FOURTH OF JULY','SairaStencilOne',90,RED,'ms',900);p.text(540,440,'BARBECUE, FIREWORKS AND A FILM','BarlowCondensed-Bold',52,NAVY,'ms',900)
    p.photo(S(IST[k]),ICR[k],760,440,540,760,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=14)
    p.text(540,1110,'Bring a chair. Bring the dog. The grill is on.','BarlowCondensed-Medium',46,INK,'ms',860)
    p.lines([(200,1310,880,1310)],INK,3)
    p.text(540,1390,'COMING AS '+CAST[k]['n'].upper(),'SairaStencilOne',38,RED,'ms',860)
    for y,s in((1520,'HOST'),(1640,'WHEN')):p.text(200,y,s,'SairaStencilOne',30,INK,'ls',200);p.lines([(320,y+16,880,y+16)],INK,3)
    p.hand(540,1770,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,760,'m');return p
TABLE=(40,44,56);ORDER='cheeseburger|ribs|chips|popcorn|jerky|flag'
META={'host':'the President','door':('Door sign: restricted, this facility does not exist','Restricted. This facility does not exist. Authorised dinner guests only. Independence Day tonight.'),'show':('The evacuation notice','A notice of evacuation for July 2: ships fifteen miles across over the cities, leave by road, no rooftop welcome parties'),'place':('Dog tag place cards with a secret job','Six dog tags with a photo on the front and secret orders on the back'),'game':('First clean shot','Pick a number from 1 to 10, the lowest one nobody else picked scores, then jets for the food'),'whole':'The Independence Day kit laid out flat: the restricted door sign, the evacuation notice, dog tag place cards, a first clean shot card and a Fourth of July barbecue flyer invite','inside':['A restricted base sign for the door','The evacuation notice','A dog tag and secret orders for each guest','A first clean shot card for every two guests','A Fourth of July barbecue flyer invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
