"""Chicken Run (2000). A coop of hens on a grim egg farm plan a great escape before the farmers turn them into pies, helped by a rooster who claims he can fly.
Showpiece: the flying rooster's circus poster, with the torn off half put back. Door: hut 17, eyes through the gap. Place: an egg in its carton. Game: escape plan, everyone adds one step to the escape using a random thing. Invite: a pie label."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Chicken Run (2000)";KEY='chicken-run-2000';PRE='ck'
STILLS={'ginger':(4,),'rocky':(17,),'babs':(18,),'fowler':(22,),'mac':(16,),'farmers':(2,),'flight':(28,),'eyes':(16,)
}
CREDIT="Chicken Run (2000), Aardman Animations. Still via TMDB.";SHORT='Chicken Run (2000). Still via TMDB.'
INK=(30,24,18);ORANGE=(226,110,40);GREEN=(60,110,60);BARN=(150,90,50);CREAM=(246,240,226);DARK=(34,28,22)
S=lambda i:f'ck-{i}'
WOOD=(104,86,66);DWOOD=(66,54,42);BOARD=(92,70,50);CIRC=(250,206,70);CRED=(200,40,34);CBLUE=(30,60,120);PULP=(176,172,160);SHELL=(238,206,170);PIEB=(150,28,34);CRUST=(222,164,84);GRAVY=(120,64,24)
stock=lambda k:PULP
NAME=dict(x=600,y=270,w=490,s=116)
FIELDS=dict(guest=dict(x=540,y=1330,w=720,s=136,f='felt',rot=-1,col=[60,30,14],a='m'),host=dict(x=400,y=1510,w=540,s=96,col=[60,30,14]),day=dict(x=400,y=1626,w=320,s=96,col=[60,30,14]),time=dict(x=750,y=1626,w=200,s=96,col=[60,30,14]))
CAST=[dict(n='Ginger',st='ginger',f=(.56,.38,.76),g=1.25,job='You always have a plan. Organise who sits where before anyone else can.'),
 dict(n='Rocky',st='rocky',f=(.83,.32,.64),job='You told everyone you can fly. Whenever dessert is mentioned, promise a demonstration, later.'),
 dict(n='Babs',st='babs',f=(.43,.26,.52),g=1.15,job='You are sweet and a bit dreamy. Ask everyone what their favourite cosy jumper is.'),
 dict(n='Fowler',st='fowler',f=(.6,.36,.6),g=1.15,job='You were in the air force and you will mention it. Inspect the table before each course and salute the cook.'),
 dict(n='Mac',st='mac',f=(.43,.4,.6),g=1.3,job='You do the sums. Work out exactly how many bites are left on someone else\'s plate, and tell them.'),
 dict(n='The Tweedys',st='farmers',f=(.4,.34,.66),job='You are always counting. Keep a count of how many helpings everyone has.')]
GSTOCK=[CREAM,(240,232,214)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def egg(p,x,y,s=1.):
    """a little egg, for scores"""
    p.draw(lambda d:d.ellipse((x-17*s,y-24*s,x+17*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-10*s,y-16*s,x+4*s,y),190,260,fill=255,width=2),INK,1.)
THINGS=['A spoon','A ball of wool','A teapot','A bicycle pump','An umbrella','A roller skate','A trampoline','A bucket','A garden hose','A bed sheet']
def card(p,n):
    c1=(ORANGE,GREEN)[n];c2=(GREEN,ORANGE)[n]
    p.text(90,240,'Escape plan','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'EVERY STEP NEEDS A NEW GADGET','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Build an escape plan together, one step each. On your turn, the person on your left names a thing from the list. Add the next step of the plan using that thing, in one sentence. If the table thinks your step works, you score a point. If the plan falls apart, start a new one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'GADGETS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(THINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'EGGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,150,136),2)
        for q in range(5):egg(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points stays behind and does the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def planks(p,x0,x1,y0,y1,n,col,seed=3):
    r=np.random.default_rng(seed);w=(x1-x0)/n
    for i in range(n):
        a,b=int(x0+i*w),int(x0+(i+1)*w)
        if p.low:p.lines([(a,y0,a,y1),(b,y0,b,y1)],(160,160,160),3);continue
        v=r.uniform(.84,1.12);p.block(a,y0,b,y1,tuple(int(min(255,q*v)) for q in col),0,1.,0);h=y1-y0;g=cv2.GaussianBlur(np.random.default_rng(seed*31+i).normal(0,1,(h,b-a)).astype(np.float32),(0,0),sigmaX=1.3,sigmaY=110);g/=g.std();p.paint(np.clip(g*.5,0,1),(30,22,14),.5,a,y0,False);p.paint(np.clip(-g*.4,0,1),(230,206,170),.22,a,y0,False);p.block(b-7,y0,b,y1,(24,18,12),0,.9,0);p.block(a,y0,a+4,y1,(210,186,150),0,.25,0)
        for y in(y0+90,y1-90):p.draw(lambda d,y=y:[d.ellipse((x-9,y-9,x+9,y+9),fill=255) for x in(a+w*.28,b-w*.28)],(40,34,30))
def torn(w,h,seed,amp=30):return amp*.8*noise(1,w,80,seed)[0]+amp*.35*noise(1,w,14,seed+1)[0]
def door(low):
    p=Page(2480,3508,(250,250,250) if low else WOOD,4971,low,amt=.8,tex='Paper006');p.CREDIT=CREDIT;W=p.on((236,230,214))
    planks(p,0,2480,0,3508,8,WOOD)
    if not low:p.block(180,250,2300,1160,(22,16,12),8,1.,0)
    wipe(p,180,250,2300,1160);p.bleed(S('eyes'),(0,.03,1,.76),210,280,2060,846,1.5)
    for y in(250,1090):
        if not low:
            p.block(150,y-34,2330,y+66,(120,98,74),0,1.,0);g=cv2.GaussianBlur(np.random.default_rng(y).normal(0,1,(100,2180)).astype(np.float32),(0,0),sigmaX=110,sigmaY=1.3);p.paint(np.clip(g/g.std()*.5,0,1),(30,22,14),.5,150,y-34,False)
        else:p.block(150,y-34,2330,y+66,WHITE,0)
        for x in(200,2280):p.cut_dot(x,y+16,14,(60,54,50),INK,4)
    p.stamp('17',1240,1700,-2,640,W,'SairaStencilOne',None,.9,False);p.stamp('HUT',560,1560,-3,210,W,'SairaStencilOne',None,.85,False);p.stamp('KNOCK THREE TIMES',1240,2130,1,190,W,'SairaStencilOne',None,.88,False)
    def note(q):
        q.text(q.W/2,170,'MEETING TONIGHT','LuckiestGuy',150,q.on(CRED),'ms',1500)
        for i,t in enumerate(('come in quietly. no clucking','bring a spoon. we are digging again','if you hear the dogs, look like a hen')):q.hand(q.W/2,340+i*140,t,'GochiHand',118,(50,40,34),a='m',seed=i,w=1540)
        for x in(60,q.W-60):q.cut_dot(x,60,18,(150,146,140),INK,4)
    p.slip(1240,2600,1720,680,-1.4,(238,226,190),note,4)
    wipe(p,0,3160,2480,3508);p.block(0,3160,2480,3508,(38,30,22),0,.96);p.text(1240,3390,'CHICKEN RUN TONIGHT, WITH DINNER','LuckiestGuy',160,p.on(CIRC),'ms',2240)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else BOARD,4973,low,amt=.8,tex='Paper006');p.CREDIT=CREDIT;planks(p,0,2480,0,3508,6,(110,88,64),9)
    PW,PH=2180,3000;TY=1930
    def poster(q,off):
        """the whole poster. Each half shows its own part of it"""
        q.C[:]=np.array(((250,250,250) if q.low else CIRC)[::-1],np.float32)*(1+q.g*.6)[...,None];Y=lambda y:y-off;R=q.on(CRED);B_=q.on(CBLUE)
        if not q.low:
            cx,cy=PW/2,Y(1180)
            for i in range(0,32,2):a,b=np.pi*2*i/32,np.pi*2*(i+1)/32;q.draw(lambda d:d.polygon([(cx,cy),(cx+3200*np.cos(a),cy+3200*np.sin(a)),(cx+3200*np.cos(b),cy+3200*np.sin(b))],fill=255),(244,150,50),.75)
        q.box(50,Y(50),PW-50,Y(PH-50),R,22);q.box(90,Y(90),PW-90,Y(PH-90),B_,8)
        q.text(PW/2,Y(330),'SEE HIM FLY!','LuckiestGuy',250,R,'ms',1840);q.text(PW/2,Y(660),'ROCKY','LuckiestGuy',400,B_,'ms',1840);q.text(PW/2,Y(800),'THE FLYING ROOSTER','LuckiestGuy',150,R,'ms',1840)
        if off==0:q.photo(S('flight'),(.1,.05,.98,1),1640,960,PW/2,1370,-1.4,1.85,border=26)
        if off:
            # the part nobody was meant to see
            G=(52,54,64);C=np.array([(0,-150),(860,-118),(900,-150),(950,-150),(950,150),(900,150),(860,118),(0,150),(-60,120),(-90,0),(-60,-120)],float);a=np.radians(-34);M=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);ox,oy=560,Y(2590)
            poly(q,[tuple(v) for v in C@M.T+(ox,oy)],G,1.,10)
            for u in(120,480,800):poly(q,[tuple(v) for v in np.array([(u,-156),(u+56,-154),(u+56,154),(u,156)])@M.T+(ox,oy)],CRED,1.,6)
            q.cut_dot(ox+40,oy+90,176,(110,64,30) if not q.low else WHITE,INK,8);q.cut_dot(ox+40,oy+90,128,CIRC if not q.low else WHITE,INK,6);q.lines([(ox+40+126*np.cos(t),oy+90+126*np.sin(t),ox+40-126*np.cos(t),oy+90-126*np.sin(t)) for t in np.linspace(0,np.pi,5)[:4]],q.on((110,64,30)),20);q.cut_dot(ox+40,oy+90,34,CRED if not q.low else WHITE,INK,5)
            q.text(1640,Y(2470),'SHOT FROM','LuckiestGuy',150,B_,'ms',740);q.text(1640,Y(2640),'A CANNON','LuckiestGuy',180,R,'ms',740)
    def half(cy_,rot,off,h,e,top):
        q=Page(PW,h,CIRC,17,p.low);q.CREDIT=CREDIT;poster(q,off);yy=np.arange(h)[:,None];A=(np.clip(h-70+e[None]-yy,0,1) if top else np.clip(yy-(70+e[None]),0,1)).astype(np.float32)
        d=(h-70+e[None]-yy) if top else (yy-(70+e[None]));k=np.clip(1-(d-(16+8*noise(h,PW,20,5)))/3,0,1)[...,None]      # white paper showing along the tear
        if not p.low:q.C=q.C*(1-k)+k*np.array([226,234,238],np.float32)*(1+q.g*.6)[...,None]
        p.place(np.clip(q.C,0,255),A,1240,cy_,rot,.5,10)
        if p.low:
            a=np.radians(-rot);P=[(x-PW/2,(h-70+e[x] if top else 70+e[x])-h/2) for x in range(0,PW,14)];path(p,[(1240+u*np.cos(a)-v*np.sin(a),cy_+u*np.sin(a)+v*np.cos(a)) for u,v in P],TONER,5)
    e=torn(PW,1,3);h1=TY+70;h2=PH-TY+70
    half(3340-h2/2,1.7,TY-70,h2,e,False);half(100+h1/2,-.8,0,h1,e,True)
    for x,y,r in((420,2130,86),(2060,2160,97)):p.tape(x,y,r+90,1,470,150)
    p.slip(1760,3215,1040,280,-2.4,(250,246,232),lambda q:(q.hand(520,122,'found the other half.','GochiHand',112,(40,34,30),a='m',seed=2,w=940),q.hand(520,238,'we need to talk. Ginger','GochiHand',112,(40,34,30),a='m',seed=3,w=940)),5)
    return p.out('show-black' if low else 'show')
def eggP(cx,cy,w,h):
    t=np.linspace(0,2*np.pi,90);return [(cx+w/2*np.sin(a)*(1+.11*np.cos(a+np.pi)),cy-h/2*np.cos(a)) for a in t]
def front(p,k,c):
    if not p.low:
        p.C*=(1+.05*noise(F,CW,5,k+3)+.05*noise(F,CW,30,k+4))[...,None]
        for x in(-10,560):p.draw(lambda d:d.ellipse((x+30,300,x+590,760),fill=255),(120,116,104),.0,30)
        p.draw(lambda d:d.ellipse((60,330,540,620),fill=255),(96,92,82),.75,26)
    cx,cy=300,268
    poly(p,eggP(cx,cy,390,480),((238,206,170),(246,236,220),(226,186,146),(240,222,196),(232,196,160),(248,240,228))[k],1.,6,(150,116,84))
    if not p.low:
        r=np.random.default_rng(k+8);p.draw(lambda d:[d.ellipse((cx+x,cy+y,cx+x+q,cy+y+q),fill=255) for x,y,q in zip(r.uniform(-150,140,50),r.uniform(-190,190,50),r.uniform(2,7,50)) if (x/170)**2+(y/210)**2<1],(170,120,84),.5)
    p.cut(S(c['st']),face(c['f'],.86),272,316,cx,cy+6,lambda d,w,h:d.polygon(eggP(w/2,h/2,w*.95,h),fill=255),0,c.get('g',1.08));p.draw(lambda d:d.line(eggP(cx,cy+6,260,318),fill=255,width=7),p.on((150,90,50)))
    # the front lip of the carton
    if not p.low:p.draw(lambda d:d.polygon([(0,470)]+[(x,470+26*np.cos(x/92)) for x in range(0,580,10)]+[(580,F),(0,F)],fill=255),(150,146,134),1.,2)
    else:path(p,[(x,470+26*np.cos(x/92)) for x in range(0,580,10)],TONER,5)
    p.text(855,116,'LAID TODAY: NONE. ON STRIKE','LuckiestGuy',46,p.on(CRED),'ms',540);p.block(572,146,1134,334,(250,246,232),10,1.);p.box(572,146,1134,334,p.on(DWOOD),6,10)
    p.text(853,426,c['n'],'LuckiestGuy',72,p.on(DWOOD),'ms',540);p.text(853,484,'Free range by tomorrow','BarlowCondensed-Bold',46,INK,'ms',540);p.text(CW-24,F-16,SHORT,'CourierPrime-Regular',14,INK,'rs')
def back(p,k,c):
    planks(p,0,CW,0,F,7,WOOD,5+k);wipe(p,36,36,CW-36,F-36);p.block(40,36,CW-40,F-36,(240,228,194),4,1.,4);p.text(80,136,'Your part in the plan','LuckiestGuy',62,p.on(CRED),'ls',680);p.text(CW-80,136,c['n'],'BarlowCondensed-Bold',48,INK,'rs',310);p.lines([(80,164,CW-80,164)],p.on(DWOOD),5);job(p,c,80,198,1016,57,'BarlowCondensed-Medium',lead=1.24);p.text(80,474,'Eat this card. Or at least tell nobody.','BarlowCondensed-Medium',46,p.on(CRED),'ls',1010)
def invite(k):
    p=Page(IW,IH,PIEB,4980+k,amt=.6);p.CREDIT=SHORT;Y=(250,214,110)
    p.box(36,36,IW-36,IH-36,Y,9);p.text(540,190,'HOMEMADE PIE','LuckiestGuy',146,Y,'ms',900);p.text(540,274,'CONTAINS NO CHICKEN. WE CHECKED WITH THEM','LuckiestGuy',52,(255,246,226),'ms',900)
    cx,cy=540,740;t=np.linspace(0,2*np.pi,361);p.draw(lambda d:d.ellipse((cx-440,cy-420,cx+440,cy+450),fill=255),(60,8,12),.6,14)
    poly(p,[(cx+(412+16*np.cos(a*36))*np.cos(a),cy+(412+16*np.cos(a*36))*np.sin(a)) for a in t],CRUST,1.)
    p.draw(lambda d:[d.line((cx+352*np.cos(a),cy+352*np.sin(a),cx+398*np.cos(a),cy+398*np.sin(a)),fill=255,width=9) for a in np.linspace(0,2*np.pi,73)[:72]],(176,112,46),.8,2)
    n=noise(840,840,60,k+2);yy,xx=np.mgrid[0:840,0:840]-420.;m=(np.hypot(xx,yy)<404)*np.clip(n*.4,0,1);p.paint(m.astype(np.float32),(170,96,34),.55,cx-420,cy-420,False)
    p.cut_dot(cx,cy,330,(236,186,110),(150,90,34),5)
    c=CAST[k];p.cut(S(c['st']),face(c['f'],1.),620,620,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.08),credit=False)
    p.block(70,1190,1010,1668,(250,240,212),12,1.);p.lines([(170,1364,910,1364)],GRAVY,4)
    for y,s in((1508,'MADE BY'),(1624,'EAT BY')):p.text(110,y,s,'LuckiestGuy',54,PIEB,'ls',270);p.lines([(390,y+24,970,y+24)],GRAVY,3)
    p.text(540,1776,'CHICKEN RUN, AFTER DINNER','LuckiestGuy',72,Y,'ms',900);p.text(540,1840,'Dig in. Then dig out.','BarlowCondensed-Bold',54,(255,246,226),'ms',800);p.text(540,1874,SHORT,'CourierPrime-Regular',18,(240,210,200),'ms');return p
TABLE=(46,36,26);ORDER="egg sandwiches|ploughman's board|cheese straws|beef pies|leek pie|jam roly poly|hot chocolate";ORDER="egg sandwiches|ploughman's board|cheese straws|beef pies|leek pie|jam roly poly|hot chocolate"
META={'host':'the hen who runs the coop meetings','door':('Door sign: hut 17','The gang peering out through a gap in the boards of hut 17 from the film. Knock three times, come in quietly, bring a spoon.'),'show':("The flying rooster's poster","The circus poster of Rocky in full flight, with the torn off half found and taped back on. It is mostly cannon."),'place':('Egg carton place cards','Six eggs in a grey carton with the photo on the shell, and your part in the plan on the back'),'game':('Escape plan','Build an escape plan one step at a time, each step using a random gadget, then eggs for the food'),'whole':"The Chicken Run kit laid out flat: a hut 17 door sign, the flying rooster's poster, egg carton place cards, an escape plan game card and a pie label invite",'inside':['Hut 17 for the door, eyes and all',"The flying rooster's poster, both halves",'An egg and a part in the plan for each guest','An escape plan card for the table',"A pie label for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
