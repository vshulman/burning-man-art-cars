#!/bin/bash
# ./game.sh <simulator udid> <port>  - the real game in the simulator's Safari: live version, then the fixed one at four times of day
cd "$(dirname "$0")"; U=$1; P=$2; mkdir -p shots; python3 game.py $P & S=$!; trap "kill $S" EXIT; sleep 1
i=0; for q in "old&time=sunset" "time=sunset" "time=noon" "time=night" "time=sunset&weather=dust"; do
  xcrun simctl terminate $U com.apple.mobilesafari 2>/dev/null; sleep 1
  xcrun simctl openurl $U "http://127.0.0.1:$P/?car=lucy-escargo&drive&$q&r=$RANDOM"; sleep ${WAIT:-60}
  xcrun simctl io $U screenshot shots/game-$i.png; i=$((i+1))
done
