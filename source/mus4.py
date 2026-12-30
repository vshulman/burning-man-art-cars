# every song, evening and morning: levels, bad samples
import json
from shot import run
js="""(async()=>{const X=await import('./music.js'),o={};for(const n of X.songs)for(const dawn of['own','chill','deep','bass']){const T=9,c=new OfflineAudioContext(2,44100*T,44100);Object.defineProperty(c,'state',{value:'running'});const m=new X.Music(c,c.destination,1);const go=()=>{m.mix([{key:'0',song:n,d:8,pan:0}],dawn);m.tick()};let nodes=0;for(const k of['createOscillator','createBufferSource']){const f=c[k].bind(c);c[k]=()=>{nodes++;return f()}}for(let t=.1;t<T-.1;t+=.1)c.suspend(t).then(()=>{go();c.resume()});go();const b=await c.startRendering(),d=b.getChannelData(0);let pk=0,q=0,bad=0;for(let i=44100;i<d.length;i++){const v=d[i];if(!isFinite(v))bad++;pk=Math.max(pk,Math.abs(v));q+=v*v}o[n+'-'+dawn]=[+pk.toFixed(2),+Math.sqrt(q/(d.length-44100)).toFixed(3),bad,Math.round(nodes/T)]}return JSON.stringify(o)})()"""
run([('_mus',js)],400,300,q='?still')
