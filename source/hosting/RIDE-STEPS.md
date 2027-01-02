# Riding together: how the connection goes online
The page is the normal site. The connection is a small Worker of its own, `driveplaya-ride`, made from `source/multiplayer/worker.js`.

1. Worker: PUT /accounts/<account>/workers/scripts/driveplaya-ride as FormData
   - metadata: `{main_module:'worker.js',compatibility_date:'2026-10-01',bindings:[{type:'durable_object_namespace',name:'ROOM',class_name:'Room'}],migrations:{new_tag:'v1',new_sqlite_classes:['Room']}}` (migrations on the first upload only)
   - worker.js as `application/javascript+module`
2. Routes, POST /zones/<zone>/workers/routes, twice: `{pattern:'driveplaya.com/room/*',script:'driveplaya-ride',request_limit_fail_open:true}`, and the same with www. Two more the same way for `driveplaya.com/ride/*` and www: they give shared links their preview.
   Check: /room/abcdefghij without an upgrade answers 403 (no Origin) or 426 (with Origin), and /room/x answers 404.
   /ride/abcdefghij answers 200 with "Ride with me on the playa" in og:title, and /ride/x goes to the front page.
3. `_redirects` in both uploads of the site (new files first, then the new page) gets the line `/ride/:code /?with=:code 302` beside the ones for /art and /bars. A redirect, because the page's files have relative addresses, which would break under /ride/. The Worker answers first; this line takes over when its free daily quota is used up.
   The preview picture's address is written into worker.js (`PIC`). Keep that file in every upload, or change `PIC` with it.
4. After the switch: /ride/abcdefghij goes to /?with=abcdefghij, and two browsers see each other: `node ride2.mjs https://driveplaya.com`. `node guest.mjs https://driveplaya.com <picture>` checks that a guest gets from the link into the friend's car. /cars, /art?car=baaahs and /?car=baaahs work as before.

Never leave the /ride line out of a later upload, or shared links break. A later Worker update is the same PUT without migrations. Way back: the earlier version of the site. The Worker can stay.
