"""Ninety second dares: bank withdrawal slips with the hold-up note written on them. Eight to a portrait A4.
python3 slips.py writes out/slips.png and out/slips-black.png (one black plate, for real coloured paper)."""
import envelopes as ev,sheet,place,math
from envelopes import *
W_,H_=px(100),px(70)
STOCK=dict(green=((216,234,222),(74,112,62)),pink=((214,212,242),(96,72,140)),blue=((238,232,216),(136,92,58)))     # paper, print (both BGR)
S_=[dict(st='green',n='Nixon',id='mask',big='ONE LEG ONLY',do=['Arms out. Surf until','the timer goes.'],rem='good balance'),
 dict(st='pink',n='Carter',id='big smile',big="YOU'RE A LAWYER",do=['The table asks. You answer.',"Don't crack."],rem='not a lawyer'),
 dict(st='blue',n='Reagan',id='bow tie',big='ROB THE TABLE',do=['One bite off every plate.','Ask nicely.'],rem='said thank you'),
 dict(st='green',n='Johnson',id='mask',big='GO LONG',do=['Throw a bread roll.','Somebody has to catch it.'],rem='great arm. bad knee'),
 dict(st='pink',n='Nixon',id='same mask',big='EYES SHUT',do=['Describe what the person','on your left is wearing.'],rem='got the shoes wrong'),
 dict(st='blue',n='Carter',id='mask',big='WHICH PRESIDENT?',do=['Do the voice. No names.','The table has to guess.'],rem='could be anyone'),
 dict(st='green',n='Johnson',id='left in van',big='HANDS UP, ALL OF YOU',do=['First to drop clears','the plates.'],rem='my arms hurt'),
 dict(st='pink',n='Reagan',id='bow tie',big='TALK LIKE BODHI',do=['Explain the washing up.','Make it sound spiritual.'],rem='I quit my job after this')]
def slip(k,colour=True):
    e=S_[k];canvas(W_,H_);sd=3000+k*50;pap,prn=STOCK[e['st']]
    P=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P=1+(P/P.mean()-1)*.5;P=np.tile(P,(2,2,1))[k*83:k*83+H_,k*57:k*57+W_]
    C=P*np.array(pap,np.float32)*(1+.008*noise(H_,W_,260,sd))[...,None] if colour else np.full((H_,W_,3),255,np.float32)
    yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32)
    # security print: a sea of fine lines that swell and roll, the way cheque paper does
    ph=yy+15*np.sin(xx/92.+yy/210.)+7*np.sin(xx/37.-yy/160.);ln=np.clip((np.cos(ph*2*np.pi/13.)-.62)*3.2,0,1)
    if colour:ink(C,ln,prn[::-1],.20)
    im=Image.new('L',(W_,H_),0);d=ImageDraw.Draw(im);t=lambda s,x,y,z,wt=500,an='la':d.text((x,y),s,font=osw(z,wt),fill=255,anchor=an)
    L,Rr=48,W_-48;d.text((L-2,134),'WITHDRAWAL',font=fnt('LeagueGothic',122),fill=255,anchor='ls');t('PLEASE PRINT. PLEASE HURRY.',L+466,134,25,400,'ls')
    d.rectangle((L,150,Rr,154),fill=255)
    for a,b,s in((L,L+330,'NAME'),(L+354,L+700,'ID SHOWN')):t(s,a,160,22);d.line((a,254,b,254),fill=255,width=2)
    d.rectangle((Rr-330,168,Rr,254),outline=255,width=4);t('AMOUNT',Rr-318,170,22);d.line((Rr-330+118,168,Rr-330+118,254),fill=255,width=2)
    d.rectangle((L,H_-118,Rr,H_-116),fill=255);t('TELLER REMARKS',L,H_-106,22);t('DO NOT WRITE ABOVE THIS LINE',Rr,H_-144,18,400,'ra')
    m=blur(np.asarray(im,np.float32)/255,.8)
    if colour:m*=np.clip(.94+.11*noise(H_,W_,3,sd+1)+.07*noise(H_,W_,120,sd+2),.4,1)
    ink(C,cv2.warpAffine(m,cv2.getRotationMatrix2D((W_/2,H_/2),(.2,-.15,.1,-.22,.18,-.1,.14,-.2)[k],1),(W_,H_)),prn[::-1] if colour else (30,30,30),.92)
    n=Image.new('L',(W_,H_),0);ImageDraw.Draw(n).text((Rr,60),'%07d'%(1990+k*13),font=fnt('CourierPrime-Regular',46),fill=255,anchor='ls' if 0 else 'rs');ink(C,blur(np.asarray(n,np.float32)/255,.9)*np.clip(1+.2*noise(H_,W_,4,sd+3),.4,1),(190,42,36) if colour else (30,30,30),.88)
    # the counter pen on its little chain
    write(C,'AP',e['n'],L+14,246,sd+4,.92,wmax=300);write(C,'AP',e['id'],L+366,246,sd+5,.92,wmax=325);write(C,'AP','90 secs',Rr-202,244,sd+6,.90,wmax=190)
    # the note
    f='covered-by-your-grace';s=158
    while fnt(f,s).getlength(e['big'])*1.06>W_-130:s-=2
    r=(-1.3,1.,-.8,-1.6,.9,-1.,.7,-1.1)[k];place.marker(C,e['big'],L+22,348,W_-20,sd+10,rot=r,size=s)
    q=min(84,*(int(84*(W_-150)/(fnt(f,84).getlength(l)*1.06)) for l in e['do']))
    for i,l in enumerate(e['do']):place.marker(C,l,L+26+i*6,500+i*86,W_-20,sd+12+i,rot=r*.8,size=q)
    write(C,'BH',e['rem'],L+190,H_-46,sd+15,1.05,wmax=560)
    if k in(0,2,3,5,7):lay(C,stamp([('PAID','','PAID','NEXT PLEASE','','NEXT PLEASE','','PAID')[k]],sd+20,46),W_-(170,0,185,205,0,215,0,175)[k],H_-62,(-5,0,4,-3,0,3,0,-4)[k],((172,34,34) if k!=5 else (40,56,140)) if colour else (60,60,60),.78)
    if colour:
        # folded once and slid under the glass; two of them were near the dye pack
        fx=W_*(.5+(.02,-.03,.01,.04,-.02,0,.03,-.01)[k]);dd=xx-fx-1.8*noise(H_,W_,110,sd+30);C*=(1-.060*np.exp(-((dd-5)/6)**2)+.035*np.exp(-((dd+5)/6)**2))[...,None]
        if k in(2,7):
            cx,cy=((W_+30,H_*.62),(-20,H_*.95))[k==7];rr=np.hypot(xx-cx,(yy-cy)*1.1)+46*noise(H_,W_,120,sd+40)+16*noise(H_,W_,34,sd+41)+4*noise(H_,W_,7,sd+42)
            a=np.clip(1-rr/330,0,1)**1.3*(.86+.10*noise(H_,W_,3,sd+43));a=np.clip(a,0,1)[...,None]*.80;C*=1-a*(1-np.array([.50,.26,.90],np.float32))
        C+=1.2*np.random.default_rng(sd).normal(0,1,(H_,W_,1)).astype(np.float32)
    else:g=C.mean(2,keepdims=True);C[:]=255-np.clip((255-g)*1.25,0,232)
    return C
def page(out,colour=True):
    S=np.full((3508,2480,3),255,np.float32);x=(2480-2*W_)//2;y=px(5);D=np.zeros((3508,2480),np.float32)
    for k in range(8):a,b=x+k%2*W_,y+k//2*H_;S[b:b+H_,a:a+W_]=slip(k,colour)
    for i in range(3):dashes(D,(x+min(i*W_,2*W_-1),y),(x+min(i*W_,2*W_-1),y+4*H_),17,17,2)
    for i in range(5):dashes(D,(x,y+i*H_),(x+2*W_,y+i*H_),17,17,2)
    ink(S,D,(100,100,100),.8);im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(im)
    d.text((1240,y+4*H_+42),'Cut them up, pile them face down. Pull one, start a ninety second timer, do what it says.',font=fnt('CourierPrime-Regular',36),fill=(80,80,80),anchor='mm');im.save(out)
if __name__=='__main__':page('out/slips.png');page('out/slips-black.png',False)
