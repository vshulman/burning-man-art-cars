/*! Contains code based on FidelityFX Super Resolution 1, Copyright (c) 2021 Advanced Micro Devices, Inc. All rights reserved.
Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE. */
// Phones: the scene is drawn with fewer pixels, and this last pass draws it at full size along its edges and sharpens it a little.
// Based on AMD FidelityFX Super Resolution 1 (EASU and RCAS), MIT licence, Copyright (c) 2021 Advanced Micro Devices, Inc., both steps in one pass.
import * as THREE from 'three';
import {filmU,FILM} from './film.js';
import {FullScreenQuad} from 'three/addons/postprocessing/Pass.js';
export class Sharp{
 constructor(k=.5){this.rt=new THREE.WebGLRenderTarget(4,4,{depthBuffer:false,type:THREE.UnsignedByteType,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,generateMipmaps:false});this.u={t:{value:this.rt.texture},uK:{value:k},uT:{value:0},uHdr:{value:0},...filmU};
  this.q=new FullScreenQuad(new THREE.ShaderMaterial({uniforms:this.u,depthTest:false,depthWrite:false,toneMapped:false,vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`
varying vec2 vUv;uniform sampler2D t;uniform float uK,uT,uHdr;
${FILM}float lu(vec3 c){return c.g+.5*(c.r+c.b);}
void edge(inout vec2 d,inout float n,float w,float a,float b,float c,float e,float f){float x=e-b,y=f-a;d+=w*vec2(x,y);float p=clamp(abs(x)/max(max(abs(e-c),abs(c-b)),1.5e-5),0.,1.),q=clamp(abs(y)/max(max(abs(f-c),abs(c-a)),1.5e-5),0.,1.);n+=w*(p*p+q*q);}
void tap(inout vec4 s,vec2 o,vec2 d,vec2 l2,float lob,float clp,vec3 c){vec2 v=vec2(dot(o,d),dot(o,vec2(-d.y,d.x)))*l2;float r=min(dot(v,v),clp),b=.4*r-1.,a=lob*r-1.;b*=b;a*=a;float w=(1.5625*b-.5625)*a;s+=vec4(c*w,w);}
float hh(vec2 p){p=fract(p*vec2(443.897,441.423));p+=dot(p,p.yx+19.19);return fract((p.x+p.y)*p.x);}
#define T(x,y) texelFetch(t,clamp(i+ivec2(x,y),ivec2(0),z),0).rgb
void main(){ivec2 z=textureSize(t,0)-1;vec2 p=vUv*vec2(z+1)-.5,f=fract(p);ivec2 i=ivec2(floor(p));
 vec3 F=T(0,0),G=T(1,0),J=T(0,1),K=T(1,1),B=T(0,-1),C=T(1,-1),E=T(-1,0),H=T(2,0),I=T(-1,1),L=T(2,1),N=T(0,2),O=T(1,2);
 float lf=lu(F),lg=lu(G),lj=lu(J),lk=lu(K);vec2 d=vec2(0.);float n=0.;
 edge(d,n,(1.-f.x)*(1.-f.y),lu(B),lu(E),lf,lg,lj);edge(d,n,f.x*(1.-f.y),lu(C),lf,lg,lu(H),lk);edge(d,n,(1.-f.x)*f.y,lf,lu(I),lj,lk,lu(N));edge(d,n,f.x*f.y,lg,lj,lk,lu(L),lu(O));
 float q=dot(d,d);d=q<3.05e-5?vec2(1.,0.):d*inversesqrt(q);n*=.5;n*=n;
 vec2 l2=vec2(1.+(1./max(abs(d.x),abs(d.y))-1.)*n,1.-.5*n);float lob=.5-.29*n,clp=1./lob;vec4 s=vec4(0.);
 tap(s,vec2(0.,-1.)-f,d,l2,lob,clp,B);tap(s,vec2(1.,-1.)-f,d,l2,lob,clp,C);tap(s,vec2(-1.,0.)-f,d,l2,lob,clp,E);tap(s,-f,d,l2,lob,clp,F);tap(s,vec2(1.,0.)-f,d,l2,lob,clp,G);tap(s,vec2(2.,0.)-f,d,l2,lob,clp,H);
 tap(s,vec2(-1.,1.)-f,d,l2,lob,clp,I);tap(s,vec2(0.,1.)-f,d,l2,lob,clp,J);tap(s,vec2(1.,1.)-f,d,l2,lob,clp,K);tap(s,vec2(2.,1.)-f,d,l2,lob,clp,L);tap(s,vec2(0.,2.)-f,d,l2,lob,clp,N);tap(s,vec2(1.,2.)-f,d,l2,lob,clp,O);
 vec3 lo=min(min(F,G),min(J,K)),hi=max(max(F,G),max(J,K)),c=clamp(s.rgb/s.w,lo,hi);
 // sharpening: away from the average around, less where there is no room left before black or white
 vec3 m=.25*(mix(mix(F,G,f.x),mix(J,K,f.x),f.y)*2.+mix(mix(E,F,f.x),mix(I,J,f.x),f.y)*.5+mix(mix(G,H,f.x),mix(K,L,f.x),f.y)*.5+mix(mix(B,C,f.x),mix(F,G,f.x),f.y)*.5+mix(mix(J,K,f.x),mix(N,O,f.x),f.y)*.5);
 vec3 a=sqrt(clamp(min(lo,1.-hi)/max(hi,1e-3),0.,1.));c=clamp(c+(c-m)*uK*(.35+.65*a),0.,1.);
 // the film grain belongs on top, or it would be sharpened too
 if(uF>0.){vec3 v=uHdr>.5?3.3*c*c:c;v=max(v+filmGrain(v,vUv)*uF,0.);c=uHdr>.5?sqrt(v/3.3):v;}else{float g=hh(gl_FragCoord.xy+fract(uT)*61.)-.5;if(uHdr>.5){vec3 v=3.3*c*c;v=max(v+g*(.012+.010*(1.-min(1.,dot(v,vec3(.33))))),0.);c=sqrt(v/3.3);}else c+=g*(.012+.010*(1.-pow(lu(c)*.5,2.2)));}
 gl_FragColor=vec4(c,1.);}`}))}
 size(w,h){this.rt.setSize(Math.max(4,w|0),Math.max(4,h|0))}
 // draw: what fills the small picture
 draw(R,draw,time,hdr){R.setRenderTarget(this.rt);draw(R);this.u.uT.value=time;this.u.uHdr.value=hdr;R.setRenderTarget(null);this.q.render(R)}
}
