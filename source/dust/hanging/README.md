# Dust that hangs behind your own car by day (2027-01-01)
Live since 2027-01-01. Made after looking at how dust hangs behind a slow car at low sun: at the wheels the dust is dense and low, then it thins into a smooth veil that rises to about car height and hangs for many seconds. The live trail matched at the wheels but was gone after about two seconds.
- `python3 hang.py <site folder>`: changes kickup.js only, run once, on live-next/33-sunset-and-jumps or later. Numbers in HANG (m amount, l seconds, up rise, top height, out spread).
- Your own car only; other cars keep the low wisps picked on 2026-12-30. None after dark (fades with dark()): the night trail is pixel for pixel the live one. Thinned near the camera so it doesn't cover the car you drive. At speed it reaches about 40 m back, the edge of the dust patch.
- A third picture in the dust simulation (168 x 168, 120 on phones) and one more read per step in the ray's quick first look.
- Second version, after the coordinator's look: full strength only with the sun behind the dust, 42% otherwise; spreads half as wide; broken into wisps.
- Filmed in motion: fades out gradually after braking, circles in one spot do not fill the screen, parking with the bass on leaves a light veil that is gone in some seconds.
- Cost on an RTX 4090: 0.02 to 0.03 ms of a frame of about 3 ms, phone settings the same. Not measured on a Mac or a real phone.
- The distant haze was compared too and left alone: it varies in the references as much as in the game.
- time.js makes the timings.
