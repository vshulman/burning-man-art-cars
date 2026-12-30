const A=()=>window.__app,nap=ms=>new Promise(r=>setTimeout(r,ms));const until=async(f,w,n=200000)=>{const t=performance.now();while(!f()){if(performance.now()-t>n)throw Error('timeout '+w);await nap(100)}};
window.__og=async s=>{const a=A(),V=a.THREE.Vector3,id=q=>a.CARS.findIndex(c=>c.id==q),m=id(s.car),b=id(s.bg),d=s.drv=='bg'?b:m;
 const mine=()=>[a.rigs[m],a.rigs[b]];a.film={cam(){},show:r=>mine().includes(r)};
 await Promise.all([a.ensure(m),a.ensure(b)]);await until(()=>a.rigs[m]&&a.rigs[b]&&a.fl&&a.fl.ready,'models');
 a.select(d);a.set(s.t);a.setMode('drive');a.traffic.stop();if(a.life)a.life.off=1;await until(()=>a.art&&a.art.list,'art');for(const P of a.art.list){for(const k of['root','group','obj','g','far','near'])if(P[k]&&P[k].isObject3D)P[k].position.y=-500}window.__artkeys=Object.keys(a.art.list[0]||{});
 const sun=a.sunAt(s.t),M=a.rigs[m],B=a.rigs[b],c=M.c;
 // f: where the camera looks (over the ground), r: to its right
 const fa=s.dir,f=new V(Math.cos(fa),0,-Math.sin(fa)),r=new V(-f.z,0,f.x),P=new V(s.at[0],0,s.at[1]);
 const place=(g,p,h)=>{g.x=p.x;g.z=p.z;g.h=h;if(g==a.rig){a.S.pos.set(p.x,0,p.z);a.S.h=h;a.S.vx=a.S.vz=0}else a.settle(g)};
 // yaw: angle between the car's nose and the way back to the camera, + is the car's nose to the right of the picture
 const mh=fa+Math.PI-s.yaw,cam=a.cam,F=s.fov||42;place(M,P,mh);
 const bx=(g)=>{g.root.updateMatrixWorld(true);const o=new a.THREE.Box3();for(const w of g.wheelList||[])0;g.root.traverseVisible(q=>{if(q.isMesh&&q.geometry&&!q.isInstancedMesh){const e=new a.THREE.Box3().setFromObject(q);if(e.min.y>-3&&e.max.y<30&&e.getSize(new V()).length()<60)o.union(e)}});return o};
 a.quick=true;for(let i=0;i<4;i++)a.tick(.05);
 const w=c.w/2,H=s.tall||c.tall||4,wd=(c.box?.[2]||1.5)*1.3,ch=Math.cos(mh),sh=Math.sin(mh),pts=[];for(const x of[-w,w])for(const y of[0,H])for(const z of[-wd,wd])pts.push(new V(P.x+x*ch+z*sh,y,P.z-x*sh+z*ch));
 const setCam=(D,ox,ly)=>{cam.clearViewOffset();cam.fov=F;const T=P.clone().addScaledVector(r,ox);cam.position.copy(T).addScaledVector(f,-D).setY(s.y||1.2);cam.lookAt(T.x,ly,T.z);cam.updateProjectionMatrix();cam.updateMatrixWorld(true)};
 const ext=()=>{let x0=9,x1=-9,y0=9,y1=-9;for(const p of pts){const q=p.clone().project(cam);x0=Math.min(x0,q.x);x1=Math.max(x1,q.x);y0=Math.min(y0,q.y);y1=Math.max(y1,q.y)}return[x0,x1,y0,y1]};
 let D=c.w*1.5,ox=0,ly=H*.5;const cx=s.cx??-.27,bw=s.bw||.92,bh=s.bh||1.55;for(let i=0;i<60;i++){setCam(D,ox,ly);const[x0,x1,y0,y1]=ext(),k=Math.max((x1-x0)/bw,(y1-y0)/bh);D*=1+(k-1)*.4;const hh=Math.tan(F*Math.PI/360)*D;ox+=((x0+x1)/2-cx)*hh*cam.aspect*.5;ly+=((y0+y1)/2-(s.cy??-.02))*hh*.4}
 const D2=D+(s.gap||B.c.w*2.2),ta=Math.tan(F*Math.PI/360),bp=cam.position.clone().addScaledVector(f,D2).addScaledVector(r,(s.bx??.62)*D2*ta*cam.aspect);bp.y=0;const yb=fa+Math.PI-(s.byaw??-.7);place(B,bp,yb);
 const pos=cam.position.clone(),q=cam.quaternion.clone();const foc=P.clone().lerp(bp,.15);a.film.foc=foc;a.film.cam=k=>{k.clearViewOffset();k.position.copy(pos);k.quaternion.copy(q);k.fov=F;k.updateProjectionMatrix()};
 a.uTime.value=s.clk||30;a.keys.fire=s.fire===0?0:1;a.state.las=s.las?1:0;a.fl.setLevel(9);a.fl.setBright(1);
 const n=s.ticks||60;for(let i=0;i<n;i++){a.quick=i<n-(s.full||4);if(a.rig.show&&s.sp!=null)a.rig.show.at=s.sp+(i-n)*.4;a.tick(.05);place(M,P,mh);place(B,bp,yb)}
 a.quick=false;if(a.art)a.art.stale=true;a.tick(.001);return JSON.stringify({D:+D.toFixed(1),ox:+ox.toFixed(1),ext:ext().map(v=>+v.toFixed(2)),sun,sz:[a.R.domElement.width,a.R.domElement.height],wh:a.rig.c.id,k:window.__artkeys})};
window.__ogready=1;
