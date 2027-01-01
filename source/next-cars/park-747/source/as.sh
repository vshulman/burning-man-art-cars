export Q='&gate=0'; export SITE=${SITE:-/root/sitep} WH=${WH:-900x520} LOOK=${LOOK:-0.42}; cd ~/work/source; timeout 400 node ashot.js ${CAR:-golden-mean} /tmp/p "$@"
