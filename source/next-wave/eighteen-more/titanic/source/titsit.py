# seats on the steps: world places of people, from the step data of a_titanic.py
import re,json,math
s=open('a_titanic.py').read();ns={};exec(re.search(r'^ST=.*$',s,re.M)[0],ns);ST=ns['ST'];HB=.64
H=json.load(open('out/titanic_halves.json'))
fr=lambda k,x:min([r[2] for j in ST if j>=k for r in ST[j] if r[0]<=x<=r[1]] or [-6.5])
out=[]
for h,mir,L in(('L',-1,[(3,.2,12),(3,.95,11),(5,1.1,13),(5,-1.0,10),(2,-1.6,12)]),('R',1,[(4,-.5,12),(4,.15,10),(2,.7,13),(5,1.5,12),(6,-.9,11)])):
    M=H[h]
    for k,x,p in L:
        y=fr(k,x)+.14;X=x*mir;w=[M[i][0]*X+M[i][1]*y+M[i][3] for i in(0,1)];d=(-M[0][1],-M[1][1])  # facing -y
        out.append([round(w[0],2),round(k*HB,2),round(-w[1],2),round(math.degrees(math.atan2(d[1],d[0]))),p])
t=open('w/titanic.txt').read();t=re.sub(r'sit:\[\[.*?\]\],','',t);t=t.replace('ti:1,','ti:1,sit:'+json.dumps(out,separators=(',',':'))+',',1);open('w/titanic.txt','w').write(t);print(out)
