#include <metal_stdlib>
using namespace metal;
#include "ShaderTypes.h"

constexpr sampler sRep(filter::linear, mip_filter::linear, address::repeat, max_anisotropy(4));
constexpr sampler sClamp(filter::linear, mip_filter::linear, address::clamp_to_edge);
constexpr sampler sSky(filter::linear, mip_filter::linear, s_address::repeat, t_address::clamp_to_edge);
constexpr sampler sNear(filter::nearest, address::clamp_to_edge);
constexpr sampler sShadow(filter::linear, address::clamp_to_edge, compare_func::greater_equal);

static inline float4x4 m44(M4 m) { return float4x4(m.a, m.b, m.c, m.d); }
static inline float4 mulM(constant M4& m, float4 v) { return m.a * v.x + m.b * v.y + m.c * v.z + m.d * v.w; }
static inline float sat(float x) { return clamp(x, 0.0f, 1.0f); }
static inline float lum(float3 c) { return dot(c, float3(0.2126f, 0.7152f, 0.0722f)); }
// a dither that changes every frame, which the upscaler then smooths away
static inline float ign(float2 p, float f) { p += 5.588238f * fmod(f, 64.0f); return fract(52.9829189f * fract(dot(p, float2(0.06711056f, 0.00583715f)))); }

// ---- sky and haze
static inline float2 skyUV(float3 d) { d = normalize(float3(d.x, max(d.y, 0.0015f), d.z)); return float2(atan2(d.z, d.x) * 0.15915494f + 0.5f, sqrt(asin(clamp(d.y, 0.0f, 1.0f)) * 0.63661977f)); }
static inline float3 skyAt(texture2d<float> t, float3 d) { return t.sample(sSky, skyUV(d), level(0.0f)).rgb; }
static inline float3 envAt(texture2d<float> t, float3 d, float lod) { float2 u = float2(atan2(d.z, d.x) * 0.15915494f + 0.5f, asin(clamp(d.y, -1.0f, 1.0f)) * 0.31830989f + 0.5f); return t.sample(sSky, u, level(lod)).rgb; }
static inline float fogAmt(constant FrameU& f, float3 v) {
  float L = length(v), y0 = max(f.cam.y, 0.0f), y1 = max(f.cam.y + v.y, 0.0f), dy = y1 - y0;
  float e0 = exp(-y0 / f.fog.z), e1 = exp(-y1 / f.fog.z);
  float m = abs(dy) < 0.01f ? e0 : f.fog.z * (e0 - e1) / dy;
  return 1.0f - exp(-L * (f.fog.x + f.fog.y * m));
}
static inline float3 fogCol(constant FrameU& f, texture2d<float> sky, float3 v) { float3 d = normalize(v); return skyAt(sky, float3(d.x, max(d.y, 0.0f) * 0.6f + 0.012f, d.z)) * 0.97f + f.glow.xyz; }

// ---- shadows. A few turned taps, a different turn every frame
static inline float shadowTap(depth2d<float> t, float3 u, float r, float a, int n) {
  if (u.x <= 0.0f || u.y <= 0.0f || u.x >= 1.0f || u.y >= 1.0f || u.z <= 0.0f || u.z >= 1.0f) return 1.0f;
  float s = 0.0f;
  for (int i = 0; i < n; i++) { float q = sqrt((float(i) + 0.5f) / float(n)) * r, b = a * 6.2832f + float(i) * 2.4f; s += t.sample_compare(sShadow, u.xy + float2(cos(b), sin(b)) * q, u.z); }
  return s / float(n);
}
static inline float3 shUV(constant M4& m, float3 p) { float4 c = mulM(m, float4(p, 1.0f)); if (c.w <= 0.0f) return float3(-1.0f); c.xyz /= c.w; return float3(c.x * 0.5f + 0.5f, 0.5f - c.y * 0.5f, c.z); }

// ---- lights
static inline float falloff(float d2, float reach, float power) { float w = sat(1.0f - (d2 * d2) / (reach * reach * reach * reach)); return w * w / max(pow(d2, power * 0.5f), 0.01f); }
static inline float3 lightAt(constant LightU& l, float3 p, thread float3& dir) {
  float3 L = l.pos.xyz - p; float d2 = dot(L, L); dir = float3(0.0f, 1.0f, 0.0f);
  if (d2 >= l.pos.w * l.pos.w) return float3(0.0f);
  dir = L * rsqrt(d2 + 1e-4f);
  if (l.col.w > 1.5f) { float r2 = l.pos.w * l.pos.w, w = sat(1.0f - d2 * d2 / (r2 * r2)); return l.col.xyz * (3.14159f * w * w / (d2 + 1.0f)); }
  float3 c = l.col.xyz * falloff(d2, l.pos.w, l.misc.y);
  if (l.col.w > 0.5f) c *= smoothstep(l.dir.w, l.misc.x, dot(-dir, l.dir.xyz));
  return c;
}
struct Surf { float3 p, n, v, alb; float rough, metal; };
static inline float3 brdf(Surf s, float3 l, float3 F0) {
  float nl = dot(s.n, l); if (nl <= 0.0f) return float3(0.0f);
  float3 h = normalize(l + s.v); float nh = sat(dot(s.n, h)), nv = max(dot(s.n, s.v), 1e-3f), vh = sat(dot(s.v, h));
  float a = max(s.rough * s.rough, 0.004f), a2 = a * a, d = nh * nh * (a2 - 1.0f) + 1.0f, D = a2 / (3.14159f * d * d);
  float k = 0.5f / max(mix(2.0f * nl * nv, nl + nv, a), 1e-3f);
  float3 F = F0 + (1.0f - F0) * pow(1.0f - vh, 5.0f);
  return (s.alb * (1.0f - s.metal) * 0.31831f + min(float3(6.0f), F * (D * k))) * nl;
}
static inline float3 envSpec(float3 F0, float rough, float nv) { // the usual two-term fit
  float4 r = rough * float4(-1.0f, -0.0275f, -0.572f, 0.022f) + float4(1.0f, 0.0425f, 1.04f, -0.04f); float a = min(r.x * r.x, exp2(-9.28f * nv)) * r.x + r.y;
  return F0 * (-1.04f * a + r.z) + (1.04f * a + r.w);
}

static inline float3 hue3(float h) { return clamp(abs(fract(h + float3(0.0f, 0.667f, 0.333f)) * 6.0f - 3.0f) - 1.0f, float3(0.0f), float3(1.0f)); }
static inline float rnd2(float2 p) { return fract(sin(dot(p, float2(12.99f, 78.23f))) * 437.5f); }
// the leaves of the Tree of Tenere: four looks take turns
static inline float3 leafLook(float a, float3 p, float id, float t) {
  float r = length(p.xz), an = atan2(p.z, p.x);
  if (a < 0.5f) { float n = sin(p.x * 0.9f + t * 0.5f) + sin(p.z * 1.1f - t * 0.4f + p.y * 0.7f) + sin(p.y * 1.3f + t * 0.6f); return hue3(n * 0.17f + id * 0.12f + t * 0.03f) * (0.35f + 0.9f * step(0.25f, fract(id * 7.0f + floor(t * 0.5f + id * 9.0f) * 0.37f))); }
  if (a < 1.5f) { float w = pow(0.5f + 0.5f * sin(length(p - float3(0.0f, 3.0f, 0.0f)) * 1.5f - t * 1.9f), 3.0f); return mix(float3(0.55f, 0.09f, 0.01f), float3(1.4f, 0.62f, 0.10f), w) * (0.55f + 0.6f * fract(id * 13.0f + t * 0.8f)); }
  if (a < 2.5f) { float w = 0.5f + 0.5f * sin(p.y * 1.1f + sin(an * 2.0f + t * 0.4f) * 1.4f - t * 0.8f); return mix(float3(0.02f, 0.32f, 0.62f), float3(0.35f, 0.95f, 0.30f), w) * (0.35f + 0.8f * w); }
  float w = smoothstep(0.55f, 1.0f, sin(p.y * 0.9f - t * 1.2f)), s = smoothstep(0.75f, 1.0f, sin(an - t * 0.5f)) * smoothstep(0.0f, 1.0f, r); return float3(0.16f, 0.09f, 0.24f) + float3(1.2f, 0.55f, 0.75f) * w + float3(0.25f, 1.1f, 0.75f) * s;
}
// the wings of Mariposa: six looks take turns
static inline float3 wing(float k, float2 p, float t) {
  float r = length(p), an = atan2(p.y, abs(p.x)), sd = p.x < 0.0f ? -1.0f : 1.0f; float2 c = float2(abs(p.x) - 0.50f, p.y - 0.13f); float q = length(c), b = atan2(c.y, c.x * sd);
  if (k < 0.5f) return hue3(r * 1.35f - t * 0.11f) * (0.55f + 0.45f * sin(r * 9.0f - t * 1.5f));
  if (k < 1.5f) { float w = smoothstep(-0.25f, 0.75f, sin(b * 2.0f + q * 13.0f - t * 1.7f)); return mix(hue3(0.62f + 0.06f * sin(t * 0.3f)), hue3(0.92f + 0.08f * sin(t * 0.21f)), w) * (0.22f + 0.95f * w); }
  if (k < 2.5f) { float ce = abs(fract(an * 2.9f + 0.25f) - 0.5f) * 2.0f, ri = smoothstep(0.80f, 0.96f, q * 2.1f + 0.25f * sin(an * 7.0f)), v = smoothstep(0.10f, 0.34f, ce) * (1.0f - ri) * smoothstep(0.10f, 0.2f, r); float3 m = mix(float3(1.0f, 0.20f, 0.01f), float3(1.0f, 0.50f, 0.04f), 0.5f + 0.5f * sin(r * 7.0f - t * 0.9f)) * v; float dt = step(0.55f, rnd2(floor(float2(an * 13.0f, q * 16.0f)))); return m + float3(0.8f, 0.85f, 1.0f) * (ri * dt * (0.6f + 0.4f * sin(t * 2.0f + an * 20.0f))) + float3(0.04f, 0.01f, 0.09f); }
  if (k < 3.5f) { float w = pow(0.5f + 0.5f * sin(r * 8.0f - t * 2.1f + sin(an * 3.0f) * 0.6f), 4.0f); return mix(float3(0.02f, 0.10f, 1.0f) * (0.35f + 0.65f * smoothstep(0.2f, 1.0f, r)), float3(1.0f, 0.95f, 0.9f), w); }
  if (k < 4.5f) { float n = sin(p.x * 5.0f + t * 0.7f) + sin(p.y * 6.3f - t * 0.53f + p.x * 3.0f) + sin((p.x - p.y) * 4.1f + t * 0.41f); return hue3(n * 0.16f + t * 0.04f) * (0.30f + 0.80f * smoothstep(-0.6f, 1.6f, sin(n * 3.0f + t))); }
  float e = 1.0f - smoothstep(0.0f, 0.02f, abs(fract(q * 2.4f - t * 0.22f) - 0.5f) - 0.17f); return mix(float3(0.05f, 0.55f, 0.28f), float3(0.95f, 0.10f, 0.60f), step(0.0f, sd)) * (0.18f + 0.95f * e) + float3(0.9f, 0.85f, 0.6f) * (1.0f - smoothstep(0.02f, 0.12f, q));
}
static inline float3 wings(float2 p, float t) { float k = t / 19.0f, m = smoothstep(0.80f, 1.0f, fract(k)), a = fmod(floor(k), 6.0f); float3 c = wing(a, p, t); if (m > 0.0f) c = mix(c, wing(fmod(a + 1.0f, 6.0f), p, t), m); c = max(c, float3(0.0f)); return c * 0.85f / (0.45f + dot(c, float3(0.25f, 0.65f, 0.1f))); }
static inline float3 rainbow(float2 u, float t) { return mix(float3(1.0f), hue3(u.x * 0.95f + u.y * 0.32f - t * 0.045f), 0.86f); }
// light of the art pieces. pk: rough, metal, layer, glow as the web version packs them. Changes the paint too
static inline float3 artGlow(int kind, float4 pk, float2 uv, float3 w, float3 o, float3 n, float3 V, float t, float night, float beat, float4 gt, thread float3& alb, thread float& rough, thread float& metal) {
  float3 q = alb * alb; alb = q; rough = pk.x; metal = pk.y;
  if (kind == 10) { float em = pk.w; float3 c = q; float k = 0.0f; if (em > 0.95f) { c = mix(float3(1.0f, 0.62f, 0.22f), hue3(floor(w.y * 3.0f) * 0.37f + floor(t * 0.4f) * 0.618f), 0.55f); k = 1.5f; } else if (em > 0.8f) { c = float3(1.0f, 0.03f, 0.01f); k = 1.25f; } else if (em > 0.6f) { c = float3(1.0f, 0.36f, 0.05f); k = 1.6f; } else if (em > 0.4f) { c = float3(1.0f, 0.62f, 0.05f); k = 1.8f; } else if (em > 0.3f) k = 1.1f; else if (em > 0.2f) k = 0.5f; if (em > 0.2f) alb *= mix(1.0f, 0.3f, night); return c * (k * (night * 2.2f + 0.04f)); }
  if (kind == 11) { rough = 0.6f; metal = 0.0f; float id = pk.x, k = t / 16.0f, m = smoothstep(0.82f, 1.0f, fract(k)), a = fmod(floor(k), 4.0f); float3 l = leafLook(a, o, id, t); if (m > 0.0f) l = mix(l, leafLook(fmod(a + 1.0f, 4.0f), o, id, t), m); l = max(l, float3(0.0f));
    float fw = fwidth(uv.x) * 7.0f, dx = (fract(uv.x * 7.0f) - 0.5f) * 3.4f, dy = (uv.y - 0.5f) * 9.0f, d = exp(-dx * dx) * exp(-dy * dy) * 2.2f, ry = (uv.y - 0.5f) * 4.2f, g = mix(0.16f + 0.75f * exp(-ry * ry) + d, 0.62f, clamp(fw * 2.0f - 0.1f, 0.0f, 1.0f)); alb *= mix(1.0f, 0.6f, night);
    return mix(float3(dot(l, float3(0.3f, 0.55f, 0.15f))), l, 0.82f) * (g * night * 1.15f * (0.55f + 0.45f * pk.y) * (1.0f + beat * 0.35f)); }
  if (kind == 12) { float3 gB = pk.xyz * pk.xyz, gc = mix(q, gB, smoothstep(0.45f, 0.55f, gt.r)) * (0.55f + 0.9f * gt.g); float ld = gt.b; alb = mix(float3(0.035f), gc * 0.72f, ld); rough = mix(0.6f, 0.14f + 0.12f * gt.g, ld); metal = 0.0f;
    float a = 0.55f + 0.45f * sin(w.y * 0.55f - t * 0.7f + sin(w.x * 0.6f + t * 0.31f) * 1.3f), v = 0.5f + 0.5f * sin(w.y * 0.33f + w.x * 0.4f + t * 0.23f); float3 wash = mix(float3(0.10f, 0.28f, 1.0f), float3(0.55f, 0.10f, 1.0f), v); alb *= mix(1.0f, 0.35f, night);
    return (gc * float3(1.1f, 1.0f, 1.5f) + wash * (dot(gc, float3(0.3f, 0.5f, 0.2f)) * 0.9f + 0.02f)) * (ld * night * (0.35f + 1.35f * a * a) * (0.7f + 0.6f * gt.g) * 1.6f * (1.0f + beat * 0.25f)); }
  float md = pk.y; float3 e; rough = 0.45f; metal = md < 0.3f ? 0.45f : 0.0f; float2 au = clamp(uv, float2(-1.2f), float2(1.2f));
  if (md < 0.3f) { float u = pk.x * pk.z * 120.0f, fw = fwidth(u), d = mix(smoothstep(0.36f, 0.16f, abs(fract(u) - 0.5f)) * 2.1f + 0.06f, 1.0f, smoothstep(0.25f, 0.8f, fw)); e = wings(au, t) * (d * pk.w * (abs(au.x) > 0.06f ? 0.10f + 1.25f * smoothstep(0.03f, 0.62f, length(au)) : 0.75f)); }
  else if (md < 0.46f) { float u = pk.x * pk.z * 240.0f, d = mix(smoothstep(0.4f, 0.15f, abs(fract(u) - 0.5f)) * 1.9f + 0.15f, 1.0f, smoothstep(0.25f, 0.8f, fwidth(u))); e = mix(rainbow(au, t), float3(1.0f), 0.2f) * (d * 1.7f); }
  else if (md < 0.65f) { float a = pow(0.5f + 0.5f * sin(pk.x * 9.0f - t * 3.1f + uv.x * 17.0f), 6.0f), u = pk.x * 72.0f, d = mix(smoothstep(0.4f, 0.15f, abs(fract(u) - 0.5f)) * 1.6f + 0.2f, 1.0f, smoothstep(0.25f, 0.8f, fwidth(u))); e = (float3(0.02f, 0.80f, 0.16f) * 0.55f + hue3(au.x * 4.0f + t * 0.06f) * (a * 1.8f)) * d; }
  else if (md < 0.82f) e = pk.z > 0.3f ? mix(float3(1.0f, 0.95f, 0.85f), hue3(t * 0.03f + 0.05f), 0.25f) * 1.3f : float3(0.55f, 0.25f, 1.0f) * 3.0f;
  else e = q * (0.5f + 0.5f * abs(dot(n, V)));
  alb *= mix(1.0f, 0.5f, night); return clamp(e, float3(0.0f), float3(6.0f)) * (night * (1.0f + beat * 0.2f) + 0.05f * (1.0f - night));
}

// ---- everything made of triangles
struct VOut { float4 pos [[position]]; float4 now, old; float3 w, n, o; float4 t, uv, vc, ic, pk; };
struct GOut { float4 col [[color(0)]]; float2 mv [[color(1)]]; float react [[color(2)]]; };
struct Vtx { packed_float3 p; uint n, t; packed_float2 uv; uint c; };

static inline float3 row(F4 a, F4 b, F4 c, float4 v) { return float3(dot(a, v), dot(b, v), dot(c, v)); }
vertex VOut vs_mesh(uint vid [[vertex_id]], uint iid [[instance_id]], const device Vtx* vb [[buffer(0)]], const device Inst* ib [[buffer(1)]], constant FrameU& f [[buffer(2)]]) {
  VOut o; Vtx v = vb[vid]; Inst i = ib[iid]; float4 p = float4(float3(v.p), 1.0f);
  float3 n = unpack_snorm4x8_to_float(v.n).xyz; float4 t = unpack_snorm4x8_to_float(v.t);
  float3 w = row(i.m0, i.m1, i.m2, p), q = row(i.p0, i.p1, i.p2, p);
  o.w = w; o.n = row(i.m0, i.m1, i.m2, float4(n, 0.0f)); o.t = float4(row(i.m0, i.m1, i.m2, float4(t.xyz, 0.0f)), t.w);
  o.pos = mulM(f.vp, float4(w, 1.0f)); o.now = mulM(f.vpNow, float4(w, 1.0f)); o.old = mulM(f.vpPrev, float4(q, 1.0f));
  o.o = p.xyz + (i.col.w > 0.5f ? i.col.xyz : float3(0.0f)); if (i.col.w > 1.5f) o.o.y = i.col.y; o.pk = t; o.uv = float4(float2(v.uv), 0.0f, 0.0f); o.vc = unpack_unorm4x8_to_float(v.c); o.ic = i.col;
  return o;
}
struct SOut { float4 pos [[position]]; };
vertex SOut vs_shadow(uint vid [[vertex_id]], uint iid [[instance_id]], const device Vtx* vb [[buffer(0)]], const device Inst* ib [[buffer(1)]], constant M4& m [[buffer(2)]]) {
  SOut o; Inst i = ib[iid]; o.pos = mulM(m, float4(row(i.m0, i.m1, i.m2, float4(float3(vb[vid].p), 1.0f)), 1.0f)); return o;
}
static inline float2 motion(float4 now, float4 old) { float2 a = now.xy / now.w, b = old.xy / max(old.w, 1e-4f); return (b - a) * float2(0.5f, -0.5f); }

fragment GOut fs_mesh(VOut i [[stage_in]], constant FrameU& f [[buffer(0)]], constant LightU* lt [[buffer(1)]], constant MatU& m [[buffer(2)]],
  texture2d<float> tC [[texture(0)]], texture2d<float> tN [[texture(1)]], texture2d<float> tR [[texture(2)]], texture2d<float> tSky [[texture(3)]], texture2d<float> tEnv [[texture(4)]], texture2d<float> tNz [[texture(5)]],
  depth2d<float> tKey [[texture(6)]], depth2d<float> tHead [[texture(7)]], texture2d<float> tGL [[texture(8)]]) {
  GOut o; float bias_ = f.jit.y; int kind = int(m.p.z + 0.5f); bool isCar = i.ic.w > 0.5f, mirror = f.jit.z > 0.5f; float t = f.cam.w;
  float4 tx = m.q.z > 0.5f ? tC.sample(sRep, i.uv.xy, bias(bias_)) : float4(1.0f);
  float3 alb = m.base.xyz * tx.rgb; if (m.q.y > 0.5f) alb *= i.vc.rgb; if (kind == 6) alb *= i.ic.rgb;
  float rough = m.p.x, metal = m.p.y; if (m.q.w > 0.5f) { float3 r = tR.sample(sRep, i.uv.xy, bias(bias_)).rgb; rough *= r.g; metal *= r.b; }
  float3 V = f.cam.xyz - i.w; float dist = length(V); V /= dist;
  float3 n = normalize(i.n); if (dot(n, V) < 0.0f) n = -n;
  if (m.p.w > 0.0f && !mirror) { float3 q = tN.sample(sRep, i.uv.xy, bias(bias_)).xyz * 2.0f - 1.0f; q.xy *= m.p.w; float3 T = i.t.xyz - n * dot(i.t.xyz, n); float tl = length(T); if (tl > 1e-3f) { T /= tl; n = normalize(T * q.x + cross(n, T) * (q.y * i.t.w) + n * max(q.z, 0.05f)); if (dot(n, V) < 0.0f) n = normalize(n - V * (1.02f * dot(n, V))); } }
  // glowing parts
  float ek = m.emis.w, night = f.sunDir.w, beat = f.under.w; float3 e = float3(0.0f);
  if (ek > 0.0f) {
    if (isCar) ek = 0.03f + ek * f.sunCol.w;
    if (kind == 1) e = m.emis.xyz * ek * i.vc.rgb * i.vc.rgb * (0.55f + 0.45f * sin(i.o.x * 2.2f + t * 3.0f + i.o.z * 5.0f)) * (1.0f + beat * 0.6f);
    else if (kind == 2) e = m.emis.xyz * ek * i.vc.rgb * (0.35f + 0.9f * smoothstep(-0.4f, 0.9f, sin(i.o.x * 1.3f + t * 1.1f) + sin(i.o.y * 4.0f - t * 0.8f + i.o.x * 3.0f) * 0.6f));
    else if (kind == 3) { float g = dot(alb, float3(0.4f, 0.4f, 0.2f)); e = mix(float3(0.9f, 0.035f, 0.008f), float3(1.0f, 0.28f, 0.05f), smoothstep(0.05f, 0.35f, g)) * ek * (0.05f + 2.6f * g) * (0.8f + 0.2f * sin(t * 1.5f + i.o.x * 2.0f)); }
    else if (kind == 4) e = alb * ek;
    else if (kind == 7) { float a = floor(i.uv.x * 28.0f) * 0.61f + floor(t * 0.35f + i.uv.x * 9.0f) * 0.27f; e = mix(float3(1.0f), hue3(a), 0.88f) * (ek * 1.4f); }
    else if (kind == 8) { float w = 0.5f + 0.5f * sin(i.o.y * 2.1f - t * 2.4f + abs(i.o.x) * 1.3f); e = mix(float3(1.0f, 0.035f, 0.30f), float3(0.42f, 0.06f, 1.0f), w * w * 0.75f) * (ek * (0.55f + 0.45f * sin(i.uv.x * 90.0f + t * 2.0f)) * (1.0f + beat * 1.6f)); }
    else if (kind == 9) { float2 q = i.uv.xy * 26.0f, c = floor(q) / 26.0f, g = fract(q) - 0.5f; float px = mix(smoothstep(0.5f, 0.28f, max(abs(g.x), abs(g.y))), 0.55f, smoothstep(0.3f, 0.9f, fwidth(q.x) + fwidth(q.y))), ph = smoothstep(0.45f, 0.55f, fract(t / 24.0f)), n1 = sin(c.x * 4.1f + t * 1.7f) + sin(c.x * 1.7f - t * 1.1f + c.y * 5.0f) + sin((c.x + c.y) * 7.0f - t * 2.3f); float3 A = mix(float3(0.01f, 0.03f, 0.9f), float3(0.75f, 0.85f, 1.0f), smoothstep(0.9f, 2.2f, n1)) * smoothstep(-1.6f, 0.6f, n1);
      float2 hq = float2(fract(c.x / 1.5f + t * 0.06f) * 1.5f - 0.75f, c.y - 0.46f) * 2.7f; float hy = hq.y * 1.15f - 0.55f * sqrt(abs(hq.x)), hd = hq.x * hq.x + hy * hy; float3 B = mix(float3(1.0f, 0.20f, 0.01f) * 0.55f, float3(1.0f, 0.03f, 0.10f) * 1.8f, smoothstep(1.0f, 0.86f, hd)); e = mix(A, B, ph) * (ek * px * (1.0f + beat)); }
    else if (kind >= 10) {}
    else if (kind == 5) e = m.emis.xyz * i.ic.rgb * ek * night;
    else e = m.emis.xyz * ek;
  }
  if (kind >= 10) { if (kind == 12) alb = i.vc.rgb;
    e = artGlow(kind, i.pk, i.uv.xy, i.w, i.o, n, V, t, night, beat, tx, alb, rough, metal); }
  // playa dust lies on whatever faces up, and creeps up from the ground
  if (m.q.x > 0.0f && !mirror) { float nz = tNz.sample(sRep, i.o.xz * 0.21f + i.o.y * 0.13f).r * 0.6f + tNz.sample(sRep, i.o.xy * 0.63f + i.o.z * 0.2f).r * 0.4f;
    float d = smoothstep(0.45f, 1.0f, n.y + nz * 0.45f - 0.12f) * 0.85f + smoothstep(0.95f, 0.1f, i.o.y + nz * 0.5f - 0.2f) * 0.55f + (nz - 0.32f) * 0.18f; d = clamp(d * f.box.w * m.q.x, 0.0f, 0.92f);
    alb = mix(alb, float3(0.36f, 0.30f, 0.235f) * (0.7f + 0.5f * nz), d); rough = mix(rough, 0.95f, d); metal = mix(metal, 0.0f, d); }
  Surf s; s.p = i.w; s.n = n; s.v = V; s.alb = alb; s.rough = clamp(rough, 0.06f, 1.0f); s.metal = metal;
  float3 F0 = mix(float3(0.04f), alb, metal), c = float3(0.0f); float nv = sat(dot(n, V)), ao = kind >= 10 ? 1.0f : m.q.y > 0.5f ? 1.0f : mix(1.0f, i.vc.g, 0.6f), rnd = ign(i.pos.xy, f.jit.x);
  // the sky's light, darker for faces close to the ground looking down
  float3 R = reflect(-V, n); float occ = ao * mix(0.55f, 1.0f, sat(n.y * 0.5f + 0.5f + i.w.y * 0.15f));
  c += alb * (1.0f - metal) * envAt(tEnv, n, 5.0f) * f.fog.w * occ;
  float3 es = envAt(tEnv, R, s.rough * 4.2f) * f.fog.w * occ * envSpec(F0, s.rough, nv); c += min(es, float3(5.0f));
  if (f.keyCol.w > 0.0f) { float nl = dot(n, f.keyDir.xyz); if (nl > 0.0f) { float sh = 1.0f; if (!mirror) { float3 u = shUV(f.keyM, i.w + normalize(i.n) * 0.03f * sign(dot(i.n, f.keyDir.xyz))); u.z += 0.0008f; sh = shadowTap(tKey, u, f.keyDir.w * 1.8f, rnd, 4); } c += f.keyCol.xyz * brdf(s, f.keyDir.xyz, F0) * sh; } }
  int nL = mirror ? min(f.count.x, 7) : f.count.x;
  for (int k = 0; k < nL; k++) { float3 l; float3 lc = lightAt(lt[k], i.w, l); if (lum(lc) < 1e-4f) continue; if (k == f.count.z && !mirror) { float3 u = shUV(f.headM, i.w + n * 0.02f); u.z += 0.00004f; lc *= shadowTap(tHead, u, 0.0022f, rnd, 4); } c += lc * brdf(s, l, F0); }
  // the ground the lasers and fire light up, seen from below
  { float2 g = (i.w.xz - f.gl.xy) * f.gl.z + 0.5f; if (!mirror && g.x > 0.0f && g.y > 0.0f && g.x < 1.0f && g.y < 1.0f) c += alb * tGL.sample(sClamp, g, level(2.0f)).rgb * f.gl.w * 0.25f * sat(0.5f - n.y * 0.5f) * exp(-i.w.y * 0.5f); }
  c += e * (1.0f + (isCar ? f.glow.w : 0.0f));
  if (!mirror) c = mix(max(c, float3(0.0f)), fogCol(f, tSky, -V * dist), fogAmt(f, -V * dist));
  o.col = float4(min(c, float3(400.0f)), 1.0f); o.mv = motion(i.now, i.old); o.react = (kind >= 1 && kind != 4 && kind != 5 && kind != 6 && kind != 10) ? 0.25f : 0.0f; return o;
}

// ---- the ground: one huge square, everything else happens per pixel
struct GVOut { float4 pos [[position]]; float4 now, old; float3 w; };
vertex GVOut vs_ground(uint vid [[vertex_id]], constant FrameU& f [[buffer(2)]]) {
  float2 q = float2((vid == 1u || vid == 2u || vid == 4u) ? 1.0f : -1.0f, (vid == 2u || vid == 4u || vid == 5u) ? 1.0f : -1.0f) * 15000.0f; GVOut o; o.w = float3(q.x, 0.0f, q.y);
  o.pos = mulM(f.vp, float4(o.w, 1.0f)); o.now = mulM(f.vpNow, float4(o.w, 1.0f)); o.old = mulM(f.vpPrev, float4(o.w, 1.0f)); return o;
}
static inline float lump(texture2d<float> z, float2 p) { return smoothstep(0.30f, 0.72f, z.sample(sRep, p * 0.19f, bias(1.6f)).r) * 0.62f + smoothstep(0.42f, 0.66f, z.sample(sRep, p.yx * 0.57f + 0.3f, bias(1.3f)).r) * 0.38f; }
static inline float basin(texture2d<float> z, float2 p) {
  float a = z.sample(sRep, float2(p.x * 0.921f + p.y * 0.391f, p.y * 0.921f - p.x * 0.391f) * 0.0067f + 0.13f).r, b = z.sample(sRep, float2(p.x * 0.8f + p.y * 0.6f, p.y * 0.8f - p.x * 0.6f) * 0.021f + 0.51f + a * float2(1.0f, -0.6f)).r;
  return a * 0.24f + b * 0.42f + z.sample(sRep, float2(p.x * 0.292f - p.y * 0.956f, p.y * 0.292f + p.x * 0.956f) * 0.083f + 0.77f + b * float2(1.4f, 0.98f)).r * 0.34f;
}
fragment GOut fs_ground(GVOut i [[stage_in]], constant FrameU& f [[buffer(0)]], constant LightU* lt [[buffer(1)]],
  texture2d<float> tC [[texture(0)]], texture2d<float> tN [[texture(1)]], texture2d<float> tTrk [[texture(2)]], texture2d<float> tSky [[texture(3)]], texture2d<float> tEnv [[texture(4)]], texture2d<float> tNz [[texture(5)]],
  depth2d<float> tKey [[texture(6)]], depth2d<float> tHead [[texture(7)]], texture2d<float> tGL [[texture(8)]], texture2d<float> tMir [[texture(9)]]) {
  GOut o; float2 p = i.w.xz; float3 vv = i.w - f.cam.xyz; float dist = length(vv); float3 V = -vv / dist; float bs = f.jit.y, wet = f.ground.w, rnd = ign(i.pos.xy, f.jit.x);
  float n1 = tNz.sample(sRep, p * 0.0043f).r, n2 = tNz.sample(sRep, p * 0.031f + 0.37f).r, n3 = tNz.sample(sRep, p * 0.0011f + 0.7f).r;
  float3 a = tC.sample(sRep, p * 0.24f, bias(bs)).rgb, b = tC.sample(sRep, p.yx * 0.071f + 0.31f, bias(bs)).rgb, c0 = mix(a, b, 0.38f * smoothstep(3.0f, 40.0f, dist) + 0.10f);
  c0 = mix(c0, float3(0.427f, 0.315f, 0.203f), smoothstep(30.0f, 260.0f, dist) * 0.55f); c0 *= 0.80f + 0.34f * n1 + 0.10f * (n2 - 0.5f) + 0.10f * (n3 - 0.5f); c0 = mix(c0, c0 * float3(1.05f, 0.99f, 0.90f), n3);
  // tyre tracks: a height map the wheels draw. Low is the rut, high the dust pushed up beside it
  float gT = 0.0f; float2 gR = float2(0.0f);
  { float2 q = abs(p - f.trk.xy) * f.trk.z; float mk = (1.0f - smoothstep(0.40f, 0.49f, max(q.x, q.y))) * 0.5f; if (mk > 0.0f) { float2 u = p * f.trk.z; float ex = f.trk.w; float h = tTrk.sample(sRep, u).r;
      gR = float2(tTrk.sample(sRep, u + float2(ex, 0.0f)).r - tTrk.sample(sRep, u - float2(ex, 0.0f)).r, tTrk.sample(sRep, u + float2(0.0f, ex)).r - tTrk.sample(sRep, u - float2(0.0f, ex)).r) * mk; gT = (h - 0.502f) * 2.0f * mk;
      float s = tNz.sample(sRep, p * 0.055f + 0.13f).r * 0.55f + tNz.sample(sRep, p * 0.27f + 0.6f).r * 0.45f, pk = mix(smoothstep(0.36f, 0.58f, s), 1.0f, wet); gT *= pk; gR *= pk; } }
  c0 *= 1.0f + (gT < 0.0f ? 0.85f * gT : 0.32f * gT);
  { float2 wd = float2(0.94f, 0.34f); float al = dot(p, wd), ac = dot(p, float2(-wd.y, wd.x)), w1 = tNz.sample(sRep, float2(al * 0.0065f - f.wind.x * 0.055f, ac * 0.045f + 0.12f * n1)).r, w2 = tNz.sample(sRep, float2(al * 0.021f - f.wind.x * 0.13f, ac * 0.15f + 0.3f)).r;
    c0 = mix(c0, float3(0.52f, 0.42f, 0.31f), smoothstep(0.50f, 0.86f, w1 * 0.62f + w2 * 0.46f) * f.wind.z * (1.0f - wet) * 0.42f * smoothstep(220.0f, 60.0f, dist)); }
  float3 alb = c0 * float3(0.93f, 1.10f, 1.43f) * 0.98f;
  float nf = 1.0f - smoothstep(15.0f, 130.0f, dist); float3 t1 = tN.sample(sRep, p * 0.24f, bias(bs)).xyz * 2.0f - 1.0f, t2 = tN.sample(sRep, p.yx * 0.071f + 0.31f, bias(bs)).xyz * 2.0f - 1.0f;
  float2 g = (t1.xy * 1.05f * (1.0f - 0.5f * clamp(-gT, 0.0f, 1.0f)) + float2(t2.y, t2.x) * 0.55f) * nf + (float2(n1, n2) - 0.5f) * 0.04f - gR * float2(1.0f, -1.0f) * 1.1f;
  float3 n = normalize(float3(g.x, 1.0f, -g.y)); float rough = 0.93f, pud = 0.0f, film = 0.0f; float2 rip = float2(0.0f);
  if (wet > 0.001f) { float nr = 1.0f - smoothstep(18.0f, 85.0f, dist), lu = lump(tNz, p), h = basin(tNz, p) + (lu - 0.5f) * 0.10f * nr + (gT < 0.0f ? gT * 0.42f : gT * 0.10f), lv = mix(0.10f, 0.545f, wet), w = 0.010f + 0.05f * smoothstep(30.0f, 400.0f, dist);
    pud = smoothstep(lv + w, lv - w, h) * smoothstep(0.0f, 0.35f, wet); film = wet * smoothstep(lv + 0.30f, lv + 0.02f, h);
    float3 mud = float3(dot(alb, float3(0.3f, 0.5f, 0.2f))) * float3(1.08f, 1.0f, 0.90f); mud = mix(mix(alb, mud, 0.55f), float3(0.40f, 0.352f, 0.285f) * (0.72f + 0.5f * n1), 0.72f * nr + 0.1f) * mix(0.95f, 0.62f, film) * (1.0f - 0.24f * nr * smoothstep(0.6f, 0.2f, lu));
    float dp = clamp((lv - h) * 9.0f, 0.0f, 1.0f); alb = mix(alb, mix(mud, mix(mud, float3(0.30f, 0.262f, 0.215f), clamp(dp * 1.6f, 0.0f, 0.92f)), pud), wet);
    float2 lg = float2(0.0f); if (nr > 0.01f) { float e = 0.045f; lg = float2(lump(tNz, p + float2(e, 0.0f)) - lu, lump(tNz, p + float2(0.0f, e)) - lu) / e * 0.042f * nr; }
    float3 nm = normalize(float3(n.x * 0.3f - lg.x - gR.x * 0.5f, 1.0f, n.z * 0.3f - lg.y - gR.y * 0.5f));
    float2 tt = float2(f.cam.w * 0.021f, f.cam.w * 0.013f); rip = (float2(tNz.sample(sRep, p * 0.31f + tt).r, tNz.sample(sRep, p.yx * 0.37f - tt).r) - 0.5f) * 0.010f * smoothstep(120.0f, 40.0f, dist);
    float2 q = p - f.car.xy; float r = length(q); rip += q / max(r, 0.1f) * sin(r * 7.0f - f.cam.w * 9.0f) * exp(-r * 0.22f) * f.under.w * 0.02f;
    n = normalize(mix(n, normalize(mix(nm, float3(rip.x, 1.0f, rip.y), pud)), wet)); rough = mix(rough, mix(mix(0.72f, 0.36f, film), 0.10f, pud), wet); }
  Surf s; s.p = i.w; s.n = n; s.v = V; s.alb = alb; s.rough = rough; s.metal = 0.0f; float3 F0 = float3(0.04f), c = float3(0.0f), sp = float3(0.0f);
  // the shade the car keeps under itself, and its under-lights
  float occ = 0.0f, woc = 1.0f; float3 under = float3(0.0f); constant CarU* cars = &f.c0;
  for (int j = 0; j < 4; j++) { constant CarU& cu = cars[j]; float2 q0 = p - cu.at.xy; if (dot(q0, q0) > 200.0f) continue; float2 cp = float2(q0.x * cu.at.z - q0.y * cu.at.w, q0.x * cu.at.w + q0.y * cu.at.z);
    float2 bx = max(abs(cp - float2(cu.box.x, 0.0f)) - cu.box.yz, float2(0.0f)); float bb = dot(bx, bx); occ = max(occ, exp(-bb * 5.5f)); under += cu.under.xyz * exp(-bb * 2.2f) * (0.55f + 0.45f * sin(cp.x * 2.0f + 1.0f)); float wz = (abs(cp.y) - cu.wheel.w) * 1.7f;
    float4 wx = cp.x - float4(cu.wheel.x, cu.wheel.y, cu.wheel.z, cu.wheel.z); float4 w4 = exp(-(wx * wx + wz * wz) * 16.0f); woc *= (1.0f - 0.9f * w4.x) * (1.0f - 0.9f * w4.y) * (1.0f - 0.9f * w4.z); }
  float nv = sat(dot(n, V)), k = 1.0f - 0.82f * occ;
  float Fw = 0.022f + 0.978f * pow(1.0f - sat(V.y), 5.0f), keep = 1.0f - wet * pud * Fw;
  c += alb * envAt(tEnv, n, 5.0f) * f.fog.w * k * keep * woc;
  sp += envAt(tEnv, reflect(-V, n), 3.9f) * f.fog.w * envSpec(F0, max(rough, 0.6f), nv) * k * 0.6f * (1.0f - wet) * woc;
  { float nl = dot(n, f.keyDir.xyz); if (nl > 0.0f) { float3 u = shUV(f.keyM, i.w); u.z += 0.0010f; float sh = shadowTap(tKey, u, f.keyDir.w * 2.4f, rnd, 5); c += f.keyCol.xyz * brdf(s, f.keyDir.xyz, F0) * sh * (1.0f - 0.25f * occ) * woc; } }
  for (int j = 0; j < f.count.x; j++) { float3 l; float3 lc = lightAt(lt[j], i.w, l); if (lum(lc) < 1e-4f) continue; if (j == f.count.z) { float3 u = shUV(f.headM, i.w); u.z += 0.00002f; lc *= shadowTap(tHead, u, 0.0025f, rnd, 5); }
    c += lc * alb * 0.31831f * max(dot(n, l), 0.0f) * woc; float3 h = normalize(l + V); sp += lc * pow(max(dot(n, h), 0.0f), mix(28.0f, 220.0f, wet * max(film, pud))) * mix(0.032f, 0.5f, wet * max(pud, film * 0.3f)); }
  c += alb * under * woc;
  { float2 gq = (p - f.gl.xy) * f.gl.z; float ed = 1.0f - smoothstep(0.36f, 0.5f, max(abs(gq.x), abs(gq.y))); if (ed > 0.0f) c += alb * tGL.sample(sClamp, gq + 0.5f, level(0.0f)).rgb * ed * f.gl.w * (0.82f + 0.5f * (n2 - 0.4f) + 0.45f * (n.x + n.z)); }
  // sheen: the lit car, beams and fire smeared down dry dust; a clear picture in standing water
  float4 mp = mulM(f.mir, float4(i.w, 1.0f)); float2 mq = mp.xy / mp.w; float fr = pow(1.0f - sat(V.y), 4.0f);
  { float3 r = float3(0.0f); float W = 0.0f; for (int j = 0; j < 5; j++) { float u = (float(j) + rnd) / 5.0f, e = exp(-u * 2.4f); float2 d = float2(n.x * 0.05f + (fract(u * 4.7f + rnd) - 0.5f) * 0.035f, -(u * 0.34f * (0.35f + fr) + n.z * 0.03f)); r += min(tMir.sample(sClamp, mq + d, level(2.4f + u * 1.8f)).rgb, float3(14.0f)) * e; W += e; }
    sp += r / W * (0.012f + 0.20f * fr) * (0.75f + 0.5f * n2) * mix(1.0f, 1.0f - 0.6f * pud, wet); }
  if (wet > 0.001f) { float3 rd = float3(-V.x + rip.x * 3.0f, max(V.y, 0.01f), -V.z + rip.y * 3.0f); float4 m0 = tMir.sample(sClamp, mq + rip * float2(1.3f, 3.0f), level(0.0f)), m1 = tMir.sample(sClamp, mq + n.xz * 0.08f, level(3.5f));
    float3 sk = skyAt(tSky, rd) * (1.0f - m0.a) + m0.rgb, sh = skyAt(tSky, rd + float3(0.0f, 0.12f, 0.0f)) * (1.0f - m1.a) + m1.rgb; c *= mix(1.0f, 1.0f - Fw, wet * pud); sp += wet * mix(sh * (0.018f + 0.42f * pow(1.0f - sat(V.y), 5.0f)) * film, sk * Fw, pud); }
  c += sp; c = mix(max(c, float3(0.0f)), fogCol(f, tSky, vv), fogAmt(f, vv));
  o.col = float4(min(c, float3(400.0f)), 1.0f); o.mv = motion(i.now, i.old); o.react = 0.15f * wet * pud; return o;
}

// ---- sky
struct QOut { float4 pos [[position]]; float4 uv; };
vertex QOut vs_full(uint vid [[vertex_id]]) { QOut o; float2 q = float2(vid == 1u ? 3.0f : -1.0f, vid == 2u ? 3.0f : -1.0f); o.pos = float4(q, 0.0f, 1.0f); o.uv = float4(q.x * 0.5f + 0.5f, 0.5f - q.y * 0.5f, q.x, q.y); return o; }
static inline float3 rayDir(constant FrameU& f, float2 ndc) { float4 a = mulM(f.ivp, float4(ndc, 0.5f, 1.0f)); return normalize(a.xyz / a.w - f.cam.xyz); }
fragment GOut fs_sky(QOut i [[stage_in]], constant FrameU& f [[buffer(0)]], texture2d<float> tSky [[texture(3)]], texture2d<float> tNz [[texture(5)]]) {
  GOut o; float3 d = rayDir(f, i.uv.zw), c = d.y < -0.002f ? f.ground.xyz : skyAt(tSky, d);
  float mu = dot(d, f.sunDir.xyz); c += f.sunCol.xyz * (smoothstep(0.99990f, 0.99996f, mu) * 190.0f + 0.9f * pow(max(mu, 0.0f), 2600.0f) + 0.22f * pow(max(mu, 0.0f), 420.0f) + 0.030f * pow(max(mu, 0.0f), 48.0f));
  float mm = dot(d, f.moon.xyz); if (mm > 0.98f && f.sunDir.w > 0.0f) { float3 mt = normalize(cross(f.moon.xyz, float3(0.0f, 1.0f, 0.0f))), mb = cross(mt, f.moon.xyz); float2 m2 = float2(dot(d, mt), dot(d, mb)) / 0.0072f; float r = length(m2), disc = smoothstep(1.0f, 0.94f, r), ph = smoothstep(-0.35f, 0.25f, m2.x * 0.8f + m2.y * 0.5f + 0.35f);
    c += f.sunDir.w * (disc * ph * (0.55f + 0.5f * tNz.sample(sRep, m2 * 0.09f + 0.4f, level(1.0f)).r) * float3(1.0f, 0.95f, 0.86f) * 1.15f + float3(0.6f, 0.7f, 1.0f) * 0.010f * pow(max(mm, 0.0f), 700.0f)); }
  float3 far = f.cam.xyz + d * 1000.0f; float4 w = float4(far - f.cam.xyz, 0.0f); o.col = float4(c, 1.0f); o.mv = motion(mulM(f.vpNow, w), mulM(f.vpPrev, w)); o.react = 0.0f; return o;
}

// ---- light shafts: haze close to the ground, lit by the car's own lights. A third of the size, then laid over the picture
static inline float viewDepth(constant FrameU& f, float2 uv, float z) { if (z <= 0.0f) return 1e5f; float4 a = mulM(f.ivp, float4(uv.x * 2.0f - 1.0f, 1.0f - uv.y * 2.0f, z, 1.0f)); return length(a.xyz / a.w - f.cam.xyz); }
fragment float4 fs_shafts(QOut i [[stage_in]], constant FrameU& f [[buffer(0)]], constant LightU* lt [[buffer(1)]], depth2d<float> tD [[texture(0)]], depth2d<float> tHead [[texture(1)]], texture2d<float> tNz [[texture(2)]]) {
  float3 rd = rayDir(f, i.uv.zw), ro = f.cam.xyz; float end = min(viewDepth(f, i.uv.xy, tD.sample(sNear, i.uv.xy)), 90.0f); float3 c = float3(0.0f); float rnd = ign(i.pos.xy, f.jit.x);
  // points of light: the exact sum along the ray of light thinning with distance squared
  for (int k = 0; k < f.count.y; k++) { LightU l = lt[k]; if (l.misc.z <= 0.0f || k == f.count.z) continue; float3 q = ro - l.pos.xyz; float b = dot(rd, q), h = sqrt(max(dot(q, q) - b * b, 0.02f)); h = max(h, 0.45f); float s = (atan((end + b) / h) - atan(b / h)) / h; float wn = sat(1.0f - h / l.pos.w); c += l.col.xyz * (l.misc.z * s * 0.0798f * wn * wn / (1.0f + h * h * 0.6f)); }
  // the head lights, with the shadows of whatever stands in them
  if (f.count.z >= 0) { LightU l = lt[f.count.z]; float tm = clamp(dot(l.pos.xyz + l.dir.xyz * 14.0f - ro, rd), 0.0f, end), t0 = max(0.0f, tm - 26.0f), t1 = min(end, tm + 26.0f); const int N = 24; float tc = dot(l.pos.xyz - ro, rd), dc = sqrt(max(dot(ro + rd * tc - l.pos.xyz, ro + rd * tc - l.pos.xyz), 1.0f)), a0 = atan((t0 - tc) / dc), a1 = atan((t1 - tc) / dc);
    for (int j = 0; j < N; j++) { float tj = tc + dc * tan(mix(a0, a1, (float(j) + rnd) / float(N))), ds = (a1 - a0) / float(N) * (dc * dc + (tj - tc) * (tj - tc)) / dc; float3 p = ro + rd * tj; float3 dl = p - l.pos.xyz; float d2 = dot(dl, dl), cs = dot(dl, l.dir.xyz) * rsqrt(d2 + 1e-4f), w = smoothstep(l.dir.w, l.misc.x, cs); if (w <= 0.0f || p.y < 0.0f) continue;
      float3 u = shUV(f.headM, p); float sh = (u.x > 0.0f && u.x < 1.0f && u.y > 0.0f && u.y < 1.0f) ? tHead.sample_compare(sShadow, u.xy, u.z) : 1.0f; float nz = tNz.sample(sRep, p.xz * 0.07f + float2(p.y * 0.11f - f.wind.x * 0.03f, p.y * 0.06f), level(1.0f)).r;
      float mu = dot(rd, -l.dir.xyz), ph = 0.35f + 0.9f * pow(max(mu, 0.0f), 3.0f) + 0.3f * mu * mu; c += l.col.xyz * (l.misc.z * w * sh * ph * (0.35f + 1.5f * nz * nz) * exp(-p.y * 0.35f) * ds / (d2 + 2.0f)); } }
  return float4(min(c * f.wind.w, float3(60.0f)), 1.0f);
}
fragment float4 fs_copy(QOut i [[stage_in]], constant FrameU& f [[buffer(0)]], texture2d<float> t [[texture(0)]]) {
  float2 x = f.size.zw * 3.0f; float3 c = float3(0.0f); for (int a = -1; a <= 1; a++) { for (int b = -1; b <= 1; b++) c += t.sample(sClamp, i.uv.xy + float2(float(a), float(b)) * x, level(0.0f)).rgb * ((a == 0 ? 2.0f : 1.0f) * (b == 0 ? 2.0f : 1.0f)); }
  return float4(c / 16.0f, 0.0f);
}

// ---- see-through things, drawn over the finished scene. They read its depth, so their edges melt into it
struct TOut { float4 col [[color(0)]]; float react [[color(1)]]; };
struct BOut { float4 pos [[position]]; float4 uv, w, c, k; };
vertex BOut vs_beam(uint vid [[vertex_id]], uint iid [[instance_id]], const device BeamU* bb [[buffer(0)]], constant FrameU& f [[buffer(2)]]) {
  BOut o; BeamU b = bb[iid]; float x = (vid == 1u || vid == 2u || vid == 4u) ? 1.0f : 0.0f, y = (vid == 2u || vid == 4u || vid == 5u) ? 1.0f : 0.0f;
  float3 z = f.cam.xyz - b.o.xyz, s = cross(b.d.xyz, z); s = s / max(length(s), 1e-4f); float3 p = b.o.xyz + b.d.xyz * (y * b.o.w); float d = length(p - f.cam.xyz), w = max(b.d.w, d * f.jit.w * 2.2f); // never thinner than about two pixels
  p += s * ((x - 0.5f) * w); o.pos = mulM(f.vp, float4(p, 1.0f)); o.uv = float4(x, y, 0.0f, 0.0f); o.w = float4(p, d); o.c = float4(b.col.xyz * (b.d.w / w), 1.0f); o.k = b.k; return o;
}
fragment TOut fs_beam(BOut i [[stage_in]], constant FrameU& f [[buffer(0)]], depth2d<float> tD [[texture(0)]], texture2d<float> tNz [[texture(1)]]) {
  TOut o; float2 s = i.pos.xy * f.size.zw; float z = f.jit.z > 0.5f ? 1e5f : viewDepth(f, s, tD.sample(sNear, s)), d = length(i.w.xyz - f.cam.xyz), v = i.uv.y, x = abs(i.uv.x - 0.5f) * 2.0f;
  float soft = sat((z - d) * 1.5f + 0.15f), e = pow(max(1.0f - x, 1e-4f), i.k.x) * pow(max(1.0f - v, 1e-4f), 1.4f) * smoothstep(0.0f, 0.01f, v) * soft;
  if (i.k.y > 0.0f) { float n = tNz.sample(sRep, i.w.xz * 0.045f + float2(i.w.y * 0.06f - f.wind.x * 0.02f, i.w.y * 0.03f), level(0.5f)).r, n2 = tNz.sample(sRep, i.w.xz * 0.21f + float2(-f.wind.x * 0.05f, i.w.y * 0.17f), level(0.5f)).r; e *= mix(1.0f, 0.30f + 1.9f * n * n + 0.9f * n * n2, i.k.y); }
  o.col = float4(i.c.rgb * e, 0.0f); o.react = sat(lum(o.col.rgb) * 6.0f) * 0.7f; return o;
}
vertex BOut vs_point(uint vid [[vertex_id]], uint iid [[instance_id]], const device PointU* pb [[buffer(0)]], constant FrameU& f [[buffer(2)]], depth2d<float> tD [[texture(0)]]) {
  BOut o; PointU b = pb[iid]; float2 q = float2((vid == 1u || vid == 2u || vid == 4u) ? 1.0f : -1.0f, (vid == 2u || vid == 4u || vid == 5u) ? 1.0f : -1.0f); float t = f.cam.w; float3 p = b.p.xyz, c = b.c.xyz * f.sunDir.w; float px;
  float ph = f.size.y * 0.00042f; // the web version's point sizes, in the pixels drawn here
  if (b.p.w > 1.5f) { float4 cl = mulM(f.vp, float4(p, 0.0f)); px = 1.05f; o.pos = cl; o.pos.z = 0.0f; c *= smoothstep(0.0f, 0.22f, p.y) * (0.8f + 0.2f * sin(t * (2.0f + fract(b.m.x) * 3.0f) + b.m.y)); o.w = float4(p, 1e5f); }
  else { float tt = fract((t + b.m.z) / 90.0f) * 90.0f - 45.0f; bool mv = dot(b.m.xy, b.m.xy) > 0.0f; p.xz += b.m.xy * tt; if (mv) p.y += 0.05f * sin(t * 5.0f + b.m.z); float d = length(p - f.cam.xyz), s = f.size.y * 0.075f / d; px = clamp(s, 1.4f, 7.0f * max(ph, 1.0f));
    float bl = b.m.w > 0.5f ? 0.45f + 0.55f * sin(t * (2.0f + fract(b.m.z) * 6.0f) + b.m.z) : 1.0f; c *= max(bl, 0.0f) * min(1.0f, s / 1.4f + 0.25f) * exp(-d * 0.0006f) * (mv ? smoothstep(45.0f, 38.0f, abs(tt)) : 1.0f) * 3.2f; o.pos = mulM(f.vp, float4(p, 1.0f)); o.w = float4(p, d); }
  if (o.pos.w > 0.0f) { float2 u = float2(o.pos.x / o.pos.w * 0.5f + 0.5f, 0.5f - o.pos.y / o.pos.w * 0.5f); float z = tD.sample(sNear, u, level(0.0f)); if (z > 0.0f && (b.p.w > 1.5f || o.pos.z / o.pos.w < z * 0.985f)) c = float3(0.0f); }
  if (lum(c) <= 1e-5f) o.pos = float4(2.0f, 2.0f, 0.0f, 1.0f); else o.pos.xy += q * px * f.size.zw * o.pos.w; o.uv = float4(q, 0.0f, 0.0f); o.c = float4(c, 1.0f); o.k = float4(0.0f); return o;
}
fragment TOut fs_point(BOut i [[stage_in]]) { TOut o; float r = length(i.uv.xy); o.col = float4(i.c.rgb * pow(max(0.0f, 1.0f - r), 1.6f), 0.0f); o.react = 0.0f; return o; }

vertex BOut vs_puff(uint vid [[vertex_id]], uint iid [[instance_id]], const device PuffU* pb [[buffer(0)]], constant FrameU& f [[buffer(2)]]) {
  BOut o; PuffU b = pb[iid]; float2 q = float2((vid == 1u || vid == 2u || vid == 4u) ? 1.0f : -1.0f, (vid == 2u || vid == 4u || vid == 5u) ? 1.0f : -1.0f); float3 p = b.p.xyz + (f.camR.xyz * q.x + f.camU.xyz * q.y) * (b.p.w * 0.5f); o.pos = mulM(f.vp, float4(p, 1.0f)); o.uv = float4(q, b.p.w, 0.0f); o.w = float4(b.p.xyz, length(b.p.xyz - f.cam.xyz)); o.c = b.c; o.k = b.q; return o;
}
fragment TOut fs_puff(BOut i [[stage_in]], constant FrameU& f [[buffer(0)]], depth2d<float> tD [[texture(0)]], texture2d<float> tSky [[texture(1)]], texture3d<float> t3 [[texture(2)]], texture2d<float> tGL [[texture(3)]]) {
  TOut o; o.col = float4(0.0f); o.react = 0.0f; float2 s = i.pos.xy * f.size.zw; float r2 = dot(i.uv.xy, i.uv.xy); if (r2 >= 1.0f) return o; float R = i.uv.z * 0.5f, z = viewDepth(f, s, tD.sample(sNear, s));
  // a ball of dust: three looks into it along the ray
  float3 rd = rayDir(f, float2(s.x * 2.0f - 1.0f, 1.0f - s.y * 2.0f)), oc = f.cam.xyz - i.w.xyz; float b = dot(oc, rd), h = R * R - dot(oc, oc) + b * b; if (h < 0.0f) return o; h = sqrt(h); float t0 = max(-b - h, 0.15f), t1 = min(-b + h, z); if (rd.y < -1e-4f) t1 = min(t1, f.cam.y / -rd.y); if (t1 <= t0) return o;
  float a = i.k.x, ds = (t1 - t0) / 3.0f, rn = ign(i.pos.xy, f.jit.x), tr = 1.0f, li = 0.0f, sm = 0.0f, fq = 0.20f + 0.10f / max(R, 0.5f), tm = f.cam.w; float3 dr = float3(tm * 0.05f, tm * 0.045f, -tm * 0.03f) + i.k.w * float3(0.37f, 0.11f, 0.71f);
  for (int k = 0; k < 3; k++) { float3 p = f.cam.xyz + rd * (t0 + (float(k) + rn) * ds), q = (p - i.w.xyz) / R; float r = length(q); float3 n = t3.sample(sRep, p * fq - dr, level(0.0f)).rgb, n2 = t3.sample(sRep, p * fq * 2.9f + dr * 2.0f, level(0.0f)).rgb; float w = n.g * 0.5f + n.r * 0.35f + n2.g * 0.35f;
    float d = smoothstep(0.0f, 0.42f, (1.0f - r) * 1.15f + (w - 0.62f) * (0.95f + 0.5f * a) - 0.12f) * smoothstep(0.0f, 0.35f, p.y + 0.05f); if (d > 0.004f) { float sh = clamp(0.62f + (n.g - 0.5f) * 0.9f + 0.28f * dot(q, f.keyDir.xyz) + 0.18f * q.y, 0.12f, 1.5f), e = 1.0f - exp(-d * ds * i.k.z * 3.4f / max(R, 0.3f)); li += tr * e * sh; sm += tr * e; tr *= 1.0f - e; } }
  float op = 0.80f * (1.0f - tr) * smoothstep(0.0f, 0.045f, a) * pow(max(1.0f - a, 0.0f), 1.35f); if (op < 0.003f) return o; li /= max(sm, 0.001f);
  float3 dc = float3(0.62f, 0.52f, 0.41f), pl = mix(float3(lum(i.c.rgb)), i.c.rgb, 0.55f), kl = mix(float3(lum(f.keyCol.xyz)), f.keyCol.xyz, 0.45f), c = dc * pl * (0.30f + 0.50f * li) + dc * kl * (0.10f * li + 0.25f * pow(max(dot(rd, f.keyDir.xyz), 0.0f), 6.0f));
  { float2 g = (i.w.xz - f.gl.xy) * f.gl.z + 0.5f; if (g.x > 0.0f && g.y > 0.0f && g.x < 1.0f && g.y < 1.0f) c += dc * tGL.sample(sClamp, g, level(0.0f)).rgb * f.gl.w * (0.35f + 0.5f * li) * 0.5f; }
  float3 fv = rd * i.w.w; c = mix(c, fogCol(f, tSky, fv), fogAmt(f, fv)); o.col = float4(c * op, op); o.react = op * 0.8f; return o;
}

// ---- propane fire: one jet simulated in 3D, 80 frames of it, walked through along every ray
#define FH 5.183f
#define FW 2.17f
#define FY0 0.11f
vertex BOut vs_flame(uint vid [[vertex_id]], uint iid [[instance_id]], const device FlameU* fb [[buffer(0)]], constant FrameU& f [[buffer(2)]]) {
  BOut o; FlameU b = fb[iid]; const uint C[36] = {0,1,2,2,1,3, 4,6,5,5,6,7, 0,4,1,1,4,5, 2,3,6,6,3,7, 0,2,4,4,2,6, 1,5,3,3,5,7}; uint c = C[vid]; float3 q = float3((c & 1u) ? 1.0f : -1.0f, (c & 2u) ? 1.0f : 0.0f, (c & 4u) ? 1.0f : -1.0f);
  float y = q.y * b.b.w, pad = 0.13f * length(b.c.xy) * FH, r = min(FW * 0.5f, 0.16f + y * 0.46f) + pad; if (q.y > 0.5f) r = FW * 0.5f + pad; float3 p = float3(q.x * r, y - FY0, q.z * r); p.xz += b.c.xy * max(0.0f, p.y);
  float3 w = b.a.xyz + p * b.a.w; o.pos = mulM(f.vp, float4(w, 1.0f)); o.uv = b.a; o.w = float4(w, 1.0f); o.c = b.b; o.k = b.c; return o;
}
static inline float cell(texture3d<float> v, float fr, float3 u) { fr = floor(fr + 0.5f); float2 c = clamp(u.xy, float2(0.0094f), float2(0.9906f)); return v.sample(sClamp, float3((float2(fmod(fr, 10.0f), floor(fr / 10.0f)) + c) / float2(10.0f, 8.0f), u.z), level(0.0f)).r; }
fragment TOut fs_flame(BOut i [[stage_in]], constant FrameU& f [[buffer(0)]], depth2d<float> tD [[texture(0)]], texture3d<float> tV [[texture(1)]], texture3d<float> tO [[texture(2)]], texture3d<float> tN [[texture(3)]]) {
  TOut o; o.col = float4(0.0f); o.react = 0.0f; float4 A = i.uv, B = i.c, C = i.k; float2 s = i.pos.xy * f.size.zw; float3 rw = rayDir(f, float2(s.x * 2.0f - 1.0f, 1.0f - s.y * 2.0f));
  float3 ro = (f.cam.xyz - A.xyz) / A.w, rd = rw; float2 ln = C.xy; float top = B.w - FY0; ro.xz -= ln * ro.y; rd.xz -= ln * rd.y; float kl = length(rd), pad = 0.13f * length(ln) * FH, t0 = 0.0f, t1 = 1e4f, a = 0.16f + pad + 0.46f * FY0;
  float4 pl[6] = {float4(0.0f, 1.0f, 0.0f, -top), float4(0.0f, -1.0f, 0.0f, -FY0), float4(1.0f, -0.46f, 0.0f, -a), float4(-1.0f, -0.46f, 0.0f, -a), float4(0.0f, -0.46f, 1.0f, -a), float4(0.0f, -0.46f, -1.0f, -a)};
  for (int j = 0; j < 6; j++) { float d = dot(pl[j].xyz, rd), n = -(dot(pl[j].xyz, ro) + pl[j].w); if (abs(d) < 1e-5f) { if (n < 0.0f) return o; } else if (d > 0.0f) t1 = min(t1, n / d); else t0 = max(t0, n / d); }
  { float2 iv = 1.0f / (rd.xz + float2(1e-6f)), m = (-float2(FW * 0.5f + pad) - ro.xz) * iv, n = (float2(FW * 0.5f + pad) - ro.xz) * iv, lo = min(m, n), hi = max(m, n); t0 = max(t0, max(lo.x, lo.y)); t1 = min(t1, min(hi.x, hi.y)); }
  if (f.jit.z < 0.5f) t1 = min(t1, viewDepth(f, s, tD.sample(sNear, s)) / A.w); if (t1 <= t0) return o;
  float st = f.jit.z > 0.5f ? 9.0f : 22.0f, ds = 1.6f / st / kl, fr = B.x, f0 = floor(fr), k = fr - f0, f1 = f0 + 1.0f; if (f1 > 79.0f) f1 = 40.0f; float off = B.y, cut = off < 0.0f ? -9.0f : off * 6.2f - 0.3f, tr = 1.0f, tm = f.cam.w; float3 col = float3(0.0f); float t = t0 + ds * ign(i.pos.xy, f.jit.x);
  for (int j = 0; j < 72; j++) { if (t >= t1) break; float tt = t; t += ds; float3 p = ro + rd * tt; float y = p.y + FY0, yn = y / FH; p.xz -= ln * (p.y * p.y / FH - p.y); float3 q = float3(p.x * C.z - p.z * C.w, p.x * C.w + p.z * C.z, y);
    { float3 c = float3(clamp(q.xy / FW + 0.5f, float2(0.01f), float2(0.99f)), clamp(q.z / FH, 0.01f, 0.99f)); if (tO.sample(sNear, float3((float2(fmod(f0, 10.0f), floor(f0 / 10.0f)) + c.xy) / float2(10.0f, 8.0f), c.z), level(0.0f)).r < 0.5f) { t += max(0.0f, 0.24f / kl - ds); continue; } }
    float rs = (y - tm * 4.8f * rsqrt(A.w)) * 0.62f; float3 nq = float3(q.xy, rs) * 0.72f + B.z; nq = float3(dot(nq, float3(0.36f, -0.8f, 0.48f)), dot(nq, float3(0.48f, 0.6f, 0.64f)), dot(nq, float3(-0.8f, 0.0f, 0.6f)));
    float3 n = tN.sample(sRep, nq, level(0.0f)).rgb, wq = q + (n - 0.5f) * float3(0.17f, 0.17f, 0.13f) * smoothstep(0.1f, 0.6f, y);
    float v = (4.1f + 1.3f * yn + 4.0f * exp(-y * 3.0f)) / 30.0f; float2 u = wq.xy / FW + 0.5f; float h = cell(tV, f0, float3(u, (wq.z - v * k) / FH)); if (h < 0.004f && y > 0.75f) continue; h = mix(h, cell(tV, f1, float3(u, (wq.z + v * (1.0f - k)) / FH)), k);
    float yb = y - 0.10f, stem = (1.0f - smoothstep(0.03f, 0.055f + 0.16f * max(yb, 0.0f), length(q.xy))) * smoothstep(0.0f, 0.03f, yb) * (1.0f - smoothstep(0.25f, 0.75f, yb)) * step(y, B.w); h = max(h, stem * 0.34f); if (h < 0.05f) continue;
    float nn = (n.b - 0.5f) * 0.6f + (tN.sample(sRep, nq * 2.3f + 0.37f, level(0.0f)).r - 0.5f); h += nn * (0.10f + 0.10f * yn) * smoothstep(0.02f, 0.18f, h);
    float3 fq = float3((0.8f * q.x - 0.6f * q.y) * 3.6f, (0.6f * q.x + 0.8f * q.y) * 3.6f, (y - tm * 5.6f * rsqrt(A.w)) * 0.95f) + B.z * 1.7f; h += (tN.sample(sRep, fq, level(0.0f)).g - 0.5f) * (0.07f + 0.13f * yn) * smoothstep(0.03f, 0.16f, h) * (1.0f - 0.6f * smoothstep(0.3f, 0.6f, h));
    if (off >= 0.0f) h -= off * 0.20f + (1.0f - smoothstep(cut - 0.35f, cut + 0.35f, y + nn * 0.8f)) * 0.9f; float e = smoothstep(0.15f, 0.22f, h); if (e <= 0.0f) continue;
    float hot = smoothstep(0.15f, 0.36f, h), root = 1.0f - smoothstep(0.10f, 0.55f, y + nn * 0.5f), al = 1.0f - exp(-e * mix(1.5f, 3.0f, hot) * mix(1.0f, 0.5f, root) * ds * kl);
    float3 c = mix(float3(1.0f, 0.12f, 0.01f) * 0.55f, float3(1.0f, 0.47f, 0.13f) * 4.2f, hot * hot); c = mix(c, float3(0.06f, 0.24f, 1.0f) * (1.6f + 0.8f * f.sunDir.w), root * 0.85f * (1.0f - 0.5f * hot * step(0.3f, y))); col += tr * al * c; tr *= 1.0f - al; if (tr < 0.05f) break; }
  float al = 1.0f - tr; o.col = float4(col, al); o.react = al * 0.9f; return o;
}

// ---- small maps drawn from above: the light that lands on the ground, and the tyre tracks
fragment float4 fs_glight(QOut i [[stage_in]], constant FrameU& f [[buffer(0)]], constant GBeam* b [[buffer(1)]], constant I4& n [[buffer(2)]]) {
  float2 g = f.gl.xy + float2(i.uv.x - 0.5f, i.uv.y - 0.5f) / f.gl.z; float3 p = float3(g.x, 0.0f, g.y), c = float3(0.0f);
  for (int k = 0; k < n.x; k++) { float3 o = b[k].o.xyz, d = b[k].d.xyz; float L = b[k].o.w, t = clamp(dot(p - o, d), 0.0f, L); float3 q = o + d * t - p; float r2 = dot(q, q) + 0.35f, e = 1.0f - t / L * 0.8f; c += b[k].c.rgb * (e * e * (q.y + 0.25f) / (r2 * sqrt(r2)) * (1.6f + 0.35f * sqrt(r2)));
    if (b[k].c.w > 0.0f) { float3 en = o + d * L; float2 u = p.xz - en.xz, h = normalize(d.xz + 1e-5f); float x = dot(u, h), y = dot(u, float2(-h.y, h.x)); c += b[k].c.rgb * (b[k].c.w * exp(-x * x * 0.35f - y * y * 3.0f) * 5.0f); } }
  for (int k = n.x; k < n.x + n.y; k++) { float2 a = b[k].o.xz, e = b[k].d.xz - a; float t = clamp(dot(p.xz - a, e) / max(dot(e, e), 0.01f), 0.0f, 1.0f), d = max(0.0f, length(p.xz - a - e * t) - b[k].d.w), h = b[k].o.y; c += b[k].c.rgb * (h / (d * d + h * h * 0.55f + 1.0f) + 0.35f * exp(-d * 1.1f)); }
  return float4(c, 1.0f);
}
struct KOut { float4 pos [[position]]; float4 u; };
vertex KOut vs_track(uint vid [[vertex_id]], const device TrackV* v [[buffer(0)]]) { KOut o; o.pos = float4(v[vid].p.x * 2.0f - 1.0f, 1.0f - v[vid].p.y * 2.0f, 0.0f, 1.0f); o.u = v[vid].u; return o; }
fragment float4 fs_track(KOut i [[stage_in]]) { if (i.u.w < 0.0f) return float4(0.50196f, 0.0f, 0.0f, 0.12f); float u = abs(i.u.x), w = i.u.w, tr = 0.5f + 0.5f * sin(i.u.y * 34.0f + u * 7.0f), rut = smoothstep(0.62f, 0.50f, u), rim = smoothstep(0.50f, 0.68f, u) * smoothstep(1.0f, 0.74f, u); return float4(0.502f - rut * (0.30f + 0.16f * tr) * w + rim * 0.34f * w, w, 0.0f, max(rut, rim) * mix(0.75f, 1.0f, w)); }

// ---- after the scene: glow, then the web version's own film look
fragment float4 fs_down(QOut i [[stage_in]], constant PostU& p [[buffer(0)]], texture2d<float> t [[texture(0)]]) {
  float2 x = p.a.xy, u = i.uv.xy; float3 a = t.sample(sClamp, u, level(0.0f)).rgb, c = a * 0.25f; for (int k = 0; k < 4; k++) { float2 d = float2((k & 1) ? 1.0f : -1.0f, (k & 2) ? 1.0f : -1.0f); float3 e = t.sample(sClamp, u + d * x, level(0.0f)).rgb; if (p.a.z > 0.0f) e = min(e, float3(60.0f)); c += e * 0.1875f; }
  if (p.a.z > 0.0f) { float l = lum(c); c *= smoothstep(p.a.z, p.a.z + 0.75f, l); } return float4(max(c, float3(0.0f)), 1.0f);
}
fragment float4 fs_up(QOut i [[stage_in]], constant PostU& p [[buffer(0)]], texture2d<float> t [[texture(0)]]) {
  float2 x = p.a.xy, u = i.uv.xy; float3 c = t.sample(sClamp, u, level(0.0f)).rgb * 4.0f; for (int k = 0; k < 4; k++) { float2 d = float2((k & 1) ? 1.0f : -1.0f, (k & 2) ? 1.0f : -1.0f); c += t.sample(sClamp, u + d * x, level(0.0f)).rgb; c += t.sample(sClamp, u + ((k & 2) ? float2(d.x, 0.0f) : float2(0.0f, d.x)) * x, level(0.0f)).rgb * 2.0f; } return float4(c / 16.0f * p.a.w, 1.0f);
}
static inline float3 agx(float3 c) {
  c = float3(dot(c, float3(0.6274f, 0.3293f, 0.0433f)), dot(c, float3(0.0691f, 0.9195f, 0.0113f)), dot(c, float3(0.0164f, 0.0880f, 0.8956f)));
  c = float3(dot(c, float3(0.856627153f, 0.0951212405f, 0.0482516061f)), dot(c, float3(0.137318973f, 0.761241991f, 0.101439036f)), dot(c, float3(0.111898213f, 0.0767994186f, 0.811302368f)));
  c = clamp((log2(max(c, float3(1e-10f))) + 12.47393f) / 16.5f, float3(0.0f), float3(1.0f)); float3 x2 = c * c, x4 = x2 * x2;
  c = 15.5f * x4 * x2 - 40.14f * x4 * c + 31.96f * x4 - 6.868f * x2 * c + 0.4298f * x2 + 0.1191f * c - 0.00232f;
  c = float3(dot(c, float3(1.12710058f, -0.110606643f, -0.0164939387f)), dot(c, float3(-0.141329763f, 1.1578237f, -0.0164939387f)), dot(c, float3(-0.141329763f, -0.110606643f, 1.25193641f)));
  c = pow(max(c, float3(0.0f)), float3(2.2f)); return clamp(float3(dot(c, float3(1.6605f, -0.5876f, -0.0728f)), dot(c, float3(-0.1246f, 1.1329f, -0.0083f)), dot(c, float3(-0.0182f, -0.1006f, 1.1187f))), float3(0.0f), float3(1.0f));
}
fragment float4 fs_final(QOut i [[stage_in]], constant FrameU& f [[buffer(0)]], texture2d<float> t [[texture(0)]], texture2d<float> tB [[texture(1)]]) {
  float3 c = max(t.sample(sClamp, i.uv.xy, level(0.0f)).rgb, float3(0.0f)) + tB.sample(sClamp, i.uv.xy, level(0.0f)).rgb * f.grade.y; float2 q = i.uv.xy - 0.5f; c *= 1.0f - dot(q, q) * 0.62f; c *= f.tint.xyz; float3 raw = c * f.grade.x; c = agx(raw);
  float l = lum(c); c = pow(c, float3(1.24f)) * 1.13f; c = max(mix(float3(lum(c)), c, 1.26f), float3(0.0f)); c += float3(0.0010f, 0.0011f, 0.0020f) * (1.0f - l);
  float3 s = select(1.055f * pow(max(c, float3(1e-5f)), float3(1.0f / 2.4f)) - 0.055f, c * 12.92f, c < float3(0.0031308f)); s += (ign(i.pos.xy, f.jit.x) - 0.5f) * f.grade.w * (1.0f - 0.5f * l);
  // a bright-capable screen shows lights brighter than white, as far as it has room right now
  if (f.grade.z > 1.01f) { float x = max(0.0f, max(raw.r, max(raw.g, raw.b)) - 1.1f), top = pow(min(f.grade.z, 6.0f), 1.0f / 2.4f); s = max(s, float3(0.0f)) * (1.0f + (top - 1.0f) * x / (x + 4.0f)); }
  return float4(s, 1.0f);
}
