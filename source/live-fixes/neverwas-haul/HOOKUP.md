# Neverwas Haul, reworked surfaces (live since 2026-12-31)
Same car, same size, lamps and driver's seat. To install: copy site/models and site/tex/cars; in app.js PACK set its new byte size and in load.js PICS its picture list (both in source/neverwas-haul.json); in cars.js its glow win 2.6 -> 1.35; add to N2_DUST in nextcars.js:
nevcream:.26,nevplank:.30,nevroof:.26,nevzinc:.26,nevband:.16,nevtrim:.26,nevcrest:.10,nevflag:.14,nevglob:.2,win:.12
(careful: `win` is shared by other cars). Then rebuild crowd.json, link and garage pictures.
Build: nevtex.py (needs unifrakturcook.ttf, Open Font License, at /tmp/fonts), then `bash car.sh neverwas-haul 1.5`.
