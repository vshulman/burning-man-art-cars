# sh install.sh <site folder>: adds the Head Maze to the site, once
set -e
H=$(cd "$(dirname "$0")/.." && pwd); S="$1"
python3 "$H/source/add.py" "$S"
cp "$H"/models/*.json "$S/models/art/"; cp "$H"/tex/hm*.webp "$S/tex/hq/"; cp "$H"/tex/art_*.webp "$S/tex/"
cp "$H"/art-cards/*.webp "$S/art-cards/" 2>/dev/null || true
