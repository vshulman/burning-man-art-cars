// True HDR: WebGL can only draw up to paper white, so the last pass packs a brighter range into its 8 bits, and a WebGPU canvas on top
// unpacks it and asks the screen for the extra brightness. Only offered where the browser and the screen both support it.
export const TOP=3.3;
export const canHDR=()=>!!navigator.gpu&&matchMedia('(dynamic-range: high)').matches;
export async function makeHDR(src){
 const ad=await navigator.gpu.requestAdapter();if(!ad)throw Error('no adapter');const dev=await ad.requestDevice();const cv=document.createElement('canvas');cv.id='hdr';cv.width=src.width;cv.height=src.height;const cx=cv.getContext('webgpu');
 cx.configure({device:dev,format:'rgba16float',alphaMode:'opaque',toneMapping:{mode:'extended'}});const cf=cx.getConfiguration&&cx.getConfiguration();if(cf&&(!cf.toneMapping||cf.toneMapping.mode!='extended'))throw Error('no extended range');
 const m=dev.createShaderModule({code:`@group(0)@binding(0) var t:texture_2d<f32>;
  @vertex fn v(@builtin(vertex_index) i:u32)->@builtin(position) vec4f{let p=vec2f(f32((i<<1u)&2u),f32(i&2u));return vec4f(p*2.-1.,0.,1.);}
  @fragment fn f(@builtin(position) p:vec4f)->@location(0) vec4f{let x=textureLoad(t,vec2i(p.xy),0).rgb;return vec4f(${TOP}*pow(x,vec3f(2.0)),1.);}`});
 const pl=await dev.createRenderPipelineAsync({layout:'auto',vertex:{module:m,entryPoint:'v'},fragment:{module:m,entryPoint:'f',targets:[{format:'rgba16float'}]},primitive:{topology:'triangle-list'}});let tx,bg,w=0,h=0;
 src.after(cv);const o={cv,on:false,lost:false,draw(){if(src.width!=w||src.height!=h){w=cv.width=src.width;h=cv.height=src.height;tx&&tx.destroy();tx=dev.createTexture({size:[w,h],format:'rgba8unorm',usage:GPUTextureUsage.COPY_DST|GPUTextureUsage.TEXTURE_BINDING|GPUTextureUsage.RENDER_ATTACHMENT});bg=dev.createBindGroup({layout:pl.getBindGroupLayout(0),entries:[{binding:0,resource:tx.createView()}]})}
  dev.queue.copyExternalImageToTexture({source:src},{texture:tx},[w,h]);const e=dev.createCommandEncoder(),r=e.beginRenderPass({colorAttachments:[{view:cx.getCurrentTexture().createView(),loadOp:'clear',storeOp:'store',clearValue:[0,0,0,1]}]});r.setPipeline(pl);r.setBindGroup(0,bg);r.draw(3);r.end();dev.queue.submit([e.finish()]);if(!wait){const id=wait=setTimeout(()=>gone('no answer'),document.hidden?20000:4000);dev.queue.onSubmittedWorkDone().then(()=>{clearTimeout(id);wait=0},()=>gone('failed'))}}};let wait=0;const gone=w=>{if(o.lost||document.hidden){wait=0;return}console.error('HDR layer stopped:',w);o.lost=true;cv.remove()};dev.addEventListener('uncapturederror',e=>gone(e.error&&e.error.message));
 dev.lost.then(()=>{o.lost=true;cv.remove()});return o}
