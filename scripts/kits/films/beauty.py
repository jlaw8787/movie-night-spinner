"""Beauty and the Beast (1991). A bookish young woman is held in an enchanted castle and sees past the Beast to the man inside, helped by a staff of talking household objects.
Showpiece: the rose, set in a stained glass window with the petals left to fall. Door: clawed wallpaper and a dinner order. Place: a china cup with a chip in it. Game: what am I?, the table asks yes or no questions to find out which household object you are. Invite: a leather storybook."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Beauty and the Beast (1991)";KEY='beauty-and-the-beast-1991';PRE='bb'
STILLS={'belle':(39,),'beast':(52,),'lumiere':(44,),'cogsworth':(11,),'potts':(36,),'gaston':(42,),'rose':(46,),'table':(53,)
}
CREDIT="Beauty and the Beast (1991), Walt Disney Pictures. Still via TMDB.";SHORT='Beauty and the Beast (1991). Still via TMDB.'
INK=(30,22,40);GOLD=(222,170,50);ROSE=(196,40,60);NAVY=(30,40,96);CREAM=(248,242,228);DARK=(24,22,52)
S=lambda i:f'bb-{i}'
WALL=(34,40,92);WALL2=(48,56,116);LEAD=(30,28,34);PARCH=(246,234,204);LEATH=(28,58,110);GILT=(230,190,96);WINE=(120,24,44);DGOLD=(150,104,24)
JEWEL=((156,30,54),(214,150,40),(34,96,130),(76,50,130),(40,118,84),(196,84,60),(110,150,190),(150,60,120))
stock=lambda k:((214,224,236),(232,212,216),(238,226,190),(214,230,214),(226,214,234),(238,218,200))[k]
NAME=dict(x=620,y=270,w=470,s=116)
FIELDS=dict(guest=dict(x=540,y=560,w=720,s=136,f='felt',rot=-1,col=[240,206,120],a='m'),host=dict(x=420,y=1430,w=500,s=96,col=[240,214,140]),day=dict(x=420,y=1546,w=300,s=96,col=[240,214,140]),time=dict(x=740,y=1546,w=190,s=96,col=[240,214,140]))
CAST=[dict(n='Belle',st='belle',f=(.42,.42,.76),job='You love a good story. Recommend a book or film to every person at the table.'),
 dict(n='The Beast',st='beast',f=(.64,.37,.74),fi=(.64,.37,.74),g=1.1,job='You are grumpy at first but soft inside. Start dinner gruff and end it as the nicest person here.'),
 dict(n='Lumiere',st='lumiere',f=(.62,.32,.6),fi=(.6,.3,.58),job='You are a charming host. Present every dish with a big flourish.'),
 dict(n='Cogsworth',st='cogsworth',f=(.67,.43,.42),fi=(.71,.45,.4),g=1.1,job='You keep everything on time. Announce when each course is ready, to the minute.'),
 dict(n='Mrs Potts',st='potts',f=(.56,.38,.7),job='You look after everyone. Offer tea, or a top up, to anyone who looks tired.'),
 dict(n='Gaston',st='gaston',f=(.68,.28,.54),g=1.1,job='You think you are the best at everything. Challenge someone to eat their dessert faster than you.')]
GSTOCK=[CREAM,(238,232,220)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def rose(p,x,y,s=1.):
    """a little rose, for scores"""
    p.draw(lambda d:d.ellipse((x-13*s,y-26*s,x+13*s,y),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-7*s,y-20*s,x+7*s,y-6*s),200,520,fill=255,width=2),INK,1.)
    p.lines([(x,y,x,y+28*s),(x,y+14*s,x+12*s,y+8*s),(x,y+18*s,x-10*s,y+12*s)],INK,3)
THINGS=['A teapot','A clock','A candlestick','A wardrobe','A feather duster','A footstool','A mirror','A piano','A hairbrush','A fork']
def card(p,n):
    c1=(NAVY,ROSE)[n];c2=(ROSE,NAVY)[n]
    p.text(90,240,'What am I?','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'EVERYONE IN THE CASTLE IS SOMETHING','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Secretly pick a household object, like the ideas below. The table asks you yes or no questions to work out what you are. Answer in character. The first person to guess it scores a point, and so do you. Nobody gets it in twenty questions, and you score two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'OBJECT IDEAS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(THINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'ROSES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,156,170),2)
        for q in range(5):rose(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the washing up, by hand.','BarlowCondensed-Medium',42,INK,'ls',1480)
def damask(p,x0,y0,x1,y1,s,col):
    def f(d):
        for j,y in enumerate(np.arange(y0,y1+s,s*.8)):
            for x in np.arange(x0+(s/2 if j%2 else 0),x1+s,s):
                for a,b in((0,-.30),(0,.30)):d.ellipse((x-s*.07,y+b*s-s*.13,x+s*.07,y+b*s+s*.13),fill=255)
                for q in(-1,1):
                    d.ellipse((x+q*s*.17-s*.12,y-s*.06,x+q*s*.17+s*.12,y+s*.06),fill=255);d.arc((x+q*s*.16-s*.12,y-s*.34,x+q*s*.16+s*.12,y-s*.06),0,360,fill=255,width=int(s*.035));d.arc((x+q*s*.16-s*.12,y+s*.06,x+q*s*.16+s*.12,y+s*.34),0,360,fill=255,width=int(s*.035))
                d.ellipse((x-s*.05,y-s*.05,x+s*.05,y+s*.05),fill=255)
    if not p.low:p.draw(f,col,.75)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else WALL,4801,low,amt=.8);p.CREDIT=CREDIT;damask(p,0,0,2480,2900,330,WALL2);G=p.on(GILT)
    r=np.random.default_rng(3)
    for i,(x,l) in enumerate(((560,1000),(860,1180),(1160,1200),(1460,1040))):       # four claws through the wallpaper
        t=np.linspace(0,1,40);X=x+700*t+18*np.sin(t*9+i)+r.normal(0,5,40);Y=1450+l*t+r.normal(0,6,40);w=46*np.sin(np.pi*np.clip(t,.01,.99))**.7+r.normal(0,4,40)
        poly(p,list(zip(X-w-12,Y))+list(zip((X+w+12)[::-1],Y[::-1])),(210,200,180) if not low else WHITE,1.,4);poly(p,list(zip(X-w,Y))+list(zip((X+w)[::-1],Y[::-1])),(20,18,26) if not low else (210,210,210),1.,4)
    p.block(240,170,2240,1410,GILT,14,1.,12);p.block(290,220,2190,1360,DGOLD,8,1.,6);p.block(320,250,2160,1330,(240,206,120),4,1.,4)
    if not low:
        for x in(265,2215):p.draw(lambda d,x=x:[d.ellipse((x-14,y-14,x+14,y+14),fill=255) for y in range(210,1400,58)],(250,224,150),.9)
    p.bleed(S('table'),(0,.02,1,.98),350,280,1780,1020,1.2)
    def note(q):
        q.box(40,40,q.W-40,q.H-40,q.on(DGOLD),8);q.box(58,58,q.W-58,q.H-58,q.on(DGOLD),3);C=q.on(WINE)
        q.text(q.W/2,250,'"You will join me','PlayfairSC-Black',190,C,'ms',1700);q.text(q.W/2,450,'for dinner!','PlayfairSC-Black',230,C,'ms',1700);q.text(q.W/2,630,"That's not a request!\"",'PlayfairSC-Black',140,C,'ms',1700)
        q.lines([(500,690,q.W-500,690)],q.on(DGOLD),5);q.hand(q.W/2,810,'he means please. we are working on it','NothingYouCouldDo',92,(30,40,96),a='m',seed=3,w=1640);q.hand(q.W/2,920,'the kitchen staff','NothingYouCouldDo',84,(30,40,96),a='m',seed=4,w=1000)
    p.slip(1240,2570,1960,1010,1.3,PARCH,note,8)
    wipe(p,0,3130,2480,3508);p.block(0,3130,2480,3508,WINE,0,1.);p.lines([(0,3156,2480,3156)],G,7);p.text(1240,3360,'BEAUTY AND THE BEAST TONIGHT, WITH DINNER','PlayfairSC-Black',116,G,'ms',2260)
    return p.out('door-black' if low else 'door')
def petal(p,cx,cy,s,rot,k):
    """a fallen rose petal: narrow at the foot, a wavy lip, veins running up it"""
    r=np.random.default_rng(k+4);a=np.radians(rot);R=lambda P:[(cx+s*(u*np.cos(a)-v*np.sin(a)),cy+s*(u*np.sin(a)+v*np.cos(a))) for u,v in P];th=np.radians(np.linspace(-44,44,70));f=r.uniform(0,6)
    rad=1.72+.07*np.sin(th*7+f)+.04*np.sin(th*13+f*2)-.10*np.abs(th)**2;L=[(q*np.sin(t),.95-q*np.cos(t)) for q,t in zip(rad,th)];t=np.linspace(0,1,24)[1:-1];Q=lambda e,sg:[(e[0]*(1-(1-v)**1.0)*1.0+sg*.20*np.sin(np.pi*v)*1.0,.95+(e[1]-.95)*v) for v in t]
    P=blur(np.array([(0,.97)]+Q(L[0],-1)+L+Q(L[-1],1)[::-1]+[(0,.97)],np.float32)[:,None,:].copy(),1.2)[:,0]
    poly(p,R(P),(178,24,50) if not p.low else WHITE,1.,7,(108,12,32))
    if not p.low:
        lip=[(q*.93*np.sin(t),.95-q*.93*np.cos(t)) for q,t in zip(rad,th)];p.draw(lambda d:d.polygon(R(L+lip[::-1]),fill=255),(226,84,108),.75,5)
        p.draw(lambda d:d.ellipse((cx-s*.55,cy-s*.7,cx+s*.45,cy+s*.35),fill=255),(214,52,80),.45,38)
        for t in np.radians((-34,-21,-8,7,20,33)):p.draw(lambda d,t=t:d.line(R([(q*np.sin(t*(.55+.45*q/1.6)),.95-q*np.cos(t*(.55+.45*q/1.6))) for q in np.linspace(.12,1.5,14)]),fill=255,width=4),(130,12,36),.5,1.6)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else LEAD,4803,low,amt=.6);p.CREDIT=CREDIT;r=np.random.default_rng(11);LC=(24,22,28);cx,cy=1240,1330
    def pane(P,c,wd=16):
        if not low:
            v=r.uniform(.82,1.16);p.draw(lambda d:d.polygon([tuple(q) for q in P],fill=255),tuple(int(min(255,q*v)) for q in c),1.);x0,y0=np.min(P,0);x1,y1=np.max(P,0);w=int(max(20,x1-x0));h=int(max(20,y1-y0));m=Image.new('L',(w,h),0);ImageDraw.Draw(m).polygon([(a-x0,b-y0) for a,b in P],fill=255);n=np.clip(noise(h,w,70,int(x0+y0)%900)*.5+.25*noise(h,w,16,int(x0)%700),0,1);p.paint(np.asarray(m,np.float32)/255*n,(255,250,235),.26,x0,y0,False)
        p.draw(lambda d:d.line([tuple(q) for q in P]+[tuple(P[0])],fill=255,width=wd if not low else 6,joint='curve'),LC)
    n=20;box=(70,70,2410,2350);A=np.linspace(0,2*np.pi,n+1)+.08
    def edge(a):
        c,s=np.cos(a),np.sin(a);k=min(((box[2]-cx)/c if c>0 else (box[0]-cx)/c) if abs(c)>1e-6 else 9e9,((box[3]-cy)/s if s>0 else (box[1]-cy)/s) if abs(s)>1e-6 else 9e9);return (cx+k*c,cy+k*s)
    R1=lambda a:(cx+560*np.cos(a),cy+800*np.sin(a));R2=lambda a:(cx+(720+60*np.sin(3*a))*np.cos(a),cy+(960+40*np.cos(4*a))*np.sin(a))
    cor=[(box[0],box[1]),(box[2],box[1]),(box[2],box[3]),(box[0],box[3])]
    for i in range(n):
        a,b=A[i],A[i+1];m=(a+b)/2;pane([R1(a),R1(m),R1(b),R2(b),R2(m),R2(a)],((214,150,40),(156,30,54))[i%2]);E=[edge(a),edge(b)]
        for q in cor:
            t=np.arctan2(q[1]-cy,q[0]-cx)%(2*np.pi)
            if a%(2*np.pi)<t<b%(2*np.pi) or (b>2*np.pi and (t<b-2*np.pi or t>a)):E.insert(1,q)
        f=lambda P,k:tuple(np.array(P[0])*(1-k)+np.array(P[1])*k)
        M=[f((R2(a),edge(a)),.52),f((R2(b),edge(b)),.45)];pane([R2(a),R2(m),R2(b),M[1],M[0]],JEWEL[(i*3+2)%8]);pane([M[0],M[1]]+E[::-1],JEWEL[(i*5+3)%8])
    p.cut(S('rose'),(.33,.03,.67,.97),1120,1600,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.45,1.0);p.draw(lambda d:d.ellipse((cx-566,cy-806,cx+566,cy+806),outline=255,width=22 if not low else 8),LC)
    p.text(cx,cy+720,SHORT,'CourierPrime-Regular',20,(230,220,236),'ms') if not low else p.text(cx,cy+716,SHORT,'CourierPrime-Regular',20,INK,'ms')
    p.box(56,56,2424,2364,LC if low else GILT,14)
    p.block(56,2400,2424,3452,PARCH,10,1.,8);p.box(84,2428,2396,3424,p.on(DGOLD),5)
    p.text(1240,2590,'Petals left before dessert','PlayfairSC-Black',140,p.on(WINE),'ms',2080);p.text(1240,2690,'Cross one off every time. When the last one falls, the Beast does the dishes.','DMSerifDisplay',66,INK,'ms',2080)
    for i,t in enumerate(('an elbow on the table','a book spoiled','a rude word','a phone out','a flex, unasked','going in the West Wing')):
        x=290+i*380;petal(p,x,2935,152,(-16,12,-8,14,-12,10)[i],i);p.text(x,2955,str(6-i),'PlayfairSC-Black',130,p.on((250,214,214)),'ms')
        for j,l in enumerate(wrap(t,'BarlowCondensed-Bold',62,340)):p.text(x,3200+j*70,l,'BarlowCondensed-Bold',62,INK,'ms',350)
    p.text(1240,3390,'Look. Do not touch.','DMSerifDisplay',64,p.on(DGOLD),'ms',1200)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    E=((50,80,150),(160,40,60),(190,130,30),(50,120,90),(110,70,150),(190,80,40))[k];W=(252,250,246)
    if not p.low:p.draw(lambda d:d.ellipse((60,F-92,520,F-6),fill=255),(120,120,130),.25,14)
    p.draw(lambda d:d.ellipse((50,F-104,510,F-24),fill=255) if not p.low else d.ellipse((50,F-104,510,F-24),outline=255,width=6),W,1.);p.draw(lambda d:d.ellipse((50,F-104,510,F-24),outline=255,width=9),p.on(E))
    p.draw(lambda d:d.arc((400,150,560,360),-120,110,fill=255,width=34),p.on(E) if not p.low else INK)
    t=np.linspace(0,1,24);L=[(76+118*u**2.2,74+400*u) for u in t];Q=[(484-118*u**2.2,74+400*u) for u in t[::-1]]
    poly(p,L+Q+[(484,74),(392,74),(376,104),(350,92),(334,116),(318,74)],W,1.,6,(150,150,164));p.lines([(80,86,318,86),(392,86,480,86)],p.on(E),16)
    if p.low:p.draw(lambda d:d.ellipse((160,130,400,400),fill=255),(250,250,250),1.)
    p.cut(S(c['st']),face(c['f'],.96),260,272,280,266,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06));p.draw(lambda d:d.ellipse((148,128,412,404),outline=255,width=9),p.on(E))
    p.text(850,126,'MIND THE CHIP','PlayfairSC-Black',56,p.on(E),'ms',540);p.block(590,150,1120,330,W,10,1.);p.box(590,150,1120,330,p.on(E),6,10);p.text(855,420,c['n'],'PlayfairSC-Black',66,INK,'ms',520);p.text(855,476,'Washed by hand, never the machine','BarlowCondensed-Medium',42,INK,'ms',520);p.text(CW-24,F-16,SHORT,'CourierPrime-Regular',14,INK,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,PARCH,0,1.,0);p.box(28,28,CW-28,F-28,p.on(WINE),7);p.box(42,42,CW-42,F-42,p.on(DGOLD),3);p.text(76,132,'Said over the washing up','PlayfairSC-Black',56,p.on(WINE),'ls',700);p.text(CW-76,132,c['n'],'BarlowCondensed-Bold',46,INK,'rs',310);p.lines([(76,160,CW-76,160)],p.on(DGOLD),5);job(p,c,76,196,1026,58,'BarlowCondensed-Medium',lead=1.24);p.text(76,472,'The furniture is listening. Tell nobody.','BarlowCondensed-Medium',46,p.on(WINE),'ls',1010)
def invite(k):
    p=Page(IW,IH,LEATH,4840+k,tex='Paper006',amt=2.0);p.CREDIT=SHORT;G=GILT
    p.block(0,0,64,IH,(18,38,78),0,.85);p.lines([(70,0,70,IH)],(14,30,62),6)
    p.box(110,50,IW-46,IH-50,G,8);p.box(130,70,IW-66,IH-70,G,3)
    for x,y,a in((130,70,0),(IW-66,70,90),(IW-66,IH-70,180),(130,IH-70,270)):
        for q in(70,112,154):p.draw(lambda d:d.arc((x-q,y-q,x+q,y+q),a,a+90,fill=255,width=5),G)
        an=np.radians(a+45);p.draw(lambda d:star(d,x+76*np.cos(an)*1.2,y+76*np.sin(an)*1.2,30,4,.3),G)
    p.text(570,300,'A Tale of','PlayfairSC-Black',92,G,'ms',560);p.text(570,398,'DINNER, AND WHAT CAME AFTER IT','Oswald',42,G,'ms',620,wt=600,sp=3);p.lines([(240,592,900,592)],G,4)
    c=CAST[k];p.cut(S(c['st']),face(c.get('fi',c['f']),1.12),650,580,570,960,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06));p.draw(lambda d:d.ellipse((236,662,904,1258),outline=255,width=11),G);p.draw(lambda d:d.ellipse((216,642,924,1278),outline=255,width=4),G)
    for y,s in((1428,'Host'),(1544,'When')):p.text(180,y,s,'PlayfairSC-Black',60,G,'ls');p.lines([(410,y+22,960,y+22)],G,4)
    p.text(570,1690,'BEAUTY AND THE BEAST','PlayfairSC-Black',62,G,'ms',760);p.text(570,1762,'after dinner','DMSerifDisplay',58,G,'ms',500);p.text(570,1828,SHORT,'CourierPrime-Regular',20,(190,200,220),'ms');return p
TABLE=(36,32,72);ORDER="eggs|brie toasts|beef bourguignon|roast chicken|panna cotta|mousse|apple slush";ORDER="eggs|brie toasts|beef bourguignon|roast chicken|panna cotta|mousse|apple slush"
META={'host':'the candlestick who runs the castle kitchen','door':('Door sign: not a request','The long dinner table from the film in a gold frame, claw marks down the castle wallpaper and a dinner order the staff have softened'),'show':('The rose window','The rose under its glass from the film, set in a stained glass window, with six petals to cross off before dessert'),'place':('Chipped cup place cards','Six china cups with a chip in the rim and the photo on the side, and a secret said over the washing up on the back'),'game':('What am I?','Pick a secret household object and the table asks yes or no questions to guess it, then roses for the food'),'whole':'The Beauty and the Beast kit laid out flat: a clawed wallpaper door sign, the rose window, chipped cup place cards, a what am I game card and a storybook invite','inside':['A dinner order for the door, claw marks included','The rose window and its last six petals','A chipped cup and a secret for each guest','A what am I card for the table',"A leather storybook for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
