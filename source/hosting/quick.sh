#!/bin/bash
# bash quick.sh <out> <log folder>: the short check when the full one already passed on a rented card: link pictures, back to an earlier car, start at phone size. About 2.5 minutes, do the upload meanwhile. Exit 0 = good
# the game pages run one after the other. Worn ground is judged by wearfast.mjs: in back.mjs it is luck, frames come too slowly
cd "$(dirname "$0")"; mkdir -p "$2"; bad=0
timeout 90 node cartest.mjs "$1" > "$2/cars.log" 2>&1 & C=$!
timeout 300 node back.mjs "$1" 0,3 > "$2/back.log" 2>&1
wait $C; grep -q ' 0 bad' "$2/cars.log" || { bad=1; echo 'link pictures BAD'; }
grep -q '^errors 0' "$2/back.log" || { bad=1; echo 'back BAD'; }
timeout 100 node wearfast.mjs "$1" > "$2/wear.log" 2>&1; grep -q 'wears \[\[3,.*errors 0' "$2/wear.log" || { bad=1; echo 'worn ground BAD'; }
timeout 200 node start.mjs "$1" "$2/start" phone > "$2/start.log" 2>&1; grep -q 'errors \[\]' "$2/start.log" || { bad=1; echo 'start BAD'; }
echo "quick check: $([ $bad = 0 ] && echo good || echo BAD) after ${SECONDS}s"; exit $bad
