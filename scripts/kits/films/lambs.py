"""The Silence of the Lambs (1991). A trainee, a doctor behind glass, a very good dog and a moth.
Showpiece: Dr Chilton's rules for visitors. Door: the security corridor. Place: a case file with a photo clipped on. Game: anagrams, the doctor's favourite. Invite: a hospital meal tray card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Silence of the Lambs (1991)";KEY='the-silence-of-the-lambs-1991';PRE='lambs'
STILLS={
 'clarice':(24,),
 'lecter':(34,),
 'dog':(23,),
 'moth':(39,),
 'tray':(59,),
 'bimini':(81,),
 'glass':(2,),
 'corridor':(26,),
 'cell':(8,),
 'chat':(73,)
}
CREDIT="The Silence of the Lambs (1991), Orion Pictures. Still via TMDB.";SHORT='The Silence of the Lambs (1991). Still via TMDB.'
INK=(30,32,34);GRN=(64,96,80);PALE=(214,224,210);RED=(150,28,30);MAN=(224,200,150);CREAM=(240,236,222)
S=lambda i:f'lambs-{i}'
CAST=[dict(n='Clarice Starling',st='clarice',crop=(0.36,0.0,0.74,0.82),g=1.25,job='You are new here and everybody can tell. Ask one guest a question and write the answer down. Do not touch the glass. Any glass.'),
 dict(n='Dr Hannibal Lecter',st='lecter',crop=(0.08,0.0,0.82,1),g=1.15,job='Your manners are perfect. Compliment someone on how they hold their fork. Never raise your voice. Make the host slightly nervous.'),
 dict(n='Precious',st='dog',crop=(0.27,0.08,0.56,0.72),g=1.3,job='You are a very good dog. Bark once when anyone stands up. Accept any food that is dropped, and look grateful.'),
 dict(n='The Moth',st='moth',crop=(0.55,0.15,0.86,0.85),g=1.0,job='You are quiet for the starter. By pudding you have changed completely. Move to a new seat and say nothing about it.'),
 dict(n='The Tray',st='tray',crop=(0.2,0.05,0.9,0.9),g=1.1,job='Nothing is handed to you. Everything you eat must be slid across the table to you. Insist on it, politely.'),
 dict(n='The Holiday',st='bimini',crop=(0.08,0.0,0.6,1),g=1.05,job='Leave the table once, saying you are meeting an old friend. Come back in time for pudding. Never say who it was.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=360,w=560,s=108)
GSTOCK=[CREAM,(232,236,226)]
DISH=dict(x=90,y=(2170,2270),w=560,s=44)
FIELDS=dict(guest=dict(x=200,y=1250,w=720,s=104,f='felt',rot=-1,col=[30,32,34]),host=dict(x=340,y=1520,w=600,s=84),day=dict(x=340,y=1640,w=360,s=84),time=dict(x=800,y=1640,w=200,s=84))
def door(low):
    p=Page(2480,3508,(220,226,214),291,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,420,GRN)
    p.text(1240,190,'SECURITY CORRIDOR','Oswald',150,p.on(CREAM,TONER),'ms',2200,600)
    p.text(1240,330,'ALL VISITORS MUST BE ESCORTED BEYOND THIS POINT','Oswald',66,p.on(CREAM,TONER),'ms',2200,400)
    p.bleed(S('corridor'),(.0,.0,1,1),0,420,2480,1395,1.25)
    y=2020
    for t in('Wait at the door to be let in.','Sign the visitor book with a pen. You will get it back.','Leave keys, coats and opinions with the orderly.','Dinner is served through the sliding tray.'):p.text(240,y,t,'SpecialElite',72,INK,'ls',2000);y+=130
    p.lines([(240,2600,2240,2600)],INK,4)
    p.text(240,2760,'THE SILENCE OF THE LAMBS TONIGHT, WITH DINNER','Oswald',88,RED,'ls',2000,600)
    p.hand(240,3020,'the beans are fava. the wine is in the fridge.',size=100,col=BIRO,rot=-1,seed=3,w=2000)
    p.stamp('VISITING HOURS: DINNER ONLY',1700,3290,-3,74,RED);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(238,236,226),293,low,tex='Paper001',amt=.6);p.CREDIT=CREDIT
    p.text(240,250,'BALTIMORE STATE HOSPITAL FOR THE CRIMINALLY INSANE','Oswald',62,INK,'ls',2000,500)
    p.text(240,340,'Office of the Administrator, Dr Frederick Chilton','SpecialElite',48,INK,'ls',2000)
    p.lines([(240,380,2240,380)],INK,5)
    p.text(240,540,'RULES FOR VISITORS','Oswald',150,RED,'ls',2000,700)
    p.text(240,640,'TO BE READ BEFORE ENTERING THE LOWER WARD. THERE ARE NO EXCEPTIONS.','SpecialElite',44,INK,'ls',2000)
    R=['Do not touch the glass.','Do not approach the glass.','Pass him nothing but soft paper.','No pencils or pens.','No staples or paperclips in his paper.','Use the sliding food carrier. No exceptions.','If he tries to pass you anything, do not accept it.']
    y=820
    for i,t in enumerate(R):p.text(240,y,f'{i+1}.','SpecialElite',66,RED,'ls');p.text(360,y,t,'SpecialElite',66,INK,'ls',1880);y+=120
    p.text(240,y+40,'Additional rules, this evening only','Oswald',60,GRN,'ls',1880,500);y+=150
    for i,t in enumerate(('Guests may approach the table.','Seconds come through the sliding tray.','Do not tell the doctor anything personal about the food.')):p.text(240,y,f'{8+i}.','SpecialElite',60,GRN,'ls');p.text(360,y,t,'SpecialElite',60,INK,'ls',1880);y+=110
    p.photo(S('glass'),(.0,.0,1,1),720,460,760,2470,-3,1.15,border=22,tapes=((0,-1,90),))
    p.photo(S('tray'),(.0,.0,1,1),720,460,1720,2490,3,1.1,border=22,tapes=((0,-1,80),))
    p.hand(240,2930,'he was civil. he asked about my shoes.',size=96,col=BIRO,rot=-1,seed=5,w=1900)
    p.hand(240,3070,'he would like a view. any view.',size=96,col=BIRO,rot=1,seed=6,w=1900)
    p.text(240,3300,'Signed','SpecialElite',50,INK,'ls');p.lines([(440,3310,1240,3310)],INK,3);p.hand(470,3290,'F. Chilton',size=100,col=INK,rot=-3,seed=9,w=700)
    p.stamp('VISITOR COPY',1880,3260,6,90,RED);return p.out('show-black' if low else 'show')
def front(p,k,c):
    M=p.on(MAN,(250,250,250))
    if not p.low:p.block(30,90,CW-30,F-20,MAN,8);p.block(30,40,420,110,MAN,8)
    p.box(30,90,CW-30,F-20,p.on((150,120,70),TONER),4,8);p.box(30,40,420,110,p.on((150,120,70),TONER),4,8)
    p.text(60,92,'CASE FILE '+str(k+1),'SpecialElite',38,INK,'ls',340)
    p.photo(S(c['st']),c['crop'],290,330,230,310,-3,c['g'],border=12,credit=False)
    p.draw(lambda d:[d.rounded_rectangle((176,110,206,210),14,outline=255,width=6),d.rounded_rectangle((186,124,198,196),6,outline=255,width=4)],(150,150,156))
    p.text(470,180,'SUBJECT','Oswald',30,INK,'ls',400,500);p.lines([(470,380,CW-80,380)],INK,3)
    p.text(470,440,c['n'].upper(),'Oswald',38,RED,'ls',620,600);p.text(470,486,'Handle with care. Do not pass through the glass.','SpecialElite',24,INK,'ls',640)
def back(p,k,c):
    p.text(60,110,'CONFIDENTIAL','Oswald',56,RED,'ls',600,700);p.text(CW-60,110,c['n'],'SpecialElite',44,INK,'rs',540)
    p.lines([(60,140,CW-60,140)],INK,4)
    job(p,c,60,210,1060,48,'SpecialElite');p.text(60,505,'Quid pro quo. Tell no one your job until pudding.','SpecialElite',30,GRN,'ls',1060)
A=[('MORAL BITE','a city'),('IN A CHIT','a red wine'),('GO STARE','where the rest of me was kept'),('COPIER US','a very good dog'),('BLAST HEM','what screams'),('LAST RING','a trainee'),('SNEAKS CUTER','he once tried to test me'),('BAN A FAVES','served with that wine')]
ANS='Baltimore, Chianti, storage, Precious, the lambs, Starling, census taker, fava beans'
def card(p,n):
    c1=(GRN,RED)[n]
    p.text(90,200,'ANAGRAMS','Oswald',140,c1,'ls',1480,700);p.text(90,270,'THE DOCTOR LEAVES CLUES IN THEM. SO DO WE.','SpecialElite',38,INK,'ls',1480)
    p.para(90,340,'Louis Friend was iron sulfide. Miss Hester Mofet was the rest of me. Each of these is another word or two from the film, letters shuffled. The clue says what it is. Solve as many as you can before the mains. Most solved picks the film.','SpecialElite',38,1480,INK,1.36)
    y=720
    for i,(q,h) in enumerate(A):
        p.text(90,y,f'{i+1}.','SpecialElite',50,c1,'ls');p.text(170,y,q,'Oswald',62,INK,'ls',600,500,sp=8);p.text(170,y+56,h,'SpecialElite',34,INK,'ls',600)
        p.lines([(820,y+10,1560,y+10)],INK,3);y+=150
    p.text(830,1980,ANS,'SpecialElite',26,INK,'ms',1450,rot=180)
    p.lines([(90,2030,1570,2030)],INK,4)
    p.text(90,2090,'FAVA BEANS FOR THE FOOD, OUT OF FIVE','Oswald',40,c1,'ls',1000,500)
    for i in(0,1):
        for q in range(5):
            x=880+q*130;y=DISH['y'][i]-18
            if p.low:p.draw(lambda d,x=x,y=y:d.chord((x-40,y-26,x+40,y+26),200,520,outline=255,width=5),TONER)
            else:p.draw(lambda d,x=x,y=y:d.chord((x-40,y-26,x+40,y+26),200,520,fill=255),(150,160,90))
IST=['clarice','glass','corridor','chat','tray','bimini'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.2,1.15,1.3,1.15,1.1,1.05]
INT=['bring a pen. you get it back.','mind the glass','follow the orderly','come in and sit down','slide it, do not pass it','dress for the tropics']
def invite(k):
    p=Page(IW,IH,(70,76,74),350+k,tex='Paper001',amt=.4);p.CREDIT=SHORT
    p.block(120,120,960,1800,(238,236,226),6)
    p.block(120,120,960,300,GRN,6)
    p.text(540,210,'MEAL TRAY CARD','Oswald',76,CREAM,'ms',780,600);p.text(540,270,'LOWER WARD. SLIDING CARRIER ONLY.','SpecialElite',30,CREAM,'ms',780)
    p.photo(S(IST[k]),ICR[k],660,410,540,580,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=14)
    p.text(540,900,'Dinner and a film. Cutlery will be counted.','SpecialElite',34,INK,'ms',760)
    p.text(200,1030,'PATIENT','Oswald',30,INK,'ls',300,500);p.lines([(200,1280,880,1280)],INK,3)
    p.text(200,1360,'DIET:  '+CAST[k]['n'].upper(),'Oswald',40,RED,'ls',700,600)
    for y,s in((1500,'FROM'),(1620,'WHEN')):p.text(200,y,s,'Oswald',30,INK,'ls',200,500);p.lines([(330,y+16,880,y+16)],INK,3)
    p.hand(540,1740,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,720,'m');return p
TABLE=(46,50,48);ORDER='crab|fried chicken|parmesan|pâté|lamb|pear'
META={'host':'the doctor','door':('Door sign: security corridor','Security corridor, all visitors must be escorted. The Silence of the Lambs tonight.'),'show':("Dr Chilton's rules for visitors","Dr Chilton's rules for visitors to the lower ward: do not touch the glass, soft paper only, use the sliding food carrier"),'place':('Case file place cards with a secret job','Six case files with a photo clipped on the front and a secret job on the back'),'game':('Anagrams','Eight anagrams from the film, with clues and the answers upside down, then fava beans for the food'),'whole':'The Silence of the Lambs kit laid out flat: the security corridor door sign, the rules for visitors, case file place cards, an anagram card and a meal tray card invite','inside':['A security corridor sign for the door',"Dr Chilton's rules for visitors",'A case file and a secret job for each guest','An anagram card for every two guests','A meal tray card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
