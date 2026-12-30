"""Generate the left-only and right-only treble test tracks. Requires numpy and scipy.

Run: python make_test_tracks.py OUTPUT_FOLDER
"""
import numpy as np, sys
from scipy.io import wavfile
fs=48000; rng=np.random.default_rng(7); rms=10**(-20/20)
def fade(x,ms=30):
    n=int(fs*ms/1000); r=np.sin(np.linspace(0,np.pi/2,n))**2; x=x.copy(); x[:n]*=r; x[-n:]*=r[::-1]; return x
def pink(sec):
    n=int(fs*sec); X=np.fft.rfft(rng.standard_normal(n)); f=np.fft.rfftfreq(n,1/fs)
    g=np.zeros_like(f); m=(f>=100)&(f<=20000); g[m]=1/np.sqrt(f[m]); x=np.fft.irfft(X*g,n); x*=rms/np.sqrt(np.mean(x**2)); return fade(np.clip(x,-.9,.9))
tone=lambda f,s:fade(np.sqrt(2)*rms*np.sin(2*np.pi*f*np.arange(int(fs*s))/fs))
sil=lambda s:np.zeros(int(fs*s))
F=[1000,2000,4000,6000,8000,10000,12000,14000]
def seq(): return np.concatenate([pink(20),sil(1)]+[np.concatenate([tone(f,3),sil(1)]) for f in F])
L=seq(); R=seq(); z=np.zeros_like(L)
for name,l,r in (("1_left_only",L,z),("2_right_only",z,R)):
    a=np.stack([l,r],1); wavfile.write(f"{sys.argv[1]}/{name}.wav",fs,(a*32767).astype(np.int16)); print(name,len(a)/fs,"s peak",abs(a).max())
