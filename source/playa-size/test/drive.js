// opens a link made on this size and one made before, and says where the car stands
module.exports=async({pg,log})=>{log(await pg.evaluate(()=>__ev("[Math.round(S.pos.x),Math.round(S.pos.z),state.mode]")))}
