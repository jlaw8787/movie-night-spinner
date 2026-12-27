"""Office Space, piece 4: the game card. A TPS report for every guest, two to a landscape A4, photocopied on coloured stock.
Tick the moments, then review the table. No answers needed. The two dishes to score are written live by the kit."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
import sheet as s,review as v
from sheet import T,rd,noise,blur,ink,typed,pen
PW,PH=3508,2480;CW,CH=1660,2380;POS=(62,1786);TOP=50;GR=np.tile(s.GR,(1,1))
TONER=(26,26,30);L,R=90,CW-90
MOMENTS=['The other lane moves first','An old man beats the traffic','The door handle bites','Somebody mentions the memo','The printer wants a letter','Milton loses his stapler',
 'Milton gets no cake','Peter guts a fish at his desk','A cubicle wall comes down','Tom shows off his mat','The printer goes to a field','Joanna quits']
def osw(size,wt=700):f=ImageFont.truetype('fonts/Oswald.ttf',size);f.set_variation_by_axes([wt]);return f
cp=lambda size,b=False:ImageFont.truetype(f"fonts/CourierPrime-{'Bold' if b else 'Regular'}.ttf",size)
def toner(C,draw,seed,op=.95):
    im=Image.new('L',(CW,CH),0);draw(ImageDraw.Draw(im));m=blur(np.asarray(im,np.float32)/255,.8);m*=1-.5*(noise(CH,CW,2.6,seed)>2.6);m*=np.clip(1+.05*noise(CH,CW,70,seed+1),.8,1);ink(C,m,TONER,op)
def photocopy(i,crop,w,h,seed,gam=.8):
    """a photo that went on the glass with the form: contrast up, a fine dot screen, paper for white"""
    g=cv2.cvtColor(rd(f'full/{i}.jpg'),cv2.COLOR_BGR2GRAY);x0,y0,x1,y1=[int(a*b) for a,b in zip(crop,(g.shape[1],g.shape[0])*2)];a=cv2.resize(g[y0:y1,x0:x1],(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    lo,hi=np.percentile(a,(2,97));a=np.clip((a-lo)/(hi-lo),0,1)**gam;a=np.clip(a+.7*(a-blur(a,2.5)),0,1);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u=(xx+yy)*.7071;q=(xx-yy)*.7071
    d=.5+.25*(np.cos(u*2*np.pi/6.2)+np.cos(q*2*np.pi/6.2));k=np.clip(((1-a)-d)*2.6+.5,0,1);k=.72*k+.28*(1-a);return np.clip(blur(k,.6)+.02*noise(h,w,2,seed),0,1)
def card(n,colour,live=True):
    for m in(s,v):m.W,m.H=CW,CH
    s.GR=GR[:CH,n*600:n*600+CW] if GR.shape[1]>=n*600+CW else GR[:CH,:CW]
    a=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);a=np.tile(1+(a/a.mean()-1)*.42,(3,2,1))[n*150:n*150+CH,n*150:n*150+CW]
    col=((206,222,238),(248,214,212))[n] if colour else (250,250,250);C=a*np.array(col[::-1],np.float32)*(1+.007*noise(CH,CW,300,n+3))[...,None]
    def art(d):
        d.text((L-3,72),'TPS REPORT',font=osw(170),fill=255);x=1010
        d.rectangle((x,96,R,296),outline=255,width=6);d.text((x+28,112),'MEMO RECEIVED',font=osw(52,600),fill=255)
        for q in(0,1):d.rectangle((x+30+q*230,212,x+78+q*230,260),outline=255,width=5);d.text((x+94+q*230,210),'YES',font=cp(46,True),fill=255)
        d.text((L,352),'NAME',font=cp(40,True),fill=255);d.line((L+120,392,R,392),fill=255,width=4)
        def bar(y,t,r):d.rectangle((L,y,R,y+74),fill=255);d.text((L+22,y+37),t,font=osw(48,600),fill=0,anchor='lm');d.text((R-22,y+39),r,font=cp(34),fill=0,anchor='rm')
        bar(1010,'1. TICK IT WHEN IT HAPPENS','a point each')
        for i,t in enumerate(MOMENTS):
            x=L+(i//6)*750;y=1112+(i%6)*78;d.rectangle((x+4,y,x+46,y+42),outline=255,width=5);d.text((x+68,y+1),t,font=cp(37),fill=255)
        bar(1604,'2. REVIEW THE TABLE','you are the consultants')
        for i,(t,u) in enumerate((('PROMOTE','picks the next film'),('KEEP','stays where they are'),('LET GO','washes up'))):
            y=1704+i*94;d.text((L+4,y+4),t,font=osw(52,600),fill=255);d.line((L+260,y+66,L+940,y+66),fill=255,width=4);d.text((L+970,y+24),u,font=cp(36),fill=255)
        bar(2010,'3. HOW WAS THE FOOD','circle one')
        for i in(0,1):
            y=2112+i*84;d.line((L,y+72,R,y+72),fill=255,width=3)
            for q in range(5):d.text((L+930+q*130,y+36),str(q+1),font=osw(54,500),fill=255,anchor='mm')
        d.text((CW/2,2325),'Hand it in when the credits roll. Count the votes out loud.',font=cp(36),fill=255,anchor='mm')
        d.rectangle((L,430,R,980),outline=255,width=6)
    ph=photocopy(30,(.0,.015,1.,.667),R-L-12,538,5);m=np.zeros((CH,CW),np.float32);m[436:436+538,L+6:R-6]=ph;ink(C,m,TONER,.95)
    im=Image.new('L',(CW,CH),0);ImageDraw.Draw(im).text((R-18,950),v.CREDIT,font=cp(16),fill=255,anchor='ra');q=np.asarray(im,np.float32)/255;C*=(1-.8*np.clip(blur(q,5)*2.4,0,1))[...,None];q=(q*.9)[...,None];C[:]=C*(1-q)+240*q
    toner(C,art,60+n)
    if live:toner(C,lambda d:[d.text((L+4,2112+i*84+14),t,font=cp(44,True),fill=255) for i,t in enumerate(('Fish','Ribs'))],80)
    return C
def page(out,colour=True,live=True):
    C=np.full((PH,PW,3),255,np.float32)
    for n in(0,1):C[TOP:TOP+CH,POS[n]:POS[n]+CW]=card(n,colour,live)
    for y in range(0,PH,34):C[y:y+17,PW//2-1:PW//2+1]=150
    C+=1.2*np.random.default_rng(5).normal(0,1,(PH,PW,1)).astype(np.float32)
    if not colour:g=C.mean(2);g=np.clip((g-20)/(230-20),0,1)*255;C=np.dstack([g]*3)
    o=np.clip(C,0,255).astype(np.uint8);cv2.imwrite(out+'.png',o);cv2.imwrite(out+'.jpg',cv2.resize(o,None,fx=.6667,fy=.6667,interpolation=cv2.INTER_AREA),[1,90])
if __name__=='__main__':page('out/tps');page('out/tps-black',False);print('ok')
