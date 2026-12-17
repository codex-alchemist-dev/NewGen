import math
mu0=4e-7*math.pi
# (1) on-die backside VDD/VSS interleaved rails, distributed load, current spreads from distributed DTC/gate fingers
def pair_Lprime(s,w,t):  # H/m, two parallel thin conductors, centre spacing s, ~GMD approx
    return (mu0/math.pi)*math.log(2*s/(w+t))
cases=[("150 nm rail, 1 um pitch",0.5e-6,150e-9,150e-9),("300 nm rail, 1 um pitch",0.5e-6,300e-9,300e-9)]
W=2e-3  # domain width ~2 mm (core 3-4 mm2)
for name,s,w,t in cases:
    Lp=pair_Lprime(s,w,t)
    Npairs=W/(2*s)
    for ell in (100e-6,1e-3):  # travel distance: staged-finger spacing vs half-domain
        L=Lp*ell/Npairs/3  # /3 for uniformly distributed load
        print(f"{name}: L'={Lp*1e6:.2f} pH/um, pairs={Npairs:.0f}, travel {ell*1e6:.0f} um -> {L*1e12:.3f} pH")
# (2) vertical path regulator-under-island to die: N parallel VDD/VSS pillar pairs height h, pitch p, radius r
for h,p,r,area in ((50e-6,40e-6,10e-6,3.5e-6),(100e-6,100e-6,25e-6,3.5e-6)):
    Lpair=(mu0*h/math.pi)*math.log(p/r)
    N=area/(p*p)/2
    print(f"vertical h={h*1e6:.0f} um pitch {p*1e6:.0f} um: per pair {Lpair*1e12:.1f} pH, pairs {N:.0f}, parallel {Lpair/N*1e12:.3f} pH")
# (3) constraint check
for didt in (0.15e9,0.5e9):
    print(f"di/dt {didt/1e9:.2f} A/ns: L for 5 mV = {5e-3/didt*1e12:.1f} pH")
