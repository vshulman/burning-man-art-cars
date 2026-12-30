# Fast arrival (2026-12-29)
First visit, cloud card (RTX 5080), driver shader cache off, simulated networks:
| | before | after |
|---|---|---|
| home, 50 Mbps / 20 ms | 8.8 s | 3.5 s |
| phone, 9 Mbps / 90 ms, processor 3x slower | 15.7 s | 6.5 s |
| downloaded before the scene shows | 13.1 MB | 3.9 MB |
| graphics memory on a phone after visiting all 15 cars | 1414 MB | at most 225 MB |

A real phone's graphics chip builds shaders slower than the test card, so expect longer there.

## Install (on a copy first)
1. Copy load.js, poster.webp, tex/* and models/* (all 16, playa included) over the site's.
2. `python3 patch3.py <site>/` once. It edits app.js and index.html, stops with an error if a text it needs has changed, and must not run twice. Steps 1 and 2 go live together: the new models are compressed and the old code can't read them.
3. No longer used: poster.jpg and the three old ground/puff pictures.

## What it does
- boot(): downloads start at once, ground and sky are made meanwhile, every shader is handed over before the first is used.
- Models: `{"glb": base64 of gzipped .glb}` with meshopt geometry. Needs three's meshopt_decoder.module.js; the hosted site needs 'wasm-unsafe-eval' in a CSP.
- `<meta name="models" content="json">` in index.html: "bin" fetches models/<car>.bin (files in showcase/packed/). The two preload lines must match the form.
- PACK in app.js holds the packed sizes for the progress. A new or changed car needs packing and its line there; without one it falls back to `size` in cars.js.
- Progress per car: caps[i].p(percent), caps[i].ready(), caps[i].fail(). New and optional: caps[i].idle(), called when a phone gives a car's memory back (show it as not loaded; it loads again when picked).
- Touch devices: car pictures at 512, about 4 cars held at once (KEEP).

Tests: first.js (time to the scene), all.js (every car, errors, graphics memory).
pack-models.mjs packs a .glb; gzip the result.
