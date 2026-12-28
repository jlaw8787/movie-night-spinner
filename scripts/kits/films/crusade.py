"""Indiana Jones and the Last Crusade (1989). Indy goes after his father, who vanished hunting the Holy Grail, and the two of them stay one step ahead of the Nazis from Venice to the Canyon of the Crescent Moon.
Showpiece: a page of Henry Jones's grail diary. Door: Professor Jones's office door at Barnett College. Place: a library borrower's card. Game: the stepping stones, spell the word and step only on its letters. Invite: a zeppelin ticket."""
import sys,random;sys.path.insert(0,'.')
from kit import *
SRC="Indiana Jones and the Last Crusade (1989)";KEY='indiana-jones-and-the-last-crusade-1989';PRE='ic'
STILLS={
 'pair':(19,),
 'cliff':(28,),
 'venice':(15,),
 'knight':(27,),
 'diary':(32,),
 'zep':(39,),
 'grails':(43,),
 'grail':(45,),
 'sign':(38,),
 'petra':(29,),
 'bike':(54,),
 'car':(59,),
 'gulls':(40,)
}
CREDIT="Indiana Jones and the Last Crusade (1989), Paramount Pictures and Lucasfilm. Still via TMDB.";SHORT='Last Crusade (1989). Still via TMDB.'
INK=(40,30,22);BROWN=(112,70,36);DBROWN=(62,40,24);RED=(150,40,30);KHAKI=(186,160,108);PARCH=(240,228,196);MANILA=(238,222,180);GOLD=(196,150,60);STONE=(214,204,184);DSTONE=(70,62,52);GREEN=(44,74,54);SKY=(34,52,80)
S=lambda i:f'ic-{i}'
CAST=[dict(n='Indiana Jones',st='pair',crop=(0.1,0.02,0.6,0.92),g=1.0,book='Grail Diary, H. Jones Sr. Taken without asking.',job='You teach archaeology and you hate snakes. Change seats if anyone mentions one. Tell the table, twice, that X never marks the spot.'),
 dict(n='Henry Jones',st='pair',crop=(0.6,0.0,1.0,0.86),g=1.0,book='Grail Diary, H. Jones Sr. Posted to Junior.',job='You call your son Junior and he hates it. Keep notes on dinner in a little book. If asked anything, say you wrote it down so you would not have to remember.'),
 dict(n='Elsa Schneider',st='venice',crop=(0.66,0.04,0.98,0.74),g=1.0,book='Venice library floor plan. Catacombs marked.',job='You are charming and nobody should trust you. Offer to choose a glass for the person on your right. Pick the shiniest one on purpose.'),
 dict(n='Marcus Brody',st='cliff',crop=(0.66,0.28,0.94,0.72),g=1.05,book='A map of his own museum. Still lost.',job='Everyone says you will blend in anywhere. Get lost on the way back from the kitchen. Ask for directions as if you were abroad.'),
 dict(n='Sallah',st='cliff',crop=(0.1,0.3,0.38,0.74),g=1.05,book='A Guide to Iskenderun. Lent to Marcus.',job='You know everyone and you are glad to see them. Greet each guest like an old friend. If anything goes wrong, offer to fetch the horses.'),
 dict(n='The Grail Knight',st='knight',crop=(0.36,0.12,0.72,0.72),g=1.35,book='Choosing Cups. A Beginner\'s Guide.',job='You have guarded one cup for centuries. Watch everyone pick up a glass. Nod gravely at one person and tell them they chose wisely.')]
stock=lambda k:MANILA
NAME=dict(x=380,y=318,w=600,s=104)
GSTOCK=[PARCH,(236,230,212)]
DISH=dict(x=130,y=(958,1046),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1186,w=640,s=104,f='felt',rot=-1,col=[40,30,22],a='m'),host=dict(x=360,y=1430,w=520,s=74),day=dict(x=360,y=1530,w=300,s=74),time=dict(x=790,y=1530,w=170,s=74))
def grail(p,x,y,s=1.,col=GOLD,fill=True):
    """a plain cup, side on: bowl, stem and foot, centred on x, its foot sitting on y"""
    B=[(x-26*s,y-62*s),(x+26*s,y-62*s),(x+20*s,y-38*s),(x+6*s,y-30*s),(x-6*s,y-30*s),(x-20*s,y-38*s)]
    St=(x-5*s,y-31*s,x+5*s,y-10*s);F=[(x-18*s,y),(x+18*s,y),(x+10*s,y-10*s),(x-10*s,y-10*s)]
    if fill and not p.low:p.draw(lambda d:[d.polygon(B,fill=255),d.rectangle(St,fill=255),d.polygon(F,fill=255)],col,1.)
    e=p.on((120,86,30),TONER);w=max(2,int(3*s))
    p.draw(lambda d:[d.line(B+B[:1],fill=255,width=w),d.rectangle(St,outline=255,width=w),d.line(F+F[:1],fill=255,width=w)],e)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (126,84,48),901,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    p.block(120,120,2360,3388,DBROWN,12,1.,0);p.box(150,150,2330,3358,p.on((170,120,70),TONER),6,8)
    p.block(260,260,2220,1720,(214,206,178),6,1.);p.box(260,260,2220,1720,p.on((60,40,24),TONER),14,6)
    p.text(1240,520,'Dr. Henry Jones, Jr.','IMFell',190,p.on((150,110,40),TONER),'ms',1800)
    p.lines([(700,590,1780,590)],p.on((150,110,40),TONER),4)
    p.text(1240,700,'PROFESSOR OF ARCHAEOLOGY','Bevan',84,p.on((150,110,40),TONER),'ms',1800)
    p.photo(S('pair'),(.0,.0,1,1),1320,742,1240,1260,-1.4,1.0,border=22,tapes=((-.9,-1,-28),(.9,-1,28)))
    def note(q):
        q.hand(60,130,'Office hours cancelled.',size=96,col=INK,seed=2,w=1000)
        q.hand(60,260,'Gone to Venice. Then wherever',size=80,col=INK,seed=3,w=1000)
        q.hand(60,370,'Dad is. Leave papers in the box.',size=80,col=INK,seed=4,w=1000)
        q.hand(700,480,'Dr. J.',size=80,col=RED,seed=5,w=300)
    p.slip(1240,2120,1140,560,2,(250,248,238),note,95)
    for i,t in enumerate(('Students: the window is not an exit.','Please knock. The professor may be hiding.')):p.text(1240,2640+i*130,t,'DMSerifDisplay',90,p.on(PARCH,TONER),'ms',2000)
    p.lines([(600,2950,1880,2950)],p.on((170,120,70),TONER),4)
    p.text(1240,3110,'BARNETT COLLEGE. DINNER AND A FILM TONIGHT','Bevan',72,p.on(KHAKI,TONER),'ms',2000)
    p.text(1240,3240,'Indiana Jones and the Last Crusade','IMFell',90,p.on(PARCH,TONER),'ms',2000)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (88,58,36),903,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    p.block(170,120,2330,2860,(58,36,22),26,1.,0)
    def page(q):
        if not q.low:
            r=np.random.default_rng(4)
            for x,y,rr in zip(r.uniform(80,1980,26),r.uniform(80,2560,26),r.uniform(6,26,26)):q.draw(lambda d,x=x,y=y,rr=rr:d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=255),(196,160,110),.18)
        q.draw(lambda d:[d.line((70,y,1980,y),fill=255,width=2) for y in range(260,2560,92)],(196,182,150),.9 if not q.low else .22)
        q.hand(110,150,'H. Jones. Grail notes.',font='NothingYouCouldDo',size=92,col=INK,seed=1,w=1200)
        q.hand(1720,150,'1938',font='NothingYouCouldDo',size=80,col=INK,seed=2,a='r',w=300)
        # the window in the Venice library, drawn as he saw it
        x0,y0=150,330
        q.draw(lambda d:[d.arc((x0,y0,x0+460,y0+460),180,360,fill=255,width=6),d.line((x0,y0+230,x0,y0+880),fill=255,width=6),d.line((x0+460,y0+230,x0+460,y0+880),fill=255,width=6),d.line((x0,y0+880,x0+460,y0+880),fill=255,width=6)],INK)
        q.lines([(x0+230,y0+40,x0+230,y0+880),(x0,y0+500,x0+460,y0+500)],INK,4)
        for i,(t,xx,yy) in enumerate((('III',x0+110,y0+380),('VII',x0+340,y0+380),('X',x0+230,y0+720))):q.hand(xx,yy,t,font='IMFell',size=96,col=INK,seed=10+i,a='m',w=200)
        for i,t in enumerate(('the window in the','library. find these','numbers on the stairs.')):q.hand(x0+520,y0+300+i*100,t,size=70,col=BIRO,seed=20+i,w=640)
        q.hand(x0+520,y0+640,'X marks the spot?',size=76,col=RED,seed=23,w=640,rot=-2)
        q.hand(x0+520,y0+760,'(Junior says never.)',size=66,col=PENCIL,seed=24,w=640)
        # the knight's shield
        sx,sy=1560,420;Sh=[(sx-190,sy),(sx+190,sy),(sx+190,sy+220),(sx,sy+440),(sx-190,sy+220)]
        q.draw(lambda d:d.line(Sh+Sh[:1],fill=255,width=6),INK);q.lines([(sx,sy+30,sx,sy+400),(sx-150,sy+150,sx+150,sy+150)],RED,14)
        q.hand(sx,sy+560,'the knight\'s shield.',size=64,col=BIRO,seed=25,a='m',w=520)
        q.hand(sx,sy+650,'same cross on the tomb.',size=64,col=BIRO,seed=26,a='m',w=520)
        # the cup
        x1,y1=150,1360;q.draw(lambda d:[d.line([(x1,y1),(x1+280,y1),(x1+230,y1+150),(x1+170,y1+190),(x1+110,y1+190),(x1+50,y1+150),(x1,y1)],fill=255,width=6),d.line((x1+140,y1+190,x1+140,y1+330),fill=255,width=6),d.line([(x1+60,y1+390),(x1+220,y1+390),(x1+180,y1+330),(x1+100,y1+330),(x1+60,y1+390)],fill=255,width=6)],INK)
        for i,t in enumerate(('a carpenter\'s cup.','plain. not gold.','not jewelled. it must','not leave the temple.')):q.hand(x1+340,y1+60+i*96,t,size=66,col=BIRO,seed=30+i,w=560)
        # the map with no names, named
        mx,my=1100,1290;q.box(mx,my,mx+840,my+520,PENCIL,3,4)
        q.lines([(mx+40,my+440,mx+840,my+300),(mx+40,my+80,mx+300,my+150),(mx+300,my+150,mx+420,my+60)],PENCIL,3)
        P=[(mx+110,my+380),(mx+230,my+330),(mx+330,my+340),(mx+430,my+270),(mx+540,my+250),(mx+620,my+180),(mx+700,my+150)]
        q.lines([(P[i][0],P[i][1],P[i+1][0]-(P[i+1][0]-P[i][0])*.45,P[i+1][1]-(P[i+1][1]-P[i][1])*.45) for i in range(len(P)-1)],RED,6)
        q.draw(lambda d:[d.ellipse((mx+92,my+362,mx+128,my+398),fill=255)],INK)
        q.draw(lambda d:[d.ellipse((mx+660,my+90,mx+770,my+200),fill=255)],RED,.95 if not q.low else .5)
        if not q.low:q.draw(lambda d:d.ellipse((mx+690,my+80,mx+800,my+190),fill=255),(238,226,192),1.)
        q.hand(mx+60,my+480,'Iskenderun',size=56,col=INK,seed=60,w=360)
        q.hand(mx+470,my+440,'canyon of the',size=52,col=INK,seed=61,w=340);q.hand(mx+470,my+496,'crescent moon',size=52,col=INK,seed=62,w=340);q.lines([(mx+740,my+390,mx+716,my+215)],PENCIL,3)
        q.lines([(70,1910,1980,1910)],PENCIL,2)
        q.hand(110,2010,'Three trials.',font='NothingYouCouldDo',size=84,col=INK,seed=40,w=1200)
        T=['1. The breath of God. Kneel. Only the penitent pass.','2. The word of God. Spell the name, Latin. I, not J!','3. The path of God. Leap from the lion\'s head.']
        for i,t in enumerate(T):q.hand(140,2130+i*120,t,size=70,col=BIRO,seed=41+i,w=1800)
        q.hand(1950,2520,'do not let Junior borrow this',font='NothingYouCouldDo',size=60,col=RED,seed=50,a='r',w=1300,rot=-2)
    p.slip(1250,1490,2050,2620,1.,(238,226,192),page,77)
    if not p.low:p.block(2060,90,2120,700,RED,0,1.)
    p.photo(S('diary'),(.0,.0,1,1),900,506,720,3080,-4,1.0,border=16,tapes=((0,-1,92),))
    p.photo(S('grail'),(.0,.0,1,1),900,506,1760,3100,3,1.0,border=16,tapes=((0,-1,84),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,92,(196,176,130),0,1.)
    p.box(26,26,CW-26,F-26,p.on(BROWN,TONER),3,4)
    p.text(60,72,'BARNETT COLLEGE LIBRARY','Bevan',40,p.on(RED,TONER),'ls',700);p.text(CW-60,72,'BORROWER\'S CARD','CourierPrime-Bold',30,INK,'rs',400)
    p.lines([(40,92,CW-40,92)],p.on(BROWN,TONER),3)
    p.photo(S(c['st']),c['crop'],240,280,196,318,-2.5,c['g'],border=10,credit=False)
    clip=lambda d:[d.rounded_rectangle((150,130,186,250),18,outline=255,width=5),d.rounded_rectangle((160,108,198,226),18,outline=255,width=5)]
    p.draw(clip,p.on((120,120,128),TONER))
    p.draw(lambda d:[d.line((360,y,CW-50,y),fill=255,width=2) for y in(340,420,490)],(150,170,200),.9 if not p.low else .3);p.draw(lambda d:d.line((355,110,355,F-40),fill=255,width=3),(200,90,80),.9 if not p.low else .3)
    p.text(380,156,'CARD NO. '+str(1938+k*7),'CourierPrime-Bold',30,INK,'ls',400)
    p.text(380,402,c['n'].upper(),'CourierPrime-Bold',32,p.on(RED,TONER),'ls',730)
    p.text(380,466,c['book'],'CourierPrime-Regular',28,INK,'ls',740)
    p.stamp(('OVERDUE','DUE BEFORE THE FILM','RETURNED','OVERDUE','DUE BEFORE THE FILM','RETURNED')[k],930,170,-6,38,(RED,BROWN,GREEN)[k%3])
def back(p,k,c):
    p.draw(lambda d:[d.line((40,y,CW-40,y),fill=255,width=2) for y in range(186,F-30,64)],(190,200,214),.9 if not p.low else .2)
    p.text(60,120,'Your quest','IMFell',78,p.on(RED,TONER),'ls',600);p.text(CW-60,112,c['n'],'Bevan',36,INK,'rs',460)
    p.lines([(60,148,CW-60,148)],INK,4)
    job(p,c,60,228,1060,46,'SpecialElite',lead=1.38);p.text(60,512,'Keep it quiet. This is a library.','DMSerifDisplay',32,p.on(RED,TONER),'ls',1060)
sys.path.insert(0,'.')
def paths(G,w):
    R,C=len(G),len(G[0]);out=[]
    def go(r,c,acc):
        if G[r][c]!=w[R-1-r]:return
        acc=acc+[c]
        if r==0:out.append(acc);return
        for d in(-1,0,1):
            if 0<=c+d<C:go(r-1,c+d,acc)
    for c in range(C):go(R-1,c,[])
    return out
def grid(words,seed,C=7):
    """a floor of letter stones where each word has one way across, bottom row to top"""
    R=len(words[0]);r=random.Random(seed)
    while True:
        G=[[None]*C for _ in range(R)];P=[];ok=True
        for w in words:
            for _ in range(200):
                q=[r.randrange(C)]
                for i in range(1,R):q.append(min(C-1,max(0,q[-1]+r.choice((-1,0,1)))))
                if all(G[R-1-i][q[i]] in(None,w[i]) for i in range(R)):break
            else:ok=False;break
            for i in range(R):G[R-1-i][q[i]]=w[i]
        if not ok:continue
        for a in range(R):
            for b in range(C):
                if G[a][b] is None:G[a][b]=r.choice(''.join(words))
        c0=paths(G,words[0])
        if c0:
            c0=c0[0][0]
            for b in(c0-1,c0+1):
                if 0<=b<C:G[R-1][b]='J';break
        if all(len(paths(G,w))==1 for w in words):return G,[paths(G,w)[0] for w in words]
WORDS=[['IEHOVA','KNIGHT','FATHER','BERLIN','VENICE'],['IEHOVA','CASTLE','SALLAH','MARCUS','TEMPLE']]
def card(p,n):
    c1=(RED,GREEN)[n]
    p.block(90,80,1570,330,DSTONE,10,1.)
    p.box(110,100,1550,310,p.on((150,140,120),TONER),3,6)
    p.text(GW/2,222,'THE STEPPING STONES','Bevan',104,p.on(STONE,TONER),'ms',1380)
    p.text(GW/2,282,'STEP ONLY ON THE LETTERS OF THE WORD','BarlowCondensed-Bold',38,p.on(KHAKI,TONER),'ms',1380)
    p.text(90,400,'A RACE FOR TWO. ONE READS, ONE WALKS. FINGERS ONLY','BarlowCondensed-Bold',40,c1,'ls',1480)
    p.para(90,460,'Your partner reads you a word from the list. Start on any stone in the bottom row and climb one row at a time, straight up or one stone to the side, spelling the word. Write the columns you stood on. Wrong stone and you fall through: your partner scores. In the Latin alphabet the first word begins with an I.','DMSerifDisplay',42,1480,INK,1.3)
    p.box(90,830,1570,1090,INK,4,8)
    if not p.low:p.block(94,834,1566,880,(226,214,184),6,1.)
    p.text(130,868,'GRAILS FOR THE FOOD, OUT OF FIVE. CHOOSE WISELY','BarlowCondensed-Bold',36,c1,'ls',1400)
    for i in(0,1):
        for q in range(5):grail(p,960+q*120,DISH['y'][i]+18,.9)
    G,P=grid(WORDS[n],(11,23)[n]);R,C=len(G),len(G[0]);sx,sy,gx,gy=150,118,22,16;X0,Y0=100,1210
    for a in range(R):
        for b in range(C):
            x=X0+b*(sx+gx);y=Y0+a*(sy+gy);j=(a*7+b*3+n)%5
            if not p.low:p.draw(lambda d,x=x,y=y,j=j:d.rounded_rectangle((x+j%3*3,y+j%2*4,x+sx-j%2*4,y+sy-j%3*3),26+j*4,fill=255),STONE,1.)
            p.draw(lambda d,x=x,y=y,j=j:d.rounded_rectangle((x+j%3*3,y+j%2*4,x+sx-j%2*4,y+sy-j%3*3),26+j*4,outline=255,width=4),p.on((140,128,108),TONER))
            p.text(x+sx/2,y+sy/2+30,G[a][b],'Bevan',78,DSTONE,'ms')
    yb=Y0+R*(sy+gy)
    for b in range(C):p.text(X0+b*(sx+gx)+sx/2,yb+50,'ABCDEFG'[b],'BarlowCondensed-Bold',44,c1,'ms')
    p.text(X0,yb+120,'START ON THE BOTTOM ROW. THE GRAIL IS PAST THE TOP ROW.','BarlowCondensed-Bold',34,INK,'ls',1180)
    lx=1330;p.text(lx,Y0+24,'THE WORDS','BarlowCondensed-Bold',38,c1,'ls',240)
    for i,w in enumerate(WORDS[n]):
        y=Y0+90+i*150;p.text(lx,y+20,w,'Bevan',46,INK,'ls',240)
        p.box(lx,y+40,lx+230,y+110,INK,3,6)
    grail(p,lx+115,Y0-20,1.4)
    p.text(90,2220,'First to three clean crossings picks the film.','DMSerifDisplay',40,INK,'ls',1480)
    a='Answers, bottom row up: '+'. '.join(w+' '+''.join('ABCDEFG'[c] for c in q) for w,q in zip(WORDS[n],P))+'.'
    p.text(GW-90,2290,a,'DMSerifDisplay',30,(120,110,100),'la',w=1480,rot=180)
IST=['zep','bike','sign','car','petra','grails'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
SEAT=['cabin 1','cabin 2','cabin 3','cabin 4','cabin 5','cabin 6']
def invite(k):
    p=Page(IW,IH,SKY,920+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    for y in range(160,IH,180):p.draw(lambda d,y=y:d.ellipse((-200+(y*7)%300,y,520+(y*7)%300,y+60),fill=255),(52,72,104),.5)
    p.block(110,110,970,1810,PARCH,10,1.);p.box(134,134,946,1786,RED,6,6);p.box(150,150,930,1770,RED,2,4)
    p.text(540,268,'AIRSHIP PASSAGE','Limelight',84,RED,'ms',740)
    p.text(540,336,'DEPARTS BERLIN. FIRST CLASS. ONE WAY','BarlowCondensed-Bold',38,INK,'ms',740)
    p.photo(S(IST[k]),ICR[k],700,394,540,620,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,940,'Dinner and a film. Passenger:','DMSerifDisplay',46,INK,'ms',740)
    p.lines([(230,1210,850,1210)],INK,2)
    p.text(540,1280,'TRAVELLING AS '+CAST[k]['n'].upper()+'. '+SEAT[k].upper(),'BarlowCondensed-Bold',36,RED,'ms',740)
    for y,s in((1430,'HOST'),(1530,'BOARDING')):p.text(200,y,s,'BarlowCondensed-Bold',32,INK,'ls',150);p.lines([(360,y+16,880,y+16)],INK,2)
    p.lines([(x,1620,x+14,1620) for x in range(140,940,28)],INK,3)
    p.text(540,1700,'Keep this ticket. The steward will ask.','DMSerifDisplay',38,INK,'ms',740)
    p.text(540,1754,'Passengers without one leave by the window.','DMSerifDisplay',34,RED,'ms',740)
    return p
TABLE=(58,40,26);ORDER='chosen|schnitzel|pretzel|cod|lamb|rose'
META={'host':'the one who chose wisely','door':('Door sign: Professor Jones\'s office','Dr. Henry Jones, Jr., Professor of Archaeology, Barnett College: office hours cancelled, gone to Venice, the window is not an exit. Last Crusade tonight.'),'show':('A page of Henry Jones\'s grail diary','A page of Henry Jones\'s grail diary: the library window and its numbers, a plain carpenter\'s cup, and his notes on the three trials'),'place':('Library card place cards with a secret job','Six Barnett College library borrower\'s cards with a photo, an overdue book and a secret quest on the back'),'game':('The stepping stones','Spell the word across a floor of letter stones, straight up or one to the side, without falling through, then grails for the food'),'whole':'The Last Crusade kit laid out flat: Professor Jones\'s office door, a page of the grail diary, library card place cards, a stepping stones card and a zeppelin ticket invite','inside':['Professor Jones\'s office door sign','A page of Henry Jones\'s grail diary','A library card and a secret quest for each guest','A stepping stones card for every two guests','A zeppelin ticket invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
