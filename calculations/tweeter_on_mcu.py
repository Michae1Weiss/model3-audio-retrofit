"""Tweeter crossover driven directly by the car computer (no new amplifier); used by docs/03-tweeter-guide.md.

Same model as build_plan.py: dash speaker 4 inch 3 ohm (Re 2.6), tweeter 1 inch 4 ohm (Re 3.3).
Speaker values are typical assumptions. Requires numpy.
Run: python tweeter_on_mcu.py > tweeter_on_mcu_results.txt
"""
import numpy as np, math
f=np.logspace(np.log10(20),np.log10(20000),4000); w=2*np.pi*f
def spk(Re,Le,fs,Qms,Qes):
    Res=Re*Qms/Qes; Cmes=Qms/(2*np.pi*fs*Res); Lces=1/((2*np.pi*fs)**2*Cmes)
    return Re+1j*w*Le+1/(1/Res+1/(1j*w*Lces)+1j*w*Cmes)
tw=spk(3.3,0.03e-3,1300,2,1.0)
C=8.2e-6
# MCU channel: TDA7802 (Intel MCU; not confirmed for Ryzen) 22 W/4 Ohm @1 % -> 9,4 V; 28 W/4 Ohm @10 % -> 10,6 V
for Vlabel,V in (("1 % THD",math.sqrt(22*4)),("10 % THD",math.sqrt(28*4))):
  for Rs in (1.5,2.0,2.7):
    Zt=tw+Rs+1/(1j*w*C)
    H=abs(tw/Zt); lvl=20*np.log10(H[np.argmin(abs(f-12000))])
    f3=f[np.argmin(abs(H/H[np.argmin(abs(f-15000))]-0.7071))]
    res=[]
    for Le_d in (0.05e-3,0.10e-3):
      d=spk(2.6,Le_d,90,3,0.6); Zp=1/(1/d+1/Zt); b=f>2000
      res.append(abs(Zp[b]).min())
    i=np.argmin(abs(f-10000)); I=V/abs(Zt[i])
    Ptw=I**2*3.3; PR=I**2*Rs
    lf=abs((1/(1/spk(2.6,0.05e-3,90,3,0.6)+1/Zt))[np.argmin(abs(f-200))])
    print(f"V={V:.1f} V ({Vlabel}) Rs={Rs}: level@12k {lvl:.1f} dB, HP ~{f3:.0f} Hz, min|Z|>2k {min(res):.2f}-{max(res):.2f} Ohm, |Z|@200Hz {lf:.2f}, continuous 10 kHz tone: tweeter {Ptw:.1f} W, resistor {PR:.1f} W")
# Comparison: Tesla's own centre channel (4 inch 3 ohm + 4 ohm tweeter behind a capacitor of unknown value)
for Cc in (4.7e-6,6.8e-6,8.2e-6,10e-6):
  Zt=tw+1/(1j*w*Cc); d=spk(2.6,0.05e-3,90,3,0.6); Zp=1/(1/d+1/Zt); b=f>2000
  print(f"centre comparison C={Cc*1e6:.1f} uF without R: min|Z|>2k {abs(Zp[b]).min():.2f} Ohm")
