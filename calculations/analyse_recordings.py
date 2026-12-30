"""Align phone recordings with the test tracks and measure level per band; used by research/09-car-measurements.md.

Expects 49.wav to 52.wav (dash left, centre, dash right, centre). Requires numpy and scipy.
Run: python analyse_recordings.py RECORDINGS_FOLDER TRACKS_FOLDER
"""
import numpy as np,sys
from scipy.io import wavfile
from scipy import signal
R=sys.argv[1]; T=sys.argv[2]; fs=48000
ref={k:wavfile.read(f"{T}/{f}.wav")[1].astype(float).max(axis=1)*0+wavfile.read(f"{T}/{f}.wav")[1].astype(float)[:,i]/32768 for k,f,i in (("L","1_left_only",0),("R","2_right_only",1))}
F=[1000,2000,4000,6000,8000,10000,12000,14000]
bands=[(100,200),(200,400),(400,800),(800,1600),(1600,3150),(3150,5000),(5000,6300),(6300,8000),(8000,10000),(10000,12500),(12500,16000),(16000,19500)]
out={}
for n in (49,50,51,52):
    x=wavfile.read(f"{R}/{n}.wav")[1].astype(float)
    best=None
    for k,r in ref.items():
        c=signal.fftconvolve(x,r[:20*fs][::-1]); i=np.argmax(abs(c)); q=abs(c[i])/np.sqrt(np.median(c**2)+1e-30)
        if best is None or q>best[0]: best=(q,k,i-20*fs+1)
        print(n,k,"corr peak/median",round(q,1),"offset s",round((i-20*fs+1)/fs,2))
    q,k,o=best; r=ref[k]; pk=abs(x).max()
    y=x[o+fs:o+19*fs]; u=r[fs:19*fs]; nf=8192
    f,Pxy=signal.csd(u,y,fs,nperseg=nf); _,Pxx=signal.welch(u,fs,nperseg=nf); _,Pyy=signal.welch(y,fs,nperseg=nf)
    H2=abs(Pxy)**2/Pxx**2; coh=abs(Pxy)**2/(Pxx*Pyy)
    raw=Pyy/Pxx
    quiet=x[o+int(20.15*fs):o+int(20.85*fs)]; _,Pn=signal.welch(quiet,fs,nperseg=nf)
    b=[]
    for a,z in bands:
        m=(f>=a)&(f<z); b.append((10*np.log10(raw[m].mean()),coh[m].mean(),10*np.log10(Pyy[m].mean()/Pn[m].mean())))
    out[n]=[v[0] for v in b]
    print(f"== {n} track {k} offset {o/fs:.2f}s peak {pk:.3f} clip {np.mean(abs(x)>.98):.5f}")
    print("  band  :"," ".join(f"{a/1000:5.1f}" for a,_ in bands)); print("  dB    :"," ".join(f"{v[0]:5.1f}" for v in b)); print("  coh   :"," ".join(f"{v[1]:5.2f}" for v in b)); print("  SNR dB:"," ".join(f"{v[2]:5.1f}" for v in b))
    t=[]
    for j,ft in enumerate(F):
        s0=o+int((21+4*j+.5)*fs); seg=x[s0:s0+2*fs]*np.hanning(2*fs); X=abs(np.fft.rfft(seg))**2; fr=np.fft.rfftfreq(2*fs,1/fs)
        g=lambda c:X[(fr>c-15)&(fr<c+15)].sum()
        nb=X[((fr>ft*.94)&(fr<ft*.98))|((fr>ft*1.02)&(fr<ft*1.06))].mean()*60
        t.append((10*np.log10(g(ft)),10*np.log10(g(ft)/nb)))
    print("  tone kHz:",F); print("  level   :"," ".join(f"{a:6.1f}" for a,_ in t)); print("  above bg:"," ".join(f"{a:6.1f}" for _,a in t))
A=np.array([out[n] for n in (49,50,51,52)])
print("49-50 (dash L minus centre):",np.round(A[0]-A[1],1)); print("51-52 (dash R minus centre):",np.round(A[2]-A[3],1))
