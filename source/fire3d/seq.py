# seq.py site outprefix car time fst n orbitStartDeg orbitEndDeg radius y ty fov [w h] : hold fire, orbit, save frames every 1/15s
import sys;from drv import run
a=sys.argv;site,pre,car,t,fst=a[1:6];n=int(a[6]);o0,o1,rad,y,ty,fov=map(float,a[7:13]);w,h=(int(a[13]),int(a[14])) if len(a)>14 else(960,540);warm=int(a[15]) if len(a)>15 else 30;hold=int(a[16]) if len(a)>16 else 999;extra=a[17] if len(a)>17 else ''
import math
def steps(pg):
    yield '_i',"""(()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade,#row{display:none!important}</style>');const A=__app;A.set(%s);A.setMode('show');A.blendDone();A.setFst&&A.setFst(%s);%s;A.fc=(d)=>{const r=d*Math.PI/180;A.freecam=[%f*Math.cos(r),%f,%f*Math.sin(r),%f,%f]};A.fc(%f);for(let i=0;i<8;i++)A.tick(.03);A.quick=1;A.inp.fire=true;for(let i=0;i<%d;i++)A.tick(1/30);A.quick=0;})()"""%(t,fst,extra,rad,y,rad,ty,fov,o0,warm)
    for i in range(n):
        d=o0+(o1-o0)*i/max(1,n-1)
        yield f'{pre}_{i:03d}',"(()=>{const A=__app;A.fc(%f);A.inp.fire=%s;A.quick=1;A.tick(1/30);A.quick=0;const t=performance.now();A.tick(1/30);return Math.round(performance.now()-t)})()"%(d,'true' if i<hold else 'false')
run(site,car,steps,w,h,__import__('os').environ.get('Q','')+'#'+car)
