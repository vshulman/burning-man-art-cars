# Hooking up Don't Panic (2026)
Tested 2026-12-29 on a copy of the shared site plus the per-car songs patch: day, sunset, night, lineup, driving, deck view, phone layout, song, "Change face". No page or shader errors. Software rendering only, so frame rate is unmeasured. 88,833 triangles, 4.9 MB packed.
1. Copy `dontpanic.js` to the site and `models/dont-panic.json` to `site/models/` (already packed: meshopt + gzip). `packed/dont-panic.bin` is the same for the hosted form.
2. `python3 source/dontpanicpatch.py <site>`. Edits app.js (eight small places), puts the car last in cars.js (2026), and adds its song `guide` to music.js if the per-car songs are in. Without them it borrows `galaxy`; run the songs patch first if you can. It prints anything it could not place and refuses to run twice.
3. Add `'models/dont-panic.json':4939319` to PACK in app.js.
4. Icon: `icon.png` (720x540, clear background). Put it in out/icons/ and run iconpack.py, or take the `dpscr` line from source/icons-with-dont-panic.py.
Check any "All 15" wording that is not counted from CARS.
Every material and searchlight name starts with `dp`; lights and faces are in dontpanic.js. The seat view stands on the roof deck.
Rebuild: tex_dp.py, then `ship.sh dontpanic dont-panic` with the bake distance at 1.2.
Left plain, no photo: left side, back, back of the head, straight front, inside. The three searchlights come from a night photo; that two of them sit on the head comes from the crew's drawing.
