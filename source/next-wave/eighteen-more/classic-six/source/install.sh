# sh install.sh <site folder before the size patch> [ids]: adds the six classic pieces, or only those named, once
set -e
H=$(cd "$(dirname "$0")/.." && pwd); S="$1"; shift
python3 "$H/source/add.py" "$S" "$@"
for i in ${@:-temple-of-gravity phoenicopterus-rex aurora charon futures-past la-victrola}; do cp "$H"/models/$i.json "$H"/models/${i}_*.json "$S/models/art/"; cp "$H"/art-cards/$i.webp "$S/art-cards/" 2>/dev/null || true; done
cp "$H"/tex/*.webp "$S/tex/hq/"
