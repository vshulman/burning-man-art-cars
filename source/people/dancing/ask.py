import sys,os,time
tag,name,js=sys.argv[1:4];D='/tmp/lv_'+tag;k=D+'/%.3f'%time.time();L='lv_'+tag+'.log';n=os.path.getsize(L);open(k+'.tmp','w').write(name+'\n'+js);os.rename(k+'.tmp',k+'.js');t=time.time()
while not os.path.exists(k+'.done') and time.time()-t<float(sys.argv[4] if len(sys.argv)>4 else 110):time.sleep(.2)
print(open(L).read()[n:][-1500:])
