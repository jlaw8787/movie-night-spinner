"""Nacho Libre (2006). A monastery cook in Oaxaca secretly wrestles in a mask to win prize money for the orphans' dinners.
Showpiece: the cook's secret notebook, with the costume planned in crayon and the mask left blank to finish. Door: a fight poster on the street. Place: a championship belt. Game: ring name. Invite: a punched tin picture frame."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Nacho Libre (2006)";KEY='nacho-libre-2006';PRE='ncl'
STILLS={'nacho':(12,),'esq':(15,),'sister':(27,),'masked':(25,),'team':(35,),'mon':(26,),'ring':(4,),'book':(8,)
}
CREDIT="Nacho Libre (2006), Paramount Pictures. Still via TMDB.";SHORT='Nacho Libre (2006). Still via TMDB.'
INK=(32,24,22);RED=(200,36,40);SKY=(120,200,220);GOLD=(222,172,52);PINK=(232,90,140);CREAM=(250,242,226);BROWN=(110,70,44)
S=lambda i:f'ncl-{i}'
CAST=[dict(n='Nacho',st='nacho',f=(.37,.3,.54),job='You cook for the whole monastery. Insist on serving everyone yourself.'),
 dict(n='Esqueleto',st='esq',f=(.64,.33,.6),job='You are fast and very thin. Grab the first bite of every dish, quick as you can.'),
 dict(n='Sister Encarnacion',st='sister',f=(.5,.34,.62),g=1.1,job='You are kind and calm. Bring peace whenever the table gets too rowdy.'),
 dict(n='The Masked Cook',st='masked',f=(.375,.66,.66),job='Nobody knows who you are. Wear your napkin over your face for one whole course.'),
 dict(n='The Tag Team',st='team',f=(.49,.36,.7),fi=(.485,.5,1.),g=1.3,job='You are two wrestlers in one seat. High five your neighbour after every bite.'),
 dict(n='The Monastery',st='mon',box=(.42,0,1,1),job='You are the old stone walls. Ring a pretend bell to start dinner.')]
MAT=((40,150,180),(196,44,52),(226,160,40),(60,130,90),(206,80,130),(70,90,160))
stock=lambda k:MAT[k]
NAME=dict(x=640,y=306,w=420,s=116)
GSTOCK=[CREAM,(236,246,248)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1352,w=640,s=108,f='felt',rot=-1,col=[32,24,22],a='m'),host=dict(x=420,y=1500,w=440,s=90),day=dict(x=420,y=1604,w=290,s=90),time=dict(x=740,y=1604,w=150,s=90))
def mask(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.ellipse((x-16*s,y-20*s,x+16*s,y+20*s),outline=255,width=3),d.ellipse((x-10*s,y-8*s,x-3*s,y),fill=255),d.ellipse((x+3*s,y-8*s,x+10*s,y),fill=255)),col,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (246,232,190),7901,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    if not low:                                         # three inks rolled out on one press
        t=np.linspace(0,1,3508)[:,None];C=np.array(((64,190,210),(250,214,70),(240,96,130)),np.float32);a=np.clip(t/.5,0,1);b=np.clip((t-.5)/.5,0,1);I=C[0]*(1-a)+C[1]*a;I=np.where(t>.5,C[1]*(1-b)+C[2]*b,I);p.C*=(I[:,None,::-1]/255.)
    K=p.on((26,20,24));p.box(70,70,2410,3438,K,22);p.box(110,110,2370,3398,K,5)
    p.text(1240,360,'LUCHA LIBRE','AlfaSlabOne',290,p.on((196,24,40)),'ms',2120);p.text(1240,460,'TONIGHT AND ONLY TONIGHT, UNLESS IT GOES WELL','Oswald',78,K,'ms',2060,wt=700)
    w,h=2120,1100
    if not low:p.block(1240-w//2-16,530-16,1240+w//2+16,530+h+16,(26,20,24),0,1.)
    p.bleed(S('ring'),(.08,0,.92,.775),1240-w//2,530,w,h,1.5)
    p.text(1240,1920,'NACHO','AlfaSlabOne',330,K,'ms',2100);p.text(1240,2090,'Y ESQUELETO','AlfaSlabOne',180,K,'ms',2100)
    p.lines([(200,2190,900,2190),(1580,2190,2280,2190)],K,12);p.text(1240,2226,'contra','Yellowtail',190,p.on((196,24,40)),'ms',620)
    p.text(1240,2610,'LA CENA','AlfaSlabOne',400,p.on((196,24,40)),'ms',2120);p.text(1240,2740,'THAT IS DINNER. DINNER USUALLY WINS','Oswald',96,K,'ms',2000,wt=700)
    wipe(p,200,2810,2280,3130);p.block(200,2810,2280,3130,(26,20,24),0,1.,10)
    p.text(1240,2934,'CAPES ON THE HOOK. MASKS MAY STAY ON','Oswald',100,p.on((250,230,120)),'ms',1940,wt=600);p.text(1240,3070,'NO FLYING OFF THE SOFA BEFORE DESSERT','Oswald',100,p.on((250,230,120)),'ms',1940,wt=600)
    p.text(1240,3320,'NACHO LIBRE, WITH DINNER','AlfaSlabOne',150,K,'ms',2000)
    return p.out('door-black' if low else 'door')
def crayon(p,P,col,a=35,w=15,gap=17,seed=1):
    """scribbled in with a crayon, mostly inside the line"""
    P=np.array(P,np.float32);x0,y0=P.min(0);x1,y1=P.max(0);r=np.random.default_rng(seed);im=Image.new('L',(p.W,p.H),0);ImageDraw.Draw(im).polygon([tuple(q) for q in P],fill=255);M=blur(np.asarray(im,np.float32)/255,4);im=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(im);c,s=np.cos(np.radians(a)),np.sin(np.radians(a));cx,cy=(x0+x1)/2,(y0+y1)/2;R=np.hypot(x1-x0,y1-y0)/2+30
    for o in np.arange(-R,R,gap):
        o+=r.normal(0,3);L=[(cx+u*c-(o+r.normal(0,4))*s,cy+u*s+(o+r.normal(0,4))*c) for u in np.linspace(-R,R,12)];d.line(L,fill=int(r.uniform(150,255)),width=int(w+r.integers(-4,5)))
    m=np.asarray(im,np.float32)/255*np.clip(M*1.2,0,1)*np.clip(1+.5*noise(p.H,p.W,4,seed)*.8,.15,1);p.paint(blur(m,.8),p.c(col),.34 if p.low else .88,0,0,False)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (84,56,40),7903,low,tex='Paper006',amt=1.2);p.CREDIT=CREDIT
    if not low:                                         # brown robe cloth
        yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);tone(p,(1+.12*np.sin(xx*.9)*np.sin(yy*.9)+.10*np.sin(xx/170+1.2*noise(3508,2480,500,4))+.08*noise(3508,2480,9,2)).astype(np.float32))
    pc=(60,60,70)
    def book(q):
        if not q.low:
            yy,xx=np.mgrid[0:q.H,0:q.W].astype(np.float32);tone(q,(1-.24*np.exp(-xx/60)-.06*np.exp(-(q.W-xx)/40)+.02*noise(q.H,q.W,300,3)).astype(np.float32))
        if not q.low:q.lines([(x,0,x,q.H) for x in range(70,q.W,64)]+[(0,y,q.W,y) for y in range(40,q.H,64)],(170,196,214),2)
        H=lambda x,y,t,s=104,w=None,r=-2,a='l',c=pc:q.hand(x,y,t,'GochiHand',s,c,r,int(x+y)%91,w,a,bold=2)
        H(140,190,'Plans. private. if found, be a good brother and stop reading',100,1900,-.6)
        red,sky,gold=(200,40,44),(90,186,206),(232,176,50)
        # mask, left for you
        mx,my=600,700;M=curve([(mx,my-360),(mx+220,my-290),(mx+290,my-60),(mx+240,my+200),(mx+90,my+370),(mx-90,my+370),(mx-240,my+200),(mx-290,my-60),(mx-220,my-290)],12,True);sketch(q,M,pc,10,3,True,4)
        for s in(-1,1):sketch(q,curve([(mx+s*50,my-50),(mx+s*130,my-120),(mx+s*220,my-90),(mx+s*200,my-10),(mx+s*100,my+10)],8,True),pc,8,5+s,True,3)
        sketch(q,curve([(mx-110,my+170),(mx,my+130),(mx+110,my+170),(mx,my+220)],8,True),pc,8,9,True,3)
        H(mx,my+500,'the mask. draw it yourself',100,700,-2,'m');H(mx,my+600,'nobody must know it is you',90,700,-2,'m')
        # cape
        cx,cy=1500,420;C=curve([(cx-150,cy),(cx+150,cy),(cx+230,cy+260),(cx+400,cy+760),(cx+200,cy+800),(cx,cy+770),(cx-200,cy+810),(cx-400,cy+760),(cx-230,cy+260)],10,True);crayon(q,C,red,72,17,15,4);sketch(q,C,pc,8,11,True,4)
        col_=curve([(cx-170,cy+10),(cx,cy+70),(cx+170,cy+10),(cx+150,cy+80),(cx,cy+140),(cx-150,cy+80)],8,True);crayon(q,col_,gold,10,14,12,5);sketch(q,col_,pc,7,12,True,3)
        H(cx,cy+950,'cape. it was a curtain',104,820,-2,'m');H(cx,cy+1050,'the curtain was not using it',90,820,-2,'m')
        # stretchy pants
        px,py=600,1540;L=curve([(px-210,py),(px+210,py),(px+240,py+300),(px+210,py+820),(px+60,py+820),(px+20,py+380),(px-20,py+380),(px-60,py+820),(px-210,py+820),(px-240,py+300)],10,True);crayon(q,L,sky,80,17,15,7);sketch(q,L,pc,8,21,True,4)
        B=curve([(px-212,py),(px+212,py),(px+238,py+190),(px+60,py+370),(px-60,py+370),(px-238,py+190)],10,True);crayon(q,B,red,20,17,14,8);sketch(q,B,pc,8,22,True,4)
        H(px,py+985,'stretchy pants',120,700,-2,'m',(200,40,44));H(px,py+1085,'these must stretch. a lot',90,700,-2,'m')
        # boots
        for i,bx in enumerate((1260,1660)):
            O=curve([(bx-110,1680),(bx+110,1680),(bx+100,2020),(bx+230,2110),(bx+230,2210),(bx-120,2210),(bx-100,2020)],9,True);crayon(q,O,red,60,16,14,30+i);sketch(q,O,pc,8,31+i,True,3)
            for j in range(5):y=1740+j*62;path(q,[(bx-40,y),(bx+40,y+34)],q.on((250,240,220)),8);path(q,[(bx+40,y),(bx-40,y+34)],q.on((250,240,220)),8)
        H(1470,2340,'boots. tall ones',104,820,-2,'m');H(1470,2440,'laces take one whole hour',90,820,-2,'m')
        H(1150,2740,'to do: learn to wrestle',110,900,-2,'l',(200,40,44))
    p.slip(1260,1580,2120,2960,-1.2,(246,240,220),book,7907)
    p.photo(S('book'),(.06,0,.96,1),880,500,640,3090,-3,1.5,border=24,tapes=((-.92,-.92,34),(.92,-.92,-34)))
    def scrap(q):q.text(560,160,'"It\'s for fun."','Lobster',170,(200,36,40),'ms',980);q.text(560,270,'NACHO, ABOUT THE PANTS','Oswald',60,INK,'ms',900,wt=600)
    p.slip(1720,3180,1120,340,2,(250,236,190),scrap,7909)
    p.text(2420,3470,'Nacho Libre, with dinner','Lobster',64,p.on((250,230,190)),'rs')
    # the rope off his robe
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    G=(232,182,70);wipe(p,0,0,CW,F)
    if p.low:p.box(4,4,CW-4,F-4,TONER,5)
    else:yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);tone(p,(1+.06*np.sin(xx*1.1)*np.sin(yy*1.1)+.05*noise(F,CW,150,k)).astype(np.float32))
    # leather
    B=[(-10,150)]+[(x,150-34*np.exp(-((x-300)/260)**2)) for x in range(0,1181,20)]+[(CW+10,150),(CW+10,400)]+[(x,400+34*np.exp(-((x-300)/260)**2)) for x in range(1180,-1,-20)]+[(-10,400)]
    if not p.low:p.draw(lambda d:d.polygon([(a,b+16) for a,b in B],fill=255),(0,0,0),.5,12)
    poly(p,B,(38,28,26),1.,7)
    if not p.low:m,a,b=inside(p,B,1);h,w=m.shape;tone(p,(1+m*(.16*noise(h,w,5,3)+.5*np.exp(-((np.arange(h)[:,None]-h*.25)/50)**2))).astype(np.float32),a,b)
    p.lines([(x,182,x+16,182) for x in range(590,1180,30)]+[(x,372,x+16,372) for x in range(590,1180,30)],p.on((220,180,110)),4)
    def plate(P,k_=.55,l=6):
        if not p.low:p.draw(lambda d:d.polygon([(a+5,b+10) for a,b in P],fill=255),(0,0,0),.6,8)
        m=inside(p,P)
        if p.low:x0,y0=int(min(a for a,b in P)),int(min(b for a,b in P));p.C[y0:y0+m[0].shape[0],x0:x0+m[0].shape[1]][m[0][:p.H-y0,:p.W-x0]>.5]=250
        poly(p,P,G,1.,l);puff(p,P,k_,.03,k+3);path(p,P+P[:1],p.on((255,236,160)),4)
    x,y,r=300,272,250;P=[(x+(r-18*(i%2)-22*abs(np.sin(i*np.pi/20)))*1.06*np.sin(i*np.pi/40),y-(r-18*(i%2)-10)*np.cos(i*np.pi/40)) for i in range(80)];plate(P)
    for i in range(40):
        a=i*np.pi/20;p.lines([(x+212*np.sin(a),y-206*np.cos(a),x+232*np.sin(a),y-224*np.cos(a))],p.on((140,94,24)),5)
    for i in range(8):a=i*np.pi/4+np.pi/8;ball(p,x+221*np.sin(a),y-214*np.cos(a),12,((200,30,50),(40,150,180))[i%2])
    p.cut(S(c['st']),crop(c,1),396,396,x,y,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06));p.draw(lambda d:d.ellipse((x-198,y-198,x+198,y+198),outline=255,width=8),p.on((140,94,24)))
    plate([(596,120),(1120,120),(1148,160),(1148,390),(1120,430),(596,430),(568,390),(568,160)],.3)
    p.block(612,208,1104,346,(250,244,226),8,1.,5);p.text(858,188,c['n'].upper(),'AlfaSlabOne',42,p.on((70,36,10)),'ms',480);p.text(858,402,'CHAMPION OF THIS CHAIR','AlfaSlabOne',34,p.on((70,36,10)),'ms',480)
    p.text(CW-16,F-12,SHORT,'CourierPrime-Regular',12,p.on((250,244,230)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,118,(38,28,26),0,1.,5);p.text(60,84,'Secret move','AlfaSlabOne',62,p.on((240,196,80)),'ls',640);p.text(CW-60,80,c['n'],'Oswald',46,p.on(CREAM),'rs',440,wt=600);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,504,'Keep it under the mask. Tell nobody.','AlfaSlabOne',38,p.on(RED),'ls',1060)
def card(p,n):
    c1=(RED,(40,150,190))[n];c2=((40,150,190),RED)[n]
    p.text(90,240,'Ring name','AlfaSlabOne',130,c1,'ls',1480)
    p.text(90,360,'GIVE IT A WRESTLER NAME AND AN ENTRANCE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick something from the list below and give it a wrestling name and a big ring entrance, announced like a real lucha night, in thirty seconds. The table votes thumbs up or down. Most of the table says up and you score.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['The salt shaker','The host','Tomorrow morning','The last churro','Your left shoe','The family cat or dog']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'MASKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,140,130),2)
        for q in range(5):mask(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points scrubs the pots for the orphans.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    W=((36,150,160),(214,90,70),(230,170,60),(70,110,170),(190,70,120),(90,140,80))[k];p=Page(IW,IH,W,7940+k,tex='Paper006',amt=1.1);p.CREDIT=SHORT;c=CAST[k];tone(p,(1+.06*noise(IH,IW,90,k+1)+.04*noise(IH,IW,6,k+2)).astype(np.float32))
    x0,x1=70,1010;cx=540;top=150;T=(196,202,206)
    def frame(o):
        A=[(cx+(x1-x0-2*o)/2*np.cos(t),top+470-(470-o)*np.sin(t)) for t in np.linspace(0,np.pi,60)];return A+[(x0+o,1120-o*.4),(x1-o,1120-o*.4)]
    rays=[]
    for i in range(23):
        a=np.pi*(i+.5)/23;q=520 if i%2 else 556;rays.append([(cx+(460)*np.cos(a-.05),top+470-460*np.sin(a-.05)),(cx+q*np.cos(a),top+470-q*.98*np.sin(a)),(cx+460*np.cos(a+.05),top+470-460*np.sin(a+.05))])
    O=frame(0);p.draw(lambda d:(d.polygon([(a+10,b+22) for a,b in O],fill=255)),(0,0,0),.5,16)
    for q in rays:
        q=[(min(max(a,4),IW-4),max(b,6)) for a,b in q];poly(p,q,T,1.);puff(p,q,.5,0)
    poly(p,O,T,1.);m,a,b=inside(p,O,1);h,w=m.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);tone(p,(1+m*(.14*np.sin(xx/130+yy/210)+.05*streak(h,w,k+4,3,30)+.03*noise(h,w,30,k))).astype(np.float32),a,b)
    def dots_(o,step,r,col=(120,126,132)):
        Q=np.array(frame(o)+frame(o)[:1],np.float32);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];t=np.arange(0,d[-1],step);X,Z=np.interp(t,d,Q[:,0]),np.interp(t,d,Q[:,1])
        p.draw(lambda D:[D.ellipse((u-r,v-r,u+r,v+r),fill=255) for u,v in zip(X,Z)],col,1.);p.draw(lambda D:[D.ellipse((u-r*.3+1,v-r*.1+1,u+r*.6+1,v+r*.8+1),fill=255) for u,v in zip(X,Z)],(246,250,252),.9)
    dots_(22,26,6);dots_(66,44,11);dots_(104,26,6)
    w,h=690,830;y0=top+124;p.cut(S(c['st']),crop(c,w/h,True),w,h,cx,y0+h//2,lambda d,a,b:(d.pieslice((0,0,a,a),180,360,fill=255),d.rectangle((0,a//2,a,b),fill=255)),0,c.get('g',1.06),credit=True)
    p.draw(lambda d:(d.arc((cx-w//2,y0,cx+w//2,y0+w),180,360,fill=255,width=9),d.line([(cx-w//2+4,y0+w//2),(cx-w//2+4,y0+h-2),(cx+w//2-4,y0+h-2),(cx+w//2-4,y0+w//2)],fill=255,width=9)),(96,100,108),1.)
    def note(q):
        q.text(q.W//2,90,'You are wanted at the monastery table','Oswald',50,RED,'ms',760,wt=600);q.lines([(70,256,q.W-70,256)],INK,3)
        for y,s in((386,'HOST'),(490,'WHEN')):q.text(56,y,s,'AlfaSlabOne',40,INK,'ls',200);q.lines([(260,y+32,q.W-50,y+32)],INK,3)
        q.text(q.W//2,604,'Nacho Libre, with dinner. Bring your own cape','Oswald',44,INK,'ms',760,wt=500)
    p.slip(540,1450,860,650,0,(250,240,214),note,7950+k)
    p.text(540,1862,'THE ORPHANS EAT FIRST','AlfaSlabOne',60,(255,246,222),'ms',860)
    return p
TABLE=(110,70,44);ORDER="corn chips|grilled corn|tostadas|chorizo tacos|chicken mole|churros|horchata"
META={'host':'the cook at a monastery in Oaxaca','door':('Door sign: lucha libre tonight','A big fight poster in three rolled inks, with Nacho and Esqueleto in the ring, against dinner'),'show':("The cook's secret notebook",'A page of squared paper with the whole costume planned in crayon, and the mask left blank for you to draw'),'place':('Championship belt place cards','Six gold and leather belts with the photo in the big plate, and a secret move on the back'),'game':('Ring name','Give something on the table a wrestling name and a big entrance, the table votes, then masks for the food'),'whole':"The Nacho Libre kit laid out flat: a fight poster door sign, the cook's secret notebook, championship belt place cards, a ring name game card and a punched tin frame invite",'inside':['A lucha libre poster for the door',"The cook's secret notebook, with a mask to draw",'A championship belt and a secret move for each guest','A ring name card for the table',"A punched tin picture frame for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
