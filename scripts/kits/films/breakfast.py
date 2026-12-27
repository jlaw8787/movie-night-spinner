"""The Breakfast Club (1985). Saturday, March 24, 1984. Five strangers, one library, one essay nobody finished.
Showpiece: the detention essay, five pens. Door: the library door, minus a screw. Place: pink detention slips. Game: two truths and a lie, in a circle. Invite: a brown paper lunch bag."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='The Breakfast Club (1985)';KEY='the-breakfast-club-1985';PRE='breakfast'
STILLS={
 'bender':(19,),
 'claire':(21,),
 'brian':(29,),
 'andrew':(35,),
 'allison':(9,),
 'vernon':(23,),
 'fist':(11,),
 'floor':(12,),
 'lunch':(16,),
 'bench':(25,),
 'horns':(4,)
}
CREDIT='The Breakfast Club (1985), Universal Pictures. Still via TMDB.';SHORT='The Breakfast Club (1985). Still via TMDB.'
INK=(30,30,34);RD=(196,34,40);PINK=(246,204,208);NAVY=(30,50,110);GR=(36,96,60);KRAFT=(198,160,112);LINE=(178,206,228);PAPER=(250,249,243)
S=lambda i:f'breakfast-{i}'
CAST=[dict(n='John Bender',st='bender',crop=(0.2,0.0,0.85,1),g=1.05,off='Pulled the fire alarm. Says it was a test.',job='You think this whole night is a joke. Hide one thing in the ceiling of the room. Be nicest to the person you teased.'),
 dict(n='Claire Standish',st='claire',crop=(0.15,0.0,0.75,1),g=1.05,off='Skipped school to go shopping.',job='You brought a much better dinner than everybody else. Mention it. Share it with exactly one person.'),
 dict(n='Brian Johnson',st='brian',crop=(0.2,0.0,0.85,1),g=1.0,off='Something in his locker. Not a gun. Sort of.',job='You have never been in trouble. Say so twice. Offer to write everybody\'s essay for them.'),
 dict(n='Andrew Clark',st='andrew',crop=(0.05,0.0,0.55,1),g=1.05,off='A thing in the locker room. Not proud of it.',job='You are the athlete. Do one stretch at the table. Say your dad would not approve of tonight.'),
 dict(n='Allison Reynolds',st='allison',crop=(0.2,0.0,0.8,1),g=1.05,off='Nothing. Had nothing better to do.',job='Say nothing for the first hour. Then say something so odd that nobody forgets it. Put sugar on something.'),
 dict(n='Mr Vernon',st='vernon',crop=(0.15,0.0,0.75,1),g=1.0,off='Running detention. Again.',job='You are in charge and everybody knows it except them. Check your watch out loud. Leave the door open.')]
stock=lambda k:PINK
NAME=dict(x=56,y=330,w=560,s=118)
GSTOCK=[PAPER,(246,244,236)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=300,y=880,w=680,s=120,f='felt',rot=.5,col=[30,30,34]),host=dict(x=300,y=1500,w=680,s=96),day=dict(x=300,y=1620,w=420,s=96),time=dict(x=780,y=1620,w=220,s=96))
def door(low):
    p=Page(2480,3508,(240,236,224),131,low);p.CREDIT=CREDIT
    p.text(1240,300,'LIBRARY','Graduate',300,NAVY,'ms',2200);p.text(1240,430,'SATURDAY DETENTION, 7 AM SHARP','Graduate',90,INK,'ms',2200)
    p.bleed(S('floor'),(.0,.0,1,1),0,520,2480,1560,1.08)
    p.text(1240,2340,'THIS DOOR STAYS OPEN','Graduate',170,RD,'ms',2260)
    p.text(1240,2490,'Somebody took the screw. We know who.','CourierPrime-Bold',86,INK,'ms',2200)
    for i,t in enumerate(('No talking. No moving from your seats.','Dinner will be served. You will eat it.','Write an essay on who you think you are.')):p.text(1240,2680+i*110,t,'CourierPrime-Regular',74,INK,'ms',2200)
    p.text(1240,3100,'THE BREAKFAST CLUB TONIGHT, WITH DINNER','Graduate',92,NAVY,'ms',2240)
    p.hand(1240,3340,'see you next Saturday',font='PermanentMarker',size=140,col=INK,rot=-3,seed=4,a='m',w=1600);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,PAPER,133,low);p.CREDIT=CREDIT
    if not low:p.lines([(0,y,2480,y) for y in range(600,3508,110)],LINE,3)
    p.lines([(300,0,300,3508)],(226,120,120),4)
    p.text(340,180,'SHERMER HIGH SCHOOL, SHERMER, ILLINOIS','CourierPrime-Bold',52,INK,'ls',1900);p.text(340,260,'SATURDAY, MARCH 24, 1984. LIBRARY. DETENTION','CourierPrime-Regular',48,INK,'ls',1900)
    p.hand(340,440,'Who do you think you are?',font='NothingYouCouldDo',size=150,col=BIRO,rot=-1,seed=1,w=1900);p.text(2300,520,'(1,000 words)','CourierPrime-Regular',40,INK,'rs')
    E=[(BIRO,'NothingYouCouldDo',96,['Who do I think I am? I think I am a person who','has never had a detention before, and I would like','that on the record. Thank you.']),
       (p.on((214,70,120)),'Schoolbell',96,['I don\'t belong here. Please tell my father I was','very well behaved. Lunch was not a joke, it was sushi.']),
       (INK,'PermanentMarker',92,['I took the screw out of the library door.','You\'re welcome.']),
       (GR,'ReenieBeanie',118,['Here for a thing in the locker room. Not proud of it.']),
       (PENCIL,'WaitingfortheSunrise',96,['I had cereal and sugar on bread for lunch. It was good.']),
       (BIRO,'NothingYouCouldDo',96,['Word count so far: 112. We need 888 more.','Somebody please write the rest.'])]
    y=680
    for col,f,z,L in E:
        for l in L:p.hand(340,y,l,font=f,size=z,col=col,rot=(.4 if f!='PermanentMarker' else -1),seed=y,w=2000);y+=110
        y+=110
    p.hand(1300,y+60,'Yours, the Breakfast Club',font='NothingYouCouldDo',size=110,col=BIRO,rot=-2,seed=9,w=1000)
    p.photo(S('fist'),(.0,.0,.9,1),700,520,760,y+460,-3,1.05,border=28,tapes=((0,-1,90),))
    p.strike([(1660+260*np.cos(a),y+380+170*np.sin(a)) for a in np.linspace(-2.6,4.2,36)],RD,9);p.hand(1450,y+340,'THIS IS NOT',font='PermanentMarker',size=96,col=RD,rot=-4,seed=11,w=440);p.hand(1440,y+450,'1,000 WORDS',font='PermanentMarker',size=96,col=RD,rot=-4,seed=12,w=440)
    p.hand(1500,y+600,'see me. R.V.',font='ReenieBeanie',size=110,col=RD,rot=-3,seed=13);return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.text(56,92,'DETENTION SLIP','Graduate',66,RD,'ls',600);p.text(56,136,'SHERMER HIGH. KEEP THE PINK COPY','CourierPrime-Bold',28,INK,'ls',600)
    p.lines([(56,160,650,160)],INK,4);p.text(56,226,c['n'].upper(),'Graduate',48,NAVY,'ls',600);p.lines([(56,350,650,350)],INK,3)
    p.text(56,410,'OFFENCE:','CourierPrime-Bold',30,INK,'ls');L=wrap(c['off'],'CourierPrime-Regular',30,470)
    for i,l in enumerate(L[:2]):p.text(196,410+i*38,l,'CourierPrime-Regular',30,INK,'ls')
    p.photo(S(c['st']),c['crop'],380,380,930,270,(2.2,-2,1.6,-2.4,2,-1.8)[k],c['g'],border=20)
    p.draw(lambda d:[d.line((880,64,980,64),fill=255,width=8),d.line((880,64,880,84),fill=255,width=6),d.line((980,64,980,84),fill=255,width=6)],(150,150,156))
def back(p,k,c):
    p.text(56,110,"Tonight you're",'Graduate',46,INK,'ls');p.text(CW-56,114,c['n'].upper(),'Graduate',60,RD,'rs',620);p.lines([(56,140,CW-56,140)],INK,4)
    job(p,c,56,184,1070,52,'CourierPrime-Regular');p.text(56,505,'Report to the library by 7. Tell nobody.','CourierPrime-Bold',32,NAVY,'ls')
def card(p,n):
    c1=(NAVY,RD)[n];cx,cy=830,1240
    p.text(90,200,'Sit in a circle','Graduate',130,c1,'ls',1480);p.text(90,270,'TWO TRUTHS AND A LIE, LIKE THE LIBRARY FLOOR','CourierPrime-Bold',40,INK,'ls',1480)
    p.para(90,330,'Before the film, write three things about yourself. Two are true. One is not. After the film, sit on the floor and read them out. Everybody guesses which one is the lie.','CourierPrime-Regular',40,1480)
    for i in range(3):
        y=600+i*190;p.text(90,y,str(i+1),'Graduate',90,c1,'ls');p.lines([(190,y+10,1570,y+10),(190,y+100,1570,y+100)],INK,3)
    p.text(90,1230,'WHO FOOLED WHO','Graduate',56,INK,'ls')
    p.para(90,1270,'Write each guest\'s name across the top. Tick if you guessed their lie right.','CourierPrime-Regular',36,1480)
    for q in range(7):
        x=90+q*212;p.box(x,1390,x+196,1640,INK,4,10);p.lines([(x+14,1470,x+182,1470)],INK,2)
        p.draw(lambda d:d.rectangle((x+68,1520,x+128,1580),outline=255,width=4),INK)
    p.text(90,1760,'Fooled the most people: picks the next film.','CourierPrime-Bold',46,c1,'ls',1480);p.text(90,1830,'Fooled nobody: you are on dishes. Next Saturday too.','CourierPrime-Bold',42,INK,'ls',1480)
    p.lines([(90,2010,1570,2010)],INK,5)
    for i in(0,1):
        for q in range(5):x=780+q*136;y=DISH['y'][i]-16;p.box(x-54,y-38,x+54,y+38,INK,4,4);p.text(x,y-14,'SAT','Graduate',22,INK,'mm');p.text(x,y+16,str(q+1),'Graduate',34,c1,'mm')
    p.text(90,2320,'HOW MANY SATURDAYS WOULD YOU SIT THROUGH FOR THE FOOD?','Graduate',38,INK,'ls',1480)
IST=['lunch','bench','horns','floor','fist','brian'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.1,.0,1,1),(.0,.0,1,1),(.0,.0,.9,1),(.1,.0,.9,1)];IG=[1.05,1.05,1.05,1.08,1.05,1.0]
INT=['bring your own lunch','sit anywhere, then move','bring a watch','bring a cushion for the floor','come at 7, leave whenever','bring a pen for the essay']
def invite(k):
    p=Page(IW,IH,KRAFT,190+k,tex='Paper006',amt=.7);p.CREDIT=SHORT
    zz=[(x,70+(26 if (x//50)%2 else 0)) for x in range(0,IW+50,50)];p.draw(lambda d:d.line(zz,fill=255,width=6),(120,86,50))
    p.lines([(0,250,IW,250)],(150,112,70),3);p.text(540,200,'LUNCH','PermanentMarker',110,INK,'ms',900)
    p.photo(S(IST[k]),ICR[k],860,400,540,530,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=22)
    p.text(80,880,'NAME','Graduate',50,INK,'ls');p.lines([(260,902,1000,902)],INK,3)
    p.para(80,960,'Saturday detention, dinner and a film. Bring this bag. Do not trade the good stuff.','CourierPrime-Bold',44,920)
    p.text(80,1280,'YOU ARE','Graduate',44,INK,'ls');p.text(80,1390,CAST[k]['n'],'PermanentMarker',96,RD,'ls',920)
    for y,s in((1500,'FROM'),(1620,'WHEN')):p.text(80,y,s,'Graduate',46,INK,'ls');p.lines([(260,y+20,1000,y+20)],INK,3)
    p.hand(80,1780,INT[k],'WaitingfortheSunrise',64,INK,.5,k,900);return p
TABLE=(70,56,46);ORDER='sushi|sandwich|pb|lunch|cereal'
META={'host':'Mr Vernon','door':('Door sign: the library door','Library. Saturday detention, 7 am sharp. This door stays open, somebody took the screw. The Breakfast Club tonight.'),'show':('The detention essay','The essay on who you think you are, started by five people in five pens and never finished, with red pen from Mr Vernon'),'place':('Pink detention slip place cards with a secret job','Six pink detention slips to cut and fold, a photo and an offence on the front, a secret job on the back'),'game':('Sit in a circle','Two truths and a lie, read out on the floor after the film, then Saturdays for the food'),'whole':'The Breakfast Club kit laid out flat: the library door sign, the detention essay, pink detention slips, a two truths and a lie card and a lunch bag invite','inside':['A library door sign, minus a screw','The detention essay, five pens, never finished','A detention slip and a secret job for each guest','A two truths and a lie card each','A brown paper lunch bag invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
