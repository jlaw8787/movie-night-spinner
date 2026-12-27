"""Airplane! (1980). The crew of Flight 209 get food poisoning from the fish, and a former pilot who is scared of flying has to land the plane.
Showpiece: the in-flight meal card. Door: the flight deck door. Place: a sick bag. Game: take it literally. Invite: a captain's announcement card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Airplane! (1980)";KEY='airplane-1980';PRE='ap'
STILLS={
 'ted':(15,),
 'elaine':(24,),
 'rumack':(16,),
 'oveur':(22,),
 'steve':(34,),
 'deck':(8,),
 'skeleton':(10,),
 'radio':(0,),
 'crew':(32,),
 'hair':(17,)
}
CREDIT="Airplane! (1980), Paramount Pictures. Still via TMDB.";SHORT='Airplane! (1980). Still via TMDB.'
INK=(30,30,40);ORG=(226,104,40);RED=(196,48,44);NAVY=(30,44,90);CREAM=(246,238,218);MUST=(220,170,60)
S=lambda i:f'ap-{i}'
CAST=[dict(n='Ted Striker',st='ted',crop=(0.4,0.0,1.0,1),g=1.0,job='You used to fly and now you are scared of it. Tell the person next to you a very long story about your past. Keep going even if they nod off.'),
 dict(n='Elaine Dickinson',st='elaine',crop=(0.56,0.0,1.0,1),g=1.0,job='You are the stewardess. Bring things round with a calm smile. Ask everyone to put their tray tables up before pudding.'),
 dict(n='Dr Rumack',st='rumack',crop=(0.12,0.0,0.76,1),g=1.0,job='You are a doctor and completely serious. Answer every question as literally as you can. Never smile while you do it.'),
 dict(n='Captain Oveur',st='oveur',crop=(0.6,0.0,1.0,1),g=1.0,job='You are the captain. Say Roger whenever anyone agrees with you. If somebody called Roger is at the table, say it twice.'),
 dict(n='Steve McCroskey',st='steve',crop=(0.0,0.0,0.46,1),g=1.0,job='You picked the wrong week to quit something. Announce you are giving up one thing tonight, salt or bread or pudding. Give in by the end.'),
 dict(n='Otto',st='elaine',crop=(0.0,0.14,0.5,1),g=1.0,job='You are the inflatable autopilot. Smile and say nothing. Whenever the host leaves the room, you are in charge of the table.')]
stock=lambda k:(250,250,246)
NAME=dict(x=520,y=330,w=600,s=108)
GSTOCK=[CREAM,(244,244,238)]
DISH=dict(x=110,y=(2150,2250),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1270,w=640,s=104,f='felt',rot=-1,col=[30,30,40],a='m'),host=dict(x=330,y=1490,w=560,s=78),day=dict(x=330,y=1600,w=330,s=78),time=dict(x=780,y=1600,w=200,s=78))
def stripes(p,y,h,x0=0,x1=2480):
    for i,c in enumerate((MUST,ORG,RED)):
        if not p.low:p.block(x0,y+i*h,x1,y+(i+1)*h,c,0)
        else:p.lines([(x0,y+i*h+h//2,x1,y+i*h+h//2)],TONER,4)
def door(low):
    p=Page(2480,3508,(214,212,206),421,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    p.box(160,120,2320,3388,(130,130,130),8,40)
    stripes(p,300,60)
    p.text(1240,720,'FLIGHT DECK','Michroma',190,NAVY,'ms',2000)
    p.text(1240,850,'CREW ONLY. AUTOPILOT IN COMMAND','JosefinSans',80,INK,'ms',2000,700)
    p.photo(S('deck'),(.0,.0,1,1),1700,956,1240,1540,-1.5,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,(a,b) in enumerate((('FASTEN SEAT BELT','We are about to eat.'),('NO SMOKING','Some of us are trying to quit.'),('TRAY TABLES','Up, until the food comes.'))):
        y=2260+i*280
        if not p.low:p.block(300,y,1100,y+180,(40,40,44),14)
        else:p.box(300,y,1100,y+180,TONER,5,14)
        p.text(700,y+120,a,'Michroma',56,p.on((250,220,140),TONER),'ms',740)
        p.text(1180,y+120,b,'JosefinSans',72,INK,'ls',1050,500)
    p.text(1240,3260,'AIRPLANE! TONIGHT, WITH DINNER','Michroma',80,p.on(RED,TONER),'ms',2000)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,CREAM,423,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    stripes(p,140,40)
    p.text(1240,420,'Trans American','Lobster',170,NAVY,'ms',1800)
    p.text(1240,540,'FLIGHT 209. LOS ANGELES TO CHICAGO. DINNER SERVICE','JosefinSans',62,INK,'ms',2100,700)
    p.lines([(300,610,2180,610)],(160,150,130),3)
    def course(y,h,items):
        p.text(1240,y,h,'Michroma',72,RED,'ms',1800)
        for i,t in enumerate(items):p.text(1240,y+120+i*100,t,'JosefinSans',74,INK,'ms',1900,400)
        return y+120+len(items)*100+90
    y=course(780,'TO BEGIN',['Shrimp cocktail, first class only','Cheese and onion puffs from the flight deck'])
    p.text(1240,y,'THE MAIN COURSE','Michroma',72,RED,'ms',1800)
    p.text(1240,y+120,'Your choice of','JosefinSans',74,INK,'ms',1900,400)
    for i,(t,n) in enumerate((('Steak','Grilled, with potatoes'),('Fish','Today\'s catch, with rice'))):
        yy=y+270+i*170;p.box(660,yy-80,750,yy+10,INK,5);p.text(800,yy,t,'Michroma',80,NAVY,'ls',400);p.text(1250,yy,n,'JosefinSans',68,INK,'ls',900,400)
    f=y+440;p.strike([(665,f-75),(745,f+5)],BIRO,9);p.strike([(665,f+5),(745,f-75)],BIRO,9);p.strike([(790,f-28),(2160,f-34)],BIRO,7)
    t=y+270;p.strike([(675,t-40),(705,t),(760,t-100)],BIRO,9)
    p.hand(1760,f+130,'changed my mind. steak.',size=84,col=BIRO,rot=-3,seed=3,a='m',w=800)
    y=course(y+700,'TO FINISH',['Airline cheesecake','Coffee or tea, with a biscuit'])
    p.para(300,y+10,'Our crew eat a different meal from the passengers, just in case. Tonight we are all having the same thing. If you feel unwell, please tell a member of the crew, if there are any left.','JosefinSans',56,1880,INK,1.32,'l',400)
    def q(t,x,y,r):p.hand(x,y,t,size=78,col=BIRO,rot=r,seed=len(t),a='m',w=1000)
    p.photo(S('crew'),(.0,.0,1,1),900,506,700,3020,-3,1.0,border=14,tapes=((0,-1,90),))
    q('"Surely you can\'t be serious."',1760,2830,-2);q('"I am serious... and don\'t call me Shirley."',1760,2950,-1)
    q('"Looks like I picked the wrong week',1760,3110,1);q('to quit smoking."',1760,3190,1)
    stripes(p,3370,30)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(40,40,CW-40,F-40,NAVY,3,8)
    B=[(80,90),(420,90),(420,470),(80,470)]
    if not p.low:p.draw(lambda d:d.polygon(B,fill=255),(244,240,228),1.)
    p.draw(lambda d:[d.line(B+B[:1],fill=255,width=5),d.line((80,150,420,150),fill=255,width=3)],p.on((150,140,120),TONER))
    for x in range(90,420,36):p.lines([(x,90,x+18,60)],p.on((150,140,120),TONER),3)
    p.text(250,130,'FOR MOTION SICKNESS','JosefinSans',22,RED,'ms',320,700)
    p.photo(S(c['st']),c['crop'],220,220,250,300,-2,c['g'],border=8,credit=False)
    p.text(250,450,'TRANS AMERICAN','Michroma',20,NAVY,'ms',320)
    p.lines([(520,400,CW-90,400)],INK,3)
    p.text(520,460,'SEAT '+str(12+k)+'C. '+c['n'].upper(),'Michroma',26,NAVY,'ls',580)
def back(p,k,c):
    p.text(60,115,'Crew briefing','Lobster',64,RED,'ls',560);p.text(CW-60,115,c['n'],'Michroma',32,NAVY,'rs',500)
    p.lines([(60,145,CW-60,145)],INK,4)
    job(p,c,60,220,1060,48,'JosefinSans');p.text(60,505,'Keep your job to yourself. We are all counting on you.','JosefinSans',32,NAVY,'ls',1060)
QS=['What is your sign?','How did you find dinner?','Do you have the time?','Can you give me a hand?','What is up?','Shall I take your coat?','How do you take your coffee?','Can you hold, please?','Is this seat taken?','What is the matter?','Can I get a lift?','Will you make a toast?']
def card(p,n):
    c1=(RED,NAVY)[n]
    stripes(p,70,26,0,GW)
    p.text(90,330,'Take it literally','Lobster',150,c1,'ls',1480);p.text(90,410,'FOR TWO. KEEP A STRAIGHT FACE','Michroma',40,INK,'ls',1480)
    p.para(90,490,'Take turns. One of you asks a question from the list. The other answers it as literally as possible, with a completely straight face. If the asker laughs, the answerer scores. If the answerer laughs, nobody does. Example: Can you make me a sandwich? Certainly. You are a sandwich.','JosefinSans',46,1480,INK,1.32,'l',400)
    y=1000
    for i,t in enumerate(QS):
        yy=y+(i//2)*100;x=90+(i%2)*740;p.text(x,yy,str(i+1)+'.','Michroma',38,c1,'ls');p.text(x+80,yy,t,'JosefinSans',48,INK,'ls',640,500)
    p.text(90,1690,'STRAIGHT FACES KEPT','Michroma',36,c1,'ls',900)
    for j,s in enumerate(('YOU','THEM')):
        p.text(90,1790+j*110,s,'Michroma',36,INK,'ls');p.draw(lambda d,j=j:[d.rectangle((300+i*110,1730+j*110,380+i*110,1800+j*110),outline=255,width=4) for i in range(11)],INK)
    p.lines([(90,2020,1570,2020)],INK,4)
    p.text(90,2090,'FISH FOR THE FOOD. WE RECOMMEND THE STEAK','Michroma',30,c1,'ls',1460)
    for i in(0,1):
        for q in range(5):
            x=1000+q*120;y=DISH['y'][i]-16
            p.draw(lambda d,x=x,y=y:[d.ellipse((x-36,y-18,x+20,y+18),outline=255,width=5),d.polygon([(x+16,y),(x+44,y-20),(x+44,y+20)],outline=255,width=5),d.ellipse((x-24,y-6,x-16,y+2),fill=255)],p.on(ORG,TONER))
IST=['skeleton','deck','radio','crew','hair','ted'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['dinner is served on time','we are all counting on you','please stay in your seat','choose the steak','do not call me shirley','bring a sense of humour']
def invite(k):
    p=Page(IW,IH,(30,44,90),480+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(100,100,980,1820,CREAM,30)
    stripes(p,160,22,100,980)
    p.text(540,330,'This is your','Lobster',86,NAVY,'ms',760);p.text(540,420,'CAPTAIN SPEAKING','Michroma',52,RED,'ms',760)
    p.photo(S(IST[k]),ICR[k],640,360,540,670,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,950,'Dinner and a film. Please fasten your seat belt.','JosefinSans',36,INK,'ms',780,500)
    p.hand(540,1050,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m')
    p.lines([(220,1290,860,1290)],INK,3)
    p.text(540,1360,'FLYING AS '+CAST[k]['n'].upper(),'Michroma',30,RED,'ms',760)
    for y,s in((1500,'HOST'),(1610,'BOARDING')):p.text(190,y,s,'Michroma',22,INK,'ls',140);p.lines([(330,y+16,880,y+16)],INK,3)
    p.text(540,1740,'FLIGHT 209. NO FISH, PLEASE.','Michroma',26,NAVY,'ms',760);return p
TABLE=(30,44,90);ORDER='steak|lasagne|shrimp|puff|cheesecake|biscotti'
META={'host':'the captain','door':('Door sign: the flight deck','Flight deck, crew only, autopilot in command. Fasten seat belt, no smoking, some of us are trying to quit. Airplane! tonight.'),'show':('The in-flight meal card','The Trans American Flight 209 dinner card: steak or fish, with the fish ticked, crossed out and changed to steak'),'place':('Sick bag place cards with a secret job','Six airline sick bags with a photo on the front and a secret job on the back'),'game':('Take it literally','Ask a question from the list, answer it as literally as you can with a straight face, then fish for the food'),'whole':'The Airplane! kit laid out flat: the flight deck door, the in-flight meal card, sick bag place cards, a take it literally card and a captain\'s announcement invite','inside':['A flight deck sign for the door','The in-flight meal card','A sick bag and a secret job for each guest','A take it literally card for every two guests','A captain\'s announcement invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
