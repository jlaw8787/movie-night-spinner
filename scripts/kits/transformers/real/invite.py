"""Transformers, piece 5: the phone invite. A car yard collection docket under a photo of the vehicle each guest is tonight.
1080 x 1920, screen only. invite-bg-0..5 are the dockets with nothing written on them; the kit writes on those live."""
import cv2,numpy as np
from PIL import Image,ImageDraw
import sheet as s,place as p,review as v
from sheet import T,rd,noise,blur,ink,put,tape,pen,tile
from sale import ft,FORM,BIRO,machfit
from cards import PAINT
BG=[(250,206,60),(38,72,160),(176,208,72),(196,150,96),(176,184,196),(28,110,108)]
PW,PH=1080,1920;GR=s.GR
WHO=[dict(n='Bumblebee',st=22,crop=(.16,.0,1.,.90),g=1.35,nt='bring your own radio'),dict(n='Optimus Prime',st=43,crop=(.12,.0,.96,.90),g=1.05,nt='use the path this time'),dict(n='Ratchet',st=54,crop=(.36,.0,1.,.70),g=1.45,nt='mind the power lines'),
 dict(n='Bonecrusher',st=12,crop=(.22,.0,1.,.86),g=1.05,nt='take the back streets'),dict(n='Megatron',st=48,crop=(.05,.0,.93,.94),g=1.12,nt='bring ice'),dict(n='the AllSpark',st=70,crop=(.0,.0,.82,.90),g=1.7,nt='do not touch the toaster')]
SX,SY,SW,SH=70,905,940,950
def blank(k):
    for m in(s,p,v):m.W,m.H=PW,PH
    v.CREDIT='Transformers (2007), DreamWorks and Paramount. Still via TMDB.'
    s.GR=p.GR=GR[:PH,k*200:k*200+PW];e=WHO[k]
    c=tile(T+'Paper006/Paper006_2K-JPG_Color.jpg',PW,PH,.7);g=(c/blur(c,50).mean((0,1))-1).mean(2,keepdims=True);C=np.array(BG[k][::-1],np.float32)*(1+g*.6)
    q=np.zeros((PH,PW),np.float32);q[:,360:500]=1;q[:,580:720]=1;q=q[...,None]*.94;C=C*(1-q)+q*np.array(PAINT[k][1][::-1],np.float32)*(1+g*.6)
    I,A=v.print_(e['st'],e['crop'],900,728,60+k*7,gain=e['g']);put(C,I,A,540,452,(-1.2,.9,-.8,1.1,-1,.8)[k],.4,8);tape(C,(4,5,6,4,5,6)[k],540+(-330,330,-320,320,-330,320)[k],62,(80,96,84,98,82,95)[k],210,96)
    a=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);a=(1+(a/a.mean()-1)*.45)[20:20+SH,k*90:k*90+SW]*np.array((132,222,250),np.float32)
    im=Image.new('L',(SW,SH),0);d=ImageDraw.Draw(im);l,r=48,SW-48;b=lambda n:ft('Oswald',n,600)
    d.rectangle((0,0,SW,146),fill=255);d.text((SW/2,72),'TRANSFORMERS',font=machfit('TRANSFORMERS',SW-90,120),fill=0,anchor='mm')
    for y,t in((176,'TO'),(326,'DATE'),(436,'FROM')):d.text((l,y+36),t,font=b(36),fill=255)
    d.text((550,362),'TIME',font=b(36),fill=255)
    for y in(306,416,526):d.line((l,y,r,y),fill=255,width=3)
    for i,t in enumerate(('WE DELIVER','YOU COME TO US')):
        x=l+i*400;d.rectangle((x,556,x+38,594),outline=255,width=4);d.text((x+56,550),t,font=b(36),fill=255)
    d.line((l,622,r,622),fill=255,width=3);d.text((l,634),'JOB',font=b(32),fill=255)
    d.line((l,746,r,746),fill=255,width=3);d.text((l,754),"YOU'RE",font=b(32),fill=255)
    m=blur(np.asarray(im,np.float32)/255,.7);ink(a,m*np.clip(1+.06*noise(SH,SW,3,k),.5,1),FORM,.92);t=e['n'].upper();im=Image.new('L',(SW,SH),0);ImageDraw.Draw(im).text((SW-48,806),t,font=machfit(t,700,112),fill=255,anchor='rm');ink(a,blur(np.asarray(im,np.float32)/255,.7),PAINT[k][0],.94);put(C,a,np.ones((SH,SW),np.float32),SX+SW/2,SY+SH/2,0,.5,9)
    pen(C,['x'],SX+448-36,SY+556-86,112,'ReenieBeanie',BIRO,0,33+k);return C
def invite(k,guest='Priya',host='Josh',day='Sat 16 Jan',time='7pm'):
    C=blank(k);e=WHO[k];w=lambda t,x,y,z,sd,f='ReenieBeanie',c=BIRO:pen(C,[t],x-40,y-int(z*.98)-20,z,f,c,.6,sd+k)
    p.marker(C,guest,SX+190,SY+206,640,20+k,rot=-1.5,size=150)
    w(day,SX+170,SY+400,88,31);w(time,SX+655,SY+400,88,32);w(host,SX+170,SY+510,88,33)
    w('Dinner and a movie.',SX+130,SY+728,84,34);w(e['nt'],SX+60,SY+912,58,36,'WaitingfortheSunrise',(60,60,66));return C
def save(C,f):Image.fromarray(np.clip(C,0,255).astype(np.uint8)[...,::-1]).save(f,quality=90)
if __name__=='__main__':
    N=['Josh','Priya','Alexandra','Jordan','Sam','Leo'];S=Image.new('RGB',(3*560+40,2*990+40),'white')
    for k in range(6):save(blank(k),f'out/invite-bg-{k}.jpg');save(invite(k,N[k]),f'out/invite-{k}.jpg');S.paste(Image.open(f'out/invite-{k}.jpg').resize((540,960),Image.LANCZOS),(30+k%3*560,30+k//3*990))
    S.save('out/invites.jpg',quality=90);print('ok')
