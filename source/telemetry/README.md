# Anonymous notes from the game (telemetry)
The game sends small notes about how it runs to https://driveplaya.com/note. A separate Worker, "driveplaya-notes" (worker.js), stores them in Workers Analytics Engine, dataset `driveplaya_notes`, kept three months. Free plan: 100,000 notes a day.
The game's own Worker "driveplaya" is not touched: static files stay free. Two routes, driveplaya.com/note and www.driveplaya.com/note, send only that address to the new Worker.

## Hookup
`python3 install.py <site>` (again is safe; `<site> undo` takes it out). Adds notes.js, one import and `__app.carId` in app.js. index.html's source is unchanged, no new file on the host (it is bundled into app.js, +1.5 KB gzipped). Any place in the install order, since it only needs the quality switch.

## What is in a note
| field | meaning |
|---|---|
| kind | start, ride, left early (left while loading), failed (the page could not start), restart (sent at once after a crash) |
| visit | random number made when the page opens, gone when it closes |
| build | version of the game (from the script's name) |
| who | visitor, me (opened once with ?me=1 on that device; ?me=0 undoes it), test (automated browser, or ?test) |
| device, os, browser | such as iPhone, iOS 26, Safari 26; "Facebook app", "X app", "Instagram app" for links opened inside those |
| car, mode, quality | car id; row, show, drive or tour; auto, low, medium, high |
| before | how the page before in the same tab ended: crashed, picture lost (graphics memory), dropped in background, or empty |
| load | start: seconds until the start screen was up. left early, failed: seconds until then |
| seconds, fps, slow, longest, freezes | length of this stretch, average fps, 95% of frames took at most this many ms (250 = more), longest frame in ms, frames over 250 ms |
| mpx, scale | million pixels drawn, share of the screen's own sharpness in % |
| test | ms per frame in the game's own start test |
| since | seconds since the start screen was up |
| errors | count of script errors since the last note |
| country | added by Cloudflare |

A ride note goes out every minute (after 12 notes every five), when car, mode or quality changes, and when the page is hidden or closed. At most 60 per page. Sent only from driveplaya.com, never from the claude.ai artifacts.
Not sent: IP address, name, full browser name, screen size, where the visitor came from, anything that recognises them next time. In the browser: one mark in the tab (sessionStorage `artcars-open`), and `artcars-me` only on our own devices.

## Our own tests
Automated browsers (Playwright, Appium) are marked by themselves. A rented phone used by hand: open driveplaya.com/?test (add it to every link).

## Reading the numbers
Cloudflare connector, POST /accounts/{id}/analytics_engine/sql, text body. Columns: blob1 kind, 2 visit, 3 build, 4 who, 5 device, 6 os, 7 browser, 8 car, 9 mode, 10 quality, 11 before, 12 country; double1 load, 2 seconds, 3 fps, 4 slow, 5 longest, 6 freezes, 7 mpx, 8 scale, 9 test, 10 since, 11 errors.
How it runs for people, last day:
```sql
SELECT blob5 AS device, count(DISTINCT blob2) AS visits, sum(double2)/60 AS minutes, sum(double2*double3)/sum(double2) AS fps, max(double5) AS longest_ms, sum(double6) AS freezes
FROM driveplaya_notes WHERE blob1='ride' AND blob4='visitor' AND blob9 IN ('drive','tour') AND timestamp > NOW() - INTERVAL '1' DAY GROUP BY device
```
A note can take a minute or so to show up. "Crashed" can be wrong when someone duplicates a tab.

## Tests
Done 2026-12-31: whole game at computer and phone size in software drawing (notes arrive, no page errors, nothing sent before the start screen); small stand-in page for crash, lost picture, car change, freeze, leaving early. Cost per frame about 0.1 microsecond. Not checked: a real iPhone.
To take it all away: undo in the site, then delete the two routes and the Worker driveplaya-notes.
