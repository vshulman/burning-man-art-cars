#if canImport(CShared)
import CShared
#endif
import Foundation

/// The one file with every model, texture and placement. Written by Tools/pack.py.
final class Pack {
    struct Mesh: Decodable { let name: String; let mat, start, count: Int; let lo, hi: [Float] }
    struct Mat: Decodable { let name: String; let base, emis: [Float]; let rough, metal, ek, dust, ns: Float; let kind, c, n, orm, vcol, cast: Int }
    struct Part: Decodable { let name: String; let at: [Float]; let mesh, far: [Int] }
    struct Port: Decodable { let on: String; let p: [Float] }
    /// One car: its shape, how it drives, its lights. side: colour and strength of the glow it throws on the ground beside it.
    struct Car: Decodable { let id, name: String; let top, acc, grip, wb, hit, tall, k, ty, chase, fk, wide: Float; let lasers: Int; let box, under, side: [Float]; let parts: [Part]; let low, heads: [[Float]]; let ports: [Port]; let lights: [[Float]] }
    struct Kind: Decodable { let name: String; let mesh, far: [Int]; let n: Int; let data: [Int] }
    struct Points: Decodable { let n: Int; let data: [Int] }
    struct Env: Decodable { let k: Float; let tex: [Int] }
    struct Look: Decodable { let name: String; let night, exp, dusk: Float; let sun, sunCol, key, moon, ground, fog, glow, tint, bloom: [Float]; let env: Env; let sky: [Int] }
    struct Noise: Decodable { let size: Int; let mips: Int?; let data: [Int] }
    struct Flame: Decodable { let w, h, d: Int; let vol, occ: [Int]; let lum, top: [Float] }
    struct Tex: Decodable { let name: String; let size, block, mips: Int; let srgb: Bool; let data, sizes: [Int] }
    struct Music: Decodable { let bpm: Float; let beats, frames, rate: Int; let kicks: [Int]; let offset: Float }
    struct Head: Decodable { let cars: [Car]; let kinds: [Kind]; let mountains: Int; let lights, solid: [[Float]]; let points: Points; let looks: [Look]; let noise, curls: Noise; let flame: Flame; let mats: [Mat]; let mesh: [Mesh]; let vtx, idx: [Int]; let tex: [Tex]; let music: Music }
    let head: Head
    private let data: Data
    private let base: Int
    init(url: URL) throws {
        data = try Data(contentsOf: url, options: .alwaysMapped)
        let n = data.withUnsafeBytes { Int($0.loadUnaligned(as: UInt32.self)) }
        head = try JSONDecoder().decode(Head.self, from: data.subdata(in: 4..<(4 + n))); base = 4 + n
    }
    func bytes(_ r: [Int]) -> Data { data.subdata(in: (base + r[0])..<(base + r[0] + r[1])) }
    func floats(_ r: [Int]) -> [Float] { bytes(r).withUnsafeBytes { Array($0.bindMemory(to: Float.self)) } }
    func tex(_ name: String) -> Int { head.tex.firstIndex { $0.name == name }! }
}
func v3(_ a: [Float]) -> V3 { V3(a[0], a[1], a[2]) }

extension Pack.Mat {
    var u: MatU { MatU(base: F4(base[0], base[1], base[2], 1), emis: F4(emis[0], emis[1], emis[2], ek), p: F4(rough, metal, Float(kind), n >= 0 ? ns : 0), q: F4(dust, Float(vcol), c >= 0 ? 1 : 0, orm >= 0 ? 1 : 0)) }
}
