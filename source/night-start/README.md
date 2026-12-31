# Where and when a visit starts (2026-12-31)
Late dusk, 20.62, live since 2026-12-31.

    python3 install.py <site> [time]            # 20.62 late dusk (default, recommended), 20.1 just after sunset, 22 full night. Again = only a new time
    python3 patch-closeup-swap.py <site>        # after perf/mac-stutter
Fitted to live-next/11. install.py gives the same result before or after playa-size/patch-size.py. Both write nothing if a spot has changed. index.html changes, so link preview pages must come from the same build.

- Start: beside Pulse & Bloom, the Man behind it (link place 118,-46,222,135). BELIEVE stands behind the snail on the start screen, for which that car is seen from its other side at this spot only. Phones are turned to 200 degrees, because their camera looks straight ahead.
- Start screen and ride share place and time, nothing jumps on Drive. The art tour begins in its night mode, without a jump.
- Applies only if the address names no car, place, time or weather and has no #car. All other links start as before (compared with version 11: car, place, time, drive, #car). A car link without a time still starts just before sunset.
- poster.webp: the loading picture, in the new light. It shows for every link, as the old one did. Made at 20.62; make a new one for another time (tests/final.mjs with CLEAN=1).
- From 20.6 on each car plays its night track.
- Why not 8:15 to 8:30 PM: the art's lights are still off and the sky has already gone grey. They come on from about 8:35.

patch-closeup-swap.py: since the Mac stutter fix, a close-up version could replace the simple one before all its parts had been drawn: on computers the flowers had no petals for the first seconds after Drive. This is in the live version too, for any piece. Now the simple version stays until the close-up is complete.

Measured on a rented RTX A4000, processor slowed to half, 2 drives of 20 s each: loading on phone settings 10.3 -> 10.4 s (median of 5). Average fps in the first 20 s: computer 31 -> 27 (night 27), phone settings 30 -> 22 (night 24). The old spot at dusk costs the same, so it is the dark (lights), not the place. Longest freeze about the same (0.6 to 0.8 s). No real Mac or iPhone.

## start-art.py: the flowers are there when the ride starts (2026-12-31)
On a Mac, Pulse & Bloom came 34 to 38 s after the start screen in version 14. Four waits, one after the other:
1. `Art.load()` puts what the opening camera doesn't see 300 m further back. At this start the camera looks away from the flowers.
2. `JOBS` in load.js builds three shaders at a time on a Mac or phone, the newest request first: what asked first came last.
3. `Ahead.step()` asks for nothing new while forty things are being prepared.
4. The detailed version waited behind those of the art around it.

Now the piece next to the start (`link.home`) and the one the opening picture shows (BELIEVE) go first in all four. Only for the plain start: links with a car, place or time load in the old order.

    python3 start-art.py <site folder> [undo]

After install.py and before playa-size/patch-size.py (after it works too, same result). Changes app.js, art.js, load.js, ahead.js. In load.js, `pace.first` is the set of things that go first and `urgent(o)` tells if something belongs to it.
With perf/loading-stage/smoother the result is the same in either order, but its line for the import in art.js has to expect `import {gate,next,prebuild,` since version 14.
Test: tests/mac2.js (loading-stage/tests/like-a-mac.js plus the times of the flowers), tests/cnt.py sums it up.
While "Loading playa..." shows, the text about the piece next to you waits on computers (it lay on top of the caption). In live-next/14b-flowers-first.
Measured on a rented RTX A4000 imitating a Mac (MAC=1 QMS=150 STALL=100 CPU=2), seconds after the start screen: flowers 15 to 21 before, 3 to 5.5 after; start screen itself and freezes no worse; art in place after 30 s no fewer. Phone settings: 1.5 s before and after.
Open: together with smoother/, in 1 of 10 runs no more far art came for at least 15 s after the caption. Not seen in 9 runs without smoother/ (computer) nor in 6 runs of smoother/ alone. Cause not found.
