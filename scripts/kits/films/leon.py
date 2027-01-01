"""Leon: The Professional (1994). A quiet man in a long coat who lives on milk and looks after one houseplant.
Showpiece: the milk carton, with a lost plant notice on the side. Door: the apartment door, with the view through the peephole. Place: a terracotta pot. Game: sharp eyes. Invite: a deposit slip for the money Tony keeps, on the red check tablecloth."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Léon: The Professional (1994)";KEY='l-on-the-professional-1994';PRE='ln'
STILLS={'leon':(42,),'hall':(53,),'street':(17,),'plant':(36,0,0,.33,1),'milk':(41,),'kitchen':(34,),'stans':(64,)
}
CREDIT="Leon: The Professional (1994), Gaumont. Still via TMDB.";SHORT='Leon: The Professional (1994). Still via TMDB.'
INK=(24,22,20);LEAF=(52,104,62);RED=(170,34,38);CREAM=(246,240,226);MILK=(252,250,244);POT=(186,98,58);GREY=(120,116,108)
S=lambda i:f'ln-{i}'
GSTOCK=[CREAM,(244,238,222)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def glass(p,x,y,s=1.):
    """a glass of milk, for scores"""
    if not p.low:p.draw(lambda d:d.polygon([(x-20*s,y-24*s),(x+20*s,y-24*s),(x+15*s,y+24*s),(x-15*s,y+24*s)],fill=255),MILK,1.)
    p.draw(lambda d:d.polygon([(x-20*s,y-24*s),(x+20*s,y-24*s),(x+15*s,y+24*s),(x-15*s,y+24*s)],outline=255,width=3),INK)
    p.lines([(x-18*s,y-10*s,x+18*s,y-10*s)],INK,2)
def leaf(p,x,y,s=1.,rot=0):
    import math
    pts=[];a=math.radians(rot)
    for t in range(0,21):
        u=t/20;w=math.sin(u*math.pi)*28*s;pts.append((u*120*s,w))
    for t in range(20,-1,-1):
        u=t/20;w=math.sin(u*math.pi)*28*s;pts.append((u*120*s,-w))
    P=[(x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)) for px,py in pts]
    p.draw(lambda d:d.polygon(P,fill=255),p.on(LEAF,TONER),1.)
def card(p,n):
    c1=(LEAF,RED)[n];c2=(RED,LEAF)[n]
    p.text(90,240,'Sharp eyes','PlayfairSC-Black',130,c1,'ls',1480)
    p.text(90,360,'TAKE TURNS LEAVING THE ROOM','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person steps out. Everyone else quietly changes one thing at the table: swap two glasses, turn a fork, move the salt, take off a hat. The person comes back and has thirty seconds to spot it. Spot it first try for three points, second try for two, third try for one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,860,'HARD MODE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(('Change two things, not one.','Only ten seconds to look.','Change something on a person, not the table.','No touching, eyes only.')):p.text(110,940+i*85,t,'BarlowCondensed-Medium',44,INK,'ls',1400)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for r in range(2):
        for i in range(6):p.box(90+i*240,1490+r*95,300+i*240,1565+r*95,INK,3,6)
    p.text(90,1790,'GLASSES OF MILK FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):glass(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points waters the plants. Then the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
CAR=(196,32,36);TERRA=(190,100,62);WALL=(206,204,190);DOOR=(62,74,66);BRASS=(200,160,84)
stock=lambda k:((214,222,204),(226,214,196),(206,220,210),(232,226,210),(220,214,202),(208,214,218))[k]
NAME=dict(x=600,y=368,w=380,s=108)
FIELDS=dict(guest=dict(x=390,y=1222,w=530,s=116,f='felt',rot=-1,col=[24,22,20]),host=dict(x=440,y=1426,w=500,s=94,col=[26,48,142]),day=dict(x=440,y=1538,w=310,s=94,col=[26,48,142]),time=dict(x=780,y=1538,w=160,s=94,col=[26,48,142]))
CAST=[dict(n='Leon',st='leon',f=(.76,.37,.7),g=1.15,job='You are the quiet one. Say as little as you can all night, and still make everyone laugh at least once.'),
 dict(n='Stansfield',st='stans',f=(.46,.36,.66),job='You love a big entrance. Every time you come back to the table, announce yourself with a flourish.'),
 dict(n='The Plant',st='plant',box=(0,.04,1,.96),job='You need water and sunlight. Keep the water jug full and make sure every glass at the table gets topped up.'),
 dict(n='The Milk',st='milk',f=(.5,.5,1.),g=1.1,job='You are the only drink that matters. Order something plain tonight and defend it proudly to the whole table.'),
 dict(n='The Kitchen',st='kitchen',f=(.56,.5,1.),job='You keep things clean and tidy. Clear one plate for someone else before dessert, without being asked.'),
 dict(n='The City',st='street',box=(.53,.3,1,1),job='You are busy and never stop. Start a new topic of conversation whenever the table goes quiet.')]
def blade(p,x,y,L,a,col,w=.2,bend=.25):
    """one long leaf from the pot"""
    t=np.linspace(0,1,26);A=np.radians(a);ux,uy=np.cos(A),-np.sin(A);s=1 if ux>0 else -1;cx=x+ux*L*t;cy=y+uy*L*t+bend*L*t**2;h=w*L*np.sin(np.pi*t**.75)*.5;nx,ny=-np.gradient(cy),np.gradient(cx);q=np.hypot(nx,ny);nx,ny=nx/q,ny/q
    poly(p,list(zip(cx+nx*h,cy+ny*h))+list(zip(cx-nx*h,cy-ny*h))[::-1],col,1.,4);path(p,list(zip(cx,cy)),p.on(tuple(min(255,v+46) for v in col)),max(3,int(L/70)))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else DOOR,2001,low,tex='Paper006',amt=.9);p.CREDIT=CREDIT
    def panel(x0,y0,x1,y1):
        if low:p.box(x0,y0,x1,y1,TONER,5);return
        p.draw(lambda d:d.rectangle((x0,y0,x1,y1),outline=255,width=26),(36,46,40),.75,7);p.lines([(x0+20,y1,x1,y1),(x1,y0+20,x1,y1)],(112,126,114),9);p.box(x0+44,y0+44,x1-44,y1-44,(50,60,53),5)
    panel(150,150,2330,2130);panel(150,2270,2330,3360)
    cx,cy,R=1240,1200,800
    if low:p.draw(lambda d:d.ellipse((cx-R-70,cy-R-70,cx+R+70,cy+R+70),outline=255,width=10),TONER)
    else:
        p.draw(lambda d:d.ellipse((cx-R-64,cy-R-50,cx+R+90,cy+R+104),fill=255),(0,0,0),.5,18);n=2*(R+72);yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-n/2;d=np.hypot(xx,yy);an=np.arctan2(yy,xx);I=(np.array(BRASS[::-1],np.float32)*(1+.34*np.cos(an+2.2)+.16*np.cos(3*an))[...,None]*(.86+.3*np.exp(-((d-R-36)/16)**2))[...,None]);p.place(np.clip(I,0,255),np.clip(R+72-d,0,1),cx,cy,0,0)
    p.cut(S('hall'),face((.53,.46,.92),1),2*R,2*R,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.25)
    if not low:
        n=2*R;yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-R;d=np.hypot(xx,yy)/R;tone(p,np.where(d<1,1-.62*np.clip((d-.66)/.34,0,1)**2,1).astype(np.float32),cx-R,cy-R)
    p.text(2240,2062,CREDIT,'CourierPrime-Regular',20,p.on((170,182,170)),'rs')
    p.text(1240,2570,'KNOCK QUIETLY','PlayfairSC-Black',230,p.on((236,206,140)),'ms',1960);p.text(1240,2760,'he already knows you are here','IMFell',124,p.on(CREAM),'ms',1800)
    p.lines([(700,2840,1780,2840)],p.on(BRASS),5);p.text(1240,3000,'MILK IN THE FRIDGE. PLANT ON THE SILL','Oswald',96,p.on(CREAM),'ms',1900,wt=500);p.text(1240,3180,'Leon tonight, with dinner','PlayfairSC-Black',130,p.on((236,206,140)),'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (126,142,122),2003,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    X0,XM,X1=230,1560,2250;T,S0,S1,B=210,430,1010,3330;sk=-120
    if not low:p.draw(lambda d:d.polygon([(X0+30,B),(XM,B+50),(X1+110,B-90),(X1+90,S1+100),(X1+40,S0)],fill=255),(20,26,20),.45,30)
    Wt=(252,250,244);sh=(226,222,212)
    poly(p,[(XM,S1),(X1,S1+sk),(X1,B+sk),(XM,B)],sh,1.,7);poly(p,[(XM,S1),(X1,S1+sk),(X1-250,S0-40)],(206,202,192),1.,7);poly(p,[(X0,S1),(XM,S1),(X1-250,S0-40),(X0+330,S0)],Wt,1.,7);poly(p,[(X0+330,S0),(X1-250,S0-40),(X1-250,T-40),(X0+330,T)],(238,234,224),1.,7)
    path(p,[(X0+345,T+70),(X1-262,T+30)],p.on((206,200,190)),5);p.text(1290,T+168,'PUSH UP. POUR. SAY NOTHING.','Oswald',54,p.on((150,40,40)),'ms',1000,wt=500,rot=1.2)
    poly(p,[(X0,S1),(XM,S1),(XM,B),(X0,B)],Wt,1.,7)
    # the front: red top with a white wave
    w=np.linspace(X0,XM,60);yy=1960+70*np.sin((w-X0)/(XM-X0)*2*np.pi);P=[(X0,S1),(XM,S1)]+list(zip(w,yy))[::-1];poly(p,P,CAR,1.,7);poly(p,[(XM,S1),(X1,S1+sk),(X1,1960+sk),(XM,1960)],(160,24,28),1.,7)
    path(p,list(zip(w,yy+44)),p.on(CAR),14)
    for a,z,f in((700,82,'s'),):p.text(895,S1-100,'FOR PROFESSIONALS','Oswald',84,p.on(CAR),'ms',900,wt=600)
    p.text(895,1360,'Whole','Yellowtail',330,p.on(Wt),'ms',1100);p.text(895,1740,'MILK','AlfaSlabOne',420,p.on(Wt),'ms',1180)
    p.photo(S('milk'),(.06,0,.94,1),1090,760,895,2510,-1.2,1.15,border=26)
    p.text(895,3080,'TWO QUARTS A DAY','Oswald',128,p.on(CAR),'ms',1180,wt=600);p.text(895,3200,'Good bones. No questions.','IMFell',86,INK,'ms',1100);p.text(895,3290,'KEEP COLD. KEEP MOVING','Oswald',50,p.on(CAR),'ms',900,wt=500)
    # the side: a lost plant
    cx=(XM+X1)//2;r=10.
    p.text(cx,1560,'HAVE YOU','Oswald',128,p.on(Wt),'ms',590,wt=600,rot=r);p.text(cx,1710,'SEEN ME?','Oswald',128,p.on(Wt),'ms',590,wt=600,rot=r)
    p.photo(S('plant'),(0,.04,1,.96),500,640,cx,2240,r,1.1,border=12,credit=False)
    for i,(t,z) in enumerate((('ONE HOUSEPLANT',62),('Green. Quiet.',60),('No roots. Best friend.',56),('Last seen on a sill,',54),('getting some sun.',54))):p.text(cx,2716+i*84,t,'Oswald' if not i else 'IMFell',z,INK,'ms',580,wt=600 if not i else None,rot=r)
    p.text(2400,3460,CREDIT,'CourierPrime-Regular',20,p.on((30,40,30)),'rs');p.text(cx-10,3180,'WIPE EACH LEAF','Oswald',50,p.on(CAR),'ms',560,wt=500,rot=r)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    for i,(a,L) in enumerate(((168,330),(150,360),(128,300),(54,310),(32,370),(14,330))):blade(p,590+(a<90)*60-(a>90)*60,150,L*.9,a*.8+18 if a>90 else a*.8,((58,110,66),(44,92,54),(72,128,76))[i%3],.24,.1)
    wipe(p,60,120,CW-60,F);poly(p,[(112,196),(CW-112,196),(CW-170,F-8),(170,F-8)],TERRA,1.,8);p.block(70,112,CW-70,206,tuple(int(v*1.08) for v in TERRA),12,1.,7)
    if not p.low:
        yy,xx=np.mgrid[0:F-112,0:CW].astype(np.float32);u=(xx-CW*.36)/(CW*.62);m=np.ones_like(xx);ins=(xx>70)&(xx<CW-70)&(yy<94)|(yy>=94)&(xx>112+(yy-84)*.17)&(xx<CW-112-(yy-84)*.17);m=np.where(ins,1.1-.3*u**2+.014*noise(F-112,CW,4,k+3),1);m*=np.where(ins&(yy>=94)&(yy<124),.84+.16*(yy-94)/30,1);tone(p,m.astype(np.float32),0,112)
    p.text(CW//2,182,c['n'].upper(),'Oswald',62,p.on(CREAM),'ms',860,wt=600)
    p.cut(S(c['st']),crop(c,310/270),330,288,384,366,lambda d,w,h:d.rounded_rectangle((0,0,w,h),14,fill=255),0,c.get('g',1.06))
    p.block(576,250,1010,414,(252,248,236),4,1.,5);p.text(793,480,'WATER ME. TALK TO ME. MOSTLY WATER','Oswald',29,p.on(CREAM),'ms',400,wt=500);p.text(CW//2,F-14,SHORT,'CourierPrime-Regular',12,p.on(CREAM),'ms')
def back(p,k,c):
    p.block(0,0,CW,F,(252,248,236),0,1.,0);p.block(0,0,CW,118,TERRA,0,1.,5);p.text(60,84,'Care instructions','PlayfairSC-Black',62,p.on(CREAM),'ls',680);p.text(CW-60,82,c['n'],'Oswald',46,p.on(CREAM),'rs',380,wt=600);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'Keep this to yourself. Quiet is best.','Oswald',42,p.on(LEAF),'ls',1060,wt=500)
def invite(k):
    p=Page(IW,IH,(246,240,228),2040+k,tex='Paper006',amt=.9);p.CREDIT=SHORT;c=CAST[k];g=90
    v=(np.arange(IW)//g%2)[None,:].astype(np.float32);h=(np.arange(IH)//g%2)[:,None].astype(np.float32);m=(v+h)*.46*np.ones((IH,IW),np.float32);wv=.94+.06*np.sin(np.arange(IW)*1.6)[None,:]*np.sin(np.arange(IH)*1.6)[:,None];p.paint(m*wv,(196,34,38),1.,0,0,False)
    def slip(q):
        q.box(24,24,q.W-24,q.H-24,LEAF,4);q.text(q.W//2,136,"TONY'S BANK",'PlayfairSC-Black',118,LEAF,'ms',780);q.text(q.W//2,206,'SAFER THAN THE BANK. BETTER LASAGNE','Oswald',38,INK,'ms',760,wt=500)
        q.text(70,1070,'DEPOSITED BY','Oswald',36,LEAF,'ls',wt=500);q.lines([(70,1146,q.W-70,1146)],INK,3)
        for y,s in((1290,'HELD BY'),(1402,'DUE BACK')):q.text(70,y,s,'Oswald',42,LEAF,'ls',240,wt=500);q.lines([(300,y+18,q.W-70,y+18)],INK,3)
        q.text(70,1510,'One appetite. Keep it safe. Withdraw at dinner.','IMFell',48,INK,'ls',760);q.text(q.W//2,1604,'LEON, WITH DINNER','PlayfairSC-Black',66,RED,'ms',740)
    p.slip(540,970,900,1680,(1,-1,.8,-.8,1,-1)[k]*.0,(250,246,232),slip,k+5)
    p.photo(S(c['st']),crop(c,760/640,True),760,660,540,716,(1,-1,.8,-.8,1,-1)[k],c.get('g',1.06),border=18)
    return p
TABLE=(150,40,42);ORDER="baguette bites|olives|bocconcini|croque monsieur|spaghetti|dirt cups|milkshake"
META={'host':'Tony, who keeps the books and the back room','door':('Door sign: through the peephole','An old apartment door with Leon seen through a brass peephole, in a still from the film. Knock quietly'),'show':('The milk carton','A big red and white milk carton with a still of the glass on the front and a lost houseplant notice on the side'),'place':('Terracotta pot place cards','Six terracotta pots in leaf with the photo on the front, and care instructions on the back'),'game':('Sharp eyes','One player steps out, the table changes one thing, and they get thirty seconds to spot it, then glasses of milk for the food'),'whole':"The Leon kit laid out flat: a peephole door sign, the milk carton, terracotta pot place cards, a sharp eyes game card and a Tony's bank deposit slip invite",'inside':['The view through the peephole for the door','The milk carton','A terracotta pot and a secret job for each guest','A sharp eyes card for the table',"A deposit slip from Tony's bank for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
