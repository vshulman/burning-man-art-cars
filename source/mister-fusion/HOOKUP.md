# Mister Fusion ("Steel Lattice") hookup
1. Copy models/mister-fusion.json to site/models/ (7.4 MB, 123k triangles).
2. Paste cars-entry.txt into site/cars.js right before the `ghost` entry (years stay in order). No other file changes: it uses existing glow names (lamp, glow), no fire, no action button.
3. Rebuild: fusion.py + shipf.sh in source/ (shipf bakes shading at .7 m rather than 1.6, which suits the open tubes).
Tested on a copy of site/ taken Dec 29 21:42 UTC with software rendering only: lineup, day, sunset, night, phone, driving and steering, no page errors. Frame rate on a real card not measured.
Shared bug found: B.tube in source/lib.py winds faces inward, so tubes bake at the darkest value and look near-black. fusion.py works around it (class B3). Other cars that use b.tube may have the same dark tubes; not checked.
No photo of: straight back, underside, top. Engine and back axle are plain; the split of 16 mufflers into two banks is read from side views.
