import sys
from shot import run
n=sys.argv[1]
if n=='row':
  js="""(async()=>{const A=__app,o={};A.snd.start();const w=ms=>new Promise(r=>setTimeout(r,ms));for(const i of[3,7,13]){A.select(i);await w(9000);const M=A.snd.music;o[i]={state:A.snd.c.state,lead:M.lead,decks:M.decks.map(d=>[d.key,d.name,d.C&&d.C.bpm,+d.vol.gain.value.toFixed(3),Math.round(d.far.frequency.value)]),beats:Object.fromEntries(Object.entries(A.rigs).map(([k,r])=>[r.c.id,+r.uBeat.value.toFixed(2)]))}}A.goTime('sunrise');await w(9000);o.dawn=A.snd.music.decks.map(d=>[d.key,d.name,d.C&&d.C.bpm,d.dawn]);document.querySelector('#mus').click();await w(3000);o.off=A.snd.music.decks.map(d=>[d.key,+d.vol.gain.value.toFixed(3)]);document.querySelector('#mus').click();await w(3000);o.on=A.snd.music.decks.map(d=>[d.key,+d.vol.gain.value.toFixed(3)]);return o})()"""
  run([('row',js)],640,360,q='?low')
else:
  js="""(async()=>{const A=__app,w=ms=>new Promise(r=>setTimeout(r,ms));A.snd.start();let n=0;const kd=A.kd;A.setMode('drive');await w(8000);const s=[];for(let i=0;i<20;i++){await w(300);s.push([+A.rig?.shk?.toFixed?.(3)||0,+Object.values(A.rigs)[0].uBeat.value.toFixed(2)])}return{s,lead:A.snd.music.lead,decks:A.snd.music.decks.map(d=>[d.key,d.name,+d.vol.gain.value.toFixed(3)]),kick:Object.values(A.rigs).map(r=>[r.c.id,r.kickAt])}})()"""
  run([('drive',js)],640,360,q='?low&phone',mobile=True)
