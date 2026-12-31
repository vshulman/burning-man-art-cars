module.exports=async({pg,ev,log,shot})=>{const P=process.env.P||'n',T=(process.env.T||'17,22').split(',');
 await ev(`document.head.insertAdjacentHTML('beforeend','<style>body>*:not(#c){visibility:hidden!important}body *:not(#c){visibility:hidden!important}</style>');setMode('drive');setMax(true);dpr=1;resize();window.pose=null;const o=cam.lookAt;cam.lookAt=function(a,b,c){const f=window.pose;if(f){cam.position.set(f[0],f[1],f[2]);cam.fov=f[6];cam.clearViewOffset();return o.call(cam,f[3],f[4],f[5])}return o.call(cam,a,b,c)}`);
 await pg.waitForFunction('__ev("life&&life.folk")');log('people');
 const V={side:[9,1.0,5.5,6.5,.55,.6,38],trail:[-9,1.6,3.2,1,.2,.4,42],after:[-22,1.5,3,-14,0,.4,45],close:[8.6,.45,2.6,7.0,.32,.0,34]};
 for(const t of T){await ev(`__app.set(${t},0);dirty=1;for(let i=0;i<20;i++)tick(1/30);
   const r=life.a.filter(a=>a.k=='ride').slice(0,3);window.Rr=r;const x=S.pos.x+20,z=S.pos.z+7;r.forEach((a,i)=>{a.lead=null;a.fol=null;a.x=x-i*1.7;a.z=z+i*.9;a.h=0;a.v=4.2+i*.2;a.cr=4.6;a.fade=1;a.face=null});window.O=[x,z];
   window.stp=n=>{for(let i=0;i<n;i++){for(const a of r){a.tx=a.x+300;a.tz=a.z;a.out=0}const f=r[0],p=V[vw];pose=[f.x-7+p[0],p[1],f.z+p[2],f.x-7+p[3],p[4],f.z+p[5],p[6]];tick(1/60)}};window.V=${JSON.stringify(V)};`.replace(/\bV\[vw\]/,'window.V[window.vw]').replace('pose=[f','window.pose=[f'));
  for(const v in V){await ev(`window.vw='${v}';stp(90)`);await shot(P+t+v)}log(t)}}
