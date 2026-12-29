import sys,os;from drv import run
site,pre,car,t=sys.argv[1:5];sc=float(sys.argv[5]);ang,rad,y,ty,fov=map(float,sys.argv[6:11]);warm=int(sys.argv[11]);js=sys.argv[12] if len(sys.argv)>12 else ''
def steps(pg):
    yield pre,"""(async()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}body>*:not(canvas){display:none!important}</style>');const A=__app;for(let i=0;i<60&&!A.fl.ready;i++)await new Promise(r=>setTimeout(r,200));A.set(%s);A.setMode('show');A.blendDone();%s;let sd=7;Math.random=()=>(sd=sd*16807%%2147483647)/2147483647;const r=%f*Math.PI/180;A.freecam=[%f*Math.cos(r),%f,%f*Math.sin(r),%f,%f];for(let i=0;i<8;i++)A.tick(.03);A.quick=1;A.inp.fire=true;for(let i=0;i<%d;i++)A.tick(1/60);A.quick=0;for(let i=0;i<8;i++)A.tick(1/60);return [A.fl.ready,A.fl.pass.rt.width,A.fl.pass.rt.height]})()"""%(t,js,ang,rad,y,rad,ty,fov,warm)
run(site,car,steps,1440,900,'#'+car,sc)
