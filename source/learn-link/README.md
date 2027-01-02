# "Learn more about Burning Man" links
`python3 install.py <site> [undo]` changes index.html and app.js. It is already in `site/` here.
- Loading screen: one line under "Better with audio", to https://burningman.org/black-rock-city/
- Credits: "Learn more about Burning Man: Black Rock City, First-Timer's Guide", and the list of cars is headed "Learn about mutant vehicles".
- All links open a new tab. Loading goes on in the hidden tab (`tests/hidden.js`).
- Nothing inside `#load` may have a CSS transition: app.js removes `#load` at the first `transitionend` it hears, also from children.
- On an upright phone Drive later stands where the link was. For 0.9 s after loading ends the fading screen keeps every tap, so a late tap doesn't start the drive (`tests/late-tap.js`).

Pictures: loading.jpg, credits.jpg.
