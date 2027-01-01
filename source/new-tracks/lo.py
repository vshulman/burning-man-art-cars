# how much low end: whole song, and after a phone (rolls off below 450 Hz) and laptop (below 200 Hz) speaker. beat = how far the level pulses in the 100-500 Hz band
import sys,wave,numpy as np
bp=dict(shade=84,bikes=112,golden=120,dusk=97,fence=134,four=132)
def spk(x,sr,f0,k=2):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);r=(f/f0)**k;return np.fft.irfft(X*r/np.sqrt(1+r*r),len(x))
def band(x,sr,a,b):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X*((f>=a)&(f<b)),len(x))
db=lambda x:10*np.log10((x**2).mean()+1e-12)
print('%-22s %6s %6s %6s %6s | low vs tune | phone: bass/kick part, rest, diff'%('','20-60','60-150','150-500','500+'))
for a in sys.argv[1:]:
    p,bpm=(a.split(':')+[0])[:2]; n=p.split('/')[-1][:-4]; w=wave.open(p);sr=w.getframerate();d=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).mean(1)/32767/.8
    b=float(bpm) or bp.get(n)
    if b: L=int(sr*60/b*32); d=d[4*L:5*L]
    lo=band(d,sr,20,150);m=band(d,sr,150,500);h=band(d,sr,500,16000);ph=spk(d,sr,450);lb=band(ph,sr,60,500);hb=band(ph,sr,500,16000)
    print('%-22s %6.1f %6.1f %6.1f %6.1f | %5.1f | %6.1f %6.1f %5.1f'%(p[-22:],db(band(d,sr,20,60)),db(band(d,sr,60,150)),db(m),db(h),db(lo)-db(h),db(lb),db(hb),db(lb)-db(hb)))
