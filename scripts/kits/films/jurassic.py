"""Jurassic Park (1993). The park is not open. Dinner is.
Showpiece: today's visitor map, which something has been at. Door: a status board. Place: paddock signs. Game: who makes the helicopter. Invite: a preview tour ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Jurassic Park (1993)';KEY='jurassic-park-1993';PRE='jurassic'
STILLS={
 'gate':(36,),
 'gate2':(25,),
 'rex':(118,),
 'rex2':(91,),
 'raptor':(94,),
 'kitchen':(119,),
 'dilo':(116,),
 'brachio':(139,),
 'lunch':(88,),
 'cars':(76,),
 'screens':(103,),
 'dock':(157,),
 'jeep':(92,),
 'valley':(140,)
}
CREDIT='Jurassic Park (1993), Universal Pictures. Still via TMDB.';SHORT='Jurassic Park (1993). Still via TMDB.'
JG=(28,62,44);SAND=(238,226,196);RD=(190,38,28);YE=(244,190,52);INK=(26,30,26);MOSS=(120,146,84);SEA=(176,208,212)
S=lambda i:f'jurassic-{i}'
CAST=[dict(n='T. rex',st='rex',crop=(.05,.05,1,.95),g=1.05,job='You only see things that move. Ignore anyone sitting still. The moment they reach for a plate, stare.'),
 dict(n='Velociraptor',st='raptor',crop=(.0,.0,1,.8),g=1.1,job='You work out doors. Open every lid, box and cupboard you can get to. Say clever girl about yourself.'),
 dict(n='Dilophosaurus',st='dilo',crop=(.0,.0,1,1),g=1.1,job='You look sweet until dessert. Be lovely to one person all night, then take something off their plate.'),
 dict(n='Brachiosaurus',st='brachio',crop=(.0,.0,1,.85),g=1.,job='You only eat plants and you do it slowly. Finish last. Hum at one person until they notice.'),
 dict(n='Dennis Nedry',st='screens',crop=(.0,.3,1,1),g=1.1,job='You are back in fifteen minutes. Leave the table twice without saying why. Wag a finger at anyone who asks.'),
 dict(n='John Hammond',st='lunch',crop=(.0,.05,1,.95),g=1.05,job='No expense was spared. Say so about three cheap things on the table. The ice cream especially.')]
stock=lambda k:SAND
NAME=dict(x=56,y=502,w=560,s=108)
GSTOCK=[(240,232,206),(222,232,206)]
DISH=dict(x=360,y=(1960,2070),w=560,s=44)
FIELDS=dict(guest=dict(x=230,y=1072,w=740,s=140,f='felt',rot=.8,col=[26,25,30]),day=dict(x=230,y=1222,w=400,s=96),time=dict(x=790,y=1222,w=190,s=96),host=dict(x=230,y=1350,w=740,s=96))
def door(low):
    p=Page(2480,3508,JG,41,low);p.CREDIT=CREDIT;W_=p.on(SAND)
    p.text(1240,330,'PLEASE DO NOT','SairaStencilOne',250,W_,'ms',2200,sp=4);p.text(1240,640,'FEED THE HOST','SairaStencilOne',300,p.on(YE),'ms',2240,sp=4)
    p.bleed(S('gate'),(.0,.0,1,1),0,740,2480,1395,1.15)
    if low:p.lines([(0,740,2480,740),(0,2135,2480,2135)],TONER,6)
    for i,(a,b,c) in enumerate((('FENCES','OFF',RD),('PHONES','OFF',RD),('OVEN','ON',MOSS),('DINNER','LOOSE',YE))):
        x=140+i*560;p.block(x,2240,x+520,2660,SAND,24,low=6);p.text(x+260,2350,a,'BarlowCondensed-Bold',96,INK,'ms',460,sp=4);p.block(x+30,2400,x+490,2620,c,14,low=0);p.text(x+260,2566,b,'SairaStencilOne',160,p.on(WHITE if c!=YE else INK),'ms',420)
    p.text(1240,2880,'JURASSIC PARK TONIGHT, WITH DINNER','BarlowCondensed-Bold',170,W_,'ms',2200,sp=3)
    for i,t in enumerate(('Stay in your vehicle until somebody lets you in.','If the water in your glass moves, so should you.')):p.text(1240,3040+i*110,t,'BarlowCondensed-Medium',96,W_,'ms',2200)
    p.hand(1240,3380,'back in 15 minutes. there is a goat in the oven',size=128,col=p.on((250,236,190)),rot=-1,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def isle(cx,cy,rx,ry,seed=4,n=260):
    a=np.linspace(0,2*np.pi,n,endpoint=False);r=np.random.default_rng(seed);k=1+sum(r.normal(0,.10/f**.7)*np.cos(f*a+r.uniform(0,6)) for f in range(2,16));return [(cx+rx*q*np.cos(t),cy+ry*q*np.sin(t)) for t,q in zip(a,k)]
def show(low):
    p=Page(2480,3508,SAND,43,low,folds=(1754,),amt=.7);p.CREDIT=CREDIT
    p.text(150,330,'VISITOR MAP','SairaStencilOne',260,JG,'ls',1500);p.text(154,440,'ISLA NUBLAR. PREVIEW WEEKEND. PLEASE HAND BACK AT THE GATE','BarlowCondensed-Bold',66,RD,'ls',1500,sp=2)
    p.block(1760,120,2330,460,YE,20,low=6);p.text(2045,240,'YOU ARE HERE','BarlowCondensed-Bold',90,INK,'ms',500);p.text(2045,340,'(for now)','BarlowCondensed-Medium',80,INK,'ms');p.text(2045,430,'KEEP HANDS INSIDE THE CAR','BarlowCondensed-Bold',44,INK,'ms',500)
    p.block(110,520,2370,2560,SEA,30,low=5);I=isle(1240,1540,850,770)
    for g in range(1,4):J=isle(1240,1540,850+g*36,770+g*36);p.draw(lambda d:d.line(J+J[:1],fill=255,width=4),(120,168,178) if not low else (150,150,150),.7)
    if not low:p.draw(lambda d:d.polygon(I,fill=255),MOSS)
    p.draw(lambda d:d.line(I+I[:1],fill=255,width=12,joint='curve'),JG)
    r=np.random.default_rng(3)
    def tree(d):
        for _ in range(150):
            t,q=r.uniform(0,6.28),r.uniform(0,.9)**.5;x,y=1240+720*q*np.cos(t),1540+640*q*np.sin(t);d.polygon([(x,y-34),(x-18,y+10),(x+18,y+10)],fill=255)
    p.draw(tree,(84,112,60),.75)
    R=[(1180,2310),(1160,2130),(880,1990),(640,1790),(600,1510),(760,1290),(1050,1160),(1420,1150),(1700,1330),(1760,1620),(1620,1860),(1420,1970),(1190,1960)];z=[(np.interp(np.linspace(0,12,300),range(13),[q[i] for q in R])) for i in(0,1)];z=[blur(q[:,None].copy(),9)[:,0] for q in z];pts=list(zip(*z))
    p.draw(lambda d:d.line(pts,fill=255,width=30,joint='curve'),WHITE if not low else (200,200,200));p.draw(lambda d:[d.line(pts[i:i+4],fill=255,width=8) for i in range(0,297,8)],RD)
    for x,y,a,b,c in((1180,2330,'MAIN GATE','open. very open',YE),(1160,1960,'VISITOR CENTRE','lunch 12 to 2',WHITE),(560,1880,'DILOPHOSAURUS','not in',WHITE),(560,1400,'T. REX','gone for a walk',YE),(980,1010,'BRACHIOSAURUS','please look up',WHITE),(1660,1160,'TRICERATOPS','feeling poorly',WHITE),(1800,1650,'RAPTORS','can open doors',YE),(1220,1520,'HATCHERY','one more than yesterday',WHITE)):
        w=max(width(a,'BarlowCondensed-Bold',64),width(b,'ReenieBeanie',74)*1.02)+56;p.block(x-w/2,y-62,x+w/2,y+86,c,14,low=0)
        if low:
            q=np.s_[int(y-62):int(y+86),int(x-w/2):int(x+w/2)];p.C[q]=250
        p.box(x-w/2,y-62,x+w/2,y+86,INK,5,14);p.text(x,y+2,a,'BarlowCondensed-Bold',64,INK,'ms');p.hand(x,y+66,b,size=74,rot=.5,seed=int(x),a='m',col=RD)
    p.text(2200,2440,'EAST DOCK','BarlowCondensed-Bold',56,INK,'ms');p.text(2200,2500,'this way, or that way','BarlowCondensed-Medium',46,INK,'ms',260)
    p.photo(S('cars'),(.0,.05,.95,1),880,500,610,2920,-2,1.05,tapes=((-.95,-.95,42),(.95,-.95,-42)));p.photo(S('rex2'),(.0,.0,.95,1),880,500,1830,2940,2.2,1.1,tapes=((0,-1,88),))
    p.hand(1240,3330,'the car park is lovely. do not stop the car',size=140,rot=1,seed=9,a='m',w=2000);p.hand(1240,3450,'dinner at the visitor centre if anyone gets there',size=110,rot=1,seed=8,a='m',w=2000)
    # three long tears, right through the sheet
    for k in range(3):
        x0=1420+k*170;yy=np.arange(560,1180+k*90);t=(yy-yy[0])/len(yy);mid=x0+260*t**1.3+8*noise(1,len(yy),50,k)[0];wd=30*np.sin(np.pi*np.clip(t,0,1))**.7+3*noise(1,len(yy),7,k+5)[0];xx=np.arange(2480)[None];m=(np.abs(xx-mid[:,None])<wd[:,None]).astype(np.float32);m=blur(m,.8)[...,None];e=blur((np.abs(xx-mid[:,None])<wd[:,None]+9).astype(np.float32),1.2)[...,None]
        q=p.C[yy[0]:yy[-1]+1];q[:]=q*(1-e)+np.array((232,240,244),np.float32)*e;q[:]=q*(1-m)+np.array(((250,)*3 if low else (30,34,38)),np.float32)*m
        if low:p.lines([(int(mid[i]+s*wd[i]),int(yy[i]),int(mid[min(i+12,len(yy)-1)]+s*wd[min(i+12,len(yy)-1)]),int(yy[min(i+12,len(yy)-1)])) for i in range(0,len(yy),12) for s in(-1,1)],TONER,4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.bleed(S(c['st']),c['crop'],0,0,CW,330,c['g']);p.block(0,330,CW,352,(YE,RD,YE,MOSS,RD,YE)[k],low=5)
    p.text(CW-50,414,'PADDOCK '+str((9,3,2,1,5,0)[k]) if k<4 else ('CONTROL ROOM','RESTAURANT')[k-4],'BarlowCondensed-Bold',46,RD,'rm',sp=3);p.text(CW-50,506,c['n'].upper(),'SairaStencilOne',84,JG,'rs',480)
    p.text(56,376,'NOW FEEDING','BarlowCondensed-Bold',28,INK,'lm',sp=3)
def back(p,k,c):
    p.box(24,24,CW-24,F-24,JG,8,24);p.text(64,110,"TONIGHT YOU'RE",'BarlowCondensed-Bold',50,RD,'ls',sp=2);p.text(CW-64,116,c['n'].upper(),'SairaStencilOne',88,JG,'rs',660);p.lines([(64,144,CW-64,144)],JG,6)
    job(p,c,64,176,1052,52);p.text(64,494,'Please do not tap on the glass.','BarlowCondensed-Medium',38,RD,'ls')
WHO=['Alan Grant, digs','Ellie Sattler, plants','Ian Malcolm, chaos','Donald Gennaro, the lawyer','Lex, computers','Tim, has read the book','Robert Muldoon, gamekeeper','Ray Arnold, hold on to your seats','Dennis Nedry, in a hurry','John Hammond, paid for it all']
def egg(d,x,y,r,o=6,f=None):d.ellipse((x-r*.8,y-r,x+r*.8,y+r*.9),outline=255,width=o,fill=f)
def card(p,n):
    p.block(0,0,270,GH,(JG,RD)[n],low=0);W_=p.on(SAND)
    if low_(p):p.lines([(270,0,270,GH)],TONER,6)
    p.text(196,GH-90,'WHO GETS OUT?','SairaStencilOne',240,W_,'ls',1700,rot=90,sp=4);p.text(150,140,'10','SairaStencilOne',150,p.on(YE),'mm');p.text(135,240,'GUESTS','BarlowCondensed-Bold',48,W_,'mm',sp=2)
    p.text(340,190,'The helicopter list','BarlowCondensed-Bold',150,JG,'ls',1220);p.text(340,280,'RANGER','BarlowCondensed-Bold',46,INK,'ls',sp=2);p.lines([(500,284,1564,284)],INK,4)
    p.para(340,316,'Before the film, decide. Tick who makes the helicopter and who ends up as somebody else\'s lunch. A point for each one you get right.','CourierPrime-Regular',42,1224)
    p.text(1300,540,'HOME','BarlowCondensed-Bold',46,JG,'mm');p.text(1480,540,'LUNCH','BarlowCondensed-Bold',46,RD,'mm');y=574;h=112
    for i,t in enumerate(WHO):
        yy=y+i*h
        if i%2==0:p.block(320,yy,1580,yy+h,WHITE,low=0,op=.7)
        a,b=t.split(', ');p.text(340,yy+52,a,'BarlowCondensed-Bold',66,INK,'ls',800);p.text(340,yy+96,b,'CourierPrime-Regular',36,INK,'ls',800);[p.box(x-34,yy+22,x+34,yy+90,INK,5,8) for x in(1300,1480)]
    p.text(340,1764,'Best ranger picks the next film. Worst one carries the plates past the raptors.','BarlowCondensed-Bold',50,RD,'ls',1224)
    p.lines([(340,1800,1564,1800)],INK,6);p.text(340,1862,'WAS ANY EXPENSE SPARED?','BarlowCondensed-Bold',52,INK,'ls',sp=2)
    for i in(0,1):
        for q in range(5):x=1010+q*132;p.draw(lambda d:egg(d,x,DISH['y'][i]-14,50),INK);p.text(x,DISH['y'][i]-12,str(q+1),'BarlowCondensed-Bold',50,INK,'mm')
    p.text(340,2196,'DO NOT READ THIS UNTIL THE HELICOPTER','BarlowCondensed-Bold',40,INK,'ls',sp=1);p.text(1564,2232,'Lunch: Gennaro, Nedry, Arnold and Muldoon. Everyone else gets a lift home.','CourierPrime-Bold',40,INK,'ls',1224,rot=180)
    p.text(340,2320,'Life finds a way. So will the leftovers.','CourierPrime-Regular',38,INK,'ls')
low_=lambda p:p.low
IST=['jeep','kitchen','dilo','valley','dock','gate2'];IG=[1.05,1.05,1.1,1.05,1.3,1.1]
INT=['please sit still','please use the front door','no spitting','veggies are on','do not take a short cut','spare no expense. bring dessert']
def invite(k):
    p=Page(IW,IH,JG,90+k);p.CREDIT=SHORT;q=Page(960,1800,SAND,60+k);q.CREDIT=SHORT
    q.bleed(S(IST[k]),(.08,.0,.92,1),0,0,960,620,IG[k]);q.block(0,620,960,790,(YE,YE,RD,MOSS,RD,YE)[k]);q.text(480,752,'PREVIEW TOUR','SairaStencilOne',130,INK if k in(0,1,5) else WHITE,'ms',880,sp=3)
    for y,t in((1016,'ADMIT'),(1166,'WHEN'),(1294,'GUIDE')):q.text(40,y,t,'BarlowCondensed-Bold',40,JG,'ls');q.lines([(160,y+10,920,y+10)],JG,3)
    q.text(480,880,'ONE SEAT, ONE DINNER, ONE FILM','BarlowCondensed-Bold',50,RD,'mm',880,sp=2)
    q.lines([(x,1390,x+22,1390) for x in range(20,960,44)],INK,4);q.text(480,1470,'YOUR PADDOCK','BarlowCondensed-Bold',42,INK,'ms',sp=3);q.text(480,1586,CAST[k]['n'].upper(),'SairaStencilOne',110,JG,'ms',860);q.text(480,1660,'NO REFUNDS IN THE EVENT OF WEATHER','BarlowCondensed-Medium',38,INK,'ms',860);q.hand(480,1752,INT[k],size=84,rot=.6,seed=k,w=820,a='m')
    A=np.ones((1800,960),np.float32);yy,xx=np.mgrid[0:1800,0:960]
    for x in(0,960):A*=np.clip(np.hypot(xx-x,yy-1390)-34,0,1)
    p.place(np.clip(q.C,0,255),A,540,960,0,.5,10);return p
TABLE=(64,84,58);ORDER='ribs|lunch upstairs|raptor|sandwich'
META={'host':'the front gate','door':('Door sign: tonight\'s park status','Please do not feed the host. Fences off, phones off, oven on. Jurassic Park tonight.'),'show':('The visitor map, slightly clawed','A map of the island with notes on where every animal is meant to be, and three long tears through it'),'place':('Paddock sign place cards with a secret job','Six paddock signs to cut and fold, a photo on the front and a secret job on the back'),'game':('The helicopter list','Ten people. Tick who gets home and who is lunch, then score the food'),'whole':'The Jurassic Park kit laid out flat: the status door sign, the clawed visitor map, paddock signs, the helicopter list and a phone invite','inside':['A park status sign for the door','The visitor map, after something got hold of it','A paddock sign and a secret job for each guest','The helicopter list each: home or lunch','A preview tour ticket for each guest']}
if __name__=='__main__':run(sys.modules[__name__])
