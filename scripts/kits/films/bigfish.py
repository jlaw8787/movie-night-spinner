"""Big Fish (2003). A son tries to sort fact from fiction in his dying father's tall tales of giants, circuses, witches and a fish nobody could catch.
Showpiece: the circus wages book, where Edward is paid one fact a month. Door: the town with the shoes on the wire. Place: the witch's glass eye. Game: fish story, true story or tall tale, the table votes. Invite: a daffodil seed packet."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Big Fish (2003)";KEY='big-fish-2003';PRE='bf'
STILLS={'edward':(20,),'sandra':(3,),'older':(17,),'amos':(25,),'will':(16,),'circus':(19,),'field':(29,),'flowers':(0,)
}
CREDIT="Big Fish (2003), Columbia Pictures. Still via TMDB.";SHORT='Big Fish (2003). Still via TMDB.'
INK=(32,30,24);GOLD=(226,176,28);RED=(184,40,40);GREEN=(52,84,52);CREAM=(248,242,224);DARK=(40,34,26)
S=lambda i:f'bf-{i}'
DAFF=(250,214,60);LEAF=(70,112,58);LEDG=(240,230,200);WINE=(130,28,34);EYEC=((60,120,130),(110,140,70),(90,100,150),(150,100,40),(70,90,110),(150,50,50))
stock=lambda k:(52,44,60)
NAME=dict(x=740,y=300,w=360,s=104)
FIELDS=dict(guest=dict(x=540,y=1230,w=780,s=128,f='felt',rot=-1,col=[130,28,34],a='m'),host=dict(x=370,y=1480,w=580,s=90,col=[40,70,36]),day=dict(x=370,y=1600,w=320,s=90,col=[40,70,36]),time=dict(x=730,y=1600,w=220,s=90,col=[40,70,36]))
CAST=[dict(n='Edward',st='edward',f=(.48,.26,.5),job='You tell the best stories in town. Tell one about how you got here tonight, and make it bigger than it was.'),
 dict(n='Sandra',st='sandra',f=(.52,.44,.84),job='You love flowers and big gestures. Pick the prettiest thing on the table and give it to someone.'),
 dict(n='Edward, Older',st='older',f=(.3,.32,.6),job='You have told these stories a hundred times. Correct anyone who tells them wrong.'),
 dict(n='Amos',st='amos',f=(.47,.36,.58),job='You run the circus. Announce each course like it is the main act.'),
 dict(n='Will',st='will',f=(.25,.34,.66),job='You only want the facts. Ask whoever tells a story if that really happened.'),
 dict(n='The Circus',st='circus',f=(.54,.46,.92),job='You are a whole crowd of performers. Start a round of applause for the cook.')]
GSTOCK=[CREAM,(244,236,210)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def fish(p,x,y,s=1.):
    """a little fish, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-12*s,x+10*s,y+12*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.polygon([(x+10*s,y),(x+24*s,y-12*s),(x+24*s,y+12*s)],outline=255,width=3),INK,1.)
def card(p,n):
    c1=(RED,GREEN)[n];c2=(GREEN,RED)[n]
    p.text(90,240,'Fish story','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TRUE STORY OR TALL TALE?','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns telling a short story from your life. It can be completely true, or a tall tale you make up on the spot. When you finish, everyone votes true or tall tale at the same time. You score a point for every person you fool. Make the true ones sound unbelievable.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'PEOPLE FOOLED','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Storyteller '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,150,130),2)
    p.text(90,1450,'BEST STORY OF THE NIGHT','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'FISH FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,150,130),2)
        for q in range(5):fish(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest fooled washes up. The fish says hello.','BarlowCondensed-Medium',42,INK,'ls',1480)
def shoe(p,x,y,s,col,flip=1,rot=0):
    """an old lace up shoe, hanging"""
    P=np.array([(0,0),(70,-8),(84,60),(150,92),(210,112),(222,150),(-14,150),(-10,70)],np.float32)*s;P[:,0]*=flip;a=np.radians(rot);R=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]);Q=P@R+(x,y);poly(p,Q,col,1.,6)
    H=np.array([(-16,150),(224,150),(224,168),(-16,168)],np.float32)*s;H[:,0]*=flip;poly(p,H@R+(x,y),(36,28,22),1.,5)
    for i in range(3):l=np.array([(76+i*22,30+i*22),(104+i*24,14+i*28)],np.float32)*s;l[:,0]*=flip;l=l@R+(x,y);p.lines([tuple(l[0])+tuple(l[1])],(240,232,210),int(8*s))
def door(low):
    p=Page(2480,3508,(120,160,90),4801,low,amt=.3);p.CREDIT=CREDIT
    p.bleed(S('field'),(.28,0,.68,1),0,0,2480,3508,1.05)
    lw=p.low;p.low=False;W=[(x,250+150*np.sin(np.pi*x/2480)) for x in range(-20,2520,40)]
    p.draw(lambda d:d.line(W,fill=255,width=16),(40,34,30),1.)
    Y=lambda x:250+150*np.sin(np.pi*x/2480)
    for i,(x,l,c) in enumerate(((240,150,(110,62,34)),(640,260,(60,52,50)),(1840,250,(150,96,50)),(2230,140,(90,40,34)))):
        for j,f in((0,-1),(1,1)):
            xx=x+j*36;p.lines([(xx,Y(x),xx+(f*16),Y(x)+l+j*46)],(236,226,200),7);shoe(p,xx+f*16,Y(x)+l+j*46,1.05,c,f,(8,-10)[j])
    def sign(q):
        q.lines([(0,y,q.W,y) for y in(258,446,606)],q.on((186,168,128)),5);q.box(24,24,q.W-24,q.H-24,q.on(LEAF),10);D=q.on((60,48,32))
        q.text(q.W/2,220,'WELCOME, STRANGER','Rye',170,q.on(WINE),'ms',1700);q.text(q.W/2,400,'SHOES OFF. STAY A WHILE','Rye',130,D,'ms',1650);q.text(q.W/2,560,'Every story told here is true, mostly.','DMSerifDisplay',104,D,'ms',1650);q.text(q.W/2,710,'BIG FISH TONIGHT, WITH DINNER','Rye',100,q.on(LEAF),'ms',1650)
    for x in(560,1920):p.block(x-40,2560,x+40,3400,(116,86,54),0,1.)
    p.low=lw;p.slip(1240,2830,1900,800,-1.2,(236,220,180),sign,5)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else LEDG,4803,low,folds=(1754,),amt=.7);p.CREDIT=CREDIT
    p.block(0,0,2480,54,WINE,0,1.);p.block(0,3454,2480,3508,WINE,0,1.)
    p.text(1240,300,'CIRCUS WAGES BOOK','Rye',200,p.on(WINE),'ms',2200);p.text(1240,400,'AMOS CALLOWAY, RINGMASTER AND KEEPER OF SECRETS','Oswald',64,INK,'ms',2200,wt=600,sp=3)
    p.text(130,540,'WORKER','Oswald',52,INK,'ls',wt=600);p.hand(330,540,'Edward Bloom',size=130,col=BIRO,seed=2,w=800);p.text(1240,540,'RATE','Oswald',52,INK,'ls',wt=600);p.hand(1370,540,'one fact about her, every month',size=118,col=BIRO,seed=3,w=980)
    p.lines([(130,580,2350,580),(130,592,2350,592)],p.on(WINE),4)
    C=(130,470,1330,2350);p.lines([(x,592,x,2140) for x in C],p.on((200,120,110),(150,150,150)),4)
    for x,t in zip(C,('MONTH','WHAT HE DID','WHAT HE WAS PAID')):p.text(x+24,680,t,'Oswald',56,p.on(WINE),'ls',wt=600)
    R=[('one','swept up after the elephants','she likes daffodils'),('two','head in the lion. again','she is going to college'),('three','human cannonball, both ways','she likes music'),('four','did not sleep. nobody noticed','she lives not far from here'),('five','found out about the wolf','her name!! Sandra'),('six','he left. running','PAID IN FULL')]
    for i,(a,b,c) in enumerate(R):
        y=830+i*232;p.lines([(130,y+70,2350,y+70)],(190,176,140),3);p.hand(156,y,a,size=112,col=PENCIL,seed=i,w=290);p.hand(496,y,b,size=112,col=BIRO,seed=i+9,w=800);p.hand(1360,y,c,size=140 if i>3 else 118,col=(170,30,40) if i in(0,4,5) else BIRO,seed=i+20,w=950)
    p.photo(S('flowers'),(.12,0,.84,1),1160,800,770,2780,-2.5,1.0,border=32,tapes=((-.9,-.97,-38),(.9,-.97,38)))
    p.hand(760,3340,'ten thousand daffodils. her favourite',size=112,col=BIRO,a='m',seed=6,w=1160)
    p.photo(S('amos'),(.18,0,.72,1),700,640,1900,2560,3,1.5,border=28,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.hand(1900,3000,'tough boss. good dog',size=112,col=BIRO,a='m',seed=8,w=700)
    p.stamp('ALL TRUE',1900,3190,-6,150,RED);p.hand(1900,3390,'(most of it)',size=110,col=BIRO,a='m',seed=5)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    cx,cy=350,272;al=[(cx+330*np.cos(t),cy+(205 if np.sin(t)>0 else 225)*np.sin(t)*(1-.35*np.cos(t)**2)) for t in np.linspace(0,2*np.pi,80,endpoint=False)]
    poly(p,al,(248,242,226),1.,8,p.on((214,190,130)));E=EYEC[k]
    p.cut_dot(cx,cy,196,E,INK,8)
    if not p.low:p.lines([(cx+162*np.cos(a),cy+162*np.sin(a),cx+190*np.cos(a),cy+190*np.sin(a)) for a in np.linspace(0,6.28,60)],tuple(min(255,int(v*1.6)) for v in E),5)
    p.cut(S(c['st']),face(c['f'],1.),316,316,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.2)
    p.draw(lambda d:[d.line((cx+300*np.cos(a),cy-208*np.sin(a),cx+352*np.cos(a),cy-256*np.sin(a)),fill=255,width=9) for a in np.linspace(.55,2.6,9)],p.on((214,190,130)))
    p.text(930,120,'THE EYE SEES','Rye',50,p.on(DAFF),'ms',420);p.block(710,150,1140,340,CREAM,8,1.);p.box(710,150,1140,340,INK,3,8);p.text(925,416,c['n'],'DMSerifDisplay',62,p.on(CREAM),'ms',430);p.text(925,474,'at dinner, still talking','BarlowCondensed-Medium',44,p.on(CREAM),'ms',430)
    p.text(CW-26,F-20,SHORT,'CourierPrime-Regular',14,p.on(CREAM),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,LEDG,0,1.,0);p.text(60,122,'What the eye saw','Rye',64,p.on(WINE),'ls',660);p.text(1120,122,c['n'],'BarlowCondensed-Bold',46,INK,'rs',360);p.lines([(60,150,1120,150)],p.on(WINE),6);job(p,c,60,192,1060,58,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'A secret, for now. Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(LEAF),'ls',1060)
def daff(p,x,y,r):
    for i in range(6):
        a=i*np.pi/3+.3;p.draw(lambda d,a=a:d.polygon([(x+r*np.cos(a),y+r*np.sin(a))]+[(x+r*.62*np.cos(a+o),y+r*.62*np.sin(a+o)) for o in(.42,)]+[(x,y)]+[(x+r*.62*np.cos(a-.42),y+r*.62*np.sin(a-.42))],fill=255),(252,226,96),1.)
    p.cut_dot(x,y,int(r*.36),(240,150,30),(176,100,20),4)
def invite(k):
    p=Page(IW,IH,(250,240,206),4840+k,amt=.5);p.CREDIT=SHORT
    p.block(0,0,IW,96,LEAF,0,1.);p.draw(lambda d:[d.line((x,48,x+26,48),fill=255,width=5) for x in range(10,IW,48)],WHITE)
    p.block(0,96,IW,350,DAFF,0,1.);p.text(540,230,'DAFFODILS','Rye',150,WINE,'ms',800);p.text(540,315,'TEN THOUSAND, GIVE OR TAKE','Oswald',56,LEAF,'ms',820,wt=600,sp=4)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],1.3),780,600,540,720,0,1.18,border=0);p.box(146,416,934,1024,LEAF,8)
    for x,y,r in((120,1010,92),(1004,1078,74),(92,430,70),(990,430,70)):daff(p,x,y,r)
    p.lines([(130,1262,950,1262)],WINE,4);p.text(540,1350,'Plant yourself at our table','DMSerifDisplay',72,LEAF,'ms',880)
    for y,s in((1480,'HOST'),(1600,'WHEN')):p.text(100,y,s,'Rye',54,WINE,'ls');p.lines([(350,y+22,980,y+22)],LEAF,4)
    p.block(0,1690,IW,IH,LEAF,0,1.);p.text(540,1780,'BIG FISH, AFTER DINNER','Rye',64,DAFF,'ms',900);p.text(540,1855,'Water with lemonade. Believe everything.','BarlowCondensed-Medium',50,WHITE,'ms',900);return p
TABLE=(48,40,28);ORDER="egg sandwiches|caramel popcorn|boiled peanuts|baked fish|leg of lamb|lemon cake|cherry soda"
META={'host':'the ringmaster of a travelling circus','door':('Door sign: shoes off, stay a while','Edward in the daffodils from the film, with old shoes hanging from a wire and a painted welcome sign.'),'show':('The circus wages book','Six months in the circus wages book, where Edward works for one fact about the girl at a time, with the daffodil field and the ringmaster taped in'),'place':('Glass eye place cards',"Six cards with the photo inside the witch's glass eye, and what the eye saw on the back"),'game':('Fish story','Tell a short story from your life, true or made up, and score a point for everyone you fool, then fish for the food'),'whole':'The Big Fish kit laid out flat: a shoes off door sign, the circus wages book, glass eye place cards, a fish story game card and a seed packet invite','inside':['A shoes off, stay a while sign for the door','The circus wages book, paid in facts','A glass eye and a storytelling part for each guest','A fish story card for the table',"A packet of daffodils for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
