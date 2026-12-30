from shot import run
import sys
V="look(-150,2.2,-120,-160,74,-520,36);go(1,.01);"
L=[('orb',3),('WELCOME HOME',3),('butterfly',2.6),('bicycle',3),('5 MPH',3),('snail',3),('jellyfish',4),('swarm',9),('heart',3),('helix',2),('dancer',9),('SEE YOU IN THE DUST',2)]
k=int(sys.argv[1]);run([(f'p{i}',V+f"A.drones.seek('{n}',{s},A.cam.position);go(2,.03)") for i,(n,s) in enumerate(L) if i%2==k],1280,720)
