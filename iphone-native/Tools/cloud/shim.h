// Enough of Apple's shading language, on top of plain C++, to run Shaders.metal on a processor. For looking at pictures only.
#pragma once
#include <cmath>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#define __METAL_VERSION__ 1
typedef float f2_ __attribute__((ext_vector_type(2)));typedef float f3_ __attribute__((ext_vector_type(3)));typedef float f4_ __attribute__((ext_vector_type(4)));typedef int i4_ __attribute__((ext_vector_type(4)));typedef int b3_ __attribute__((ext_vector_type(3)));typedef unsigned uint;
#define I static inline __attribute__((always_inline))
I f2_ mk2_(float a,float b){f2_ r;r.x=a;r.y=b;return r;} I f2_ mk2_(float a){return mk2_(a,a);} I f2_ mk2_(f2_ a){return a;}
I f3_ mk3_(float a,float b,float c){f3_ r;r.x=a;r.y=b;r.z=c;return r;} I f3_ mk3_(float a){return mk3_(a,a,a);} I f3_ mk3_(f3_ a){return a;} I f3_ mk3_(f2_ a,float b){return mk3_(a.x,a.y,b);} I f3_ mk3_(float a,f2_ b){return mk3_(a,b.x,b.y);}
struct packed_float3{float x,y,z;};struct packed_float2{float x,y;};I f3_ mk3_(packed_float3 a){return mk3_(a.x,a.y,a.z);} I f2_ mk2_(packed_float2 a){return mk2_(a.x,a.y);}
I f4_ mk4_(float a,float b,float c,float d){f4_ r;r.x=a;r.y=b;r.z=c;r.w=d;return r;} I f4_ mk4_(float a){return mk4_(a,a,a,a);} I f4_ mk4_(f4_ a){return a;} I f4_ mk4_(f3_ a,float b){return mk4_(a.x,a.y,a.z,b);} I f4_ mk4_(f2_ a,float b,float c){return mk4_(a.x,a.y,b,c);} I f4_ mk4_(f2_ a,f2_ b){return mk4_(a.x,a.y,b.x,b.y);}
struct float4x4{f4_ c[4];float4x4(f4_ a,f4_ b,f4_ d,f4_ e){c[0]=a;c[1]=b;c[2]=d;c[3]=e;}};
typedef f2_ float2;typedef f3_ float3;typedef f4_ float4;typedef i4_ int4;
#define float2(...) mk2_(__VA_ARGS__)
#define float3(...) mk3_(__VA_ARGS__)
#define float4(...) mk4_(__VA_ARGS__)
#define V1(F,E) I float F(float a){return E(a);} I f2_ F(f2_ a){return mk2_(E(a.x),E(a.y));} I f3_ F(f3_ a){return mk3_(E(a.x),E(a.y),E(a.z));} I f4_ F(f4_ a){return mk4_(E(a.x),E(a.y),E(a.z),E(a.w));}
#define V2_(F,E) I float F(float a,float b){return E(a,b);} I f2_ F(f2_ a,f2_ b){return mk2_(E(a.x,b.x),E(a.y,b.y));} I f3_ F(f3_ a,f3_ b){return mk3_(E(a.x,b.x),E(a.y,b.y),E(a.z,b.z));} I f4_ F(f4_ a,f4_ b){return mk4_(E(a.x,b.x),E(a.y,b.y),E(a.z,b.z),E(a.w,b.w));}
namespace metal{
I float fr_(float a){return a-__builtin_floorf(a);} I float sg_(float a){return a>0?1.f:a<0?-1.f:0.f;} I float mn_(float a,float b){return a<b?a:b;} I float mx_(float a,float b){return a>b?a:b;} I float st_(float e,float x){return x<e?0.f:1.f;}
V1(floor,__builtin_floorf) V1(fract,fr_) V1(abs,__builtin_fabsf) V1(sqrt,__builtin_sqrtf) V1(exp,expf) V1(exp2,exp2f) V1(log2,log2f) V1(sin,sinf) V1(cos,cosf) V1(asin,asinf) V1(atan,atanf) V1(tan,tanf) V1(sign,sg_)
V2_(min,mn_) V2_(max,mx_) V2_(pow,powf) V2_(fmod,fmodf) V2_(step,st_) V2_(atan2,atan2f) I int min(int a,int b){return a<b?a:b;}
I float rsqrt(float a){return 1.f/__builtin_sqrtf(a);}
I float clamp(float x,float a,float b){return mn_(mx_(x,a),b);} I f2_ clamp(f2_ x,f2_ a,f2_ b){return min(max(x,a),b);} I f3_ clamp(f3_ x,f3_ a,f3_ b){return min(max(x,a),b);}
I float mix(float a,float b,float t){return a+(b-a)*t;} I f2_ mix(f2_ a,f2_ b,float t){return a+(b-a)*t;} I f3_ mix(f3_ a,f3_ b,float t){return a+(b-a)*t;} I f4_ mix(f4_ a,f4_ b,float t){return a+(b-a)*t;}
I float smoothstep(float a,float b,float x){float t=clamp((x-a)/(b-a),0.f,1.f);return t*t*(3.f-2.f*t);}
I float dot(f2_ a,f2_ b){return a.x*b.x+a.y*b.y;} I float dot(f3_ a,f3_ b){return a.x*b.x+a.y*b.y+a.z*b.z;} I float dot(f4_ a,f4_ b){return a.x*b.x+a.y*b.y+a.z*b.z+a.w*b.w;}
template<class T>I float length(T a){return __builtin_sqrtf(dot(a,a));} template<class T>I T normalize(T a){return a*(1.f/__builtin_sqrtf(dot(a,a)));}
I f3_ cross(f3_ a,f3_ b){return mk3_(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} I f3_ reflect(f3_ i,f3_ n){return i-n*(2.f*dot(n,i));}
I f3_ select(f3_ a,f3_ b,b3_ c){return mk3_(c.x?b.x:a.x,c.y?b.y:a.y,c.z?b.z:a.z);}
I f4_ unpack_snorm4x8_to_float(uint v){return max(mk4_((int8_t)(v)/127.f,(int8_t)(v>>8)/127.f,(int8_t)(v>>16)/127.f,(int8_t)(v>>24)/127.f),mk4_(-1.f));} I f4_ unpack_unorm4x8_to_float(uint v){return mk4_((v&255)/255.f,(v>>8&255)/255.f,(v>>16&255)/255.f,(v>>24)/255.f);}
enum class filter{linear,nearest};enum class mip_filter{linear,nearest,none};enum class address{repeat,clamp_to_edge};enum class s_address{repeat,clamp_to_edge};enum class t_address{repeat,clamp_to_edge};enum class compare_func{greater_equal};struct max_anisotropy{int n;constexpr max_anisotropy(int a):n(a){}};
struct sampler{bool rs=false,rt=false,near=false;constexpr void s(filter f){near=f==filter::nearest;}constexpr void s(mip_filter){}constexpr void s(address a){rs=rt=a==address::repeat;}constexpr void s(s_address a){rs=a==s_address::repeat;}constexpr void s(t_address a){rt=a==t_address::repeat;}constexpr void s(compare_func){}constexpr void s(max_anisotropy){}template<class...A>constexpr sampler(A...a){(s(a),...);}};
struct level{float l;explicit level(float a):l(a){}};struct bias{float l;explicit bias(float a):l(a){}};
// texture detail needs to know the neighbouring pixel's position: every pixel runs three times, first one to the right, then one below
struct Rec{int mode=0,k=0;f2_ u[96],v[96];};extern thread_local Rec rec;
inline float fwidth(float x){int k=rec.k++;if(k>95)k=95;if(rec.mode==1){rec.u[k].x=x;return 0;}if(rec.mode==2){rec.v[k].x=x;return 0;}return fabsf(rec.u[k].x-x)+fabsf(rec.v[k].x-x);}
struct Img{int w=0,h=0,d=1,mips=1;std::vector<std::vector<f4_>> m;};
I int wr(int i,int n,bool r){if(r){i%=n;return i<0?i+n:i;}return i<0?0:i>=n?n-1:i;}
I f4_ bil(const Img&t,int l,f2_ u,const sampler&s){int w=std::max(1,t.w>>l),h=std::max(1,t.h>>l);const f4_*p=t.m[l].data();if(!(fabsf(u.x)<1e6f&&fabsf(u.y)<1e6f))return p[0];if(s.near)return p[wr((int)floorf(u.y*h),h,s.rt)*w+wr((int)floorf(u.x*w),w,s.rs)];float x=u.x*w-.5f,y=u.y*h-.5f;int i=(int)floorf(x),j=(int)floorf(y);float a=x-i,b=y-j;int i0=wr(i,w,s.rs),i1=wr(i+1,w,s.rs),j0=wr(j,h,s.rt),j1=wr(j+1,h,s.rt);return (p[j0*w+i0]*(1.f-a)+p[j0*w+i1]*a)*(1.f-b)+(p[j1*w+i0]*(1.f-a)+p[j1*w+i1]*a)*b;}
template<class T>struct texture2d{const Img*t;f4_ at(const sampler&s,f2_ u,float l)const{l=clamp(l,0.f,(float)(t->mips-1));int a=(int)l;float f=l-a;f4_ c=bil(*t,a,u,s);return f>.01f&&a+1<t->mips?c*(1.f-f)+bil(*t,a+1,u,s)*f:c;}
 f4_ sample(const sampler&s,f2_ u,level l)const{return at(s,u,l.l);}f4_ sample(const sampler&s,f2_ u,bias b)const{int k=rec.k++;if(k>95)k=95;if(rec.mode==1){rec.u[k]=u;return at(s,u,0);}if(rec.mode==2){rec.v[k]=u;return at(s,u,0);}f2_ a=rec.u[k]-u,c=rec.v[k]-u;a.x*=t->w;a.y*=t->h;c.x*=t->w;c.y*=t->h;float la=dot(a,a),lc=dot(c,c),hi=mx_(la,lc),lo=mx_(mn_(la,lc),hi/16.f);return at(s,u,.5f*log2f(mx_(lo,1e-9f))+b.l);}f4_ sample(const sampler&s,f2_ u)const{return sample(s,u,bias(0));}};
template<class T>struct texture3d{const Img*t;f4_ sample(const sampler&s,f3_ u,level)const{const f4_*p=t->m[0].data();int w=t->w,h=t->h,d=t->d;if(s.near)return p[(wr((int)floorf(u.z*d),d,0)*h+wr((int)floorf(u.y*h),h,0))*w+wr((int)floorf(u.x*w),w,0)];float x=u.x*w-.5f,y=u.y*h-.5f,z=u.z*d-.5f;int i=(int)floorf(x),j=(int)floorf(y),k=(int)floorf(z);f3_ f=mk3_(x-i,y-j,z-k);f4_ r=mk4_(0.f);for(int q=0;q<8;q++){int a=q&1,b=q>>1&1,c=q>>2;float e=(a?f.x:1-f.x)*(b?f.y:1-f.y)*(c?f.z:1-f.z);r+=p[(wr(k+c,d,s.rs)*h+wr(j+b,h,s.rs))*w+wr(i+a,w,s.rs)]*e;}return r;}};
template<class T>struct depth2d{const std::vector<float>*p;int w,h;float sample(const sampler&,f2_ u)const{return (*p)[wr((int)floorf(u.y*h),h,0)*w+wr((int)floorf(u.x*w),w,0)];}float sample(const sampler&s,f2_ u,level)const{return sample(s,u);}
 float sample_compare(const sampler&,f2_ u,float z)const{float x=u.x*w-.5f,y=u.y*h-.5f;if(!(fabsf(x)<1e7f&&fabsf(y)<1e7f))return 1;int i=(int)floorf(x),j=(int)floorf(y);float a=x-i,b=y-j;auto g=[&](int i,int j){return z>=(*p)[wr(j,h,0)*w+wr(i,w,0)]?1.f:0.f;};return (g(i,j)*(1-a)+g(i+1,j)*a)*(1-b)+(g(i,j+1)*(1-a)+g(i+1,j+1)*a)*b;}};
}
#define vertex static
#define fragment static
#define constant const
#define device
#define thread
#undef I
