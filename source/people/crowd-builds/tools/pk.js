if(!window.R1){const q=[];A.scene.traverse(o=>{if(o.isSpotLight&&o.castShadow)q.push(o)});window.R1=(...a)=>{for(const o of q)o.shadow.needsUpdate=true;return R0(...a)}};
window.bikes=()=>{const c=A.life.gr[0].c;return A.life.ex.filter(p=>p.r>=0).map(p=>({p,d:Math.hypot(p.x-c.x,p.z-c.z)}))};
window.pic=(f,i,w,d,y,fo)=>{const p=bikes().map(b=>b.p).filter(f)[i];if(!p)return 'none';A.comp.render=()=>{};at(p.x,p.z,p.h+w,d,y,fo,.35);A.comp.render=R1;A.scene.traverse(o=>{o.userData.now=1});go(1,.02);return [p.x,p.z,p.by,p.bp,p.lean]};1
