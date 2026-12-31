# sh install.sh <site folder>: adds the six pieces of batch 2 to a site that has approved-1, once
set -e
H=$(cd "$(dirname "$0")/.." && pwd); S="$1"
python3 "$H/source/add.py" "$S"
mkdir -p "$S/tex/hq" "$S/art-cards" "$S/models/art"
cp "$H"/models/*.json "$S/models/art/"
cp "$H"/hq/*.webp "$S/tex/hq/"
cp "$H"/art-cards/*.webp "$S/art-cards/"
