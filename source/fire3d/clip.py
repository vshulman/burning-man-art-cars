import sys;from drv import run,OUT
site,pre,car,t=sys.argv[1:5];n=int(sys.argv[5]);o0,o1,rad,y,ty,fov=map(float,sys.argv[6:12]);js=sys.argv[12] if len(sys.argv)>12 else ''
def steps(pg):
    yield '_i',"""(()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade,#row{display:none!important}</style>');const A=__app;A.set(%s);A.setMode('show');A.blendDone();%s;A.fc=(d)=>{const r=d*Math.PI/180;A.freecam=[%f*Math.cos(r),%f,%f*Math.sin(r),%f,%f]};A.fc(%f);for(let i=0;i<30;i++)A.tick(.03)})()"""%(t,js,rad,y,rad,ty,fov,o0)
    for i in range(n):
        s=i/30;f=(.3<s<3.9) or 4.7<s<4.95
        pg.evaluate("(()=>{const A=__app;A.fc(%f);A.inp.fire=%s;A.tick(1/30)})()"%(o0+(o1-o0)*i/n,'true' if f else 'false'))
        pg.screenshot(path=f'{OUT}/{pre}_{i:03d}.jpg',type='jpeg',quality=93)
    yield '_e','1'
run(site,car,steps,1280,720,'#'+car)
