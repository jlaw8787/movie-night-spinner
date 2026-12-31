"""Return of the Jedi (1983). Luke faces his father and the Emperor while the rebels and the forest Ewoks fight to bring down a new battle station.
Showpiece: the rebel briefing plan of the half built Death Star. Door: the big door at Jabba's palace, eye and all. Place: a slice of an Ewok tree. Game: forest talk. Invite: a shuttle asking for clearance."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Return of the Jedi (1983)";KEY='return-of-the-jedi-1983';PRE='rj'
STILLS={'luke':(25,),'leia':(83,),'han':(31,),'chewie':(71,),'emperor':(54,),'party':(37,),'ackbar':(105,),'hide':(20,),'eye':(117,),'palace':(114,),'shuttle':(108,),'door':(118,)
}
CREDIT="Return of the Jedi (1983), Lucasfilm. Still via TMDB.";SHORT='Return of the Jedi (1983). Still via TMDB.'
INK=(20,26,18);PINE=(46,92,52);BARK=(132,84,46);FIRE=(232,140,40);CREAM=(242,238,224);DARK=(18,30,22)
S=lambda i:f'rj-{i}'
PINE=(46,92,52);BARK=(92,58,34);FIRE=(232,140,40);CREAM=(242,232,206);DARK=(18,30,22);WIRE=(236,58,50);AMBER=(255,214,70);RUST=(92,58,40);SCREEN=(150,214,255)
CAST=[dict(n='Luke',st='luke',f=(.61,.47,.9),job='You stay calm under pressure. Keep smiling, even if someone tries to wind you up tonight.'),
 dict(n='Leia',st='leia',f=(.52,.37,.7),job='You make friends fast. Learn one new thing about the person next to you.'),
 dict(n='Han',st='han',f=(.83,.42,.72),job='You always say you have a plan. Make up a plan for who does the washing up.'),
 dict(n='Chewbacca',st='chewie',f=(.26,.5,.66),job='You are big and loyal. Give a loud happy roar when the main course arrives.'),
 dict(n='The Emperor',st='emperor',f=(.5,.45,.9),job='You love a scheme. Quietly try to get the last piece of dessert without anyone noticing.'),
 dict(n='The Party',st='party',f=(.52,.5,.98),job='You love a celebration. Start a round of applause for the cook.')]
stock=lambda k:(58,96,62)
NAME=dict(x=660,y=306,w=410,s=112)
FIELDS=dict(guest=dict(x=540,y=900,w=800,s=116,f='felt',rot=-1,col=[255,236,170],a='m'),host=dict(x=330,y=1080,w=600,s=78,col=[214,238,255]),day=dict(x=330,y=1200,w=340,s=78,col=[214,238,255]),time=dict(x=800,y=1200,w=200,s=78,col=[214,238,255]))
GSTOCK=[CREAM,(230,234,216)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def pine(p,x,y,s=1.):
    """a little pine tree, for scores"""
    p.lines([(x,y-26*s,x-14*s,y-6*s),(x,y-26*s,x+14*s,y-6*s),(x-14*s,y-6*s,x-6*s,y-6*s),(x+14*s,y-6*s,x+6*s,y-6*s),(x-6*s,y-6*s,x-20*s,y+14*s),(x+6*s,y-6*s,x+20*s,y+14*s),(x-20*s,y+14*s,x+20*s,y+14*s),(x,y+14*s,x,y+26*s)],INK,3)
THINGS=['A toothbrush','An umbrella','A birthday cake','A bicycle','A pizza','A snowman','A haircut','A rubbish bin','A selfie','A swimming pool']
def card(p,n):
    c1=(PINE,FIRE)[n];c2=(FIRE,PINE)[n]
    p.text(90,240,'Forest talk','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'NO REAL WORDS ALLOWED','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a thing below in secret. Get the table to guess it using only made up words, sounds, pointing and acting. No real words at all, in any language. The first person to guess it scores a point, and so do you. Nobody gets it in a minute, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'THINGS TO EXPLAIN','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(THINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PINE TREES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,156,140),2)
        for q in range(5):pine(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points cleans up the village: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,RUST,5601,low,tex='Paper006',amt=1.6);p.CREDIT=CREDIT;L=p.on((58,34,22));SAND=p.on((240,206,150))
    if not p.low:
        for x in range(0,2480,310):p.lines([(x,0,x,2060)],(66,40,28),14);p.lines([(x+12,0,x+12,2060)],(122,80,56),5)
    p.lines([(0,y,2480,y) for y in(520,1560)],L,14)
    for y in(90,440,600,1480,1640,1980):
        for x in range(155,2480,310):p.draw(lambda d:d.ellipse((x-30,y-30,x+30,y+30),outline=255,width=9),L)
    p.block(330,150,2150,430,(60,36,24),24,.92);p.text(1240,370,"JABBA'S PALACE",'SairaStencilOne',230,SAND,'ms',1700)
    p.cut(S('eye'),(.02,.03,.55,.98),900,900,1240,1030,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.25,credit=False);p.draw(lambda d:[d.ellipse((1240-r,1030-r,1240+r,1030+r),outline=255,width=w) for r,w in((470,34),(520,8))],p.on((40,26,20)))
    p.text(1240,1790,'KNOCK ONCE. WAIT FOR THE EYE','SairaStencilOne',130,SAND,'ms',2050)
    p.bleed(S('palace'),(0,.04,1,.9),0,2060,2480,1040,1.08)
    p.text(1240,3240,'No bargaining at the door. Leftovers go to the pit.','BarlowCondensed-Medium',110,SAND,'ms',2200);p.text(1240,3410,'RETURN OF THE JEDI TONIGHT, WITH DINNER','Oswald',104,p.on(FIRE),'ms',2200,wt=600)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(26,8,10),5603,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT;W=p.on(WIRE);A=p.on(AMBER)
    p.text(130,250,'THE PLAN','Righteous',230,A,'ls',1400);p.text(136,340,'BRIEFING FOR ALL PILOTS, AND ANYONE BRINGING A PLATE','ShareTechMono',58,W,'ls',2100)
    cx,cy,R=1000,1330,860;r=np.random.default_rng(6)
    edge=lambda a:.60+.10*np.sin(a*9)+.06*np.sin(a*23+1)      # how far out the skin is still missing
    def ok(x,y):
        a=np.arctan2(y,x);d=np.hypot(x,y);return not(-.95<a<1.25 and d>edge(a)+.22*abs(np.cos((a-.15)*1.4)-1))
    def run(P,w):
        seg=[]
        for x,y in P:
            if ok(x,y) and np.hypot(x,y)<=1.001:seg.append((cx+R*x,cy+R*y))
            else:
                if len(seg)>1:path(p,seg,W,w)
                seg=[]
        if len(seg)>1:path(p,seg,W,w)
    t=np.linspace(-np.pi/2,np.pi/2,160)
    for k in np.linspace(-1,1,15):run([(k*np.cos(u),np.sin(u)) for u in t],4)
    for v in np.linspace(-.92,.92,14):h=np.sqrt(1-v*v);run([(x,v+.05*np.sqrt(max(0,h*h-x*x))) for x in np.linspace(-h,h,160)],7 if abs(v)<.09 else 4)
    run([(np.cos(a),np.sin(a)) for a in np.linspace(0,2*np.pi,600)],11)
    for q in(.27,.18,.06):p.draw(lambda d:d.ellipse((cx-.42*R-q*R,cy-.45*R-q*R*1.06,cx-.42*R+q*R,cy-.45*R+q*R*1.06),outline=255,width=7),W)
    for _ in range(26):                                   # girders where the skin stops
        a=r.uniform(-.8,1.1);d0=edge(a)*.8;d1=d0+r.uniform(.12,.4);p.lines([(cx+R*d0*np.cos(a),cy+R*d0*np.sin(a),cx+R*d1*np.cos(a),cy+R*d1*np.sin(a))],W,5)
    path(p,[(2320,1560),(1980,1500),(1800,1540),(1560,1430),(1400,1450),(1180,1350),(cx+60,cy+10)],A,16);p.draw(lambda d:[d.ellipse((cx-q,cy-q,cx+q,cy+q),outline=255,width=12) for q in(34,78)],A);p.lines([(cx,cy-190,cx,cy+190)],A,8)
    p.text(2350,1680,'IN HERE','Righteous',84,A,'rs');p.text(2350,1740,'and quickly back out','ShareTechMono',48,A,'rs');p.text(cx,cy+270,'THE BIG REACTOR','ShareTechMono',56,A,'ms')
    p.text(2350,560,'STILL BEING BUILT','ShareTechMono',56,W,'rs');p.text(2350,630,'(or so they say)','ShareTechMono',48,W,'rs')
    p.lines([(130,2300,2350,2300)],W,6)
    for i,(a,b) in enumerate((('Borrow a shuttle','the code is old. smile and wave'),('Land on the forest moon','make friends. they are small and they bite'),('Turn off the shield','Han has a plan. Han has half a plan'),('Fly inside','see yellow line'),('Party in the trees','this is the bit we are here for'))):
        y=2440+i*158;p.text(130,y,str(i+1),'Righteous',110,A,'ls');p.text(240,y-34,a,'Oswald',74,p.on(WHITE),'ls',1000,wt=600);p.text(240,y+30,b,'ShareTechMono',46,p.on((240,150,130)),'ls',1080)
    p.photo(S('ackbar'),(.4,0,1,1),820,690,1860,2720,2.5,1.2,border=24,tapes=((-.72,-1,-14),))
    p.hand(1860,3250,'"It\'s a trap!"',font='PermanentMarker',size=170,col=p.on(AMBER) if not p.low else TONER,rot=3,seed=4,a='m',w=840);p.text(1860,3350,'noted, Admiral. dinner first','ShareTechMono',50,W,'ms',860)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    # a slice of tree, bark on the outside
    r=np.random.default_rng(k+4);cx,cy=300,272;ring=lambda R,w,s:[(cx+R*np.cos(a)*(1+w*np.sin(3*a+s)+w*.6*np.sin(7*a+s*2)),cy+R*np.sin(a)*(1+w*np.sin(3*a+s)+w*.6*np.sin(7*a+s*2))) for a in np.linspace(0,2*np.pi,90)]
    poly(p,ring(250,.018,k),BARK,1.,10);poly(p,ring(226,.018,k),(216,176,120),1.,5)
    for q in(214,202,190,178):path(p,ring(q,.016,k),(162,118,70),4)
    p.cut(S(c['st']),face(c['f']),330,330,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.12);p.draw(lambda d:d.ellipse((cx-166,cy-166,cx+166,cy+166),outline=255,width=8),p.on(BARK))
    p.block(610,170,1120,350,CREAM,18,1.);p.box(610,170,1120,350,p.on(BARK),7,18)
    p.text(614,126,'FRIEND OF THE TRIBE','UncialAntiqua',50,p.on(CREAM),'ls',510);p.text(614,432,c['n'],'UncialAntiqua',60,p.on(CREAM),'ls',510);p.text(614,492,'Up the ladder, second hut','BarlowCondensed-Medium',46,p.on((250,196,110)),'ls',510)
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.box(26,26,CW-26,F-26,p.on(BARK),8,30);p.text(CW/2,116,'A job for '+the(c['n']),'UncialAntiqua',68,p.on(PINE),'ms',1040);job(p,c,80,160,1020,60,'BarlowCondensed-Medium',lead=1.24);p.text(CW/2,484,'Say it in the old tongue, or just nod.','BarlowCondensed-Medium',46,p.on(BARK),'ms',980)
def invite(k):
    p=Page(IW,IH,(10,18,32),5640+k,tex='Paper001',amt=.2);p.CREDIT=SHORT;C=SCREEN
    p.bleed(S('shuttle'),(0,0,1,1),0,0,1080,608,1.15);p.block(0,608,IW,616,C,0,1.)
    p.text(540,700,'SHUTTLE REQUESTING CLEARANCE','Orbitron',44,C,'ms',980,wt=700);p.lines([(90,936,990,936)],C,3);p.text(90,770,'ON BOARD','ShareTechMono',40,C,'ls')
    for y,s in((1080,'HOST'),(1200,'WHEN')):p.text(90,y,s,'ShareTechMono',50,C,'ls');p.lines([(330,y+18,990,y+18)],C,3)
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f']),90,1290,360,360,1.15);p.box(90,1290,450,1650,C,6)
    p.text(490,1350,'CO-PILOT','ShareTechMono',42,C,'ls');p.text(490,1420,CAST[k]['n'].upper(),'Orbitron',56,(255,255,255),'ls',500,wt=700);p.text(490,1510,'CARGO','ShareTechMono',42,C,'ls');p.text(490,1570,'Parts, crew and dessert','BarlowCondensed-Medium',56,(255,255,255),'ls',500);p.text(490,1640,'CODE: 6 7 '+' '.join(str((k*3+j*5)%10) for j in range(5)),'ShareTechMono',42,C,'ls',500)
    p.text(540,1752,'"It\'s an older code, sir, but it checks out."','BarlowCondensed-Medium',58,(255,226,130),'ms',960);p.text(540,1850,'RETURN OF THE JEDI, AFTER DINNER','Orbitron',42,C,'ms',960,wt=700);return p
TABLE=(24,40,28);ORDER="chicken bites|prawn bites|forest berries|honey roast chicken|smoked brisket|berry crumble|blue milk"
META={'host':'the Ewok chief with the best hut in the village','door':("Door sign: Jabba's palace","The rusty door of Jabba's palace with the droid eye looking out, over a still of the road up to it. Knock once."),'show':('The battle plan','The rebel briefing plan of the half built Death Star in red wire lines, with the way in marked in yellow and five steps to the party'),'place':('Ewok tree slice place cards','Six slices of forest tree with the photo in the rings, and a job on the back'),'game':('Forest talk','Explain a thing using only made up words and acting while the table guesses, then pine trees for the food'),'whole':"The Return of the Jedi kit laid out flat: Jabba's palace door sign, the Death Star battle plan, tree slice place cards, a forest talk game card and a shuttle clearance request",'inside':["The door of Jabba's palace",'The battle plan','A slice of Ewok tree and a job for each guest','A forest talk card for the table',"A shuttle clearance request for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
