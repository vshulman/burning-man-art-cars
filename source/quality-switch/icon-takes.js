// take, level -> svg inside, viewBox 28
const P=(r,a)=>{const t=a*Math.PI/180;return(14+r*Math.sin(t)).toFixed(2)+' '+(14-r*Math.cos(t)).toFixed(2)},arc=(r,a,b)=>`M${P(r,a)}A${r} ${r} 0 ${b-a>180?1:0} 1 ${P(r,b)}`;
const N={auto:0,low:1,medium:2,high:3};
module.exports=(k,v,c)=>{const n=N[v],L=v[0].toUpperCase(),T=(x,y,s,w=700)=>`<text x="${x}" y="${y}" text-anchor="middle" style="font:${w} ${s}px 'Barlow Condensed',sans-serif;fill:${c};stroke:none">${L}</text>`;
if(k==0)return`<path d="${arc(11.5,-135,135)}" ${n?'opacity=".4"':''}/>${n?`<path d="${arc(11.5,-135,-135+90*n)}" style="stroke:${c}"/>`:''}${T(14,19.4,15.5)}`;
if(k==1)return[0,1,2].map(i=>`<path d="${arc(11.5,-168+120*i,-72+120*i)}" ${n&&i>=n||!n?'opacity=".45"':`style="stroke:${c}"`}/>`).join('')+T(14,19.4,15.5);
if(k==2)return`<rect x="3.500" y="3.500" width="21" height="21" rx="6"/>${T(14,19.6,16)}`;
return`<path d="M24.500 13V7.500A2.500 2.500 0 0 0 22 5H5.500A2.500 2.500 0 0 0 3 7.500V20a2.500 2.500 0 0 0 2.500 2.500H14"/><path d="M3.500 20l5-6 4 4"/><path d="M8.500 9.300h.01" style="stroke-width:2.6"/>${T(20.8,25,15.5)}`};
