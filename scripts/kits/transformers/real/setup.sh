#!/bin/sh
# Work folder for the Transformers paper kit. Run from an empty folder: sh setup.sh <repo>, then python3 sale.py both (writes to out/)
set -e
REPO=${1:?path to movie-night-spinner}; mkdir -p full tex fonts out
cp "$REPO/scripts/kits/point-break/real/sheet.py" "$REPO/scripts/kits/point-break/real/place.py" "$REPO/scripts/kits/office-space/real/review.py" "$REPO/scripts/kits/transformers/real/"*.py .
node -e 'const d=require(process.argv[1]+"/data/film-stills.json")["Transformers (2007)"];for(const i of [22,54,63])console.log(i,d[i][0])' "$REPO" | while read i p; do curl -sS -o full/$i.jpg "https://image.tmdb.org/t/p/original$p"; done
for a in Paper001 Paper002 Paper006 Tape005 Scratches003 Fingerprints006; do curl -sSL -o t.zip "https://ambientcg.com/get?file=${a}_2K-JPG.zip"; mkdir -p tex/$a; unzip -qo t.zip -d tex/$a; done; rm -f t.zip
G=https://raw.githubusercontent.com/google/fonts/main/ofl
g(){ curl -sSL -o "fonts/$1.ttf" "$G/$2"; }
g CourierPrime-Regular courierprime/CourierPrime-Regular.ttf; g CourierPrime-Bold courierprime/CourierPrime-Bold.ttf; g ReenieBeanie reeniebeanie/ReenieBeanie.ttf; g NothingYouCouldDo nothingyoucoulddo/NothingYouCouldDo.ttf
g VT323-Regular vt323/VT323-Regular.ttf; g WaitingfortheSunrise waitingforthesunrise/WaitingfortheSunrise.ttf; g Oswald 'oswald/Oswald%5Bwght%5D.ttf'; g covered-by-your-grace coveredbyyourgrace/CoveredByYourGrace.ttf
g AlfaSlabOne-Regular alfaslabone/AlfaSlabOne-Regular.ttf
