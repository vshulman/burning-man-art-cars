// Draws a moment written by dump.swift with the app's own shaders, on the processor: raster <pack> <dump> <tex dir> <out.ppm>
#include <cstdio>
#include <thread>
#include <atomic>
#include <functional>
#include <string>
#include <zlib.h>
#include "shim.h"
thread_local metal::Rec metal::rec;
#include "Shaders.metal"
#undef vertex
#undef fragment
#undef constant
#undef device
#undef thread
#undef float2
#undef float3
#undef float4
typedef std::vector<f4_> Buf;static int NT=std::max(1u,std::thread::hardware_concurrency());
static void par(int n,std::function<void(int)>f){std::atomic<int>k{0};std::vector<std::thread>t;for(int i=0;i<NT;i++)t.emplace_back([&]{for(int j;(j=k++)<n;)f(j);});for(auto&x:t)x.join();}
static std::vector<uint8_t> file(const char*p){FILE*f=fopen(p,"rb");if(!f){printf("no %s\n",p);exit(1);}fseek(f,0,2);std::vector<uint8_t>v(ftell(f));rewind(f);(void)!fread(v.data(),1,v.size(),f);fclose(f);return v;}
static uint8_t*P;template<class T>static T rd(){T v;memcpy((void*)&v,P,sizeof v);P+=sizeof v;return v;}static int ri(){return rd<int32_t>();}template<class T>static std::vector<T> ra(){int n=ri();std::vector<T>v(n);memcpy((void*)v.data(),P,n*sizeof(T));P+=n*sizeof(T);return v;}
static void mip(Img&t){while((std::max(t.w,t.h)>>t.m.size())>0){int l=t.m.size(),w=std::max(1,t.w>>l),h=std::max(1,t.h>>l),W=std::max(1,t.w>>(l-1)),H=std::max(1,t.h>>(l-1));Buf b(w*h);auto&a=t.m[l-1];for(int y=0;y<h;y++)for(int x=0;x<w;x++){int x1=std::min(W-1,2*x+1),y1=std::min(H-1,2*y+1);b[y*w+x]=(a[2*y*W+2*x]+a[2*y*W+x1]+a[y1*W+2*x]+a[y1*W+x1])*.25f;}t.m.push_back(b);}t.mips=t.m.size();}
static Img e5(const uint8_t*p,int w,int h,int n){Img t;t.w=w;t.h=h;t.mips=n;for(int l=0;l<n;l++){int W=w>>l,H=h>>l;Buf b(W*H);for(int i=0;i<W*H;i++){uint32_t v;memcpy(&v,p,4);p+=4;float s=ldexpf(1.f,(int)(v>>27)-24);b[i]=mk4_((v&511)*s,(v>>9&511)*s,(v>>18&511)*s,1);}t.m.push_back(b);}return t;}
struct Tgt{int w,h;Buf col;std::vector<float>z;Tgt(int w,int h,f4_ c=mk4_(0.f)):w(w),h(h),col(w*h,c),z(w*h,0.f){}};
// triangles: clip to the near plane, then fill, interpolating every float of the vertex output
template<class O,class S>static void tri(const O*v,int W,int H,int y0,int y1,S shade){O q[4];int n=0;for(int i=0;i<3;i++){const O&a=v[i],&b=v[(i+1)%3];const float e=1e-3f;bool ia=a.pos.w>e,ib=b.pos.w>e;if(ia)q[n++]=a;if(ia!=ib){float t=(e-a.pos.w)/(b.pos.w-a.pos.w);const float*x=(const float*)&a,*y=(const float*)&b;float*o=(float*)&q[n++];for(size_t k=0;k<sizeof(O)/4;k++)o[k]=x[k]+(y[k]-x[k])*t;}}
 for(int k=1;k+1<n;k++){const O&A=q[0],&B=q[k],&C=q[k+1];struct D3{double x,y,z;};auto sc=[&](const O&p){double w=p.pos.w;return D3{(p.pos.x/w*.5+.5)*W,(.5-p.pos.y/w*.5)*H,p.pos.z/w};};D3 a=sc(A),b=sc(B),c=sc(C);double ar=(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);if(ar==0||!(fabs(ar)<1e30))continue;double ia=1/ar,wa=1/A.pos.w,wb=1/B.pos.w,wc=1/C.pos.w;
  int X0=(int)std::max(0.,floor(std::min({a.x,b.x,c.x}))),X1=(int)std::min((double)W-1,ceil(std::max({a.x,b.x,c.x}))),Y0=(int)std::max((double)y0,floor(std::min({a.y,b.y,c.y}))),Y1=(int)std::min((double)y1-1,ceil(std::max({a.y,b.y,c.y})));
  auto at=[&](double x,double y,O&o){double u=((b.x-x)*(c.y-y)-(b.y-y)*(c.x-x))*ia,v=((c.x-x)*(a.y-y)-(c.y-y)*(a.x-x))*ia,w=1-u-v;double z=u*a.z+v*b.z+w*c.z,pu=u*wa,pv=v*wb,pw=w*wc,s=1/(pu+pv+pw);pu*=s;pv*=s;pw*=s;const float*fa=(const float*)&A,*fb=(const float*)&B,*fc=(const float*)&C;float*f=(float*)&o;for(size_t k=4;k<sizeof(O)/4;k++)f[k]=fa[k]*pu+fb[k]*pv+fc[k]*pw;o.pos=mk4_(x,y,z,1/s);};
  for(int y=Y0;y<=Y1;y++)for(int x=X0;x<=X1;x++){double px=x+.5f,py=y+.5f,u=((b.x-px)*(c.y-py)-(b.y-py)*(c.x-px))*ia,v=((c.x-px)*(a.y-py)-(c.y-py)*(a.x-px))*ia;if(u<0||v<0||u+v>1)continue;shade(x,y,u*a.z+v*b.z+(1-u-v)*c.z,at);}}}
template<class O,class F,class A>static auto thrice(int x,int y,F f,A&at){O o;metal::rec.mode=1;metal::rec.k=0;at(x+1.5f,y+.5f,o);f(o);metal::rec.mode=2;metal::rec.k=0;at(x+.5f,y+1.5f,o);f(o);metal::rec.mode=0;metal::rec.k=0;at(x+.5f,y+.5f,o);return f(o);}
static void full(Tgt&t,std::function<f4_(QOut)>f){par(t.h,[&](int y){for(int x=0;x<t.w;x++){QOut o;o.pos=mk4_(x+.5f,y+.5f,0,1);float u=(x+.5f)/t.w,v=(y+.5f)/t.h;o.uv=mk4_(u,v,u*2-1,1-v*2);t.col[y*t.w+x]=f(o);}});}
template<class O>static void blend(Tgt&t,const std::vector<O>&v,std::function<TOut(O)>f){const int B=16;par((t.h+B-1)/B,[&](int b){for(size_t i=0;i+2<v.size();i+=3)tri(&v[i],t.w,t.h,b*B,std::min(t.h,b*B+B),[&](int x,int y,float,auto&at){O o;at(x+.5f,y+.5f,o);TOut r=f(o);f4_&d=t.col[y*t.w+x];d=r.col+d*(1-r.col.w);});});}
static void dbg(const char*n,int w,int h,const Buf&b,float g=1){if(!getenv("DBG"))return;FILE*f=fopen((std::string("/tmp/cloudshot/d_")+n+".ppm").c_str(),"wb");fprintf(f,"P6 %d %d 255\n",w,h);for(auto&q:b)for(int k=0;k<3;k++){float x=(k==0?q.x:k==1?q.y:q.z)*g;fputc((int)(powf(std::min(1.f,std::max(0.f,x/(1+x))),.45f)*255),f);}fclose(f);}
int main(int c,char**v){auto pk=file(v[1]),dm=file(v[2]);P=dm.data();int W=ri(),H=ri();std::vector<int>ms,mc;for(int n=ri();n--;){ms.push_back(ri());mc.push_back(ri());}
 struct Mt{MatU u;int c,n,r,cast;};std::vector<Mt>mt;for(int n=ri();n--;){Mt m;m.u=rd<MatU>();m.c=ri();m.n=ri();m.r=ri();m.cast=ri();mt.push_back(m);}
 std::vector<Img>tx;{int n=ri();std::vector<std::string>nm;std::vector<int>sr;tx.resize(n);for(int i=0;i<n;i++){auto s=ra<char>();nm.push_back(s.data());tx[i].w=tx[i].h=ri();sr.push_back(ri());}par(n,[&](int i){auto d=file((std::string(v[3])+"/"+nm[i]+".rgba").c_str());int s=tx[i].w;Buf b(s*s);for(int k=0;k<s*s;k++){f4_ q=mk4_(d[4*k]/255.f,d[4*k+1]/255.f,d[4*k+2]/255.f,1);if(sr[i]){q.x=powf(q.x,2.2f);q.y=powf(q.y,2.2f);q.z=powf(q.z,2.2f);}b[k]=q;}tx[i].m.push_back(b);mip(tx[i]);});}
 int o[16];for(int i=0;i<16;i++)o[i]=ri();const uint8_t*K=pk.data();const Vtx*vb=(const Vtx*)(K+o[0]);const uint32_t*ix=(const uint32_t*)(K+o[2]);Img sky=e5(K+o[4],2048,512,1),env=e5(K+o[6],128,64,6),nz,cu,fv,fo;
 nz.w=nz.h=256;{const uint8_t*p=K+o[8];for(int l=0;256>>l;l++){int n=256>>l;Buf b(n*n);for(auto&q:b)q=mk4_(*p++/255.f);nz.m.push_back(b);}nz.mips=nz.m.size();}
 cu.w=cu.h=cu.d=48;{const uint8_t*p=K+o[10];Buf b(48*48*48);for(auto&q:b){q=mk4_(p[0]/255.f,p[1]/255.f,p[2]/255.f,1);p+=4;}cu.m.push_back(b);}
 fv.w=640;fv.h=512;fv.d=160;{std::vector<uint8_t>d(640*512*160);z_stream z{};inflateInit2(&z,-15);z.next_in=(Bytef*)(K+o[12]);z.avail_in=o[13];z.next_out=d.data();z.avail_out=d.size();inflate(&z,Z_FINISH);Buf b(d.size());for(size_t i=0;i<d.size();i++)b[i]=mk4_(d[i]/255.f);fv.m.push_back(b);}
 fo.w=80;fo.h=64;fo.d=20;{Buf b(80*64*20);for(size_t i=0;i<b.size();i++)b[i]=mk4_(K[o[14]+i]/255.f);fo.m.push_back(b);}
 int pc=ri(),pn=ri();auto st=ra<Inst>();auto pts=ra<PointU>();auto trk=ra<TrackV>();int nf=ri();
 Img tk;tk.w=tk.h=4096;{Tgt t(4096,4096,mk4_(.502f,0,0,0));std::vector<KOut>q;for(size_t i=0;i<trk.size();i++)q.push_back(vs_track(i,trk.data()));for(size_t i=0;i+2<q.size();i+=3)tri(&q[i],4096,4096,0,4096,[&](int x,int y,float,auto&at){KOut k;at(x+.5f,y+.5f,k);f4_ r=fs_track(k);f4_&d=t.col[y*4096+x];d=r*r.w+d*(1-r.w);});tk.m.push_back(t.col);mip(tk);}
 Buf sum(W*H,mk4_(0.f));FrameU F;
 for(int fr=0;fr<nf;fr++){F=rd<FrameU>();FrameU M=rd<FrameU>();auto L=ra<LightU>();auto in=ra<Inst>();struct D{int m,mat,dyn,first,n;};std::vector<D>dl[4];for(auto&l:dl){l.resize(ri());for(auto&d:l)d=rd<D>();}auto bm=ra<BeamU>();auto pf=ra<PuffU>();auto fl=ra<FlameU>();auto gb=ra<GBeam>();I4 gc=rd<I4>();
  auto shadow=[&](std::vector<D>&l,const M4&m,int S){Tgt t(S,S);par(16,[&](int b){for(auto&d:l)for(int i=0;i<d.n;i++){const Inst*ib=(d.dyn?in.data():st.data())+d.first;for(int k=0;k<mc[d.m];k+=3){SOut s[3];for(int j=0;j<3;j++)s[j]=vs_shadow(ix[ms[d.m]+k+j],i,vb,ib,m);tri(s,S,S,b*S/16,(b+1)*S/16,[&](int x,int y,float z,auto&){float&q=t.z[y*S+x];if(z>q&&z<=1)q=z;});}}});return t.z;};
  auto kz=shadow(dl[2],F.keyM,2048),hz=shadow(dl[3],F.headM,1024);depth2d<float>tK{&kz,2048,2048},tH{&hz,1024,1024};
  Img gl;gl.w=gl.h=256;{Tgt t(256,256);full(t,[&](QOut q){return fs_glight(q,F,gb.data(),gc);});gl.m.push_back(t.col);mip(gl);}texture2d<float>tS{&sky},tE{&env},tN{&nz},tG{&gl},tT{&tk};
  auto draw=[&](std::vector<D>&l,const FrameU&f,Tgt&t){std::vector<std::vector<VOut>>vs(l.size());par(l.size(),[&](int a){auto&d=l[a];const Inst*ib=(d.dyn?in.data():st.data())+d.first;for(int i=0;i<d.n;i++)for(int k=0;k<mc[d.m];k+=3){VOut q[3];bool x0=1,x1=1,yy0=1,yy1=1,z=1;for(int j=0;j<3;j++){q[j]=vs_mesh(ix[ms[d.m]+k+j],i,vb,ib,f);f4_ p=q[j].pos;x0&=p.x<-p.w;x1&=p.x>p.w;yy0&=p.y<-p.w;yy1&=p.y>p.w;z&=p.w<=0;}if(x0||x1||yy0||yy1||z)continue;for(auto&e:q)vs[a].push_back(e);}});
   // depth first, then colour only where it wins
   par(32,[&](int b){int y0=b*t.h/32,y1=(b+1)*t.h/32;for(auto&q:vs)for(size_t i=0;i<q.size();i+=3)tri(&q[i],t.w,t.h,y0,y1,[&](int x,int y,float z,auto&){float&e=t.z[y*t.w+x];if(z>e)e=z;});});
   par(64,[&](int b){int y0=b*t.h/64,y1=(b+1)*t.h/64;for(size_t a=0;a<l.size();a++){auto&m=mt[l[a].mat];texture2d<float>c{m.c>=0?&tx[m.c]:&nz},n{m.n>=0?&tx[m.n]:&nz},r{m.r>=0?&tx[m.r]:&nz};auto&q=vs[a];for(size_t i=0;i<q.size();i+=3)tri(&q[i],t.w,t.h,y0,y1,[&](int x,int y,float z,auto&at){if(z<t.z[y*t.w+x])return;GOut g=thrice<VOut>(x,y,[&](VOut&o){return fs_mesh(o,f,L.data(),m.u,c,n,r,tS,tE,tN,tK,tH,tG);},at);t.col[y*t.w+x]=g.col;});}});};
  Tgt mi(W/2,H/2);draw(dl[1],M,mi);auto quads=[&](auto*b,int n,auto f,int k){std::vector<BOut>q;for(int i=0;i<n;i++)for(int j=0;j<k;j++)q.push_back(f(j,i,b));return q;};depth2d<float>mz{&mi.z,mi.w,mi.h};texture3d<float>vC{&cu},vV{&fv},vO{&fo};
  blend<BOut>(mi,quads(bm.data(),bm.size(),[&](int j,int i,auto*b){return vs_beam(j,i,b,M);},6),[&](BOut o){return fs_beam(o,M,mz,tN);});blend<BOut>(mi,quads(fl.data(),fl.size(),[&](int j,int i,auto*b){return vs_flame(j,i,b,M);},36),[&](BOut o){return fs_flame(o,M,mz,vV,vO,vC);});
  dbg("mirror",mi.w,mi.h,mi.col);dbg("gl",256,256,gl.m[0]);
  Img mr;mr.w=mi.w;mr.h=mi.h;mr.m.push_back(mi.col);mip(mr);texture2d<float>tM{&mr};
  Tgt t(W,H);std::vector<GVOut>g;for(int i=0;i<6;i++)g.push_back(vs_ground(i,F));draw(dl[0],F,t);
  texture2d<float>gC{&tx[pc]},gN{&tx[pn]};par(64,[&](int b){for(int k=0;k<6;k+=3)tri(&g[k],W,H,b*H/64,(b+1)*H/64,[&](int x,int y,float z,auto&at){if(z<=t.z[y*W+x])return;t.z[y*W+x]=z;t.col[y*W+x]=thrice<GVOut>(x,y,[&](GVOut&o){return fs_ground(o,F,L.data(),gC,gN,tT,tS,tE,tN,tK,tH,tG,tM);},at).col;});});
  {Tgt s(W,H);full(s,[&](QOut q){int x=q.pos.x,y=q.pos.y;return t.z[y*W+x]>0?t.col[y*W+x]:fs_sky(q,F,tS,tN).col;});t.col=s.col;}
  dbg("opaque",W,H,t.col);depth2d<float>tD{&t.z,W,H};{Tgt s((W+2)/3,(H+2)/3);full(s,[&](QOut q){return fs_shafts(q,F,L.data(),tD,tH,tN);});Img a;a.w=s.w;a.h=s.h;a.m.push_back(s.col);texture2d<float>ta{&a};Tgt e(W,H);full(e,[&](QOut q){return f4_(fs_copy(q,F,ta));});for(int i=0;i<W*H;i++)t.col[i]+=e.col[i];}
  blend<BOut>(t,quads(pts.data(),pts.size(),[&](int j,int i,auto*b){return vs_point(j,i,b,F,tD);},6),[&](BOut o){return fs_point(o);});blend<BOut>(t,quads(bm.data(),bm.size(),[&](int j,int i,auto*b){return vs_beam(j,i,b,F);},6),[&](BOut o){return fs_beam(o,F,tD,tN);});
  dbg("beams",W,H,t.col);blend<BOut>(t,quads(pf.data(),pf.size(),[&](int j,int i,auto*b){return vs_puff(j,i,b,F);},6),[&](BOut o){return fs_puff(o,F,tD,tS,vC,tG);});blend<BOut>(t,quads(fl.data(),fl.size(),[&](int j,int i,auto*b){return vs_flame(j,i,b,F);},36),[&](BOut o){return fs_flame(o,F,tD,vV,vO,vC);});
  int bad=0;for(int i=0;i<W*H;i++){f4_ q=t.col[i];if(!(q.x+q.y+q.z<1e6f)||q.x<0||q.y<0||q.z<0){bad++;q=mk4_(0.f);}float l=std::max({q.x,q.y,q.z});sum[i]+=q/(1.f+l);}if(bad)printf("frame %d: %d bad pixels\n",fr,bad);}
 Img a;a.w=W;a.h=H;a.m.push_back(sum);for(auto&q:a.m[0]){q/=(float)nf;q/=1.f-std::min(.9999f,std::max({q.x,q.y,q.z}));q.w=1;}a.mips=1;
 std::vector<Img>dn;int w=W/2,h=H/2;for(int l=0;l<6;l++){const Img&s=l?dn[l-1]:a;texture2d<float>ts{&s};PostU p;p.a=mk4_(1.f/s.w,1.f/s.h,l?0.f:F.tint.w,0);Tgt t(w,h);full(t,[&](QOut q){return fs_down(q,p,ts);});Img i;i.w=w;i.h=h;i.m.push_back(t.col);dn.push_back(i);w=std::max(2,w/2);h=std::max(2,h/2);}
 for(int l=5;l>0;l--){PostU p;p.a=mk4_(1.f/dn[l].w,1.f/dn[l].h,0,1.f);texture2d<float>ts{&dn[l]};Tgt t(dn[l-1].w,dn[l-1].h);full(t,[&](QOut q){return fs_up(q,p,ts);});for(size_t i=0;i<t.col.size();i++)dn[l-1].m[0][i]+=t.col[i];}
 dbg("bloom",dn[0].w,dn[0].h,dn[0].m[0]);texture2d<float>ta{&a},tb{&dn[0]};Tgt out(W,H);full(out,[&](QOut q){return fs_final(q,F,ta,tb);});FILE*f=fopen(v[4],"wb");fprintf(f,"P6 %d %d 255\n",W,H);for(auto&q:out.col)for(int k=0;k<3;k++)fputc((int)(std::min(1.f,std::max(0.f,k==0?q.x:k==1?q.y:q.z))*255+.5f),f);fclose(f);}
