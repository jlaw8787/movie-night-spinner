"""Office Space, piece 3: the door sign. A photocopied notice about the front door handle, which gives people a shock.
One portrait A4. Flat paper: canary copy stock, toner, one taped print, three people's handwriting."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
import sheet as s,review as v
from sheet import W,H,T,tile,blur,noise,ink,put,tape,typed,pen
TONER=(30,29,32)
def toner(C,draw,seed,op=.93):
    """copier black: solid, a few pinholes, a paler band where the drum is tired"""
    im=Image.new('L',(W,H),0);draw(ImageDraw.Draw(im));m=blur(np.asarray(im,np.float32)/255,.9)
    m*=1-.55*(noise(H,W,2.6,seed)>2.5);m*=np.clip(1+.05*noise(H,W,70,seed+1),.8,1);x=np.arange(W,dtype=np.float32);m*=(1-.16*np.exp(-((x-1610)/70)**2))[None]
    ink(C,m,TONER,op)
def osw(size,wt=700):f=ImageFont.truetype('fonts/Oswald.ttf',size);f.set_variation_by_axes([wt]);return f
def fit(text,w,size):
    while osw(size).getlength(text)>w:size-=4
    return osw(size)
def tally(C,n,x,y,col,seed):
    r=np.random.default_rng(seed);m=np.zeros((H,W),np.float32)
    for i in range(n):
        g,j=divmod(i,5);yy=y+(g%2)*128;gx=x+(g//2)*190
        if j<4:a=(gx+j*32+r.uniform(-4,4),yy+r.uniform(-6,6));b=(gx+j*32+r.uniform(-10,4),yy+92+r.uniform(-8,8))
        else:a=(gx-24,yy+76+r.uniform(-8,8));b=(gx+122,yy+14+r.uniform(-8,8))
        t=np.linspace(0,1,14)[:,None];P=np.array(a)*(1-t)+np.array(b)*t;P[:,0]+=3*np.sin(t[:,0]*3+seed+i);cv2.polylines(m,[np.int32(P*16)],False,1.,6,cv2.LINE_AA,4)
    m=blur(m,1)*np.clip(1.02+.16*noise(H,W,5,seed+1),.3,1);ink(C,m,col,.9)
def main(colour=True):
    a=tile(T+'Paper001/Paper001_2K-JPG_Color.jpg',W,H,.9);g=(a/blur(a,60).mean((0,1))-1).mean(2,keepdims=True)
    C=np.array((140,226,250) if colour else (250,250,250),np.float32)*(1+g*.55)*(1+.008*noise(H,W,700,3))[...,None]
    f=(np.arange(H)-1754)[:,None]+.8*noise(H,W,200,12);C*=(1-.05*np.exp(-((f-4)/5)**2)+.03*np.exp(-((f+5)/5)**2))[...,None]    # it was folded once
    L,Rr=150,W-150
    def head(d):
        d.rectangle((L,130,Rr,276),fill=255);d.text((W/2,203),'NOTICE TO ALL STAFF',font=osw(98,600),fill=0,anchor='mm')
        d.text((W/2,500),'MIND THE HANDLE',font=fit('MIND THE HANDLE',Rr-L,460),fill=255,anchor='mm')
    toner(C,head,11)
    I,A=v.print_(1,(0,.0,1,.93),1960,1050,21,gain=1.04);put(C,I,A,W/2,1300,-.7,.36,6)
    tape(C,4,270,800,43,300,132);tape(C,5,W-285,815,-44,300,132)
    ink(C,typed(W,H,['The front door gives you a shock. Please queue and take turns.'],55,31,x0=190,y0=1915),(36,34,42),.93)
    top,mid,bot=2060,2160,2560;cw=(Rr-L)/5
    def table(d):
        d.rectangle((L,top,Rr,mid),fill=255)
        for i,t in enumerate(('MONDAY','TUESDAY','WEDNESDAY','THURSDAY','FRIDAY')):d.text((L+cw*(i+.5),(top+mid)/2),t,font=osw(58,600),fill=0,anchor='mm')
        d.rectangle((L,top,Rr,bot),outline=255,width=7)
        for i in range(1,5):x=int(L+cw*i);d.line((x,mid,x,bot),fill=255,width=5)
    toner(C,table,17)
    for i,n in enumerate((3,7,6,14)):tally(C,n,int(L+cw*i+56),mid+66,v.BIRO,40+i)
    pen(C,['no','handle'],int(L+cw*4+40),mid+44,130,'ReenieBeanie',v.BIRO,2,51)
    pen(C,['who fixes this?'],150,2592,118,'ReenieBeanie',v.BIRO,1.5,53)
    pen(C,['we let him go'],880,2622,84,'NothingYouCouldDo',v.BLACK,-1,55)
    pen(C,['it got me twice. M.W.'],1540,2628,80,'WaitingfortheSunrise',v.PENCIL,2,57,op=.85)
    def foot(d):
        d.rectangle((L,2830,Rr,2838),fill=255)
        d.text((W/2,3000),'TONIGHT: OFFICE SPACE, WITH DINNER',font=fit('TONIGHT: OFFICE SPACE, WITH DINNER',Rr-L,200),fill=255,anchor='mm')
        d.text((W/2,3245),'COME IN. SHOES CASUAL.',font=osw(150,500),fill=255,anchor='mm')
    toner(C,foot,23)
    C+=1.4*np.random.default_rng(5).normal(0,1,(H,W,1)).astype(np.float32);C=C*.985+blur(C,2)*.015
    if not colour:g=C.mean(2);g=np.clip((g-20)/(226-20),0,1)*255;C=np.dstack([g]*3)
    n='door' if colour else 'door-black';o=np.clip(C,0,255).astype(np.uint8);cv2.imwrite(f'out/{n}.png',o);cv2.imwrite(f'out/{n}.jpg',cv2.resize(o,None,fx=.6667,fy=.6667,interpolation=cv2.INTER_AREA),[1,90])
if __name__=='__main__':main();main(False);print('ok')
