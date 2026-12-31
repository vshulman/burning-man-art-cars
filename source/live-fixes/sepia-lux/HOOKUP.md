# Sepia Lux, new daylight look (live since 2026-12-31)
New: white cloth with sewn seams and puckers, black and silver striped cloth around the eyes and between the fins (photos 06, 09), white speakers (photos 06 to 09), wider fins, clear mirror eyes. Night light unchanged, seams now show in it.
Pictures drawn from noise (source/septex.py), no photo pixels.
## Install, on a fresh copy
1. Copy site/models/sepia-lux.json and site/tex/cars/sep*.webp.
2. load.js PICS['sepia-lux']: `pics` in source/sepia-lux.json. app.js PACK: its `bytes`.
3. nextcars.js N2_DUST: add skin:.16, eyed:.06, holo:.62, sepzeb:.08, sepwht:.14.
4. app.js, shader `skin`: replace `diffuseColor.rgb*=mix(1.,.22,smoothstep(0.,.25,emissiveK));e=c*emissiveK*` with `float fs=mix(.45,1.,smoothstep(.10,.40,diffuseColor.g));diffuseColor.rgb*=mix(1.,.30,smoothstep(0.,.25,emissiveK));e=c*fs*emissiveK*`.
5. Rebuild models/crowd.json, garage picture, link picture.
Download: 465 KB model (was 686) and 86 KB of pictures.
