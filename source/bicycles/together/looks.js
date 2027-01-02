 // ---- how each bike looks. Yours: your LEDs. A friend's: what their page says. The eyes: on one e-bike in three, dealt again when you come back to it, and only one on the whole playa
 const GR=.0535,SURE=new URLSearchParams(location.search).get('eyes');let miss=0;const deal=()=>{const y=SURE!=null?SURE!='0':Math.random()<1/3||miss>1;miss=y?0:miss+1;return y};
 VELO.code=r=>r?.bike?(LED[r.c.bike]?.value||0)+(r.goog?'g':''):'0';
 function looks(dt){const rigs=E.rigs(),me=E.rig();for(const i in rigs){const r=rigs[i],b=r.bike&&r.c.bike;if(!b)continue;const L=E.look?.(+i),own=LED[b];r.led=L!=null?min(MODES.length-1,parseInt(L)||0):own?own.value:0;if(r.uLed&&r.uLed!=own)r.uLed.value=r.led;
  const g=r.by.eyes;if(!g)continue;const d=Math.hypot(r.x-me.x,r.z-me.z);if(L!=null)r.goog=L.includes('g');else{if(r.goog==null||r.re&&d>45){r.goog=!E.eyed?.()&&deal();r.re=0}if(r.goog&&E.eyed?.(r==me))r.goog=false}if(r==me)r.sat=1;else if(r.sat){r.sat=0;r.re=1}
  g.visible=!!r.goog&&!E.full?.(+i);if(g.visible&&dt>0&&(r==me||r.root.visible))roll(r,g,min(dt,.05))}}
 // each pupil is a loose disc in a round dish: it falls, slides and knocks against the rim as the bike shakes
 const e1=new V(),e2=new V(),e3=new V(),eq=new Q();
 function roll(r,g,dt){r.pup??=['pup_L','pup_R'].map((n,k)=>{const o=r.by[n];return{o,p:o.position.clone(),u:Y.clone().applyQuaternion(o.quaternion),s:Z.clone().applyQuaternion(o.quaternion),a:(k?.5:-.35)*GR,b:-GR*.8,va:0,vb:0,w:new V(),v:new V(),f:new V(),ok:0}});g.updateWorldMatrix(true,false);g.getWorldQuaternion(eq);
  for(const e of r.pup){e1.copy(e.p).applyMatrix4(g.matrixWorld);if(e.ok&&e1.distanceTo(e.w)<2){e2.subVectors(e1,e.w).divideScalar(dt);if(e.ok>1)e.f.lerp(e3.subVectors(e2,e.v).divideScalar(dt).clampLength(0,70),1-exp(-dt*45));e.v.copy(e2);e.ok=2}else{e.ok=1;e.f.set(0,0,0)}e.w.copy(e1);
   e3.set(0,-G,0).sub(e.f);const fb=e3.dot(e1.copy(e.u).applyQuaternion(eq))*.75,fa=e3.dot(e2.copy(e.s).applyQuaternion(eq))*.75,h=dt/4;
   for(let k=0;k<4;k++){e.va+=fa*h;e.vb+=fb*h;const q=exp(-h*1.1);e.va*=q;e.vb*=q;e.a+=e.va*h;e.b+=e.vb*h;const R=Math.hypot(e.a,e.b);if(R>GR){const x=e.a/R,y=e.b/R,n=e.va*x+e.vb*y;e.a=x*GR;e.b=y*GR;if(n>0){const j=n>.12?1.42:1;e.va-=n*x*j;e.vb-=n*y*j;const t=exp(-h*2.2);e.va*=t;e.vb*=t}}}
   e.o.position.copy(e.p).addScaledVector(e.u,e.b).addScaledVector(e.s,e.a);e.o.updateMatrixWorld(true)}}
