"""Finding Nemo (2003). A nervous clownfish crosses the ocean to Sydney, with a forgetful blue tang for company, to find his son, who sits in a dentist's fish tank.
Showpiece: the Tank Gang's escape plan. Door: a reef sign at the drop-off. Place: a seashell with the photo inside. Game: speak whale, guess the stretched out word. Invite: a dentist's appointment reminder for 42 Wallaby Way, Sydney."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Finding Nemo (2003)";KEY='finding-nemo-2003';PRE='fn'
STILLS={
 'marlin':(24,),
 'nemo':(30,),
 'dory':(13,),
 'bruce':(20,),
 'gill':(7,),
 'crush':(33,),
 'reef':(15,),
 'coral':(21,),
 'ocean':(22,),
 'dropoff':(23,)
}
CREDIT="Finding Nemo (2003), Pixar, Walt Disney Pictures. Still via TMDB.";SHORT='Finding Nemo (2003). Still via TMDB.'
INK=(20,40,56);SEA=(18,92,136);DEEP=(12,52,78);TEAL=(0,140,150);ORG=(238,108,34);SAND=(238,222,186);CREAM=(250,246,236);CHALK=(238,240,230);YEL=(248,206,64);MINT=(150,214,204);SHELL=(246,196,170)
S=lambda i:f'fn-{i}'
CAST=[dict(n='Marlin',st='marlin',crop=(0.58,0.0,0.88,0.56),g=1.0,job='You worry. A lot. Check that everyone has a napkin and knows where the exits are. Tell one joke about a clownfish, then admit you are not that funny.'),
 dict(n='Nemo',st='nemo',crop=(0.04,0.44,0.28,0.86),g=1.0,job='It is your first night out and you are ready for anything. Ask for the salt from the far end of the table. Point out that you can do it yourself.'),
 dict(n='Dory',st='dory',crop=(0.38,0.08,0.66,0.66),g=1.0,job='You forget things. Introduce yourself to the person next to you at least twice. Keep the table going when it gets slow. Just keep talking.'),
 dict(n='Bruce',st='bruce',crop=(0.47,0.16,0.9,0.86),g=1.0,job='You are a shark trying very hard to be good. Remind the table that fish are friends. If anyone cuts their finger, leave the room.'),
 dict(n='Gill',st='gill',crop=(0.45,0.0,0.67,0.62),g=1.35,job='You lead the Tank Gang and you always have a plan. Draw an escape route on a napkin. Ask who is with you.'),
 dict(n='Crush',st='crush',crop=(0.56,0.1,0.77,0.46),g=1.0,job='You are a sea turtle, one hundred and fifty years old and very relaxed. Tell everyone to chill. Give a slow high five to anyone who gets something right.')]
stock=lambda k:CREAM
NAME=dict(x=500,y=300,w=600,s=112)
GSTOCK=[(238,246,246),(250,244,230)]
DISH=dict(x=300,y=(2200,2290),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1200,w=620,s=104,f='felt',rot=-1,col=[20,40,56],a='m'),host=dict(x=330,y=1430,w=560,s=74),day=dict(x=330,y=1540,w=330,s=74),time=dict(x=790,y=1540,w=200,s=74))
def waves(p,x0,x1,y,amp,per,col,w=6,n=1,gap=30):
    for k in range(n):
        xs=np.arange(x0,x1+4,4);ys=y+k*gap+amp*np.sin((xs-x0)/per*2*np.pi);P=list(zip(xs,ys))
        p.draw(lambda d,P=P:d.line(P,fill=255,width=w,joint='curve'),col)
def turtle(p,x,y,r,col=(96,150,70),fill=True):
    """a little sea turtle from above: shell, head and four flippers"""
    sh=lambda d,o:[d.ellipse((x-r*.62,y-r*.78,x+r*.62,y+r*.78),**o),d.ellipse((x-r*.22,y-r*1.18,x+r*.22,y-r*.7),**o)]+[d.ellipse((x+a*r-r*.26,y+b*r-r*.16,x+a*r+r*.26,y+b*r+r*.16),**o) for a,b in((-.66,-.42),(.66,-.42),(-.5,.6),(.5,.6))]
    if fill and not p.low:p.draw(lambda d:sh(d,dict(fill=255)),col,1.)
    w=max(3,int(r*.09));p.draw(lambda d:sh(d,dict(outline=255,width=w)),p.on((40,70,30),TONER))
    p.draw(lambda d:[d.line((x-r*.5,y,x+r*.5,y),fill=255,width=w),d.line((x,y-r*.7,x,y+r*.7),fill=255,width=w)],p.on((40,70,30),TONER))
def fish(d,x,y,s,fill=255):
    d.ellipse((x-s,y-s*.55,x+s*.6,y+s*.55),fill=fill);d.polygon([(x+s*.4,y),(x+s,y-s*.5),(x+s,y+s*.5)],fill=fill)
def door(low):
    p=Page(2480,3508,SAND if not low else (250,250,250),811,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(0,0,2480,1180,SEA,0)
    if not p.low:waves(p,0,2480,1180,26,320,SEA,60)
    p.text(1240,420,'WELCOME TO THE REEF','LilitaOne',190,p.on(CREAM,TONER),'ms',2200,sp=4)
    p.text(1240,640,'MIND THE DROP-OFF','LilitaOne',230,p.on(YEL,TONER),'ms',2200,sp=6)
    p.text(1240,830,'Dinner is this way. The open ocean is that way. Do not touch the butt.','Nunito',70,p.on(CREAM,TONER),'ms',2100,wt=800)
    p.draw(lambda d:[fish(d,x,1000+(i%2)*40,42) for i,x in enumerate(range(300,2300,240))],p.on(ORG,TONER))
    p.photo(S('reef'),(.0,.0,1,1),1800,1012,1240,1820,-1.5,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Swim in pairs. Hold a fin if you need to.','No sharks at the table. Unless they promise.','If you forget where you are, keep swimming.')):p.text(1240,2560+i*150,t,'Nunito',92,INK,'ms',2100,wt=700)
    p.text(1240,3300,'FINDING NEMO TONIGHT, WITH DINNER','LilitaOne',120,p.on(SEA,TONER),'ms',2200,sp=4)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(24,70,82) if not low else (250,250,250),813,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    C=p.on(CHALK,TONER);Y=p.on(YEL,TONER);O=p.on((250,150,90),TONER)
    ch=lambda x,y,t,s,col=None,rot=0,seed=0,w=None,a='l':p.hand(x,y,t,'PatrickHand',s,col or C,rot,seed,w,a,.9)
    ch(140,300,'THE PLAN.',230,Y,-1.5,1,1400)
    ch(150,440,'tank gang only. darla gets here friday.',96,C,-1,2,1700)
    p.photo(S('gill'),(.0,.0,1,1),760,428,1920,330,4,1.0,border=14,tapes=((0,-1,88),))
    L=lambda P,col=C,w=9:p.draw(lambda d:d.line(P,fill=255,width=w,joint='curve'),col)
    ch(150,660,'the tank goes green, so the dentist has to clean it.',76,C,-.6,13,2180)
    ch(150,770,'he puts each of us in a baggie. that is the trick.',76,C,-.6,14,2180)
    tx0,ty0,tx1,ty1=150,960,980,1600
    ch(tx0+40,ty0+210,'2. jam the gears',66,Y,0,15)
    L([(tx0,ty0),(tx0,ty1),(tx1,ty1),(tx1,ty0)]);L([(tx0,ty0+90),(tx1,ty0+90)],C,4)
    L([(tx0+30,ty1-10),(tx0+180,ty1-230),(tx0+330,ty1-10)],C,7);ch(tx0+350,ty1-30,'volcano',58,C,0,3)
    L([(tx1-220,ty0+140),(tx1-50,ty0+140),(tx1-50,ty0+440),(tx1-220,ty0+440),(tx1-220,ty0+140)])
    p.draw(lambda d:d.ellipse((tx1-170,ty0+230,tx1-100,ty0+300),outline=255,width=6),C)
    ch(tx1-240,ty0+430,'filter',64,Y,0,4,None,'r')
    p.draw(lambda d:d.ellipse((tx1-330,ty0+260,tx1-284,ty0+306),fill=255),O);ch(tx1-500,ty0+300,'pebble',62,O,0,5)
    ch(tx0,ty0-40,'1. the tank',80,Y,0,6)
    wx0,wx1,wy0=1420,1720,ty0+40
    L([(tx1,ty1),(wx0,ty1)],C,9)
    for x in range(1030,wx0-40,100):p.draw(lambda d,x=x:d.ellipse((x,ty1-70,x+64,ty1-2),outline=255,width=5),C)
    ch(1010,ty1+90,'3. down the counter',66,C,-1,7,420)
    L([(wx0,wy0),(wx0,ty1+40),(wx1,ty1+40),(wx1,wy0),(wx0,wy0)]);L([(wx0+150,wy0),(wx0+150,ty1+40)],C,5);L([(wx0,wy0+290),(wx1,wy0+290)],C,5)
    ch(wx0,wy0-40,'4. out the window',70,Y,0,8)
    L([(wx1,ty1+40),(2060,ty1+190)],O,14);ch(1800,ty1+40,'5. off the awning',62,O,10,9)
    for x in(1900,2040,2180):p.draw(lambda d,x=x:d.arc((x-90,ty1+300,x+90,ty1+480),180,360,fill=255,width=8),C)
    ch(1830,ty1+530,'6. into the bushes',62,C,0,10)
    y=2330;L([(150,y),(2330,y)],C,7);L([(150,y+260),(2330,y+260)],C,7)
    p.lines([(x,y+130,x+110,y+130) for x in range(200,2330,220)],C,8);ch(150,y-40,'7. across the street. look both ways.',76,Y,-1,11,1300)
    yh=y+430;waves(p,150,2330,yh,24,190,C,8,3,64);ch(150,yh+270,'8. into the harbour. home.',100,Y,-1,12,1500)
    R=[(tx1-307,ty0+283),(tx1-135,ty0+265),(tx1-120,ty0+560),(1150,ty1-110),(1570,ty0+200),(1690,ty1+20),(1960,ty1+150),(2040,ty1+380),(1500,y+130),(1250,yh+30)]
    q=np.array(R,np.float32);T=np.linspace(0,len(q)-1,500);Q=np.stack([np.interp(T,range(len(q)),q[:,a]) for a in(0,1)],1);Q=np.stack([cv2.GaussianBlur(Q[:,a:a+1].copy(),(0,0),7)[:,0] for a in(0,1)],1)
    G=[[tuple(v) for v in Q[i:i+7]] for i in range(0,len(Q)-7,12)]
    p.draw(lambda d:[d.line(g,fill=255,width=9) for g in G],O)
    yl=yh+430
    for i,t in enumerate(('One small fish. One pebble. Gears jammed.','Tank goes green. Nobody panics.','Bags on the counter. Then we roll.')):ch(170,yl+i*112,'*  '+t,78,C,-.5,20+i,2100)
    ch(2300,3420,'Gill',110,Y,-3,30,None,'r')
    return p.out('show-black' if low else 'show')
def scallop(d,cx,cy,r,fill=255,w=0):
    """a scallop shell: a fan with a wavy top, the hinge at the bottom"""
    n=9;P=[];hy=cy+r*.78
    for i in range(n*12+1):
        a=np.pi*(-.6+1.2*i/(n*12));k=1-.07*(1-np.cos(2*np.pi*i/12));P.append((cx+r*k*np.sin(a),cy+r*.1-r*k*np.cos(a)))
    P+=[(cx+r*.12,hy),(cx+r*.3,hy),(cx+r*.3,hy+r*.16),(cx-r*.3,hy+r*.16),(cx-r*.3,hy),(cx-r*.12,hy)]
    if w:d.line(P+P[:1],fill=fill,width=w,joint='curve')
    else:d.polygon(P,fill=fill)
def front(p,k,c):
    p.box(36,36,CW-36,F-36,TEAL,5,12)
    if not p.low:p.block(40,F-120,CW-40,F-40,SAND,0,.9,0);waves(p,40,CW-40,F-120,8,140,SAND,24)
    cx,cy,R=245,262,200
    if not p.low:p.draw(lambda d:scallop(d,cx,cy,R),SHELL,1.)
    p.draw(lambda d:[d.line((cx,cy+R*.78,cx+R*.92*np.sin(a),cy+R*.1-R*.92*np.cos(a)),fill=255,width=4) for a in np.linspace(-.6*np.pi,.6*np.pi,11)],p.on((206,130,100),TONER))
    p.draw(lambda d:scallop(d,cx,cy,R,255,7),p.on((170,90,70),TONER))
    p.cut(S(c['st']),c['crop'],210,210,cx,cy-10,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((cx-107,cy-10-107,cx+107,cy-10+107),outline=255,width=7),p.on(CREAM,TONER))
    p.text(500,170,'FOUND ON THE REEF','LilitaOne',38,TEAL,'ls',600,sp=2)
    p.lines([(500,330,CW-80,330)],INK,3)
    p.text(500,395,c['n'].upper()+'. SHELL No. '+str(k+1),'LilitaOne',40,ORG,'ls',600,sp=1)
def back(p,k,c):
    p.text(60,125,'Your secret mission','LilitaOne',62,SEA,'ls',660,sp=1);p.text(CW-60,120,c['n'],'Nunito',40,ORG,'rs',400,wt=800)
    p.lines([(60,152,CW-60,152)],INK,4)
    job(p,c,60,225,1060,46,'Nunito');p.text(60,505,'Keep it quiet. Seagulls are listening.','Nunito',32,TEAL,'ls',1060,wt=800)
WORDS=[['Sydney','dentist','anemone','jellyfish','submarine','pelican','harbour','toothbrush','sea turtle','goggles','seagull','school'],
 ['wallaby','aquarium','pebble','filter','starfish','octopus','current','volcano','bubbles','fishing net','shark','birthday']]
def card(p,n):
    c1=(SEA,ORG)[n];W=WORDS[n]
    if not p.low:p.block(0,0,GW,520,(214,236,240) if n==0 else (252,226,200),0,.95,0);waves(p,0,GW,520,14,220,(214,236,240) if n==0 else (252,226,200),40)
    p.text(90,230,'S P E E E A K','LilitaOne',150,c1,'ls',1480,sp=6)
    p.text(90,400,'W H A A A L E','LilitaOne',150,INK,'ls',1480,sp=6)
    p.text(90,470,'A LISTENING GAME FOR TWO','Nunito',44,c1,'ls',1000,wt=900)
    p.para(90,620,'Take turns. The speaker picks a word from their list and says it in whale: low, slow, stretching every sound for as long as one breath lasts. No other clues, no fins. Guessed on the first go is two points, on the second go is one. Then swap. Most points after all twelve picks the film.','Nunito',46,1480,INK,1.3)
    y0=1010;p.text(90,y0,'YOUR WORDS','LilitaOne',48,c1,'ls',600,sp=2);p.text(980,y0,'1st','LilitaOne',44,INK,'ms');p.text(1130,y0,'2nd','LilitaOne',44,INK,'ms');p.text(1400,y0,'TEAM','LilitaOne',44,INK,'ms')
    for i,t in enumerate(W):
        y=y0+90+i*72;p.lines([(90,y+18,1570,y+18)],(190,200,204),2)
        p.text(90,y,str(i+1)+'.','LilitaOne',40,c1,'ls');p.text(170,y,t,'Nunito',44,INK,'ls',650,wt=700)
        p.box(950,y-40,1010,y+8,INK,3,6);p.box(1100,y-40,1160,y+8,INK,3,6);p.lines([(1300,y+6,1500,y+6)],INK,2)
    p.text(1250,y0+90+12*72+20,'TOTAL','LilitaOne',48,c1,'rs',300);p.box(1300,y0+90+12*72-48,1500,y0+90+12*72+28,INK,5,8)
    ys=2020
    if not p.low:p.block(0,ys,GW,GH,SAND,0,.95,0)
    else:p.lines([(60,ys,GW-60,ys)],TONER,5)
    waves(p,0,GW,ys,10,160,p.on((214,196,150),TONER),5)
    p.text(90,ys+80,'SEA TURTLES FOR THE FOOD, OUT OF FIVE','LilitaOne',40,c1,'ls',900,sp=2)
    for i in(0,1):
        for q in range(5):turtle(p,1060+q*110,DISH['y'][i]-14,34)
    p.hand(1570,ys+80,'just keep swimming','PatrickHand',52,PENCIL,-2,n,None,'r')
IST=['coral','dory','gill','nemo','ocean','crush'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['please bring your son','try to remember','tank gang welcome','first day of school','bring a friend you just met','dude, be there']
def invite(k):
    p=Page(IW,IH,MINT,840+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(80,120,1000,1800,(252,252,248),26);p.block(80,120,1000,330,TEAL,26,.95,0);p.block(80,250,1000,330,TEAL,0,.95,0)
    p.draw(lambda d:[d.rounded_rectangle((170,170,250,250),20,fill=255),d.polygon([(178,232),(196,300),(210,300),(210,270),(230,270),(230,300),(244,300),(242,232)],fill=255)],CREAM)
    p.text(290,230,'APPOINTMENT REMINDER','LilitaOne',56,CREAM,'ls',680,sp=2)
    p.text(290,295,'P. Sherman. 42 Wallaby Way, Sydney','Nunito',32,CREAM,'ls',680,wt=800)
    p.photo(S(IST[k]),ICR[k],660,371,540,600,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.hand(540,900,INT[k],'PatrickHand',64,ORG,.5,k,760,'m')
    p.text(540,1080,'Dinner and a film. Your next visit is for','Nunito',38,INK,'ms',780,wt=600)
    p.lines([(220,1225,860,1225)],INK,3)
    p.text(540,1300,'BOOKED AS '+CAST[k]['n'].upper(),'LilitaOne',40,SEA,'ms',760,sp=2)
    for y,s in((1420,'HOST'),(1530,'WHEN')):p.text(190,y,s,'LilitaOne',32,INK,'ls',140,sp=1);p.lines([(330,y+16,880,y+16)],INK,3)
    p.text(540,1660,'Please do not tap on the glass.','Nunito',36,INK,'ms',780,wt=700)
    p.text(540,1720,'Cancellations by pelican only.','Nunito',30,TEAL,'ms',780,wt=700)
    return p
TABLE=(18,92,120);ORDER='schnitzel|shark bite|sea breeze|fairy bread|yoghurt|sausage|taco'
META={'host':'the clownfish who crossed the ocean','door':('Door sign: welcome to the reef','A reef sign: welcome to the reef, mind the drop-off, swim in pairs, no sharks at the table unless they promise. Finding Nemo tonight.'),'show':('The Tank Gang\'s escape plan','Gill\'s escape plan in chalk: jam the filter with a pebble, the dentist cleans the tank, bags down the counter, out the window, off the awning, across the street and into the harbour'),'place':('Seashell place cards with a secret job','Six scallop shells with a round photo inside and a secret mission on the back'),'game':('Speak whale','A listening game for two: say a word in whale, low and slow, your partner guesses it, then sea turtles for the food'),'whole':'The Finding Nemo kit laid out flat: the reef sign for the door, the Tank Gang\'s escape plan, seashell place cards, a speak whale card and a dentist\'s appointment reminder invite','inside':['A reef sign for the door','The Tank Gang\'s escape plan','A seashell and a secret mission for each guest','A speak whale card for every two guests','A dentist\'s appointment reminder invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
