"""Phone invite: a camera still of the guest's own character off the tape, date and time stamped on it, name on a label. 1080 x 1920, screen only.
python3 invite.py writes out/invite-0..5.jpg (made up examples) and out/invite-bg-0..5.jpg (the still and blank label, ready for live text)."""
import sheet,place,math
from envelopes import *
PW,PH=1080,1920
WHO=[dict(n='JOHNNY UTAH',st=21,x=.545,gain=1.0,cam='CAM 1',nt='bring a towel'),dict(n='BODHI',st=41,x=.445,gain=1.15,cam='CAM 3',nt='he always turns up'),
 dict(n='ANGELO PAPPAS',st=71,x=.015,gain=1.25,cam='CAM 2',nt='why is there one of me'),dict(n='TYLER',st=21,x=.225,gain=1.0,cam='CAM 1',nt='be nice to this one'),
 dict(n='AN EX-PRESIDENT',st=36,x=.335,gain=.92,cam='CAM 4',nt='SEE. bow tie'),dict(n='BEN HARP',st=71,x=.655,gain=1.05,cam='CAM 2',nt='act busy')]
def still(k):
    e=WHO[k];g=rd(f"src/{e['st']}.jpg");w=PW/PH*g.shape[0]/g.shape[1]
    b=sheet.camframe(e['st'],(e['x'],0,e['x']+w,1),PW,PH,'','',800+k,gain=e['gain'],lines=760,drop=[((455,425,470,560,390,470)[k],6,9)])
    b=(b-.062)/.83;yy=np.mgrid[0:PH,0:PW][0].astype(np.float32)/PH;b=b*(1-.55*np.clip((yy-.42)/.3,0,1));b=np.clip(b,0,1)
    return np.dstack([b*.985+.035,b*.985+.028,b*.94+.022])*255        # the faint blue of an office monitor
def osd(C,s,x,y,z,an='ls'):
    """what the recorder stamps on the tape: soft, with a hard black shadow"""
    a=[]
    for o in(5,0):im=Image.new('L',(PW,PH),0);ImageDraw.Draw(im).text((x+o,y+o),s,font=fnt('VT323-Regular',z),fill=255,anchor=an);a.append(blur(np.asarray(im,np.float32)/255,1.5))
    C*=1-.9*a[0][...,None];C*=1-a[1][...,None];C+=a[1][...,None]*np.array([238,244,242],np.float32)
def blank(k):
    canvas(PW,PH);C=still(k);w,h=940,610;P=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P=1+(P/P.mean()-1)*.6;p=P[60+k*20:60+k*20+h,k*90:k*90+w]*np.array((212,232,240),np.float32)
    put(C,p,np.ones((h,w),np.float32),540,1563,(-.9,.7,-.6,.9,-.8,.6)[k],.55,9);tape(C,(4,5,6,4,5,6)[k],540+(-300,-280,-310,-290,-300,-280)[k],1256,(86,94,88,92,87,93)[k],210,96)
    t=Image.new('L',(PW,PH),0);ImageDraw.Draw(t).text((PW-26,PH-22),CREDIT,font=fnt('CourierPrime-Regular',17),fill=255,anchor='rs');q=np.asarray(t,np.float32)[...,None]/255*.6;C=C*(1-q)+235*q;return C
def invite(k,guest='Priya',host='Josh',day='SAT 9 JAN',time='7.00PM'):
    e=WHO[k];C=blank(k);osd(C,e['cam'],64,150,92);osd(C,'REC',PW-64,150,92,'rs')
    osd(C,day,64,1062,150);osd(C,time,64,1190,150)
    ty=lambda s,x,y,z,sd:ink(C,np.pad(np.clip(typed(PW-x+20,int(z*1.7),[s],z,sd,x0=20,y0=4)*1.2,0,1),((y,PH-y-int(z*1.7)),(x-20,0)))[:PH,:PW],(34,32,40),.95)
    ty('SPOTTED',116,1312,44,820+k)
    place.marker(C,guest,118,1418,840,830+k,rot=-1.5,size=200)
    ty('Also known as',116,1600,44,840+k);z=72
    while fnt('CourierPrime-Regular',z).getlength(e['n'])>800:z-=1
    ty(e['n'],116,1652,z,850+k)
    l=f"Dinner and Point Break at {host}'s.";z=44
    while fnt('CourierPrime-Regular',z).getlength(l)>800:z-=1
    ty(l,116,1776,z,860+k)
    write(C,'AP' if k!=2 else 'BH',e['nt'],450,1378,870+k,.92,rot=1,wmax=540)
    return C
def save(C,f):Image.fromarray(np.clip(C,0,255).astype(np.uint8)[...,::-1]).save(f,quality=88)
if __name__=='__main__':
    N=['Josh','Priya','Alexandra','Jordan','Sam','Leo']
    for k in range(6):save(blank(k),f'out/invite-bg-{k}.jpg');save(invite(k,N[k]),f'out/invite-{k}.jpg')
    S=Image.new('RGB',(3*560+40,2*990+40),'white')
    for k in range(6):S.paste(Image.open(f'out/invite-{k}.jpg').resize((540,960),Image.LANCZOS),(30+k%3*560,30+k//3*990))
    S.save('out/point-break-phone-invites.jpg',quality=90)
