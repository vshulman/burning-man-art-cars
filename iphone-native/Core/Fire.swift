import Foundation
#if canImport(CShared)
import CShared
#endif

/// The eight burners on the Mayan Warrior's back. A direct copy of how the web game opens, bends and shuts them.
struct Fire {
    struct F { var id = 0, a: Float = 0, off: Float = -1, seed: Float = 0, c: Float = 1, s: Float = 0, l = V2(), sp: Float = 1, sz: Float = 1, live = false, p = V3(), size: Float = 1, t = V2(), v = V2(), frame: Float = 0, lum: Float = 0, h: Float = 0 }
    struct Valve { var open: Float = 0, shut: Float = 0, w = false }
    var list: [F] = [], valve = [Valve](repeating: Valve(), count: 9), rnd = Rand(), lum: Float = 0, at = V3(), whoomp: Float = 0
    static let H: Float = 5.183
    var scale: Float = 1.2

    mutating func tick(_ dt: Float, on: Bool, ports: [V3], car: V3, vel: V2, wind: V2, lumT: [Float], topT: [Float]) {
        whoomp = 0
        for j in ports.indices {
            var z = valve[j]
            if on && z.open <= 0 { z.shut -= dt; if z.shut <= 0 { z.open = 0.55 + rnd.f() * 1.3; z.shut = 0.12 + rnd.f() * 0.6; if !z.w { z.w = true; z.open = 0; z.shut = rnd.f() * 0.3 } } }
            if !on { z.w = false; z.shut = 0; if z.open > 0.35 { z.open = 0.35 } }
            if z.open > 0 {
                z.open -= dt; let p = ports[j]; var d = V2(p.x - car.x, p.z - car.z); let l = max((d * d).sum().squareRoot(), 1e-3); d *= min(0.16, l * 0.1) / l
                var i = list.firstIndex { $0.id == j && $0.off < 0 }
                if i == nil { let r = rnd.f() * 6.283; list.append(F(id: j, seed: rnd.f() * 7, c: cos(r), s: sin(r), l: d, sp: 0.92 + rnd.f() * 0.16, sz: 0.88 + rnd.f() * 0.24)); i = list.count - 1; whoomp += 0.5 }
                list[i!].live = true; list[i!].p = p; list[i!].size = 0.98 * scale * list[i!].sz; list[i!].t = d; list[i!].v = vel
            }
            valve[j] = z
        }
        let k = 1 - exp(-dt * 5); lum = 0; at = V3()
        for i in list.indices {
            var p = list[i]; let w = p.sp / max(0.3, p.size).squareRoot(); p.a += dt * w; if !p.live && p.off < 0 { p.off = 0 }
            if p.off >= 0 { p.off += dt * w; let d = exp(-p.off * 2); p.p.x += p.v.x * dt * d; p.p.z += p.v.y * dt * d }; p.live = false
            p.l += (p.t + (wind - p.v) * (0.045 / p.size.squareRoot()) - p.l) * k
            var f = p.a * 30; if f >= 80 { f = 40 + (f - 40).truncatingRemainder(dividingBy: 40) }; p.frame = f; let n = min(79, Int(f))
            p.lum = lumT[n] * p.size * p.size * (p.off < 0 ? 1 : max(0, 1 - p.off * 1.35)); p.h = min(1, max(topT[n], topT[min(79, n + 1)]) + 0.05)
            lum += p.lum; at += (p.p + V3(p.l.x * 2 * p.size, p.h * 0.5 * Fire.H * p.size, p.l.y * 2 * p.size)) * p.lum; list[i] = p
        }
        list.removeAll { $0.off >= 0.85 }; if lum > 0 { at /= lum }
    }
    func draw(from cam: V3) -> [FlameU] {
        list.sorted { len($0.p - cam) > len($1.p - cam) }.map { FlameU(a: f4($0.p, $0.size), b: F4($0.frame, $0.off, $0.seed, max(0.12, $0.h) * Fire.H), c: F4($0.l.x, $0.l.y, $0.c, $0.s)) }
    }
}
