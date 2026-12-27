#!/bin/sh
# Fetches everything the case file pages need into the current folder: stills, scanned textures (ambientCG, CC0) and fonts (google/fonts).
# Run from an empty work folder, copy the .py files in beside it, then: python3 sheet.py | place.py | dockets.py | flyer.py | report.py | envelopes.py | slips.py | skydive.py | drinks.py (all write to out/)
# Then web.py <repo> and thumbs.py <repo> pack the pages for the site.
set -e
REPO=${1:?path to movie-night-spinner}; mkdir -p src tex fonts out
node -e 'const d=require(process.argv[1]+"/data/film-stills.json")["Point Break (1991)"];for(const i of [9,16,19,21,25,27,36,41,46,51,65,70,71,76,77,78,80,85])console.log(i,d[i][0])' "$REPO" | while read i p; do curl -sS -o src/$i.jpg "https://image.tmdb.org/t/p/original$p"; done
for a in Paper001 Paper002 Paper006 Tape005 Scratches003 Fingerprints006; do curl -sSL -o t.zip "https://ambientcg.com/get?file=${a}_2K-JPG.zip"; mkdir -p tex/$a; unzip -qo t.zip -d tex/$a; done; rm -f t.zip
G=https://raw.githubusercontent.com/google/fonts/main/ofl
g(){ curl -sSL -o "fonts/$1.ttf" "$G/$2"; }
g CourierPrime-Regular courierprime/CourierPrime-Regular.ttf; g ReenieBeanie reeniebeanie/ReenieBeanie.ttf; g NothingYouCouldDo nothingyoucoulddo/NothingYouCouldDo.ttf; g VT323-Regular vt323/VT323-Regular.ttf
g WaitingfortheSunrise waitingforthesunrise/WaitingfortheSunrise.ttf; g Oswald 'oswald/Oswald%5Bwght%5D.ttf'; g LeagueGothic 'leaguegothic/LeagueGothic%5Bwdth%5D.ttf'; g Anton anton/Anton-Regular.ttf; g covered-by-your-grace coveredbyyourgrace/CoveredByYourGrace.ttf
