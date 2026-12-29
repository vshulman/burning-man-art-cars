import sys;from drv import run
site,car=sys.argv[1:3]
def steps(pg):
    yield '_i',"""(()=>{document.querySelector('#load')?.remove();const A=__app;A.set(21.5);A.setMode('show');A.blendDone();A.freecam=[12,2.2,8,6,50];for(let i=0;i<40;i++)A.tick(1/60)})()"""
    for nm,on in(('off','false'),('on','true'),('off2','false'),('on2','true')):
        yield '_'+nm,"""(async()=>{const A=__app,g=A.R.getContext(),px=new Uint8Array(4);A.inp.fire=%s;const f=()=>{A.tick(1/60);g.bindFramebuffer(g.FRAMEBUFFER,null);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px)};for(let i=0;i<110;i++)f();const a=[];for(let i=0;i<150;i++){const t=performance.now();f();a.push(performance.now()-t);if(i%%30==0)await new Promise(r=>setTimeout(r))}a.sort((x,y)=>x-y);return [a[75].toFixed(2),a[140].toFixed(2)]})()"""%on
run(site,car,steps,1440,900,'#'+car,1.5)
