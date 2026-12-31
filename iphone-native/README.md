# Playa Test, a native iPhone version

A look and feel test: four cars, four art pieces and the driving of the web game, drawn with Metal and Apple's MetalFX upscaler. It is not a full port, and nothing here touches the web game.

1. Unpack the scene: `xz -dk Assets/scene.pack.xz`
2. Open `ArtCar.xcodeproj` in Xcode, choose your team and your iPhone (iOS 17 or newer), and run.

- `Core/`: driving, camera, lights, dust and fire. Plain Swift, no Apple frameworks.
- `Shaders/`: everything drawn on the graphics chip.
- `iOS/`: the app itself: renderer, buttons, sound, vibration.
- `Tools/pack.py`: turns models exported by `Tools/bake/` into `scene.pack`.
- `Tools/cloud/`: draws test pictures on a plain Linux machine with the same shaders.
