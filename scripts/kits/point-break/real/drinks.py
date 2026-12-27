"""Beer mats (six to a portrait A4) and evidence label bottle wraps (three to a landscape A4).
python3 drinks.py writes out/mats.png, out/wraps.png and black only versions. Drink name on the first wrap must be live text in the kit."""
import envelopes as ev,sheet,place,math
from envelopes import *
from flyer import tone
Q=px(90)
_b=rd('src/27.jpg');cv2.imwrite('src/27b.jpg',np.clip(_b[...,0]*1.1-_b[...,2]*.10,0,255).astype(np.uint8))      # blue plate only, so Bodhi stands out from the sky
MATS=[dict(still=77,crop=(.06,.0,.84,1.),ink=(20,62,82),tint=(150,204,204),big='THE SEA IS OPEN',sm='Bar shuts when the swell drops.',gam=.70),
 dict(back='theory'),
 dict(still=76,crop=(.12,.0,.84,.93),ink=(116,26,34),tint=(240,196,168),big='SAME AGAIN',sm='Four more years. Four more of these.',gam=.62),
 dict(still=46,crop=(.10,.06,.98,1.),ink=(126,52,18),tint=(250,196,104),big='ONE MORE WAVE',sm='Then we go home. Probably.',gam=.62),
 dict(back='tally'),
 dict(still='27b',crop=(.10,.13,.83,1.),ink=(28,44,104),tint=(178,208,234),big='DROP IN ANY TIME',sm='Put your glass down gently. He never did.',gam=.70)]
def grey(C,k=1.25):g=C.mean(2,keepdims=True);C[:]=255-np.clip((255-g)*k,0,232)
def pulp(w,h,k):
    """the scan again, bleached to the off white of beer mat board"""
    t=np.rot90(KT,k)[k*71:,k*113:];t=np.tile(t,(2,2,1))[:h,:w];g=t/blur(t,50)-1;return np.array((214,228,234),np.float32)*(1+g*.75)*(1+.010*noise(h,w,300,k+600))[...,None]
def rbox(w,h,r,m=0):
    M=Image.new('L',(w,h),0);ImageDraw.Draw(M).rounded_rectangle((m,m,w-1-m,h-1-m),r,fill=255);return np.asarray(M,np.float32)/255
def ring(C,cx,cy,r,seed,op=.10):
    """a glass stood here: soft, faint, heavier on one side"""
    h,w=C.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot(xx-cx,yy-cy)-r+3*noise(h,w,120,seed);a=np.arctan2(yy-cy,xx-cx);z=np.exp(-(d/9)**2)*(.55+.45*np.cos(a-seed))*np.clip(.8+.3*noise(h,w,60,seed+1),0,1)+.22*np.clip(-d/r,0,1)**.3*(d<0)*np.exp(-((d)/60)**2)
    C*=1-(blur(z.astype(np.float32),2.5)*op)[...,None]*np.array([1.5,1.1,.8],np.float32)
def mat(k,colour=True):
    e=MATS[k];canvas(Q,Q);C=pulp(Q,Q,k) if colour else np.full((Q,Q,3),255,np.float32);sd=7000+k*40;PB=(24,52,140)
    if 'still' in e:
        b,ih=36,Q-250;w=Q-2*b;m=np.zeros((Q,Q),np.float32);m[b:b+ih-b,b:b+w]=tone(e['still'],e['crop'],w,ih-b,cell=10.5,ang=(45,45,30,60,45,38)[k],gam=e['gam'])
        im=Image.new('L',(Q,Q),0);d=ImageDraw.Draw(im);d.rectangle((b,ih+8,b+w,Q-b),fill=255);s=164;f='LeagueGothic'
        while fnt(f,s).getlength(e['big'])>w-60:s-=2
        d.text((Q/2,ih+8+80),e['big'],font=fnt(f,s),fill=0,anchor='mm');d.text((Q/2,Q-b-34),e['sm'],font=osw(39,500),fill=0,anchor='mm');m=np.maximum(m,np.asarray(im,np.float32)/255)
        R_=rbox(Q,Q,44,b);
        if colour:ink(C,cv2.warpAffine(R_,np.float32([[1,0,4],[0,1,-3]]),(Q,Q)),e['tint'],.82)        # second colour, a hair out of register
        m=blur(m*R_,.7)
        if colour:m*=np.clip(.95+.09*noise(Q,Q,3,sd)+.05*noise(Q,Q,130,sd+1),.5,1)
        ink(C,m,e['ink'] if colour else (26,26,26),.93)
        t=Image.new('L',(700,26),0);ImageDraw.Draw(t).text((696,3),CREDIT,font=fnt('CourierPrime-Regular',16),fill=255,anchor='ra');q=np.asarray(t,np.float32)/255;S=C[Q-b+4:Q-b+30,Q-b-740:Q-b-40];ink(S,q,(70,70,70),.85)
    elif e['back']=='theory':
        for i,(t,x,y,s) in enumerate((('tan line',90,90,150),('wax in the hair',90,255,150),('gone all summer',90,420,150))):pen(C,[t],x,y-30,s,'ReenieBeanie',PB,2,sd+i)
        def line(P,wd=5,col=PB):
            M=np.zeros((Q,Q),np.float32)
            for a,b_ in zip(P,P[1:]):cv2.line(M,tuple(int(v*8) for v in a),tuple(int(v*8) for v in b_),1.,wd,cv2.LINE_AA,3)
            ink(C,blur(M,.8)*np.clip(1+.2*noise(Q,Q,6,sd+9),.4,1),col,.9)
        line([(120+i*8,632+3*math.sin(i*.3)-i*.10) for i in range(100)]);pen(C,['SURFERS'],150,622,208,'ReenieBeanie',PB,-1,sd+5)
        t=np.linspace(-.5,6.4,90);line([(545+(385+6*math.sin(q*2))*math.cos(q),792+(122+4*math.cos(q*3))*math.sin(q)) for q in t],6)
        pen(C,['no. B.H.'],740,925,66,'NothingYouCouldDo',(66,66,72),4,sd+7,op=.85)
        if colour:ring(C,Q*.70,Q*.42,330,31)
    else:
        BK=(34,34,42);pen(C,['waves today'],90,-2,140,'WaitingfortheSunrise',BK,1,sd)
        def tally(x,y,n,seed):
            r=np.random.default_rng(seed);M=np.zeros((Q,Q),np.float32)
            for i in range(n):
                g,j=divmod(i,5);X=x+g*132
                a,b_=((X-14,y+76+r.normal(0,3)),(X+92,y+12+r.normal(0,3))) if j==4 else ((X+j*24+r.normal(0,2),y+r.normal(0,4)),(X+j*24+r.normal(0,3),y+88+r.normal(0,4)))
                cv2.line(M,tuple(int(v*8) for v in a),tuple(int(v*8) for v in b_),1.,5,cv2.LINE_AA,3)
            ink(C,blur(M,.8)*np.clip(1+.2*noise(Q,Q,6,seed),.4,1),BK,.9)
        for i,(n,c) in enumerate((('Bodhi',19),('Tyler',14),('Utah',1),('Pappas',0))):
            y=250+i*190;pen(C,[n],80,y-52,118,'WaitingfortheSunrise',BK,1,sd+3+i)
            if c:tally(450,y,c,sd+20+i)
        pen(C,['fell off'],530,586,104,'ReenieBeanie',PB,2,sd+11);pen(C,['went for subs'],410,766,112,'ReenieBeanie',PB,1,sd+12)
        if colour:ring(C,Q*.36,Q*.62,330,34)
    if colour:
        yy,xx=np.mgrid[0:Q,0:Q].astype(np.float32);d=np.minimum.reduce([xx,yy,Q-xx,Q-yy]);C*=(1-.05*np.exp(-d/14)*(1+.5*noise(Q,Q,40,sd+30)))[...,None];C+=1.2*np.random.default_rng(sd).normal(0,1,(Q,Q,1)).astype(np.float32)
    else:grey(C)
    A=rbox(Q,Q,52)[...,None];return np.clip(C,0,255)*A+255*(1-A)
def mats(out,colour=True):
    S=np.full((3508,2480,3),255,np.float32);g=px(3);x0,y0=(2480-2*Q-g)//2,px(5);D=np.zeros((3508,2480),np.float32)
    im=Image.new('L',(2480,3508),0)
    for k in range(6):x,y=x0+k%2*(Q+g),y0+k//2*(Q+g);S[y:y+Q,x:x+Q]=mat(k,colour);ImageDraw.Draw(im).rounded_rectangle((x,y,x+Q-1,y+Q-1),52,outline=255,width=2)
    ink(S,np.asarray(im,np.float32)/255,(120,120,120),.7);im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)[...,::-1])
    ImageDraw.Draw(im).text((1240,y0+3*Q+2*g+px(6)),'Glue the page onto a cereal box, then cut round each mat. Glasses only, no feet.',font=fnt('CourierPrime-Regular',36),fill=(80,80,80),anchor='mm');im.save(out)
# ---- bottle wraps: a strip of printed evidence tape with the label in the middle
BW,BHH=px(280),px(56)
WR=[dict(c='Ex-Presidents tequila and lime margaritas',f='the Reagan one',s='going fast',who='AP',no='90-1'),
 dict(c='Nothing strong, he is driving the van',f='front seat',s='sober. good',who='JU',no='90-2'),
 dict(c='',f='',s='',who='AP',no='90-3')]
def wrap(k,colour=True):
    e=WR[k];canvas(BW,BHH);sd=8000+k*50;P=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P=1+(P/P.mean()-1)*.4;P=np.tile(P,(1,4,1))[k*80:k*80+BHH,k*50:k*50+BW]
    C=P*np.array((236,242,245),np.float32) if colour else np.full((BHH,BW,3),255,np.float32);red=(186,34,32) if colour else (28,28,28)
    im=Image.new('L',(BW,BHH),0);d=ImageDraw.Draw(im);L,Rr=(BW-px(116))//2,(BW+px(116))//2
    d.rectangle((0,0,BW,46),fill=255);d.rectangle((0,BHH-46,BW,BHH),fill=255)
    # the tape either side: big word, small print
    for a,b_ in((0,L-30),(Rr+30,BW)):
        c=(a+b_)/2;d.text((c,BHH/2-34),'EVIDENCE',font=fnt('LeagueGothic',300),fill=255,anchor='mm');d.text((c,BHH-112),'DISPOSE OF IT RESPONSIBLY',font=osw(43,600),fill=255,anchor='mm')
    m=blur(np.asarray(im,np.float32)/255,.9)
    if colour:m*=np.clip(.95+.10*noise(BHH,BW,3,sd)+.06*noise(BHH,BW,140,sd+1),.45,1)
    ink(C,m,red,.93)
    im=Image.new('L',(BW,BHH),0);d=ImageDraw.Draw(im);t=lambda s,x,y,z,wt=500,an='la',f=255:d.text((x,y),s,font=osw(z,wt),fill=f,anchor=an)
    d.rectangle((L-30,46,L-26,BHH-46),fill=255);d.rectangle((Rr+26,46,Rr+30,BHH-46),fill=255)
    t('BOTTLE SEIZED',L,66,52,650);t('ITEM '+e['no'],Rr,72,42,500,'ra');d.rectangle((L,140,Rr,145),fill=255);t('CONTENTS',L,154,28);d.line((L,374,Rr,374),fill=255,width=3)
    h=L+(Rr-L)//2;t('FOUND WITH',L,388,28);t('STATUS',h+20,388,28);d.line((L,500,h-20,500),fill=255,width=3);d.line((h+20,500,Rr,500),fill=255,width=3);t('IF IT IS EMPTY, IT NEVER HAPPENED.',L,516,30,500)
    m=blur(np.asarray(im,np.float32)/255,.8)
    if colour:m*=np.clip(.96+.08*noise(BHH,BW,3,sd+2),.5,1)
    ink(C,m,(34,32,38),.93)
    if e['c']:
        f='covered-by-your-grace';ls=[e['c']];s=118
        while fnt(f,s).getlength(e['c'])*1.06>Rr-L-150 and s>84:s-=2
        if fnt(f,s).getlength(e['c'])*1.06>Rr-L-150:s=100;ls=dfit(e['c'],f,s,Rr-L-330)
        for i,l in enumerate(ls):place.marker(C,l,L+16,(272 if len(ls)==1 else 204+i*90),BW//2,sd+10+i,rot=-.6,size=s)
        write(C,e['who'],e['f'],L+14,492,sd+20,1.05,wmax=h-L-60);write(C,e['who'],e['s'],h+36,492,sd+21,1.05,wmax=Rr-h-60)
    if colour:C+=1.2*np.random.default_rng(sd).normal(0,1,(BHH,BW,1)).astype(np.float32)
    else:grey(C)
    return np.clip(C,0,255)
def dfit(t,font,size,wmax):
    f=fnt(font,size);out=[];l=''
    for w in t.split():
        n=(l+' '+w).strip()
        if f.getlength(n)*1.06>wmax and l:out.append(l);l=w
        else:l=n
    return out+[l]
def wraps(out,colour=True):
    S=np.full((2480,3508,3),255,np.float32);D=np.zeros((2480,3508),np.float32);x=(3508-BW)//2;y0=px(9)
    for k in range(3):
        y=y0+k*(BHH+px(5));S[y:y+BHH,x:x+BW]=wrap(k,colour)
        for a,b_ in(((x,y),(x+BW,y)),((x,y+BHH),(x+BW,y+BHH)),((x,y),(x,y+BHH)),((x+BW,y),(x+BW,y+BHH))):dashes(D,a,b_,17,17,2)
    ink(S,D,(90,90,90),.8);im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)[...,::-1])
    ImageDraw.Draw(im).text((1754,y0+3*BHH+2*px(5)+px(7)),'Label at the front, tape the ends at the back. Too long for a stubby or a can? Trim both ends the same. The last one is for whatever turns up.',font=fnt('CourierPrime-Regular',34),fill=(80,80,80),anchor='mm');im.save(out)
if __name__=='__main__':
    mats('out/mats.png');wraps('out/wraps.png');mats('out/mats-black.png',False);wraps('out/wraps-black.png',False)
