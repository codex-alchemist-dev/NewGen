# Round 87: side effects of round 86's in-array refresh + correcting scrub (default bin)
ECC=576/512                       # data+check bits per line
S=3.0                              # scrub period, s (default bin, central)
mw_per_gb=50.4/12                  # round 86 central, 12 GB -> 50.4 mW
mw_lo,mw_hi=21.0/12,178.8/12
kache_bw={"X9 (v1-hub-tiles est.)":35000,"U9/i500 (A: 1/4)":8000,"C9 (A: 1/8)":4000}  # GB/s
print("1) Scrub traffic")
for gb in (12,4,3,1):
    r=gb*ECC/S
    print(f"  {gb:2d} GB live: {r:5.2f} GB/s; " + "; ".join(f"{k} {100*r/v:.3f} %" for k,v in kache_bw.items()))
print("\n2) Supersaver: autonomous scrubber in the Kache controller's always-on slice, power-gated between bursts")
P_act=30e-3; local_bw=100.0; E_wake=10e-6     # A: scrubber+ECC active 30 mW, 100 GB/s local, 10 uJ per power-up
for gb in (1,4,12):
    t=gb*ECC/local_bw; duty=t/S
    p=(P_act*t+E_wake)/S*1e3
    print(f"  {gb:2d} GB live: burst {t*1e3:5.1f} ms every {S:.0f} s ({100*duty:.2f} % duty): {p:.3f} mW vs refresh {gb*mw_per_gb:.1f} mW")
print("  If the scrubber is NOT gated and leaks 2-5 mW (A), that alone equals 0.5-1.2 GB of live refresh.")
print("\n3) Smaller SKUs (V1 L4 IGZO size, central / range)")
for sku,gb,budget in (("C9-594H",3,1.7),("U9-594H",4,2.5),("I9-594HX",4,1.8)):
    c=gb*mw_per_gb; lo=gb*mw_lo; hi=gb*mw_hi
    print(f"  {sku:9s} {gb} GB: {c:5.1f} mW ({lo:.1f}-{hi:.1f}) = {c/budget/10:.2f} % of Efficiency ({lo/budget/10:.2f}-{hi/budget/10:.2f} %)")
