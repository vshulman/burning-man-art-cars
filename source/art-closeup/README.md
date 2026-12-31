# Close-up art
Third, rich level for playa art, for the nearest piece only.

## Put it in
- `python3 source/art4.py <art.js> <new art.js>` patches art.js (fits the round 3 version and the shared one with Mariposa and Dream Slide; stops without writing if something doesn't fit).
- Copy `site/models/art/*` (three files per piece, .json for claude.ai, .bin hosted, plus looners_fire.json) and `site/tex/hq/*`.
- Done: big-rig-jig, looners-balloon.

## How it works
- `<id>_hq` loads within 62 m of the piece's edge (42 phones), shows within 34 (20), is freed past 84 (58). One piece at a time.
- Up to 6 surfaces per piece, two pictures each (`_a` colour, `_b` dents + roughness), 1024 px, 512 on phones, uploaded one per frame.
- A new piece: `h_<name>.py` with herolib.py, `<id>.hq.json` (surfaces, materials), then `bash hbuild.sh h_<name> <id> nearMax farMax hqMax`, `hq:[...]` in PIECES and its behaviour in SURF (both in art4.py). near and far come from the same script, so the swap keeps its shape.
- Baked shading needs points along long edges: herolib's fine() adds them, hpack keeps them. Without that whole parts go black.
- Look at it: live.py + ask.py (software, seconds per view), pod.sh + gpu1.sh/gpu2.sh (real card: pictures, cost, approach). `pod.sh down` when finished.

## Measured, RTX 4090, 2026-12-30
Graphics time per frame, old close version -> rich: Big Rig Jig 4.7 -> 5.2 ms (computer), 4.9 -> 6.0 (phone settings); balloon 3.8 -> 3.8, 3.7 -> 4.1. Longest frame on approach (110 m to 6 m in 8 s) 45 to 70 ms, no worse than without it. Extra download on approach: jig about 3 MB, balloon about 1.5 MB. Calculated picture memory about 67 MB on a computer, 17 MB on phones, freed on leaving. No real phone tested.

## Not known or left out
- Jig: green lasers in the night photo, inside of the tanks, exact layout of the base beams.
- Balloon: how the ropes are fixed to the ground (plain stakes), the DJ gear is only a black outline, no people in the basket. Burner and rigging follow the camp's photo plus general balloon photos.
