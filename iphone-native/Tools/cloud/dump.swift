// Runs the game without a screen and writes one moment of it to a file, for raster.cpp to draw.
import Foundation
import CShared
let A = CommandLine.arguments, n = { (k: String, d: Float) -> Float in A.firstIndex(of: "-" + k).map { Float(A[$0 + 1])! } ?? d }
let p = try! Pack(url: URL(fileURLWithPath: A[1])), g = Game(p); var out = Data()
func i32(_ v: Int) { withUnsafeBytes(of: Int32(v)) { out.append(contentsOf: $0) } }
func arr<T>(_ a: [T]) { i32(a.count); a.withUnsafeBytes { out.append(contentsOf: $0) } }
func one<T>(_ a: T) { withUnsafeBytes(of: a) { out.append(contentsOf: $0) } }
let W = Int(n("w", 393)), H = Int(n("h", 852)), secs = n("t", 6), N = Int(n("n", 6))
g.look = Int(n("look", 0)); g.wetTo = n("wet", 0); g.wet = g.wetTo; g.view = Game.View(rawValue: Int(n("view", 0)))!; g.showOn = n("show", 0) > 0; g.time = n("clock", 40); g.pick(Int(n("car", 0))); g.company = Game.Company(rawValue: Int(n("company", 0)))!; if n("ring", 0) > 0 { g.startRing() } else { g.start() }; if n("x", 1e9) < 1e8 { g.sim.place(x: n("x", 0), z: n("z", 0), h: n("hd", 0) * .pi / 180) }; g.zoom = n("zoom", 1)
var tr: [TrackV] = [], frames: [Frame] = []; var i = 0
while Float(i) / 60 < secs { let t = Float(i) / 60; g.beat = exp(-(t * 118 / 60).truncatingRemainder(dividingBy: 1) * 6 * 60 / 118) * 1.15; g.drag.x = n("orbit", 0); g.drag.y = n("up", 0); g.idle = 0
    tr += g.tick(1 / 60, n("ring", 0) > 0 ? g.ringInput(t) : Input(gas: n("gas", 1), steer: t > n("turn", 3) ? n("steer", 0) : 0, fire: secs - t < n("fire", 0)), render: (W, H), jitter: V2()).track; i += 1 }
func halton(_ i: Int, _ b: Int) -> Float { var f: Float = 1, r: Float = 0, k = i; while k > 0 { f /= Float(b); r += f * Float(k % b); k /= b }; return r }
for k in 0..<N { var f = g.tick(0, Input(fire: n("fire", 0) > 0), render: (W, H), jitter: V2(halton(k + 1, 2) - 0.5, halton(k + 1, 3) - 0.5)); f.u.jit.x = Float(k * 7); frames.append(f) }
i32(W); i32(H); i32(p.head.mesh.count); for m in p.head.mesh { i32(m.start); i32(m.count) }
let base = Int(try! Data(contentsOf: URL(fileURLWithPath: A[1])).withUnsafeBytes { $0.loadUnaligned(as: UInt32.self) }) + 4, L = p.head.looks[g.look]
i32(p.head.mats.count); for m in p.head.mats { one(m.u); i32(m.c); i32(m.n); i32(m.orm); i32(m.cast) }
i32(p.head.tex.count); for t in p.head.tex { var s = Array(t.name.utf8); s += [UInt8](repeating: 0, count: 32 - s.count); arr(s); i32(t.size); i32(t.srgb ? 1 : 0) }
for r in [p.head.vtx, p.head.idx, L.sky, L.env.tex, p.head.noise.data, p.head.curls.data, p.head.flame.vol, p.head.flame.occ] { i32(base + r[0]); i32(r[1]) }
i32(p.tex("playa_c")); i32(p.tex("playa_n")); arr(g.statics); arr(g.points); arr(tr); i32(frames.count)
for f in frames { one(f.u); one(f.mir); arr(f.lights); arr(f.inst); for d in [f.main, f.mirror, f.keyCast, f.headCast] { i32(d.count); for e in d { i32(e.mesh); i32(e.mat); i32(e.dynamic ? 1 : 0); i32(e.first); i32(e.count) } }; arr(f.beams); arr(f.puffs); arr(f.flames); arr(f.glight); one(f.glCount) }
try! out.write(to: URL(fileURLWithPath: A[2])); print("at", g.sim.b.pos, "speed", g.sim.v, "puffs", frames[0].puffs.count, "flames", frames[0].flames.count, "draws", frames[0].main.count)
