timeout 170 /root/hum/v/bin/python /root/hum/make.py $1 ${2:-1024} > /root/hum/mk_$1.log 2>&1; grep -vE "INFO|WARN|DEBUG|^$|Fra:|Saved|Baking|OBJ imp" /root/hum/mk_$1.log | tail -${3:-14}
