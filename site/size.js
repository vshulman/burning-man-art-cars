// How large the playa is: 1 = the first version (the Man to the Esplanade 430 m), 1.77 = the real one (2,500 ft).
// Places in art.js are written for size 1. Everything that has a place grows apart with PS; nothing itself changes size.
export const PS=1.35;
const W=Math.min(1,(PS-1)*3);
// where a place of size 1 is now, and da: how far it turned around the Man. Inside the Esplanade places also turn into the empty half towards 6:00
export function grow(x,z){let r=Math.hypot(x,z)*PS,a=Math.atan2(x,-z),da=0;if(r<430*PS){da=a*.32*W;a+=da;r=Math.min(r*(1+.9*W*Math.max(0,-Math.cos(a))),Math.max(r,390*PS))}return{x:Math.sin(a)*r,z:-Math.cos(a)*r,da}}
