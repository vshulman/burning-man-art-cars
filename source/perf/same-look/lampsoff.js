// A switched-off lamp costs nothing. The driven car carries seven lamps (two headlights with shadows, jars, cabin, cowl, flame).
// By day, and on cars without them, their strength is zero, yet every lit pixel still worked each of them out, shadow lookups included.
// A black lamp adds exactly nothing, so its whole block is skipped. Same picture, pixel for pixel; on an M1 a day frame gets about 5% shorter.
// Runs after the "lamps" patch in app.js and before any material is built.
export function lampsOff(THREE){
 const C=THREE.ShaderChunk,k='lights_fragment_begin',RE='RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );';let z=C[k];
 if(z.includes('.color != vec3( 0.0 ) ) {'))return true;
 for(const[w,a]of[['pointLight','getPointLightInfo( pointLight, geometryPosition, directLight );'],['spotLight','getSpotLightInfo( spotLight, geometryPosition, directLight );']]){
  const i=z.indexOf(a),j=z.indexOf(RE,i)+RE.length;if(i<0||j<RE.length){console.error('lampsoff: three changed, lamps left as they were');return false}
  z=z.slice(0,i)+'if ( '+w+'.color != vec3( 0.0 ) ) {\n\t\t'+z.slice(i,j)+'\n\t\t}'+z.slice(j)}
 C[k]=z;return true}
