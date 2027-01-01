# Preview picture per car
<id>.jpg are 1200x630, made from the page itself in software drawing, no rented card needed. BAAAHS uses ../preview.jpg.
New car: add it to P in tools/mk.py (which car stands behind, who breathes fire), render, save <id>.jpg here, add its line to shots.json, then build as usual: ../carpages.mjs makes its page and rule.json.
Render (paths assume ~/w with a COPY of showcase/site): patch.py <copy>, film.js into the copy, two small edits in the copy only (uBeat fixed at .45 in app.js while __app.film is set; k=3, hold=-1e9 in baaahs.js for the violet sheep), mk.py, `node og.mjs film big shots.json <ids> 1200 630 2`, fin.py. About 90 s for four cars.

2027-01-01: open the page with `?still&gate=0&car=...` in og.mjs. Without gate=0, versions since the one-at-a-time shader loading leave parts of a car out (Walking Pod had no gold panes). All 31 live pictures were looked at that day: only the pod was broken. Correct ones: walking-pod/v3/site/link-preview.jpg (with pod v3) or walking-pod/link-picture-fix/walking-pod.jpg (pod v2).
