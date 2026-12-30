#!/bin/bash
# ./run.sh <simulator udid> <port> [variants]  - opens each test page in the simulator's Safari and photographs it twice
cd "$(dirname "$0")"; U=$1; P=$2; shift 2; mkdir -p shots; : > log.txt
python3 serve.py $P & S=$!; trap "kill $S" EXIT; sleep 1
for v in ${@:-0 1 2 3 4 5 6 7}; do
  xcrun simctl terminate $U com.apple.mobilesafari 2>/dev/null; sleep 1
  xcrun simctl openurl $U "http://127.0.0.1:$P/probe.html?v=$v&r=$RANDOM"; sleep 9
  xcrun simctl io $U screenshot shots/v$v-a.png; sleep 6; xcrun simctl io $U screenshot shots/v$v-b.png
done
