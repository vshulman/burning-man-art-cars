import json
s=json.load(open('j2.json'))['setup'].replace('nav,aside{','nav,aside,.ui{')
A="S.pos.set(60,0,-60);await ST(20);";B="S.pos.set(-60,0,-90);S.h+=.25;await ST(20);"
json.dump(dict(setup=s+'',shots=[['c0',A+B+'SV(0)']]+[[f'c{i}',f'SV({i})'] for i in(1,2,3)]+[['d0','S.pos.set(60,0,-60);S.h-=.25;await ST(20);SV(0)']]+[[f'd{i}',f'SV({i})'] for i in(1,2,3)]),open('j3.json','w'))
