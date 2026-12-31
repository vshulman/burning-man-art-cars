#!/usr/bin/env python3
"""patch-phone-no-dissolve.py <site folder> [undo]: on phones, distant cars, art and people appear at once, as they did before 2026-12-31, not by dissolving in.
The dissolve switches SAMPLE_ALPHA_TO_COVERAGE on. WebGL needs no new shader for that, but Apple's Metal builds a new pipeline for every material,
and enter() does it for all distant cars in one frame: one freeze of 3.2 to 3.8 s on a real iPhone 14 and 14 Pro (aws/results/r-*), gone with ?smooth=0.
Computers keep the dissolve. ?pop=fade brings it back on a phone for one visit."""
import sys
a="(/[?&]smooth=0/.test(location.search)?'old':'fade')"
b="(/[?&]smooth=0/.test(location.search)||/iPhone|iPad|iPod|Android/.test(navigator.userAgent)||navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform)||new URLSearchParams(location.search).has('phone')?'old':'fade')"
if sys.argv[2:]==['undo']:a,b=b,a
f=sys.argv[1]+'/sky.js';s=open(f,encoding='utf8').read()
if s.count(a)!=1:sys.exit(f'found {s.count(a)} times, nothing written')
open(f,'w',encoding='utf8').write(s.replace(a,b));print('done')
