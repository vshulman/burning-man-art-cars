(()=>{__app.snd.on=false;const A=__app,d=A.dino,S=A.S;const cr=A.comp.render;A.comp.render=()=>{};let u=d.update;d.update=function(dt,e){window.EE=e;return u.call(this,dt,e)};A.tick(.03);const q=EE.cars.find(c=>c.music);d.put(q.x+q.hit+9,q.z+3,3);
let L={near:0,thru:0,stuck:0},H={};
for(let i=0;i<450;i++){A.tick(1/24);const c=Math.cos(d.h),s=-Math.sin(d.h);for(const a of A.life.a){const ox=a.x-d.pos.x,oz=a.z-d.pos.z;const U=Math.max(-2,Math.min(2,ox*c+oz*s)),l=Math.hypot(ox-c*U,oz-s*U);if(a.fade>.3&&l<1.6){L.near++;if(i>12&&l<.55)L.thru++;const h=H[a.i];if(h&&i-h[2]==24){if(a.v>.4&&Math.hypot(a.x-h[0],a.z-h[1])<.25)L.stuck++;H[a.i]=[a.x,a.z,i]}else if(!h||i-h[2]>24)H[a.i]=[a.x,a.z,i]}}}
A.comp.render=cr;console.error('THRU',JSON.stringify(L));return 0})()
