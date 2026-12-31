# Worn ground under parked sound cars: Crust and ripples (2026-12-31)
Install once on a site copy: `python3 wear.py <site folder>`. It stops and writes nothing if a line it edits has changed. Changes app.js, world.js, tracks.js. No new files, no new texts.
Order: works before or after playa-size/patch-size.py. Applied cleanly to live-next/9-before-size and 10-before-size; the same edits also to 9-tour-and-mac and try-out/site.
Tested in software drawing on 10-before-size plus this plus the size patch, computer and phone layout: marks only while parked, none while driving, dust map healthy, no page errors.
Cost, RTX 4090: about 0.2 ms a picture at computer settings (3x pixels), none seen at phone settings. Belongs on no speed list, it is an added look. Not measured on a real Mac or phone.
Undo: set WEAR.q to 0 in app.js. Older attempts (../wear.py, ../options/wear.py) must not be installed.
