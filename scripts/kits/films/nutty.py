"""The Nutty Professor (1996). A kind, clumsy chemistry professor invents a formula that turns him into a loud, slick alter ego.
Showpiece: the cylinder of formula, with what each line on the side does to you. Door: hamsters loose on campus. Place: a dinner plate at the Klumps'. Game: family dinner. Invite: a table at The Scream."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Nutty Professor (1996)";KEY='the-nutty-professor-1996';PRE='nty'
STILLS={'sherman':(16,),'papa':(3,),'mama':(12,),'granny':(14,),'buddy':(27,),'carla':(6,),'lab':(4,),'shout':(8,)
}
CREDIT="The Nutty Professor (1996), Universal Pictures. Still via TMDB.";SHORT='The Nutty Professor (1996). Still via TMDB.'
INK=(30,30,34);CHALK=(236,238,230);BOARD=(38,62,52);MAROON=(120,30,40);GOLD=(212,170,60);PAPER=(248,246,238)
S=lambda i:f'nty-{i}'
CAST=[dict(n='Sherman',st='sherman',f=(.46,.37,.72),g=1.12,job='You are the kindest person at the table. Thank the cook out loud, twice.'),
 dict(n='Papa Klump',st='papa',f=(.56,.29,.56),job='You have opinions about everything. Share one about the gravy.'),
 dict(n='Mama Klump',st='mama',f=(.26,.24,.48),job='You keep the family together. Stop any argument with a kind word.'),
 dict(n='Granny Klump',st='granny',f=(.52,.27,.54),job='You say what everyone is thinking. Give the cook a cheeky compliment.'),
 dict(n='Buddy Love',st='buddy',f=(.35,.36,.66),job='You are very sure of yourself. Tell everyone how great your choice of film is.'),
 dict(n='Carla',st='carla',f=(.25,.4,.62),g=1.12,job='You see the best in people. Point out one nice thing about each person here.')]
OAK=(150,98,58)
stock=lambda k:OAK
NAME=dict(x=640,y=330,w=400,s=116)
GSTOCK=[PAPER,(240,238,228)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1284,w=640,s=108,f='felt',rot=-1,col=[30,30,34],a='m'),host=dict(x=400,y=1448,w=470,s=92,col=[26,48,142]),day=dict(x=400,y=1560,w=300,s=92,col=[26,48,142]),time=dict(x=730,y=1560,w=150,s=92,col=[26,48,142]))
def flask(p,x,y,s=1.,col=INK):
    p.draw(lambda d:d.polygon([(x-6*s,y-22*s),(x+6*s,y-22*s),(x+6*s,y-8*s),(x+20*s,y+18*s),(x-20*s,y+18*s),(x-6*s,y-8*s)],outline=255,width=3),col,1.)
def paw(p,x,y,s,a,col):
    """one tiny hamster foot"""
    c,q=np.cos(a),np.sin(a);f=lambda u,v:(x+s*(u*c-v*q),y+s*(u*q+v*c))
    B=[(0,3,5.5,4.6)]+[(u,v,2.1,2.6) for u,v in((-6.4,-2.4),(-2.4,-5.6),(2.4,-5.6),(6.4,-2.4))]
    p.draw(lambda d:[d.polygon([f(u+rx*np.cos(t),v+ry*np.sin(t)) for t in np.linspace(0,6.2,16)],fill=255) for u,v,rx,ry in B],col,.9)
def trail(p,P,s,col,step=None):
    Q=np.array(curve(P,24));d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];step=step or s*13
    for i,t in enumerate(np.arange(0,d[-1],step)):
        x,y=np.interp(t,d,Q[:,0]),np.interp(t,d,Q[:,1]);x2,y2=np.interp(t+10,d,Q[:,0]),np.interp(t+10,d,Q[:,1]);a=np.arctan2(y2-y,x2-x);o=(s*7)*(1 if i%2 else -1);paw(p,x-o*np.sin(a),y+o*np.cos(a),s,a+np.pi/2,col)
def door(low):
    Y=(250,200,40);p=Page(2480,3508,(250,250,250) if low else Y,7401,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    for y in(0,3348):
        if low:p.box(0,y,2480,y+160,TONER,6)
        p.draw(lambda d:hazard(d,0,y,2480,y+160,110),p.on((24,24,26)),1.)
    brown=(110,64,30)
    for P in([(-60,700),(500,560),(1100,360),(1700,420),(2560,240)],[(-60,2760),(120,2480),(90,2050),(120,1500),(90,1000),(110,700)],[(2560,2980),(2370,2600),(2380,2000),(2360,1500),(2380,900),(2560,640)],[(-40,3130),(700,3040),(1400,3080),(2540,3020)]):trail(p,P,7.5,p.on(brown),92)
    wipe(p,230,760,2250,2390);p.photo(S('lab'),(0,0,1,1),1840,1035,1240,1890,-1.4,1.14,border=40,tapes=((-.94,-.93,34),(.94,-.93,-34)))
    if not low:p.block(300,800,2180,1250,Y,20,1.)
    wipe(p,300,800,2180,1250)
    p.text(1240,1060,'HAMSTERS','BowlbyOne',340,p.on((24,24,26)),'ms',1900);p.text(1240,1230,'LOOSE ON CAMPUS','Oswald',170,p.on((170,26,30)),'ms',1700,wt=700)
    wipe(p,300,2480,2180,2930)
    if not low:p.block(300,2490,2180,2920,Y,20,1.)
    for i,t in enumerate(('Check your shoes. Check your coffee.','Shut the door behind you, quickly.','Do not blame the professor. He feels bad already.')):p.text(1240,2610+i*130,t,'Oswald',104,INK,'ms',1900,wt=500)
    p.text(1240,3290,'THE NUTTY PROFESSOR TONIGHT, WITH DINNER','BowlbyOne',80,p.on((24,24,26)),'ms',2000)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (30,40,58),7403,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    x0,x1=900,1580;cx=1240;top,bot=520,3160;fill=900
    if not low:
        p.draw(lambda d:d.ellipse((cx-900,1100,cx+900,3300),fill=255),(50,170,120),.34,230)
        yy,xx=np.mgrid[3160:3508,0:2480].astype(np.float32);p.block(0,3160,2480,3508,(52,44,40),0,1.);tone(p,(1+.06*streak(348,2480,4,4,40,False)).astype(np.float32),0,3160)
        p.draw(lambda d:d.ellipse((cx-560,3190,cx+560,3330),fill=255),(50,190,130),.35,40)
    p.text(1240,210,'The formula','Graduate',230,p.on((240,240,230)),'ms',1900);p.text(1240,330,'DRINK TO THE LINE. NOT PAST THE LINE','Oswald',88,p.on((120,230,170)),'ms',1900,wt=600)
    # the glass
    gl=p.on((214,232,236))
    if not low:
        h=bot-fill;yy,xx=np.mgrid[0:h,0:x1-x0].astype(np.float32);u=xx/(x1-x0);v=yy/h;B=np.array((60,206,140),np.float32)*(1-v)[...,None]+np.array((30,120,170),np.float32)*v[...,None];I=B*(1.18-1.0*np.abs(u-.45)**1.6*1.5)[...,None]*(1+.03*noise(h,x1-x0,180,3))[...,None];a=np.ones((h,x1-x0),np.float32);p.C[fill:bot,x0:x1]=np.clip(I[...,::-1],0,255)
        r=np.random.default_rng(5)
        for _ in range(130):
            x,y,z=r.uniform(x0+40,x1-40),r.uniform(fill+60,bot-20),r.uniform(5,26);p.draw(lambda d:d.ellipse((x-z,y-z,x+z,y+z),outline=255,width=3),(210,255,230),.75,1.2)
            if z>12:p.draw(lambda d:d.ellipse((x-z*.5,y-z*.5,x-z*.1,y-z*.1),fill=255),(255,255,255),.8,1.5)
        p.draw(lambda d:d.ellipse((x0,fill-58,x1,fill+58),fill=255),(150,246,196),1.,1.5)
        p.draw(lambda d:d.rectangle((x0+46,top+60,x0+84,bot-50),fill=255),(255,255,255),.30,8);p.draw(lambda d:d.rectangle((x1-70,top+60,x1-50,bot-50),fill=255),(255,255,255),.2,6)
    else:p.draw(lambda d:d.ellipse((x0,fill-58,x1,fill+58),outline=255,width=6),TONER)
    p.draw(lambda d:(d.line((x0,top,x0,bot),fill=255,width=16),d.line((x1,top,x1,bot),fill=255,width=16),d.ellipse((x0-30,top-70,x1+30,top+70),outline=255,width=16),d.arc((x0,bot-58,x1,bot+58),0,180,fill=255,width=16)),gl,1.)
    B0=[(x0-170,bot+110),(x0-120,bot+20),(x1+120,bot+20),(x1+170,bot+110)];p.draw(lambda d:d.ellipse((x0-190,bot+10,x1+190,bot+170),outline=255,width=16),gl,1.)
    wt=p.on((250,252,248));Y=(2900,2520,2140,1760,1380,1020)
    for i in range(61):
        y=2900-i*(2900-1020)/50
        if y<700:break
        L=170 if i%10==0 else 110 if i%5==0 else 70;p.lines([(x1-20-L,y,x1-20,y)],wt,9 if i%10==0 else 5)
    for i,y in enumerate(Y):p.text(x1-215,y,str((i+1)*50),'Graduate',76,wt,'rm',200)
    p.text(x1-215,760,'ML','Graduate',60,wt,'rm',160)
    c1=p.on((255,236,120))
    N=((1,'R','trousers','feel loose'),(2,'L','can see','own shoes'),(3,'R','buys a sports car','on the college account'),(4,'L','sings at the piano.','nobody asked'),(5,'R','full Buddy.','hide the spandex'))
    for i,s,a,b in N:
        y=Y[i];X=430 if s=='L' else 2040
        for j,t in enumerate((a,b)):p.hand(X,y-16+j*100,t,'Schoolbell',88,c1,-2,i*3+j,680 if s=='L' else 740,'m',bold=2)
        sketch(p,[(x0-60,y+6),(x0-150,y+30)] if s=='L' else [(x1+40,y),(x1+100,y-6)],c1,7,i)
    p.photo(S('sherman'),face((.44,.42,.8),600/640),600,640,440,3090-60,-3,1.14,border=24);p.hand(440,3462,'BEFORE','Schoolbell',110,c1,-2,31,None,'m',bold=3)
    p.photo(S('buddy'),face((.36,.44,.84),600/640),600,640,430,790,3,1.1,border=24);p.hand(440,1230,'AFTER','Schoolbell',110,c1,-2,32,None,'m',bold=3)
    p.photo(S('shout'),face((.6,.4,.8),600/560),600,560,2050,2990,2.5,1.05,border=24);p.hand(2050,3400,'HALFWAY','Schoolbell',110,c1,-2,33,None,'m',bold=3)
    p.text(1240,3425,'WEARS OFF','Oswald',72,p.on((240,240,230)),'ms',700,wt=600);p.text(1240,3490,'WITHOUT WARNING','Oswald',52,p.on((120,230,170)),'ms',700,wt=600)
    p.text(2060,690,'The Nutty Professor,','Graduate',60,p.on((240,240,230)),'ms',680);p.text(2060,770,'with dinner','Graduate',60,p.on((240,240,230)),'ms',680)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F);wood(p,0,0,CW,F,OAK,3,False,k+3,.06)
    x,y,r=280,272,250;CH=((60,90,160),(170,40,60),(50,120,80))[k%3]
    if not p.low:p.draw(lambda d:d.ellipse((x-r+8,y-r+16,x+r+18,y+r+26),fill=255),(40,20,8),.6,14);P=ring(x,y,r,n=90);poly(p,P,(250,248,240),1.);puff(p,P,.18,0)
    else:p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=6),TONER)
    for i in range(18):                                 # painted round the rim
        a=i*np.pi/9;u,v=x+(r-28)*np.cos(a),y+(r-28)*np.sin(a)
        if i%3==0:
            for q in range(5):b=q*1.2566+a;p.draw(lambda d:d.ellipse((u+9*np.cos(b)-7,v+9*np.sin(b)-7,u+9*np.cos(b)+7,v+9*np.sin(b)+7),fill=255),p.on(CH),.95)
            p.draw(lambda d:d.ellipse((u-5,v-5,u+5,v+5),fill=255),p.on((240,190,60)),1.)
        else:p.draw(lambda d:d.ellipse((u-6,v-6,u+6,v+6),fill=255),p.on((90,140,80)),.95)
    p.draw(lambda d:d.ellipse((x-206,y-206,x+206,y+206),outline=255,width=5),p.on(CH))
    p.cut(S(c['st']),crop(c,1),390,390,x,y,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06))
    # the napkin
    N=[(590,60),(1120,44),(1136,500),(604,512)]
    if not p.low:p.draw(lambda d:d.polygon([(a+9,b+12) for a,b in N],fill=255),(40,20,8),.5,9)
    wipe(p,590,44,1136,512);poly(p,N,(248,244,234),1.,6)
    if not p.low:m,a,b=inside(p,N,1);h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];tone(p,(1+.03*m*np.sin(xx*.8)*np.sin(yy*.8)-.06*m*np.exp(-((xx-w/2)/7)**2)).astype(np.float32),a,b)
    path(p,[(610,82),(1104,67),(1118,480),(622,491),(610,82)],p.on(CH),5,22)
    p.text(864,160,c['n'].upper(),'Graduate',50,p.on(CH),'ms',440);p.text(864,440,'FULL PLATES ONLY','Oswald',40,INK,'ms',440,wt=600)
    p.text(590,F-8,SHORT,'CourierPrime-Regular',12,p.on((246,220,180)),'ls')
def back(p,k,c):
    p.block(0,0,CW,F,(250,246,236),0,1.,0);p.block(0,0,CW,118,MAROON,0,1.,5);p.text(60,84,'Family secret','Graduate',60,p.on(GOLD),'ls',680);p.text(CW-60,80,c['n'],'Oswald',46,p.on(PAPER),'rs',380,wt=600);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,504,'Not a word to the rest of the family.','Graduate',42,p.on(MAROON),'ls',1060)
def card(p,n):
    c1=(MAROON,BOARD)[n];c2=(BOARD,MAROON)[n]
    p.text(90,240,'Family dinner','Graduate',130,c1,'ls',1480)
    p.text(90,360,'PLAY A GUEST. THE TABLE GUESSES WHO','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a dinner guest from the list in secret and act like them at the table for a minute: how they sit, talk, eat and pass the salt. The first person to guess who you are scores, and so do you. Nobody gets it and nobody scores.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['The uncle who tells the same story every year','A food critic','A toddler who will not eat peas','A very proud grandma','Someone on a first day at work','A bodybuilder who loves dessert']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'FLASKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,150,150),2)
        for q in range(5):flask(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the washing up. With safety goggles.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,(24,14,40),7440+k,amt=.3);p.CREDIT=SHORT;c=CAST[k];r=np.random.default_rng(k+8)
    C=((180,70,220),(60,190,210),(230,80,160),(110,90,230))                  # a glitter curtain
    for q,col in enumerate(C):
        xs=r.uniform(0,IW,46);L=[]
        for x in xs:
            y=r.uniform(-60,0)
            while y<IH:h=r.uniform(14,90);L.append((x+r.normal(0,1.6),y,x+r.normal(0,1.6),y+h));y+=h+r.uniform(10,60)
        p.draw(lambda d:[d.line(l,fill=int(r.uniform(90,255)),width=5) for l in L],col,.9,1.3)
    p.draw(lambda d:d.ellipse((60,40,1020,460),fill=255),(24,14,40),.8,60)
    for o,w in((.55,30),(.9,10)):p.text(540,290,'The Scream','Pacifico',210,(255,60,110),'ms',940,op=o) if w==10 else p.draw(lambda d:d.text((540,290),'The Scream',font=ft('Pacifico',shrink('The Scream','Pacifico',210,940)),fill=255,anchor='ms'),(255,40,100),.9,26)
    p.text(540,290,'The Scream','Pacifico',210,(255,214,226),'ms',940,op=.95);p.text(540,400,'COMEDY. DINNER. NO HECKLING SHERMAN','Oswald',46,(140,240,240),'ms',900,wt=600)
    def tk(q):
        q.box(22,22,q.W-22,q.H-22,MAROON,5);q.text(q.W//2,104,'RESERVED FOR','Graduate',56,MAROON,'ms',700);q.lines([(80,250,q.W-80,250)],INK,3)
        for y,s in((388,'HOST'),(500,'SHOW')):q.text(60,y,s,'Oswald',46,MAROON,'ls',200,wt=600);q.lines([(240,y+26,q.W-60,y+26)],INK,3)
        q.text(q.W//2,612,'The Nutty Professor, with dinner','BarlowCondensed-Medium',52,INK,'ms',700);q.text(q.W//2,682,'Front table. Sit there if you are brave','BarlowCondensed-Medium',46,MAROON,'ms',700)
    p.slip(540,1440,860,760,0,(250,246,236),tk,7450+k)
    p.photo(S(c['st']),crop(c,760/540,True),760,540,540,756,(1.5,-1.5,1,-1,1.5,-1)[k],c.get('g',1.06),border=20)
    return p
TABLE=(38,62,52);ORDER="crab cakes|cornbread|fried chicken|T-bone|sundaes|lemonade"
META={'host':'a kind chemistry professor at a small college','door':('Door sign: hamsters loose','A yellow campus warning with a still of the professor in his lab, and tiny paw prints going everywhere'),'show':('The formula','A tall glass cylinder of glowing green formula, with what each line does to you and stills of before, halfway and after'),'place':("Klump dinner plate place cards","Six painted dinner plates with the photo in the middle and the name on a napkin"),'game':('Family dinner','Act like a secret dinner guest until someone guesses who, then flasks for the food'),'whole':"The Nutty Professor kit laid out flat: a hamsters loose door sign, the cylinder of formula, dinner plate place cards, a family dinner game card and a table at The Scream",'inside':['A hamster warning for the door','The cylinder of formula','A dinner plate and a secret for each guest','A family dinner card for the table',"A table at The Scream for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
