# Walking Pod v3: repainted from the newer video


Install on a copy that already has v2: `NODE_MODULES=<folder with @gltf-transform and meshoptimizer> python3 install.py <site>`. Installed and compared file by file on 35-dust-mud-and-lights; also runs on 35-before-size. A second run stops by itself.
Changed: app.js (only the packed size), models/walking-pod.json, models/crowd.json (only the pod, other cars compared), tex/cars/wpda_c, _n, _orm.webp, garage.webp (tile at place 8). No new files. walkingpod.js and the footprints are untouched.
Separately: hosted/walking-pod.bin for hosting, site/link-preview.jpg for previews/walking-pod.jpg.

## What is new, all from the video
- Round window under the belt is a speaker: pierced plate in a polished ring. The orange and green cells in v2 were a wrong guess.
- Leg faces: rust-orange and grey-brown steel, white specks in lengthwise rows, one larger bare patch on some, weld bead along the edges. Leg sides: dried mud, torn off in places, dark runs.
- Bigger pale bolts at the joints, drive wheels with chain and rust-red center, blue-green motor, pale hose, olive seams with small screws on the lower body, gold panes warmer and shinier.
Left out: the loose solar panels at its feet.

## Size and cost
Model packed 220,962 to 220,103 bytes, pictures about 616 to 619 KB, triangles 25,643 to 27,731, draw calls and materials as before. Not timed on a graphics card.

## Checked, software drawing only
Evening at the video's angles, noon, dusk, night, sunrise; driving and all four views at computer and phone size; to another car and back twice at phone size. NOT on a real phone or Mac, not after rain.


8 s, same camera, no video frames of the real pod in it.
The link picture of v2 had no gold panes: in ?still mode the one-at-a-time shader gate never moves on. Render link pictures with ?still&gate=0. The normal page is fine: in another car first, then the pod, dome complete 6 s later in software drawing.
