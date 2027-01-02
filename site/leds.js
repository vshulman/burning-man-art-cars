// The small lights on the two bicycles: how they were, and seven other ways to light them. One button goes through them.
export const MODES=['as it was','rainbow','fire','ice','bubblegum','comets','fireflies','disco'];
// what the two lamps on the button show
const LAMPS={beater:['#ff3a5c','#3f9bff'],ebike:['#2f9dff','#9a5cff']},PAIR=[0,['#ff2f2f','#35d6ff'],['#ff3a0c','#ffb020'],['#dff6ff','#2f7bff'],['#ff3fa4','#8b4dff'],['#37ffc0','#3a4dff'],['#ffcf7a','#ff9a2e'],['#ff38e0','#58ff3a']];
export const lamps=(bike,m)=>m?PAIR[m]:LAMPS[bike];
export const LED={beater:{value:0},ebike:{value:0}};
export const isLed=(nm,bike)=>!!bike&&(nm=='bkled'||nm=='bkglow');
// u: metres along the wire, i: which lamp, t: the clock
const GL=`
#define BKLED
uniform int uLed;
float lh(float n){return fract(sin(n*12.99+3.)*43758.5);}
float ln(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(lh(i),lh(i+1.),f);}
vec3 lhue(float h){vec3 c=clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);return c*c;}
vec3 ledc(float u,float i,float t){
 if(uLed==1)return lhue(u*.85-t*.30)*1.25;
 if(uLed==2){float n=ln(u*9.-t*2.6)*.65+ln(u*23.+t*4.1)*.35;return mix(mix(vec3(.75,.012,.0),vec3(1.,.17,.004),smoothstep(.15,.5,n)),vec3(1.,.50,.06),smoothstep(.55,.9,n))*(.35+1.25*n);}
 if(uLed==3){float h=lh(i),s=pow(.5+.5*sin(t*(.9+h*1.6)+h*50.),9.);return mix(vec3(.012,.16,.95)*(.55+.45*sin(u*4.-t*.9)),vec3(.62,.90,1.)*1.7,s);}
 if(uLed==4){float w=.5+.5*sin(u*7.-t*1.7);return mix(vec3(1.,.035,.30),vec3(.30,.05,1.),w*w*(3.-2.*w))*1.15;}
 if(uLed==5){float p=fract(u*.72-t*.55),b=exp(-(1.-p)*6.5);return mix(vec3(.05,.06,.85),vec3(.06,1.,.55),b)*(.10+1.5*b)+vec3(.8,1.,.95)*smoothstep(.965,1.,p)*1.5;}
 if(uLed==6){float h=lh(i),s=.5+.5*sin(t*(.5+h*.9)+h*60.);return vec3(1.,.42,.085)*(.10+1.4*s*s*s);}
 float h=lh(i),k=t*1.9+h*3.,a=floor(k),f=smoothstep(0.,.35,fract(k));return mix(lhue(lh(i+a*7.)),lhue(lh(i+a*7.+7.)),f)*1.2;}`;
export const ledF=f=>f.replace('#include <common>','#include <common>'+GL);
// the same on the page's side, rounded to one colour: for the light the bike throws on its rider and on the ground. s: where along the bike, 0 or 1
const sm=(x,a,b)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)},mx=(a,b,t)=>a.map((x,i)=>x+(b[i]-x)*t),hue=h=>[0,.667,.333].map(o=>{const q=(h+o)%1,c=Math.min(1,Math.max(0,Math.abs((q<0?q+1:q)*6-3)-1));return c*c});
export function glowOf(m,t,s){
 if(m==1)return hue(s*.35-t*.30);if(m==2){const n=.5+.25*Math.sin(t*7.3+s*9)+.25*Math.sin(t*11.9+s*4);return mx([.9,.07,.0],[1,.34,.03],n).map(x=>x*(.7+.4*n))}
 if(m==3)return mx([.05,.28,1],[.45,.75,1],.35+.3*Math.sin(t*.9+s*3));if(m==4)return mx([1,.05,.34],[.34,.07,1],.5+.5*Math.sin(s*3-t*1.7));
 if(m==5)return mx([.06,.10,.85],[.08,1,.58],Math.exp(-(1-((s*.5-t*.55)%1+1)%1)*3));if(m==6)return [1,.46,.12].map(x=>x*(.72+.2*Math.sin(t*.8+s*4)));
 const k=t*.95+s*.5,a=Math.floor(k),r=n=>{const q=Math.sin(n*12.99+3)*43758.5;return q-Math.floor(q)};return mx(hue(r(a+s)),hue(r(a+1+s)),sm(k-a,0,.35))}
