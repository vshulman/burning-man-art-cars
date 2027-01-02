// Things that only exist to keep the page fast.
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
// Bloom normally finishes by drawing itself back over the big multisampled picture, which makes a laptop write that picture out,
// read it in and resolve it a second time. Here it stops one step earlier and the last pass adds the glow while it grades.
export function bloomOnly(b){
 b.render=(R,_,read)=>{const q=b._fsQuad,ac=R.autoClear,X=UnrealBloomPass.BlurDirectionX,Y=UnrealBloomPass.BlurDirectionY,H=b.renderTargetsHorizontal,V=b.renderTargetsVertical;R.autoClear=false;
  const go=(m,t)=>{q.material=m;R.setRenderTarget(t);R.clear();q.render(R)};
  b.highPassUniforms.tDiffuse.value=read.texture;b.highPassUniforms.luminosityThreshold.value=b.threshold;go(b.materialHighPassFilter,b.renderTargetBright);let src=b.renderTargetBright;
  for(let i=0;i<b.nMips;i++){const m=b.separableBlurMaterials[i],u=m.uniforms;u.colorTexture.value=src.texture;u.direction.value=X;go(m,H[i]);u.colorTexture.value=H[i].texture;u.direction.value=Y;go(m,V[i]);src=V[i]}
  const u=b.compositeMaterial.uniforms;u.bloomStrength.value=b.strength;u.bloomRadius.value=b.radius;u.bloomTintColors.value=b.bloomTintColors;go(b.compositeMaterial,H[0]);R.autoClear=ac};
 return b.renderTargetsHorizontal[0].texture}
// Picks the resolution. Aims for 30 frames a second or better: drops it when frames run longer than that, brings it back when there is room, and remembers a size that turned out too big.
// If dropping it does not help, the graphics card is not what is slow, so the sharp picture comes back.
export class AutoRes{
 constructor(){this.a=[];this.good=0;this.cap=9;this.capT=0;this.up=-1e9;this.hold=0;this.from=null;this.low=0;this.slow=0;this.ok=0;this.rich=0;this.lim=35.5}/*cheapQ*/
 // raw: milliseconds since the last frame. loading: a car is being prepared, so a few long frames say nothing about the size. Returns a new pixel ratio, 0 to stay, or -1 when it is at its floor and still slow: something else has to give
 step(raw,now,dpr,max,loading,floor=.7){if(raw>250){this.a.length=0;this.hold=now+800;return 0}if(now<this.hold)return 0;this.a.push(raw);if(this.a.length<40)return 0;
  const s=this.a.sort((x,y)=>x-y).slice(4,36),m=this.m=loading?s[16]:s.reduce((x,y)=>x+y)/s.length;this.a=[];
  if(m>this.lim){this.good=this.ok=0;if(loading)return 0;const f=this.from;if(!f)this.from={m,dpr,n:1};else if(++f.n==4){this.from=null;if(m>f.m*.88&&f.dpr>dpr){this.hold=now+(this.wait=Math.min(80000,(this.wait||10000)*2));this.slow=1;return Math.min(max,f.dpr)}}
   if(dpr<=floor+.005){this.hold=now+1200;this.far=m>this.lim+9.5;return-1}const to=Math.max(floor,dpr*(m>50?.82:.9));if(now-this.up<9000){this.cap=to;this.capT=now+120000}this.hold=now+300;return to}
  this.from=null;if(now>this.capT)this.cap=9;const top=Math.min(max,this.cap);
  if(m<23&&dpr<top-.01){if(++this.good>=4){this.good=0;this.up=now;this.hold=now+300;return Math.min(top,dpr*1.1)}}else this.good=0;if(m<23&&dpr>=top-.01){if(++this.ok>=5){this.ok=0;this.rich=1}}else this.ok=0;return 0}
}
