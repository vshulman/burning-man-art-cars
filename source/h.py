from shot_gpu import run
H="document.querySelector('#load')?.remove();const A=__app;"
run([('h0',"(()=>{"+H+"A.set(19.75);A.setMode('drive');A.blendDone();A.keys.l=1;A.keys.up=1;for(let i=0;i<55;i++){A.quick=i<54;A.tick(.05)}return [!!navigator.gpu,isSecureContext,matchMedia('(dynamic-range: high)').matches]})()"),
('h1',"(async()=>{const A=__app;const o=[];const ce=console.error;console.error=(...a)=>{o.push(a.join(' '));ce(...a)};await A.setHdr(true);A.tick(.001);await new Promise(r=>setTimeout(r,800));A.tick(.001);const c=document.querySelector('#hdr');return [o,!!c,c&&c.width]})()")],800,480,q='?still#golden-mean')
