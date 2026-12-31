# Close start: "Loading playa" (2026-12-31)
Live since 2026-12-31.

    python3 install.py <site>          # 11 edits; after perf/before-drive/install.py. `undo` gives the old files back
    python3 loading-switch.py <site>   # try-out only: replaces the old button by "Loading: new / no close start / old"

Then playa-size/patch-size.py and size-switch.py, last as always. Tested in exactly that order. Off: ?follow=0.

- Drive pressed while less than 80% of the art in the distance stands: the camera stays about 30% closer to the car, with "Loading playa" and a bar, until it does (at most 12 s). Whoever drives keeps the wheel. Someone who waited on the start screen never sees it.
- Not in the art tour, which has its own intro (tour/ride).
- REPAIR of perf/before-drive: with Drive pressed after 2 s, the distant art waited behind cars and people and was complete only after 21 s (computer) to 31 s (phone settings). Now it goes first: 5 to 6 s. Works with ?follow=0 too.

Rented RTX 4090, Drive 2 s after ready, one pair each: lost in the first 5 s 541 -> 293 ms (computer), 556 -> 262 ms (phone settings); the first 32 s together about the same (1.3 -> 1.0 s; 2.6 -> 2.7 s). Cars and people come 3 to 9 s later than before. Drive after 6 s: no gain, 0.8 -> 1.0 s.
Tried and dropped: loading at full speed during the close start. Done less than a second sooner, 30 to 100% more stutter.

## Together with iphone-perf/patch-phone-shader-queue.py (2026-12-31, about 09:35 Pacific)
Installs after this package, both undo cleanly. Imitated phone (tests/driveq.js, QMS = milliseconds each shader takes in the phone's own queue, one after another), Drive after 2 s, 60 s, two drives each at 250 ms:
- Without the patch: longest shader freeze 3.7 and 4.6 s, when the distant cars are built, 16 to 17 s after Drive.
- With it (three at a time): 0.9 s and 1.0 s. Distant cars at 31 s, the same as without.
- With one at a time (pace.max=small?1:0): 0.5 s both. Distant cars at 40 s.
The close start ends at 14 to 16 s there, before the cars. It is not stretched over them: too long, and a caption does not hide a picture that stands still.
An imitation only, not a real iPhone.
