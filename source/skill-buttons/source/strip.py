import sys
from PIL import Image
out=sys.argv[1]
for k in 'fire pellet face lights horn whistle lever laser b_red b_amber b_green s_orange s_teal'.split():
    try:fr=[Image.open(f'r/{k}_{i}.png').convert('RGBA') for i in range(6)]
    except Exception as e:print(k,e);continue
    if fr[0].width!=288:print('old',k);continue
    o=Image.new('RGBA',(1728,288))
    for i,f in enumerate(fr):o.paste(f,(i*288,0))
    o.save(f'{out}/knob-{k}.webp',quality=82,method=6,alpha_quality=80)
