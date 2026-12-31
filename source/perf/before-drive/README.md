# More ready before Drive (2026-12-31)
Live since 2026-12-31.

    python3 install.py <site>            # 16 edits in load.js, art.js, app.js, root.js; writes nothing if a line moved
    python3 install.py <site> undo       # exactly the old files (undo in reverse order of installing)
    python3 loading-switch.py <site>     # try-out only: button "Loading: new / old" on the start screen (needs tools/tour-switch.py)

Order: after tour/smooth, tour-switch and tour/ride; BEFORE playa-size/patch-size.py and size-switch.py. Tested in exactly that order.
`?early=0` = as before. Contains the repair of iphone-perf/patch-mound-prebuild.py (same line in root.js): install one of the two, not both.

What it does
- Start screen: far art, light cars, fire, people load side by side instead of one after another; once you drive, one at a time.
- The close-up of the next pieces of art (2 on computers, 1 on phones) opens before you arrive.
- The dust piled against art gets its shader ahead of time. It froze the picture for about 0.3 s, about 1 s after Drive.
- Computers keep at most 14 detailed cars (KEEPC in app.js). Before, none was ever unloaded. Cars near you are never unloaded. Same picture, Max included; choosing an unloaded car takes about 3 s, as it always did for one not loaded yet.

Reusable for other code: `lane()` and `pace.idle` (load.js: may several things load at once?), `art.coming` (pieces to get ready next), `root_.build`.

Measured on a rented RTX 4090, not on a Mac or iPhone. "Lost" = time beyond 34 ms per frame. Drive pressed 10 s after ready.
- First size, computer, 60 s: lost 2.9 -> 2.2 s (after 3 s: 2.9 -> 2.3; after 25 s: 3.0 -> 1.6 and 1.2). Three minutes: 5.6 -> 3.3 s (the routes differed: the old run got stuck at one piece).
- Larger playa, computer, four pairs: 1.7 -> 1.1, 1.1 -> 0.7, 1.8 -> 1.3, and one worse 1.6 -> 2.6 s.
- Larger playa, phone settings, final version, two pairs: lost 8.5 -> 6.5, 9.1 -> 7.8 s of 50; longest freeze 383/433 -> 183/150 ms. Earlier version, four pairs: about equal in total. Frame rate in the first 10 s about 5 to 9 lower, because more is already there.
- Ready time: no difference beyond noise (5.3 to 6.7 s both).
- The start screen itself hitches more: about 0.5 to 1.2 s -> 1.1 to 2 s lost in its first 10 s.
- Graphics memory, computer, 3 min: old 1.45 GB of textures and models with 28 cars, still growing; new 1.1 GB with 14, level. Phone settings after 50 s: about +3%.
Left: now and then one freeze of 0.2 to 0.4 s when a new piece or car first shows, in both versions.
tests/drive.js (test drive), check.js (features), sw.js (button); run as `node drive.js <build>`.
