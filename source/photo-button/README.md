# Picture button
A camera tab under the turntable (key P) while driving or on the art tour. It saves a picture of the game without buttons, up to 3 times sharper than the screen and at most 4096 pixels on the long side.

`python3 install.py <site>`, after the multiplayer install. Already in `site/` here; the script needs `photo.js` beside it (copy `site/photo.js` here). It adds two places in app.js.

- The same frozen moment is drawn up to 3 x 3 times, each shifted by a part of a pixel, and woven into one larger picture. No larger buffers are needed, so a phone's memory stays flat.
- For those drawings HDR, lens movement and shadow updates are off, and `fire.fr` is held still, or flames would look woven. The glow is worked out once, in the first drawing. Everything is put back afterwards.
- Phones that can share files open the share sheet. Computers save `playa-<car id>.jpg`.
- On a real iPhone 14 Pro: 1473 x 3204 pixels after a pause of 0.2 s, no reload after ten pictures in a row. See sample-iphone-14-pro.jpg. Not tested on a real Mac or Android.
- Software drawing shows a faint comb on wet ground. Real graphics cards and the iPhone don't (`tests/disp.py` measures it).
