import UIKit
import Metal
import GameController

@main final class App: UIResponder, UIApplicationDelegate {
    var window: UIWindow?
    func application(_ a: UIApplication, didFinishLaunchingWithOptions o: [UIApplication.LaunchOptionsKey: Any]?) -> Bool { window = UIWindow(frame: UIScreen.main.bounds); window!.rootViewController = Drive(); window!.makeKeyAndVisible(); a.isIdleTimerDisabled = true; return true }
}
final class MetalView: UIView { override class var layerClass: AnyClass { CAMetalLayer.self }; var metal: CAMetalLayer { layer as! CAMetalLayer } }

/// The screen: runs the game, reads fingers, plays sound and vibration.
final class Drive: UIViewController, CAMetalDisplayLinkDelegate {
    private var game: Game!, ren: Renderer!, sound: Sound!, buzz: Buzz!, link: CAMetalDisplayLink?, hud: HUD!
    private let args = ProcessInfo.processInfo.environment, wait = UILabel()
    private var last: CFTimeInterval = 0, frames = 0, since: CFTimeInterval = 0, fps: Double = 0, kickNo = -1, demoBeat: Float = 0
    var target: Float = 60 { didSet { pace() } }
    var auto = true, hdr = true, scaleAt = 2
    private var checked: CFTimeInterval = 0, test: Test?
    override var prefersStatusBarHidden: Bool { true }
    override var prefersHomeIndicatorAutoHidden: Bool { true }
    override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { .all }
    override func loadView() { view = MetalView(); view.isMultipleTouchEnabled = true; view.backgroundColor = .black }
    private var layer: CAMetalLayer { (view as! MetalView).metal }

    override func viewDidLoad() {
        super.viewDidLoad(); wait.text = "Loading the playa…"; wait.textColor = UIColor(white: 0.8, alpha: 1); wait.font = .systemFont(ofSize: 17, weight: .medium); wait.textAlignment = .center; wait.frame = view.bounds; wait.autoresizingMask = [.flexibleWidth, .flexibleHeight]; view.addSubview(wait)
        guard let dev = MTLCreateSystemDefaultDevice() else { wait.text = "This device can't run it."; return }
        layer.device = dev; layer.pixelFormat = .rgba16Float; layer.colorspace = CGColorSpace(name: CGColorSpace.extendedSRGB); layer.framebufferOnly = true; layer.wantsExtendedDynamicRangeContent = true; layer.maximumDrawableCount = 3
        DispatchQueue.global(qos: .userInitiated).async { [self] in
            do {
                let p = try Pack(url: Bundle.main.url(forResource: "scene", withExtension: "pack")!), g = Game(p), r = try Renderer(dev, p, g)
                DispatchQueue.main.async { self.ready(p, g, r) }
            } catch { DispatchQueue.main.async { self.wait.numberOfLines = 0; self.wait.text = "It didn't start:\n\(error)" } }
        }
        let n = NotificationCenter.default
        n.addObserver(forName: UIApplication.willResignActiveNotification, object: nil, queue: .main) { [weak self] _ in self?.link?.isPaused = true; self?.sound?.pause() }
        n.addObserver(forName: UIApplication.didBecomeActiveNotification, object: nil, queue: .main) { [weak self] _ in self?.last = 0; self?.link?.isPaused = false; self?.sound?.resume(); self?.buzz?.start() }
    }
    private func ready(_ p: Pack, _ g: Game, _ r: Renderer) {
        game = g; ren = r; sound = Sound(p); buzz = Buzz(); wait.removeFromSuperview()
        hud = HUD(frame: view.bounds); hud.autoresizingMask = [.flexibleWidth, .flexibleHeight]; hud.drive = self; view.addSubview(hud); hud.build(game: g, ren: r, sound: sound, buzz: buzz)
        if let v = args["CAR"] { g.pick(Int(v)!); g.start() }; if let v = args["ZOOM"] { g.zoom = Float(v)! }; if let v = args["OTHERS"] { g.company = Game.Company(rawValue: Int(v)!)! }; if let v = args["LOOK"] { g.look = Int(v)! }; if args["WET"] != nil { g.wetTo = 1; g.wet = 1 }; if let v = args["VIEW"] { g.view = Game.View(rawValue: Int(v)!)! }; if args["SHOW"] != nil { g.showOn = true }; if args["HIDE"] != nil { hud.isHidden = true }
        ren.scale = Renderer.steps[scaleAt]; if args["QUIET"] == nil { sound.start() }; if args["TEST"] != nil { startTest() }
        let l = CAMetalDisplayLink(metalLayer: layer); l.delegate = self; l.preferredFrameLatency = 2; link = l; pace(); l.add(to: .main, forMode: .common); since = CACurrentMediaTime()
    }
    private func pace() { link?.preferredFrameRateRange = CAFrameRateRange(minimum: min(30, target), maximum: target, preferred: target) }
    override func viewDidLayoutSubviews() { super.viewDidLayoutSubviews(); let s = view.window?.screen.nativeScale ?? UIScreen.main.nativeScale; layer.contentsScale = s; layer.drawableSize = CGSize(width: view.bounds.width * s, height: view.bounds.height * s) }

    func metalDisplayLink(_ l: CAMetalDisplayLink, needsUpdate u: CAMetalDisplayLink.Update) {
        let t = u.targetPresentationTimestamp, dt = last == 0 ? 1 / 60 : min(0.1, max(0.001, t - last)); last = t
        var inp = hud.input; pad(&inp); let now = CACurrentMediaTime()
        if test != nil { inp = test!.drive(now) } else if args["AUTO"] != nil { inp = Test.steer(now) }
        // the beat: light and lasers move with the kick you hear
        if let k = sound.kick() { game.beat = exp(-k.0 * 6) * 1.15; if k.1 != kickNo { kickNo = k.1; if k.0 < 0.12 && game.showOn && hud.kickBuzz { buzz.thump(0.55, 0.05) } } } else { demoBeat += Float(dt); game.beat = exp(-demoBeat.truncatingRemainder(dividingBy: 60 / 118) * 6) * 1.15 }
        let room = Float(view.window?.screen.currentEDRHeadroom ?? 1); game.headroom = hdr ? max(1, room) : 1
        ren.draw(Float(dt), inp, to: u.drawable.texture, present: u.drawable)
        let f = game.sim.feel; buzz.feel(f, fire: game.burning, now: now)
        let m = sound.mix, v = abs(game.sim.v) / max(13, game.sim.top); m.rpm = min(1, v + abs(inp.gas) * 0.25); m.gas = abs(inp.gas); m.roll = min(1, v); m.fire = game.burning; m.whoomp = game.whoomp; m.scrape = f.scrape
        frames += 1; if now - since > 0.5 { fps = Double(frames) / (now - since); frames = 0; since = now; hud.show(fps: fps, ren.stats, speed: abs(game.sim.v) * 2.23694); govern(now); if test?.note(now, fps, ren.stats) == true { finishTest() } }
    }
    /// Keeps the frame rate by drawing fewer pixels when frames come late; the upscaler fills in the rest.
    /// It looks at late frames, not at the chip's milliseconds alone: a chip with time to spare slows its clock, and then the milliseconds rise although nothing is wrong.
    private func govern(_ now: CFTimeInterval) {
        guard auto, now - checked > 2.5 else { return }; checked = now; let budget = 1000 / Double(target), g = ren.gpuMs, top = ren.canUpscale && ren.upscale ? 4 : 6
        if tried > 0 && scaleAt < top && g > tried * 0.92 { scaleAt += 1; hold = now + 30; tried = 0 } // fewer pixels did not help, so give them back
        else if fps < Double(target) * 0.93 { late += 1; tried = 0; if late > 1 && now > hold && scaleAt > 1 && g > budget * 0.7 { scaleAt -= 1; tried = g; late = 0 } else { return } }
        else { late = 0; tried = 0; if g < budget * 0.52 && scaleAt < top && now > hold { scaleAt += 1; hold = now + 8 } else { return } }
        ren.scale = Renderer.steps[scaleAt]; hud.refresh()
    }
    private var late = 0, tried = 0.0, hold: CFTimeInterval = 0
    func setScale(_ i: Int) { scaleAt = i; ren.scale = Renderer.steps[i] }
    private func pad(_ i: inout Input) { guard let g = GCController.current?.extendedGamepad else { return }; let x = g.leftThumbstick.xAxis.value, a = g.rightTrigger.value - g.leftTrigger.value; if abs(x) > 0.08 { i.steer = x }; if abs(a) > 0.05 { i.gas = a }; if g.buttonA.isPressed { i.fire = true }; let q = g.rightThumbstick; if abs(q.xAxis.value) + abs(q.yAxis.value) > 0.1 { look(CGPoint(x: Double(q.xAxis.value) * 7, y: Double(-q.yAxis.value) * 5)) } }
    func look(_ d: CGPoint) { game.drag.x -= Float(d.x) * 0.006; game.drag.y = max(-0.2, min(1.2, game.drag.y + Float(d.y) * 0.004)); game.idle = 0 }

    func startTest() { test = Test(); game.showOn = true; hud.refresh() }
    private func finishTest() { let s = test!.words(ren); test = nil; let a = UIAlertController(title: "Two minutes of driving", message: s, preferredStyle: .alert); a.addAction(UIAlertAction(title: "Copy", style: .default) { _ in UIPasteboard.general.string = s }); a.addAction(UIAlertAction(title: "Close", style: .cancel)); present(a, animated: true); print(s) }
}

/// Drives by itself for two minutes and compares the cold start with the warm end.
struct Test {
    var began = CACurrentMediaTime(); struct Row { let t: Double, fps: Double, s: Renderer.Stats, heat: Int }; var rows: [Row] = []
    static func steer(_ t: CFTimeInterval) -> Input { var i = Input(); i.gas = 1; let q = t.truncatingRemainder(dividingBy: 16); i.steer = q < 5 ? 0 : q < 9 ? 0.7 : q < 11 ? 0 : -0.55; i.fire = t.truncatingRemainder(dividingBy: 7) < 1.2; return i }
    func drive(_ now: CFTimeInterval) -> Input { Test.steer(now - began) }
    mutating func note(_ now: CFTimeInterval, _ fps: Double, _ s: Renderer.Stats) -> Bool { rows.append(Row(t: now - began, fps: fps, s: s, heat: ProcessInfo.processInfo.thermalState.rawValue)); return now - began > 120 }
    static let heat = ["cool", "a little warm", "hot", "too hot"]
    func words(_ r: Renderer) -> String {
        func part(_ n: String, _ a: Double, _ b: Double) -> String { let q = rows.filter { $0.t >= a && $0.t < b }; guard !q.isEmpty else { return n + ": nothing measured" }; let c = Double(q.count), l = q.last!; return "\(n): \(String(format: "%.0f fps, lowest %.0f, %.1f ms on the graphics chip", q.map(\.fps).reduce(0, +) / c, q.map(\.fps).min()!, q.map(\.s.gpu).reduce(0, +) / c)), \(l.s.w)×\(l.s.h) drawn, phone \(Test.heat[l.heat])" }
        return part("First 20 s", 2, 22) + "\n" + part("Middle", 50, 70) + "\n" + part("Last 20 s", 100, 121) + "\nUpscaler " + (r.upscale && r.canUpscale ? "on" : "off")
    }
}
