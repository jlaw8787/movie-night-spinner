#!/bin/sh
# Work folder for the shared kit maker: sh setup.sh <repo>, from an empty folder. Fetches the paper scans, fonts and the stills each film script asks for (PRE and the S() numbers).
set -e
REPO=${1:?path to movie-night-spinner}; mkdir -p full tex fonts
python3 - "$REPO" <<'P'
import sys,re,json,glob,subprocess
from concurrent.futures import ThreadPoolExecutor as T
R=sys.argv[1];d=json.load(open(R+'/data/film-stills.json'));J=[]
for f in glob.glob(R+'/scripts/kits/films/*.py'):
    s=open(f).read();k=re.search(r"SRC='([^']+)'",s)[1];p=re.search(r"PRE='([^']+)'",s)[1]
    n=set(map(int,re.findall(r'S\((\d+)\)',s)))|set(map(int,re.findall(r'st=(\d+)',s)))|{int(x) for m in re.findall(r'IST=\[([\d,]+)\]',s) for x in m.split(',')}|set(map(int,re.findall(r'IST\[\d\]=(\d+)',s)))
    J+=[(f'full/{p}-{i}.jpg','https://image.tmdb.org/t/p/original'+d[k][i][0]) for i in n]
list(T(8).map(lambda a:subprocess.run(['curl','-sSf','--retry','3','-o',a[0],a[1]]),J));print(len(J),'stills')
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
L
