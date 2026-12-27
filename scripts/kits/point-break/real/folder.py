"""Folder cover: the front of a worn manila file, with a sign out sheet guests fill in as they arrive.
python3 folder.py writes out/folder.png and out/folder-black.png (one black plate, for real manila or coloured card)."""
import sheet,place,math
from envelopes import *
from skydive import cprint
FWD,FHT=2480,3508;BX0,BX1,BY0,BY1=90,2390,318,3392;TX0,TX1,TY=1290,2270,92;L,Rr=200,2280
UT,PA,HA='JU','AP','BH'
LOG=[(UT,'J. Utah','9.10','sand in it'),(PA,'Pappas','12.05','lunch in it'),(HA,'Harp','12.50','a headache'),(UT,'J. Utah','3.30','more sand')]
RT,RH,NR=2300,94,10;CX=(L,L+640,L+960,Rr)                     # log: top, row height, rows, column edges
def shape():
    P=[(BX0+26,BY0),(TX0-70,BY0),(TX0-34,BY0-16),(TX0+22,TY+26),(TX0+58,TY),(TX1-58,TY),(TX1-22,TY+26),(TX1+34,BY0-16),(TX1+70,BY0),(BX1-26,BY0),(BX1,BY0+26),(BX1,BY1-26),(BX1-26,BY1),(BX0+26,BY1),(BX0,BY1-26),(BX0,BY0+26)]
    M=np.zeros((FHT,FWD),np.uint8);cv2.fillPoly(M,[np.array(P,np.int32)],255,cv2.LINE_AA);return M.astype(np.float32)/255,P
def crease(C,a,b,c,d,amp,seed,wide=6):
    yy,xx=np.mgrid[0:FHT,0:FWD].astype(np.float32);nx,ny=-(d-b),c-a;q=math.hypot(nx,ny);dd=((xx-a)*nx+(yy-b)*ny)/q+4*noise(FHT,FWD,120,seed);t=((xx-a)*(c-a)+(yy-b)*(d-b))/q/q
    w=np.exp(-((t-.5)/.47)**8)*amp;C*=(1-.07*np.exp(-((dd-wide)/wide)**2)*w+.05*np.exp(-((dd+wide)/(wide*1.2))**2)*w)[...,None]
def card(A):
    """real scanned card, dyed file manila, with thirty years of drawers and elbows on it"""
    H_,W_=FHT,FWD;c=tile(T+'Paper006/Paper006_2K-JPG_Color.jpg',W_,H_,.8);m=blur(c,60).mean((0,1));g=(c/m-1).mean(2,keepdims=True);C=np.array([146,196,226],np.float32)*(1+g*.72+(c/m-1)*.14)
    C*=(1+.012*noise(H_,W_,900,3)+.006*noise(H_,W_,240,4))[...,None]
    dist=cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,5)
    C*=(1-.17*np.exp(-dist/85)*np.clip(.75+.35*noise(H_,W_,260,6),.2,1.4))[...,None]*np.array([.985,.995,1.],np.float32)          # grubby towards the edges
    rub=np.exp(-dist/6)*np.clip(.45+.6*noise(H_,W_,60,8)+.25*noise(H_,W_,7,9),0,1);C+=(rub[...,None])*(np.array([205,228,240],np.float32)-C)*.8   # and rubbed pale right on them
    for x in(BX0+74,BX0+104):crease(C,x,BY0,x+3,BY1,1.15,int(x),4)                                    # score lines by the spine
    crease(C,BX1-330,BY1+10,BX1+10,BY1-300,1.7,31);crease(C,BX1-520,BY0-10,BX1+10,BY0+430,1.1,32);crease(C,BX0-10,BY1-700,BX0+520,BY1-380,.8,33)
    return C
def cover(colour=True):
    canvas(FWD,FHT);A,P=shape();C=card(A) if colour else np.full((FHT,FWD,3),255,np.float32)
    if colour:       # somebody ate over it: soaked in, no edge
        yy,xx=np.mgrid[0:FHT,0:FWD].astype(np.float32);G=np.zeros((FHT,FWD),np.float32)
        for x,y,r,a in((2075,1985,52,1.),(2130,2030,30,.8),(1975,2075,22,.7),(2190,1950,16,.6)):q=np.hypot(xx-x,(yy-y)*1.12)+r*.22*noise(FHT,FWD,46,int(x));G=np.maximum(G,a/(1+np.exp(np.clip((q-r)/(r*.16),-30,30))))
        G=blur(G,5);C*=1-G[...,None]*np.array([.34,.24,.11],np.float32)
    im=Image.new('L',(FWD,FHT),0);d=ImageDraw.Draw(im);t=lambda s,x,y,z,wt=500,an='la',f=255:d.text((x,y),s,font=osw(z,wt),fill=f,anchor=an)
    d.text((L-8,690),'CASE FILE',font=fnt('LeagueGothic',400),fill=255,anchor='ls')
    for i,s in enumerate(('BANKS','YEARS','ARRESTS')):x=Rr-900+i*306;d.rectangle((x,404,x+288,690),outline=255,width=6);d.rectangle((x,404,x+288,462),fill=255);t(s,x+144,432,40,650,'mm',0)
    d.rectangle((L,722,Rr,731),fill=255);t('NAME',L,752,34)
    for s,a,b in(('SUSPECTS',L,L+1250),('OCCUPATION',L+1290,Rr)):t(s,a,1062,34);d.line((a,1200,b,1200),fill=255,width=4)
    t('SIGNED OUT TO',CX[0]+16,RT+14,40,650);t('TIME',CX[1]+16,RT+14,40,650);t('CAME BACK WITH',CX[2]+16,RT+14,40,650);d.rectangle((L,RT-2,Rr,RT+5),fill=255)
    for r in range(NR+1):y=RT+74+r*RH;d.rectangle((L,y,Rr,y+(5 if r in(0,NR) else 2)),fill=255)
    for x in CX:d.rectangle((x-2,RT,x+2,RT+74+NR*RH),fill=255)
    m=blur(np.asarray(im,np.float32)/255,1.0)
    if colour:m*=np.clip(.93+.11*noise(FHT,FWD,3,51)+.09*noise(FHT,FWD,170,52)+.07*GRc(FHT,FWD),.35,1)
    ink(C,cv2.warpAffine(m,cv2.getRotationMatrix2D((FWD/2,FHT/2),-.12,1),(FWD,FHT)),(40,34,32),.90 if colour else 1.)
    # filled in by hand
    for i,(s,w) in enumerate((('27',250),('3',200),('0',200))):place.marker(C,s,Rr-900+i*306+(38,94,88)[i],500,w,60+i,rot=(-2,3,-1)[i],size=215)
    place.marker(C,'The Ex-Presidents',L+110,806,1850,71,rot=.7,size=265)
    write(C,UT,'Nixon, Carter, Reagan, Johnson',L+14,1184,81,1.3,wmax=1210);write(C,PA,'surfers',L+1400,1184,82,1.16);write(C,HA,'says who',L+1740,1180,83,1.25)
    # the one photo worth putting on the front
    I=cprint(65,(.0,.04,1.,.97),1210,634,91,bd=34);
    if not colour:I=np.repeat(np.clip((I.mean(2,keepdims=True)-46)*1.38,0,255),3,2)
    if colour:put(C,I,np.ones(I.shape[:2],np.float32),850,1640,-1.6,.42,5)
    else:
        put(C,I,np.ones(I.shape[:2],np.float32),850,1640,-1.6,0);B=np.zeros(I.shape[:2],np.float32);cv2.rectangle(B,(2,2),(B.shape[1]-3,B.shape[0]-3),1.,3);lay(C,B,850,1640,-1.6,(90,90,90),1.)
    if colour:tape(C,4,285,1350,46,270,122);tape(C,5,1430,1318,-44,270,122)
    s='Did not pay for the petrol.'
    if colour:label(C,[s],880,2052,.9,95,48)
    else:
        w=int(fnt('CourierPrime-Regular',48).getlength(s)+76);B=np.zeros((116,w),np.float32);B2=np.ones((116,w),np.float32);lay(C,B2,880,2052,.9,(255,255,255),1.);cv2.rectangle(B,(2,2),(w-3,113),1.,3);lay(C,np.maximum(B,typed(w,116,[s],48,95,x0=38,y0=18)),880,2052,.9,(30,30,30),1.)
    lay(C,stamp(['CASE OPEN'],97,132),1900,1385,-6,(172,34,34) if colour else (60,60,60),.82)
    for i,l in enumerate(('Do NOT eat','over this file.')):write(C,PA,l,1590,1640+i*130,101+i,1.62,rot=1.5,wmax=680)
    write(C,PA,'A.P.',2060,1872,104,1.2,rot=2);write(C,HA,"That's your sauce." if colour else 'Too late. See 12.05.',1590,2110,105,1.32,rot=1,wmax=620)
    for r,(w,a,b,c) in enumerate(LOG):
        y=RT+74+(r+1)*RH-18
        for j,s in enumerate((a,b,c)):write(C,w,s,CX[j]+20,y,120+r*5+j,1.06,rot=(.4,-.3,.6,.1)[r])
    a=typed(1900,70,['Everyone who touches this file signs for it. Yes, you. Sign the next line.'],42,140,x0=6,y0=4);q=np.zeros((FHT,FWD),np.float32);q[RT-74:RT-4,L-4:L+1896]=a;ink(C,q,(36,34,42),.92)
    # typed label on the tab
    w,h=760,150;p=cv2.resize(rd(T+'Paper001/Paper001_2K-JPG_Color.jpg')[:h*2,:w*2],(w,h)).astype(np.float32)*np.array([.90,.965,.985],np.float32) if colour else np.full((h,w,3),255,np.float32)
    B=np.zeros((h,w),np.float32);B[10:22]=1;B[-22:-10]=1;ink(p,B,(172,40,36) if colour else (40,40,40),.85);ink(p,typed(w,h,['EX-PRESIDENTS'],78,150,x0=(w-fnt('CourierPrime-Regular',78).getlength('EX-PRESIDENTS'))/2,y0=30),(34,32,40),.95)
    if not colour:cv2.rectangle(p,(1,1),(w-2,h-2),(110,110,110),3)
    put(C,p,np.ones((h,w),np.float32),(TX0+TX1)/2+14,214,.7,.28 if colour else 0,3)
    if colour:C+=1.4*np.random.default_rng(5).normal(0,1,(FHT,FWD,1)).astype(np.float32)
    else:g=C.mean(2,keepdims=True);C=np.repeat(g,3,2)
    C=C*A[...,None]+255*(1-A[...,None]);D=np.zeros((FHT,FWD),np.float32)
    for a,b in zip(P,P[1:]+P[:1]):dashes(D,a,b,17,17,2)
    ink(C,D,(70,62,56) if colour else (120,120,120),.8)
    im=Image.fromarray(np.clip(C,0,255).astype(np.uint8)[...,::-1]);ImageDraw.Draw(im).text((FWD/2,3444),'Cut it out, tab and all. Glue it on a real folder, or leave it on top of the pile with a pen.',font=fnt('CourierPrime-Regular',34),fill=(80,80,80),anchor='mm');return im
if __name__=='__main__':
    for c,n in((True,'folder'),(False,'folder-black')):im=cover(c);im.save(f'out/{n}.png',dpi=(300,300));im.resize((1240,1754),Image.LANCZOS).save(f'out/{n}.jpg',quality=88)
