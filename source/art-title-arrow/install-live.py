# install-live.py <site folder>: the finished arrow in one step, for a site without any of it: white, left of the current piece's title, none in the art tour, nothing at the top. Before playa-size/patch-size.py. All or nothing
import sys,os,shutil,subprocess,tempfile
d=sys.argv[1];h=os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as t:
    for n in('index.html','app.js'):shutil.copyfile(os.path.join(d,n),os.path.join(t,n))
    for s in('install','install-nearest','install-better','remove-top-arrow'):
        r=subprocess.run([sys.executable,os.path.join(h,s+'.py'),t],capture_output=True,text=True)
        if r.returncode:sys.exit(f'{s}: {(r.stderr or r.stdout).strip()} (site unchanged)')
    for n in('index.html','app.js'):shutil.copyfile(os.path.join(t,n),os.path.join(d,n))
print('The arrow by the current title is in')
