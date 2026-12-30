from shot import run
V="look(-40,3,-40,-125,85,-400,44);"
T=lambda n,s:V+f"A.drones.seek('{n}',{s},A.cam.position);const u=A.drones,c=A.cam.position,q={{cam:c,px:.001,night:1}};"
fly=lambda n,k:V+f"(()=>{{const u=A.drones;u.seek('{n}',99,A.cam.position);go(1,.02);u.fly={k};go(1,.001)}})()"
S=[('b0',V+"A.drones.seek('snail',3,A.cam.position);go(2,.03)"),('b1',V+"A.drones.seek('swarm',6,A.cam.position);go(2,.03)"),('b2',V+"A.drones.seek('dancer',9,A.cam.position);go(2,.03)"),('b3',fly('dancer',.45)),('b4',fly('orb',.3)),('b5',fly('orb',.6)),('b6',fly('orb',.85)),('b7',fly('power up',.45)),
('b8',"look(-180,2.5,-352,-150,3,-400,50);A.drones.seek('power up',3.8);go(2,.03)"),('b9',"look(-180,2.5,-352,-150,14,-400,60);(()=>{const u=A.drones;u.seek('power up',99);go(1,.02);u.fly=.3;go(1,.001)})()"),
('b10',"look(-175,.9,-378,-172,.5,-385,30);A.drones.seek('power up',3.8);go(2,.03)"),('b11',"look(-135,2,-560,-135,85,-400,60);A.drones.seek('WELCOME HOME',4,A.cam.position);go(2,.03)")]
run(S,960,540)
