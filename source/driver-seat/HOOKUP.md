# Driver's seat views
Only app.js and cars.js change (diffs beside this file, made against the shared site of 2026-12-30 14:16 Pacific). If the site moved on, apply the diffs, don't copy the files over.
- cars.js: new `seat` (the driver's eyes) for 13 cars, and `cut` for the 9 whose windscreen is solid in the model: m materials, b box [x0,x1,y0,y1,z0,z1] with z counted on both sides, a slope, d/k lights to dim from the seat.
- app.js: finish() adds a small discard to those materials only, switched by rig.uCut. camera() turns it on for your own car in the Driver's seat view only, never on the art tour. From outside nothing changes.
- A new car: put `seat` about .5 m behind and .4 m above the `steer` empty. If the view is a wall, find the pane with tests/ and add `cut`.
- Tested on the real page in software rendering: all 20 cars at 18.4 h, 10 at night, 4 driving and then switching view (cut switches off). Frame rate on a real card not measured.
