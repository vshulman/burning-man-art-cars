import Foundation
#if canImport(CShared)
import CShared
#endif

struct Draw { var mesh: Int, mat: Int, dynamic: Bool, first: Int, count: Int }

/// Everything a renderer needs for one picture. The iPhone draws it with Metal; the cloud test draws it on a plain processor.
struct Frame {
    var u = FrameU(), mir = FrameU(), lights: [LightU] = [], inst: [Inst] = []
    var main: [Draw] = [], mirror: [Draw] = [], keyCast: [Draw] = [], headCast: [Draw] = []
    var beams: [BeamU] = [], puffs: [PuffU] = [], flames: [FlameU] = [], glight: [GBeam] = [], glCount = I4(0, 0, 0, 0), track: [TrackV] = []
}

/// One car on the playa: how it drives, its moving parts, its fire, and the marks it leaves.
final class Vehicle {
    struct Part { let name: String, at: M4, mesh: [Int], far: [Int], wheel: Int, arm: Int, jaw: Int }
    let spec: Pack.Car, sim: Sim, parts: [Part], ports: [(part: Int, p: V3)], tyres: [(x: Float, z: Float)], half: Float
    var was: [M4] = [], now: [M4] = [], pose = Pose(), root = M4.id, body = M4.id, fire = Fire(), dir = V3(1, 0, 0)
    var last: [V3?], edge: [(V2, Float)?], owed: Float = 0, haze: Float = 0, fires: Float = 0, puffTurn: Float = 0
    init(_ p: Pack, _ c: Pack.Car) {
        spec = c; sim = Sim(p, c); var wi = 0
        parts = c.parts.map { q in let w = q.name.hasPrefix("wheel"), n = Int(q.name.suffix(1)) ?? 0, a = q.at; defer { if w { wi += 1 } }
            return Part(name: q.name, at: M4(a: F4(a[0], a[1], a[2], a[3]), b: F4(a[4], a[5], a[6], a[7]), c: F4(a[8], a[9], a[10], a[11]), d: F4(a[12], a[13], a[14], a[15])), mesh: q.mesh, far: q.far, wheel: w ? wi : -1, arm: q.name.hasPrefix("arm") ? n : -1, jaw: q.name.hasPrefix("jaw") ? n : -1) }
        let names = c.parts.map(\.name); ports = c.ports.map { q in (names.firstIndex(of: q.on)!, v3(q.p)) }
        let f = sim.wheels.filter(\.front), r = sim.wheels.filter { !$0.front }, back = r.map(\.pivot.x).min()!
        tyres = [(f[0].pivot.x, -abs(f[0].pivot.z)), (f[0].pivot.x, abs(f[0].pivot.z)), (back, -abs(r[0].pivot.z)), (back, abs(r[0].pivot.z))]
        half = abs(r[0].pivot.z); last = [nil, nil, nil, nil]; edge = [nil, nil, nil, nil]; fire.scale = c.fk
    }
    func forget() { last = [nil, nil, nil, nil]; edge = [nil, nil, nil, nil]; was = [] }
    /// Puts every part where it belongs for this picture.
    func settle(_ t: Float) {
        pose = sim.pose; let S = pose; root = M4.move(S.pos) * M4.rotY(S.h); body = root * M4.move(V3(0, S.y + S.bob, 0)) * M4.rotX(S.roll) * M4.rotZ(S.pitch); dir = V3(cos(S.h), 0, -sin(S.h)); now.removeAll(keepingCapacity: true)
        for p in parts {
            if p.wheel >= 0 { now.append(root * M4.move(p.at.d.xyz + V3(0, S.lift[p.wheel], 0)) * M4.rotY(sim.wheels[p.wheel].front ? S.st : 0) * M4.rotZ(S.spin[p.wheel])) }
            else if p.arm >= 0 { let i = Float(p.arm); now.append(body * p.at * M4.rotZ(0.10 * sin(t * 0.9 + i * 2.36) + 0.04 * sin(t * 1.7 + i) + sim.vy * 0.16 * (p.arm % 2 == 1 ? 1 : -1))) }
            else if p.jaw >= 0 { now.append(body * p.at * M4.rotZ(-0.20 * (0.5 + 0.5 * sin(t * 2.2 + Float(p.jaw) * 1.7)))) }
            else { now.append(body) }
        }
        if was.count != now.count { was = now }
    }
    var flames: [V3] { ports.map { now[$0.part].point($0.p) } }
    var glow: CarU { let c = spec, S = pose, b = tyres[2].x; return CarU(at: F4(S.pos.x, S.pos.z, cos(S.h), sin(S.h)), box: F4(c.box[0], c.box[1], c.box[2], 0), under: F4(), wheel: F4(tyres[0].x, sim.wheels.filter { !$0.front }.map(\.pivot.x).max()!, b, half)) }
}

final class Game {
    struct Item { let kind: Int, first: Int, count: Int, centre: V3, radius: Float }
    struct Puff { var p = V3(), v = V3(), a: Float = 9, life: Float = 1, s: Float = 1, g: Float = 1, o: Float = 1, seed: Float = 0 }
    enum View: Int, CaseIterable { case behind, beside, low; var name: String { ["Behind", "Beside", "Low"][rawValue] } }

    let pack: Pack, cars: [Vehicle]
    /// The car you drive, and what the others do.
    private(set) var mine = 0
    enum Company: Int, CaseIterable { case along, parked, away; var name: String { ["drive along", "stay parked", "away"][rawValue] } }
    var company = Company.along
    var car: Vehicle { cars[mine] }
    var sim: Sim { cars[mine].sim }
    func next() { mine = (mine + 1) % cars.count; first = true; zoom = 1; drag = V2() }
    func pick(_ i: Int) { mine = i % cars.count; first = true }
    var statics: [Inst] = [], points: [PointU] = []
    private var items: [Item] = [], kinds: [(name: String, mesh: [Int], far: [Int], xf: [M4], col: [F4])] = [], mount = 0
    private var puffs = [Puff](repeating: Puff(), count: 170), puffAt = 0, rnd = Rand(), thumped = false
    private var wasVP: M4?, fadeAt = 0, fade: Float = 0
    var look = 0, wet: Float = 0, wetTo: Float = 0, show: Float = 0, showOn = false, view = View.behind, time: Float = 40, beat: Float = 0, headroom: Float = 1, wind: Float = 0
    var drag = V2(), idle: Float = 9
    /// Pinch: how far the camera is from the car, 1 is the usual distance.
    var zoom: Float = 1 { didSet { zoom = clampf(zoom, 0.26, 2.6) } }
    private var zoomNow: Float = 1
    private var camH: Float = 0, camAng: Float = 0, lead: Float = 0, fov: Float = 62, eye = V3(), aim_ = V3(), first = true, shake: Float = 0
    var frameNo = 0
    let tau: Float = .pi * 2

    init(_ p: Pack) {
        pack = p; cars = p.head.cars.map { Vehicle(p, $0) }
        for k in p.head.kinds {
            let a = p.floats(k.data), first = statics.count; var xf: [M4] = [], col: [F4] = []; let neon = k.mesh.contains { p.head.mats[p.head.mesh[$0].mat].name == "w_neon" }
            var rows = (0..<k.n).map { Array(a[($0 * 11)..<($0 * 11 + 11)]) }
            if k.name.hasPrefix("camp") { rows.sort { atan2($0[2], $0[0]) < atan2($1[2], $1[0]) } }
            for r in rows { let m = M4.move(V3(r[0], r[1], r[2])) * M4.rotY(r[3]) * M4.scale(r[4]); let c = neon ? F4(r[5], r[6], r[7], 0) : F4(r[8], r[9], r[10], 0); xf.append(m); col.append(c); statics.append(inst(m, m, c)) }
            var lo = V3(repeating: 1e9), hi = V3(repeating: -1e9); for m in k.mesh { lo = pointwiseMin(lo, v3(p.head.mesh[m].lo)); hi = pointwiseMax(hi, v3(p.head.mesh[m].hi)) }
            let r = max(len(lo), len(hi)), size = 14; var i = 0; let kind = kinds.count
            while i < k.n { let n = min(size, k.n - i); var c = V3(); for j in i..<(i + n) { c += xf[j].d.xyz }; c /= Float(n); var R: Float = 0; for j in i..<(i + n) { R = max(R, len(xf[j].d.xyz - c)) }; items.append(Item(kind: kind, first: first + i, count: n, centre: c, radius: R + r * 1.25)); i += n }
            kinds.append((k.name, k.mesh, k.far, xf, col))
        }
        mount = statics.count; statics.append(inst(.id, .id, F4(1, 1, 1, 0)))
        let f = p.floats(p.head.points.data); points = (0..<p.head.points.n).map { i in let o = i * 12; return PointU(p: F4(f[o], f[o + 1], f[o + 2], f[o + 3]), c: F4(f[o + 4], f[o + 5], f[o + 6], 0), m: F4(f[o + 8], f[o + 9], f[o + 10], f[o + 11])) }
        start()
    }
    /// Out on the 6 o'clock promenade, facing the Man.
    func start() {
        // the others stand a little ahead, turned so you see them from the front corner
        let spots: [(Float, Float, Float)] = [(-14.5, 40, 0.35), (13.5, 42, 2.75), (3.2, 47, 1.9)]; var n = 0; first = true
        for (i, c) in cars.enumerated() { if i == mine { c.sim.place(x: 0, z: 70, h: .pi / 2) } else { let q = spots[n % 3]; n += 1; c.sim.place(x: q.0, z: q.1, h: q.2) }; c.forget() }
    }
    /// How the others drive: each keeps its own place ahead of you or beside you.
    private func follow(_ i: Int, _ n: Int) -> Input {
        var inp = Input(); let c = cars[i], me = car; if company != .along || hypotf(me.sim.vx, me.sim.vz) < 0.6 && !c.sim.moving { inp.brake = true; return inp }
        let slot: [(Float, Float)] = [(25, -10), (30, 9), (17, 5.5)], q = slot[n % 3], k = (q.0 + c.spec.box[1], q.1 * max(1, (me.spec.hit + c.spec.hit) / 6)), side = V3(-me.dir.z, 0, me.dir.x), at = me.pose.pos + me.dir * (k.0 + me.spec.box[1]) + side * k.1, d = at - c.pose.pos, ahead = dot3(d, me.dir), far = len(d)
        let aim = norm(d + me.dir * (far < 14 ? 18 : 2)), err = atan2(c.dir.z * aim.x - c.dir.x * aim.z, dot3(c.dir, aim)); inp.steer = clampf(-err * 2.2, -1, 1)
        let want = clampf(me.sim.v + ahead * 0.22, 0, c.spec.top) ; inp.gas = clampf((want - c.sim.v) * 0.8, 0, 1); if c.sim.v > want + 1.5 { inp.brake = true }
        if far > 9 && abs(err) > 1.2 { inp.gas = max(inp.gas, 0.35); inp.brake = false }
        return inp
    }

    private func emit(_ p: V3, _ v: V3, size: Float, grow: Float, life: Float, op: Float) { puffs[puffAt] = Puff(p: p, v: v, a: 0, life: life, s: size, g: grow, o: op, seed: rnd.f() * 9); puffAt = (puffAt + 1) % puffs.count }

    /// Moves the world on by dt and says what to draw. aspect: width over height. render: pixels drawn. jitter: in those pixels, right and down.
    func tick(_ dt: Float, _ inp: Input, render: (Int, Int), jitter: V2) -> Frame {
        time += dt; frameNo += 1; let L = pack.head.looks[look], night = L.night, dusk = L.dusk
        wet += clampf(wetTo - wet, -dt * 0.6, dt * 0.6); show += clampf((showOn ? 1 : 0) - show, -dt * 1.6, dt * 1.6); wind += dt * 1.4
        var F = Frame(); var u = FrameU(), nth = 0
        for (i, c) in cars.enumerated() {
            c.sim.others = company == .away ? [] : cars.enumerated().filter { $0.offset != i }.map { V3($0.element.sim.a.pos.x, $0.element.sim.a.pos.z, $0.element.spec.hit * 0.9) }
            if i == mine { c.sim.advance(dt, inp) } else { if company != .away { c.sim.advance(dt, follow(i, nth)) }; nth += 1 }
            c.settle(time); if first { c.was = c.now }
        }
        let me = car, S = me.pose, sim = me.sim, spec = me.spec, body = me.body, others = company == .away ? [] : cars.indices.filter { $0 != mine }.map { cars[$0] }
        let cs = cos(S.h), sn = sin(S.h), dir = me.dir
        // camera
        let aspect = Float(render.0) / Float(render.1), narrow = max(0, 1.05 - aspect), av = abs(sim.v); idle += dt
        if idle > 2.6 && av > 1 && zoom > 0.7 { drag.x *= exp(-dt * 1.2) }; zoomNow = first ? zoom : zoomNow + (zoom - zoomNow) * (1 - exp(-dt * 12))
        if first { camH = S.h; camAng = view == .beside ? 1.98 : 0 }
        let busy = clampf(ss(av / sim.top, 0.45, 0.95) * 0.75 + ss(abs(S.st), 0.24, 0.5) * 0.8 + (sim.v < -0.6 ? 1 : 0), 0, 1), want: Float = view == .beside ? lerpf(1.98, 0.42, busy) : view == .low ? 2.62 : 0
        camAng += (want - camAng) * (1 - exp(-dt * (busy > 0.4 ? 1.5 : 0.8))); var dh = S.h - camH; dh = atan2(sin(dh), cos(dh)); camH += dh * (1 - exp(-dt * (view == .behind ? 3.2 : 2.2)))
        do { let ty = spec.ty, an = camH + camAng + drag.x, low = view == .low, tallness: Float = aspect < 0.8 ? 1.3 : 1, near = clampf((1 - zoomNow) / 0.74, 0, 1), d = max(spec.hit * 0.62 + 0.9, (spec.chase * (low ? 0.65 : view == .beside ? 1.06 : 1) + av * 0.1 * (1 - near)) * tallness * zoomNow), pit = clampf((low ? 0.02 : view == .beside ? 0.105 : 0.17) + drag.y, 0.0, 1.35)
            let e = V3(S.pos.x - cos(an) * cos(pit) * d, max(low ? 0.75 : 0.4, (low ? 0.75 : ty * lerpf(0.8, 0.95, near)) + sin(pit) * d), S.pos.z + sin(an) * cos(pit) * d); lead += (clampf(sim.v, -4, 12) * (view == .behind ? 0.06 : 0.26) * (1 - near) - lead) * min(1, dt * 2)
            eye = e; aim_ = V3(S.pos.x + dir.x * lead, ty * (low ? 1.0 : 1.1), S.pos.z + dir.z * lead); fov += (min(70, 46 + av * 0.55 + narrow * 16) - fov) * (1 - exp(-dt * 5)); if first { fov = 46 + narrow * 16 } }
        shake = max(shake * exp(-dt * 9), sim.feel.hit * 0.25 + sim.feel.bump * 0.06 + (showOn ? beat * 0.02 : 0)); eye.y += sin(time * 61) * shake; eye.x += sin(time * 47) * shake * 0.5; eye.y = max(eye.y, 0.3)
        let V = M4.look(eye, aim_), P = M4.perspective(fovY: fov * .pi / 180, aspect: aspect, near: 0.12), W = Float(render.0), Hh = Float(render.1)
        var J = M4.id; J.d = F4(-2 * jitter.x / W, 2 * jitter.y / Hh, 0, 1); let vpN = P * V, vp = J * vpN
        u.vp = vp; u.vpNow = vpN; u.vpPrev = first ? vpN : (wasVP ?? vpN); u.ivp = vp.inverse; u.cam = f4(eye, time); let r3 = V.transposed; u.camR = r3.a; u.camU = r3.b; u.camF = r3.c; u.size = F4(W, Hh, 1 / W, 1 / Hh)
        let px = 2 * tan(fov * .pi / 360) / Hh; u.jit = F4(Float(frameNo), 0, 0, px)
        // sky and air
        let kd = V3(L.key[0], L.key[1], L.key[2]); u.keyDir = f4(kd, 1 / 2048); u.keyCol = F4(L.key[3], L.key[4], L.key[5], 1); u.sunDir = f4(v3(L.sun), night); u.sunCol = f4(v3(L.sunCol), dusk); u.moon = f4(v3(L.moon), 0); u.ground = f4(v3(L.ground) * (1 - 0.45 * wet), wet)
        u.fog = F4(L.fog[0], L.fog[1] * (1 - 0.75 * wet), L.fog[2], L.env.k); u.glow = f4(v3(L.glow), beat * 0.25); u.wind = F4(wind, 0, 1, (night * 0.95 + 0.05) * (1 - 0.35 * wet)); u.carInv = body.inverse; u.car = F4(S.pos.x, S.pos.z, cs, sn)
        u.under = F4(0, 0, 0, beat); u.box = F4(0, 0, 0, 0.9 * (1 - 0.5 * wet))
        do { var g = ([me] + others).map { c -> CarU in var q = c.glow; q.under = f4(v3(c.spec.under) * (night * 2.2), 0); return q }; while g.count < 4 { g.append(CarU(at: F4(1e6, 1e6, 1, 0), box: F4(), under: F4(), wheel: F4())) }; u.c0 = g[0]; u.c1 = g[1]; u.c2 = g[2]; u.c3 = g[3] }
        u.grade = F4(L.exp, L.bloom[0], headroom, 0.012); u.tint = f4(v3(L.tint), L.bloom[1])
        // shadow of the sun or moon, following the car; snapped to its own pixels so it does not crawl
        do { let h: Float = 34, top = h * max(0.02, kd.y) + 3 + 11, lx = norm(V3(kd.z, 0, -kd.x)), ly = crossv(kd, lx); var c = S.pos + V3(0, 4.1, 0) + (others.isEmpty ? V3() : dir * 9); let sx = 2 * h / 2048, sy = 2 * top / 2048, a = dot3(c, lx), b = dot3(c, ly); c += lx * ((a / sx).rounded() * sx - a) + ly * ((b / sy).rounded() * sy - b)
            let e = c + kd * 260; let vm = M4(a: F4(lx.x, ly.x, kd.x, 0), b: F4(lx.y, ly.y, kd.y, 0), c: F4(lx.z, ly.z, kd.z, 0), d: F4(-dot3(lx, e), -dot3(ly, e), -dot3(kd, e), 1)); u.keyM = M4.ortho(h, top, near: 1, far: 520) * vm }
        // fire
        for (n, c) in ([me] + others).enumerated() where !c.ports.isEmpty { // the others let off a burst now and then
            if n > 0 { c.fires -= dt; if c.fires < -1.1 { c.fires = 5 + rnd.f() * 7 } }
            c.fire.tick(dt, on: n == 0 ? inp.fire : c.fires < 0 && night > 0.3, ports: c.flames, car: c.pose.pos, vel: V2(c.sim.vx, c.sim.vz), wind: V2(0.9, 0.3), lumT: pack.head.flame.lum, topT: pack.head.flame.top)
        }
        // lights. The car's own first, then the nearest lamps and camps
        let nn = night + dusk * 0.25 * (1 - night)
        func lamp(_ c: Vehicle, _ l: [Float], _ share: Float) -> LightU {
            let sp = l[10] > 0, i = l[3] * nn * share * (l[0] > 0.3 && l[1] < 0.1 && l[2] > 0.1 ? 1 + beat * 0.8 : 1), a = c.body.point(V3(l[4], l[5], l[6])), col = V3(l[0], l[1], l[2]) * i
            if !sp { return LightU(pos: f4(a, l[12]), col: f4(col, 0), dir: F4(0, -1, 0, 0), misc: F4(0, 1.8, l[13], 0)) }
            return LightU(pos: f4(a, l[12]), col: f4(col, 1), dir: f4(norm(c.body.point(V3(l[7], l[8], 0)) - a), cos(l[10])), misc: F4(cos(l[10] * (1 - l[11])), 1.7, l[13], 0))
        }
        F.lights = spec.lights.map { lamp(me, $0, 1) }; let own = F.lights.count
        if nn > 0.02 { for c in others where len(c.pose.pos - eye) < 90 { for l in c.spec.lights.prefix(2) { var q = lamp(c, l, 1); q.misc.z = min(q.misc.z, 0.008); F.lights.append(q) } } }
        for c in [me] + others where c.fire.lum > 0.001 { let fl: Float = 190 * (1 - exp(-c.fire.lum * 40 / 190)); if F.lights.count < own + 8 { F.lights.append(LightU(pos: f4(c.fire.at, 70), col: f4(hex(0xff7a22) * fl, 0), dir: F4(0, -1, 0, 0), misc: F4(0, 1.8, 0.03, 0))) } }
        let far = F.lights.count
        if night > 0.01 {
            let near = pack.head.lights.map { l -> (Float, [Float]) in let dx = l[0] - S.pos.x - dir.x * 10, dz = l[2] - S.pos.z - dir.z * 10; return ((dx * dx + dz * dz).squareRoot() / (l[3] * 0.06 + 1), l) }.sorted { $0.0 < $1.0 }.prefix(min(12, Int(MAXL) - far))
            for (i, e) in near.enumerated() { let l = e.1, k = l[7] * 0.11 * night * (i > 7 ? Float(12 - i) / 5 : 1); F.lights.append(LightU(pos: F4(l[0], l[1], l[2], l[3]), col: F4(l[4] * k, l[5] * k, l[6] * k, 2), dir: F4(0, -1, 0, 0), misc: F4(0, 2, i < 6 ? 0.06 : 0, 0))) }
        }
        u.count = I4(Int32(F.lights.count), Int32(min(far + 6, F.lights.count)), 0, 0)
        do { let l = F.lights[0], d = l.dir.xyz, p = l.pos.xyz; u.headM = M4.perspective(fovY: 0.46 * 2.15, aspect: 1, near: 0.4) * M4.look(p, p + d) }
        // instances: car parts first
        let pl = Game.planes(vpN); var flames: [FlameU] = []
        for (n, c) in ([me] + others).enumerated() {
            let away = len(c.pose.pos - eye), whole = n == 0 || away < 32 * max(1, spec.k), local = c.pose.pos - eye, along = abs(dot3(local, c.dir)), inside = n > 0 && eye.y < c.spec.tall && along < c.spec.box[1] + 1 && abs(dot3(local, V3(-c.dir.z, 0, c.dir.x))) < c.spec.box[2] + 1.2, seen = n == 0 || !inside && Game.sees(pl, c.pose.pos + V3(0, 4, 0), 9), nearby = len(c.pose.pos - S.pos) < 48
            for (i, p) in c.parts.enumerated() { let k = F.inst.count; F.inst.append(inst(c.now[i], c.was[i], f4(p.wheel >= 0 || p.arm >= 0 || p.jaw >= 0 ? p.at.d.xyz : V3(), p.wheel >= 0 ? 2 : 1)))
                for j in p.mesh.indices { let q = pack.head.mesh[p.mesh[j]], d = Draw(mesh: whole ? p.mesh[j] : p.far[j], mat: q.mat, dynamic: true, first: k, count: 1), f = Draw(mesh: p.far[j], mat: q.mat, dynamic: true, first: k, count: 1)
                    if seen { F.main.append(d); if away < 120 { F.mirror.append(n == 0 && zoomNow < 1.3 && wet > 0.1 ? d : f) } }
                    if nearby && pack.head.mats[q.mat].cast == 1 { F.keyCast.append(n == 0 ? d : f); if !(n == 0 && p.name == "body") { F.headCast.append(f) } } } } // its own bumper must not stand in its head lights
            flames += c.fire.draw(from: eye)
        }
        u.count.w = Int32(flames.count)
        // the world: only what the camera, or a shadow, can see
        for it in items {
            let k = kinds[it.kind], d = len(it.centre - eye)
            if Game.sees(pl, it.centre, it.radius) && !(k.name == "bike" && d > 220) { for m in (k.name.hasPrefix("art") && d > 70 ? k.far : k.mesh) { F.main.append(Draw(mesh: m, mat: pack.head.mesh[m].mat, dynamic: false, first: it.first, count: it.count)) } }
            let e = V2(it.centre.x - S.pos.x, it.centre.z - S.pos.z), q = (e * e).sum().squareRoot() - it.radius
            if q < 95 && !k.name.hasPrefix("camp") { let ahead = e.x * dir.x + e.y * dir.z + it.radius; for m in k.far where pack.head.mats[pack.head.mesh[m].mat].cast == 1 { let dr = Draw(mesh: m, mat: pack.head.mesh[m].mat, dynamic: false, first: it.first, count: it.count); if q < 60 || kd.y < 0.2 { F.keyCast.append(dr) }; if ahead > 0 { F.headCast.append(dr) } } }
            if q < 240 && (k.name == "man" || k.name == "temple" || k.name == "lamp" || k.name == "camp_front" || k.name.hasPrefix("art")) { for m in k.far { F.mirror.append(Draw(mesh: m, mat: pack.head.mesh[m].mat, dynamic: false, first: it.first, count: it.count)) } }
        }
        F.main.append(Draw(mesh: pack.head.mountains, mat: pack.head.mesh[pack.head.mountains].mat, dynamic: false, first: mount, count: 1))
        // lasers from the mask and the tower, and what they throw on the ground
        u.gl = F4((S.pos.x / 0.6).rounded() * 0.6, (S.pos.z / 0.6).rounded() * 0.6, 1 / 150, 1); let vis = max(night, show * 0.42); let t = time, bright: Float = 1.35
        for c in [me] + others where vis > 0.3 && c.spec.lasers == 1 { for i in 0..<44 {
            let s: Float = i % 2 == 1 ? 1 : -1, g: Float = i < 22 ? 0 : 1, n = (Float(i % 22) - 10.5) / 11, o = c.body.point(V3(g == 1 ? -6.1 : -0.45, g == 1 ? 6.7 : 7.2, s * 1.5))
            var a = n * 0.75 * (0.6 + 0.4 * sin(t * 0.5 + g * 2)) + sin(t * 0.37 + g) * 0.4, e = 0.16 + 0.10 * sin(t * 0.8 + g * 1.5 + n * 2.5), pw: Float = 1
            if show > 0 { let sc = Int(t / 4) % 4, q = t * 2.03; a = lerpf(a, sc == 0 ? n * 1.45 * sin(q * 0.5) : sc == 1 ? n * 1.2 + sin(q) * 0.5 : sc == 2 ? (n > 0 ? 1 : -1) * (0.25 + 0.9 * abs(sin(q * 0.5 + n))) : n * 1.5, show)
                let e2: Float = sc == 0 ? 0.22 + 0.16 * sin(n * 6 + q * 2) : sc == 1 ? 0.12 + 0.34 * abs(n) * (0.5 + 0.5 * sin(q)) : sc == 2 ? 0.5 + 0.4 * sin(q + n * 3) : 0.10 + 0.55 * (0.5 + 0.5 * sin(q * 1.5 + Float(i) * 0.6)); e = lerpf(e, e2, show)
                if sc == 1 && i % 3 == 0 { e = lerpf(e, -0.10 - 0.16 * (0.5 + 0.5 * sin(q * 0.7 + Float(i))), show) }; pw = 1 + show * (1.8 + 2.4 * beat); if sc == 3 { pw *= (i + Int(t * 8)) % 3 != 0 ? 0.25 : 1.7 } }
            let d = norm(c.root.dir(V3(sin(a) * cos(e), sin(e), s * cos(a) * cos(e)))), tint = (g == 0 ? V3(0.05, 1, 0.16) : V3(0.06, 0.22, 1)) * 0.5, down = d.y < -0.012, ln = down ? min(170, o.y / -d.y) : 170, hit: Float = down && ln < 169 ? 1 : 0, pp = vis * (1 + beat * 0.8) * pw
            F.beams.append(BeamU(o: f4(o, ln * (hit == 1 ? 1.35 : 1)), d: f4(d, 0.07 * (1 + show * 0.35)), col: f4(tint * (pp * 1.35 * bright * 1.35), 0), k: F4(2.4, 0.85, 0, 0))); F.glight.append(GBeam(o: f4(o, ln), d: f4(d, 0), c: f4(tint * (pp * 0.30), hit)))
        } }
        // the glow of the head lamps themselves, and beams over the city
        for c in [me] + others where nn > 0.05 { for h in c.spec.heads { let o = c.body.point(v3(h)); F.beams.append(BeamU(o: f4(o, 9), d: f4(norm(c.body.dir(V3(1, -0.05, 0))), 1.5), col: f4(V3(0.85, 0.92, 1) * (0.10 * nn), 0), k: F4(2.2, 0.4, 0, 0))) } }
        if night > 0.02 { let ck: [Float] = [2.35, 4.4, 7.2, 9.6, 2.7, 3.6, 5.6, 8.1, 9.1], cc = [hex(0x27e0a0), hex(0x19b8ff), hex(0xff3df0)]
            for i in 0..<9 { let s = i < 4, an = ck[i] / 12 * tau, o = V3(sin(an) * 440, s ? 2 : 8, -cos(an) * 440), fi = Float(i); for k in 0..<(s ? 1 : 4) { let fk = Float(k), a: Float = s ? t * 0.07 * (i % 2 == 1 ? 1 : -1) + fi * 2 : atan2(-o.z, -o.x) + sin(t * 0.4 + fi * 2.1) * 0.9 + (fk - 1.5) * 0.13 * sin(t * 0.9 + fi), e: Float = s ? 1.15 + 0.15 * sin(t * 0.11 + fi) : 0.10 + 0.09 * sin(t * 0.7 + fi + fk * 0.5)
                F.beams.append(BeamU(o: f4(o, s ? 900 : 700), d: F4(cos(a) * cos(e), sin(e), sin(a) * cos(e), s ? 26 : 0.9), col: f4((s ? V3(0.75, 0.85, 1) * 0.028 : cc[i % 3] * 0.30) * night, 0), k: F4(s ? 1.3 : 3, 0, 0, 0))) } } }
        let gn = F.glight.count; for c in [me] + others { let l = c.spec.wide * 0.40, q = c.pose, a = cos(q.h) * l, b = sin(q.h) * l, k = nn * c.spec.side[3] * (1 + beat * 0.55); F.glight.append(GBeam(o: F4(q.pos.x - a, min(3.2, c.spec.ty * 0.75), q.pos.z + b, 0), d: F4(q.pos.x + a, 0, q.pos.z - b, c.spec.box[2]), c: f4(V3(c.spec.side[0], c.spec.side[1], c.spec.side[2]) * k, 0))) }
        F.glCount = I4(Int32(gn), Int32(F.glight.count - gn), 0, 0)
        dust(dt, [me] + others, &F, wetness: wet); tracks(dt, [me] + others, &F)
        F.flames = flames.sorted { len($0.a.xyz - eye) > len($1.a.xyz - eye) }; u.trk = F4(S.pos.x, S.pos.z, 1 / 240, 1 / 4096)
        // the mirror: the same view, flipped through the ground
        var R = M4.id; R.b.y = -1; let half = M4(a: F4(0.5, 0, 0, 0), b: F4(0, -0.5, 0, 0), c: F4(0, 0, 1, 0), d: F4(0.5, 0.5, 0, 1)); u.mir = half * vpN; var m = u; m.vp = vpN * R; m.vpNow = m.vp; m.vpPrev = m.vp; m.ivp = m.vp.inverse; m.cam.y = -eye.y; m.jit.z = 1; m.size = F4(W / 2, Hh / 2, 2 / W, 2 / Hh)
        F.u = u; F.mir = m; wasVP = vpN; for c in cars { c.was = c.now }; first = false; return F
    }
    private func light(_ p: V3, _ L: [LightU]) -> V3 { var c = V3(); for l in L { let d = l.pos.xyz - p, d2 = dot3(d, d); if d2 > l.pos.w * l.pos.w { continue }; var k = 1 / (d2 + 4); if l.col.w == 1 { k *= ss(-dot3(norm(d), l.dir.xyz), l.dir.w, l.misc.x) } else if l.col.w == 2 { k *= 3 }; c += l.col.xyz * k }; return c * 0.5 }
    /// Dust off the tyres, rolling out from under the whole car, thrown up where the belly scrapes, and shaken loose by the bass.
    private func dust(_ dt: Float, _ list: [Vehicle], _ F: inout Frame, wetness: Float) {
        let dry = 1 - ss(wetness, 0.1, 0.5), kick = beat > 0.9 && !thumped; thumped = beat > 0.5
        for (n, car) in list.enumerated() where n == 0 || len(car.pose.pos - eye) < 80 {
            let sim = car.sim, S = car.pose, B = car.spec.box, sz = clampf(car.spec.k / 2.75, 0.42, 1), v = abs(sim.v) + abs(sim.slip) * 1.5, vel = V3(sim.vx, 0, sim.vz), c = cos(S.h), s = sin(S.h), few: Float = n == 0 ? 1 : 0.4
            func at(_ x: Float, _ z: Float) -> V3 { V3(S.pos.x + x * c + z * s, 0.1, S.pos.z - x * s + z * c) }
            func out(_ x: Float, _ z: Float) -> V3 { V3(x * c + z * s, 0, -x * s + z * c) }
            if v > 0.8 && dry > 0 {
                // plumes: every tyre lifts some, the last axle the most
                car.owed += dt * (4 + v * 1.5) * (0.5 + 0.5 * sim.load) * dry * few
                while car.owed > 1 { car.owed -= 1; let w = sim.wheels[Int(rnd.f() * (Float(sim.wheels.count) - 0.01))], front = w.front, p = at(w.pivot.x - 0.3 * sz, w.pivot.z)
                    emit(p + V3(rnd.pm(), 0.15, rnd.pm()) * (0.5 * sz), vel * (front ? 0.45 : 0.22) + out(0, w.pivot.z > 0 ? 1 : -1) * (front ? 0.9 * sz : 0.2) + V3(rnd.pm(), 0.5 + rnd.f() * 0.5, rnd.pm()) * sz, size: 0.8 * sz, grow: (front ? 1.7 + v * 0.10 : 2.6 + v * 0.28) * sz + rnd.f() * 1.5 * sz, life: (front ? 1.2 : 2.2) + rnd.f() * (front ? 0.9 : 1.8), op: (0.22 + 0.030 * min(v, 12)) * (front ? 0.8 : 1)) }
                // the skirt: low, wide and thin, along both sides and in front, carried most of the way with the car, so it seems to sit in its own dust
                car.haze += dt * min(9, 2.5 + v * 0.7) * dry * (n == 0 ? 1 : 0.45)
                while car.haze > 1 { car.haze -= 1; let side: Float = rnd.f() < 0.5 ? -1 : 1, e = rnd.f(), nose = rnd.f() < 0.18, x = nose ? B[0] + B[1] * 1.02 : B[0] + (e * 2 - 1) * B[1], z = nose ? (e * 2 - 1) * B[2] : side * (B[2] + 0.15)
                    emit(at(x, z), vel * (0.62 + rnd.f() * 0.2) + (nose ? out(0.8, z) : out(-0.2, side * (0.7 + rnd.f() * 0.8))) * sz + V3(0, 0.12, 0), size: 1.0 * sz, grow: (1.9 + rnd.f() * 1.3) * sz, life: 1.0 + rnd.f() * 0.9, op: 0.15 + 0.013 * min(v, 12)) }
            }
            // each kick of the drum lifts a little off the ground beside the speakers
            if kick && dry > 0 && car.spec.lasers + (car.spec.id == "robot-heart" ? 1 : 0) > 0 { for side: Float in [-1, 1] { for _ in 0..<(n == 0 ? 2 : 1) { emit(at(B[0] + (rnd.f() * 1.6 - 0.8) * B[1], side * (B[2] + 0.5)), vel * 0.7 + out(0, side * (1.6 + rnd.f())) + V3(0, 0.25, 0), size: 0.7, grow: 1.7 + rnd.f(), life: 0.9 + rnd.f() * 0.7, op: 0.17 * dry) } } }
            for i in 0..<4 where sim.corners[i].fresh { sim.corners[i].fresh = false; let c = sim.corners[i], k = clampf(c.sink * 0.5, 0.1, 1) * dry; if k > 0.05 { for _ in 0..<(2 + Int(k * 5 * few)) { let a = rnd.f() * 6.28, q = (0.8 + rnd.f() * 2) * k; emit(c.at + V3(0, 0.2, 0), vel * 0.35 + V3(cos(a) * q, 0.4 + rnd.f() * 1.2 * k, sin(a) * q), size: 0.6 * sz, grow: (2 + 2.5 * k) * sz, life: 1.2 + rnd.f() * 1.2, op: 0.3 + 0.4 * k) } } }
        }
        for i in puffs.indices where puffs[i].a < 1 {
            var p = puffs[i]; p.a += dt / p.life; let k = exp(-1.5 * dt); p.v.x = p.v.x * k + 0.35 * dt; p.v.y *= k; p.v.z = p.v.z * k + 0.12 * dt; p.p += p.v * dt; puffs[i] = p; let size = p.s + p.g * min(1, p.a).squareRoot()
            if p.a < 1 { F.puffs.append(PuffU(p: f4(V3(p.p.x, max(p.p.y, size * 0.16), p.p.z), size), q: F4(p.a, 0, p.o, p.seed), c: f4(light(p.p + V3(0, 0.4, 0), F.lights) + v3(pack.head.looks[look].ground) * 1.4, 0))) }
        }
        F.puffs.sort { len($0.p.xyz - eye) > len($1.p.xyz - eye) }
    }
    private func tracks(_ dt: Float, _ list: [Vehicle], _ F: inout Frame) {
        fade += dt; if fade > 0.5 { fade = 0; let y = Float(fadeAt) / 16, q = [(0, 0), (1, 0), (0, 1), (0, 1), (1, 0), (1, 1)]; for e in q { F.track.append(TrackV(p: F4(Float(e.0), y + Float(e.1) / 16, 0, 0), u: F4(0, 0, 0, -1))) }; fadeAt = (fadeAt + 1) % 16 }
        for car in list { for (n, y) in car.tyres.enumerated() { let sim = car.sim, wide = clampf(car.spec.k / 2.75, 0.55, 1)
            let w = car.root.point(V3(y.x, 0, y.z)); guard let l = car.last[n] else { car.last[n] = w; continue }
            let d = w - l, L = len(d); if L > 4 { car.last[n] = w; car.edge[n] = nil; continue }; if L < 0.14 { continue }
            let hw = wide * (0.24 * 0.53 / 0.45 + 0.05) * 1.75 * lerpf(0.75, 1, wet), nx = V2(-d.z / L * hw, d.x / L * hw), o = car.edge[n]?.0 ?? nx, v0 = car.edge[n]?.1 ?? 0, dp = min(1, 0.8 + abs(sim.slip) * 0.1)
            let A = V2(l.x, l.z), B = V2(w.x, w.z), q: [(V2, Float, Float)] = [(A + o, 1, v0), (A - o, -1, v0), (B + nx, 1, v0 + L), (B + nx, 1, v0 + L), (A - o, -1, v0), (B - nx, -1, v0 + L)]
            let c = (A + B) / 2 / 240, i0 = V2(c.x.rounded(.down), c.y.rounded(.down)); for ox in -1...1 { for oy in -1...1 { let sh = i0 + V2(Float(ox), Float(oy)); if q.contains(where: { let m = $0.0 / 240 - sh; return m.x > 0 && m.x < 1 && m.y > 0 && m.y < 1 }) { for e in q { let m = e.0 / 240 - sh; F.track.append(TrackV(p: F4(m.x, m.y, 0, 0), u: F4(e.1, e.2, 0, dp))) } } } }
            car.edge[n] = (nx, (v0 + L).truncatingRemainder(dividingBy: 200)); car.last[n] = w
        } }
    }
    static func planes(_ m: M4) -> [F4] { let t = m.transposed; return [t.d + t.a, t.d - t.a, t.d + t.b, t.d - t.b].map { $0 / len($0.xyz) } }
    static func sees(_ p: [F4], _ c: V3, _ r: Float) -> Bool { for q in p where dot3(q.xyz, c) + q.w < -r { return false }; return true }
    var whoomp: Float { car.fire.whoomp }
    var burning: Float { min(1, car.fire.lum / 6) }
}

/// The route of the two minute test: rings around the Man, between two rows of lamps, with nothing in the way.
extension Game {
    static let ring: Float = 117
    func startRing() { start(); company = .along; sim.place(x: Game.ring, z: 0, h: .pi / 2); var n = 0
        for (i, c) in cars.enumerated() where i != mine { let a = 0.19 + 0.09 * Float(n), r = Game.ring + [Float(-7), 7, 0][n % 3]; c.sim.place(x: cos(a) * r, z: -sin(a) * r, h: .pi / 2 + a); c.forget(); n += 1 } }
    func ringInput(_ t: Float) -> Input {
        let p = sim.b.pos, r = max(1, sqrt(p.x * p.x + p.z * p.z)), out = V2(p.x / r, p.z / r), k = clampf((Game.ring - r) * 0.06, -0.8, 0.8)
        let want = V2(out.y + out.x * k, -out.x + out.y * k), d = V2(cos(sim.b.h), -sin(sim.b.h)), err = atan2(d.x * want.y - d.y * want.x, d.x * want.x + d.y * want.y)
        var i = Input(); i.gas = 1; i.steer = clampf(err * 2.5 + sin(t * 0.8) * 0.12, -1, 1); i.fire = t.truncatingRemainder(dividingBy: 7) < 1.2; return i
    }
}
