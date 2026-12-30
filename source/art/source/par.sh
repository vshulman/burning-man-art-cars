# par.sh <prefix> <views...> : same as shotart.py but in two browsers at once, then one sheet
export SITE=${SITE:-~/site2};p=$1;shift;n=$#;h=$(((n+1)/2));python3 shotart.py ${p}a "${@:1:h}" > out/$p.a.log 2>&1 & python3 shotart.py ${p}b "${@:h+1}" > out/$p.b.log 2>&1;wait
grep -h "ERR\|error\|Error\|404" out/$p.a.log out/$p.b.log | grep -v ERR_FAILED|cut -c1-600|head;i=0;for f in out/${p}a[0-9]*.png out/${p}b[0-9]*.png;do mv $f out/$p$i.png;i=$((i+1));done;python3 sheet.py $p $n
