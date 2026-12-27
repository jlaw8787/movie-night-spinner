"""Tick list pictures and the photo at the top of the kit. Run in the work folder after web.py: python3 thumbs.py <repo>
The photo is the approved pages themselves laid out on scanned card, seen from straight above."""
import sys,os,cv2,numpy as np
from PIL import Image
import sheet
from sheet import tile,T,blur,put
D=os.path.join(sys.argv[1],'assets/kits/point-break-1991/')
def th(f,n,box):
    i=Image.open(f'out/{f}').convert('RGB');x,y,s=box;i.crop((x,y,x+s,y+s)).resize((320,320),Image.LANCZOS).save(D+f's-{n}.webp',quality=82,method=6)
for a in(('flyer.png','door',(60,180,2360)),('window.png','toilet',(60,1700,1750)),('folder.png','folder',(90,300,2300)),('page.png','stills',(250,380,2000)),('place.png','place',(60,600,1180)),('dockets.png','dockets',(80,190,1560)),
          ('mats.png','drinks',(160,60,1060)),('env-1.png','env',(130,330,1420)),('report.png','game',(150,130,1560)),('slips.png','dares',(60,50,1240)),('waiver.png','skydive',(60,810,1660)),('runsheet.png','jobs',(120,60,2300))):th(*a)
W,H=2400,3000;sheet.W,sheet.H=W,H
c=tile(T+'Paper006/Paper006_2K-JPG_Color.jpg',W,H,.8);m=blur(c,60).mean((0,1));g=(c/m-1).mean(2,keepdims=True);C=np.array([92,112,122],np.float32)*(1+g*.6)
def lay(f,cx,cy,w,rot,box=None):
    i=cv2.imread('out/'+f)
    if box:x0,y0,x1,y1=box;i=i[y0:y1,x0:x1]
    k=w/i.shape[1];i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32);put(C,i,np.ones(i.shape[:2],np.float32),cx,cy,rot,.5,9)
lay('flyer.png',560,640,1000,-5,(45,45,2440,3000));lay('runsheet.png',1890,620,900,4)
lay('folder.png',1190,1250,1180,-1.5,(92,320,2388,3390));lay('page.png',640,2330,960,6)
E1=(130+0,283+83,130+1394,83+283+1016)
lay('env-1.png',1870,1640,800,5,E1)
for k,(x,y,r) in enumerate(((1330,2330,-4),(1700,2420,3))):lay('dockets.png',x,y,370,r,((88,190,830,1570),(1652,190,2394,1570))[k])
lay('mats.png',2120,2180,400,8,(162,59,1225,1122));lay('mats.png',2090,2640,400,-6,(162,59+2*1098,1225,1122+2*1098));lay('place.png',480,1560,620,-6,(62,617,1238,1158))
lay('slips.png',1330,2790,560,2,(62,62,1240,884))
cv2.imwrite('web/whole.png',np.clip(C,0,255).astype(np.uint8));Image.open('web/whole.png').convert('RGB').resize((1200,1500),Image.LANCZOS).save(D+'whole-kit.webp',quality=82,method=6)
