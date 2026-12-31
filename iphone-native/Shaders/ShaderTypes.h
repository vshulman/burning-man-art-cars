// What the Swift side and the shaders agree on. Only float4s and int4s, so the layout is the same everywhere.
#ifndef ShaderTypes_h
#define ShaderTypes_h
#ifdef __METAL_VERSION__
typedef float4 F4;
typedef int4 I4;
#else
typedef float F4 __attribute__((ext_vector_type(4)));
typedef int I4 __attribute__((ext_vector_type(4)));
#endif
#define MAXL 28
#define MAXB 44
typedef struct { F4 a; F4 b; F4 c; F4 d; } M4;   // columns
typedef struct { F4 at; F4 box; F4 under; F4 wheel; } CarU; // x, z, cos, sin | centre x, half length, half width, - | light under it | front axle x, rear axles x x, half track
typedef struct {
  M4 vp, vpNow, vpPrev, ivp;  // jittered, plain, last frame's plain, inverse of the jittered one
  F4 cam;      // xyz, time
  F4 camR, camU, camF;
  F4 size;     // render width, height, 1/w, 1/h
  F4 jit;      // frame number, texture sharpness bias, mirror pass 0/1, pixel size at 1 m
  F4 keyDir;   // towards the sun or moon, shadow map texel
  F4 keyCol;   // light, shadows on
  F4 sunDir;   // xyz, night 0..1
  F4 sunCol;   // sun's own colour, dusk 0..1
  F4 moon;     // direction
  F4 ground;   // light bounced up, wet 0..1
  F4 fog;      // thin haze, low haze, its height, strength of the sky's light
  F4 glow;     // city glow in the haze, car's strobe
  F4 wind;     // travelled x, z, strength, haze density for light shafts
  M4 keyM, headM;
  M4 carInv;   // world to car body
  F4 car;      // x, z, cos, sin
  F4 under;    // -, -, -, beat
  F4 box;      // -, -, -, dustiness
  CarU c0, c1, c2, c3; // every car near enough to matter, yours first
  F4 gl;       // light map: centre x z, 1/size, strength
  F4 trk;      // track map: centre x z, 1/size, texel
  M4 mir;      // world to the mirrored picture
  F4 grade;    // exposure, bloom, headroom above white, grain
  F4 tint;     // rgb, bloom threshold
  I4 count;    // lights, lights that reach far, head light index, flames
} FrameU;
typedef struct { F4 pos; F4 col; F4 dir; F4 misc; } LightU; // pos+reach | colour+kind(0 point,1 spot,2 lamp) | direction+cos outer | cos inner, falloff, shafts, -
typedef struct { F4 m0, m1, m2; F4 p0, p1, p2; F4 col; } Inst; // rows of the world matrix now and a frame ago; of a car part: where it sits on its car, and 1 or 2 for a wheel; of the world: colour and 0
typedef struct { F4 base; F4 emis; F4 p; F4 q; } MatU; // rgb | rgb, strength | rough, metal, kind, normal strength | dust, vertex colour, has colour map, has rough/metal map
typedef struct { F4 o; F4 d; F4 col; F4 k; } BeamU;    // start+length | direction+width | colour | edge power, smoke, end glow, -
typedef struct { F4 p; F4 c; F4 m; } PointU;           // position+kind | colour | drift x z, phase, blink
typedef struct { F4 p; F4 q; F4 c; } PuffU;            // position+size | age, turn, opacity, seed | light on it
typedef struct { F4 a; F4 b; F4 c; } FlameU;           // base+scale | frame, time since shut, seed, height | lean x z, turn cos sin
typedef struct { F4 o, d, c; } GBeam;                  // light map beams: start+length | direction | colour, hit
typedef struct { F4 p; F4 u; } TrackV;                 // map position | across, along, -, depth
typedef struct { F4 a; F4 b; } PostU;
#endif
