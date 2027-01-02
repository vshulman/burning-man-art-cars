# Same look, less work for the graphics chip
`python3 install.py <site> [undo]`, before the size patch. Already in `site/` here. Not one pixel changes: 540 frames of three drives and 12 still views were compared.
1. The ground is drawn after everything else (world.js: renderOrder 900, depth test "less"), so its pixels behind cars, art and people are never worked out. The depth test must stay "less".
2. Switched-off lamps are skipped (lampsoff.js, computers only). It must run after the "lamps" patch in app.js and before the first material is built.

On an M1 Mac a frame is 12% shorter by day, 7% at night, 16% at night with a large car in view.

Tried and dropped: sky drawn last (slower on the M1), skipping lamps by distance in the shader (slower on the M1), a packed HDR picture (bands in the sky).
