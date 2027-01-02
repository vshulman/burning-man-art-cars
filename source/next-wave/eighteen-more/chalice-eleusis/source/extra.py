# violet light strips on the rim and in the keyhole, after the evening photo and the night photo from above
RIM='''if(em>.3667&&em<.3705){float l=dot(diffuseColor.rgb,vec3(.33));totalEmissiveRadiance+=vec3(.34,.20,1.)*(.18+.55*l)*uNight+vec3(.25)*l*uNight*.35;}else '''
K_='if(em>.350&&em<.356){'
if 'em>.3667&&em<.3705' not in art:
    if art.count(K_)!=2:sys.exit('does not fit: rim')
    art=art.replace(K_,RIM+K_)
