# sh install.sh <site folder>: adds Paraluna and the crowd under it to a site that has Medusa Madness, once
set -e
H=$(cd "$(dirname "$0")/.." && pwd); S="$1"
python3 "$H/source/add.py" "$S"
cp "$H"/models/*.json "$S/models/art/"
cp "$H"/art-cards/*.webp "$S/art-cards/"
cp "$H"/people-rest.json "$S/models/"
