import Foundation

/// What the player asks for. Steer: -1 left, 1 right.
struct Input { var gas: Float = 0, steer: Float = 0, brake = false, fire = false }

/// What the body of the car just did, for vibration and sound.
struct Feel { var scrape: Float = 0, bump: Float = 0, hit: Float = 0, rumble: Float = 0 }

struct Pose { var pos = V3(), h: Float = 0, st: Float = 0, roll: Float = 0, pitch: Float = 0, y: Float = 0, bob: Float = 0, spin: [Float] = [], lift: [Float] = [] }

/// The web game's driving, number for number, but stepped 240 times a second whatever the frame rate,
/// so the bouncing feels the same when the phone is warm.
final class Sim {
    struct Wheel { let pivot: V3; let front: Bool }
    let wheels: [Wheel], low: [V3], solid: [V3]
    let top, acc, grip, wb, hit, tall, k: Float
    var others: [V3] = [] // the other cars: x, z, how close you may get
    var a = Pose(), b = Pose() // the last two steps
    var v: Float = 0, slip: Float = 0, vx: Float = 0, vz: Float = 0, rv: Float = 0, pv: Float = 0, vy: Float = 0, rat: Float = 0, load: Float = 0, rpm: Float = 0.1, yaw: Float = 0
    var dig: Float = 0, digAt = V3(), time: Float = 0, feel = Feel()
    /// Four corners of the body: how deep each is in the ground, and whether it just touched.
    struct Corner { var at = V3(), deep: Float = 0, sink: Float = 0, fresh = false }
    var corners = [Corner](repeating: Corner(), count: 4)
    private var rest: [Float] = [9, 9, 9, 9], off: Float, track: Float, left: Float = 0
    static let step: Float = 1 / 240

    init(_ p: Pack, _ c: Pack.Car) {
        top = c.top; acc = c.acc; grip = c.grip; wb = c.wb; hit = c.hit; tall = c.tall; k = c.k
        let w = c.parts.filter { $0.name.hasPrefix("wheel") }.map { Wheel(pivot: V3($0.at[12], $0.at[13], $0.at[14]), front: $0.name.hasPrefix("wheel_F")) }
        wheels = w; low = c.low.map(v3); solid = p.head.solid.map(v3)
        off = (w.first { $0.front }!.pivot.x + w.first { !$0.front }!.pivot.x) / 2; track = 2 * abs(w[0].pivot.z)
        a.spin = w.map { _ in 0 }; a.lift = a.spin
        for q in low { let i = (q.x > 0 ? 0 : 2) + (q.z > 0 ? 0 : 1); rest[i] = min(rest[i], q.y) }
        b = a
    }
    var moving: Bool { vx * vx + vz * vz > 0.3 }
    func place(x: Float, z: Float, h: Float) { a.pos = V3(x, 0, z); a.h = h; b = a; vx = 0; vz = 0; v = 0 }

    static func hash(_ i: Float, _ j: Float) -> Float { let q = sin(Double(i) * 127.1 + Double(j) * 311.7) * 43758.5453; return Float(q - q.rounded(.down)) }
    static func noise(_ x: Float, _ y: Float) -> Float {
        let i = x.rounded(.down), j = y.rounded(.down); var f = x - i, g = y - j; f = f * f * (3 - 2 * f); g = g * g * (3 - 2 * g)
        return lerpf(lerpf(hash(i, j), hash(i + 1, j), f), lerpf(hash(i, j + 1), hash(i + 1, j + 1), f), g)
    }
    /// The washboard and potholes of the playa, in metres.
    static func bump(_ x: Float, _ z: Float) -> Float {
        let r = noise(x * 0.021 + 7, z * 0.021), s = sin((x * 0.8 + z * 0.6) * 6.2 + noise(x * 0.2, z * 0.2) * 5) * 0.014 * ss(r, 0.5, 0.7)
        return ((noise(x * 0.95, z * 0.95) - 0.5) * 0.055 + (noise(x * 0.33 + 3, z * 0.33) - 0.5) * 0.13 + s) * (0.5 + 1.1 * ss(r, 0.3, 0.75))
    }
    func advance(_ dt: Float, _ inp: Input) {
        feel = Feel(); left += min(dt, 0.1)
        while left >= Sim.step { left -= Sim.step; a = b; one(Sim.step, inp) }
        feel.rumble = clampf(rat * 0.9 + abs(v) / top * 0.18, 0, 1)
    }
    /// The pose between the last two steps, for a picture that never judders.
    var pose: Pose {
        let k = left / Sim.step; var p = b
        p.pos = a.pos + (b.pos - a.pos) * k; p.h = lerpf(a.h, b.h, k); p.roll = lerpf(a.roll, b.roll, k); p.pitch = lerpf(a.pitch, b.pitch, k); p.y = lerpf(a.y, b.y, k)
        for i in p.spin.indices { p.spin[i] = lerpf(a.spin[i], b.spin[i], k); p.lift[i] = lerpf(a.lift[i], b.lift[i], k) }
        return p
    }
    private func one(_ dt: Float, _ inp: Input) {
        time += dt; var S = b
        let g = inp.gas, fx = cos(S.h), fz = -sin(S.h); var f = vx * fx + vz * fz, s = vx * -fz + vz * fx
        S.st += clampf(-inp.steer * (0.60 / (1 + abs(f) * 0.085)) - S.st, -dt * 1.9, dt * 1.9)
        let f0 = f, want: Float = g > 0 ? (f < -0.5 ? 9 : acc * (1 - pow(clampf(f / top, 0, 1), 1.6))) : g < 0 ? (f > 0.5 ? -9.5 : f > -5 ? -3 : 0) : 0
        f += want * abs(g) * dt; f -= f * 0.045 * dt * (1 + abs(f) * 0.03)
        if g == 0 { f -= (f < 0 ? -1 : 1) * min(abs(f), 1.1 * dt) }
        if inp.brake { f -= (f < 0 ? -1 : 1) * min(abs(f), 7 * dt) }
        let grip: Float = inp.brake ? 1.6 : lerpf(9, 3.6, clampf(abs(f) / 22, 0, 1)) * grip; s *= exp(-grip * dt)
        let yr = f / wb * tan(S.st) * (inp.brake && abs(f) > 4 ? 1.5 : 1); yaw = yr; S.h += yr * dt
        let nx = cos(S.h), nz = -sin(S.h), wx = fx * f - fz * s, wz = fz * f + fx * s; f = wx * nx + wz * nz; s = wx * -nz + wz * nx
        vx = nx * f - nz * s; vz = nz * f + nx * s; S.pos.x += vx * dt; S.pos.z += vz * dt
        for i in 0..<(solid.count + others.count) {
            let q = i < solid.count ? solid[i] : others[i - solid.count], dx = S.pos.x - q.x, dz = S.pos.z - q.y, m = q.z + hit; if abs(dx) > m || abs(dz) > m { continue }; let d = (dx * dx + dz * dz).squareRoot()
            if d < m && d > 0.001 { let ax = dx / d, az = dz / d; S.pos.x = q.x + ax * m; S.pos.z = q.y + az * m; let vn = vx * ax + vz * az; if vn < 0 { vx -= ax * vn * 1.35; vz -= az * vn * 1.35; pv += vn * 0.05; feel.hit = max(feel.hit, min(1, -vn / 5)) } }
        }
        let rr = (S.pos.x * S.pos.x + S.pos.z * S.pos.z).squareRoot(); var ck = atan2(S.pos.x, -S.pos.z) / .pi * 6; if ck < 0 { ck += 12 }
        let lim: Float = ck > 1.9 && ck < 10.1 ? 430 - 8 - hit : 910
        if rr > lim { let ax = S.pos.x / rr, az = S.pos.z / rr; S.pos.x = ax * lim; S.pos.z = az * lim; let vn = vx * ax + vz * az; if vn > 0 { vx -= ax * vn * 1.1; vz -= az * vn * 1.1 } }
        v = f; slip = s; let ax = (f - f0) / dt, ay = yr * f
        // each wheel reads the ground, and a tired old chassis bounces on top of it
        var hm: Float = 0, hf: Float = 0, hl: Float = 0; let cs = cos(S.h), sn = sin(S.h), n = Float(wheels.count)
        for (i, w) in wheels.enumerated() {
            let h = Sim.bump(S.pos.x + w.pivot.x * cs + w.pivot.z * sn, S.pos.z - w.pivot.x * sn + w.pivot.z * cs)
            S.lift[i] += (h - S.lift[i]) * min(1, dt * 30); S.spin[i] -= f * dt / w.pivot.y; hm += h
            if w.pivot.x > off { hf += h } else { hf -= h }; if w.pivot.z > 0 { hl += h }
        }
        hm /= n; let nw = n / 2; hf /= nw * wb; hl = (2 * hl / nw - 2 * hm) / 2 / track * 2
        let ks: Float = 46, kd: Float = 2.9, vy0 = vy
        rv += ((-ay * 0.0075) - hl * 1.15 - S.roll) * ks * dt - rv * kd * dt; S.roll += rv * dt
        pv += ((ax * 0.0075) + hf * 1.1 - S.pitch) * ks * dt - pv * kd * dt; S.pitch += pv * dt
        vy += (hm * 1.2 - S.y) * ks * 1.5 * dt - vy * kd * dt; let y1 = S.y + vy * dt; S.y = clampf(y1, -0.12, 0.14)
        if y1 != S.y { feel.bump = max(feel.bump, min(1, abs(vy) * 0.8)) }
        if vy0 < -0.12 && vy >= -0.12 { feel.bump = max(feel.bump, min(1, 0.15 + abs(rv) * 2 + abs(pv) * 3)) }
        rat = abs(vy) * 0.55 + abs(rv) * tall * 0.12; load = abs(g)
        let tp = abs(f) / top, gear: Float = tp < 0.16 ? 0.16 : tp < 0.36 ? 0.36 : tp < 0.62 ? 0.62 : 1
        rpm += (clampf(0.12 + (tp / gear) * 0.75 + (g > 0 ? 0.08 : 0), 0, 1) - rpm) * min(1, dt * 7)
        S.bob = sin(time * (41 + rpm * 60)) * 0.0009 * (k > 1.2 ? 1.6 : 1)
        // where the belly touches down
        let sp = sin(S.pitch), sr = sin(S.roll), by = S.y + S.bob; var ys: [Float] = [9, 9, 9, 9], at = [V3(), V3(), V3(), V3()]
        for q in low { let y = q.y + q.x * sp - q.z * sr + by, i = (q.x > 0 ? 0 : 2) + (q.z > 0 ? 0 : 1); if y < ys[i] { ys[i] = y; at[i] = q } }
        dig = max(0, -(ys.min()!))
        for i in 0..<4 {
            let deep = min(clampf(rest[i] * 0.32, 0, 0.07), rest[i] - 0.01) - ys[i], old = corners[i].deep, sink = (deep - max(0, old)) / dt
            corners[i].at = V3(S.pos.x + at[i].x * cs + at[i].z * sn, 0, S.pos.z - at[i].x * sn + at[i].z * cs); corners[i].deep = deep; corners[i].sink = sink
            if deep > 0 && abs(f) > 0.8 { if old <= 0 { corners[i].fresh = true; feel.scrape = max(feel.scrape, clampf(sink * 0.5 * min(1, 0.3 + abs(f) / 8) + abs(f) * 0.01, 0, 1)) } else { feel.scrape = max(feel.scrape, clampf(0.05 + deep * 1.3, 0, 1) * clampf((abs(f) - 0.8) / 8, 0, 1)) } }
        }
        b = S
    }
}
