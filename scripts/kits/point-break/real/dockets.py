"""Food flags: order dockets off a pad, one per dish, to spike on a skewer. Scanned paper, printed form, ballpoint."""
from sheet import *
import math
DW,DH=742,1380;X=[88,870,1652];Y=[190,1800]
STOCK=dict(green=(214,234,222),yellow=(150,226,243),pink=(196,196,240),white=(228,238,242))   # BGR
def fp(n,s):
    f=fnt(n,s)
    return f
def printed(M,t,x,y,size,font='Oswald',anchor='la',sp=0):
    im=Image.fromarray(M);d=ImageDraw.Draw(im);f=fnt(font,size)
    if sp:
        for c in t:d.text((x,y),c,font=f,fill=255,anchor='la');x+=f.getlength(c)+sp
    else:d.text((x,y),t,font=f,fill=255,anchor=anchor)
    return np.asarray(im).copy()
def docket(k,stock,no,colour=True):
    """the blank off the pad"""
    P=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P=1+(P/P.mean()-1)*.5;P=np.rot90(P,1)[20+k*23:,k*41:];P=np.tile(P,(2,2,1))[:DH,:DW]
    p=P*np.array(STOCK[stock],np.float32)*(1+.008*noise(DH,DW,240,k+7))[...,None]
    if not colour:p=np.full((DH,DW,3),255,np.float32)
    M=np.zeros((DH,DW),np.uint8);r=lambda x0,y0,x1,y1:cv2.rectangle(M,(x0,y0),(x1,y1),255,-1)
    M=printed(M,'GUEST CHECK',38,62,74,'LeagueGothic',sp=7)
    for i,(t,x0,x1) in enumerate((('DATE',38,210),('TABLE',210,400),('GUESTS',400,540),('SERVER',540,704))):
        M=printed(M,t,x0+10,172,17);r=lambda x0,y0,x1,y1:cv2.rectangle(M,(x0,y0),(x1,y1),255,-1);r(x1-1,166,x1+1,262);
        if i==0:r(37,166,39,262)
    r=lambda x0,y0,x1,y1:cv2.rectangle(M,(x0,y0),(x1,y1),255,-1)
    r(38,164,704,167);r(38,260,704,265)
    for q in range(10):yy=265+(q+1)*86;r(38,yy-1,704,yy+1)
    r(37,265,39,265+10*86);r(702,265,704,265+10*86);r(122,265,124,265+10*86);r(566,265,569,265+10*86);r(648,265,649,265+10*86)
    ty=265+9*86;r(38,ty-2,704,ty+2);M=printed(M,'TOTAL',470,ty+26,30);M=printed(M,'THANK YOU, CALL AGAIN',38,1156,30,sp=2)
    M=printed(M,'KEEP THIS COPY' if stock!='green' else 'KITCHEN COPY',38,1206,18,sp=1)
    # cheap offset print: thin in places and never quite square
    m=blur(M.astype(np.float32)/255,.75);m*=np.clip(.93+.12*noise(DH,DW,3,k+20)+.08*noise(DH,DW,120,k+21),.35,1);A=cv2.getRotationMatrix2D((DW/2,DH/2),(-.35,.25,-.2,.4,-.3,.15)[k],1);m=cv2.warpAffine(m,A,(DW,DH))
    col=dict(green=(38,104,74),yellow=(52,84,70),pink=(70,72,96),white=(38,104,74))[stock];ink(p,m,col if colour else (40,40,40),.86)
    n=np.zeros((DH,DW),np.uint8);n=printed(n,no,704,74,58,'CourierPrime-Regular',anchor='ra');n=blur(n.astype(np.float32)/255,1.0)*np.clip(1+.25*noise(DH,DW,4,k+30),.3,1);ink(p,cv2.warpAffine(n,cv2.getRotationMatrix2D((600,100),(1.2,-.8,.6,-1.4,.9,-.5)[k],1),(DW,DH)),(196,40,34) if colour else (40,40,40),.88)
    # torn off along the perforation
    x=np.arange(DW);ph=(x%19)/19;edge=9+5*np.abs(ph-.5)*2+1.6*noise(1,DW,3,k+40)[0]+3*noise(1,DW,60,k+41)[0];yy=np.arange(DH)[:,None];a=np.clip(yy-edge,0,1).astype(np.float32)
    p*=(1-.10*np.exp(-np.clip(yy-edge,0,None)/3))[...,None]
    # folded once in an apron pocket
    fy=(690,0,620,730,0,660)[k]
    if fy:d=yy-fy-1.6*noise(DH,DW,90,k+50);p*=(1-.060*np.exp(-((d-5)/6)**2)+.035*np.exp(-((d+5)/6)**2))[...,None]
    return p,a
def grease(p,spots,seed):
    """oil soaking into paper: soft round marks, only a shade darker, with a few spatters off to one side"""
    h,w=p.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);r=np.random.default_rng(seed);fib=noise(h,w,2.2,seed)*.10+noise(h,w,14,seed+1)*.10
    dep=np.zeros((h,w),np.float32)
    def spot(cx,cy,rad,o,el=1.,an=0.):
        c,q=math.cos(an),math.sin(an);u=(xx-cx)*c+(yy-cy)*q;v=(-(xx-cx)*q+(yy-cy)*c)*el
        th=np.arctan2(v,u);wob=1+sum(a*np.cos(k*th+ph) for k,a,ph in w3);d=np.hypot(u,v)/(rad*wob)
        m=1/(1+np.exp(np.clip((d-1)*min(26,rad*.55),-40,40)));np.maximum(dep,m*o*(.80+.20*np.clip(d,0,1)**3+fib*.6),out=dep)
    for cx,cy,rad,o in spots:
        w3=[(k,r.normal(0,.045),r.uniform(0,6.28)) for k in(1,2,3,4,5)];an=r.uniform(0,3.1);spot(cx,cy,rad*.62,o,r.uniform(1.05,1.45),an)
        for _ in range(int(3+rad/16)):
            w3=[(2,r.normal(0,.08),r.uniform(0,6.28))];dist=rad*r.uniform(.8,2.0);t=an+r.normal(0,.5)+(3.14 if r.random()<.25 else 0);spot(cx+dist*math.cos(t),cy+dist*math.sin(t),r.uniform(2.5,4+rad*.075),o*r.uniform(.6,1.),r.uniform(1,1.3),t)
    dep=np.clip(dep,0,1)[...,None];p*=1-dep*np.array([.235,.135,.105],np.float32)
def fitlines(t,font,size,wmax):
    f=fnt(font,size);out=[];l=''
    for w in t.split():
        n=(l+' '+w).strip()
        if f.getlength(n)>wmax and l:out.append(l);l=w
        else:l=n
    return out+[l]
INK=dict(blue=(26,52,138),black=(34,34,42),red=(168,34,40),pencil=(74,74,78))
D=[dict(st='green',no='30412',tb='beach',g='6',sv='Tyler',f='ReenieBeanie',s=128,c='blue',q='1',dish='Beach bonfire shrimp',note=['to share','send napkins','lots'],tot='',sp=[(560,850,120,.9),(610,985,46,.8)]),
 dict(st='yellow',no='30413',tb='van',g='4',sv='Tyler',f='ReenieBeanie',s=128,c='blue',q='4',dish="Bodhi's surf shack fish tacos",note=['extra lime','says he will','fix me up later'],tot='',sp=[(150,1010,84,.8)]),
 dict(st='green',no='00217',tb='to go',g='2',sv='Sal',f='NothingYouCouldDo',s=80,c='black',q='2',dish="Utah's meatball subs",note=['TWO of them','big guy in the car','keeps yelling'],tot='19.91',sp=[(480,870,150,1.),(250,985,80,.95),(610,690,34,.8)]),
 dict(st='pink',no='41877',tb='4',g='4',sv='Dot',f='WaitingfortheSunrise',s=96,c='black',q='1',dish='Reagan banana split',note=['4 spoons','all in nice suits','would not take','the masks off'],tot='',sp=[(600,930,60,.7)]),
 dict(st='white',no='30420',tb='bar',g='6',sv='Tyler',f='ReenieBeanie',s=124,c='blue',q='6',dish='Ex-Presidents tequila and lime margaritas',note=['salt on all','last round. ha'],tot='',sp=[(220,1010,96,.42)]),
 dict(st='yellow',no='00218',tb='Harp',g='1',sv='Sal',f='NothingYouCouldDo',s=80,c='black',q='0',dish='Nothing for Agent Harp',note=['he is working','so should you be'],tot='0.00',sp=[(590,900,70,.8)])]
def page(ds,out):
    C=np.full((H,W,3),255,np.float32)
    for k,d in enumerate(ds):
        x,y=X[k%3],Y[k//3];p,a=docket(k,d['st'],d['no']);grease(p,d['sp'],k*50+9);C[y:y+DH,x:x+DW]=C[y:y+DH,x:x+DW]*(1-a[...,None])+p*a[...,None]
        c=INK[d['c']];f,s=d['f'],d['s'];w=lambda t,px,py,sz,rot,sd,op=.93,col=c,lead=.86:pen(C,t,x+px-40,y+py,sz,f,col,rot,sd+k*100,lead=lead,op=op)
        bl=lambda sz,t:int(t-(20+sz*.2+fnt(f,sz).getmetrics()[0]))      # y that sets the writing on a line
        sm=int(s*.60)
        for t_,px,q_,sd in((d['tb'],222,1.5,1),(d['g'],446,0,2),(d['sv'],552,2,3)):w([t_],px,bl(sm,250),sm,q_,sd)
        ls=fitlines(d['dish'],f,s,452);lead=86/s;n=len(ls)
        w([d['q']],62,bl(s,346),s,1,4,.96);w(ls,130,bl(s,346),s,.9,5,.96,lead=lead);w(ls,131,bl(s,346)+1,s,.9,5,.7,lead=lead)
        ns=int(s*.74);w(d['note'],152,bl(ns,346+86*n+(40 if n<4 else 4)),ns,1.6,6,op=.84,lead=80/ns)
        if d['tot']:w([d['tot']],560,bl(ns,265+10*86-16),ns,1,7)
    # what Sal thought of the order: ringed twice
    if len(ds)>2:
        t=np.linspace(-.4,12.2,150);cx,cy=X[2]+88,Y[0]+318
        m=np.zeros((H,W),np.float32);P=[(cx+(42+4*math.sin(q*1.7)+q*.5)*math.cos(q),cy+(50-3*math.cos(q*1.3)+q*.5)*math.sin(q)) for q in t]
        for u,v in zip(P,P[1:]):cv2.line(m,tuple(int(i*8) for i in u),tuple(int(i*8) for i in v),1.,4,cv2.LINE_AA,3)
        ink(C,np.clip(blur(m,.8)*1.2,0,1)*np.clip(1+.2*noise(H,W,6,3),.3,1),INK['red'],.88)
    # spike marks: two small slits' worth of guide, top and bottom
    G=np.zeros((H,W),np.float32)
    for k in range(len(ds)):
        x,y=X[k%3]+DW//2,Y[k//3]
        for yy in(y+44,y+DH-62):cv2.line(G,(x-11,yy),(x+11,yy),1.,2,cv2.LINE_AA);cv2.line(G,(x,yy-11),(x,yy+11),1.,2,cv2.LINE_AA)
    ink(C,G,(110,110,110),.7)
    im=Image.fromarray(np.clip(C,0,255).astype(np.uint8)[...,::-1]);dr=ImageDraw.Draw(im);dr.text((W/2,Y[1]+DH+58),'Cut them out. Push a skewer through both crosses, spike it in the food, keep the paper up off the plate.',font=fnt('CourierPrime-Regular',34),fill=(70,70,70),anchor='mm')
    im.save(out)
if __name__=='__main__':page(D,'out/dockets.png')
