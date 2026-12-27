"""Stand by Me (1986). Labor Day weekend, 1959: four boys from Castle Rock, Oregon walk the railway line to find a missing boy, with $2.37 between them and no food.
Showpiece: the boys' trip list and the pooled coins, on a page torn from a school notebook. Door: the Castle Rock town sign. Place: a treehouse members only sign. Game: would you rather, campfire edition. Invite: a treehouse password slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Stand by Me (1986)";KEY='stand-by-me-1986';PRE='sb'
STILLS={
 'four':(2,),
 'gordie':(47,),
 'chris':(49,),
 'teddy':(8,),
 'vern':(25,),
 'ace':(46,),
 'deer':(50,),
 'rail':(48,),
 'trestle':(29,),
 'train':(23,),
 'fire':(33,),
 'walk':(28,),
 'bridge':(39,),
 'shed':(4,)
}
CREDIT="Stand by Me (1986), Columbia Pictures. Still via TMDB.";SHORT='Stand by Me (1986). Still via TMDB.'
INK=(34,30,26);PINE=(38,72,48);DPINE=(26,48,34);RUST=(166,62,40);MUST=(214,160,52);WOOD=(206,170,122);DWOOD=(120,84,52);CREAM=(246,238,218);SKY=(150,190,210)
S=lambda i:f'sb-{i}'
CAST=[dict(n='Gordie Lachance',st='gordie',crop=(0.06,0.04,0.28,0.56),g=1.0,job='You are the one who tells the stories. Tell the table one before dessert. Give it a better ending than anyone expects.'),
 dict(n='Chris Chambers',st='chris',crop=(0.25,0.0,0.5,0.45),g=1.0,job='You look out for everyone. If someone puts themselves down tonight, tell them they are better than that. Settle any argument.'),
 dict(n='Teddy Duchamp',st='teddy',crop=(0.13,0.12,0.36,0.6),g=1.0,job='You will dodge anything, trains included. Laugh at your own jokes first and loudest. Salute whenever someone mentions the army.'),
 dict(n='Vern Tessio',st='vern',crop=(0.33,0.0,0.7,0.7),g=1.0,job='You worry about everything, out loud. Ask twice what that noise was. Bring up the jar of pennies you never found.'),
 dict(n='Ace Merrill',st='ace',crop=(0.48,0.03,0.7,0.48),g=1.0,job='You run the older crowd in town. Lean back in your chair. Act like you own the table, and make sure everyone knows it.'),
 dict(n='The Deer',st='deer',crop=(0.55,0.28,0.8,0.74),g=1.0,job='You turn up once, quietly, early in the morning. Only one person sees you. Say nothing all night unless spoken to.')]
stock=lambda k:(242,234,214)
NAME=dict(x=520,y=330,w=580,s=112)
GSTOCK=[CREAM,(238,240,228)]
DISH=dict(x=150,y=(790,880),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1170,w=640,s=104,f='felt',rot=-1,col=[34,30,26],a='m'),host=dict(x=340,y=1505,w=540,s=74),day=dict(x=340,y=1615,w=320,s=74),time=dict(x=780,y=1615,w=180,s=74))
def planks(p,x0,y0,x1,y1,n,col,seed=1):
    """boards side by side, grain and nails, drawn flat"""
    h=(y1-y0)/n;r=np.random.default_rng(seed)
    for i in range(n):
        a,b=y0+i*h,y0+(i+1)*h-6;c=tuple(int(v*r.uniform(.95,1.04)) for v in col);p.block(x0,a,x1,b,c,4)
        if not p.low:
            for j in range(5):
                yy=a+r.uniform(.15,.85)*(b-a);xa=r.uniform(x0,x1-400);p.lines([(xa,yy,xa+r.uniform(200,600),yy+r.uniform(-4,4))],tuple(int(v*.82) for v in c),2)
        for xx in(x0+40,x1-40):p.draw(lambda d,xx=xx,yy=(a+b)/2:d.ellipse((xx-9,yy-9,xx+9,yy+9),fill=255),(70,64,60))
def pine(p,x,y,s,col,fill=True):
    P=[(x,y-s),(x+s*.35,y-s*.45),(x+s*.18,y-s*.45),(x+s*.5,y),(x-s*.5,y),(x-s*.18,y-s*.45),(x-s*.35,y-s*.45)]
    if fill and not p.low:p.draw(lambda d:d.polygon(P,fill=255),col,1.)
    elif p.low:p.low=False;p.draw(lambda d:d.polygon(P,fill=255),(252,252,252),1.);p.low=True      # paper white, so trees behind are hidden
    p.draw(lambda d:[d.line(P+P[:1],fill=255,width=4),d.rectangle((x-s*.07,y,x+s*.07,y+s*.18),fill=255)],p.on(DPINE,TONER))
def ruled(q,Y,w):
    q.low=False;q.lines([(0,y,w,y) for y in Y],(215,215,215),3);q.low=True                # faint rules on the black only version
def door(low):
    p=Page(2480,3508,(204,222,226) if not low else (250,250,250),611,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    for i in range(9):pine(p,150+i*272,520+(i%2)*40,330+(i%3)*50,PINE)
    p.block(560,1080,620,1380,DWOOD);p.block(1860,1080,1920,1380,DWOOD)
    planks(p,300,560,2180,1160,3,WOOD,7)
    p.text(1240,760,'CASTLE ROCK','Rye',200,p.on(RUST,TONER),'ms',1700)
    p.text(1240,900,'OREGON. POPULATION 1,281','Rye',96,p.on(INK,TONER),'ms',1700)
    p.text(1240,1050,'PLUS A FEW FOR DINNER','Rye',80,p.on(DPINE,TONER),'ms',1700)
    p.photo(S('rail'),(.0,.0,1,1),1880,1057,1240,2010,-1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Bring your bedroll. Leave the leeches outside.','Somebody bring the food this time.','Look both ways before the trestle.')):p.text(1240,2780+i*125,t,'SpecialElite',84,INK,'ms',2100)
    p.text(1240,3260,'STAND BY ME TONIGHT, WITH DINNER','Rye',96,p.on(RUST,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
COINS=[(25,6,(196,196,190),78),(10,6,(204,204,198),56),(5,4,(190,192,186),66),(1,7,(196,128,82),60)]
def show(low):
    p=Page(2480,3508,(54,82,60) if not low else (250,250,250),613,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def page(q):
        q.lines([(0,y,2000,y) for y in range(300,2900,92)],q.on((150,180,210),(150,150,150)),3,) if not q.low else ruled(q,range(300,2900,92),2000)
        q.lines([(210,0,210,2900)],q.on((214,110,110),(170,170,170)),4)
        for y in(500,1450,2400):
            if q.low:q.box(60,y-34,128,y+34,TONER,4,34)
            else:q.draw(lambda d,y=y:d.ellipse((60,y-34,128,y+34),fill=255),(54,82,60),1.)
        q.hand(260,200,'THE TRIP. what to bring','GochiHand',120,BIRO,0,1,1600)
        L=[('bedrolls. one each',0),("canteen. gordie has denny's",0),('food',1),('money. everybody empty your pockets',0)]
        for i,(t,x) in enumerate(L):
            y=392+i*92;q.hand(300,y-12,'- '+t,'GochiHand',80,BIRO,0,10+i,1500)
            if x:q.strike([(330,y-40),(520,y-36)],BIRO,10);q.hand(560,y-12,'forgot. nobody brought any','GochiHand',72,RED,-1,40,1000)
        y0=850;q.hand(300,y0,'the money','GochiHand',96,BIRO,0,50,800);q.lines([(300,y0+14,720,y0+10)],BIRO,4)
        for r,(v,n,c,rr) in enumerate(COINS):
            y=y0+150+r*184
            for j in range(n):
                x=340+j*(2*rr+22)
                if not q.low:q.draw(lambda d,x=x,y=y,rr=rr:d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=255),c,1.)
                q.draw(lambda d,x=x,y=y,rr=rr:[d.ellipse((x-rr,y-rr,x+rr,y+rr),outline=255,width=4),d.ellipse((x-rr+10,y-rr+10,x+rr-10,y+rr-10),outline=255,width=2)],(90,90,90))
                q.text(x,y+rr*.32,str(v),'Oswald',rr*.82,(70,70,70),'ms',wt=600)
            q.hand(1420,y+30,f'{n} x {v}c = {n*v/100:.2f}','GochiHand',78,BIRO,0,60+r,560)
        yt=y0+150+4*184;q.lines([(1400,yt-40,1900,yt-40)],BIRO,5);q.hand(1460,yt+60,'$2.37','GochiHand',130,RED,-2,70,420)
        q.draw(lambda d:d.ellipse((1400,yt-50,1880,yt+100),outline=255,width=6),q.on(RED,TONER))
        y=yt+250
        N=['gordie goes into town for food. hamburger, buns, cokes.','everyone else waits by the tracks.','watch out for the junkyard dog.','do NOT tell ace.','is goofy a dog? (not settled)']
        for i,t in enumerate(N):q.hand(300,y+i*110,t,'GochiHand',78,BIRO if i<4 else PENCIL,(.5,-.5,0,.8,-1)[i],80+i,1600)
    p.slip(1180,1500,2000,2700,-1.5,(250,250,244),page,23)
    p.photo(S('trestle'),(.05,.0,.95,1),820,460,560,3070,-4,1.0,border=14,tapes=((0,-1,90),))
    p.photo(S('fire'),(.0,.0,1,1),820,460,1880,3110,3,1.0,border=14,tapes=((0,-1,80),))
    p.text(1240,3420,'LABOR DAY WEEKEND, 1959','Rye',60,p.on(MUST,TONER),'ms',1400)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    planks(p,40,40,CW-40,F-40,3,WOOD,30+k)
    p.photo(S(c['st']),c['crop'],290,290,240,272,(-3,2,-2,3,-2,2)[k],c['g'],border=12,credit=False,tapes=((0,-1,90),))
    p.text(520,160,'MEMBERS ONLY','Rye',64,p.on(RUST,TONER),'ls',580)
    p.lines([(520,395,CW-90,395)],INK,4)
    p.text(520,452,'SEAT '+str(k+1)+'. '+c['n'].upper(),'Rye',34,p.on(DPINE,TONER),'ls',580)
def back(p,k,c):
    p.text(60,118,'Treehouse orders','Rye',58,RUST,'ls',640);p.text(CW-60,114,c['n'],'SpecialElite',38,DPINE,'rs',420)
    p.lines([(60,148,CW-60,148)],INK,4)
    job(p,c,60,222,1060,46,'SpecialElite');p.text(60,505,'Keep it to yourself. That goes for the deer, too.','SpecialElite',32,DPINE,'ls',1060)
Q=[('walk the long trestle, no train coming','wade across the leech pond'),('eat cherry Pez for the rest of your life','eat blueberry pie for the rest of your life'),('get chased by the junkyard dog','get chased by Ace and his gang'),('keep watch all night in the woods','walk home in the dark'),('tell the best campfire story','hear the best campfire story'),('settle what Goofy is, once and for all','never find out'),('carry the heaviest bedroll','be the one who goes into town for food'),('find a buried jar of pennies','win the county pie eating contest')]
def card(p,n):
    c1=(RUST,PINE)[n];c2=(PINE,RUST)[n]
    for i in range(7):pine(p,1010+i*92,300-(i%2)*30,150+(i%3)*30,PINE)
    p.text(90,190,'Would you','Rye',120,c1,'ls',900);p.text(90,330,'rather','Rye',150,c1,'ls',900)
    p.text(90,410,'CAMPFIRE EDITION. FOR TWO','SpecialElite',44,INK,'ls',1480)
    p.para(90,470,'Read each one out. You both write A or B under YOU, then write what you think the other picked under GUESS. A right guess scores a point. Most points picks the film.','SpecialElite',40,1480,INK,1.3)
    p.box(90,640,1570,930,INK,4,10)
    p.text(130,705,'PINE TREES FOR THE FOOD, OUT OF FIVE','Rye',36,c2,'ls',1400)
    for i in(0,1):
        for q in range(5):pine(p,880+q*130,DISH['y'][i]+10,74,(PINE,(110,150,96),(60,100,64),(90,130,80),(46,86,56))[q])
    y=1010;p.text(1300,y,'YOU','Rye',36,c1,'ms');p.text(1470,y,'GUESS','Rye',36,c1,'ms');p.lines([(90,y+20,1570,y+20)],INK,4)
    for r,(a,b) in enumerate(Q):
        yy=y+40+r*140
        p.text(90,yy+52,str(r+1),'Rye',56,c1,'ls')
        p.text(170,yy+42,'A. '+a,'SpecialElite',38,INK,'ls',1020);p.text(170,yy+100,'B. '+b,'SpecialElite',38,INK,'ls',1020)
        p.box(1240,yy+14,1360,yy+112,INK,3,6);p.box(1410,yy+14,1530,yy+112,INK,3,6)
        p.lines([(90,yy+130,1570,yy+130)],(170,170,160),2)
    yy=y+40+8*140+90;p.text(1380,yy+50,'SCORE','Rye',44,INK,'rs');p.box(1410,yy-20,1530,yy+80,INK,5,6)
    p.text(90,yy+50,'Ties go to whoever can say what Goofy is.','SpecialElite',38,INK,'ls',1200)
IST=['four','walk','bridge','shed','train','rail'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
PW=['cherry pez','skin it','blueberry pie','goofy is a dog','the trestle','castle rock']
def invite(k):
    p=Page(IW,IH,(120,84,52),620+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    planks(p,0,0,IW,IH,11,(150,108,70),40+k)
    p.photo(S(IST[k]),ICR[k],820,462,540,440,(1.4,-1.2,1,-1.4,1.2,-1)[k],IG[k],border=16,tapes=((-.9,-1,-30),(.9,-1,30)))
    def slip(q):
        q.lines([(0,y,880,y) for y in range(250,1200,86)],(150,180,210),2);q.lines([(110,0,110,1200)],q.on((214,110,110),(170,170,170)),3)
        q.text(450,120,'THE TREEHOUSE','Rye',76,RUST,'ms',760);q.text(450,190,'MEMBERS ONLY. DINNER AND A FILM','SpecialElite',30,INK,'ms',760)
        q.text(150,315,'Password:','SpecialElite',38,INK,'ls');q.hand(390,320,PW[k],'GochiHand',74,BIRO,-1,k,440)
        q.lines([(170,490,730,490)],INK,3);q.text(450,620,'COMING AS '+CAST[k]['n'].upper(),'Rye',34,DPINE,'ms',760)
        for y,s in((800,'HOST'),(910,'WHEN')):q.text(130,y,s,'Rye',30,INK,'ls',150);q.lines([(230,y+12,800,y+12)],INK,3)
        q.text(450,1040,'Knock first. Bring your bedroll.','SpecialElite',34,INK,'ms',760)
        q.hand(450,1130,'eat the note after reading','GochiHand',46,PENCIL,0,k+9,700,'m')
    p.slip(540,1300,880,1180,(-1,1,-.6,.8,-1.2,.6)[k],(250,250,244),slip,60+k,True)
    return p
TABLE=(38,60,44);ORDER='blueberry pie|hamburger|marshmallow|franks|sandwich|sarsaparilla'
META={'host':'the one who tells the stories','door':('Door sign: the Castle Rock town sign','A wooden town sign: Castle Rock, Oregon, population 1,281, plus a few for dinner. Bring your bedroll and look both ways before the trestle.'),'show':('The trip list and the pooled coins','A page torn from a school notebook: bedrolls, a flashlight, food crossed out, and every coin in their pockets counted up to $2.37'),'place':('Treehouse members only signs with a secret job','Six wooden treehouse signs with a photo nailed on and a secret job on the back'),'game':('Would you rather, campfire edition','Eight campfire questions for two: the trestle or the leech pond, cherry Pez or blueberry pie. Guess your partner, then pine trees for the food'),'whole':'The Stand by Me kit laid out flat: the Castle Rock town sign, the trip list and pooled coins, treehouse sign place cards, a would you rather card and a treehouse password invite','inside':['A Castle Rock town sign for the door','The trip list and the pooled coins','A treehouse sign and a secret job for each guest','A would you rather card for every two guests','A treehouse password slip for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
