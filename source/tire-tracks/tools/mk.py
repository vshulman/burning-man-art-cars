import json,sys
base="if(!window.__hk){window.__hk=1;const r=cam.updateProjectionMatrix.bind(cam);cam.updateProjectionMatrix=()=>{const f=window.__fix;if(f){cam.position.set(f[0],f[1],f[2]);cam.fov=f[6];cam.lookAt(f[3],f[4],f[5]);cam.clearViewOffset&&(cam.view=null)}r()}}window.__app.traffic.tick=()=>{};window.__app.life&&(life.off=1);"
clear="{const o=R.getRenderTarget(),cc=R.getClearColor(new THREE.Color()),ca=R.getClearAlpha();R.setRenderTarget(tracks.rt);R.setClearColor(new THREE.Color().setRGB(.502,0,0,THREE.LinearSRGBColorSpace),1);R.clear();R.setRenderTarget(o);R.setClearColor(cc,ca);tracks.mip=0;last=null}"
def sc(car,t,l): return base+f"window.__fix=null;select(CARS.findIndex(c=>c.id=='{car}'));await new Promise(r=>setTimeout(r,80));setMode('drive');setAir(1);state.wind=1;state.dust=0;S.pos.x=-70;S.pos.z=40;S.h=.6;S.v=S.vx=S.vz=S.st=S.yaw=0;state.t={t};state.to=null;dirty=1;tkSet({l});tracks.wk=TKS[{l}][1];"+clear
drive="for(let i=0;i<560;i++){keys.up=S.v<7;keys.l=i<150||i>330;keys.r=i>=150&&i<=330;__ev('tick')(1/30);if(i%6==5)await new Promise(r=>setTimeout(r,0))}keys.up=keys.l=keys.r=0;"
hi="{const c=Math.cos(S.h),s=-Math.sin(S.h);window.__fix=[S.pos.x+c*9+s*3,4.2,S.pos.z+s*9-c*3,S.pos.x-c*12,0,S.pos.z-s*12,52]};"
js=[]
which=sys.argv[1:] or ['dusk','day']
T=dict(dusk=('golden-mean',18.2),day=('robot-heart',11),night=('mayan-warrior',22))
for l in range(4):
  for w in which:
    c,t=T[w]
    js.append(dict(n=f'{w}_a{l}',js=sc(c,t,l)+drive,frames=1))
    js.append(dict(n=f'{w}_b{l}',js=hi,frames=4))
    if w=='dusk':js.append(dict(n=f'{w}_c{l}',js="",frames=900))
json.dump(js,open('shots.json','w'))
