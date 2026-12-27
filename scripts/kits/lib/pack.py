"""Puts a drawn kit on the site: python3 pack.py <repo> <film script name>, from its w-<film> folder, after make.sh.
Writes assets/kits/<key>/*.webp (200 dpi, live words left off), the tick list pictures, the photo at the top, and kits/<key>.js from kit-template.js. Run build-data after."""
import sys,os,json,importlib,re
sys.argv,ARG=[sys.argv[0]],sys.argv[1:];sys.path.insert(0,'.')
from kit import *
REPO,FILM=ARG;M=importlib.import_module(FILM);D=f'{REPO}/assets/kits/{M.KEY}/';os.makedirs(D,exist_ok=True)
for f in os.listdir(D):os.remove(D+f)
UP,SIDE=(1654,2339),(2339,1654)
def sv(n,size,to,q=76):
    i=Image.open(f'out/{n}.png');i=(i.convert('L') if to.endswith('-k') else i).convert('RGB');i.resize(size,Image.LANCZOS).save(D+to+'.webp',quality=q,method=6)
full={n:cv2.imread(f'out/{n}.png') for n in('door','show','place','game')}      # with sample names, for the pictures
inv=cv2.imread('out/invites.png')
W=np.zeros((1500,1200,3),np.float32);t=Page(2400,3000,M.TABLE,9,tex='Paper006',amt=.9)
def lay(n,cx,cy,w,rot,box=None):
    i=full[n] if isinstance(n,str) else n
    if box:x0,y0,x1,y1=box;i=i[y0:y1,x0:x1]
    k=w/i.shape[1];i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32);t.place(i,np.ones(i.shape[:2],np.float32),cx,cy,rot,.5,9)
lay('door',1790,840,1040,3);lay('show',640,900,1090,-3);lay('game',620,2330,840,3,(62,50,1722,2430));lay(inv[30:990,590:1130],2080,2350,520,5)
for k,(x,y,r) in enumerate(((1420,1900,-4),(1360,2290,3),(1450,2680,-2))):
    q=(3,2,0)[k];x0=60+q%2*1180;y0=70+q//2*1090+545;lay('place',x,y,760,r,(x0+3,y0+3,x0+1177,y0+542))
o=np.clip(t.C,0,255).astype(np.uint8);Image.fromarray(o[...,::-1]).resize((1200,1500),Image.LANCZOS).save(D+'whole-kit.webp',quality=80,method=6)
cv2.imwrite('out/whole-kit.png',cv2.resize(o,(1600,2000),interpolation=cv2.INTER_AREA))
for n,(x,y,z) in dict(door=(0,0,2480),show=(0,0,2480),place=(63,618,539),game=(62,50,1660)).items():Image.fromarray(full[n][y:y+z,x:x+(z if n!='place' else 1174)][...,::-1]).crop((0,0,z,z)).resize((320,320),Image.LANCZOS).save(D+f's-{n}.webp',quality=80,method=6)
V=getattr(M,'GAMES',1)
for low in(False,True):
    b,k=('-black','-k') if low else ('','');sv('door'+b,UP,'door'+k);sv('show'+b,UP,'show'+k)
    place_page(M,M.front,M.back,low,False);sv('place'+b,UP,'place'+k)
    for v in range(V):n='game'+(str(v+1) if v else '');game_page(M,M.card,low,False,v);sv(n+b,SIDE,n+k)
for k in range(6):sv(f'invite-bg-{k}',(1080,1920),f'invite-{k}',78)
for n in('place','game'):cv2.imwrite(f'out/{n}.png',full[n])                  # put the sample pages back
A=('door','show','place','game')
S=dict(film=M.SRC,cast=[c['n'] for c in M.CAST],name=M.NAME,dish=M.DISH,games=V,fields=M.FIELDS,order=M.ORDER.split('|'),host=M.META['host'],names={a:M.META[a][0] for a in A},alt={**{a:M.META[a][1] for a in A},'whole':M.META['whole']},inside=M.META['inside'])
for q in S['fields'].values():
    if 'col' in q:q['col']=list(q['col'])
j=open(f'{REPO}/scripts/kits/lib/kit-template.js').read().replace('__SPEC__',json.dumps(S,separators=(',',':'))).replace('__KEY__',M.KEY).replace('__FILM__',M.SRC).replace('__SCRIPT__',FILM)
assert '\u2014' not in j and '__' not in re.sub(r'__proto__','',j);open(f'{REPO}/kits/{M.KEY}.js','w').write(j);print(FILM,sum(os.path.getsize(D+f) for f in os.listdir(D))//1024,'KB')
