# Garage grouped by kind of car
Install on a site copy: `python3 install.py <site folder>` (version 37 or later, tested on 37-new-year-batch). Edits garage.js, index.html, cars.js, adds kinds.js; writes nothing if a spot has changed or it is already in.
- kinds.js: the group names and their order. kinds.json: which car goes where.
- New car: add `kind:'<id>'` in cars.js. Without one it still shows, at the end under "More cars" (new wording, never visible while every car has a kind).
- Names stay at the top while scrolling and jump to the group; all cars stay on one page. Within a group, oldest first, no year last.
- The garage now opens at the top, no longer scrolled to the current car. The arrows, lineup and garage.webp keep the cars.js order.
- Tests: test/go.sh, test/shot.py (390x844, 1440x900; also 844x390, 1000x800). Passed in Chromium, no real iPhone.
- Pictures: by-what-you-see.jpg.
