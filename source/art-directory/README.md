# Find art: a directory of the art on the playa
In the shared site since artifact version 1798675569-3617, do not install again. Installer: `python3 install.py <site folder>`. Edits index.html, app.js, map.js, link.js, copies directory.js and art-cards/ (22 pictures, about 165 KB, loaded only when the page is opened). Writes nothing if a spot has changed. Made and tested against showcase/site of 2026-12-30 23:20 UTC (with the iPhone bars fix, Embrace, Dance Dance Immolation).

- "Find art" stands under the Share button, on phones too. It opens a page with every piece that has a name, by year; while driving each also shows how far away it is.
- Take me there (or a press on the picture): a short dip to black, and your car stands beside the piece, far enough back to see it. Starts driving if you weren't, ends the art tour.
- Guide me: an arrow and the distance in feet while you drive. The arrow is relative to the camera, so it points where the piece is in the picture. The minimap gets a ring and a dotted line. Ends by itself about 9 m from the piece ("You're here"), or with the cross.
- Adding a piece: nothing to do in the code, PIECES in art.js is the list (name, year, by, x, z, rad, h). It needs a picture, art-cards/<id>.webp, 400x300; without one the card shows only words. Add a line to test/views.txt (id:hour:azimuth:distance:eye height:look height:lens), then `VIEWS="<line>" SITE=<site> node test/run.js q test/pic.js 800 600 0 '?still'` (writes ~/out/art/<id>.png) and `python3 test/cards.py ~/out/art art-cards`.
- The red hooded figure is left out: it has no name. The Man and the Temple are not listed either.
- New words: Find art, Art on the playa, 22 pieces, Take me there, Guide me, 900 ft (away), You're here, Close. For screen readers: Guiding you to ..., Stop guiding, Take me to ..., Guide me to ...
- Cost: no new 3D objects, no shaders; the arrow is plain page graphics.
- Tests: test/ui.js (every button, all jumps, a whole guided drive), test/jump.js (jumps for a chosen car and camera), test/sm.js (small screens). Software drawing at 1280x720, 390x844, 844x390, 320x640, 768x1024; not tried on a real phone.

## Phone menu, in the same install.py
Screens up to 820 wide or 560 high (phone.css, phone.js). Computers are unchanged apart from "Find art".
- On screen: back arrow, small map, time and weather, the car selector (as before), and one arrow at the right. It points left, and right when the menu is open.
- The menu slides in from the right as plain text without a background: Find art, Share, Camera, Track, Music, Sound, Lights, HDR (only on such screens), Max graphics, Art tour, Settings, Credits. Dots: orange is on, hollow is off. Each row presses the hidden computer button.
- On screens under 790 high Fire, or the car's name in the lineup, hides while the menu is open, since the list needs the room.
- iPhone bars: with class `under` the back arrow is position:absolute, so nothing is fixed near the edges (test/un.js).
- The guide on phones is only an arrow and the distance. Tap it to stop, or "Stop guiding" on the art page. The speed sign rests beside the map.
- Tests: test/ph.js (layout overlaps, every row), test/ex.js, test/sg.js at 390x844, 844x390, 320x568, 768x1024. preview-phone-menu-2.jpg is current; preview-phone.jpg and preview-phone-menu.jpg show older layouts.
- install.py finds its spots by text; try it on a copy of the newest showcase/site first (the build thread was changing app.js that day).

## Drawer for every screen. the owner picked the handle at the edge (17:33 Pacific); handed to the build thread
The phone menu also on computers, "Stop driving" is "Exit" there, Share and Find art inside the menu. Two looks, the owner picks: a handle on the right edge halfway down (drawer/menu-edge.jpg), or "< Menu" under the weather (drawer/menu-label.jpg).
Install on a site that already has Find art (1798675569-3617 or later): `python3 drawer/install.py <site folder>`, with `--label` for the second look. It swaps the phone.css part of index.html, copies phone.js, and fixes where the share note stands. The old install.py is not needed again.
Camera, Track and HDR rows show on phones only; computers keep those icons. Tests: test/pc2.js (computers), test/ph.js, test/un.js (iPhone bars), test/pc.js (pictures).
