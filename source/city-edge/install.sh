#!/bin/bash
# install.sh <site folder>: puts the new city edge into a copy of version 52 (size already patched, PS 1.35)
S=$(realpath "$1"); D=$(cd $(dirname $0); pwd); cp $D/../../site/edge.js $S/; cp $D/../../site/models/edge-*.json $S/models/; python3 $D/patch.py $S
