// The light patterns of all distant cars in one shader, picked by a number. A Mac finishes each program only at its first draw, 0.1 s each, and there were 50 of them
const T='(?:float|vec[234]|mat[234]|int|bool|void)';
export function uber(names,glow,defs){
 const U=new Set(),D=[],FAM=new Map(),code=[''],ix={};
 const fam=d=>{let f=FAM.get(d);if(f)return f;const t='_'+FAM.size+'u',N=new Set();let depth=0,top='';for(const c of d){if(c=='{')depth++;if(!depth)top+=c;if(c=='}'){depth--;if(!depth)top+=' '}}
  for(const m of top.matchAll(new RegExp('\\b'+T+'\\s+(\\w+)\\s*\\(','g')))N.add(m[1]);for(const m of d.matchAll(/#define\s+(\w+)/g))N.add(m[1]);for(const m of top.matchAll(/\bconst\s+\w+\s+(\w+)/g))N.add(m[1]);
  const re=N.size?new RegExp('\\b('+[...N].join('|')+')\\b','g'):null,f0=s=>re?s.replace(re,'$1'+t):s;
  const body=d.replace(/(^|[;}\n])\s*(uniform\s+[^;]+;)/g,(_,a,u)=>{const m=/uniform\s+(.+?)\s+([^;]+);/.exec(u);for(const v of m[2].split(/,(?![^\[]*\])/))U.add('uniform '+m[1]+' '+v.trim()+';');return a});
  D.push(f0(body));FAM.set(d,f=f0);return f};
 const seen=new Map([['',0]]);
 for(const n of names){const g=glow[n]||'',c=g?fam(defs(n))(g):'';let i=seen.get(c);if(i===undefined){i=code.length;code.push(c);seen.set(c,i)}ix[n]=i}
 // halves, so that no spot has to pass fifty questions
 const tree=(a,b)=>{if(b-a==1)return code[a]?'{'+code[a]+'}':'';const m=(a+b)>>1;return'if(uGi<'+m+'){'+tree(a,m)+'}else{'+tree(m,b)+'}'};
 return{ix,n:code.length,defs:'uniform int uGi;\n'+[...U].join('\n')+'\n'+D.join('\n'),code:tree(0,code.length)}}
