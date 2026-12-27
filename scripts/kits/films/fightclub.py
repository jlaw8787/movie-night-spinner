"""Fight Club (1999). An insomniac office worker, a soap salesman, and a club in a basement that nobody talks about.
Showpiece: a furniture catalogue page, with Tyler's marker over it. Door: the basement door rules. Place: a support group name sticker. Game: a word search, race your partner. Invite: a soap company business card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Fight Club (1999)";KEY='fight-club-1999';PRE='fc'
STILLS={
 'tyler':(35,),
 'jack':(46,),
 'marla':(50,),
 'bob':(57,),
 'angel':(19,),
 'card':(75,),
 'store':(66,),
 'wall':(72,),
 'kitchen':(62,)
}
CREDIT="Fight Club (1999), 20th Century Fox. Still via TMDB.";SHORT='Fight Club (1999). Still via TMDB.'
INK=(28,30,30);PINK=(222,86,140);SOAP=(236,140,160);GRN=(84,112,96);KRAFT=(196,170,130);CAT=(250,250,246);YEL=(246,206,64)
S=lambda i:f'fc-{i}'
CAST=[dict(n='The Narrator',st='jack',crop=(0.18,0.0,0.8,1),g=1.05,job='You have not slept properly in six months. Yawn at the most exciting moment of the night. Describe the host\'s furniture as if it is in a catalogue.'),
 dict(n='Tyler Durden',st='tyler',crop=(0.32,0.0,0.74,1),g=1.0,job='You work nights as a waiter and a film projectionist. Serve one course very formally. Tell everyone the things they own end up owning them.'),
 dict(n='Marla Singer',st='marla',crop=(0.12,0.0,0.68,1),g=1.0,job='You turn up to things that are not meant for you. Help yourself to a little from someone else\'s plate. Call it sharing.'),
 dict(n='Robert Paulson',st='bob',crop=(0.4,0.0,0.92,1),g=1.0,job='Everybody calls you Bob. Give the best hug at the door. Be the kindest person at the table, and cry once if the pudding is good.'),
 dict(n='Angel Face',st='angel',crop=(0.6,0.0,0.94,1),g=1.0,job='You are very pleased with how you look. Check your reflection in a spoon at least twice. Fix your hair before every photo.'),
 dict(n='The Soap',st='card',crop=(0.28,0.12,0.92,0.9),g=1.0,job='You are a bar of handmade soap. Make sure everyone washes their hands before dinner. Sell yourself to the host for later.')]
stock=lambda k:(200,176,138)
NAME=dict(x=430,y=420,w=640,s=110)
GSTOCK=[CAT,(244,246,240)]
DISH=dict(x=1000,y=(250,350),w=330,s=34)
FIELDS=dict(guest=dict(x=540,y=1240,w=680,s=104,f='felt',rot=-1,col=[28,30,30],a='m'),host=dict(x=330,y=1470,w=560,s=78),day=dict(x=330,y=1580,w=330,s=78),time=dict(x=780,y=1580,w=200,s=78))
def door(low):
    p=Page(2480,3508,(86,104,92) if not low else (250,250,250),381,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    W=p.on(CAT,TONER)
    p.box(140,140,2340,3368,W,10,6)
    p.text(1240,440,'BASEMENT','ArchivoBlack',300,W,'ms',2000)
    p.text(1240,600,'MEETING TONIGHT. USE THE SIDE DOOR.','BarlowCondensed-Bold',96,W,'ms',2000)
    p.photo(S('kitchen'),(.0,.0,1,1),1800,1000,1240,1300,1.5,1.35,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.text(300,2080,'HOUSE RULES','ArchivoBlack',90,p.on(YEL,TONER),'ls',1800)
    R=['1. You do not talk about tonight.','2. You do not talk about tonight.','3. Shirts on. Shoes on. It is dinner.','4. One dish at a time.','5. If this is your first night, you have to eat.']
    for i,t in enumerate(R):p.text(300,2230+i*130,t,'SpecialElite',84,W,'ls',1900)
    p.hand(1240,3150,'bring nothing. you are not your furniture.',font='PermanentMarker',size=96,col=p.on((250,250,246),TONER),rot=-2,seed=4,a='m',w=2000)
    return p.out('door-black' if low else 'door')
def sofa(d,x,y,w):
    h=w*.42;d.rounded_rectangle((x,y+h*.3,x+w,y+h*.8),16,outline=255,width=6);d.rounded_rectangle((x+w*.06,y,x+w*.94,y+h*.45),16,outline=255,width=6)
    d.line((x+w*.5,y+h*.45,x+w*.5,y+h*.8),fill=255,width=4);d.line((x+w*.08,y+h*.8,x+w*.08,y+h),fill=255,width=6);d.line((x+w*.92,y+h*.8,x+w*.92,y+h),fill=255,width=6)
def table(d,x,y,w):
    r=w*.46;cx,cy=x+w/2,y+r*.5;d.ellipse((cx-r,cy-r*.42,cx+r,cy+r*.42),outline=255,width=6)
    d.arc((cx-r*.5,cy-r*.42,cx+r*.5,cy+r*.42),90,270,fill=255,width=5);d.ellipse((cx-r*.1,cy-r*.3,cx+r*.04,cy-r*.16),outline=255,width=4);d.ellipse((cx-r*.04,cy+r*.16,cx+r*.1,cy+r*.3),fill=255)
    for a in(-.6,.6):d.line((cx+a*r,cy+r*.2,cx+a*r,cy+r*.9),fill=255,width=6)
def lamp(d,x,y,w):
    cx=x+w/2;r=w*.32;d.ellipse((cx-r,y,cx+r,y+2*r),outline=255,width=6)
    for k in(-.6,0,.6):d.arc((cx-r,y+r*(.4+k*.5),cx+r,y+r*(1.6+k*.5)),200,340,fill=255,width=3)
    d.line((cx,y+2*r,cx,y+2*r+w*.38),fill=255,width=5);d.line((cx-w*.18,y+2*r+w*.38,cx+w*.18,y+2*r+w*.38),fill=255,width=6)
def dishes(d,x,y,w):
    for k in range(3):
        cx=x+w*(.22+k*.28);d.rounded_rectangle((cx-w*.11,y+w*.1,cx+w*.11,y+w*.58),10,outline=255,width=6)
        for b in range(5):bx=cx-w*.06+(b*37)%int(w*.12);by=y+w*(.18+b*.07);d.ellipse((bx-5,by-5,bx+5,by+5),outline=255,width=2)
def chairs(d,x,y,w):
    for k in(0,1):
        a=x+k*w*.56;d.line((a,y,a,y+w*.62),fill=255,width=6);d.line((a,y+w*.34,a+w*.36,y+w*.34),fill=255,width=6);d.line((a+w*.36,y+w*.34,a+w*.36,y+w*.62),fill=255,width=6)
        for q in range(1,4):d.line((a,y+q*w*.07,a+w*.1,y+q*w*.07),fill=255,width=3)
def bike(d,x,y,w):
    d.ellipse((x+w*.1,y+w*.3,x+w*.4,y+w*.6),outline=255,width=6);d.line((x+w*.25,y+w*.45,x+w*.55,y+w*.1),fill=255,width=6);d.line((x+w*.55,y+w*.1,x+w*.75,y+w*.6),fill=255,width=6)
    d.line((x+w*.4,y+w*.6,x+w*.9,y+w*.6),fill=255,width=8);d.line((x+w*.48,y+w*.1,x+w*.66,y+w*.1),fill=255,width=6)
def show(low):
    p=Page(2480,3508,CAT,383,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,300,(36,74,150),0)
    p.text(140,200,'HOME AND LIVING','ArchivoBlack',120,p.on(CAT,TONER),'ls',1500)
    p.text(2340,200,'PAGE 114','BarlowCondensed-Bold',70,p.on(YEL,TONER),'rs',500)
    p.text(140,400,'The dining set that defines you as a person. Order it from wherever you are sitting.','BarlowCondensed-Medium',60,INK,'ls',2200)
    T=[(sofa,'BEKVAMLIG','Three seat sofa in a green stripe. The last sofa problem you will ever have.','$899'),
       (table,'YINNYANG','Coffee table shaped like a yin and yang. Balance, in pine.','$129'),
       (lamp,'PAPPERSLJUS','Paper lantern lamp in unbleached, environmentally friendly paper.','$29'),
       (dishes,'BUBBLOR','Glass tumblers with tiny bubbles and flaws, proof they were made by real hands.','$14'),
       (chairs,'MATSTOL','Dining chairs, set of two. Sit with people you met on a plane.','$79'),
       (bike,'TRAMPA','Home exercise bike. Goes nowhere, steadily.','$249')]
    for i,(f,n,t,pr) in enumerate(T):
        x=140+(i%2)*1120;y=520+(i//2)*740
        p.box(x,y,x+1060,y+690,(190,190,186),3)
        p.draw(lambda d,f=f,x=x,y=y:f(d,x+50,y+120,480),INK)
        p.text(x+580,y+140,n,'ArchivoBlack',58,(36,74,150),'ls',440)
        p.para(x+580,y+220,t,'BarlowCondensed-Medium',46,420,INK,1.24)
        if not p.low:p.block(x+580,y+530,x+800,y+630,YEL,0)
        else:p.box(x+580,y+530,x+800,y+630,TONER,5)
        p.text(x+690,y+605,pr,'ArchivoBlack',54,INK,'ms',200)
    p.photo(S('store'),(.0,.0,1,1),1000,560,760,3070,-2,1.0,border=16,tapes=((0,-1,90),))
    p.para(1420,3170,'Also in store: everything you need to feel complete. Delivery in four to six weeks. Assembly not included.','BarlowCondensed-Medium',46,900,INK,1.25)
    mk=p.on((196,30,40),TONER)
    p.draw(lambda d:d.ellipse((1250,570,2230,1230),outline=255,width=12),mk)
    p.hand(1870,2880,'is this you?',font='PermanentMarker',size=96,col=mk,rot=-4,seed=2,a='m',w=900)
    p.hand(1870,3030,'"The things you own end up owning you."',font='PermanentMarker',size=56,col=mk,rot=-2,seed=7,a='m',w=900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(60,50,CW-60,F-50,CAT,30)
    p.box(60,50,CW-60,F-50,p.on((150,150,150),TONER),4,30)
    if not p.low:p.block(60,50,CW-60,200,(206,40,50),30);p.block(60,150,CW-60,200,(206,40,50),0)
    p.text(CW//2,140,'HELLO','ArchivoBlack',84,p.on(CAT,TONER),'ms',800)
    p.text(CW//2,190,'my name is','BarlowCondensed-Medium',40,p.on(CAT,TONER),'ms',800)
    p.photo(S(c['st']),c['crop'],250,280,230,360,-5,c['g'],border=10,credit=False,tapes=((0,-1,90),))
    p.lines([(400,440,CW-110,440)],(150,150,150),3)
    p.text(CW-110,480,'TONIGHT\'S GROUP: '+c['n'].upper(),'BarlowCondensed-Bold',30,GRN,'rs',600)
def back(p,k,c):
    p.text(60,110,'Tonight, in this group','SpecialElite',54,(206,40,50),'ls',640);p.text(CW-60,110,c['n'],'BarlowCondensed-Bold',46,INK,'rs',420)
    p.lines([(60,140,CW-60,140)],INK,4)
    job(p,c,60,215,1060,46,'SpecialElite');p.text(60,505,'You do not talk about your job. Not even to the soap.','SpecialElite',30,GRN,'ls',1060)
W=['SOAP','MARLA','TYLER','PAPER','STREET','BASEMENT','CONDO','PLANE','WAITER','INSOMNIA','BOB','SUPPORT','CATALOGUE','HUG']
def grid(seed):
    import random;r=random.Random(seed);N=14
    while True:
        G=[['']*N for _ in range(N)];ok=True
        for w in sorted(W,key=len,reverse=True):
            for t in range(400):
                dx,dy=r.choice([(1,0),(0,1),(1,1),(1,-1)]);x=r.randrange(N);y=r.randrange(N);ex,ey=x+dx*(len(w)-1),y+dy*(len(w)-1)
                if not(0<=ex<N and 0<=ey<N):continue
                if all(G[y+dy*i][x+dx*i] in('',w[i]) for i in range(len(w))):
                    for i in range(len(w)):G[y+dy*i][x+dx*i]=w[i]
                    break
            else:ok=False;break
        if ok:break
    for y in range(N):
        for x in range(N):
            if not G[y][x]:G[y][x]=r.choice('ABCDEFGHIKLMNOPRSTUWY')
    return G
def card(p,n):
    c1=((206,40,50),(36,74,150))[n]
    p.box(960,140,1580,420,INK,4)
    p.text(980,200,'SOAP BARS FOR THE FOOD','BarlowCondensed-Bold',34,c1,'ls',580)
    for i in(0,1):
        for q in range(5):
            x=1360+q*44;y=DISH['y'][i]-16
            if p.low:p.draw(lambda d,x=x,y=y:d.rounded_rectangle((x-18,y-14,x+18,y+14),6,outline=255,width=4),TONER)
            else:p.draw(lambda d,x=x,y=y:d.rounded_rectangle((x-18,y-14,x+18,y+14),6,fill=255),SOAP)
    p.text(90,240,'HIDDEN','ArchivoBlack',150,c1,'ls',820)
    p.text(90,320,'A WORD SEARCH FOR TWO. RACE THE PERSON NEXT TO YOU','BarlowCondensed-Bold',40,INK,'ls',860)
    p.para(90,400,'Fourteen words from the house on Paper Street are hidden across, down and on the slant. Start together. Ring each one you find and cross it off below. First to find all fourteen, or the most by the time the main is served, wins.','SpecialElite',38,820,INK,1.32)
    G=grid(7+n);N=14;s=82;x0=(GW-N*s)//2;y0=900
    p.box(x0-20,y0-20,x0+N*s+20,y0+N*s+20,INK,5)
    for y in range(N):
        for x in range(N):p.text(x0+x*s+s//2,y0+y*s+s*.72,G[y][x],'SpecialElite',56,INK,'ms')
    for i,w in enumerate(W):p.text(90+(i%4)*380,y0+N*s+120+(i//4)*66,w.title(),'BarlowCondensed-Medium',46,c1,'ls',360)
IST=['wall','store','tyler','marla','bob','kitchen'];ICR=[(.0,.0,1,1)]*6;IG=[1.0,1.0,1.0,1.0,1.0,1.4]
INT=['use the side door','come as you are','you will meet some people','first night? you eat','hugs at the door','bring your own soap']
def invite(k):
    p=Page(IW,IH,(60,66,64),440+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    p.block(100,140,980,1780,(244,238,222),6)
    p.box(130,170,950,1750,INK,3,4)
    p.text(540,300,'Paper Street','Lobster',100,INK,'ms',760);p.text(540,370,'DINNER CO.   HANDMADE   ALL NATURAL','BarlowCondensed-Bold',34,(206,40,50),'ms',760)
    p.photo(S(IST[k]),ICR[k],640,360,540,620,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,900,'Dinner and a film. Nobody talks about it.','SpecialElite',38,INK,'ms',780)
    p.hand(540,1000,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m')
    p.lines([(220,1250,860,1250)],INK,3)
    p.text(540,1330,'TONIGHT YOU ARE '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',38,(206,40,50),'ms',760)
    for y,s in((1470,'HOST'),(1580,'WHEN')):p.text(200,y,s,'BarlowCondensed-Bold',32,INK,'ls',200);p.lines([(320,y+16,880,y+16)],INK,3)
    p.text(540,1700,'THE HOUSE ON PAPER STREET','BarlowCondensed-Bold',30,GRN,'ms',760);return p
TABLE=(52,60,56);ORDER='egg|chicken|vol-au|nuts|shortbread|chocolate'
META={'host':'the man who makes the soap','door':('Door sign: the basement','Basement, meeting tonight. House rules: you do not talk about tonight, shirts on, and if this is your first night you have to eat. Fight Club tonight.'),'show':('A furniture catalogue page, with marker over it','A home and living catalogue page of sofas, a yin and yang coffee table and a paper lamp, with a marker scrawl asking if this is you'),'place':('Support group name sticker place cards with a secret job','Six HELLO my name is stickers with a photo on the front and a secret job on the back'),'game':('Hidden: a word search for two','Race the person next to you to find fourteen words from the house on Paper Street, then soap bars for the food'),'whole':'The Fight Club kit laid out flat: the basement door rules, a furniture catalogue page, name sticker place cards, a word search card and a soap company business card invite','inside':['A basement rules sign for the door','A furniture catalogue page with marker over it','A name sticker and a secret job for each guest','A word search card for every two guests','A business card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
