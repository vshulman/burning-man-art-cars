from shot import run
import sys
acts=sys.argv[1:]
V="look(0,3,60,-60,72,-400,34);"
S=[]
for i,a in enumerate(acts):
    n,s=a.split('@'); S.append((f'a{i}',V+f"A.drones.seek('{n}',{s},A.cam.position);go(2,.03)"))
run(S,960,540)
