import CoreHaptics

/// What the body of the car does, felt in the hand: a low rumble with speed, a grind when it scrapes, a thump for bumps and for the kick drum.
final class Buzz {
    private var engine: CHHapticEngine?, hum: CHHapticAdvancedPatternPlayer?, grind: CHHapticAdvancedPatternPlayer?, lastBump: CFTimeInterval = 0, lastSet: CFTimeInterval = 0
    var on = true { didSet { if !on { set(hum, 0, 0); set(grind, 0, 0) } } }
    init() { start() }
    func start() {
        guard CHHapticEngine.capabilitiesForHardware().supportsHaptics else { return }
        do {
            let e = try CHHapticEngine(); e.playsHapticsOnly = true; e.isAutoShutdownEnabled = false; e.resetHandler = { [weak self] in DispatchQueue.main.async { self?.start() } }; try e.start(); engine = e
            func loop(_ sharp: Float) throws -> CHHapticAdvancedPatternPlayer { let p = try e.makeAdvancedPlayer(with: CHHapticPattern(events: [CHHapticEvent(eventType: .hapticContinuous, parameters: [.init(parameterID: .hapticIntensity, value: 1), .init(parameterID: .hapticSharpness, value: sharp)], relativeTime: 0, duration: 30)], parameters: [])); p.loopEnabled = true; try p.start(atTime: 0); return p }
            hum = try loop(0.05); grind = try loop(0.65); set(hum, 0, 0); set(grind, 0, 0)
        } catch { print("haptics", error) }
    }
    private func set(_ p: CHHapticAdvancedPatternPlayer?, _ i: Float, _ s: Float) { try? p?.sendParameters([.init(parameterID: .hapticIntensityControl, value: min(1, max(0, i)), relativeTime: 0), .init(parameterID: .hapticSharpnessControl, value: s, relativeTime: 0)], atTime: 0) }
    func feel(_ f: Feel, fire: Float, now: CFTimeInterval) {
        guard on, engine != nil else { return }
        if now - lastSet > 0.045 { lastSet = now; set(hum, f.rumble * 0.45 + fire * 0.35, 0); set(grind, f.scrape * 0.9, 0) }
        let b = max(f.bump * 0.7, f.hit); if b > 0.12 && now - lastBump > 0.09 { lastBump = now; thump(b, f.hit > 0.2 ? 0.7 : 0.25) }
    }
    func thump(_ i: Float, _ s: Float) { guard on, let e = engine else { return }; if let p = try? e.makePlayer(with: CHHapticPattern(events: [CHHapticEvent(eventType: .hapticTransient, parameters: [.init(parameterID: .hapticIntensity, value: min(1, i)), .init(parameterID: .hapticSharpness, value: s)], relativeTime: 0)], parameters: [])) { try? p.start(atTime: 0) } }
}
