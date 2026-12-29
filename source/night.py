import sys,shot
shot.SITE=sys.argv[1]
J="(()=>{const A=__app;document.querySelector('#load')?.remove();A.set(21.8);for(let i=0;i<4;i++)A.tick(.03)})()"
shot.run([('nt_'+sys.argv[3],J)],900,540,q='?still#'+sys.argv[2])
