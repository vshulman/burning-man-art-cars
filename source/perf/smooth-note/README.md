# A note and smooth first seconds (computers only)
    python3 install.py <site>        # on version 46, before its size patch
    python3 install.py <site> undo   # gives back identical files

Already in `site/` here. It changes load.js, app.js, ahead.js, art.js and index.html, and adds uber.js. No new pictures or models. Phones keep their start exactly.

What it does after the first Drive
1. 8 seconds in which only what is about to appear is loaded. Driving is as smooth as before the loading starts.
2. Then everything near is loaded: art within 400 m, distant cars, people. "Loading playa..." stays, with a second line, until all of it was drawn and 1.5 s went by without a hitch, 45 s at most. The bar is full when everything is there.
3. Then a minute in which nothing is loaded, except what you come near (art within 300 m, a car you stop next to) or ask for (another car, "Take me there", the tour, Burn night).
4. Then the far art, costumes, toilets and detailed cars come in one at a time, as before.
All light patterns of the distant cars are in one shader (uber.js) instead of about 50. Same look.

`?ease=0` in the address gives the old start, for comparing.
What you give up: art farther than 400 m and toilets arrive up to a minute later on a first visit.
