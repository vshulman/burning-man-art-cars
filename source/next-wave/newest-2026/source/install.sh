# sh install.sh <site folder> [ids]: adds the six newest pieces, or only those named, once
set -e
H=$(cd "$(dirname "$0")/.." && pwd); S="$1"; shift
python3 "$H/source/add.py" "$S" "$@"
[ $# -gt 0 ] || set -- lookout playa-penguins mona-moon behind-closed-eyes mebuyan-pulse above-and-below
for i in "$@"; do cp "$H/models/$i.json" "$H/models/${i}_far.json" "$H/models/${i}_hq.json" "$S/models/art/"; [ -f "$H/models/${i}_hql.json" ] && cp "$H/models/${i}_hql.json" "$S/models/art/"; :; cp "$H/art-cards/$i.webp" "$S/art-cards/" 2>/dev/null || true; done
cp "$H"/tex/*.webp "$S/tex/hq/"
sed -i "s/redply:\[0,.20,.10,2.9\]/redply:[.16,.20,.14,2.9]/" "$S/art.js"
