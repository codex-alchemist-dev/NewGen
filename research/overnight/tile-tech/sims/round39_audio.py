# Round 39: audio vs physical limits (proposed, research only). V1: TE 96M ray-steps/s, 2.67 ms block, 6.4 ms motion-to-ear, 412 mW peak.
import numpy as np
blk=2.67e-3; steps=96e6*blk; print(f"TE ray-steps per 2.67 ms block: {steps:,.0f}")
spr=20; bounces=8
for src in (8,32,64):
    rays=steps/(spr*bounces)/src
    for acc_ms in (50,100):
        n=rays*acc_ms/2.67
        print(f"  {src:2d} sources: {rays:5.0f} rays/src/block; accumulated over {acc_ms} ms: {n:6.0f} rays -> energy-response noise ~{100/np.sqrt(n):4.1f}%")
# Laptop crosstalk cancellation (S5): 2x2 inversion gain vs frequency, span 30 cm at 60 cm, head shadow g
c=343; d=0.30; r=0.60
th=np.arctan(d/2/r); dt=0.09*(th+np.sin(th))/c*2   # Woodworth ITD difference between ipsi/contra paths (head radius 9 cm)
print(f"\nXTC: span +-{np.degrees(th):.0f} deg, ipsi/contra delay {dt*1e3:.2f} ms")
for g in (0.7,0.9):
    s=[]
    for f in (200,500,1000,2000,4000):
        w=2*np.pi*f; gain=1/abs(1-(g*np.exp(-1j*w*dt))**2)
        s.append(f"{f} Hz {20*np.log10(gain):5.1f} dB")
    print(f"  contra gain {g}: "+" | ".join(s))
lam=c/6000; print(f"Head-position tolerance at 6 kHz ~ lambda/4 = {lam/4*100:.1f} cm; webcam tracking 30 ms at 20 cm/s = {0.03*20:.1f} cm error")
