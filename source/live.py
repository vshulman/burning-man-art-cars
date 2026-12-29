# the real frame loop with real audio: lineup, drop, drive, music off and on
from shot import run
W="const A=__app,w=s=>new Promise(r=>setTimeout(r,s*1000));"
run([('_l1',"(async()=>{"+W+"A.select(1);await w(9);A.snd.start();await w(4);const m=A.snd.music;return {rigs:Object.keys(A.rigs),name:m&&m.name,vol:m.vol.gain.value.toFixed(2),k:m.kicks.length,since:m.since().toFixed(2),ctx:m.c.state}})()"),
('_l2',"(async()=>{"+W+"A.show_(1);A.setMode('drive');A.keys.up=1;await w(5);A.keys.up=0;const v=A.S.v;document.querySelector('#mus').click();await w(1.5);const off=A.snd.music.vol.gain.value.toFixed(3);document.querySelector('#mus').click();await w(1.5);return {v,off,on:A.snd.music.vol.gain.value.toFixed(2)}})()"),
('lv',"(async()=>{"+W+"A.setMode('row');await w(4);return {mode:A.state.mode,pos:A.S.pos.toArray(),row:A.rowF}})()")],640,400,q='#robot-heart')
