rm -rf ~/sitep; cp -r ~/sitep0 ~/sitep; python3 ~/work/source/park/install.py ~/sitep && python3 /tmp/ps.py ~/sitep && for f in app art traffic park; do node --check ~/sitep/$f.js || echo BAD; done
