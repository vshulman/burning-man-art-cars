# Walker that shows as shoes only (2026-12-31)
Separate from the far cars patch. Not in showcase/site.

**What you see:** one of the ten people, the one in a robe, shows from a distance as two boots, a belt and a scrap of scarf with no person. On phones that starts 9 m from the camera, on computers 30 m (54 m on Max), so the art tour's high camera shows it often. It is in the live version too: my change does not cause it.

**Cause:** in models/people.json the third (far) level of detail of `robe` is broken as stored: 1,176 triangles, a third of them with no area, and the robe, body, head and arms are missing. The near and middle levels are fine. The code is fine. (Blender's decimate went wrong for this one person when the file was made; source/make.py in showcase/people.)

**Repair:** `fix-robe.mjs` builds a new far shape from the middle level (949 triangles, 926 points) and writes it into the same place in the file, so nothing else in the file moves and people.js needs no change.
- Either copy `people.json` from this folder over `models/people.json` (made from the file in showcase/site as of 2026-12-31 06:20 UTC, checked identical at 07:48 UTC),
- or run `npm i meshoptimizer` and `node fix-robe.mjs <site folder>` (`node fix-robe.mjs <site folder> undo` puts the old file back; it keeps `models/people.json.before`, remove that before publishing).
- If the hosted site uses a people.bin made from the same data, it needs rebuilding from the new json.
- File size: 3,122,679 to 3,127,022 bytes (+4 KB).

**Pictures:** robe-before-after.jpg (zoomed in), four-people-before-above-after-below.jpg (phone size, far level forced). Made with software drawing, `node test/run.js <site> phone test/folk.js`.

**Also seen, not changed:** the kilt person's far shape has 23% empty triangles but looks whole.
