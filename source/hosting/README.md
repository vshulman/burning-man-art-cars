# Hosting
These scripts build and upload the copy of the page at https://driveplaya.com, which runs on Cloudflare as a Worker with static files only.

## Build
Copy this folder somewhere outside the repository, run `npm i`, then `node build.mjs <copy of site/> <out>`. It bundles three.js and the fonts, turns the models into `.bin` files, puts a content hash in every file name, and adds the link preview. It stops with an error if the page has changed in a way it does not know. `node look.mjs <out> <prefix> '<jobs>'` takes pictures offline.

## Upload
1. `node upload.mjs manifest <out>` prints the file list.
2. Start an assets upload session for the Worker through Cloudflare's API with that list, and save `{account, jwt, buckets}` as `ses.json`.
3. `node upload.mjs send <out> ses.json` sends the files and writes `done.jwt`.
4. Update the Worker with `done.jwt`, then delete both files. Never commit them.

For some seconds after a deploy a new file can answer 404, and browsers could keep that answer for a year. So deploy updates twice: first the old `index.html` with the old and new files, then the new `index.html` once `node gate.mjs <out>` says that every file is there.

## Check
`node live.mjs` opens the live page at desktop and phone size, and `node same.mjs <upload folder>` compares every live page with that folder. `node late.mjs <out> <seconds>` tests a visit where the main script arrives late.

## Two pages
`/` is the full playa, built from `site/`. `/cars` is the earlier version with only the cars, built with `--page cars`. Both share the `a/` folder, and `/art` redirects to `/` with its query, so older links keep working.

## Link preview per car
Apps that show link previews run no scripts, so each car has its own static page, `c/<id>.html`: the main page with that car's picture and title. A Cloudflare rewrite rule (`rule.json`) answers `/?car=<id>` with that page, and visitors keep the address they opened.

- `build.mjs` makes the `c/` pages and `rule.json` for the main page. After any change to `index.html`, upload the `c/` pages from the same build, or car links open an old version.
- Upload order: with the old `index.html`, also keep the old `c/` pages, and bring both new ones together.
- Add a car to the live rule only once its `c/` page answers, and take it out before you remove the page.
- Test with `node cartest.mjs <out>` before, and `node cartest.mjs https://driveplaya.com` after.
- The pictures are in `previews/`, and its README explains how to make one for a new car.

## More tests
- `node spot.mjs <out | https url> <picture> <path?query> [bars]` opens one link and takes a picture.
- `node menu.mjs <out | https url> <picture prefix> [phone]` tries Find art and the phone menu.
- `node dino.mjs <out | https url> <picture> [phone]` checks that Doloresaurus comes out at night and is gone by day.
- `node near.mjs <out | https url> <picture> <big-rig-jig|looners-balloon|rain> [phone]` drives up to a piece and checks its close-up files.
- `node lost.mjs <out | https url> <picture> [phone]` takes the 3D picture away during the art tour; the page must come back by itself.
- `node night.mjs <out | https url> <picture> [phone]` switches through many cars at night; every frame must finish.
- `node place.mjs <out | https url>` opens an old and a new shared spot, and checks the link that Share gives.
- `node signs.mjs <out | https url> <picture> [phone]` presses the hanging signs with real clicks: the art tour, then Drive.
- `node fire.mjs` waits for the Fire button on a finished build and presses it.
- `node start.mjs <out | https url> <picture prefix> [phone]` takes pictures of the start screen from the first moment it shows.
- `node back.mjs <out | https url>` drives other cars, then goes back to ones driven earlier. Run it for every version: no error is allowed, and the "cars that wore the ground" list must not be empty.
- `node after.mjs <out | https url> <picture prefix> [phone]` presses Drive and watches the loading line come and go.
- `node quality.mjs <out | https url> <picture prefix> [phone]` picks Low, High and Auto on the picture quality switch, then opens the menu with the gear.
- `node steady.mjs <out | https url>`: turns the camera by finger while the page's scroll flips, as iPhone Safari does. The camera must not go back and forth. Versions before 15b fail here.
- `node porto.mjs <out> <picture prefix> [name] [time] [heading] [x,z]`: pictures of the portos in the built site. `day 12:00 270 84,-113` faces the row near the Man.
- File names in the code must be written `'tex/name_'+k+'.webp'`. build.mjs refuses a name in backquotes with `${k}` in it (happened with portos.js).
- `node dust.mjs <out> <picture> [time]`: drives straight for a few seconds and takes a picture of the dust trail (45 s).
- `node pod.mjs <out | https url> <picture prefix>`: walks the Walking Pod for 120 steps by day, takes a picture and lists its files. errors must be []. Run it alone.
- `node jump.mjs <out | https url> <picture> <hour, as 12:00> [phone]`: presses "Take me there" twice; the picture must open again each time and not be dark. errors must be []. The loading moment lasts up to 12 s.
- `node cred.mjs <https url> <picture>`: opens the Credits page at phone size and prints its first words; errors must be [].
- `node bankn.mjs <https url> <picture prefix>`: pictures of the rolling dust at night.
- `node songs.mjs <https url> <picture prefix> [track name]`: opens the garage, then picks a recorded song on the live site; it must load and play.
- `node storm.mjs <https url> <picture prefix>`: opens the dust storm by day and takes a picture after 25 s of game time.
- `node ride2.mjs <https url> <picture>`: two pages open the same ride link and drive. They must see each other. [How the connection goes online](RIDE-STEPS.md).
- `node guest.mjs <https url> <picture>`: a driver, then a guest who opens the ride link, is asked on the loading screen and rides along (about 2.5 minutes).
- `node photo.mjs <built folder or https url> <picture.jpg>`: drives on wet ground, presses "Take a picture" and saves the file the page offers.
- `node art.mjs <https url> <picture.jpg> <art id> <x> <z as in art.js> <distance> [time]`: a picture of one art piece up close.
- `node see.mjs <built folder or https url> <picture.jpg>`: the crowd at the new Mayan Warrior at night, seen from close by.
- `node wearfast.mjs <out>`: checks that a parked sound car wears the ground, without drawing, so it is quicker and steadier than back.mjs.
- `node dancers.mjs <https url> <picture.jpg>`: counts the people who dance in the picture at the Mayan Warrior Galaxyer at night, and takes one picture.
- `node burnload.mjs <out | https url>`: starts the burn night tour without drawing and lists the files it fetched (8 expected, about 7 minutes).
- `node limit.mjs`: checks the 30 mph limit and its switch in the settings.

## Burn night files
`build.mjs` packs the `burn/` folder: its scripts go into the one script, and .json and .bin into `a/`. The .bin files are gzipped (9.7 MB becomes 3.5 MB) and unpacked in the page. The code must name them in full (`'burn/man.bin'`), and exactly one place may read a .bin.

## Songs that are not here
The page knows four recorded songs, `music/dust-caravan.mp3`, `alkali-noon.mp3`, `long-shadows.mp3` and `mirage-engine.mp3`. They are left out of this repository. `build.mjs` stops with "the page asks for music/..., which is not in the site folder" without them. To build, put your own recordings there under those names, or take the four entries with `file:` out of `site/music.js`.

`bash pack.sh <site> <previous upload folder> <new upload folder>` builds the page and adds the older files, so open pages keep working.
