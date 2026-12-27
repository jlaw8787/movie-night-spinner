"""Office Space, piece 5: the phone invite. A pink phone message slip and an office photo of the character each guest is playing.
1080 x 1920, screen only. invite-bg-0..5 are the slips with nothing written on them; the kit writes on those live."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
import sheet as s,place as p,review as v
from sheet import T,rd,noise,blur,ink,put,tape,pen,tile
PW,PH=1080,1920;GR=s.GR
WHO=[dict(n='Peter Gibbons',st=8,crop=(.50,.0,1.,.72),nt='he may be late'),dict(n='Milton Waddams',st=36,crop=(.25,.12,.90,.98),nt='hide the stapler'),dict(n='Bill Lumbergh',st=7,crop=(.18,.0,.86,.93),nt='bring the mug'),
 dict(n='Joanna',st=5,crop=(.42,.0,1.,.80),nt='more badges please'),dict(n='Samir',st=3,crop=(.0,.0,.60,.84),nt='not near the printer'),dict(n='Michael Bolton',st=23,crop=(.18,.0,.80,.86),nt='do not ask him to sing')]
SX,SY,SW,SH=70,905,940,950;FORM=(150,48,62)
def osw(size,wt=700):f=ImageFont.truetype('fonts/Oswald.ttf',size);f.set_variation_by_axes([wt]);return f
cp=lambda size,b=False:ImageFont.truetype(f"fonts/CourierPrime-{'Bold' if b else 'Regular'}.ttf",size)
def blank(k):
    for m in(s,p,v):m.W,m.H=PW,PH
    s.GR=p.GR=GR[:PH,k*200:k*200+PW];e=WHO[k]
    c=tile(T+'Paper001/Paper001_2K-JPG_Color.jpg',PW,PH,.7);g=(c/blur(c,50).mean((0,1))-1).mean(2,keepdims=True);C=np.array((226,238,242),np.float32)*(1+g*.5);b=np.zeros((PH,PW),np.float32)
    for y in range(60,PH,240):b[y:y+120]=1
    ink(C,blur(b,.9),(196,226,200),.95)
    I,A=v.print_(e['st'],e['crop'],900,728,60+k*7,gain=1.08);put(C,I,A,540,452,(-1.2,.9,-.8,1.1,-1,.8)[k],.4,8);tape(C,(4,5,6,4,5,6)[k],540+(-330,330,-320,320,-330,320)[k],62,(80,96,84,98,82,95)[k],210,96)
    a=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);a=(1+(a/a.mean()-1)*.45)[20:20+SH,k*90:k*90+SW]*np.array((196,186,250),np.float32)
    im=Image.new('L',(SW,SH),0);d=ImageDraw.Draw(im);l,r=48,SW-48
    d.text((SW/2,82),'WHILE YOU WERE OUT',font=osw(92),fill=255,anchor='mm');d.line((l,150,r,150),fill=255,width=6)
    for y,t in((176,'TO'),(326,'DATE'),(436,'FROM')):d.text((l,y+46),t,font=cp(32,True),fill=255)
    d.text((550,372),'TIME',font=cp(32,True),fill=255)
    for y in(306,416,526):d.line((l,y,r,y),fill=255,width=3)
    for i,(t,on) in enumerate((('PLEASE CALL',0),('PLEASE COME IN',1))):
        x=l+i*400;d.rectangle((x,556,x+38,594),outline=255,width=4);d.text((x+56,558),t,font=cp(34,True),fill=255)
    d.line((l,622,r,622),fill=255,width=3);d.text((l,640),'MESSAGE',font=cp(30,True),fill=255)
    for y in(756,836):d.line((l,y,r,y),fill=255,width=3)
    m=blur(np.asarray(im,np.float32)/255,.7);ink(a,m*np.clip(1+.12*noise(SH,SW,3,k),.5,1),FORM,.9);put(C,a,np.ones((SH,SW),np.float32),SX+SW/2,SY+SH/2,0,.5,9)
    x=SX+448;y=SY+556;pen(C,['x'],x-44,y-104,112,'ReenieBeanie',v.BIRO,0,33+k)
    return C
def invite(k,guest='Priya',host='Josh',day='Sat 9 Jan',time='7pm'):
    C=blank(k);e=WHO[k];w=lambda t,x,y,z,sd,f='ReenieBeanie',c=v.BIRO:pen(C,[t],x-40,y-int(z*.98)-20,z,f,c,.6,sd+k)
    p.marker(C,guest,SX+190,SY+206,640,20+k,rot=-1.5,size=150)
    w(day,SX+170,SY+400,88,31);w(time,SX+655,SY+400,88,32);w(host,SX+170,SY+510,88,33)
    w('Dinner and Office Space.',SX+60,SY+742,84,34);w("You're "+e['n']+'.',SX+60,SY+822,84,35);w(e['nt'],SX+60,SY+902,58,36,'NothingYouCouldDo',v.BLACK);return C
def save(C,f):Image.fromarray(np.clip(C,0,255).astype(np.uint8)[...,::-1]).save(f,quality=90)
if __name__=='__main__':
    N=['Josh','Priya','Alexandra','Jordan','Sam','Leo'];S=Image.new('RGB',(3*560+40,2*990+40),'white')
    for k in range(6):save(blank(k),f'out/invite-bg-{k}.jpg');save(invite(k,N[k]),f'out/invite-{k}.jpg');S.paste(Image.open(f'out/invite-{k}.jpg').resize((540,960),Image.LANCZOS),(30+k%3*560,30+k//3*990))
    S.save('out/invites.jpg',quality=90);print('ok')
