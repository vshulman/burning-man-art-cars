# sh install.sh <site folder>: adds the Temple of Mazu to the site, once
set -e
H=$(cd "$(dirname "$0")/.." && pwd); S="$1"
python3 "$H/source/add.py" "$S"
cp "$H"/models/*.json "$S/models/art/"; cp "$H"/tex/*.webp "$S/tex/hq/"
cp "$H"/art-cards/*.webp "$S/art-cards/" 2>/dev/null || true
