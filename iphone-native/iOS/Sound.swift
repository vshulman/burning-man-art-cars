import AVFoundation

/// The car's song in a gapless loop, which also gives the beat, plus engine, tyre and fire noise made on the spot.
final class Sound {
    private let engine = AVAudioEngine(), player = AVAudioPlayerNode(), music: Pack.Music
    private var length: AVAudioFramePosition = 1, rate: Double = 44100
    final class Mix { var rpm: Float = 0, gas: Float = 0, roll: Float = 0, fire: Float = 0, whoomp: Float = 0, scrape: Float = 0 }   // written by the game, read by the sound thread; a torn float would only be a click
    let mix = Mix()
    var on = true { didSet { engine.mainMixerNode.outputVolume = on ? 1 : 0 } }

    init(_ p: Pack) { music = p.head.music }
    func start() {
        do {
            try AVAudioSession.sharedInstance().setCategory(.playback, options: []); try AVAudioSession.sharedInstance().setActive(true)
            let f = try AVAudioFile(forReading: Bundle.main.url(forResource: "maya", withExtension: "m4a")!), b = AVAudioPCMBuffer(pcmFormat: f.processingFormat, frameCapacity: AVAudioFrameCount(f.length))!
            try f.read(into: b); b.frameLength = min(b.frameLength, AVAudioFrameCount(music.frames)); length = AVAudioFramePosition(b.frameLength); rate = f.processingFormat.sampleRate
            engine.attach(player); engine.connect(player, to: engine.mainMixerNode, format: f.processingFormat); player.volume = 0.8
            let fmt = AVAudioFormat(standardFormatWithSampleRate: rate, channels: 1)!, m = mix, sr = Float(rate); var ph: Float = 0, n1: Float = 0, n2: Float = 0, n3: Float = 0, seed: UInt32 = 7; let sm = Mix()
            let src = AVAudioSourceNode(format: fmt) { _, _, count, list in
                let o = UnsafeMutableAudioBufferListPointer(list)[0].mData!.assumingMemoryBound(to: Float.self)
                for i in 0..<Int(count) {
                    let k: Float = 0.0004; sm.rpm += (m.rpm - sm.rpm) * k; sm.gas += (m.gas - sm.gas) * k; sm.roll += (m.roll - sm.roll) * k; sm.fire += (m.fire - sm.fire) * k * 3; sm.scrape += (m.scrape - sm.scrape) * k * 6; sm.whoomp += (m.whoomp - sm.whoomp) * k * 8
                    seed = seed &* 1664525 &+ 1013904223; let w = Float(Int32(bitPattern: seed)) / 2147483648
                    ph += (24 + 46 * sm.rpm) / sr; if ph > 1 { ph -= 1 }; let a = ph * 2 * .pi, eng = (sin(a) + 0.6 * sin(a * 2 + 0.4) + 0.35 * sin(a * 3) + 0.2 * sin(a * 6)) * (0.025 + 0.05 * sm.gas)
                    n1 += (w - n1) * 0.02; n2 += (w - n2) * 0.09; n3 += (w - n3) * 0.35
                    o[i] = tanh(eng + n1 * sm.roll * 0.35 + (n2 * 0.5 + n1 * 1.6) * sm.fire * 0.55 + n1 * sm.whoomp * 2.4 + (n3 - n2) * sm.scrape * 0.4)
                }
                return noErr
            }
            engine.attach(src); engine.connect(src, to: engine.mainMixerNode, format: fmt)
            try engine.start(); player.scheduleBuffer(b, at: nil, options: .loops); player.play()
        } catch { print("sound", error) }
        NotificationCenter.default.addObserver(forName: AVAudioSession.interruptionNotification, object: nil, queue: .main) { [weak self] n in if (n.userInfo?[AVAudioSessionInterruptionTypeKey] as? UInt) == AVAudioSession.InterruptionType.ended.rawValue { self?.resume() } }
    }
    func resume() { if !engine.isRunning { try? AVAudioSession.sharedInstance().setActive(true); try? engine.start(); player.play() } }
    func pause() { player.pause(); engine.pause() }

    /// Seconds since the last kick drum you can hear, and which kick it was.
    func kick() -> (Float, Int)? {
        guard engine.isRunning, let t = player.lastRenderTime, t.isSampleTimeValid, let q = player.playerTime(forNodeTime: t) else { return nil }
        let late = AVAudioSession.sharedInstance().outputLatency, since = t.isHostTimeValid ? Double(mach_absolute_time()) * Sound.tick - Double(t.hostTime) * Sound.tick : 0
        let s = (Double(q.sampleTime) / q.sampleRate + min(max(since, 0), 0.1) - late), len = Double(length) / rate; var x = s.truncatingRemainder(dividingBy: len); if x < 0 { x += len }
        let beat = 60 / Double(music.bpm), pos = (x - Double(music.offset)) / beat; var lo = 0, hi = music.kicks.count; while lo < hi { let m = (lo + hi) / 2; if Double(music.kicks[m]) <= pos { lo = m + 1 } else { hi = m } }
        if lo == 0 { return (9, -1) }; return (Float((pos - Double(music.kicks[lo - 1])) * beat), lo - 1)
    }
    private static let tick: Double = { var i = mach_timebase_info_data_t(); mach_timebase_info(&i); return Double(i.numer) / Double(i.denom) / 1e9 }()
}
