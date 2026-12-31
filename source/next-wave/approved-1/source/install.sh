# sh install.sh <site folder>: puts the next wave of art into a copy of the site, once. Fits showcase/site as of 2026-12-30, 16:49 Pacific (close-up level already in art.js); art4.py is not needed any more
set -e; H=$(cd "$(dirname "$0")/.." && pwd); S="$1"
python3 "$H/source/art5.py" "$S/art.js" /tmp/art5out.js && cp /tmp/art5out.js "$S/art.js"
python3 "$H/source/deep.py" "$S"
mkdir -p "$S/tex/hq" "$S/art-cards"; cp "$H"/models/*.json "$S/models/art/"; cp "$H"/hq/*.webp "$S/tex/hq/"; cp "$H"/art-cards/*.webp "$S/art-cards/"
