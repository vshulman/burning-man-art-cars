#!/bin/bash
# shot.sh name [options for dump]: draws one test picture into ~/shots
set -e; A=$(cd "$(dirname "$0")/../.." && pwd); B=/tmp/cloudshot; mkdir -p $B/s ~/shots; n=$1; shift
old() { local o=$1; shift; for f in "$@"; do [ "$o" -nt "$f" ] || return 0; done; return 1; }
if old $B/dump $A/Core/*.swift $A/Shaders/ShaderTypes.h $A/Tools/cloud/dump.swift; then cp $A/Tools/cloud/dump.swift $B/s/main.swift; ~/sw/usr/bin/swiftc -O -I $A/Tools/cloud $A/Core/*.swift $B/s/main.swift -o $B/dump; fi
if old $B/raster $A/Shaders/*.metal $A/Shaders/*.h $A/Tools/cloud/raster.cpp $A/Tools/cloud/shim.h; then clang++ -std=c++17 -O3 -Xclang -cl-single-precision-constant -march=native -ferror-limit=40 -w -isystem $A/Tools/cloud/fake -I $A/Shaders $A/Tools/cloud/raster.cpp -o $B/raster -lz -lpthread; fi
[ "$n" = build ] && exit
$B/dump $A/Assets/scene.pack $B/$n.bin "$@"; $B/raster $A/Assets/scene.pack $B/$n.bin $A/dev $B/$n.ppm; python3 -c "import sys;from PIL import Image;Image.open(sys.argv[1]).save(sys.argv[2])" $B/$n.ppm ~/shots/$n.png
