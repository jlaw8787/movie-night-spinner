"""Willow (1988). A farmer and would-be sorcerer from a village of little people sets out to protect a baby from an evil queen, helped by a boastful swordsman.
Showpiece: the High Aldwin's test for apprentices, one big hand and one very simple question. Door: the cage at the crossroads, do not feed. Place: a woven Nelwyn tunic. Game: shape shift. Invite: the village fair bill, with a pig that will not be there."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Willow (1988)";KEY='willow-1988';PRE='wlw'
STILLS={'willow':(24,),'mad':(35,),'cage':(25,),'sorsha':(15,),'kael':(19,),'baby':(30,),'village':(36,),'fair':(33,)
}
CREDIT="Willow (1988), Lucasfilm. Still via TMDB.";SHORT='Willow (1988). Still via TMDB.'
INK=(34,28,22);MOSS=(70,100,50);BARK=(110,74,44);GOLD=(200,150,50);BLOOD=(150,34,30);VELLUM=(240,228,198)
S=lambda i:f'wlw-{i}'
CAST=[dict(n='Willow',st='willow',f=(.53,.4,.74),g=1.1,job='You are learning magic. Make one thing disappear from the table, then bring it back.'),
 dict(n='Madmartigan',st='mad',f=(.66,.4,.76),job='You are the greatest swordsman who ever lived. Say so, at least twice.'),
 dict(n='Sorsha',st='sorsha',f=(.49,.44,.7),g=1.1,job='You switch sides when it is right to. Swap seats with someone before dessert.'),
 dict(n='General Kael',st='kael',f=(.635,.34,.62),job='You are the scariest person here. Guard the last bread roll with a stern look.'),
 dict(n='Willow and the Baby',st='baby',f=(.48,.42,.84),job='You are very important and very small. Everyone must pass you the food first.'),
 dict(n='The Nelwyn Village',st='village',f=(.38,.42,.78),job='You are the whole village. Throw a little harvest cheer when the bread comes out.')]
WOOL=((38,66,128),(38,66,128),(120,40,44),(54,58,62),(38,66,128),(70,90,54))
stock=lambda k:WOOL[k]
NAME=dict(x=630,y=300,w=440,s=116)
GSTOCK=[VELLUM,(232,226,206)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1300,w=660,s=108,f='felt',rot=-1,col=[34,28,22],a='m'),host=dict(x=410,y=1462,w=460,s=90),day=dict(x=410,y=1568,w=300,s=90),time=dict(x=740,y=1568,w=150,s=90))
def acorn(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.ellipse((x-14*s,y-6*s,x+14*s,y+24*s),outline=255,width=3),d.chord((x-18*s,y-20*s,x+18*s,y+4*s),180,360,outline=255,width=3),d.line((x,y-20*s,x+4*s,y-28*s),fill=255,width=3)),col,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (74,60,46),8001,low,tex='Paper006',amt=1.);p.CREDIT=CREDIT
    wood(p,0,0,2480,3508,(82,64,48),6,True,9,.1)
    x0,y0,x1,y1=200,260,2280,1960
    wipe(p,x0,y0,x1,y1);p.bleed(S('cage'),(.1,0,.95,1),x0,y0,x1-x0,y1-y0,1.16)
    # heavy timbers round him
    def beam(a,b,c,d,v,s):
        if not low:p.draw(lambda D:D.rectangle((a+10,b+16,c+20,d+26),fill=255),(0,0,0),.6,16)
        wipe(p,a,b,c,d);wood(p,a,b,c,d,(112,86,62),1,v,s,.13)
        if not low:tube(p,a,b,c,d,.5,0 if v else 90)
    beam(90,60,330,2200,True,3);beam(2150,60,2390,2200,True,4);beam(0,90,2480,330,False,5);beam(0,1890,2480,2130,False,6)
    for x in(210,2270):
        for y in(210,2010):
            for i in range(5):                          # rope lashings
                q=y-96+i*40;path(p,[(x-130,q+20),(x+130,q-14)],p.on((188,160,112)),26);path(p,[(x-130,q+12),(x+130,q-22)],p.on((226,204,156)),6)
    # the board, on two chains
    for x in(560,1920):
        for i in range(5):p.draw(lambda d:d.ellipse((x-(26 if i%2 else 14),2120+i*52,x+(26 if i%2 else 14),2120+i*52+74),outline=255,width=12),p.on((150,154,160)),1.)
    if not low:p.draw(lambda d:d.rounded_rectangle((270,2400,2240,3250),20,fill=255),(0,0,0),.6,20)
    wipe(p,250,2360,2230,3220);wood(p,250,2360,2230,3220,(176,136,92),4,False,8,.1)
    K=p.on((40,24,14))
    p.text(1240,2640,'DO NOT FEED','MedievalSharp',300,K,'ms',1820);p.text(1240,2800,'Do not believe him either','MedievalSharp',150,p.on((150,30,24)),'ms',1760)
    for i,t in enumerate(('He says he is the greatest swordsman','who ever lived. He does not have a sword.')):p.text(1240,2950+i*116,t,'MedievalSharp',100,K,'ms',1800)
    p.text(1240,3186,'WATER IS FINE','MedievalSharp',76,K,'ms',900)
    p.text(1240,3410,'Willow tonight, with dinner','MedievalSharp',130,p.on((240,214,150)),'ms',2000)
    return p.out('door-black' if low else 'door')
def hand_field(w,h):
    """an open hand as a smooth field, above 0 inside"""
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);D=np.full((h,w),1e4,np.float32)
    def cap(ax,ay,bx,by,ra,rb):
        vx,vy=bx-ax,by-ay;t=np.clip(((xx-ax)*vx+(yy-ay)*vy)/(vx*vx+vy*vy),0,1);return np.hypot(xx-ax-t*vx,yy-ay-t*vy)-(ra+(rb-ra)*t)
    def join(a,b,k):q=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-q)+a*q-k*q*(1-q)
    for c in((700,1290,690,1010,262,250),(560,1180,560,1400,170,150),):D=join(D,cap(*c),60)
    for c in((470,900,392,420,92,70),(640,850,622,270,98,74),(812,870,850,330,94,70),(968,960,1096,540,80,58),(560,1330,180,960,120,80)):D=join(D,cap(*c),46)
    return -D
def show(low):
    p=Page(2480,3508,(250,250,250) if low else VELLUM,8003,low,tex='Paper006',amt=1.);p.CREDIT=CREDIT;INK2=(74,44,26)
    if not low:yy,xx=np.mgrid[0:3508,0:2480].astype(np.float32);e=np.minimum.reduce([xx,yy,2480-xx,3508-yy]);tone(p,(1-.34*np.exp(-e/80)+.05*noise(3508,2480,300,4)).astype(np.float32))
    # a vine all the way round
    g=p.on((70,100,50));t=np.linspace(0,1,500)
    for a,b in(((140,140),(2340,140)),((2340,140),(2340,3368)),((2340,3368),(140,3368)),((140,3368),(140,140))):
        L=np.hypot(b[0]-a[0],b[1]-a[1]);ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L;n=round(L/320);s=24*np.sin(2*np.pi*n*t);P=[(a[0]+ux*L*q-uy*v,a[1]+uy*L*q+ux*v) for q,v in zip(t,s)];path(p,P,g,9)
        for i in range(2*n):
            q=(i+.5)/(2*n);x,y=a[0]+ux*L*q,a[1]+uy*L*q;sd=1 if i%2 else -1;A=np.arctan2(uy,ux)+sd*1.0
            lf=[(x+84*u*np.cos(A)-22*np.sin(np.pi*u)*w_*np.sin(A),y+84*u*np.sin(A)+22*np.sin(np.pi*u)*w_*np.cos(A)) for w_ in(1,-1) for u in(np.linspace(0,1,10) if w_>0 else np.linspace(1,0,10))];poly(p,lf,((92,128,62),(176,120,40))[i%3==0],.9,4)
    for x,y in((140,140),(2340,140),(140,3368),(2340,3368)):p.cut_dot(x,y,58,(150,34,30),p.on(INK2),6);acorn(p,x,y-2,1.3,p.on((250,230,170)))
    p.text(1240,430,"The High Aldwin's Test",'UncialAntiqua',210,p.on((150,34,30)),'ms',1940);p.text(1240,540,'FOR APPRENTICES. ONE QUESTION. ONE GO','MedievalSharp',84,p.on(INK2),'ms',1800)
    p.text(1240,720,'"The power to control the world','MedievalSharp',130,INK,'ms',1900);p.text(1240,870,'is in which finger?"','MedievalSharp',130,INK,'ms',1900)
    # the hand, inked and pressed
    w,h=1300,1640;x0,y0=560,960;f=hand_field(w,h)+5*noise(h,w,70,5)+1.6*noise(h,w,7,6);m=np.clip(f/3+.5,0,1);r=1+.0*f
    gr=.86+.16*np.sin(f*.42+1.1*noise(h,w,60,8))+.14*noise(h,w,7,9)+.14*noise(h,w,140,10)
    for P,wd in((curve([(330,1180),(520,1060),(800,1030),(960,1090)],14),13),(curve([(380,1290),(600,1180),(860,1220),(930,1290)],14),11),(curve([(600,1000),(520,1160),(520,1340),(600,1500)],14),13)):
        im=Image.new('L',(w,h),0);ImageDraw.Draw(im).line(P,fill=255,width=wd);gr=gr*(1-.85*blur(np.asarray(im,np.float32)/255,2))
    if low:p.paint((np.clip(1-np.abs(f)/5,0,1)).astype(np.float32),TONER,1.,x0,y0,False);p.paint((m*np.clip(gr,0,1)*.28).astype(np.float32),TONER,1.,x0,y0,False)
    else:p.paint((m*np.clip(gr,.05,1)).astype(np.float32),(112,52,32),.92,x0,y0,False)
    sk=p.on((40,60,110));H=lambda x,y,t_,a='m',z=112,w_=None,r_=-2:p.hand(x,y,t_,'GochiHand',z,sk,r_,int(x+y)%71,w_,a,bold=2)
    def to(P):sketch(p,curve(P,8),sk,7,int(P[0][0]))
    H(480,1180,'popular choice.',w_=560);H(480,1290,'no.');to([(620,1210),(740,1260),(880,1330)])
    H(1180,1090-40,'taller, still no',w_=620);to([(1180,1086),(1180,1130),(1182,1160)])
    H(1900,1240,'that one is',w_=520);H(1900,1350,'for rings');to([(1720,1270),(1600,1290),(1500,1300)])
    H(2010,1640,'too small');to([(1840,1610),(1760,1570),(1690,1530)])
    H(430,1800,'that is',w_=420);H(430,1910,'a thumb');to([(640,1870),(690,1880),(730,1900)])
    p.photo(S('willow'),(.1,0,.94,1),860,560,690,2930,-2.5,1.12,border=24,tapes=((-.92,-.92,34),(.92,-.92,-34)))
    H(1690,2660,'Willow had the right answer.',w_=940);H(1690,2780,'then he talked himself out of it',w_=940)
    p.text(1690,2960,'Willow, with dinner','UncialAntiqua',96,p.on((150,34,30)),'ms',940)
    # the answer, upside down
    for i,t_ in enumerate(('your own.','THE ANSWER, FOR THE IMPATIENT:')):p.text(1690,3070+i*90+(0 if i else -0),t_,'MedievalSharp',(104,56)[i],p.on(INK2),'ms',900,rot=180)
    return p.out('show-black' if low else 'show')
def band(p,x0,y0,x1,y1,vert=False):
    """a strip of red and gold weaving"""
    a,b,c,d=map(int,(x0,y0,x1,y1));wipe(p,a,b,c,d);p.block(a,b,c,d,(176,40,40),0,1.,5);w=(d-b) if vert else (c-a);t=(c-a) if vert else (d-b);s=t*.9;n=max(1,int(w/s));s=w/n
    for i in range(n):
        u,v=((a+c)/2,b+(i+.5)*s) if vert else (a+(i+.5)*s,(b+d)/2);poly(p,[(u,v-t*.30),(u+t*.30,v),(u,v+t*.30),(u-t*.30,v)],(246,232,196),1.,3);poly(p,[(u,v-t*.14),(u+t*.14,v),(u,v+t*.14),(u-t*.14,v)],(30,60,120),1.,0 if 0 else 2)
    e=p.on((236,190,70))
    p.lines([(a+4,b,a+4,d),(c-4,b,c-4,d)] if vert else [(a,b+4,c,b+4),(a,d-4,c,d-4)],e,7)
    if not p.low:yy,xx=np.mgrid[0:d-b,0:c-a].astype(np.float32);tone(p,(1+.10*np.sin(xx*1.05)*np.sin(yy*1.05)).astype(np.float32),a,b)
def front(p,k,c):
    wipe(p,0,0,CW,F)
    if p.low:p.box(4,4,CW-4,F-4,TONER,5)
    else:
        yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);tone(p,(1+.16*np.sin(xx*.74+.5*noise(F,CW,20,k))*np.sin(yy*.74+.5*noise(F,CW,20,k+5))+.07*noise(F,CW,4,k+1)+.10*noise(F,CW,170,k+2)).astype(np.float32))
    a,b=44,40;band(p,a,b,a+56,F-b,True);band(p,a+428,b,a+484,F-b,True);band(p,a,b,a+484,b+56);band(p,a,F-b-56,a+484,F-b)
    p.bleed(S(c['st']),crop(c,372/353),a+56,b+56,372,F-2*b-112,c.get('g',1.06),credit=False)
    # the cloth label
    L=[(590,186),(1122,180),(1126,346),(594,352)]
    if not p.low:p.draw(lambda d:d.polygon([(x+5,y+8) for x,y in L],fill=255),(0,0,0),.5,6)
    poly(p,L,(246,236,208),1.,6)
    for i in range(18):
        for (x,y) in((604+i*29,196-i*.33),(604+i*29,338-i*.33)):p.lines([(x,y,x+15,y)],p.on((150,34,30)),4)
    p.text(858,138,c['n'],'UncialAntiqua',58,p.on((246,226,170)),'ms',530);p.text(858,410,'HAND WOVEN. MIND THE SOUP','MedievalSharp',36,p.on((246,226,170)),'ms',520);band(p,580,446,CW-40,F-40)
    p.text(CW-40,F-14,SHORT,'CourierPrime-Regular',12,p.on((230,220,200)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(246,238,214),0,1.,0);p.block(0,0,CW,118,WOOL[k],0,1.,5);p.text(60,84,'A small magic','UncialAntiqua',66,p.on((246,216,130)),'ls',640);p.text(CW-60,80,c['n'],'MedievalSharp',48,p.on(VELLUM),'rs',440);job(p,c,60,160,1060,58,'IMFell',lead=1.2);p.text(60,506,'Tell nobody. Not even the brownies.','MedievalSharp',46,p.on(BLOOD),'ls',1060)
def card(p,n):
    c1=(BLOOD,MOSS)[n];c2=(MOSS,BLOOD)[n]
    p.text(90,240,'Shape shift','MedievalSharp',130,c1,'ls',1480)
    p.text(90,360,'CHANGE INTO AN ANIMAL, SLOWLY. GUESS WHAT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the sorcerer\'s mistake. Pick an animal from the list in secret and turn into it slowly, a little more each second, with no words. The first person to guess it scores, and so do you. Nobody gets it in a minute and nobody scores.','IMFell',48,1480,INK,1.28)
    L=['A goat','An owl','A pig','A crow','A tortoise','A possum']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'IMFell',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'ACORNS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,140,120),2)
        for q in range(5):acorn(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points scrubs the cauldron.','IMFell',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,(96,72,50),8040+k,tex='Paper006',amt=.9);p.CREDIT=SHORT;c=CAST[k];wood(p,0,0,IW,IH,(100,76,54),4,True,k+2,.11)
    def bill(q):
        if not q.low:yy,xx=np.mgrid[0:q.H,0:q.W].astype(np.float32);e=np.minimum.reduce([xx,yy,q.W-xx,q.H-yy]);tone(q,(1-.36*np.exp(-e/46)+.05*noise(q.H,q.W,140,k)).astype(np.float32))
        K=(44,26,16);R=(150,34,30);q.box(40,46,q.W-40,q.H-40,K,7);q.box(54,60,q.W-54,q.H-54,K,2)
        q.text(q.W//2,190,'Nelwyn Fair','UncialAntiqua',140,R,'ms',780);q.text(q.W//2,262,'SEE THE PIG. THEN DO NOT SEE THE PIG','MedievalSharp',44,K,'ms',780)
        q.text(q.W//2,1104,'A PLACE BY THE FIRE FOR','MedievalSharp',44,K,'ms',740);q.lines([(110,1250,q.W-110,1250)],K,3)
        for y,s in((1376,'HOST'),(1482,'WHEN')):q.text(90,y,s,'MedievalSharp',46,R,'ls',200);q.lines([(290,y+30,q.W-90,y+30)],K,3)
        q.text(q.W//2,1590,'Willow, with dinner. Harvest cheer provided','MedievalSharp',44,K,'ms',760)
    p.slip(540,945,940,1680,(.6,-.6,.5,-.5,.6,-.5)[k]*0,(238,224,188),bill,8050+k,True)
    w,h=760,700;p.cut(S(c['st']),crop(c,w/h,True),w,h,540,750,lambda d,a,b:d.rectangle((0,0,a,b),fill=255),0,c.get('g',1.06),credit=True);p.box(540-w//2-4,750-h//2-4,540+w//2+4,750+h//2+4,(44,26,16),9)
    for x,y in((118,150),(962,150),(118,1742),(962,1742)):ball(p,x,y,17,(150,150,156))
    return p
TABLE=(60,44,30);ORDER="acorn bites|harvest bread|beef stew|crackling pork|blackberry tart|berry tartlets|apple punch"
META={'host':'a farmer and would-be sorcerer from a very small village','door':('Door sign: do not feed','Madmartigan in his cage at the crossroads, with a board hung underneath. Do not believe him either'),'show':("The High Aldwin's test",'A big inked hand on vellum with one question, every wrong answer marked, and the right one upside down'),'place':('Nelwyn tunic place cards','Six wool tunics with red and gold weaving round the photo, and a small magic on the back'),'game':('Shape shift','Turn slowly into a secret animal with no words until someone guesses, then acorns for the food'),'whole':"The Willow kit laid out flat: a cage door sign, the High Aldwin's test, woven tunic place cards, a shape shift game card and a village fair bill invite",'inside':['The cage at the crossroads for the door',"The High Aldwin's test",'A woven tunic and a small magic for each guest','A shape shift card for the table',"A village fair bill for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
