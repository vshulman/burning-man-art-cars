# Running the page on a real graphics card (RunPod)
1. Make a random token (`openssl rand -hex 24 > ~/work/tok`). Create a pod through https://api.runpod.io/graphql `podFindAndDeployOnDemand`: gpuTypeId `NVIDIA RTX PRO 4500 Blackwell` ($0.72/h when used), image `node:22-bookworm`, ports `8000/http`, containerDiskInGb 25, volumeInGb 0, env `TOK=<token>` and `NVIDIA_DRIVER_CAPABILITIES=all`, dockerArgs `bash -c 'echo <base64 of srv.js> | base64 -d > /srv.js; node /srv.js'`. Put the pod id in `~/work/pod`.
2. `rx '<shell command>'` runs a command there (100 s limit), `rx -p local remote` uploads, `rx -g remote local` downloads.
3. On the pod: `mkdir /w; cd /w; npm i playwright@1.63.0 three@0.186.1; npx playwright install --with-deps chromium; apt-get install -y xvfb vulkan-tools; Xvfb :9 -screen 0 1600x1000x24 &`
4. Chrome must be headed on Xvfb, headless falls back to software: `DISPLAY=:9`, `headless:false`, args `--no-sandbox --disable-dev-shm-usage --use-gl=angle --use-angle=vulkan --enable-features=Vulkan --ignore-gpu-blocklist`. Check UNMASKED_RENDERER says NVIDIA.
5. `node bench.js <version folder under /w/s> jobs.json out.json`, jobs are [{name, setup, abl:[[name, js on, js off]]}]; `show.py out.json` prints it. The page runs with `?still` and the bench calls tick itself.
6. The card is so fast that at normal size only the processor side shows. Setting `dpr=5;resize()` makes the pixel cost visible.
Terminate the pod when done: mutation `podTerminate(input:{podId:"..."})`.

## Added 2026-12-29 evening
- `setup2.sh`: use this one. The default Debian mirror was very slow on the pod; it switches to cloudfront. The second browser download (headless shell) is not needed.
- `trace.js <ver>`: first visitor, drives one second after loading, lists long frames and shaders built mid-drive. Run with `__GL_SHADER_DISK_CACHE=0` or a second run looks far better than a first visit. `BURN=8` draws every frame 8 extra times, to stand in for a slow computer.
- `lucy.json`: a slow scene reported from a Mac. HDR can't be measured here: Linux copies the picture through the processor (300 ms), a Mac should not.
