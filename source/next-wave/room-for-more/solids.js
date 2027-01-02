// what stands on the playa, looked up by place. People, bikes and cars ask for the obstacles around them instead of going through all of them every frame,
// so more art doesn't make each of them slower. The answer holds everything within `m` metres of the edge (or more), in the old order, so nobody moves differently.
// An obstacle that changes its size later carries its largest one in `max`
const ALL=new WeakMap(),NO=[];
class Grid{constructor(l,m){this.l=l;this.m=m;this.s=m>16?32:16;this.clear()}
 clear(){this.g=new Map();this.n=0;this.e=null}
 add(o){const s=this.s,r=Math.max(o[2],o.max||0)+this.m;for(let i=Math.floor((o[0]-r)/s),I=Math.floor((o[0]+r)/s);i<=I;i++)for(let j=Math.floor((o[1]-r)/s),J=Math.floor((o[1]+r)/s);j<=J;j++){const k=i*4096+j;let a=this.g.get(k);if(!a)this.g.set(k,a=[]);a.push(o)}}
 at(x,z){const l=this.l;if(this.n!=l.length||this.e!==l[l.length-1]){if(this.n>l.length||this.n&&l[this.n-1]!==this.e)this.clear();while(this.n<l.length)this.add(l[this.n++]);this.e=l[l.length-1]}
  return this.g.get(Math.floor(x/this.s)*4096+Math.floor(z/this.s))||NO}}
export const nearby=(l,x,z,m=8)=>{let a=ALL.get(l);if(!a)ALL.set(l,a={});return(a[m]||(a[m]=new Grid(l,m))).at(x,z)};
