# sh install.sh <site folder>: adds Stone 27 to the site, once
set -e
H=$(cd "$(dirname "$0")/.." && pwd); S="$1"
python3 "$H/source/add.py" "$S"
cp "$H"/models/*.json "$S/models/art/"
cp "$H"/hq/*.webp "$S/tex/hq/"
cp "$H"/art-cards/*.webp "$S/art-cards/" 2>/dev/null || true
