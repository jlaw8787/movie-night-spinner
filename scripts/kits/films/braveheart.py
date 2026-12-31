"""Braveheart (1995). A Scottish commoner leads his country in a rebellion against the English king.
Showpiece: the thistle cloth, stitched by hand. Door: hold, hold, hold, in blue war paint. Place: a plaid held by a round brooch. Game: Highland games at the table, a napkin toss, a coin slide and a long hum. Invite: a secret note with a stitched thistle on it."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Braveheart (1995)";KEY='braveheart-1995';PRE='bh'
STILLS={'wallace':(44,),'murron':(41,),'isabelle':(12,),'king':(42,),'thistle':(20,),'sword':(7,),'basket':(31,)
}
CREDIT="Braveheart (1995), Icon Productions and The Ladd Company. Still via TMDB.";SHORT='Braveheart (1995). Still via TMDB.'
INK=(22,26,24);BLUE=(40,80,150);HEATHER=(130,70,130);MOSS=(70,100,60);CREAM=(242,238,226);DARK=(20,28,30);LBLUE=(150,186,236);LHEATH=(214,170,220)
S=lambda i:f'bh-{i}'
WOAD=(38,78,140);LINEN=(226,214,188);FLAX=(170,150,112);STEM=(74,100,58);PURP=(126,60,130);PARCH=(232,214,172);IRON=(150,146,138);RUST=(120,50,34)
PLAID=(((60,76,52),(130,40,36),(214,190,110)),((96,40,50),(40,60,50),(220,200,150)),((36,60,110),(150,40,44),(230,210,150)),((120,34,34),(30,30,34),(220,180,80)),((84,56,100),(50,84,60),(214,200,160)),((70,80,84),(40,44,60),(190,160,110)))
stock=lambda k:PLAID[k][0]
NAME=dict(x=620,y=270,w=470,s=116)
FIELDS=dict(guest=dict(x=540,y=580,w=740,s=132,f='felt',rot=-1,col=[60,34,24],a='m'),host=dict(x=400,y=1470,w=520,s=96,col=[60,34,24]),day=dict(x=400,y=1586,w=310,s=96,col=[60,34,24]),time=dict(x=740,y=1586,w=200,s=96,col=[60,34,24]))
CAST=[dict(n='Wallace',st='wallace',f=(.65,.42,.84),job='You inspire the troops. Give the table a rousing speech about how good dessert is going to be.'),
 dict(n='Murron',st='murron',f=(.53,.4,.76),job='You are kind and brave. Make sure the quietest person at the table gets heard.'),
 dict(n='Isabelle',st='isabelle',f=(.46,.37,.74),job='You are royal but on the people\'s side. Quietly pass the best bits to someone who deserves them.'),
 dict(n='The King',st='king',f=(.655,.46,.92),job='You love being in charge. Make one silly royal rule for the table and stick to it.'),
 dict(n='The Thistle',st='thistle',f=(.43,.42,.8),g=1.5,job='You are small but tough. Refuse help with anything tonight, politely.'),
 dict(n='The Sword',st='sword',f=(.76,.54,.9),job='You are very tall and very quiet. Stand up straight whenever someone tells a brave story.')]
GSTOCK=[CREAM,(232,236,224)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def thistle(p,x,y,s=1.):
    """a little thistle, for scores"""
    p.draw(lambda d:d.ellipse((x-10*s,y-8*s,x+10*s,y+12*s),outline=255,width=3),INK,1.)
    p.lines([(x-10*s,y-8*s,x-12*s,y-24*s),(x-4*s,y-8*s,x-4*s,y-26*s),(x+4*s,y-8*s,x+4*s,y-26*s),(x+10*s,y-8*s,x+12*s,y-24*s),(x,y+12*s,x,y+28*s),(x,y+20*s,x+10*s,y+14*s),(x,y+22*s,x-10*s,y+16*s)],INK,3)
EV=[('Napkin toss','Screw up a napkin and throw it. Furthest throw that stays on the table wins.'),('Coin slide','Flick a coin along the table. Closest to the edge without falling off wins.'),('The long hum','Hum one note like a set of bagpipes. Longest hum wins.'),('Oatcake stack','Stack crackers one handed. Tallest tower in thirty seconds wins.')]
def card(p,n):
    c1=(BLUE,HEATHER)[n];c2=(HEATHER,BLUE)[n]
    p.text(90,240,'Highland games','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'FOUR EVENTS. ONE CHAMPION','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone takes part in every event. The winner of each event scores three points, second place scores one. Play all four events. The highest score is the champion of the clans.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,(t,d) in enumerate(EV):
        y=760+i*150;p.text(110,y,t,'Oswald',44,c2,'ls',600,wt=600);p.para(110,y+20,d,'BarlowCondensed-Medium',38,1400,INK,1.2)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'THISTLES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,160,150),2)
        for q in range(5):thistle(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score washes up for the whole clan.','BarlowCondensed-Medium',42,INK,'ls',1480)
def weave(p,s=9,op=.10):
    """threads across and down"""
    if p.low:return
    y=np.arange(p.H);x=np.arange(p.W);a=(np.sin(y*2*np.pi/s)[:,None]*(.6+.4*noise(p.H,p.W,40,p.seed))+np.sin(x*2*np.pi/s)[None]*(.6+.4*noise(p.H,p.W,44,p.seed+1)));p.C*=(1+op*.5*a)[...,None]
def stitch(p,M,col,x0,y0,g=16,w=6):
    """cross stitch. M is a small mask, one square for each stitch"""
    r=np.random.default_rng(int(M.sum())%999);J,I=np.nonzero(M>.5)
    if not len(J):return
    c=p.on(col);dk=tuple(int(v*.72) for v in col)
    j=r.normal(0,.7,(len(J),4));P=[(x0+i*g,y0+k*g) for k,i in zip(J,I)]
    if not p.low:p.draw(lambda d:[d.line((x+3,y+g+1,x+g+1,y+3),fill=255,width=w) for x,y in P],(60,46,30),.25,2.5)
    p.draw(lambda d:[d.line((x+1+a,y+1+b,x+g-2,y+g-2),fill=255,width=w) for (x,y),(a,b,_,_) in zip(P,j)],dk if not p.low else TONER,.95);p.draw(lambda d:[d.line((x+g-2+a,y+1+b,x+1,y+g-2),fill=255,width=w) for (x,y),(_,_,a,b) in zip(P,j)],c,.98)
def grid(w,h,fn):
    m=Image.new('L',(w*4,h*4),0);fn(ImageDraw.Draw(m));return np.asarray(m.resize((w,h),Image.BOX),np.float32)/255
def words(t,size=16,font='VT323'):
    f=ft(font,size);out=[]
    for c in t:          # one letter at a time. The font's own M closes up into an N at this size, so that one is set by hand
        m=Image.new('1',(int(f.getlength(c)),size+4),0);ImageDraw.Draw(m).text((0,0),c,font=f,fill=1);a=np.array(m,np.float32)
        if c=='M':
            q=Image.new('1',(8,size+4),0);ImageDraw.Draw(q).text((0,0),'H',font=f,fill=1);r=np.nonzero(np.array(q).any(1))[0];y0,y1=r[0],r[-1];a=np.zeros((size+4,12),np.float32);a[y0:y1+1,0:2]=1;a[y0:y1+1,8:10]=1
            for i in range(4):a[y0+1+i:y0+3+i,1+i:3+i]=1;a[y0+1+i:y0+3+i,7-i:9-i]=1
        out.append(a)
    return np.hstack(out)
def thistle_stitch(p,x0,y0,g,w=6):
    """82 squares wide, 96 high"""
    q=4;T=lambda P:[(a*q,b*q) for a,b in P]
    stem=grid(82,96,lambda d:(d.line(T([(41,46),(42,64),(39,80),(41,95)]),fill=255,width=11),d.polygon(T([(40,74),(30,66),(26,58),(20,60),(16,52),(9,54),(4,46),(12,48),(16,44),(22,50),(27,47),(32,56),(38,58),(41,68)]),fill=255),d.polygon(T([(41,86),(52,78),(55,69),(62,71),(66,63),(73,65),(79,57),(71,58),(66,54),(60,60),(54,57),(49,67),(43,70),(40,80)]),fill=255)))
    bulb=grid(82,96,lambda d:d.ellipse((27*q,26*q,55*q,50*q),fill=255));scale=grid(82,96,lambda d:[d.line(T([(a,30),(b,48)]),fill=255,width=4) for a,b in((30,44),(37,51),(44,56),(52,38),(45,31),(38,26))])*bulb
    tuft=grid(82,96,lambda d:[d.polygon(T([(33+i*2.2,30),(37+i*2.2,30),(c+3,t+1),(c,t),(c-2,t+4)]),fill=255) for i,(c,t) in enumerate(((16,10),(23,5),(31,2),(40,0),(49,2),(57,5),(65,10)))]);hi=grid(82,96,lambda d:[d.line(T([(40,28),(c,t+6)]),fill=255,width=4) for c,t in((23,8),(36,2),(52,4),(61,9))])
    tuft=tuft*(bulb<.5);
    for M,c in((stem*(bulb<.5),STEM),(bulb*(scale<.5),(104,128,76)),(scale,(56,78,46)),(tuft*(hi<.5),PURP),(tuft*hi,(178,110,186))):stitch(p,M,c,x0,y0,g,w)
def daub(p,x,y,w,h,col,seed,op=.92):
    """paint put on with fingers"""
    if p.low:return
    n=noise(h,w,3,seed);s=cv2.resize(noise(h,40,5,seed+1),(w,h));s=cv2.GaussianBlur(noise(h,w,4,seed+2),(0,0),sigmaX=90,sigmaY=1.6);s=s/s.std();yy,xx=np.mgrid[0:h,0:w].astype(np.float32);e=np.minimum.reduce([xx/60+.5*noise(h,w,30,seed+3)*.6,(w-xx)/190+.35*s,(w-xx)/50+.5*s-.9*(xx>w-160),yy/16+.4*noise(h,w,60,seed+4),(h-yy)/16+.4*noise(h,w,60,seed+5)]);p.paint(np.clip(e,0,1)*np.clip(.86+.2*s+.05*n,0,1),col,op,x,y,False)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (222,212,190),4901,low,amt=1.3,tex='Paper006');p.CREDIT=CREDIT;W=p.on((240,236,224))
    p.bleed(S('wallace'),(0,0,1,1),0,0,2480,1395,1.06);wipe(p,0,1395,2480,3508)
    for i,(t,s,y,h,x,wd) in enumerate((('HOLD.',270,1700,300,70,1240),('HOLD.',360,2080,390,70,1640),('HOLD!',500,2620,540,70,2340))):daub(p,x,y-h+40,wd,h,WOAD,i*7+3);p.text(x+130,y-(h-s)*.08,t,'Bevan',s,W,'ls',wd-260)
    p.text(1500,1660,'The door.','Bevan',110,p.on(INK),'ls',860);p.text(1820,2030,'The lift.','Bevan',100,p.on(INK),'ls',560)
    p.text(1240,2900,'Now you may eat.','Bevan',230,p.on(RUST),'ms',2200)
    p.text(1240,3060,'Face paint optional. Napkins are not.','BarlowCondensed-Medium',112,INK,'ms',2100)
    p.block(0,3190,2480,3508,(24,34,46),0,1.);p.text(1240,3392,'BRAVEHEART TONIGHT, WITH DINNER','Bevan',124,p.on((226,214,188)),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else LINEN,4903,low,amt=1.2,tex='Paper006',folds=(1180,2340));p.CREDIT=CREDIT;weave(p,9,.16)
    if not low:
        for x,y,w,h,s in((300,3000,900,700,2),(2200,700,800,900,6)):smudge(p,x,y,w,h,(150,120,70),s,.28)
    g=16;N=(2480//g,3508//g);bd=np.zeros((N[1],N[0]),np.float32)
    for y0,y1,x0,x1 in((5,N[1]-6,5,N[0]-6),):
        bd[y0,x0:x1+1]=1;bd[y1,x0:x1+1]=1;bd[y0:y1+1,x0]=1;bd[y0:y1+1,x1]=1
    z=np.zeros_like(bd)
    for x in range(8,N[0]-8):
        o=abs((x-8)%8-4);z[8+o,x]=1;z[N[1]-9-o,x]=1
    for y in range(12,N[1]-12):
        o=abs((y-12)%8-4);z[y,8+o]=1;z[y,N[0]-9-o]=1
    stitch(p,bd,WOAD,0,0,g);stitch(p,z,PURP,0,0,g)
    def line(t,y,col,size=16,k=1):
        m=words(t.upper(),size);m=np.kron(m,np.ones((k,k),np.float32));stitch(p,m,col,(2480-m.shape[1]*g)//2,y,g)
    line('"Every man dies.',330,WOAD);line('Not every man',560,WOAD);line('really lives."',790,WOAD)
    thistle_stitch(p,2480//2-41*16,1060,16)
    def ph(i,cr,w,h,x,y,r):
        p.photo(S(i),cr,w,h,x,y,r,1.35 if i=='thistle' else 1.05,border=26)
        a=np.radians(-r);R=lambda u,v:(x+u*np.cos(a)-v*np.sin(a),y+u*np.sin(a)+v*np.cos(a))      # held on by a stitch over each corner
        for sx in(-1,1):
            for sy in(-1,1):
                for q in(0,16,32):
                    A=R(sx*(w/2+38-q*.2),sy*(h/2-34-q));B_=R(sx*(w/2-34-q),sy*(h/2+38-q*.2));p.lines([A+B_],p.on(WOAD),7)
    ph('thistle',(0,.05,.94,.95),900,500,720,2960,-1.4);ph('basket',(.06,0,.94,.96),900,560,1750,2930,1.6)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    a,b,l=PLAID[k]
    if not p.low:
        for x in range(-40,CW,236):p.block(x,0,x+96,F,b,0,.5,0);p.block(x+150,0,x+160,F,l,0,.5,0);p.block(x+172,0,x+178,F,l,0,.4,0)
        for y in range(-60,F,236):p.block(0,y,CW,y+96,b,0,.5,0);p.block(0,y+150,CW,y+160,l,0,.5,0);p.block(0,y+172,CW,y+178,l,0,.4,0)
        q=((np.arange(CW)[None]+np.arange(F)[:,None])%8<4);p.C*=(1+.07*(q*2-1.))[...,None]
    I=IRON if not p.low else WHITE;poly(p,[(36,446),(536,72),(566,66),(548,90),(48,462)],(196,192,182),1.,4);p.cut_dot(42,454,26,I,INK,5);p.cut_dot(300,F//2,214,I,INK,6);p.cut_dot(300,F//2,176,(90,86,80) if not p.low else WHITE,INK,4)
    p.cut(S(c['st']),face(c['f'],1.),342,342,300,F//2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.08))
    for t in np.linspace(0,2*np.pi,17)[:16]:p.cut_dot(300+195*np.cos(t),F//2+195*np.sin(t),8,(110,106,98) if not p.low else INK,INK,2)
    p.block(570,96,1140,474,(238,228,204),6,1.);p.lines([(588,y,602,y) for y in range(120,460,24)],p.on(FLAX),4);p.lines([(1108,y,1122,y) for y in range(120,460,24)],p.on(FLAX),4)
    p.lines([(620,296,1090,296)],p.on(FLAX),5);p.text(855,380,c['n'],'IMFellSC',88,INK,'ms',470);p.text(855,440,'of this table, and proud of it','IMFell',44,p.on(RUST),'ms',470);p.text(CW-40,F-26,SHORT,'CourierPrime-Regular',14,p.on((240,232,212)),'rs')
def back(p,k,c):
    a,b,l=PLAID[k];p.block(0,0,CW,F,PARCH,0,1.,0);p.block(0,0,CW,40,a,0,1.,4);p.block(0,F-40,CW,F,a,0,1.,4);p.block(0,14,CW,24,l,0,1.,0);p.block(0,F-24,CW,F-14,l,0,1.,0)
    p.text(60,142,'A secret of the clan','IMFellSC',76,p.on(WOAD),'ls',680);p.text(CW-60,142,c['n'],'BarlowCondensed-Bold',48,INK,'rs',360);p.lines([(60,168,CW-60,168)],p.on(RUST),4);job(p,c,60,202,1060,58,'BarlowCondensed-Medium',lead=1.24);p.text(60,476,'Tell nobody at the table, not even under questioning.','BarlowCondensed-Medium',46,p.on(RUST),'ls',1060)
def invite(k):
    p=Page(IW,IH,PARCH,4940+k,tex='Paper006',amt=1.3,folds=(640,1290));p.CREDIT=SHORT;K=(60,34,24)
    smudge(p,540,40,1500,220,(130,90,40),k+2,.4);smudge(p,540,1890,1500,220,(130,90,40),k+5,.4)
    p.slip(540,240,440,400,(-3,2,-2,3,-2,2)[k],LINEN,lambda q:(weave(q,7,.16),thistle_stitch(q,56,16,4,2),q.box(14,14,q.W-14,q.H-14,FLAX,3)),k+3)
    p.lines([(170,612,910,612)],K,4);p.text(540,712,'come after dark. tell nobody.','IMFell',84,K,'ms',860)
    c=CAST[k];p.photo(S(c['st']),face(c['f'],1.22),680,540,540,1052,(-1.4,1.2,-1,1.4,-1.2,1)[k],c.get('g',1.06),border=16)
    for y,s in((1468,'from'),(1584,'on')):p.text(120,y,s,'IMFell',78,K,'ls');p.lines([(390,y+24,960,y+24)],K,3)
    p.text(540,1724,'Braveheart, after dinner','IMFellSC',88,WOAD,'ms',880);p.text(540,1800,'Bring a cup and a strong voice.','IMFell',58,K,'ms',800);return p
TABLE=(26,34,40);ORDER="haggis bon bons|oatcakes|smoked salmon|Scotch broth|venison|bramble crowdie|heather drink";ORDER="haggis bon bons|oatcakes|smoked salmon|Scotch broth|venison|bramble crowdie|heather drink"
META={'host':'the clan chief in the Highlands','door':('Door sign: hold, hold, hold','Wallace in blue war paint from the film, over three orders to hold that get louder. Now you may eat.'),'show':('The thistle cloth','A square of linen with a thistle, a border and one great line all worked in cross stitch, with two stills sewn on at the corners'),'place':('Plaid and brooch place cards','Six plaids, each its own colours, pinned with a round iron brooch that holds the photo, and a secret of the clan on the back'),'game':('Highland games','Four silly table events, a napkin toss, a coin slide, a long hum and a cracker stack, then thistles for the food'),'whole':'The Braveheart kit laid out flat: a war paint door sign, the thistle cloth, plaid and brooch place cards, a Highland games card and a secret note invite','inside':['Three orders to hold for the door','The thistle cloth, stitched by hand','A plaid, a brooch and a clan secret for each guest','A Highland games card for the table',"A secret note for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
