# python3 lamp-shadows.py <site folder>   (once; crowd.py already does it)
# While a car stands still, the shadows its lamps throw were only redrawn every 0.6 s, so the shadows of dancers in its light froze and jumped.
# Now a lamp's shadows are redrawn with every picture (phones: every third) as long as somebody is in its light. No more work than while driving.
import sys
p=sys.argv[1].rstrip('/')+'/app.js';a=open(p,encoding='utf-8').read()
if 'inLamp' not in a:
    for o,n in(("for(const l of[head,neck]){l.shadow.autoUpdate=!l.shadow.map||(shOn&&mvg&&l.intensity>.01)}","for(const l of[head,neck]){l.shadow.autoUpdate=!l.shadow.map||(shOn&&l.intensity>.01&&(mvg||(!low||nF_%3==0)&&inLamp(l)))}"),
     ("let stirX={};function stir(){","""// is somebody in the light of this lamp? Then its shadows have to move with them
const lmP=new THREE.Vector3,lmD=new THREE.Vector3;function inLamp(l){if(!life||life.off)return false;l.getWorldPosition(lmP);l.target.getWorldPosition(lmD).sub(lmP).normalize();const R=Math.min(l.distance,30),C=Math.cos(Math.min(1.5,l.angle+.12)),hit=(x,z)=>{const X=x-lmP.x,Y=.9-lmP.y,Z=z-lmP.z,d=Math.hypot(X,Y,Z);return d<R&&X*lmD.x+Y*lmD.y+Z*lmD.z>C*d};for(const a of life.a)if(a.fade>.02&&!a.hid&&hit(a.x,a.z))return true;const d=life.dino;return!!d&&d.mesh.visible&&hit(d.pos.x,d.pos.z)}
let stirX={};function stir(){""")):
        assert a.count(o)==1,o[:60];a=a.replace(o,n)
    if 'life.dino=' not in a:
        o="const d=dn_;if(!d)return;";assert a.count(o)==1;a=a.replace(o,o+"life.dino=d;")
    open(p,'w',encoding='utf-8').write(a);print('lamp shadows follow')
