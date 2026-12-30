# Soft ground edges for the drifting dust
Cause: class Drift (fx.js) draws upright sheets planted at y=-0.15; each foot is a straight line on the ground that fades over only 7% of the sheet's height.
**1 is used for everyone, with 3 as a setting (2026-12-30).** `hook.py` (no arguments, run once inside the site folder) now installs only those two; 2 is gone. Setting: Settings > Advanced > Wind dust, Soft / Full, remembered; computers only, phones always get Soft.

Tried: styles, switch live with `__app.drift.set(i)`: 0 old, 1 same sheets thinned by the air left behind them, 2 half-ellipsoid banks (closed-form thickness), 3 one low-resolution walk through a layer, sharing kickup.js's buffer and upscaler.
Based on showcase/site of 2026-12-30 (artifact 1798616369-26a0).
No real phone or Mac tested. First-visit shader preloading was not checked for the new materials.
Cost on an RTX PRO 4500 at 5x pixel ratio, sunset with El Pulpo, about 14 ms a frame: 1 and 2 no measurable change; 3 +1.1 ms (about 0.5 ms when wheel dust is already being drawn).
Checked at sunset, at night with fire, dust storm, low camera.
