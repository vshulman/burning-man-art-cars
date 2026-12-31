# Abraxas, new cloth surface (live since 2026-12-31)
Same shape, head tilt and golden orange. New: satin copper cloth with sewn ribs, puckers, folds, dust; stuffed cushions instead of boxes; matte black lip and mouth.
All pictures are drawn from noise and the model's own shape (source/abxtex.py). No photo pixels.
## Install, on a fresh copy
1. Copy site/abraxas.js, site/models/abraxas.json, site/tex/cars/abx{a_c,a_n,a_orm,t_n}.webp. abx_n.webp is no longer used.
2. load.js, PICS['abraxas']: use the `pics` list in source/abraxas.json. app.js, PACK: use its `bytes`.
3. Rebuild models/crowd.json (far.mjs), garage picture and link picture.
Download: 929 KB model and 0.42 MB of new pictures; before 964 KB and 0.07 MB. Only when this car loads.
## Rebuild
abraxas.py (writes out/abx_uv.pkl), then abxtex.py, then car.sh abraxas 1.5 (ab.sh does all three with TEX=1).
## Checked in the software renderer
Day, evening, night, front, rear, deck, close up. Not checked: real graphics card, phone, driver's seat, far version.
