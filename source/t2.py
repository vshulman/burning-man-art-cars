import sys
from shot import run
G="document.querySelector('#load')?.remove();document.querySelectorAll('.ui,.shade').forEach(e=>e.style.display='none');"
def V(t,x,y,z,ty=1.5,f=40,n=2,extra=''):
    return f"""(()=>{{{G}const A=__app;{extra};if(A._t!={t}){{A.set({t});A._t={t}}}A.cam.fov={f};A.freecam=[{x},{y},{z},{ty},{f}];for(let i=0;i<{n};i++)A.tick(.016)}})()"""
if __name__=='__main__':
    ts=[float(a) for a in sys.argv[1].split(',')]; pre=sys.argv[2]
    vs=[('a',6.3,1.2,5.4),('b',6.5,1.0,-5.2),('c',-6.8,1.6,4.5),('d',-6,1.2,-5.5)]
    if len(sys.argv)>3: vs=[v for v in vs if v[0] in sys.argv[3]]
    st=[]
    for t in ts:
        for n,x,y,z in vs: st.append((f'{pre}{t}_{n}',V(t,x,y,z)))
    run(st,640,400,q='?still')
