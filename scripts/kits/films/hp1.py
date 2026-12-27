"""Harry Potter and the Philosopher's Stone (2001). A boy under the stairs gets a letter, then a lot more letters, then a wand.
Showpiece: the first year shopping list, ticked off in Diagon Alley. Door: the platform. Place: collectable wizard cards. Game: the sorting hat, guess your partner's answers. Invite: an owl post parcel tag."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Harry Potter and the Philosopher's Stone (2001)";KEY='harry-potter-and-the-philosopher-s-stone-2001';PRE='hp1'
STILLS={
 'harry':(47,),
 'wands':(36,),
 'trio':(59,),
 'alley':(56,),
 'wandshop':(50,),
 'letters':(34,),
 'hall':(40,),
 'chess':(39,),
 'cloak':(57,),
 'letter':(38,),
 'wand':(14,),
 'class':(53,),
 'board':(55,)
}
CREDIT="Harry Potter and the Philosopher's Stone (2001), Warner Bros. Still via TMDB.";SHORT='Harry Potter (2001). Still via TMDB.'
INK=(40,28,20);RED=(120,20,24);GOLD=(200,156,52);PARCH=(240,226,196);DKG=(30,60,40)
S=lambda i:f'hp1-{i}'
CAST=[dict(n='Harry Potter',st='harry',crop=(0.25,0.0,0.75,1),g=1.0,job='You grew up under the stairs and nobody told you anything. Be amazed by one ordinary thing at the table, out loud.'),
 dict(n='Ron Weasley',st='wands',crop=(0.25,0.0,0.62,1),g=1.1,job='You are always hungry. Ask if anyone is going to finish that. Be very good at one game tonight.'),
 dict(n='Hermione Granger',st='trio',crop=(0.66,0.0,1.0,1),g=1.1,job='You have read everything. Correct one person\'s pronunciation. Know the answer before the question is finished.'),
 dict(n='Hagrid',st='alley',crop=(0.12,0.1,0.42,0.65),g=1.15,job='Say one thing you should not have said, then say you should not have said that. Hug someone at the door.'),
 dict(n='Mr Ollivander',st='wandshop',crop=(0.5,0.0,0.95,1),g=1.15,job='You remember every wand you ever sold. Tell each guest something curious about the fork they chose.'),
 dict(n='Uncle Vernon',st='letters',crop=(0.0,0.35,0.36,1),g=1.1,job='You do not hold with any of this. Refuse to open any mail. Insist there is no such thing as magic, then ask for seconds.')]
stock=lambda k:PARCH
NAME=dict(x=90,y=410,w=560,s=112)
GSTOCK=[PARCH,(236,224,200)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1190,w=760,s=110,f='felt',rot=-1,col=[40,28,20],a='m'),host=dict(x=330,y=1580,w=670,s=90),day=dict(x=330,y=1700,w=400,s=90),time=dict(x=790,y=1700,w=220,s=90))
def door(low):
    p=Page(2480,3508,(232,224,206),271,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    p.bleed(S('hall'),(.0,.0,1,1),0,0,2480,1450,1.15)
    if not p.low:p.block(440,1560,2040,2080,RED,40)
    p.box(440,1560,2040,2080,p.on(GOLD,TONER),10,40)
    p.text(1240,1720,'PLATFORM','CinzelDecorative',130,p.on((246,230,190),TONER),'ms',1500)
    p.text(1240,1960,'NINE AND THREE QUARTERS','CinzelDecorative',96,p.on((246,230,190),TONER),'ms',1500)
    for i,t in enumerate(('Walk straight at the wall. A bit of a run helps.','Owls and toads welcome. Rats, ask first.','The trolley stops here. Anything off it, dear?')):p.text(1240,2260+i*130,t,'IMFell',80,INK,'ms',2240)
    p.lines([(300,2680,2180,2680)],GOLD,6)
    p.text(1240,2840,'HARRY POTTER TONIGHT, WITH DINNER','CinzelDecorative',86,RED,'ms',2240)
    p.hand(1240,3140,'yer a guest, and dinner is ready',size=140,col=p.on((60,40,120),BIRO),rot=-2,seed=4,a='m',w=2100);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,PARCH,273,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT;t=lambda x,y,s,z=60,c=INK:p.text(x,y,s,'IMFell',z,c,'ls',1500)
    p.text(1240,280,'First Year Students','PinyonScript',150,RED,'ms',2000);p.text(1240,380,'WILL REQUIRE THE FOLLOWING, FROM DIAGON ALLEY','CinzelDecorative',54,INK,'ms',2100)
    p.lines([(260,430,2220,430)],GOLD,5)
    G=[('UNIFORM',['Plain work robes, black, three sets','A pointed hat, black, for day wear','A winter cloak, black']),('EQUIPMENT',['One wand','One cauldron, pewter','One set of brass scales','A telescope']),('YOU MAY ALSO BRING',['An owl, or a cat, or a toad'])]
    y=540;TICK={'One wand':'holly, eleven inches, phoenix feather','An owl, or a cat, or a toad':'a snowy owl, a birthday present from Hagrid'}
    for h,L in G:
        p.text(260,y,h,'CinzelDecorative',62,RED,'ls');y+=120
        for it in L:
            p.box(270,y-48,320,y+2,INK,4);t(350,y,it,66)
            if it in TICK:p.lines([(276,y-22,292,y-4),(292,y-4,326,y-56)],p.on((40,110,50),TONER),8);p.hand(380,y+78,TICK[it],size=74,col=BIRO,rot=-1,seed=len(it),w=1150);y+=90
            else:p.lines([(276,y-22,292,y-4),(292,y-4,326,y-56)],p.on((40,110,50),TONER),8)
            y+=125
        y+=50
    t(260,y+20,'First years are not allowed their own broomsticks.',56,RED)
    p.hand(260,y+190,'money from the vault. the cart ride was long.',size=86,col=BIRO,rot=-1.5,seed=21,w=1500)
    p.hand(260,y+330,'and a birthday cake. a bit squashed. happy birthday.',size=86,col=BIRO,rot=1,seed=22,w=1500)
    p.photo(S('wandshop'),(.0,.0,1,1),620,400,1960,1080,4,1.15,border=22,tapes=((0,-1,80),))
    p.photo(S('alley'),(.0,.0,1,1),620,400,1950,1600,-3,1.15,border=22,tapes=((0,-1,80),))
    p.photo(S('letter'),(.0,.0,1,1),600,380,1900,3000,3,1.05,border=22,tapes=((0,-1,80),))
    p.stamp('PAID IN GALLEONS',900,3060,-4,90,RED);return p.out('show-black' if low else 'show')
def front(p,k,c):
    B=p.on(GOLD,TONER)
    if not p.low:p.block(24,24,CW-24,F-24,(70,44,96),18);p.block(50,50,CW-50,F-50,(244,232,204),12)
    p.box(24,24,CW-24,F-24,B,6,18);p.box(50,50,CW-50,F-50,B,2,12)
    p.photo(S(c['st']),c['crop'],260,300,960,272,0,c['g'],border=10)
    p.draw(lambda d:d.rectangle((820,112,1100,432),outline=255,width=8),B)
    p.text(90,140,'FAMOUS WITCHES','CinzelDecorative',46,(70,44,96),'ls',640);p.text(90,190,'AND WIZARDS, CARD '+str(k+1)+' OF 6','CinzelDecorative',30,INK,'ls',640)
    p.lines([(90,425,760,425)],INK,3);p.text(90,474,c['n'].upper()+'. COLLECT THEM ALL.','IMFell',26,INK,'ls',700)
def back(p,k,c):
    p.text(56,110,"Tonight you're",'PinyonScript',64,INK,'ls');p.text(CW-56,118,c['n'],'CinzelDecorative',50,RED,'rs',700);p.lines([(56,150,CW-56,150)],GOLD,5)
    job(p,c,56,206,1070,50,'IMFell');p.text(56,505,'Ten points to whoever finishes their vegetables.','IMFell',34,RED,'ls')
Q=[('Pick a pudding','a. treacle tart','b. jelly','c. a cake you baked','d. whatever is fanciest'),('Pick a pet','a. an owl','b. a toad','c. a cat','d. a snake'),('A door says do not enter','a. go in','b. find a book about it','c. go and tell someone','d. send someone else in'),('Pick a seat on the train','a. any free one','b. near the front','c. next to anyone lonely','d. the best one, for you'),('Your best subject','a. flying','b. charms','c. herbology','d. potions'),('At a feast you','a. eat everything','b. talk about the homework','c. pass the dishes','d. complain about the dishes')]
def card(p,n):
    c1=(RED,DKG)[n]
    p.text(90,190,'The Sorting Hat','CinzelDecorative',110,c1,'ls',1480);p.text(90,260,'FOR TWO. PLAY IT OVER DINNER, BEFORE THE FILM','CinzelDecorative',34,INK,'ls',1480)
    p.para(90,320,'Circle your own answer to each question. Then guess what your partner picked and write it in the last box. One point for every right guess. Mostly a: brave. Mostly b: clever. Mostly c: loyal. Mostly d: ambitious.','IMFell',40,1480,INK)
    y=640
    for i,(q,*a) in enumerate(Q):
        p.text(90,y,str(i+1)+'. '+q,'IMFell',46,c1,'ls',1480)
        for j,s in enumerate(a):p.text(120+(j%2)*660,y+62+(j//2)*54,s,'IMFell',40,INK,'ls',620)
        p.text(1360,y+62,'THEM','CinzelDecorative',26,INK,'ms');p.box(1310,y+78,1410,y+150,INK,3);y+=210
    p.text(90,1940,'Most points picks the film. Your house wins the cup.','IMFell',42,c1,'ls',1480)
    p.lines([(90,2010,1570,2010)],GOLD,5)
    for i in(0,1):
        for q in range(5):
            x=830+q*120;y=DISH['y'][i]-16
            p.draw(lambda d,x=x,y=y:[d.ellipse((x-14,y-14,x+14,y+14),fill=255),d.polygon([(x-14,y-4),(x-50,y-20),(x-40,y),(x-50,y+8)],fill=255),d.polygon([(x+14,y-4),(x+50,y-20),(x+40,y),(x+50,y+8)],fill=255)],GOLD if not p.low else TONER)
    p.text(90,2320,'HOW MANY SNITCHES IS THE FOOD WORTH?','CinzelDecorative',40,INK,'ls',1480)
IST=['letters','hall','chess','board','cloak','wand'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.15,1.15,1.15,1.1,1.05]
INT=['bring a wand, any stick will do','jumpers will be handed out','bring your chess face','mind the trapdoor','no invisible guests','your scar is optional']
def invite(k):
    p=Page(IW,IH,(150,110,70),330+k);p.CREDIT=SHORT
    p.draw(lambda d:[d.line((540,0,540,IH),fill=255,width=18),d.line((0,940,IW,940),fill=255,width=18)],(230,214,180),.9)
    p.block(130,140,950,1800,(246,236,212),20)
    p.draw(lambda d:d.ellipse((510,170,570,230),outline=255,width=8),(120,90,60))
    p.text(540,320,'OWL POST','CinzelDecorative',80,RED,'ms',760);p.text(540,380,'BY OWL. DO NOT FEED THE OWL AFTER IT DELIVERS.','IMFell',32,INK,'ms',760)
    p.photo(S(IST[k]),ICR[k],700,400,540,640,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=16)
    p.text(540,940,'Dinner and a film. Please reply by owl.','IMFell',42,INK,'ms',740)
    p.text(540,1050,'DELIVER TO','CinzelDecorative',34,INK,'ms',740)
    p.lines([(200,1210,880,1210)],INK,3)
    p.text(540,1310,'ARRIVING AS','CinzelDecorative',32,INK,'ms',740);p.text(540,1410,CAST[k]['n'],'CinzelDecorative',60,RED,'ms',760)
    for y,s in((1580,'FROM'),(1700,'WHEN')):p.text(190,y,s,'CinzelDecorative',36,INK,'ls');p.lines([(330,y+20,890,y+20)],INK,3)
    p.hand(540,1780,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m');return p
TABLE=(50,30,24);ORDER='pumpkin|treacle|roast|chicken|pie|potato'
META={'host':'the gamekeeper','door':('Door sign: platform nine and three quarters','Platform nine and three quarters. Walk straight at the wall. Harry Potter tonight.'),'show':('The first year shopping list','The first year shopping list for Diagon Alley, ticked off: one holly wand, one snowy owl, no broomsticks'),'place':('Collectable wizard card place cards with a secret job','Six collectable wizard cards with a photo on the front and a secret job on the back'),'game':('The sorting hat','Answer six questions and guess your partner\'s answers, then snitches for the food'),'whole':'The Harry Potter kit laid out flat: the platform door sign, the shopping list, wizard card place cards, a sorting hat game and an owl post parcel invite','inside':['A platform sign for the door','The first year shopping list','A wizard card and a secret job for each guest','A sorting hat card for every two guests','An owl post parcel invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
