#!/bin/sh
# Work folder for the shared kit maker: sh setup.sh <repo> [film script ...], from an empty folder. No names means every film. Fetches the paper scans, fonts and the stills each film script asks for (PRE and the S() numbers).
set -e
REPO=${1:?path to movie-night-spinner}; shift; mkdir -p full tex fonts
python3 - "$REPO" "$@" <<'P'
import sys,re,json,glob,subprocess,ast,os
import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
R=sys.argv[1];d=json.load(open(R+'/data/film-stills.json'));J=[];C=[]
for f in glob.glob(R+'/scripts/kits/films/*.py'):
    if sys.argv[2:] and os.path.basename(f)[:-3] not in sys.argv[2:]:continue
    s=open(f).read();k=ast.literal_eval(re.search(r"^SRC=(.+?)(?:;|$)",s,re.M)[1]);p=re.search(r"PRE='([^']+)'",s)[1]
    m=re.search(r'^STILLS=(\{.*?^\})',s,re.S|re.M)
    if m:C+=[(f'full/{p}-{a}.jpg','https://image.tmdb.org/t/p/original'+d[k][v[0]][0],v[1:] or (0,0,1,1)) for a,v in ast.literal_eval(m[1]).items()];continue
    n=set(map(int,re.findall(r'S\((\d+)\)',s)))|set(map(int,re.findall(r'st=(\d+)',s)))|{int(x) for m in re.findall(r'IST=\[([\d,]+)\]',s) for x in m.split(',')}|set(map(int,re.findall(r'IST\[\d\]=(\d+)',s)))
    J+=[(f'full/{p}-{i}.jpg','https://image.tmdb.org/t/p/original'+d[k][i][0]) for i in n]
list(T(8).map(lambda a:subprocess.run(['curl','-sSf','--retry','3','-o',a[0],a[1]]),J));
def part(a):      # STILLS films: only the part named in the script is ever saved (no actor's face)
    g=cv2.imdecode(np.frombuffer(subprocess.run(['curl','-sSf','--retry','3',a[1]],capture_output=True,check=True).stdout,np.uint8),1);h,w=g.shape[:2];x0,y0,x1,y1=a[2];cv2.imwrite(a[0],g[int(y0*h):int(y1*h),int(x0*w):int(x1*w)],[1,95])
list(T(8).map(part,C));print(len(J)+len(C),'stills')
P
for a in Paper001 Paper006 Tape005 Scratches003; do curl -sSL -o t.zip "https://ambientcg.com/get?file=${a}_2K-JPG.zip"; mkdir -p tex/$a; unzip -qo t.zip -d tex/$a; done; rm -f t.zip
G=https://raw.githubusercontent.com/google/fonts/main
g(){ curl -sSfL -o "fonts/$1.ttf" "$G/$2"; }
while read n p; do g $n $p; done <<'L'
CourierPrime-Regular ofl/courierprime/CourierPrime-Regular.ttf
CourierPrime-Bold ofl/courierprime/CourierPrime-Bold.ttf
ReenieBeanie ofl/reeniebeanie/ReenieBeanie.ttf
NothingYouCouldDo ofl/nothingyoucoulddo/NothingYouCouldDo.ttf
WaitingfortheSunrise ofl/waitingforthesunrise/WaitingfortheSunrise.ttf
covered-by-your-grace ofl/coveredbyyourgrace/CoveredByYourGrace.ttf
Oswald ofl/oswald/Oswald%5Bwght%5D.ttf
Yellowtail apache/yellowtail/Yellowtail-Regular.ttf
BowlbyOne ofl/bowlbyone/BowlbyOne-Regular.ttf
Bevan ofl/bevan/Bevan-Regular.ttf
PermanentMarker apache/permanentmarker/PermanentMarker-Regular.ttf
SpecialElite apache/specialelite/SpecialElite-Regular.ttf
LuckiestGuy apache/luckiestguy/LuckiestGuy-Regular.ttf
GochiHand ofl/gochihand/GochiHand-Regular.ttf
Schoolbell apache/schoolbell/Schoolbell-Regular.ttf
PinyonScript ofl/pinyonscript/PinyonScript-Regular.ttf
Righteous ofl/righteous/Righteous-Regular.ttf
AbrilFatface ofl/abrilfatface/AbrilFatface-Regular.ttf
BarlowCondensed-Bold ofl/barlowcondensed/BarlowCondensed-Bold.ttf
BarlowCondensed-Medium ofl/barlowcondensed/BarlowCondensed-Medium.ttf
Orbitron ofl/orbitron/Orbitron%5Bwght%5D.ttf
ShareTechMono ofl/sharetechmono/ShareTechMono-Regular.ttf
PlayfairSC-Black ofl/playfairdisplaysc/PlayfairDisplaySC-Black.ttf
UnifrakturCook ofl/unifrakturcook/UnifrakturCook-Bold.ttf
SairaStencilOne ofl/sairastencilone/SairaStencilOne-Regular.ttf
Lobster ofl/lobster/Lobster-Regular.ttf
DMSerifDisplay ofl/dmserifdisplay/DMSerifDisplay-Regular.ttf
PirataOne ofl/pirataone/PirataOne-Regular.ttf
IMFellSC ofl/imfellenglishsc/IMFeENsc28P.ttf
IMFell ofl/imfellenglish/IMFeENrm28P.ttf
Michroma ofl/michroma/Michroma-Regular.ttf
ArchivoBlack ofl/archivoblack/ArchivoBlack-Regular.ttf
Graduate ofl/graduate/Graduate-Regular.ttf
AlfaSlabOne ofl/alfaslabone/AlfaSlabOne-Regular.ttf
VT323 ofl/vt323/VT323-Regular.ttf
Limelight ofl/limelight/Limelight-Regular.ttf
JosefinSans ofl/josefinsans/JosefinSans%5Bwght%5D.ttf
Pacifico ofl/pacifico/Pacifico-Regular.ttf
FugazOne ofl/fugazone/FugazOne-Regular.ttf
UncialAntiqua ofl/uncialantiqua/UncialAntiqua-Regular.ttf
CinzelDecorative ofl/cinzeldecorative/CinzelDecorative-Bold.ttf
Tangerine ofl/tangerine/Tangerine-Bold.ttf
Bangers ofl/bangers/Bangers-Regular.ttf
Rye ofl/rye/Rye-Regular.ttf
Bungee ofl/bungee/Bungee-Regular.ttf
Sniglet-Regular ofl/sniglet/Sniglet-Regular.ttf
Sniglet-ExtraBold ofl/sniglet/Sniglet-ExtraBold.ttf
CaveatBrush ofl/caveatbrush/CaveatBrush-Regular.ttf
MedievalSharp ofl/medievalsharp/MedievalSharp.ttf
Almendra-Regular ofl/almendra/Almendra-Regular.ttf
Almendra-Bold ofl/almendra/Almendra-Bold.ttf
LilitaOne ofl/lilitaone/LilitaOne-Regular.ttf
Nunito ofl/nunito/Nunito%5Bwght%5D.ttf
PatrickHand ofl/patrickhand/PatrickHand-Regular.ttf
Cinzel ofl/cinzel/Cinzel%5Bwght%5D.ttf
NotoGlyph ofl/notosansegyptianhieroglyphs/NotoSansEgyptianHieroglyphs-Regular.ttf
Shrikhand ofl/shrikhand/Shrikhand-Regular.ttf
Chango ofl/chango/Chango-Regular.ttf
TiltNeon ofl/tiltneon/TiltNeon%5BXROT,YROT%5D.ttf
PressStart ofl/pressstart2p/PressStart2P-Regular.ttf
L
