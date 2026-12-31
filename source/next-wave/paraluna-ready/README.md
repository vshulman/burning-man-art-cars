# Paraluna (Christopher Schardt, 2018), live since 2026-12-31
`sh source/install.sh <site folder>`, once, on a site that has Medusa Madness. It writes art.js, tour.js, people.js, night.js, app.js and lying.js, and adds models/people-rest.json (which triangles of the bodies to keep).
- The wheel's pictures are drawn by the page (source/disc.py). The scenes follow photos; their order and timing are made up.
- The crowd: 168 lying or sitting and 22 standing on computers, 56 and 7 on phones, only after dark.
- On Auto everybody farther than 6 m from the camera (4 m on phones) is part of a still shape per character: no bones, no fur layers, no normal picture, 1,700 triangles within 11 m (8 m on phones) and 900 beyond, only the bodies in view are drawn, but breathing and light stay. On Max everybody stays a full body. To undo: `full=true` in lying.js.
- The crowd throws no sharp shadows, only a soft dark spot each.
- Missing photos: the lift's far side and controls.

## Timing, 2026-12-31, rented RTX 4090 held at full clock (2760 MHz), night, 14 m away
- Computer 2572 x 1470: 1.11 ms a frame without the piece, 1.16 with the wheel, 1.43 with the crowd on Auto, 1.49 with the crowd on Max. Crowd: .27 ms.
- Phone settings: .53 without the piece, .60 with the wheel, .63 with the crowd. Whole piece: .10 ms.
- Earlier figures of 3 to 4 ms were wrong: the card had slowed its clock between frames. No real Mac or phone was measured.
- A test must not call setDrawRange on the crowd's shapes, or they are drawn twice.
