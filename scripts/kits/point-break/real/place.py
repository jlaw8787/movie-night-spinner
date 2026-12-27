"""Place cards: file index cards. Real stills as telephoto prints, scanned paper and tape. Fold on the middle line."""
from sheet import *
import sheet
CW,CH=1180,1090;F=CH//2;X0=(W-2*CW)//2;Y0=70
def tele(i,crop,w,h,seed,soft=1.0,gain=1.0,gam=1.0):
    """35mm black and white, long lens, pushed two stops and printed in a hurry"""
    g=cv2.cvtColor(rd(f'src/{i}.jpg'),cv2.COLOR_BGR2GRAY);x0,y0,x1,y1=[int(v*s) for v,s in zip(crop,(g.shape[1],g.shape[0])*2)]
    a=cv2.resize(g[y0:y1,x0:x1],(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255;lo,hi=np.percentile(a,(2,98));a=np.clip((a-lo)/(hi-lo),0,1.1)*gain
    a=blur(a,soft);a=np.clip(a,0,1)**gam;a=a*a*(3-2*a)*.62+a*.38
    n=.75*noise(h,w,1.5,seed)+.55*noise(h,w,2.6,seed+1);a=a+n*(.030+.085*np.sqrt(np.clip(a*(1-a),0,1)))
    yy,xx=np.mgrid[0:h,0:w];r2=((xx/w-.5)**2+(yy/h-.5)**2)*4;a=a*(1-.13*r2)+.02*noise(h,w,260,seed+2)
    return .070+.84*np.clip(a,0,1)
def tprint(b,seed,crease=None):
    h,w=b.shape;bd=20;P=np.ones((h+2*bd,w+2*bd),np.float32)*.93+.006*noise(h+2*bd,w+2*bd,2.2,seed+5);e=np.zeros_like(P);ox,oy=bd+seed%5-2,bd+seed%3-1;e[oy:oy+h,ox:ox+w]=1;e=blur(e,.8);f=np.zeros_like(P);f[oy:oy+h,ox:ox+w]=b;f=cv2.dilate(f*(f>0),np.ones((3,3)))*(f==0)+f;P=P*(1-e)+f*e
    hh,ww=P.shape;q=cv2.resize(cv2.cvtColor(rd(T+'Fingerprints006/Fingerprints006_2K-JPG_Opacity.jpg'),cv2.COLOR_BGR2GRAY)[seed*9%900:,seed*13%900:],(ww,hh)).astype(np.float32)/255;P+=.12*q*(.9-P)
    yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32)
    if crease:
        x0,y0,x1,y1=crease;nx,ny=-(y1-y0),x1-x0;L=np.hypot(nx,ny);dd=((xx-x0)*nx+(yy-y0)*ny)/L+1.6*noise(hh,ww,40,seed+8);P=P*(1-.09*np.exp(-((dd-6)/6)**2));c=np.exp(-(dd/1.2)**2)*(noise(hh,ww,8,seed+9)>-.4)*.7;P=P*(1-c)+.92*c
    d=np.minimum.reduce([xx,yy,ww-1-xx,hh-1-yy]);P-=.06*np.exp(-d/3.5)
    return np.clip(np.dstack([P*.90,P*.968,P]),0,1)*255,np.ones_like(P)
def marker(C,text,x,y,wmax,seed,rot=-2,size=150):
    """black felt pen, a bit dry at the ends"""
    r=np.random.default_rng(seed);f=fnt('../../pbk/fonts/covered-by-your-grace',size)
    while f.getlength(text)*1.04>wmax and size>40:size-=3;f=fnt('../../pbk/fonts/covered-by-your-grace',size)
    M=np.zeros((int(size*1.9),wmax+160),np.float32);xx=40
    for c in text:
        im=Image.new('L',(int(size*1.5),int(size*1.8)),0);ImageDraw.Draw(im).text((size*.3,size*.25),c,font=f,fill=255);g=np.asarray(im,np.float32)/255;g=cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(2,size//34),)*2))
        q=cv2.getRotationMatrix2D((size*.6,size*.8),r.normal(0,2.2),r.uniform(.95,1.06));q[1,2]+=r.normal(0,size*.02);g=cv2.warpAffine(g,q,(g.shape[1],g.shape[0]));X=max(0,int(xx-size*.3));s=M[:g.shape[0],X:X+g.shape[1]];np.maximum(s,g[:s.shape[0],:s.shape[1]],out=s);xx+=f.getlength(c)*r.uniform(.98,1.05)
    M=np.clip(blur(M,1.1)*1.5-.22,0,1);A=cv2.getRotationMatrix2D((0,0),-rot,1);A[:,2]+=(x-40,y-size*.55);m=cv2.warpAffine(M,A,(W,H));m*=np.clip(1.0+.07*GR+.05*noise(H,W,9,seed+2),.5,1);ink(C,m,(26,25,30),.94)
def paste_typed(C,lines,x,y,size,seed,op=.92,flip=None,col=(36,34,42),lead=1.32):
    w=int(max(map(len,lines))*size*.62+60);h=int(len(lines)*size*lead+size);m=typed(w,h,lines,size,seed,lead=lead,x0=20,y0=6)
    if flip:m=m[::-1,::-1];x,y=flip[0]-(x-flip[0])-w+CW,flip[1]-(y-flip[1])-h
    full=np.zeros((H,W),np.float32);x,y=int(x),int(y);full[y:y+h,x:x+w]=m[:H-y,:W-x];ink(C,full,col,op)
CAST=[dict(who='JOHNNY UTAH',still=21,crop=(.50,.16,.98,.80),known=['Ex quarterback. Bad knee.','Says he is a lawyer.'],job=["You're undercover. Get one secret","out of every guest by the credits.","Never say why you're asking."],rot=-1.4,tp=(1,.06)),
 dict(who='BODHI',still=41,crop=(.28,.09,.80,.783),known=['Surfs. Talks about storms.','No fixed address.'],job=['Everyone follows you. If you get up',"from the table, talk two people",'into coming with you.'],rot=1.2,gain=1.05),
 dict(who='ANGELO PAPPAS',still=71,crop=(.0,.07,.36,.55),known=['Has a theory. Has had it','for years.'],job=['Shout one food order across the room','tonight. Whatever it is, you need','two of them.'],rot=.9,gam=.72,crease=1),
 dict(who='TYLER',still=21,crop=(.15,.26,.55,.793),known=['Waits tables. Can surf.','Does not like being lied to.'],job=['Nothing comes free. Anyone who asks','you to pass a dish has to say please','like they mean it.'],rot=-1.0),
 dict(who='AN EX-PRESIDENT',still=76,crop=(.14,.0,.84,.93),known=['Real name not known.','Nice suit.'],job=['Take the last serve of anything and','you have to stand up and thank the','voters. Take it anyway.'],rot=1.5,gam=.85),
 dict(who='BEN HARP',still=71,crop=(.58,.03,1.,.59),known=['Runs the office.','Not amused by any of this.'],job=['You run this office. Find fault with','how three people are eating. Stay','very calm about it.'],rot=-.8,gam=.72)]
def page(names,out):
    C=np.full((H,W,3),255,np.float32);P1=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P1=1+(P1/P1.mean()-1)*.42
    for k,c in enumerate(CAST):
        x,y=X0+k%2*CW,Y0+k//2*CH;fy=y+F;r=np.random.default_rng(k+40)
        p=np.tile(P1,(1,2,1))[60+k*7:60+k*7+min(CH,1100),k*190:k*190+CW];p=cv2.resize(p,(CW,CH))
        tone=np.array([(196,224,235),(203,229,238),(190,219,232),(200,226,236),(193,222,234),(198,227,238)][k],np.float32);C[y:y+CH,x:x+CW]=p*tone*(1+.007*noise(CH,CW,300,k+3))[...,None]
        # printed rules of a file index card
        L=np.zeros((H,W),np.float32);R2=np.zeros((H,W),np.float32)
        for q in range(4):yy=fy+214+q*82;L[yy:yy+3,x+600:x+CW]=.75
        for q in range(4):yy=y+F-214-q*82;L[yy:yy+3,x:x+CW]=.75
        R2[fy+128:fy+131,x+600:x+CW]=.8;R2[y+F-131:y+F-128,x:x+CW]=.8
        ink(C,L*(.82+.18*np.clip(noise(H,W,3,k),-1,1)),(120,160,190),.75);ink(C,R2,(196,84,78),.75)
        crop=c['crop'];b=tele(c['still'],crop,540,405,60+k*11,gain=c.get('gain',1.),gam=c.get('gam',1.),soft=1.15);I,A=tprint(b,71+k*7,crease=(0,330,130,445) if c.get('crease') else None)
        px,py=x+320,fy+272;put(C,I,A,px,py,c['rot'],.34,4)
        f=fnt('CourierPrime-Regular',14);t=Image.new('L',(560,24),0);ImageDraw.Draw(t).text((550,4),CREDIT,font=f,fill=255,anchor='ra');q=np.asarray(t,np.float32)/255;an=math.radians(c['rot']);dx,dy=262,190
        cx,cy=px+dx*math.cos(an)+dy*math.sin(an),py-dx*math.sin(an)+dy*math.cos(an);M=cv2.getRotationMatrix2D((550,12),c['rot'],1);M[:,2]+=(cx-550,cy-12);m=cv2.warpAffine(q,M,(W,H))[...,None]*.85;C=C*(1-m)+m*240
        tape(C,[4,5,6,4,5,6][k],px+[-30,20,-60,40,0,30][k],fy+66,[88,93,86,91,94,87][k],170,76)
        paste_typed(C,['SUBJECT'],x+626,fy+76,29,300+k)
        if names[k]:marker(C,names[k],x+655,fy+172,480,500+k,rot=[-2,1,-1.5,-3,1.5,-2][k])
        paste_typed(C,['ALSO KNOWN AS',c['who']],x+626,fy+318,31,320+k,lead=1.35);paste_typed(C,c['known'],x+626,fy+426,27,340+k,op=.85,lead=1.35)
        # the back, upside down so it reads once folded
        fp=(x,y+F);paste_typed(C,['EYES ONLY',"Tonight you're "+c['who'].title().replace('An Ex-President','an Ex-President')+'.'],x+60,y+F+72,36,360+k,flip=fp,lead=1.45);paste_typed(C,c['job'],x+60,y+F+226,38,380+k,flip=fp,lead=1.98)
    # cut and fold marks, light enough to lose
    D=np.zeros((H,W),np.float32)
    for gx in(X0,X0+CW,X0+2*CW-1):
        for yy in range(Y0,Y0+3*CH,34):D[yy:yy+17,gx-1:gx+1]=1
    for q in range(4):
        gy=Y0+q*CH
        for xx in range(X0,X0+2*CW,34):D[gy-1:gy+1,xx:xx+17]=1
    for q in range(3):
        gy=Y0+q*CH+F
        for xx in range(X0,X0+2*CW,16):D[gy:gy+2,xx:xx+4]=.8
    ink(C,D,(120,120,120),.75);paste_typed(C,['Cut the dashes, fold the dots. The photo faces the table, the secret job faces the guest.'],470,Y0+3*CH+34,28,900,col=(80,80,80))
    C+=1.2*R.normal(0,1,(H,W,1)).astype(np.float32);cv2.imwrite(out,np.clip(C,0,255).astype(np.uint8))
import math
if __name__=='__main__':page(['Josh','Priya','Alexandra','Jordan','Sam','Leo'],'out/place.png')
