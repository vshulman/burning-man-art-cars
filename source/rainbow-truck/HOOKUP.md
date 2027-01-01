# Rainbow truck: package
The name "Rainbow Truck", "Maker unknown" and the caption are placeholders until the real name turns up.
RUN IT FIRST, before packages-37.sh: walking-pod/v3 then splices its pod into this crowd.json. After it, this install stops and writes nothing. Tested in that order on 36-before-size.

    python3 package/install.py <copy of a site folder>      # on a before-size folder, before patch-size.py and portos

Made on live-next/35-before-size. It stops without writing anything if a line isn't found.
It adds: cars.js entry, song "prism" (music.js), PACK, PICS, garage picture, HULL line in traffic.js, model (0.6 MB), 5 pictures (0.5 MB), nextcars.js and models/crowd.json.

Made to fit live-next/36-before-size (2027-01-01). Order: this, then patch-size.py, then portos.

Seven made-up riders sit on the bed: RIDE and rideAlong() at the end of nextcars.js place the bodies of people.js, no new download. install.py adds one hook each in app.js and night.js and four seat poses in lying.js. Another car can have riders with one more list in RIDE. They appear with the other people, some seconds after the page opens.
cars.js `dz`: start place moved 10 m out of the row, because the last place in the row faces a bank of toilets (app.js, SLOT).

Checked on 36 plus this package (full order), rented RTX 3090, computer and phone size: 20 scenarios of showcase/checks plus riders and film. Driving failed the first time (the toilets), passed after `dz`. Collision tests traffic, you, crowd: passed.
Speed at twice the pixels: 7 to 10 ms a frame on the card, riders on or off makes no difference beyond noise.
Paraluna at night logs "glMultiDrawElementsANGLE: Insufficient buffer size"; version 36 without this car does the same.
Not checked: a real phone or Mac.
Also seen: Titanic's End starts facing the same toilets in version 36 and gets stuck after 13 m.

Check before use
- nextcars.js and crowd.json REPLACE the site's own. They are from 35 plus this car. If either changed since, redo them: nextcars.js changes are all lines with `rbw` or `rainbow-truck`; crowd.json is rebuilt with source/rb.sh far.
- app.js gets a small change: a car without a source hides its source link (none is known here). The year is left empty.
- Link preview picture: link-preview.jpg (1200x630), copy it to hosting/previews/rainbow-truck.jpg. The id rainbow-truck also needs adding to the live link rule.

Files: source/ (rbwtex.py and rbwpaint.py draw the textures, rainbow.py builds, rb.sh installs into a test copy). No photo pixels in any texture.

Pictures: pictures/.
