#!/bin/sh
# Draw one film's kit: sh make.sh <repo> <film script name> <work folder with full tex fonts>. Pages land in a w-<film> folder beside the work folder.
set -e
D=$(dirname "$3")/w-$2; mkdir -p "$D"; cd "$D"
for x in full tex fonts; do ln -sfn "$3/$x" $x; done
ln -sf "$1/scripts/kits/lib/kit.py" kit.py; ln -sf "$1/scripts/kits/films/$2.py" "$2.py"; shift; F=$1; shift; shift
PYTHONPATH=. python3 "$F.py" "$@"
