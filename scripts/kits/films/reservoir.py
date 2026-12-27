"""Reservoir Dogs (1992). Six men in black suits, a breakfast, an argument about tipping, and a job that goes wrong.
Showpiece: the breakfast bill, with the tip in dispute. Door: the warehouse roller door. Place: a paint chip in your colour. Game: the story, hide three details in it. Invite: a diner napkin."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Reservoir Dogs (1992)";KEY='reservoir-dogs-1992';PRE='rd'
STILLS={
 'white':(79,),
 'orange':(54,),
 'blonde':(48,),
 'pink':(67,),
 'joe':(52,),
 'table':(78,),
 'walk':(47,),
 'diner':(69,),
 'roof':(63,),
 'light':(61,)
}
CREDIT="Reservoir Dogs (1992), Miramax. Still via TMDB.";SHORT='Reservoir Dogs (1992). Still via TMDB.'
INK=(22,22,24);RED=(178,30,34);CHECK=(222,236,214);CREAM=(246,240,226);MUST=(206,160,60)
S=lambda i:f'rd-{i}'
CH={'Mr White':(244,242,236),'Mr Orange':(226,116,40),'Mr Blonde':(232,206,120),'Mr Pink':(226,130,160),'Joe Cabot':(60,60,64),'The Tip':(70,130,80)}
CAST=[dict(n='Mr White',st='white',crop=(0.24,0.0,0.72,1),g=1.0,job='You look after the new person. Pick the newest guest and keep their glass full all night. Say you are a professional at least once.'),
 dict(n='Mr Orange',st='orange',crop=(0.26,0.0,0.82,1),g=1.0,job='You have practised one story all week. Tell it with far too much detail: a smell, a sound, a dog. Never admit you rehearsed it.'),
 dict(n='Mr Blonde',st='blonde',crop=(0.5,0.0,0.86,0.8),g=1.0,job='You are the calmest person here. Sip a cold drink through a straw all night. Tap your foot whenever music plays.'),
 dict(n='Mr Pink',st='pink',crop=(0.08,0.0,0.46,1),g=1.0,job='You did not choose your colour and you do not like it. Complain once. When the bill comes, explain at length why you do not tip. Then pay.'),
 dict(n='Joe Cabot',st='joe',crop=(0.03,0.0,0.36,0.82),g=1.0,job='You hand out the names and nobody swaps. Keep a little book of who owes what. Everybody puts in a dollar, no arguments.'),
 dict(n='The Tip',st='table',crop=(0.1,0.0,0.75,1),g=1.0,job='You are the tip. Everybody is meant to put in for you. One person will not, and you will remember who.')]
stock=lambda k:(248,246,240)
NAME=dict(x=430,y=330,w=650,s=110)
GSTOCK=[CREAM,(240,240,236)]
DISH=dict(x=1010,y=(1900,2010),w=540,s=36)
FIELDS=dict(guest=dict(x=540,y=1210,w=640,s=104,f='felt',rot=-1,col=[22,22,24],a='m'),host=dict(x=330,y=1440,w=560,s=78),day=dict(x=330,y=1550,w=330,s=78),time=dict(x=780,y=1550,w=200,s=78))
def door(low):
    p=Page(2480,3508,(150,154,152) if not low else (250,250,250),391,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    G=p.on((120,124,122),(170,170,170))
    if not p.low:
        for y in range(120,3400,64):p.lines([(120,y,2360,y)],(118,122,120),6);p.lines([(120,y+30,2360,y+30)],(176,180,178),3)
    p.box(120,120,2360,3400,INK,10)
    if not p.low:p.block(220,240,2260,760,(238,232,214),0)
    else:p.box(220,240,2260,760,TONER,6)
    p.text(1240,560,'WAREHOUSE','SairaStencilOne',300,INK,'ms',1900)
    p.text(1240,700,'COME STRAIGHT HERE. DO NOT STOP ON THE WAY.','BarlowCondensed-Bold',80,RED,'ms',1900)
    p.photo(S('walk'),(.0,.0,1,1),1800,1012,1240,1420,-1.5,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    if not p.low:p.block(260,2080,2220,2900,(238,232,214),0)
    else:p.box(260,2080,2220,2900,TONER,6)
    for i,t in enumerate(('Black suit. White shirt. Thin black tie.','You will be given a colour. No swapping.','Breakfast is served for dinner.','Leave your real name at the door.')):p.text(340,2240+i*170,t,'SpecialElite',84,INK,'ls',1800)
    p.text(1240,3200,'RESERVOIR DOGS TONIGHT, WITH DINNER','SairaStencilOne',110,p.on((250,250,246),TONER),'ms',2100)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(176,52,44) if not low else (250,250,250),393,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    if not p.low:
        for x in range(0,2480,124):
            for y in range(0,3508,124):
                if (x//124+y//124)%2:p.block(x,y,x+124,y+124,(196,70,58),0,0)
    def ck(q):
        q.lines([(0,y,1500,y) for y in range(560,2500,100)],q.on((150,190,150),(190,190,190)),3)
        q.lines([(180,460,180,2460),(1200,460,1200,2460)],q.on((150,190,150),(190,190,190)),3)
        q.text(80,150,'GUEST CHECK','ArchivoBlack',96,q.on((40,110,60),TONER),'ls',900);q.text(1440,150,'No. 7731','SpecialElite',56,RED,'rs',400)
        for x,t in((80,'TABLE'),(420,'GUESTS'),(760,'SERVER'),(1100,'DATE')):q.text(x,260,t,'BarlowCondensed-Bold',36,q.on((40,110,60),TONER),'ls',300)
        for x,t in((80,'7'),(420,'8'),(760,'#4')):q.hand(x,360,t,size=74,col=BIRO,seed=len(t),w=300)
        q.lines([(0,420,1500,420)],q.on((40,110,60),TONER),5)
        L=[('8','coffee, many refills','7.20'),('3','short stack','8.85'),('4','eggs any style','11.80'),('2','bacon side','3.90'),('5','toast and jam','5.00'),('1','big breakfast plate','5.95'),('1','juice','1.25'),('8','more coffee','0.00'),('','argument about a pop song, 10 min','no charge')]
        for i,(a,b,c) in enumerate(L):
            y=540+i*100;q.hand(90,y,a,size=72,col=BIRO,seed=i,w=80);q.hand(220,y,b,size=72,col=BIRO,seed=10+i,w=950);q.hand(1460,y,c,size=72,col=BIRO,seed=20+i,w=240,a='r')
        y=540+9*100;q.text(1160,y,'TOTAL','ArchivoBlack',54,INK,'rs');q.hand(1460,y,'43.95',size=80,col=BIRO,seed=40,w=240,a='r')
        y+=100;q.text(1160,y,'TIP','ArchivoBlack',54,INK,'rs');q.hand(1460,y,'?',size=100,col=RED,seed=41,w=240,a='r')
        N=[('a dollar each. 8 dollars. -Joe',BIRO),('in.  in.  in.  in.  in.  in.',BIRO),('pink: no.',RED),('he blames society',PENCIL),('pink: cough up a dollar.  -Joe',BIRO),('fine.',RED)]
        for i,(t,c) in enumerate(N):q.hand(220,y+120+i*100,t,size=70,col=c,seed=50+i,w=1200,rot=(-1,1,-2,0,-1,2)[i])
    p.slip(1240,1500,1500,2560,-2,CHECK,ck,13)
    p.draw(lambda d:d.ellipse((1640,2460,2060,2880),outline=255,width=22),(120,78,52) if not p.low else (160,160,160))
    p.photo(S('diner'),(.0,.0,1,1),860,484,700,3080,-3,1.0,border=16,tapes=((0,-1,90),))
    p.photo(S('table'),(.0,.0,1,1),860,484,1780,3120,3,1.0,border=16,tapes=((0,-1,80),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    col=CH[c['n']];p.box(40,40,CW-40,F-40,(190,190,186),3,8)
    if not p.low:p.block(60,60,360,F-60,col,6)
    else:p.box(60,60,360,F-60,TONER,5,6)
    p.photo(S(c['st']),c['crop'],240,240,210,210,-2,c['g'],border=10,credit=False)
    on=p.on((250,250,246) if c['n'] in('Joe Cabot','The Tip','Mr Orange') else INK,TONER)
    p.text(210,410,c['n'].upper(),'BarlowCondensed-Bold',40,on,'ms',260)
    p.text(210,460,('SHADE '+str(101+k*7)),'SpecialElite',26,on,'ms',260)
    p.lines([(430,380,CW-90,380)],INK,3)
    p.text(430,450,'Your colour tonight. No swapping.','SpecialElite',34,INK,'ls',650)
def back(p,k,c):
    p.text(60,115,'Your end of the job','BarlowCondensed-Bold',60,RED,'ls',620);p.text(CW-60,115,c['n'],'SpecialElite',44,INK,'rs',420)
    p.lines([(60,145,CW-60,145)],INK,4)
    job(p,c,60,220,1060,46,'SpecialElite');p.text(60,505,'Do not tell anyone your real job. Or your real name.','SpecialElite',30,(40,110,60),'ls',1060)
D=['a train station men\'s room','four deputies','a German shepherd','a hand dryer','a black tie','a little black book','a radio show','a cup of coffee','a rooftop','a warehouse','a pair of sunglasses','a dollar tip']
def card(p,n):
    c1=(RED,(40,110,60))[n]
    if not p.low:p.block(0,0,150,GH,INK,0)
    else:p.lines([(150,0,150,GH)],TONER,6)
    p.text(75,GH//2,'THE STORY','SairaStencilOne',110,p.on((250,250,246),TONER) if not p.low else TONER,'mm',None,rot=90)
    p.text(230,230,'Hide three details','ArchivoBlack',96,c1,'ls',1340);p.text(230,300,'FOR TWO. ONE TELLS, ONE LISTENS','BarlowCondensed-Bold',44,INK,'ls',1340)
    p.para(230,380,'The teller secretly ticks three details from the list and tells a true sounding story, about a minute long, with those three in it and as many other details from the list as they like, as cover. Every detail must sound like it belongs. The listener then names the three ticked ones. One point to the listener for each found, one point to the teller for each missed. Swap and go again.','SpecialElite',38,1340,INK,1.34)
    y=960
    for i,t in enumerate(D):
        yy=y+i*84;p.box(230,yy-40,270,yy,INK,4);p.text(300,yy-4,t,'SpecialElite',46,INK,'ls',620)
    p.box(980,930,1570,1460,INK,4)
    p.text(1275,1000,'SCORE','ArchivoBlack',48,c1,'ms')
    for i,t in enumerate(('Round','Teller','Listener')):p.text(1010+i*190,1070,t,'BarlowCondensed-Bold',32,INK,'ls',180)
    for r in range(4):
        yy=1140+r*80;p.text(1040,yy+40,str(r+1),'SpecialElite',40,INK,'ms');p.lines([(1200,yy+50,1360,yy+50),(1390,yy+50,1550,yy+50)],INK,3)
    p.box(980,1760,1570,2090,INK,4)
    p.text(1010,1820,'COFFEE FOR THE FOOD','BarlowCondensed-Bold',34,c1,'ls',540)
    for i in(0,1):
        for q in range(5):
            x=1350+q*46;y=DISH['y'][i]+44
            if p.low:p.draw(lambda d,x=x,y=y:[d.rectangle((x-16,y-30,x+14,y),outline=255,width=4),d.arc((x+6,y-24,x+26,y-6),270,90,fill=255,width=4)],TONER)
            else:p.draw(lambda d,x=x,y=y:[d.rectangle((x-16,y-30,x+14,y),fill=255),d.arc((x+6,y-24,x+26,y-6),270,90,fill=255,width=5)],(120,78,52))
    p.para(230,2000,'Most points picks the film. Lowest points leaves the tip.','SpecialElite',38,700,INK,1.3)
IST=['walk','diner','roof','light','table','joe'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['black suit, white shirt','breakfast for dinner','be on time. no talking.','bring a dollar for the tip','we meet at the warehouse after','do not be late, mr '+'pink']
def invite(k):
    p=Page(IW,IH,(40,40,44),450+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(90,130,990,1790,(252,252,248),2)
    p.draw(lambda d:[d.rectangle((120+i*6,160+i*6,960-i*6,1760-i*6),outline=255,width=2) for i in range(3)],(210,210,206))
    for x in range(150,940,60):p.draw(lambda d,x=x:[d.ellipse((x,180,x+30,210),outline=255,width=3),d.ellipse((x,1710,x+30,1740),outline=255,width=3)],(210,210,206))
    p.hand(540,330,'breakfast for dinner',font='PermanentMarker',size=82,col=INK,rot=-2,seed=k,a='m',w=780)
    p.photo(S(IST[k]),ICR[k],640,360,540,620,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.hand(540,930,'dinner and a film. leave a tip.',size=70,col=BIRO,rot=-1,seed=k+3,a='m',w=760)
    p.hand(540,1020,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m')
    p.lines([(220,1230,860,1230)],INK,3)
    p.text(540,1300,'YOUR COLOUR: '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',38,RED,'ms',760)
    for y,s in((1440,'HOST'),(1550,'WHEN')):p.text(200,y,s,'BarlowCondensed-Bold',32,INK,'ls',200);p.lines([(320,y+16,880,y+16)],INK,3)
    p.draw(lambda d:d.ellipse((700,1580,940,1700),outline=255,width=10),(150,110,80));return p
TABLE=(150,48,42);ORDER='pancake|hash|bacon|steak|breakfast|pie'
META={'host':'the man with the little black book','door':('Door sign: the warehouse','Warehouse, come straight here. Black suit, white shirt, thin black tie, you will be given a colour. Reservoir Dogs tonight.'),'show':('The breakfast bill, tip in dispute','A diner guest check for table seven: eight coffees, eggs and short stacks, and the tip line argued in three pens'),'place':('Paint chip place cards in your colour, with a secret job','Six paint chips, one per colour, with a photo on the front and a secret job on the back'),'game':('The story: hide three details','Tell a story with three secret details from the list, your partner has to name them, then coffee cups for the food'),'whole':'The Reservoir Dogs kit laid out flat: the warehouse door, the breakfast bill, paint chip place cards, the hide three details card and a diner napkin invite','inside':['A warehouse door sign','The breakfast bill, with the tip in dispute','A paint chip and a secret job for each guest','A story card for every two guests','A diner napkin invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
