# far.sh <site>: remakes the pod's light version from <site> and puts it into <site>/models/crowd.json
set -e; S=$1; mkdir -p pf/in; cp sh_/out/models/walking-pod.bin pf/in/; node farpod.mjs pf/in $S/tex/cars pf/pod.bin 6500 | tail -1
python3 -c "import base64,json;json.dump({'glb':base64.b64encode(open('pf/pod.bin','rb').read()).decode()},open('pf/pod.json','w'),separators=(',',':'))"
node splice.mjs $S/models/crowd.json pf/pod.json
