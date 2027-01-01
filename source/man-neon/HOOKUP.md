# The Man's night neon, after the photos of the 2024 Man (2027-01-01, second version)
Install: `python3 man-neon/install.py <site>` on a before-size folder or a finished one (edits man.js, world.js, app.js; replaces models/man-classic.json; no new file). Run once. Installs without conflict on 35-before-size and 36-before-size.
Close up: 367 thin tubes in yellow, pale blue and red instead of thick blue bars; the boards next to them catch their light; the light on the ground around the Man goes from blue to warm white. By day: unlit glass tubes, and thin battens (ribs, belt, head) that hold them. Wooden figure, size, hit radius and the Lantern Keeper are as before.
From afar: between 50 and 280 m the tubes blend to a brighter, cool blue-white (the head stays a little warmer), and a soft violet glow comes up around the figure (one see-through square facing the camera, manHalo in man.js). No steps or switches. Tubes never get thinner than a dot of the screen, so they don't flicker.
Cost: RTX 3090, 4320x2430, picture with the Man against without: 0.1 to 0.3 ms before, 0.1 to 0.3 ms after, at about 20, 90, 260 and 600 m: no measurable difference. Download +99 KB (135.8 to 235 KB, packed). Triangles 23k to 39k. Not measured on a phone or a Mac.
Checked on the card, on live-next/35: checks/card/check.js drive, back, takeme, tour, sky: 10 of 10 at computer and phone size. Glow measured over the filmed approach: rises and falls evenly, no pulsing. ?man=keeper was checked with the first version only. Not run on 36, only installed on it and read for syntax errors.
Not known: the back of the 2024 Man. Assumed to be like the front.
Fitted, not copied: the game's figure has a narrower waist and a smaller head than the real one.
Also shows the old blue Man if it is in the picture: poster.webp, link previews, videos. Not checked.
Picture 6 is an enlarged cut-out.
Rebuild: source/tubes.py <out>, then source/pack.mjs <OLD man-classic.json> <out> <new file>; put the packed size into size.txt.
