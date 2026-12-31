# Close-up art
Third, rich level for playa art, for the nearest piece only.

## Put it in
- `python3 source/art4.py <art.js> <new art.js>` patches art.js (fits the round 3 version and the shared one with Mariposa and Dream Slide; stops without writing if something doesn't fit).
- Copy `site/models/art/*` (three files per piece, .json for claude.ai, .bin hosted, plus looners_fire.json) and `site/tex/hq/*`.
- Done: big-rig-jig, looners-balloon (in showcase/site since 2026-12-30, artifact version 1798678222-b529).
- `site/` is that first pair. art4.py is for an art.js WITHOUT the close-up level; the shared one has it now, so use `python3 source/addmore.py <current art.js> <new art.js>`, which merges in what art4.py gained since (git's three-way merge, stops if something doesn't fit). After a batch is in, copy art4.py over art4_v1.py.
- `next/` = Trojan Horse, Tree of Tenere, Pulse & Bloom. Checked in that day's shared site, no page errors. next/art.js was made from the shared art.js of that evening; if that has changed, run addmore.py again.

- `batch3/` = Ursa Mater, Raygun Gothic Rocketship, red hood:. `python3 batch3/install.py <site>` once, stops if art.js doesn't fit.
- For the next batch: `source/makepatch.py <old art4.py> <new art4.py> <current art.js> patch.json` finds the exact replacements (works though the shared art.js has other people's pieces in it, addmore.py no longer does), then the same install.py. source/art4.py is the batch 3 state, art4_v2.py batch 2.
- `batch4/` = Church Trap, Steampunk Tree House, Serpent Mother: batch4/install.py was made from the shared art.js of 2026-12-30, 19:20 Pacific.

## How it works
- `<id>_hq` loads within 62 m of the piece's edge (42 phones), shows within 34 (20), is freed past 84 (58). One piece at a time.
- Up to 6 surfaces per piece, two pictures each (`_a` colour, `_b` dents + roughness), 1024 px, 512 on phones, uploaded one per frame.
- A new piece: `h_<name>.py` with herolib.py, `<id>.hq.json` (surfaces, materials), then `bash hbuild.sh h_<name> <id> nearMax farMax hqMax`, `hq:[...]` in PIECES and its behaviour in SURF (both in art4.py). near and far come from the same script, so the swap keeps its shape.
- Baked shading needs points along long edges: herolib's fine() adds them, hpack keeps them. Without that whole parts go black.
- Look at it: live.py + ask.py (software, seconds per view), pod.sh + gpu1.sh/gpu2.sh (real card: pictures, cost, approach). `pod.sh down` when finished.

## Measured, RTX 4090, 2026-12-30
Graphics time per frame, old close version -> rich: Big Rig Jig 4.7 -> 5.2 ms (computer), 4.9 -> 6.0 (phone settings); balloon 3.8 -> 3.8, 3.7 -> 4.1. Longest frame on approach (110 m to 6 m in 8 s) 45 to 70 ms, no worse than without it. Extra download on approach: jig about 3 MB, balloon about 1.5 MB. Calculated picture memory about 67 MB on a computer, 17 MB on phones, freed on leaving. No real phone tested.

Second batch, RTX A4000, same day, busy machine: Trojan Horse 5.3 -> 6.0 ms (computer), 6.8 -> 8.0 (phone settings); Tree 5.9 -> 6.9, 6.6 -> 8.1; Pulse & Bloom 4.2 -> 5.1, 6.5 -> 7.5. Longest frame on approach mostly 50 to 110 ms, single spikes to 245 and once 538 that didn't come back in two repeats (the page without close-ups had 190 to 700 there on the first drive). Close-up download: horse 0.8 MB, tree 1.6, lotuses 1.1, plus pictures shared between pieces (under 1.2 MB a piece).

Third batch, RTX 4090, 2026-12-30 (computer / phone settings): Ursa Mater 3.96 -> 4.16 / 4.06 -> 4.61 ms; rocketship 4.49 -> 4.83 / 4.77 -> 5.49; red hood 6.72 -> 7.54 / 4.25 -> 5.13. Longest frame while driving up: 72 ms computer, 45 ms phone settings. Freed on leaving. No real phone.
Rocketship at night: windows and mast top no longer glow, the night photos show them dark. Ursa Mater's frown and big nostrils are real. Red hood: only the front is known; about 18% smaller than before, judged from the seated person in the photo.

Fourth batch, RTX 4090 in a busy machine, 2026-12-30, old close version -> rich (computer / phone settings): Church Trap 5.9 -> 6.5 / 2.7 -> 3.3 ms; tree house 5.2 -> 5.8 / 3.2 -> 4.1; serpent 5.1 -> 5.8 / 1.7 -> 2.3. Driving up, that machine was slow with or without the close-ups (typical frame 54 ms without, 56 to 60 with at computer size; 43 and 38 to 43 at phone settings); the longest frames were no longer with them. Freed on leaving. No real phone.
Tree house: the house is a triangle with cut corners (doors, bay window), unlike the old hexagon. Not known: inside of the house, the back of the trunk door. Serpent: 41 vertebrae, one flame each. Not known: how each fire tray looks inside; horns lean towards the bend on both sides of it, as two photos show. serpent_fire.json changed with the model.

## Close-up light codes (last number in a material)
.15 cloth, .3 amber, .41-.47 thin red line without day glow, .47-.6 red, .6-.77 headlight, above .77 aqua glowing cord. Below .28 and .36-.396 are kept for "Build next wave of art".

## Not known or left out
- Jig: green lasers in the night photo, inside of the tanks, exact layout of the base beams.
- Balloon: how the ropes are fixed to the ground (plain stakes), the DJ gear is only a black outline, no people in the basket. Burner and rigging follow the camp's photo plus general balloon photos.

