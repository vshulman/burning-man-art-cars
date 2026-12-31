import Foundation
#if canImport(CShared)
import CShared
#endif

typealias V2 = SIMD2<Float>
typealias V3 = SIMD3<Float>

@inline(__always) func clampf(_ x: Float, _ a: Float, _ b: Float) -> Float { min(b, max(a, x)) }
@inline(__always) func lerpf(_ a: Float, _ b: Float, _ t: Float) -> Float { a + (b - a) * t }
@inline(__always) func ss(_ x: Float, _ a: Float, _ b: Float) -> Float { let t = clampf((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t) }
@inline(__always) func dot3(_ a: V3, _ b: V3) -> Float { (a * b).sum() }
@inline(__always) func len(_ a: V3) -> Float { dot3(a, a).squareRoot() }
@inline(__always) func norm(_ a: V3) -> V3 { a / max(len(a), 1e-9) }
@inline(__always) func crossv(_ a: V3, _ b: V3) -> V3 { V3(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x) }
@inline(__always) func f4(_ v: V3, _ w: Float) -> F4 { F4(v.x, v.y, v.z, w) }
extension SIMD4 where Scalar == Float { var xyz: V3 { V3(x, y, z) } }

extension M4 {
    static let id = M4(a: F4(1, 0, 0, 0), b: F4(0, 1, 0, 0), c: F4(0, 0, 1, 0), d: F4(0, 0, 0, 1))
    @inline(__always) static func * (m: M4, v: F4) -> F4 { m.a * v.x + m.b * v.y + m.c * v.z + m.d * v.w }
    static func * (m: M4, n: M4) -> M4 { M4(a: m * n.a, b: m * n.b, c: m * n.c, d: m * n.d) }
    func point(_ p: V3) -> V3 { (self * f4(p, 1)).xyz }
    func dir(_ p: V3) -> V3 { (self * f4(p, 0)).xyz }
    static func move(_ p: V3) -> M4 { M4(a: id.a, b: id.b, c: id.c, d: f4(p, 1)) }
    static func rotY(_ t: Float) -> M4 { let c = cos(t), s = sin(t); return M4(a: F4(c, 0, -s, 0), b: F4(0, 1, 0, 0), c: F4(s, 0, c, 0), d: F4(0, 0, 0, 1)) }
    static func rotX(_ t: Float) -> M4 { let c = cos(t), s = sin(t); return M4(a: F4(1, 0, 0, 0), b: F4(0, c, s, 0), c: F4(0, -s, c, 0), d: F4(0, 0, 0, 1)) }
    static func rotZ(_ t: Float) -> M4 { let c = cos(t), s = sin(t); return M4(a: F4(c, s, 0, 0), b: F4(-s, c, 0, 0), c: F4(0, 0, 1, 0), d: F4(0, 0, 0, 1)) }
    static func scale(_ s: Float) -> M4 { M4(a: F4(s, 0, 0, 0), b: F4(0, s, 0, 0), c: F4(0, 0, s, 0), d: F4(0, 0, 0, 1)) }
    /// Depth runs from 1 at the near plane to 0 at infinity, which keeps far mountains from flickering.
    static func perspective(fovY: Float, aspect: Float, near: Float) -> M4 { let y = 1 / tan(fovY / 2); return M4(a: F4(y / aspect, 0, 0, 0), b: F4(0, y, 0, 0), c: F4(0, 0, 0, -1), d: F4(0, 0, near, 0)) }
    static func ortho(_ w: Float, _ h: Float, near: Float, far: Float) -> M4 { M4(a: F4(1 / w, 0, 0, 0), b: F4(0, 1 / h, 0, 0), c: F4(0, 0, 1 / (far - near), 0), d: F4(0, 0, far / (far - near), 1)) }
    static func look(_ eye: V3, _ at: V3, roll: Float = 0) -> M4 {
        let f = norm(at - eye); var r = norm(crossv(f, V3(0, 1, 0))), u = crossv(r, f)
        if roll != 0 { let c = cos(roll), s = sin(roll), r2 = r * c + u * s; u = u * c - r * s; r = r2 }
        return M4(a: F4(r.x, u.x, -f.x, 0), b: F4(r.y, u.y, -f.y, 0), c: F4(r.z, u.z, -f.z, 0), d: F4(-dot3(r, eye), -dot3(u, eye), dot3(f, eye), 1))
    }
    var transposed: M4 { M4(a: F4(a.x, b.x, c.x, d.x), b: F4(a.y, b.y, c.y, d.y), c: F4(a.z, b.z, c.z, d.z), d: F4(a.w, b.w, c.w, d.w)) }
    var inverse: M4 {
        let m = [a, b, c, d]; var x = (0..<4).map { i in (0..<8).map { j in j < 4 ? Double(m[j][i]) : (j - 4 == i ? 1.0 : 0.0) } }
        for i in 0..<4 {
            var p = i; for r in i..<4 where abs(x[r][i]) > abs(x[p][i]) { p = r }
            x.swapAt(i, p); let q = x[i][i]; if q == 0 { return .id }
            for j in 0..<8 { x[i][j] /= q }
            for r in 0..<4 where r != i { let k = x[r][i]; if k != 0 { for j in 0..<8 { x[r][j] -= k * x[i][j] } } }
        }
        func col(_ j: Int) -> F4 { F4(Float(x[0][j]), Float(x[1][j]), Float(x[2][j]), Float(x[3][j])) }
        return M4(a: col(4), b: col(5), c: col(6), d: col(7))
    }
}
func inst(_ m: M4, _ p: M4, _ col: F4) -> Inst { let a = m.transposed, b = p.transposed; return Inst(m0: a.a, m1: a.b, m2: a.c, p0: b.a, p1: b.b, p2: b.c, col: col) }

/// A small repeatable random source, so test pictures come out the same every time.
struct Rand { var s: UInt64 = 0x9E3779B97F4A7C15
    mutating func f() -> Float { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return Float(s >> 40) / Float(1 << 24) }
    mutating func pm() -> Float { f() - 0.5 }
}
func hex(_ h: Int) -> V3 { // sRGB to linear
    func c(_ s: Int) -> Float { let v = Float(h >> s & 255) / 255; return v <= 0.04045 ? v / 12.92 : pow((v + 0.055) / 1.055, 2.4) }
    return V3(c(16), c(8), c(0))
}
