"""Dirty Dancing (1987). A summer at Kellerman's in 1963, a watermelon, and a lift practised in a lake.
Showpiece: the resort activities board. Door: staff quarters. Place: a dance card with its little pencil. Game: count the beat, mambo on every three. Invite: a resort matchbook."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Dirty Dancing (1987)";KEY='dirty-dancing-1987';PRE='dd'
STILLS={
 'baby':(51,),
 'johnny':(35,),
 'lesson':(32,),
 'family':(39,),
 'billy':(37,),
 'staff':(38,),
 'lake':(44,),
 'lift':(53,),
 'studio':(18,),
 'car':(29,),
 'floor':(28,),
 'pair':(31,)
}
CREDIT="Dirty Dancing (1987), Vestron Pictures. Still via TMDB.";SHORT='Dirty Dancing (1987). Still via TMDB.'
INK=(40,30,36);PINK=(214,96,124);MINT=(150,196,170);CREAM=(246,238,224);CORK=(176,132,88);GRN=(40,96,72)
S=lambda i:f'dd-{i}'
CAST=[dict(n='Baby Houseman',st='baby',crop=(0.24,0.0,0.76,1),g=1.0,job='You are going to change the world, starting with the seating plan. Ask to learn a dance. Carry something heavy in with both arms.'),
 dict(n='Johnny Castle',st='johnny',crop=(0.3,0.0,0.68,0.95),g=1.0,job='You teach the lessons. Tell one guest this is your dance space and that is theirs. Make an entrance just before pudding.'),
 dict(n='Penny Johnson',st='lesson',crop=(0.2,0.0,0.48,0.75),g=1.0,job='You are the best dancer here and you know it. Show someone one step, properly. Count out loud while you eat.'),
 dict(n='Dr Jake Houseman',st='family',crop=(0.44,0.0,0.68,0.75),g=1.05,job='You are a doctor on holiday. Be polite but disapprove of one guest all night. Apologise to them at the end.'),
 dict(n='Max Kellerman',st='family',crop=(0.66,0.0,0.94,0.85),g=1.05,job='You own the place. Tell everyone how many summers you have been doing this. Make a little speech about the old days.'),
 dict(n='Billy Kostecki',st='billy',crop=(0.12,0.0,0.6,1),g=1.1,job='You know everyone on staff. Sneak one guest a second helping. Look nervous whenever the owner walks past.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=380,w=540,s=100)
GSTOCK=[CREAM,(238,244,236)]
DISH=dict(x=90,y=(2180,2280),w=560,s=44)
FIELDS=dict(guest=dict(x=540,y=1236,w=640,s=100,f='felt',rot=-1,col=[40,30,36],a='m'),host=dict(x=330,y=1440,w=560,s=80),day=dict(x=330,y=1550,w=330,s=80),time=dict(x=760,y=1550,w=200,s=80))
def door(low):
    p=Page(2480,3508,(232,236,226),331,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    if not p.low:p.block(160,160,2320,960,GRN,40)
    p.box(160,160,2320,960,p.on(CREAM,TONER),10,40)
    p.text(1240,480,'STAFF QUARTERS','Limelight',230,p.on(CREAM,TONER),'ms',2000)
    p.text(1240,700,'GUESTS ARE NOT ALLOWED PAST THIS SIGN','JosefinSans',80,p.on(CREAM,TONER),'ms',2000,700)
    p.text(1240,860,'BY ORDER OF THE MANAGEMENT, KELLERMAN\'S, SUMMER 1963','JosefinSans',50,p.on(CREAM,TONER),'ms',2000,500)
    p.photo(S('lake'),(.0,.0,1,1),1900,1068,1240,1720,1.5,1.15,border=30,tapes=((-.9,-1,-30),(.9,-1,30)))
    for i,t in enumerate(('Unless you are carrying a watermelon.','Tonight, guests are welcome. Just this once.','Leave your corner at the door.')):p.text(1240,2470+i*120,t,'JosefinSans',76,INK,'ms',2200,500)
    p.text(1240,2950,'Dirty Dancing tonight, with dinner','Pacifico',130,PINK,'ms',2200)
    p.hand(1240,3260,'the music is on in the back. come in',size=100,col=BIRO,rot=-1.5,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250),333,low);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,3508,CORK,0);p.draw(lambda d:[d.point((x,y),fill=255) for x in range(0,2480,13) for y in range(0,3508,17)],(150,108,70),.4)
    p.slip(1240,330,1900,360,-1,CREAM,lambda q:[q.text(950,190,'Kellerman\'s','Pacifico',150,PINK,'ms',1700),q.text(950,300,'THIS WEEK AT THE RESORT. ALL GUESTS WELCOME','JosefinSans',50,INK,'ms',1700,600)],7)
    D=[('MONDAY','Merengue lesson, main hall, with Johnny and Penny. Beginners at the back.'),('TUESDAY','Lake afternoon. Swimming, boating, and balance practice for the brave.'),('WEDNESDAY','Lawn games after lunch. Tea at four. Cardigans optional.'),('THURSDAY','Staff night off. Staff quarters out of bounds to all guests. All of them.'),('FRIDAY','Guest dancers at the Sheldrake. The bus leaves at seven, sharp.'),('SATURDAY','End of season show. Lisa Houseman performs the hula.')]
    for i,(d,t) in enumerate(D):
        x=380+(i%2)*1100;y=820+(i//2)*560;r=(-2,2,1.5,-1.5,-1,2)[i]
        p.slip(x+340,y+200,880,440,r,(CREAM,(236,246,240),(250,232,236))[i%3],lambda q,d=d,t=t:[q.text(60,110,d,'Limelight',76,PINK,'ls',760),q.lines([(60,140,820,140)],INK,3),q.para(60,210,t,'JosefinSans',46,760,INK,1.3,wt=400)],40+i)
        p.draw(lambda dd,x=x,y=y:dd.ellipse((x+320,y-20,x+360,y+20),fill=255),RED)
    p.photo(S('lift'),(.0,.0,1,1),860,480,760,2660,-3,1.05,border=22)
    p.photo(S('lesson'),(.0,.0,1,1),860,480,1720,2700,3,1.05,border=22)
    p.slip(1240,3260,1500,240,1,CREAM,lambda q:[q.hand(60,150,'last dance of the season. everyone up. even the doctor.',size=70,col=BIRO,seed=3,w=1400)],9)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(40,40,CW-40,F-40,(250,236,240),20)
    p.box(40,40,CW-40,F-40,p.on(PINK,TONER),5,20);p.box(56,56,CW-56,F-56,p.on(PINK,TONER),2,16)
    p.photo(S(c['st']),c['crop'],300,360,240,F//2,-2,c['g'],border=12,credit=False)
    p.text(560,150,'Dance Card','Pacifico',62,PINK,'ls',540)
    p.text(560,200,'KELLERMAN\'S, SUMMER 1963','JosefinSans',26,INK,'ls',540,600)
    p.lines([(560,400,CW-80,400)],INK,3)
    p.text(560,450,'Saving the last dance for '+c['n'],'JosefinSans',26,INK,'ls',540,500)
    p.draw(lambda d:[d.line((CW-150,60,CW-90,250),fill=255,width=3),d.line((CW-90,250,CW-80,360),fill=255,width=12)],p.on((180,150,90),TONER))
def back(p,k,c):
    p.text(60,120,'Your part','Pacifico',70,PINK,'ls',500);p.text(CW-60,120,c['n'],'Limelight',44,GRN,'rs',600)
    p.lines([(60,150,CW-60,150)],INK,4)
    job(p,c,60,220,1060,48,'JosefinSans');p.text(60,505,'Nobody puts anyone in a corner tonight.','JosefinSans',32,PINK,'ls',1060)
def card(p,n):
    c1=(PINK,GRN)[n]
    p.text(90,220,'Count the Beat','Pacifico',130,c1,'ls',1480);p.text(90,300,'THE WHOLE TABLE PLAYS. FEEL IT, DO NOT JUST COUNT IT','JosefinSans',38,INK,'ls',1480,700)
    p.para(90,370,'Go round the table counting up from one, a number each. Any number with a 3 in it, or that three goes into, you say mambo instead. Miss it, or say mambo when you should not, and you sit out that round. Last one counting wins the round.','JosefinSans',44,1480,INK,1.32,wt=400)
    p.text(90,820,'For example: one, two, mambo, four, five, mambo, seven, eight, mambo, ten.','JosefinSans',42,c1,'ls',1480,500)
    p.text(90,960,'ROUNDS YOU WON','Limelight',56,c1,'ls',1000)
    for i in range(10):
        x=130+(i%5)*290;y=1110+(i//5)*300;p.draw(lambda d,x=x,y=y:d.ellipse((x,y,x+180,y+180),outline=255,width=5),INK);p.text(x+90,y+120,str(i+1),'Limelight',70,c1,'ms')
    p.text(90,1780,'Harder: say merengue on any number with a 7 in it, too.','JosefinSans',44,INK,'ls',1480,500)
    p.text(90,1880,'Most rounds won picks the film. The loser carries the watermelon.','JosefinSans',44,INK,'ls',1480,500)
    p.lines([(90,2030,1570,2030)],INK,4)
    p.text(90,2100,'WATERMELON SLICES FOR THE FOOD, OUT OF FIVE','JosefinSans',38,c1,'ls',1000,700)
    for i in(0,1):
        for q in range(5):
            x=880+q*130;y=DISH['y'][i]-34
            if p.low:p.draw(lambda d,x=x,y=y:d.chord((x-46,y-46,x+46,y+46),0,180,outline=255,width=5),TONER)
            else:p.draw(lambda d,x=x,y=y:d.chord((x-46,y-46,x+46,y+46),0,180,fill=255),(90,150,90));p.draw(lambda d,x=x,y=y:d.chord((x-38,y-38,x+38,y+38),0,180,fill=255),(220,70,90))
IST=['lift','studio','car','floor','pair','staff'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.0,1.0,1.05,1.0,1.05]
INT=['bring dancing shoes','we start with the basics','the car is out the front','dress up a little','bring a cardigan for later','the staff are coming too']
def invite(k):
    p=Page(IW,IH,(36,60,52),390+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(120,120,960,1820,(250,236,240),26)
    p.block(120,1640,960,1820,PINK,26)
    p.draw(lambda d:[d.line((150,1640,930,1640),fill=255,width=4)],(120,60,80))
    p.draw(lambda d:[d.rounded_rectangle((180+i*80,1690,230+i*80,1800),10,fill=255) for i in range(10)],(240,220,200))
    p.draw(lambda d:[d.ellipse((182+i*80,1670,228+i*80,1716),fill=255) for i in range(10)],(200,40,50))
    p.text(540,280,'Kellerman\'s','Pacifico',110,PINK,'ms',760);p.text(540,350,'IN THE MOUNTAINS. SUMMER 1963','JosefinSans',32,INK,'ms',760,600)
    p.photo(S(IST[k]),ICR[k],660,400,540,620,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,920,'Dinner, dancing and a film. Strike to light.','JosefinSans',36,INK,'ms',760,500)
    p.lines([(220,1250,860,1250)],INK,3)
    p.text(540,1330,'DANCING AS '+CAST[k]['n'].upper(),'JosefinSans',34,GRN,'ms',760,700)
    for y,s in((1440,'HOST'),(1550,'WHEN')):p.text(220,y,s,'JosefinSans',28,INK,'ls',200,700);p.lines([(320,y+16,860,y+16)],INK,3)
    p.hand(540,1010,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m');return p
TABLE=(52,72,62);ORDER='watermelon|brisket|cheeseburger|devilled|onion|sorbet'
META={'host':'Max Kellerman','door':('Door sign: staff quarters','Staff quarters, guests not allowed, unless you are carrying a watermelon. Dirty Dancing tonight.'),'show':("The resort activities board","Kellerman's activities board for the week: a merengue lesson, balance practice at the lake, the Sheldrake, and the end of season show"),'place':('Dance card place cards with a secret job','Six dance cards with a photo on the front and a secret job on the back'),'game':('Count the beat','Count round the table and say mambo on every three, then watermelon slices for the food'),'whole':'The Dirty Dancing kit laid out flat: the staff quarters door sign, the activities board, dance card place cards, a count the beat card and a matchbook invite','inside':['A staff quarters sign for the door',"Kellerman's activities board for the week",'A dance card and a secret job for each guest','A count the beat card for every two guests','A resort matchbook invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
