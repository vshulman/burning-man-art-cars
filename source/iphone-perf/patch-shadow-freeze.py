#!/usr/bin/env python3
"""patch-shadow-freeze.py <site folder> [undo]: turning shadows off (Auto's last step on a slow phone, or the Shadows button) changed what every
material is built for, so about 80 shaders were rebuilt in one frame: 16 to 39 seconds without a new picture on real iPhones.
Now the lights keep their shadow, at strength 0, and the shadow pictures are no longer redrawn. The picture is the same as with shadows off.
A phone also keeps its 4 edge samples: changing them mid-drive cost 4 to 5 seconds more.
"undo" takes out exactly this and leaves everything else in the files as it is. Nothing is written unless every text is found once."""
import sys
E={'app.js':[
("key.castShadow=head.castShadow=neck.castShadow=!!qv('shad');","shade(!!qv('shad'));"),
("function applyQ(){","// strength 0 instead of castShadow=false: that would rebuild every shader at once\nlet shOn=true;function shade(on){if(on!=shOn)for(const l of[key,head,neck]){l.shadow.intensity=on?1:0;l.shadow.needsUpdate=on}shOn=on}\nfunction applyQ(){"),
("l.shadow.autoUpdate=!l.shadow.map||(mvg&&l.intensity>.01)","l.shadow.autoUpdate=!l.shadow.map||(shOn&&mvg&&l.intensity>.01)"),
("key.shadow.autoUpdate=!key.shadow.map||state.to!=null||(state.mode=='drive'&&mvg)||(nF_&1)==1;","key.shadow.autoUpdate=!key.shadow.map||shOn&&(state.to!=null||(state.mode=='drive'&&mvg)||(nF_&1)==1);"),
("const n=!maxed&&lite>1?2:4","const n=!maxed&&lite>1&&!low?2:4")],
'kickup.js':[("const sh=key.castShadow&&key.shadow.map&&","const sh=key.castShadow&&key.shadow.intensity>0&&key.shadow.map&&")],
'root.js':[("directLight.color*=farLit(vW,vDirectionalShadowCoord[ i ].xy);","directLight.color*=mix(1.,farLit(vW,vDirectionalShadowCoord[ i ].xy),directionalLightShadows[ i ].shadowIntensity);")]}
D=sys.argv[1];undo=sys.argv[2:]==['undo'];out={}
for f,L in E.items():
    s=open(f'{D}/{f}').read()
    for a,b in(L[::-1] if undo else L):
        if undo:a,b=b,a
        assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
    out[f]=s
for f,s in out.items():open(f'{D}/{f}','w').write(s)
print('undone' if undo else 'done')
