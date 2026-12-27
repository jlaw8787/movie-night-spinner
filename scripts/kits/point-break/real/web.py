"""Packs the approved pages for the site. Run in the work folder after every other script: python3 web.py
Pages come out at 200 dpi, the size of the approved samples. Anything the site writes live is left off here: guest names, dishes, the drink,
the door time, and everything on the run sheet under the masthead. kits/point-break-1991.js puts those back in the same hands.
-k on the end of a name is the black only version."""
import os,sys,cv2,numpy as np
from PIL import Image
D=os.path.join(sys.argv[1] if len(sys.argv)>1 else '/home/claude/movie-night-spinner','assets/kits/point-break-1991/');os.makedirs(D,exist_ok=True)
os.makedirs('web',exist_ok=True);F=2/3
def sv(a,n,q=78,size=None):
    i=a if isinstance(a,Image.Image) else Image.fromarray(np.clip(a,0,255).astype(np.uint8)[...,::-1]);i=(i.convert('L') if n.endswith('-k') else i).convert('RGB');s=size or (round(i.width*F),round(i.height*F))
    i.resize(s,Image.LANCZOS).save(D+n+'.webp',quality=q,method=6);print(n,s,os.path.getsize(D+n+'.webp')//1024,'KB',flush=True)
A4=lambda i:(1654,2339) if i.height>i.width else (2339,1654)
def full(f,n,q=78):i=Image.open(f'out/{f}.png');sv(i,n,q,A4(i))
def black(a,paper,n,size,lo=22):
    """one black plate from a colour page: the paper drops out to white, the ink and photos stay"""
    g=np.asarray(a.convert('L'),np.float32);g=np.clip((g-lo)/(paper-lo),0,1)*255;sv(Image.fromarray(g.astype(np.uint8)),n,76,size)
def main():
    for f,n in(('page','stills'),('env-1','env-1'),('env-2','env-2'),('env-black-1','env-1-k'),('env-black-2','env-2-k'),('env-photos','photos'),('slips','slips'),('slips-black','slips-k'),
               ('waiver','waiver'),('waiver-black','waiver-k'),('chute','chute'),('chute-black','chute-k'),('mats','mats'),('mats-black','mats-k'),('folder','folder'),('folder-black','folder-k'),('window','window'),('window-black','window-k')):full(f,n)
    black(Image.open('out/page.png').convert('RGB'),196,'stills-k',(1654,2339));black(Image.open('out/env-photos.png').convert('RGB'),222,'photos-k',(1654,2339))
    import place;place.page(['']*6,'web/place.png');i=Image.open('web/place.png').convert('RGB');sv(i,'place',78,(1654,2339));black(i,206,'place-k',(1654,2339))
    import runsheet
    for c,n in((True,'runs'),(False,'runs-k')):sv(runsheet.memo(c,live=False),n,78,(1654,2339))
    for k in range(6):sv(Image.open(f'out/invite-bg-{k}.jpg'),f'invite-{k}',80,(1080,1920))
def main2():
    import drinks
    drinks.WR[0]['c']=' '
    for c,n in((True,'wraps'),(False,'wraps-k')):drinks.wraps('web/w.png',c);sv(Image.open('web/w.png'),n,78,(2339,1654))
def main3():
    import sheet,dockets as d,math
    from sheet import ink,noise,blur
    S=[(e['st'],e['no'],e['sp']) for e in d.D]+[('white','30421',[(560,900,92,.42)])]          # the seventh is for the snapper, if that is what is cooking
    for c in(True,False):
        for k,(st,no,sp) in enumerate(S):
            p,a=d.docket(k%6,st,no,c)
            if c:d.grease(p,sp,k*50+9)
            p=p*a[...,None]+255*(1-a[...,None]);DH,DW=a.shape
            if not c:       # a torn edge needs a line to cut to when the paper is white
                e=np.clip(1-np.abs(a-.5)*2,0,1);e[1:]=np.maximum(e[1:],np.abs(a[1:]-a[:-1]));ink(p,np.clip(e,0,1),(120,120,120),.8);cv2.rectangle(p,(0,14),(DW-1,DH-1),(165,165,165),2);p[:14]=np.where(a[:14,:,None]>.5,p[:14],255)
            if k==2:        # what Sal thought of the order: ringed twice
                t=np.linspace(-.4,12.2,150);cx,cy=88,318;m=np.zeros((DH,DW),np.float32);P=[(cx+(42+4*math.sin(q*1.7)+q*.5)*math.cos(q),cy+(50-3*math.cos(q*1.3)+q*.5)*math.sin(q)) for q in t]
                for u,v in zip(P,P[1:]):cv2.line(m,tuple(int(i*8) for i in u),tuple(int(i*8) for i in v),1.,4,cv2.LINE_AA,3)
                ink(p,np.clip(blur(m,.8)*1.2,0,1)*np.clip(1+.2*noise(DH,DW,6,3),.3,1),d.INK['red'] if c else (50,50,50),.88)
            for yy in(44,DH-62):
                m=np.zeros((DH,DW),np.float32);x=DW//2;cv2.line(m,(x-11,yy),(x+11,yy),1.,2,cv2.LINE_AA);cv2.line(m,(x,yy-11),(x,yy+11),1.,2,cv2.LINE_AA);ink(p,m,(110,110,110),.7)
            sv(p,f'docket-{k}'+('' if c else '-k'),80,(495,920))
def main4():
    import flyer as f
    from flyer import cv2,np
    x0,tw=f.art(False);m=f.copy(f.V);C=f.sheetpaper(m.copy(),x0,tw);C=f.credit(C,2316,2288);C+=1.3*f.R.normal(0,1,(f.H,f.W,1)).astype(np.float32);sv(C,'flyer',76,(1654,2339))
    B=np.full((f.H,f.W,3),255,np.float32);k=m.copy();k[:60]=0;k[:,:60]=0;f.ink(B,k,(24,22,24),1.);B=f.credit(B,2316,2288);sv(B,'flyer-k',76,(1654,2339))
def main5():
    import report;report.page('web/report.png',());sv(Image.open('web/report.png'),'report',80,(2339,1654))
if __name__=='__main__':
    # each in a process of its own: the pages share pens that remember the last canvas size
    if len(sys.argv)>2:globals()[sys.argv[2]]()
    else:
        r=os.path.dirname(os.path.dirname(os.path.dirname(D.rstrip('/'))))
        for f in('main','main2','main3','main4','main5'):assert os.system(f'{sys.executable} {sys.argv[0]} {r} {f}')==0
        print(sum(os.path.getsize(D+f) for f in os.listdir(D))//1024,'KB')
