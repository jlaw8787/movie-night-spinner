"""Toilet door sign: a bank teller's window card. Folds over a string, so it has two sides: NEXT WINDOW PLEASE (someone is in) and NOW SERVING YOU (free).
python3 window.py writes out/window.png and out/window-black.png (one black plate, for real coloured card)."""
import sheet,place,math
from envelopes import *
from skydive import cprint
SW2,SH2=2310,1640;L,Rr=104,SW2-104
SIDE=dict(shut=dict(ink=(132,34,40),band='POSITION CLOSED',big=('NEXT WINDOW','PLEASE'),sd=7100),
          free=dict(ink=(28,92,66),band='POSITION OPEN',big=('NOW SERVING','YOU'),sd=7200))
def side(n,colour=True):
    e=SIDE[n];sd=e['sd'];canvas(SW2,SH2);col=e['ink'] if colour else (30,30,30)
    if colour:       # cream display card, handled every day for years
        c=tile(T+'Paper006/Paper006_2K-JPG_Color.jpg',SW2+300,SH2+300,.8)[sd%290:,sd%170:][:SH2,:SW2];m=blur(c,60).mean((0,1));g=(c/m-1).mean(2,keepdims=True)
        C=np.array([196,224,236],np.float32)*(1+g*.55+(c/m-1)*.1);C*=(1+.010*noise(SH2,SW2,700,sd)+.005*noise(SH2,SW2,200,sd+1))[...,None]
    else:C=np.full((SH2,SW2,3),255,np.float32)
    im=Image.new('L',(SW2,SH2),0);d=ImageDraw.Draw(im);t=lambda s,x,y,z,wt=500,an='la',f=255:d.text((x,y),s,font=osw(z,wt),fill=f,anchor=an)
    d.rectangle((52,52,SW2-53,SH2-53),outline=255,width=8);d.rectangle((72,72,SW2-73,SH2-73),outline=255,width=3)
    d.rectangle((L,104,Rr,250),fill=255);t('WINDOW 1',L+36,177,88,650,'lm',0);t(e['band'],Rr-36,177,88,650,'rm',0)
    f=fnt('LeagueGothic',500);b=f.getbbox(e['big'][0],anchor='ls');f=fnt('LeagueGothic',int(500*(Rr-L)/(b[2]-b[0])));b=f.getbbox('E',anchor='ls');cap=-b[1];y1=286+cap;y2=y1+44+cap
    for s,y in zip(e['big'],(y1,y2)):d.text((L-f.getbbox(s,anchor='ls')[0],y),s,font=f,fill=255,anchor='ls')
    m=blur(np.asarray(im,np.float32)/255,1.0)
    if colour:m*=np.clip(.95+.09*noise(SH2,SW2,3,sd+2)+.07*noise(SH2,SW2,190,sd+3)+.07*GRc(SH2,SW2),.4,1)
    ink(C,cv2.warpAffine(m,cv2.getRotationMatrix2D((SW2/2,SH2/2),.1,1),(SW2,SH2)),col,.93 if colour else 1.)
    def ty(ls,x,y,s,q,lead=1.42):
        a=np.clip(cv2.dilate(typed(int(max(map(len,ls))*s*.62+60),int(len(ls)*s*lead+s),ls,s,sd+q,lead=lead,x0=20,y0=6),np.ones((2,2)))*1.25,0,1);k=np.zeros((SH2,SW2),np.float32);h,w=a.shape;k[y:y+h,x-20:x-20+w]=a;ink(C,k,(36,34,42),.94)
    red=(172,34,34) if colour else (60,60,60)
    if n=='shut':
        I=cprint(85,(.02,.0,1.,.93),900,478,sd+5,bd=28);cx,cy=1690,y1+44+276
        if colour:put(C,I,np.ones(I.shape[:2],np.float32),cx,cy,1.5,.40,5);tape(C,4,cx-430,cy-240,44,230,108);tape(C,5,cx+440,cy-222,-46,230,108);label(C,['The queue. Be nice to it.'],cx-40,cy+320,-.8,sd+6,44)
        else:
            I=np.repeat(np.clip((I.mean(2,keepdims=True)-46)*1.38,0,255),3,2);put(C,I,np.ones(I.shape[:2],np.float32),cx,cy,1.5,0);B=np.zeros(I.shape[:2],np.float32);cv2.rectangle(B,(2,2),(B.shape[1]-3,B.shape[0]-3),1.,3);lay(C,B,cx,cy,1.5,(90,90,90),1.)
            w=int(fnt('CourierPrime-Regular',44).getlength('The queue. Be nice to it.')+76);a=np.zeros((110,w),np.float32);cv2.rectangle(a,(2,2),(w-3,107),1.,3);lay(C,np.ones((110,w),np.float32),cx-40,cy+320,-.8,(255,255,255),1.);lay(C,np.maximum(a,typed(w,110,['The queue. Be nice to it.'],44,sd+6,x0=38,y0=18)),cx-40,cy+320,-.8,(30,30,30),1.)
        ty(['Somebody is in here.'],L+4,y2+40,58,8)
        write(C,'JU','how long does he need',L+20,y2+232,sd+10,1.5,rot=.8,wmax=1000);write(C,'AP','I can hear you',L+330,y2+372,sd+11,1.62,rot=1.2,wmax=760)
        lay(C,stamp(['OCCUPIED'],sd+20,86),Rr-250,SH2-168,4,red,.82)
    else:
        lay(C,stamp(['VACANT'],sd+20,190),1560,y1+44+cap/2,-4,col,.82)
        ty(['Ninety seconds per customer.','Masks off. Seat down.','Wash your hands before you touch the subs.'],L+4,y2+38,56,8)
        write(C,'BH','This is not a reading room.',L+30,y2+374,sd+10,1.5,rot=.6,wmax=1050);write(C,'AP','it is now',1290,y2+380,sd+11,1.75,rot=2)
    if colour:
        yy,xx=np.mgrid[0:SH2,0:SW2].astype(np.float32);q=np.minimum.reduce([xx,yy,SW2-1-xx,SH2-1-yy]);C*=(1-.075*np.exp(-q/95)*np.clip(.7+.4*noise(SH2,SW2,240,sd+30),.2,1.4))[...,None]
        rub=np.exp(-q/5)*np.clip(.4+.6*noise(SH2,SW2,60,sd+31)+.25*noise(SH2,SW2,7,sd+32),0,1);C+=rub[...,None]*(np.array([232,243,248],np.float32)-C)*.7
        for a,b,c_,d_,amp in((SW2-300,SH2+10,SW2+10,SH2-260,1.5),(-10,SH2-190,210,SH2+10,1.1)):       # corners that got bent flipping it over
            nx,ny=-(d_-b),c_-a;h=math.hypot(nx,ny);dd=((xx-a)*nx+(yy-b)*ny)/h+4*noise(SH2,SW2,110,sd+33);C*=(1-.07*np.exp(-((dd-6)/6)**2)*amp+.05*np.exp(-((dd+6)/7)**2)*amp)[...,None]
        C+=1.3*np.random.default_rng(sd).normal(0,1,(SH2,SW2,1)).astype(np.float32)
    else:C=np.repeat(C.mean(2,keepdims=True),3,2)
    return C
def page(colour=True):
    S=np.full((3508,2480,3),255,np.float32);x,y=(2480-SW2)//2,72;S[y:y+SH2,x:x+SW2]=side('free',colour)[::-1,::-1];S[y+SH2:y+2*SH2,x:x+SW2]=side('shut',colour)
    D=np.zeros((3508,2480),np.float32);X,Y=x+SW2-1,y+2*SH2-1
    for a,b in(((x,y),(X,y)),((X,y),(X,Y)),((X,Y),(x,Y)),((x,Y),(x,y))):dashes(D,a,b,17,17,2)
    dashes(D,(x,y+SH2),(X,y+SH2),4,12,3);ink(S,D,(90,84,80),.85)
    im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)[...,::-1]);ImageDraw.Draw(im).text((1240,3408),'Cut the dashes, fold the dots. Hang it over a string on the door handle. Flip it when you go in.',font=fnt('CourierPrime-Regular',36),fill=(80,80,80),anchor='mm');return im
if __name__=='__main__':
    for c,n in((True,'window'),(False,'window-black')):page(c).save(f'out/{n}.png',dpi=(300,300))
    # both sides the right way up, for showing Josh only: not a page of the kit
    v=np.vstack([side('shut'),np.full((70,SW2,3),255,np.float32),side('free')]);v=cv2.copyMakeBorder(np.clip(v,0,255).astype(np.uint8),60,60,60,60,cv2.BORDER_CONSTANT,value=(255,255,255));cv2.imwrite('out/window-preview.jpg',cv2.resize(v,None,fx=.66,fy=.66,interpolation=cv2.INTER_AREA),[1,90])
