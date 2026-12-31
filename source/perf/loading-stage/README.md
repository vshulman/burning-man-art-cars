# Longer "Loading playa..."
Live since 2026-12-31.

LIVE LINE: `python3 install-live.py <site>` on live-next/11-before-size (or later), then playa-size/patch-size.py. One step for before-drive, follow-start and loading-stage, without try-out switches; writes nothing if something doesn't fit; `undo` gives the files back. Checked on 11 on a rented card: start screen whole, driving, night, Max, art tour, phone settings, no errors, start time unchanged; longest freeze after the caption 117 instead of 750 ms with 60 ms added per shader. Not tested: Safari, repeat visits, real phones.

Install on try-out/site as of 11:50 Pacific, exactly once: `python3 install.py <site>` (31 edits, new file ahead.js; `<site> undo`), after perf/mac-stutter (install.py, computers-only.py, start-whole.py) and quality-switch, before playa-size/patch-size.py. For the live line it also needs perf/before-drive and perf/follow-start first.

a Mac, two runs each, first visit, five car switches: longest freeze after the caption 167 and 216 ms, without the preparation 450 and 400 ms; then 44 and 40 fps against 41 and 38. Price: 35 and 37 fps during the caption against 49 and 46. Not measured there: night, Max, tour, Safari, repeat visits.
Checked on a rented card on the 11:50 version: start screen comes up whole, night, Max, art tour, switching, phone settings, no errors.

What it does: during the caption every kind of thing is drawn once, as one triangle in one hidden pixel, for the picture, reflections and shadow, so its drawing program exists before the drive needs it. Distant cars, people and art wait until theirs are ready. While driving, at most a tenth of the time goes into the rest. Ends early when everything is done, after 15 s in any case.
Phones: only caption and camera rise, the preparation gave no gain there (?stage=1 forces it on).
Switches: ?stage=0 without the preparation, ?stage=1 forces it on phones. (?ahead=0 now belongs to the art tour.)
old/combined-for-mac-2.zip: the build measured on the Mac, with the old switch names.

Rented card, 60 ms added per new drawing program, Drive pressed at once, one run each: longest freeze after the caption 200 ms, without 833 ms. Price: 14 to 19 fps during the caption, 32 to 46 without. After everything has loaded the speed is the same (28 and 30 fps in the same pair, within the noise).
Lessons: Object.create(mesh) makes the original slower for good in Chrome. gl.enable(SAMPLE_ALPHA_TO_COVERAGE) behind three.js's back is undone for the first mesh after a material with alphaToCoverage; tell R.state it is off first.
Test: tests/stage.js (WAIT, SEC, STALL, PHONE, CPU, MAX, Q).
