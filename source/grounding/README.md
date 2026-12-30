# Hovering art and cars: three options (2026-12-30)

Cause: models touch the ground (gaps of 3 cm at most). But the sun and moon shadow only covers 46 m around your car (30 m on phones),
and the ground only darkens under the 4 nearest cars. Art, the Man, lamps, parked bikes and far cars had no contact shade at all.

- 1: soft shade under everything, worked out once per model from its shape (root.js atlas), drawn as one instanced draw.
- 2: 1 + a second, wide sun/moon shadow (230 m around, phones 130 m) for what lies beyond the detailed one. Existing near shadows are unchanged. On phones far cars cast no long shadow, only the art does.
- 3: 2 + low mounds of dust against the bases and a dusty lower edge.

Install, once: `sh site/install.sh <site folder>`. It adds root.js and patches world.js, art.js, man.js, app.js and index.html; app.js is changed by anchor (app_hook.py). It stops before changing anything if something doesn't fit.
Tried on copies of showcase/site as of 15:42 UTC, before and after dust/ground-edge/hook.py: both orders give the same files, and the two together load with no page errors (one small software-drawn run, not a look at the dust and shade side by side).
site/*.js and index.html are the patched files without the dust hook, for comparison. Don't copy them over newer ones.
Option 3 is the default; `?root=0..2` shows the others (0 is the look before).
Timing (RTX 4090, 4x pixels, interleaved, paired median of 16 rounds, frame about 9 ms): option 1 none measurable, 2 and 3 up to about 0.3 ms (3%).
Phone settings (frame 4.5 to 7.5 ms, noisy): -0.2 to +0.5 ms for every option, option 1 included, so within noise. No real Mac or phone measured.
Estimated graphics memory: about 50 MB on computers, 15 MB on phones (not measured).
Checked with option 3 on the current site (still pictures): after rain (settled dust washes off), the lineup at dusk and night, phone settings by day and night. No page errors except a 404 that was there before.
Not checked: the swap between near and far cars at length, a real Mac or phone, the timing again on the current site.
tools/: how the pictures and timings were made (shots.js, mk.py, b2.js run on a RunPod card).
