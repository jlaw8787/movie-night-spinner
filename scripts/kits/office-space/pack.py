import os
from PIL import Image
D='/home/claude/movie-night-spinner/assets/kits/office-space-1999/';os.makedirs(D,exist_ok=True)
def flat(n,alpha=False):
    i=Image.open(f'out/{n}.png').convert('RGBA')
    if alpha:return i
    b=Image.new('RGBA',i.size,'white');b.alpha_composite(i);return b.convert('RGB')
def sv(i,n,q=86):i.save(D+n+'.webp',quality=q,method=6)
SZ=dict(door=(1588,2246),mat=(1588,2246),awards=(1588,2246),hangers=(1588,2246),printer=(2246,1588),flags=(2246,1588),side=(2246,1280),staplers=(1571,1232),envs=(1643,1537),moves=(1571,2121),flair=(1588,2000),greenbar=(1040,1468))
for n,s in SZ.items():
    i=flat(n);i=i.resize(s,Image.LANCZOS) if i.size!=s else i;sv(i,n)

import numpy as np,cv2
_p=np.asarray(flat('paper').resize((1191,1685),Image.LANCZOS)).astype(np.float32);_l=cv2.GaussianBlur(cv2.medianBlur(_p.astype(np.uint8),5).astype(np.float32),(0,0),90)
_p=_p/np.maximum(_l,200)*np.array([249,247,241],np.float32)+cv2.GaussianBlur(np.random.default_rng(1).normal(0,3.2,(1685,1191,1)).astype(np.float32),(0,0),.8)[...,None]
sv(Image.fromarray(_p.clip(0,253).astype(np.uint8)),'paper',88);sv(flat('cloth').resize((1191,1685),Image.LANCZOS),'cloth',74)
c=flat('cards');k=c.width/646
for j in range(6):
    x,y=(j%2)*333,(j//2)*176;i=c.crop((round(x*k)+1,round(y*k)+1,round((x+313)*k)-1,round((y+156)*k)-1)).resize((1252,624),Image.LANCZOS);sv(i,f'card-{j}');
sv(flat('invite').resize((1080,1920),Image.LANCZOS),'invite-bg',84)
for n in('stapler','printer','flair','mug'):sv(flat('close-'+n).resize((876,990),Image.LANCZOS),'close-'+n,84)
sv(Image.open('tex/li-printer.png').convert('RGB'),'li-printer',84)
print(sum(os.path.getsize(D+f) for f in os.listdir(D))//1024,'KB')
