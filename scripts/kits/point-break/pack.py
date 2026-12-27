"""Renders to web pictures: python3 pack.py"""
import os
from PIL import Image
import numpy as np,cv2
W=os.environ.get('KITWORK','/home/claude/pbk/');os.chdir(W)
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../assets/kits/point-break-1991/');os.makedirs(D,exist_ok=True)
def flat(n):
    i=Image.open(f'out/{n}.png').convert('RGBA');b=Image.new('RGBA',i.size,'white');b.alpha_composite(i);return b.convert('RGB')
def sv(i,n,q=86):i.save(D+n+'.webp',quality=q,method=6)
SZ={'door':(1588,2246),'awards':(1588,2246),'hangers':(1588,2246),'boards':(2246,1588),'boards-under':(2246,1588),'flags':(2246,1588),'chute':(1571,1571),'zone':(1571,1571),'tux':(1571,1760),'evidence':(1643,1537),'take':(1571,2121),'buttons':(1588,2000),'report':(1040,1468)}
if __name__=='__main__':
    for n,s in SZ.items():i=flat(n);sv(i.resize(s,Image.LANCZOS) if i.size!=s else i,n)
    # plain paper: even out the lamp so it prints clean
    p=np.asarray(flat('paper').resize((1191,1685),Image.LANCZOS)).astype(np.float32);l=cv2.GaussianBlur(cv2.medianBlur(p.astype(np.uint8),5).astype(np.float32),(0,0),90)
    p=p/np.maximum(l,200)*np.array([249,247,241],np.float32)+cv2.GaussianBlur(np.random.default_rng(1).normal(0,3.2,(1685,1191,1)).astype(np.float32),(0,0),.8)[...,None]
    sv(Image.fromarray(p.clip(0,253).astype(np.uint8)),'paper',88);sv(flat('sand').resize((1191,1685),Image.LANCZOS),'sand',74)
    c=flat('cards');k=c.width/646
    for j in range(6):
        x,y=(j%2)*333,(j//2)*176;sv(c.crop((round(x*k)+1,round(y*k)+1,round((x+313)*k)-1,round((y+156)*k)-1)).resize((1252,624),Image.LANCZOS),f'card-{j}')
    sv(flat('invite').resize((1080,1920),Image.LANCZOS),'invite-bg',84)
    for n in('board','fire','buttons','wax'):sv(flat('close-'+n).resize((876,990),Image.LANCZOS),'close-'+n,84)
    sv(Image.open('tex/li-boards.png').convert('RGB'),'li-boards',84);sv(Image.open('tex/li-tux.png').convert('RGB'),'li-tux',84)
    print(sum(os.path.getsize(D+f) for f in os.listdir(D))//1024,'KB')
