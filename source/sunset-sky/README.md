# Sunset sky: real clouds, glowing rims, warm haze at the mountains

Install, once, on a copy: `python3 install.py <site> [1|2|3]`
- 1 scattered evening clouds
- 2 cloud bank over the sunset with glowing rims (default, closest to the reference photo)
- 3 heavy broken sky

Changes sky.js, mud.js (one line, wetSky) and app.js (import line, applyTime's tint and main light, shade(), glare()). No new files. Every spot must be found exactly once, otherwise nothing is written. Spots found on 35-dust-mud-and-lights, on 36-before-size and on try-out/site of 2027-01-01.

What it does
- Clouds: their thickness is drawn once at the start into a picture all around (4096 x 1024, phones 2048 x 512; solid cloud and thin ice cloud). Per pixel only three reads and two small noises are left, in place of 15 noise layers. Light: thin edges near the sun glow, thick parts stay dark, the side facing the sun is lit, and clouds keep color a little after the sun is gone.
- The sun's disc and its glare are covered by thick cloud.
- Haze in front of the mountains: color and amount per direction sit in the lowest rows of the small sky picture, which nothing read before. Only things more than 350 m away get it.
- Looking into a low sun the camera closes a little (app.js glare()), so figures go dark and clouds keep color. It depends only on where you look, no delay.
- Ground textures, dust storm and people are not touched. In a dust storm the clouds fade as before.

- While the sun is behind a cloud its light on the ground is up to 22 % weaker and the shadows are up to 40 % paler. Where the clouds are is read back once from a tiny copy of the cloud picture (256 x 64), without waiting for it. Off in a dust storm and with a high sun. The value sits in key.userData.sh; whoever sets key.shadow.intensity should multiply by it.

If the dust storm package also changes sky.js or `uStorm`: install this one first and look at both together.

Measured on a rented RTX 5080, 2880 x 1800, option 2: the sky alone 0.18 ms against 0.24 ms now; whole frame within noise (about 1.7 ms both). Drawing the cloud picture takes about 1 ms, once. No real Mac or phone measured.

Checked on a rented card, option 2 on version 35, computer and phone size: driving, night, rain, day, car switching twice, take me there, art tour. With the softer shadows: 8 of 8 again (RTX A4000, drive, back, take me there, tour, both sizes), with crowd-fix in.

crowd-fix/install.py <site> (only lying.js, once): a bug that is live today and has nothing to do with this sky. The gate in load.js holds a mesh back for some frames while its shader is built, but three still calls onAfterRender, and there the crowd at Paraluna draws itself with whatever was set up last. The driver refuses that ("glMultiDrawElements: Insufficient buffer size"). At Paraluna at night, phone size: 47 and 41 errors without this sky, 16 and 58 with it, 0 with the fix. Test: tools/err.js.

Installs in any order with moon-phases/ and dust/bank/ on 36-before-size (syntax check only for all three together).

## drift/ : moving clouds
`python3 drift/install.py <site>`, once, after `install.py <site> 1`. Changes sky.js and app.js, no new files. Goes in with moon-phases/ and dust/bank/ (syntax check).
- The clouds go round the sky once an hour (0.1 degree a second, CLDV in app.js), the thin high ones at about half that speed. They turn around the point overhead, so straight up it looks like slow turning.
- Every visit has another layout (400 of them, by chance; 20 looked at as maps, 5 in the game). `?clouds=7` in the address gives a fixed one, for pictures and tests.
- When a cloud passes the sun, light and shadows follow, without working out the sky again.
- Cost, RTX PRO 4500, 2880 x 1800: sky 0.20 ms with and without, whole frame 1.6 to 1.8 ms with and without. No real phone or Mac.
- Check with crowd-fix in, option 1: 8 of 8 passed (drive, back, take me there, tour, both sizes).

## rims/ : gold edges
`python3 rims/install.py <site>`, once, after `install.py <site> 1`, before or after drift/. Changes sky.js and one line of app.js. Installs on 37-before-size in both orders.
- Thin gold line where a cloud ends, strongest on the side to the sun and within about 15 degrees of it, orange further off, gone at about 45 degrees. Only in some places, and it moves with the clouds. Wisps near the sun glow, thick middles are darker. Only with a low sun: noon and night are as before, 18:24 almost.
- A cloud in front of the sun also takes away part of the glow around it.
- Cost, RTX A4000, 2880 x 1800: sky 0.45 ms against 0.41 ms, of a frame of about 4 ms. Measured before the last change of colors, which adds no work. No real phone or Mac.
- Check with drift and crowd-fix in, on version 35: 8 of 8 passed (drive, back, take me there, tour, both sizes).
