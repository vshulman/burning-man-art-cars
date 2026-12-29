# count non-finite / negative pixels in the HDR buffer, at night and dusk. usage nan.py <sitedir> <car>
import sys,shot
shot.SITE=sys.argv[1]
J="""(async()=>{const THREE=await import('three');const A=__app;const out={};for(const t of [19.84,20.6,21.8]){A.set(t);for(let i=0;i<2;i++)A.tick(.03);
const W=900,H=560;const rt=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});const cams=[];let bad=0,neg=0,mx=0;for(let k=0;k<4;k++){A.cam.updateMatrixWorld();A.R.setRenderTarget(rt);A.R.render(A.scene,A.cam);const b=new Uint16Array(W*H*4);A.R.readRenderTargetPixels(rt,0,0,W,H,b);for(let i=0;i<b.length;i++){if(i%4==3)continue;const v=THREE.DataUtils.fromHalfFloat(b[i]);if(!Number.isFinite(v))bad++;else{if(v<-1e-4)neg++;if(v>mx)mx=v}}A.tick(.7)}A.R.setRenderTarget(null);out[t]={bad,neg,mx}}return out})()"""
shot.run([('_nan',J)],900,560,q='?still#'+sys.argv[2])
