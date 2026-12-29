# New fire (flame.js): hookup
Base: page version 1798577081-7b29. Works as one scripted patch, tested on that base.

1. Copy `site/flame.js`, `site/noise3.js`, `site/models/flame.json` (3.5 MB, loads in the background after start) into the site.
2. Run `python3 source/patch.py <site folder>` on a copy. It edits app.js, glow.js, index.html by exact text match, stops with ('missing', ...) if a line has changed, and deletes vfire.js, fire.js, firemeta.js, tex/fire0.jpg, tex/fire1.jpg.
   What it changes in app.js: imports; depthTexture on the composer target (skip that line if the dust work already added it, there must be only one); a Flames object and its pass; the fire light and reflection block in the car shader (uFB/uFP now carry flame data, new uniform uFG); fire(dt) and burst() replaced by valves; the Fire style button and F key removed; Performance > Fire detail now sets steps 12/18/26 and the fire's own resolution.
   glow.js: the mirror also draws layer 2 (fire).
3. Pass order: RenderPass, dust pass (needsSwap false), then fl.pass (needsSwap true), bloom, grade. The patch inserts fl.pass at index 1; insert the dust pass at index 1 after that.
4. Fire lives on layer 2 and is drawn by its own pass, so the main camera must not enable layer 2.
Rebuild the flame: source/jet.py (needs an NVIDIA card and torch, 17 s) then source/pack.py. Settings used: V0=20 DV=1.0 BU=14 CO=1.3 CF=.35, seed 11, 97 frames.
