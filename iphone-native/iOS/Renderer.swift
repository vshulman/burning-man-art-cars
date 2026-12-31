import Metal
import QuartzCore
import UIKit
#if !targetEnvironment(simulator)
import MetalFX
#endif

/// Draws a Frame. Every pass here has a twin in Tools/cloud/raster.cpp, which draws the same thing without a graphics chip.
final class Renderer {
    struct Stats { var gpu: Double = 0, w = 0, h = 0, outW = 0, outH = 0, tris = 0 }
    static let steps: [Float] = [0.36, 0.42, 0.5, 0.58, 0.67, 0.8, 1]

    let dev: MTLDevice, queue: MTLCommandQueue, pack: Pack, game: Game
    private var pipes: [String: MTLRenderPipelineState] = [:]
    private let zWrite, zSky, zShadow, zOff: MTLDepthStencilState
    private let vtx, idx, mats, statics, points: MTLBuffer
    private var tex: [MTLTexture] = [], sky: [MTLTexture] = [], env: [MTLTexture] = []
    private let noise, curls, flame, flameOcc, track, glight, keyMap, headMap, white, noDepth: MTLTexture
    private var ring: [MTLBuffer] = [], at = 0, slot = 0
    private let room = DispatchSemaphore(value: 3)
    private var color, motion, react, depth, mirror, mirrorZ, shafts, up: MTLTexture!, bloom: [MTLTexture] = []
    private var trackHeld: [TrackV] = [], trackAge = 0, trackMips = 0
    private var size = (0, 0), out = (0, 0), phase = 0, fresh = true
    #if !targetEnvironment(simulator)
    private var scaler: MTLFXTemporalScaler?
    #endif

    let canUpscale: Bool
    var upscale = true, scale: Float = 0.5
    private(set) var stats = Stats()
    private var gpuTime: Double = 0
    private let lock = NSLock()

    init(_ d: MTLDevice, _ p: Pack, _ g: Game) throws {
        dev = d; pack = p; game = g; queue = d.makeCommandQueue()!
        #if targetEnvironment(simulator)
        canUpscale = false
        #else
        canUpscale = MTLFXTemporalScalerDescriptor.supportsDevice(d)
        #endif
        func ds(_ c: MTLCompareFunction, _ w: Bool) -> MTLDepthStencilState { let q = MTLDepthStencilDescriptor(); q.depthCompareFunction = c; q.isDepthWriteEnabled = w; return d.makeDepthStencilState(descriptor: q)! }
        zWrite = ds(.greater, true); zSky = ds(.greaterEqual, false); zShadow = ds(.greater, true); zOff = ds(.always, false)
        func buf(_ x: Data) -> MTLBuffer { x.withUnsafeBytes { d.makeBuffer(bytes: $0.baseAddress!, length: $0.count, options: .storageModeShared)! } }
        vtx = buf(p.bytes(p.head.vtx)); idx = buf(p.bytes(p.head.idx))
        mats = d.makeBuffer(length: 256 * p.head.mats.count, options: .storageModeShared)!
        for (i, m) in p.head.mats.enumerated() { (mats.contents() + i * 256).storeBytes(of: m.u, as: MatU.self) }
        statics = g.statics.withUnsafeBytes { d.makeBuffer(bytes: $0.baseAddress!, length: $0.count, options: .storageModeShared)! }
        points = g.points.withUnsafeBytes { d.makeBuffer(bytes: $0.baseAddress!, length: $0.count, options: .storageModeShared)! }
        for _ in 0..<3 { ring.append(d.makeBuffer(length: 1 << 20, options: .storageModeShared)!) }

        func made(_ f: MTLPixelFormat, _ w: Int, _ h: Int, _ mips: Int = 1, _ use: MTLTextureUsage = .shaderRead, depth z: Int = 1, _ store: MTLStorageMode = .shared, _ name: String = "") -> MTLTexture {
            let t = MTLTextureDescriptor(); t.pixelFormat = f; t.width = w; t.height = h; t.mipmapLevelCount = mips; t.usage = use; t.storageMode = store
            if z > 1 { t.textureType = .type3D; t.depth = z }
            let r = d.makeTexture(descriptor: t)!; r.label = name; return r
        }
        for t in p.head.tex {
            let six = t.block == 6, m = made(six ? (t.srgb ? .astc_6x6_srgb : .astc_6x6_ldr) : (t.srgb ? .astc_5x5_srgb : .astc_5x5_ldr), t.size, t.size, t.sizes.count, .shaderRead, .shared, t.name)
            let b = p.bytes(t.data); b.withUnsafeBytes { q in var o = 0; for (l, n) in t.sizes.enumerated() { let s = max(1, t.size >> l); m.replace(region: MTLRegionMake2D(0, 0, s, s), mipmapLevel: l, withBytes: q.baseAddress! + o, bytesPerRow: (s + t.block - 1) / t.block * 16); o += n } }
            tex.append(m)
        }
        for l in p.head.looks {
            let s = made(.rgb9e5Float, 2048, 512); p.bytes(l.sky).withUnsafeBytes { s.replace(region: MTLRegionMake2D(0, 0, 2048, 512), mipmapLevel: 0, withBytes: $0.baseAddress!, bytesPerRow: 2048 * 4) }; sky.append(s)
            let e = made(.rgb9e5Float, 128, 64, 6); p.bytes(l.env.tex).withUnsafeBytes { q in var o = 0; for m in 0..<6 { let w = 128 >> m, h = 64 >> m; e.replace(region: MTLRegionMake2D(0, 0, w, h), mipmapLevel: m, withBytes: q.baseAddress! + o, bytesPerRow: w * 4); o += w * h * 4 } }; env.append(e)
        }
        noise = made(.r8Unorm, 256, 256, 9); p.bytes(p.head.noise.data).withUnsafeBytes { q in var o = 0; for m in 0..<9 { let w = 256 >> m; noise.replace(region: MTLRegionMake2D(0, 0, w, w), mipmapLevel: m, withBytes: q.baseAddress! + o, bytesPerRow: w); o += w * w } }
        curls = made(.rgba8Unorm, 48, 48, depth: 48); p.bytes(p.head.curls.data).withUnsafeBytes { curls.replace(region: MTLRegionMake3D(0, 0, 0, 48, 48, 48), mipmapLevel: 0, slice: 0, withBytes: $0.baseAddress!, bytesPerRow: 48 * 4, bytesPerImage: 48 * 48 * 4) }
        let F = p.head.flame, vol = try (p.bytes(F.vol) as NSData).decompressed(using: .zlib)
        flame = made(.r8Unorm, F.w, F.h, depth: F.d); flame.replace(region: MTLRegionMake3D(0, 0, 0, F.w, F.h, F.d), mipmapLevel: 0, slice: 0, withBytes: vol.bytes, bytesPerRow: F.w, bytesPerImage: F.w * F.h)
        let ow = F.w / 8, oh = F.h / 8, od = F.d / 8
        flameOcc = made(.r8Unorm, ow, oh, depth: od); p.bytes(F.occ).withUnsafeBytes { flameOcc.replace(region: MTLRegionMake3D(0, 0, 0, ow, oh, od), mipmapLevel: 0, slice: 0, withBytes: $0.baseAddress!, bytesPerRow: ow, bytesPerImage: ow * oh) }
        track = made(.r8Unorm, 4096, 4096, 13, [.shaderRead, .renderTarget], .private, "tracks"); glight = made(.rgba16Float, 256, 256, 4, [.shaderRead, .renderTarget], .private, "ground light")
        keyMap = made(.depth32Float, 2048, 2048, 1, [.shaderRead, .renderTarget], .private, "sun shadow"); headMap = made(.depth32Float, 1024, 1024, 1, [.shaderRead, .renderTarget], .private, "head shadow")
        white = made(.rgba8Unorm, 1, 1); var ones: UInt32 = 0xffffffff; white.replace(region: MTLRegionMake2D(0, 0, 1, 1), mipmapLevel: 0, withBytes: &ones, bytesPerRow: 4)
        noDepth = made(.depth32Float, 1, 1, 1, [.shaderRead, .renderTarget], .private)

        let lib = d.makeDefaultLibrary()!
        enum Mix { case none, add, over, alpha }
        func pipe(_ n: String, _ v: String, _ f: String?, _ c: [(MTLPixelFormat, Mix, MTLColorWriteMask)], z: Bool = false) throws {
            let q = MTLRenderPipelineDescriptor(); q.label = n; q.vertexFunction = lib.makeFunction(name: v)!; if let f { q.fragmentFunction = lib.makeFunction(name: f)! }; if z { q.depthAttachmentPixelFormat = .depth32Float }
            for (i, e) in c.enumerated() { let a = q.colorAttachments[i]!; a.pixelFormat = e.0; a.writeMask = e.2; if e.1 != .none { a.isBlendingEnabled = true; a.rgbBlendOperation = .add; a.alphaBlendOperation = .add
                a.sourceRGBBlendFactor = e.1 == .alpha ? .sourceAlpha : .one; a.sourceAlphaBlendFactor = .one; let k: MTLBlendFactor = e.1 == .add ? .one : .oneMinusSourceAlpha; a.destinationRGBBlendFactor = k; a.destinationAlphaBlendFactor = k } }
            pipes[n] = try d.makeRenderPipelineState(descriptor: q)
        }
        let H = MTLPixelFormat.rgba16Float, solid: [(MTLPixelFormat, Mix, MTLColorWriteMask)] = [(H, .none, .all), (.rg16Float, .none, .all), (.r8Unorm, .none, .all)], glass: [(MTLPixelFormat, Mix, MTLColorWriteMask)] = [(H, .over, .all), (.r8Unorm, .add, .all)]
        try pipe("mesh", "vs_mesh", "fs_mesh", solid, z: true); try pipe("ground", "vs_ground", "fs_ground", solid, z: true); try pipe("sky", "vs_full", "fs_sky", solid, z: true)
        try pipe("shadow", "vs_shadow", nil, [], z: true); try pipe("shafts", "vs_full", "fs_shafts", [(H, .none, .all)])
        try pipe("copy", "vs_full", "fs_copy", [(H, .over, .all), (.r8Unorm, .none, [])])
        for (n, v, f) in [("beam", "vs_beam", "fs_beam"), ("point", "vs_point", "fs_point"), ("puff", "vs_puff", "fs_puff"), ("flame", "vs_flame", "fs_flame")] { try pipe(n, v, f, glass) }
        try pipe("m_mesh", "vs_mesh", "fs_mesh", [(H, .none, .all)], z: true); try pipe("m_beam", "vs_beam", "fs_beam", [(H, .over, .all)], z: true); try pipe("m_flame", "vs_flame", "fs_flame", [(H, .over, .all)], z: true)
        try pipe("glight", "vs_full", "fs_glight", [(H, .none, .all)]); try pipe("track", "vs_track", "fs_track", [(.r8Unorm, .alpha, .all)])
        try pipe("down", "vs_full", "fs_down", [(H, .none, .all)]); try pipe("up", "vs_full", "fs_up", [(H, .add, .all)]); try pipe("final", "vs_full", "fs_final", [(H, .none, .all)])

        // empty track map, and a depth picture with nothing in it
        let cb = queue.makeCommandBuffer()!, a = MTLRenderPassDescriptor(); a.colorAttachments[0].texture = track; a.colorAttachments[0].loadAction = .clear; a.colorAttachments[0].storeAction = .store; a.colorAttachments[0].clearColor = MTLClearColor(red: 0.502, green: 0, blue: 0, alpha: 0)
        cb.makeRenderCommandEncoder(descriptor: a)!.endEncoding()
        let z = MTLRenderPassDescriptor(); z.depthAttachment.texture = noDepth; z.depthAttachment.loadAction = .clear; z.depthAttachment.clearDepth = 0; z.depthAttachment.storeAction = .store; cb.makeRenderCommandEncoder(descriptor: z)!.endEncoding()
        let b = cb.makeBlitCommandEncoder()!; b.generateMipmaps(for: track); b.endEncoding(); cb.commit()
    }

    var gpuMs: Double { lock.lock(); defer { lock.unlock() }; return gpuTime * 1000 }

    private func resize(_ o: (Int, Int)) {
        let k = scale, w = max(64, Int((Float(o.0) * k / 2).rounded()) * 2), h = max(64, Int((Float(o.1) * k / 2).rounded()) * 2)
        var want = upscale && canUpscale && k < 1
        #if targetEnvironment(simulator)
        want = false
        #else
        if size == (w, h) && out == o && want == (scaler != nil) { return }
        #endif
        if size == (w, h) && out == o && !want && color != nil { return }
        size = (w, h); out = o; fresh = true
        func t(_ f: MTLPixelFormat, _ w: Int, _ h: Int, _ n: String, _ mips: Int = 1, _ more: MTLTextureUsage = []) -> MTLTexture { let q = MTLTextureDescriptor(); q.pixelFormat = f; q.width = max(1, w); q.height = max(1, h); q.mipmapLevelCount = mips; q.storageMode = .private; q.usage = [.renderTarget, .shaderRead, more]; let r = dev.makeTexture(descriptor: q)!; r.label = n; return r }
        var use: MTLTextureUsage = [], outUse: MTLTextureUsage = []
        #if !targetEnvironment(simulator)
        scaler = nil
        if want {
            let q = MTLFXTemporalScalerDescriptor(); q.colorTextureFormat = .rgba16Float; q.depthTextureFormat = .depth32Float; q.motionTextureFormat = .rg16Float; q.outputTextureFormat = .rgba16Float
            q.inputWidth = w; q.inputHeight = h; q.outputWidth = o.0; q.outputHeight = o.1; q.isAutoExposureEnabled = false; q.isReactiveMaskTextureEnabled = true; q.reactiveMaskTextureFormat = .r8Unorm
            scaler = q.makeTemporalScaler(device: dev)
            if let s = scaler { use = [s.colorTextureUsage, s.depthTextureUsage, s.motionTextureUsage, s.reactiveTextureUsage]; outUse = s.outputTextureUsage; s.isDepthReversed = true; s.motionVectorScaleX = Float(w); s.motionVectorScaleY = Float(h) } else { want = false }
        }
        #endif
        color = t(.rgba16Float, w, h, "colour", 1, use); motion = t(.rg16Float, w, h, "motion", 1, use); react = t(.r8Unorm, w, h, "reactive", 1, use); depth = t(.depth32Float, w, h, "depth", 1, use.subtracting(.shaderWrite))
        let mw = w / 2, mh = h / 2; mirror = t(.rgba16Float, mw, mh, "mirror", Int(log2(Float(max(mw, mh)))) + 1); mirrorZ = t(.depth32Float, mw, mh, "mirror depth"); shafts = t(.rgba16Float, (w + 2) / 3, (h + 2) / 3, "shafts")
        up = want ? t(.rgba16Float, o.0, o.1, "upscaled", 1, outUse) : nil
        bloom = []; var bw = w / 2, bh = h / 2; for i in 0..<6 { bloom.append(t(.rgba16Float, bw, bh, "bloom \(i)")); bw = max(2, bw / 2); bh = max(2, bh / 2) }
    }

    private func put<T>(_ a: [T]) -> (MTLBuffer, Int) {
        let n = a.count * MemoryLayout<T>.stride; at = (at + 255) & ~255
        if at + max(n, 256) > ring[slot].length { ring[slot] = dev.makeBuffer(length: max(ring[slot].length * 2, n * 2), options: .storageModeShared)!; at = 0 }
        a.withUnsafeBytes { if n > 0 { (ring[slot].contents() + at).copyMemory(from: $0.baseAddress!, byteCount: n) } }; let r = (ring[slot], at); at += max(n, 256); return r
    }

    private func halton(_ i: Int, _ b: Int) -> Float { var f: Float = 1, r: Float = 0, k = i; while k > 0 { f /= Float(b); r += f * Float(k % b); k /= b }; return r }

    /// One frame. target: the screen's picture (or any rgba16Float one).
    func draw(_ dt: Float, _ input: Input, to target: MTLTexture, present: MTLDrawable?, wait: Bool = false) {
        room.wait(); slot = (slot + 1) % 3; at = 0; resize((target.width, target.height)); let (w, h) = size
        var useScaler = false
        #if !targetEnvironment(simulator)
        useScaler = scaler != nil
        #endif
        let n = max(8, Int(8 / (scale * scale))); phase = (phase + 1) % n
        let jit = useScaler ? V2(halton(phase + 1, 2) - 0.5, halton(phase + 1, 3) - 0.5) : V2()
        var F = game.tick(dt, input, render: size, jitter: jit); F.u.jit.y = useScaler ? log2(scale) - 0.5 : -0.3; F.mir.jit.y = 0.5
        let cb = queue.makeCommandBuffer()!, look = game.look
        let fu = put([F.u]), mu = put([F.mir]), lights = put(F.lights + [LightU](repeating: LightU(), count: max(0, Int(MAXL) - F.lights.count))), inst = put(F.inst), beams = put(F.beams), puffs = put(F.puffs), flames = put(F.flames), gb = put(F.glight), gc = put([F.glCount]), keyM = put([F.u.keyM]), headM = put([F.u.headM])
        let stride = MemoryLayout<Inst>.stride; var tris = 0

        func pass(_ name: String, _ c: [(MTLTexture, MTLLoadAction)], z: (MTLTexture, MTLLoadAction)? = nil, _ body: (MTLRenderCommandEncoder) -> Void) {
            let p = MTLRenderPassDescriptor(); for (i, e) in c.enumerated() { p.colorAttachments[i].texture = e.0; p.colorAttachments[i].loadAction = e.1; p.colorAttachments[i].storeAction = .store; p.colorAttachments[i].clearColor = MTLClearColor(red: 0, green: 0, blue: 0, alpha: 0) }
            if let z { p.depthAttachment.texture = z.0; p.depthAttachment.loadAction = z.1; p.depthAttachment.clearDepth = 0; p.depthAttachment.storeAction = z.0 === mirrorZ ? .dontCare : .store }
            let e = cb.makeRenderCommandEncoder(descriptor: p)!; e.label = name; body(e); e.endEncoding()
        }
        func meshes(_ e: MTLRenderCommandEncoder, _ list: [Draw], textured: Bool) {
            e.setVertexBuffer(vtx, offset: 0, index: 0); var m = -1
            for d in list { let q = pack.head.mesh[d.mesh]
                if textured && d.mat != m { m = d.mat; let k = pack.head.mats[m]; e.setFragmentBuffer(mats, offset: m * 256, index: 2); e.setFragmentTexture(k.c < 0 ? white : tex[k.c], index: 0); e.setFragmentTexture(k.n < 0 ? white : tex[k.n], index: 1); e.setFragmentTexture(k.orm < 0 ? white : tex[k.orm], index: 2) }
                e.setVertexBuffer(d.dynamic ? inst.0 : statics, offset: (d.dynamic ? inst.1 : 0) + d.first * stride, index: 1); e.drawIndexedPrimitives(type: .triangle, indexCount: q.count, indexType: .uint32, indexBuffer: idx, indexBufferOffset: q.start * 4, instanceCount: d.count); tris += q.count / 3 * d.count }
        }
        func common(_ e: MTLRenderCommandEncoder, _ u: (MTLBuffer, Int)) { e.setVertexBuffer(u.0, offset: u.1, index: 2); e.setFragmentBuffer(u.0, offset: u.1, index: 0); e.setFragmentBuffer(lights.0, offset: lights.1, index: 1) }
        func sceneTex(_ e: MTLRenderCommandEncoder) { e.setFragmentTexture(sky[look], index: 3); e.setFragmentTexture(env[look], index: 4); e.setFragmentTexture(noise, index: 5); e.setFragmentTexture(keyMap, index: 6); e.setFragmentTexture(headMap, index: 7); e.setFragmentTexture(glight, index: 8) }
        func full(_ e: MTLRenderCommandEncoder) { e.drawPrimitives(type: .triangle, vertexStart: 0, vertexCount: 3) }
        func many(_ e: MTLRenderCommandEncoder, _ p: String, _ b: (MTLBuffer, Int), _ n: Int, _ v: Int = 6) { if n == 0 { return }; e.setRenderPipelineState(pipes[p]!); e.setVertexBuffer(b.0, offset: b.1, index: 0); e.drawPrimitives(type: .triangle, vertexStart: 0, vertexCount: v, instanceCount: n) }

        // tyre tracks: the wheels' new marks go in a few at a time, since the map is large
        trackHeld += F.track; trackAge += 1; trackMips += 1
        if trackAge >= 5 && !trackHeld.isEmpty { trackAge = 0; let t = put(trackHeld), c = trackHeld.count; trackHeld.removeAll(keepingCapacity: true); pass("tracks", [(track, .load)]) { e in e.setRenderPipelineState(pipes["track"]!); e.setVertexBuffer(t.0, offset: t.1, index: 0); e.drawPrimitives(type: .triangle, vertexStart: 0, vertexCount: c) }
            if trackMips > 25 { trackMips = 0; let b = cb.makeBlitCommandEncoder()!; b.generateMipmaps(for: track); b.endEncoding() } }
        pass("ground light", [(glight, .dontCare)]) { e in e.setRenderPipelineState(pipes["glight"]!); e.setFragmentBuffer(fu.0, offset: fu.1, index: 0); e.setFragmentBuffer(gb.0, offset: gb.1, index: 1); e.setFragmentBuffer(gc.0, offset: gc.1, index: 2); full(e) }
        for (m, list, u) in [(keyMap, F.keyCast, keyM), (headMap, F.headCast, headM)] { pass("shadow", [], z: (m, .clear)) { e in e.setRenderPipelineState(pipes["shadow"]!); e.setDepthStencilState(zShadow); e.setVertexBuffer(u.0, offset: u.1, index: 2); meshes(e, list, textured: false) } }
        pass("mirror", [(mirror, .clear)], z: (mirrorZ, .clear)) { e in
            common(e, mu); sceneTex(e); e.setRenderPipelineState(pipes["m_mesh"]!); e.setDepthStencilState(zWrite); meshes(e, F.mirror, textured: true)
            e.setDepthStencilState(zSky); e.setFragmentTexture(noDepth, index: 0); e.setFragmentTexture(noise, index: 1); many(e, "m_beam", beams, F.beams.count)
            e.setFragmentTexture(flame, index: 1); e.setFragmentTexture(flameOcc, index: 2); e.setFragmentTexture(curls, index: 3); many(e, "m_flame", flames, F.flames.count, 36) }
        do { let b = cb.makeBlitCommandEncoder()!; b.generateMipmaps(for: mirror); b.generateMipmaps(for: glight); b.endEncoding() }
        pass("scene", [(color, .dontCare), (motion, .dontCare), (react, .dontCare)], z: (depth, .clear)) { e in
            common(e, fu); sceneTex(e); e.setDepthStencilState(zWrite); e.setRenderPipelineState(pipes["mesh"]!); meshes(e, F.main, textured: true)
            e.setRenderPipelineState(pipes["ground"]!); e.setFragmentTexture(tex[pack.tex("playa_c")], index: 0); e.setFragmentTexture(tex[pack.tex("playa_n")], index: 1); e.setFragmentTexture(track, index: 2); e.setFragmentTexture(mirror, index: 9); e.drawPrimitives(type: .triangle, vertexStart: 0, vertexCount: 6)
            e.setDepthStencilState(zSky); e.setRenderPipelineState(pipes["sky"]!); full(e) }
        pass("shafts", [(shafts, .dontCare)]) { e in e.setRenderPipelineState(pipes["shafts"]!); common(e, fu); e.setFragmentTexture(depth, index: 0); e.setFragmentTexture(headMap, index: 1); e.setFragmentTexture(noise, index: 2); full(e) }
        pass("glow, dust, fire", [(color, .load), (react, .load)]) { e in
            common(e, fu); e.setRenderPipelineState(pipes["copy"]!); e.setFragmentTexture(shafts, index: 0); full(e)
            e.setVertexTexture(depth, index: 0); e.setFragmentTexture(depth, index: 0); many(e, "point", (points, 0), game.points.count)
            e.setFragmentTexture(noise, index: 1); many(e, "beam", beams, F.beams.count)
            e.setFragmentTexture(sky[look], index: 1); e.setFragmentTexture(curls, index: 2); e.setFragmentTexture(glight, index: 3); many(e, "puff", puffs, F.puffs.count)
            e.setFragmentTexture(flame, index: 1); e.setFragmentTexture(flameOcc, index: 2); e.setFragmentTexture(curls, index: 3); many(e, "flame", flames, F.flames.count, 36) }
        var pic: MTLTexture = color
        #if !targetEnvironment(simulator)
        if let s = scaler { s.colorTexture = color; s.depthTexture = depth; s.motionTexture = motion; s.reactiveMaskTexture = react; s.outputTexture = up; s.jitterOffsetX = jit.x; s.jitterOffsetY = jit.y; s.reset = fresh; s.encode(commandBuffer: cb); pic = up }
        #endif
        fresh = false
        for i in 0..<6 { let src = i == 0 ? pic : bloom[i - 1], p = put([PostU(a: F4(1 / Float(src.width), 1 / Float(src.height), i == 0 ? F.u.tint.w : 0, 0), b: F4(0, 0, 0, 0))]); pass("bloom down", [(bloom[i], .dontCare)]) { e in e.setRenderPipelineState(pipes["down"]!); e.setFragmentBuffer(p.0, offset: p.1, index: 0); e.setFragmentTexture(src, index: 0); full(e) } }
        for i in stride_(5, 0) { let src = bloom[i], p = put([PostU(a: F4(1 / Float(src.width), 1 / Float(src.height), 0, 1), b: F4(0, 0, 0, 0))]); pass("bloom up", [(bloom[i - 1], .load)]) { e in e.setRenderPipelineState(pipes["up"]!); e.setFragmentBuffer(p.0, offset: p.1, index: 0); e.setFragmentTexture(src, index: 0); full(e) } }
        pass("final", [(target, .dontCare)]) { e in e.setRenderPipelineState(pipes["final"]!); common(e, fu); e.setFragmentTexture(pic, index: 0); e.setFragmentTexture(bloom[0], index: 1); full(e) }
        if let present { cb.present(present) }
        cb.addCompletedHandler { [weak self] c in guard let me = self else { return }; let t = c.gpuEndTime - c.gpuStartTime; me.lock.lock(); me.gpuTime = me.gpuTime == 0 ? t : me.gpuTime + (t - me.gpuTime) * 0.08; me.lock.unlock(); me.room.signal(); if let e = c.error { print("GPU error", e) } }
        cb.commit(); if wait { cb.waitUntilCompleted() }
        stats = Stats(gpu: gpuMs, w: w, h: h, outW: out.0, outH: out.1, tris: tris)
    }
    private func stride_(_ a: Int, _ b: Int) -> StrideTo<Int> { stride(from: a, to: b, by: -1) }
}
