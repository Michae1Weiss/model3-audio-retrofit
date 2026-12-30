"""Calculations behind docs/02-build-plan.md: tweeter crossover load, headroom, cable, current, delays.

Speaker values are typical assumptions (Tesla publishes none). Requires numpy.
Run: python build_plan.py > build_plan_results.txt
"""
import numpy as np, math
f=np.logspace(np.log10(20),np.log10(20000),2000); w=2*np.pi*f
def spk(Re,Le,fs,Qms,Qes,Rpeak=None):
    # simple electrical model: Re + jwLe + parallel RLC for resonance
    Res=Re*Qms/Qes
    Lces=1/((2*np.pi*fs)**2)  # placeholder scale
    # parallel RLC: R=Res, resonance fs, Q=Qms
    Cmes=Qms/(2*np.pi*fs*Res); Lces=1/((2*np.pi*fs)**2*Cmes)
    Zm=1/(1/Res+1/(1j*w*Lces)+1j*w*Cmes)
    return Re+1j*w*Le+Zm
# dash 4" mid 3 ohm nominal: Re 2.6, Le 0.10 mH, fs 90 Hz
dash=spk(2.6,0.10e-3,90,3,0.6)
# tweeter 1" 4 ohm: Re 3.3, Le 0.03 mH, fs 1300 Hz
for Le_d in (0.05e-3,0.10e-3,0.20e-3):
  dashx=spk(2.6,Le_d,90,3,0.6)
  for C in (6.8e-6,8.2e-6,10e-6):
    tw=spk(3.3,0.03e-3,1300,2,1.0)
    Zt=tw+1/(1j*w*C)
    Zp=1/(1/dashx+1/Zt)
    band=(f>2000)
    i=np.argmin(abs(Zp[band])); fmin=f[band][i]
    # -3dB point of tweeter voltage (voltage across tweeter / source)
    H=abs(tw/Zt); f3=f[np.argmin(abs(H-0.7071))]
    print(f"Le_dash={Le_d*1e3:.2f}mH C={C*1e6:.1f}uF  min|Z| above 2k={abs(Zp[band][i]):.2f} Ohm @ {fmin:.0f} Hz ; DC/LF |Z|@200Hz={abs(Zp[np.argmin(abs(f-200))]):.2f} ; tweeter -3dB ~{f3:.0f} Hz ; att @1.3k={20*np.log10(H[np.argmin(abs(f-1300))]):.1f} dB")
# tweeter power at full-scale sine, dash channel limited to 33 W into 3 ohm
V=math.sqrt(33*3)
print('V limit dash channel', round(V,2))
for C in (6.8e-6,8.2e-6,10e-6):
  for fx in (5000,10000):
    tw=3.3+1j*2*np.pi*fx*0.03e-3
    Zt=tw+1/(1j*2*np.pi*fx*C)
    I=V/abs(Zt); P=I**2*3.3
    print(f"C={C*1e6}uF f={fx}: P_tweeter sine={P:.1f} W")
# headroom MCU vs UP10DSP
print('headroom 4ohm: ', 10*math.log10(65/22), 'dB vs TDA 1% ; vs 28W 10%:',10*math.log10(65/28))
print('sub I/J 2x125W Steg 2x2ohm; LR sub 2x4 ohm -> 2x75W')
# cable
rho=0.0178
for L,A in ((2.2,10),(0.6,10),(2.2,6)):
  print(f"L={L} A={A}: R={rho*L/A*1000:.2f} mOhm")
Rtot=rho*2.2/10+rho*0.6/10
for I in (10,40,50): print(f"I={I}A drop={I*Rtot:.2f} V, loss={I*I*Rtot:.1f} W")
# current estimate
P_sine=2*65+5*33+2*125   # woofers full, 5 mids limited 33W, sub 250
eff=0.80; V=14.0
print('P out max (limited)',P_sine,'W; I_peak',P_sine/eff/V,'A; avg loud (1/8):',P_sine/8/eff/V+0.5,'A')
# delays example (driver LHD, distances in m, estimates)
d={'Tweeter L (mirror triangle)':0.70,'Door woofer L':0.80,'Dash L':0.85,'Centre':0.95,'Dash R':1.30,'Tweeter R':1.30,'Door woofer R':1.40,'Rear door L':1.10,'Rear door R':1.50,'Subwoofer (boot, right)':2.40}
dmax=max(d.values())
for k,v in d.items(): print(f"{k}: {v:.2f} m -> Delay {(dmax-v)/343*1000:.2f} ms")
print('--- with series resistor')
for Rs in (1.0,1.5,2.2):
  for C in (6.8e-6,8.2e-6):
    tw=spk(3.3,0.03e-3,1300,2,1.0)
    Zt=tw+Rs+1/(1j*w*C)
    H=abs(tw/Zt)
    lvl=20*np.log10(H[np.argmin(abs(f-12000))])
    f3=f[np.argmin(abs(H/H[np.argmin(abs(f-15000))]-0.7071))]
    for Le_d in (0.05e-3,0.10e-3):
      dashx=spk(2.6,Le_d,90,3,0.6); Zp=1/(1/dashx+1/Zt); band=f>2000
      print(f"Rs={Rs} C={C*1e6}uF Le={Le_d*1e3}mH: min|Z|={abs(Zp[band]).min():.2f}  level@12k={lvl:.1f} dB  HP(-3dB rel. 15k)~{f3:.0f} Hz", end='; ')
      Vv=9.95
      for fx in (10000,):
        i=np.argmin(abs(f-fx)); I=Vv/abs(Zt[i]); print(f"P_tw sine 10k={I**2*3.3:.1f} W")
