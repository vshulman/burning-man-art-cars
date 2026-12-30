import json,sys;exec(open('mk.py').read().replace("__name__=='__main__'","0"))
P['man']=('el-pulpo-mecanico',22,30,2.2,19.35,(1,1,1,1,1,1,42),SUN)
js=[]
for n in('art','cars','day','man','night'):
    c,x,z,h,t,cm,ex=P[n]
    for l in range(4): js.append(dict(n=f'{n}{l}',js=scene(c,x,z,h,t)+pose(*cm)+ex+f"root_.set({l});",frames=60))
json.dump(js,open('f.json','w'))
