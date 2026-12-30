"""Load and tweeter power for 20,000 random speaker variations; used by docs/03-tweeter-guide.md.

Speaker ranges are assumptions (Tesla publishes none). Requires numpy.
Run: python tweeter_monte_carlo.py > tweeter_monte_carlo_results.txt
"""
import numpy as np
rng=np.random.default_rng(1); N=20000
f=np.logspace(np.log10(50),np.log10(20000),300)[None,:]; w=2*np.pi*f
u=lambda a,b:rng.uniform(a,b,(N,1))
def spk(Re,Le,fs,Qms,Qes):
    Res=Re*Qms/Qes; C=Qms/(2*np.pi*fs*Res); L=1/((2*np.pi*fs)**2*C)
    return Re+1j*w*Le+1/(1/Res+1/(1j*w*L)+1j*w*C)
def run(C0,R0,label):
    dash=spk(u(2.3,3.1),u(.02e-3,.25e-3),u(70,160),u(2,5),u(.4,1.2))
    Re=u(2.9,3.9); tw=spk(Re,u(.005e-3,.05e-3),u(800,2500),u(1,4),u(.6,2))
    Zc=(1/(1j*w*C0*u(.95,1.05)) if C0 else 0)
    Zt=tw+R0*u(.95,1.05)+Zc+u(.02,.08)
    Zp=1/(1/dash+1/Zt); m=np.abs(Zp).min(1); 
    print(f"{label}: min|Z| median {np.median(m):.2f}, 1% {np.quantile(m,.01):.2f}, worst {m.min():.2f}; dash alone 1% {np.quantile(np.abs(dash).min(1),.01):.2f}; P(<2.0)={np.mean(m<2):.3f}")
    I=1/np.abs(Zt); P=I**2*Re
    V=np.sqrt(28*4)
    s=(P*V**2).max(1); print(f"   sine at 10%THD level, worst freq: tweeter median {np.median(s):.1f} W, 99% {np.quantile(s,.99):.1f} W")
    # noise: programme spectra as power per log-frequency bin, full-range RMS relative to clip
    ff=f[0]
    for nm,sp in (("pink",np.ones_like(ff)),("music-like (-6 dB/oct above 2k)",1/(1+(ff/2000)**2))):
        q=sp/sp.sum()
        for cf,t in ((12,"12 dB crest"),(6,"6 dB crest, heavy clipping")):
            Vr=np.sqrt(28*4)*np.sqrt(2)/10**(cf/20)
            p=(P*q).sum(1)*Vr**2; print(f"   {nm}, {t}: tweeter median {np.median(p):.2f} W, 99% {np.quantile(p,.99):.2f} W")
run(8.2e-6,1.5,"8.2uF+1.5R"); run(8.2e-6,2.7,"8.2uF+2.7R"); run(4.7e-6,1.5,"4.7uF+1.5R"); run(None,0,"direct Y-cable")
