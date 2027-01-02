# sh install.sh <site folder>: once, on a folder before the size patch
set -e
H=$(cd "$(dirname "$0")/.." && pwd); S="$1"
python3 "$H/source/add.py" "$S"
cp "$H"/models/*.json "$S/models/art/"; cp "$H"/tex/*.webp "$S/tex/hq/"
cp "$H"/art-cards/*.webp "$S/art-cards/" 2>/dev/null || true
