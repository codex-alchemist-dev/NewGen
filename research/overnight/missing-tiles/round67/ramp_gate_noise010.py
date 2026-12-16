# Round 65: can TH2 check dock contact resistance while the HWTD ramps 176 W -> 2 kW within Francis's 1 s canon?
# Lumped model (assumptions A): laptop pad skin = Cu 300 cm2 x 0.5 mm (C ~52 J/K, coordinator thermal-gate design: thin Cu skin);
# dock plate = one big VC at T_v 37.5 C (canon VC-fin base) behind 0.0005+0.0003 K/W; contact R nominal 0.0023 K/W (r61 chain).
# Sensors: one RTD each side of the contact, 0.05 K rms noise, 1 kHz. Power known from regulator telemetry (+-1 %).
import random
NOISE=0.10
random.seed(1)
C_pad=300*0.05*3.45; Rd=0.0008; Tv=37.5; dt=1e-3
def run(Rc_true, ramp_s, mode):
    Tp=Tv+176*(Rc_true+Rd); Td=Tv+176*Rd; hist=[]; flag=None; Rest=None
    for i in range(int(2.0/dt)):
        t=i*dt
        if mode=="linear": P=176+(2000-176)*min(1,t/ramp_s)
        else:  # steps 500/1000/2000 at 0, 1/3, 2/3 of ramp
            P=500 if t<ramp_s/3 else 1000 if t<2*ramp_s/3 else 2000
        q=(Tp-Td)/Rc_true
        Tp+=(P-q)/C_pad*dt; Td=Tv+q*Rd
        mp=Tp+random.gauss(0,NOISE); md=Td+random.gauss(0,NOISE); Pm=P*(1+random.gauss(0,.01))
        hist.append((mp,md,Pm))
        if i>=20:   # 20 ms sliding window estimator: q = P - C dTp/dt
            a=hist[-20]; b=hist[-1]
            dTdt=(b[0]-a[0])/(19*dt)
            qe=b[2]-C_pad*dTdt
            if qe>300:
                Rn=(b[0]-b[1])/qe; Rest=Rn if Rest is None else 0.95*Rest+0.05*Rn
                if flag is None and Rest>2.4*0.0023 and t>0.05: flag=(t,P)
    return Rest,flag
tau=0.0023*C_pad
print(f"pad C {C_pad:.0f} J/K, contact tau {tau*1e3:.0f} ms (nominal), {tau*2.4*1e3:.0f} ms at 2.4x")
for mode in ("linear","steps"):
  for Rf in (1.0,1.5,2.4,3.0,4.0):
    Rest,flag=run(0.0023*Rf,1.0,mode)
    fs=f"abort at {flag[0]*1e3:.0f} ms, P {flag[1]:.0f} W" if flag else "no abort"
    print(f"{mode:6s} ramp 1 s, true R {Rf:.1f}x: final estimate {Rest/0.0023:.2f}x, {fs}")
# false-abort / miss check over 100 noise seeds (linear ramp)
for Rf in (1.0,2.0,2.6):
    n=0
    for sd in range(100):
        random.seed(100+sd); _,f=run(0.0023*Rf,1.0,"linear"); n+= f is not None
    print(f"100 seeds, true R {Rf:.1f}x: aborts {n}/100")
