# Walking Pod v2: real metal and real footprints

Approved for the next version, 2026-12-31, 20:01 Pacific. Live since 2026-12-31.

Install on a copy of the site (made and tested on live-next/28-day-dust):
`NODE_MODULES=<folder with @gltf-transform and meshoptimizer> python3 install.py <site>`
It checks every spot first and writes nothing if one has changed. A second run stops by itself. The result was compared file by file with the tested copy.

Changed: world.js (ground reads the print map), app.js (3 small spots and the packed size), load.js (picture list), walkingpod.js, models/walking-pod.json, models/crowd.json (only the pod, other cars compared bit for bit), garage.webp (pod's tile). New: tex/cars/wpda_c, _n, _orm.webp.
Separately: hosted/walking-pod.bin for hosting, site/link-preview.jpg for hosting/previews/walking-pod.jpg. Car order matters: install.py puts the tile at place 8 in garage.webp.
Don't run the older walking-pod/source/install.py afterwards.

## Size
- Pod model, packed: 288,491 to 220962 bytes. Its own pictures: about 616 KB in 3 files (before: 9 shared ones, about 1.55 MB, which other cars still use, so a visitor who also loads those cars downloads about 550 KB more than before in total).
- Far view file: +32 KB as text. Code: +2 KB packed.

## Cost (software drawing only, same view)
- Pod: 11 draw calls to 4, 9 materials to 4; 22,947 to 25,643 triangles; time of a frame equal within noise. Measured before the last repaints, which changed only the pictures.
- Footprints: about 5% on a frame filled with ground beside the pod, nothing away from it. Map 2048 (phones 1024), one channel, about 5.6 MB (1.4 MB) of graphics memory. Redrawn when a foot lands.

Real graphics card (RTX PRO 4500, 1470x840 at 2x and phone size): the pod takes 0.8 ms of a 5.6 ms frame (before 1.0 of 5.7); at phone size 0.6 to 1.0 ms (before 0.8 to 1.0). Prints: 0 to 0.1 ms; redrawing the whole print map 0.3 to 0.6 ms, about once a second while walking and every 2.5 m. Separate page loads of the same version differ by up to 2 ms, so only compare within one page (source/gt.js, ge.js). Prints seen on this card in dry dust; mud only in software drawing.

## Footprints
Before, they were drawn into the tire track map, 6 cm to a dot (12 on phones), so an 18 cm by 4.5 cm foot was a faint smudge. Now each landing foot leaves one print in a fine map of 30 m around the pod (1.5 cm to a dot, 3 on phones): pressed floor, rim, short scrape. Wet ground: deeper, higher rim, water in the low spots, some spatter. They fade at the speed of the tire tracks; after rain they stay, like the tracks. Beyond the 30 m they become marks in the track map.

## Checked (software drawing)
Evening like the video, noon, dusk, night, sunrise, close-ups; driving, all views and the driver's seat; prints on a long walk with turns, in mud, at phone size; switching to another car and back twice at phone size.
NOT checked: a real phone or Mac.

## Gaps
No photo shows the pod at night, inside, or its sides and back in the rusted state; those follow the 2012 photos' construction in the video's rust. No photo of its real footprints either: their shape comes from the model's foot. From the normal view behind the pod the trail is mostly below the picture; turn the camera to see it.

