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
`node live.mjs` opens the live page at desktop and phone size. `node late.mjs <out> <seconds>` tests a visit where the main script arrives late.
