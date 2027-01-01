# views.sh: four standard looks, two browsers at a time
(timeout 115 node look.js t0 "21.8:-14,5,50,0,5,0,45:near" "21.8:-10,3,34,-1,5,10,50:hq")& (timeout 115 node look.js t1 "${1:-13:-10,3,34,-1,5,10,50:hq}" "${2:-21.8:13,2.2,3,-5,4.5,-2,75:hq}")& wait; python3 s.py t00 t01 t10 t11
