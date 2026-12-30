// The hosted twin of unpack() in load.js. The file is gzip( u32 length | json | bytes ), see build.mjs
export async function unpack(u){const b=await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(),n=new DataView(b).getUint32(0,true);
 return[JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),new Uint8Array(b.slice(4+n))]}
