import UIKit

/// Buttons, the steering stick, and the test panel.
final class HUD: UIView {
    weak var drive: Drive?
    private var game: Game!, ren: Renderer!, sound: Sound!, buzz: Buzz!
    private let base = UIView(), knob = UIView(), speed = UILabel(), mph = UILabel(), info = UILabel(), fire = Pill("Fire"), panel = UIStackView(), scroll = UIScrollView()
    private var stick: UITouch?, stickAt = CGPoint.zero, looks: UITouch?, second: UITouch?, was = CGPoint.zero, apart: CGFloat = 0, refreshers: [() -> Void] = []
    var kickBuzz = true
    private var gas: Float = 0, steer: Float = 0
    var input: Input { var i = Input(); i.gas = gas; i.steer = steer; i.fire = fire.isTracking; return i }

    func build(game: Game, ren: Renderer, sound: Sound, buzz: Buzz) {
        self.game = game; self.ren = ren; self.sound = sound; self.buzz = buzz; isMultipleTouchEnabled = true
        base.layer.borderWidth = 1.5; base.layer.borderColor = UIColor(white: 1, alpha: 0.45).cgColor; base.backgroundColor = UIColor(white: 0, alpha: 0.22); knob.backgroundColor = UIColor(red: 0.95, green: 0.92, blue: 0.86, alpha: 0.85)
        for v in [base, knob] { v.isUserInteractionEnabled = false; addSubview(v) }
        speed.font = .systemFont(ofSize: 52, weight: .heavy).rounded; speed.textColor = .white; speed.textAlignment = .right; mph.text = "mph"; mph.font = .systemFont(ofSize: 15, weight: .semibold).rounded; mph.textColor = UIColor(white: 1, alpha: 0.75)
        info.font = .monospacedDigitSystemFont(ofSize: 11, weight: .medium); info.textColor = UIColor(white: 1, alpha: 0.72); info.numberOfLines = 0; for l in [speed, mph, info] { l.layer.shadowOpacity = 0.6; l.layer.shadowRadius = 3; l.layer.shadowOffset = .zero; addSubview(l) }
        fire.backgroundColor = UIColor(red: 1, green: 0.42, blue: 0.17, alpha: 1); fire.setTitleColor(.black, for: .normal); fire.titleLabel?.font = .systemFont(ofSize: 21, weight: .bold).rounded; addSubview(fire)
        lasers = toggle("Lasers", { game.showOn }) { game.showOn.toggle() }; addSubview(lasers)
        swap = cycle({ game.car.spec.name }) { game.next() }; addSubview(swap)
        gear = Pill("Test"); gear.addAction(UIAction { [weak self] _ in guard let s = self else { return }; s.scroll.isHidden.toggle(); s.refresh() }, for: .touchUpInside); addSubview(gear)
        view_ = cycle({ "View: " + game.view.name }) { game.view = Game.View(rawValue: (game.view.rawValue + 1) % 3)! }; addSubview(view_)
        sky = cycle({ game.look == 0 ? "Night" : "Sunset" }) { game.look = 1 - game.look }; addSubview(sky)
        rain = cycle({ game.wetTo > 0 ? "After rain" : "Dry" }) { game.wetTo = game.wetTo > 0 ? 0 : 1 }; addSubview(rain)

        panel.axis = .vertical; panel.spacing = 8; scroll.backgroundColor = UIColor(white: 0.04, alpha: 0.82); scroll.layer.cornerRadius = 18; scroll.isHidden = true; scroll.addSubview(panel); addSubview(scroll); guard let d = drive else { return }
        let S = Renderer.steps
        row(cycle({ "Aim for \(Int(d.target)) frames a second" }) { d.target = d.target == 60 ? 120 : d.target == 120 ? 30 : 60 })
        row(cycle({ d.auto ? "Sharpness: automatic (\(Int(S[d.scaleAt] * 100))%)" : "Sharpness: \(Int(S[d.scaleAt] * 100))% of the screen's pixels" }) { if d.auto { d.auto = false; d.setScale(0) } else if d.scaleAt == S.count - 1 { d.auto = true; d.setScale(2) } else { d.setScale(d.scaleAt + 1) } })
        row(cycle({ !ren.canUpscale ? "Apple's upscaler: not on this device" : ren.upscale ? "Apple's upscaler: on" : "Apple's upscaler: off" }) { ren.upscale.toggle() })
        row(cycle({ d.hdr ? "Extra bright lights (HDR): on" : "Extra bright lights (HDR): off" }) { d.hdr.toggle() })
        row(cycle({ buzz.on ? "Vibration: on" : "Vibration: off" }) { buzz.on.toggle() })
        row(cycle({ [weak self] in self?.kickBuzz == true ? "Feel the bass with lasers: on" : "Feel the bass with lasers: off" }) { [weak self] in self?.kickBuzz.toggle() })
        row(cycle({ sound.on ? "Sound: on" : "Sound: off" }) { sound.on.toggle() })
        row(cycle({ "Other cars: " + game.company.name }) { game.company = Game.Company(rawValue: (game.company.rawValue + 1) % 3)! })
        row(cycle({ "Back to the start" }) { game.start() })
        row(cycle({ "Run the 2 minute test" }) { [weak self] in self?.scroll.isHidden = true; d.startTest() })
        refresh()
    }
    private var swap: Pill!, lasers: Pill!, gear: Pill!, view_: Pill!, sky: Pill!, rain: Pill!
    private func row(_ p: Pill) { p.titleLabel?.font = .systemFont(ofSize: 15, weight: .semibold).rounded; p.heightAnchor.constraint(equalToConstant: 42).isActive = true; panel.addArrangedSubview(p) }
    private func cycle(_ name: @escaping () -> String, _ go: @escaping () -> Void) -> Pill { let p = Pill(name()); refreshers.append { [weak p] in p?.setTitle(name(), for: .normal) }; p.addAction(UIAction { [weak self] _ in go(); self?.refresh() }, for: .touchUpInside); return p }
    private func toggle(_ name: String, _ on: @escaping () -> Bool, _ go: @escaping () -> Void) -> Pill { let p = Pill(name); refreshers.append { [weak p] in let o = on(); p?.backgroundColor = o ? UIColor(red: 0.45, green: 1, blue: 0.55, alpha: 0.92) : UIColor(white: 0, alpha: 0.35); p?.setTitleColor(o ? .black : .white, for: .normal) }; p.addAction(UIAction { [weak self] _ in go(); self?.refresh() }, for: .touchUpInside); return p }
    func refresh() { for r in refreshers { r() } }
    func show(fps: Double, _ s: Renderer.Stats, speed v: Float) {
        speed.text = "\(Int(v.rounded()))"
        info.text = String(format: "%.0f fps · %.1f ms · %d×%d → %d×%d · %@", fps, s.gpu, s.w, s.h, s.outW, s.outH, "phone " + Test.heat[ProcessInfo.processInfo.thermalState.rawValue])
    }
    override func layoutSubviews() {
        super.layoutSubviews(); guard gear != nil else { return }; let s = safeAreaInsets, W = bounds.width, H = bounds.height, b = H - max(s.bottom, 16) - 14, L = s.left + 18, R = W - s.right - 18
        base.bounds = CGRect(x: 0, y: 0, width: 132, height: 132); base.layer.cornerRadius = 66; knob.bounds = CGRect(x: 0, y: 0, width: 56, height: 56); knob.layer.cornerRadius = 28; stickAt = CGPoint(x: L + 66, y: b - 66); base.center = stickAt; if stick == nil { knob.center = stickAt }
        fire.frame = CGRect(x: R - 88, y: b - 92, width: 88, height: 88); lasers.frame = CGRect(x: R - 80, y: b - 176, width: 72, height: 72)
        speed.frame = CGRect(x: W / 2 - 62, y: b - 60, width: 74, height: 56); mph.frame = CGRect(x: W / 2 + 18, y: b - 30, width: 40, height: 20)
        let y = max(s.top, 14) + 2; info.frame = CGRect(x: L, y: y, width: R - L, height: 16); var x = L; for (p, w) in [(sky!, 74.0), (rain!, 92), (view_!, 116), (gear!, 58)] { p.frame = CGRect(x: x, y: y + 22, width: w, height: 34); x += w + 7 }
        swap.frame = CGRect(x: L, y: y + 64, width: 172, height: 34)
        let pw = min(340, R - L), ph = min(CGFloat(panel.arrangedSubviews.count) * 50 + 16, b - y - 110 - (H > W ? 190 : 0)); scroll.frame = CGRect(x: (W - pw) / 2, y: y + 106, width: pw, height: ph); panel.frame = CGRect(x: 12, y: 12, width: pw - 24, height: CGFloat(panel.arrangedSubviews.count) * 50 - 8); scroll.contentSize = CGSize(width: pw, height: panel.frame.maxY + 12)
    }
    // left side near the stick steers; anywhere else turns the camera
    override func touchesBegan(_ t: Set<UITouch>, with e: UIEvent?) { for q in t { let p = q.location(in: self); if stick == nil && p.x < bounds.width * 0.5 && p.y > bounds.height * 0.5 { stick = q; let c = CGPoint(x: min(max(p.x, 80), bounds.width * 0.45), y: min(p.y, bounds.height - 80)); base.center = hypot(p.x - stickAt.x, p.y - stickAt.y) < 80 ? stickAt : c; move(p) } else if looks == nil { looks = q; was = p; if q.tapCount == 2 { game.zoom = 1; game.drag = V2() } } else if second == nil { second = q; apart = spread() } } }
    private func spread() -> CGFloat { guard let a = looks?.location(in: self), let b = second?.location(in: self) else { return 0 }; return max(20, hypot(a.x - b.x, a.y - b.y)) }
    override func touchesMoved(_ t: Set<UITouch>, with e: UIEvent?) { for q in t { let p = q.location(in: self); if q === stick { move(p) } else if q === looks { let k: CGFloat = second == nil ? 1 : 0.5; drive?.look(CGPoint(x: (p.x - was.x) * k, y: (p.y - was.y) * k)); was = p } }; if second != nil { let d = spread(); if d > 0 && apart > 0 { game.zoom *= Float(apart / d); game.idle = 0 }; apart = d } }
    override func touchesEnded(_ t: Set<UITouch>, with e: UIEvent?) { for q in t { if q === stick { stick = nil; gas = 0; steer = 0; UIView.animate(withDuration: 0.15) { self.base.center = self.stickAt; self.knob.center = self.stickAt } } else if q === looks { looks = second; second = nil; if let n = looks { was = n.location(in: self) } } else if q === second { second = nil } } }
    override func touchesCancelled(_ t: Set<UITouch>, with e: UIEvent?) { touchesEnded(t, with: e) }
    private func move(_ p: CGPoint) { let c = base.center, dx = p.x - c.x, dy = p.y - c.y, r = max(1, hypot(dx, dy)), k = min(1, 52 / r); knob.center = CGPoint(x: c.x + dx * k, y: c.y + dy * k); func dead(_ v: CGFloat) -> Float { let a = Float(v / 52), m = abs(a); return m < 0.12 ? 0 : (m - 0.12) / 0.88 * (a < 0 ? -1 : 1) }; steer = dead(dx * k); gas = -dead(dy * k) }
}
final class Pill: UIButton {
    init(_ t: String) { super.init(frame: .zero); setTitle(t, for: .normal); setTitleColor(.white, for: .normal); titleLabel?.font = .systemFont(ofSize: 14, weight: .semibold).rounded; titleLabel?.adjustsFontSizeToFitWidth = true; titleLabel?.minimumScaleFactor = 0.7; backgroundColor = UIColor(white: 0, alpha: 0.35); layer.borderColor = UIColor(white: 1, alpha: 0.4).cgColor; layer.borderWidth = 1 }
    required init?(coder: NSCoder) { fatalError() }
    override func layoutSubviews() { super.layoutSubviews(); layer.cornerRadius = min(bounds.width, bounds.height) / 2 }
    override var isHighlighted: Bool { didSet { alpha = isHighlighted ? 0.65 : 1 } }
}
extension UIFont { var rounded: UIFont { fontDescriptor.withDesign(.rounded).map { UIFont(descriptor: $0, size: 0) } ?? self } }
