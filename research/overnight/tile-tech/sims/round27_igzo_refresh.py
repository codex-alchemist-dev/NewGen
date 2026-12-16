# Round 27: IGZO refresh energy reconciled with missing-tiles r82 (shared sweep 0.01-0.3 pJ/bit, refresh every 0.2 s).
cases={"R18-3 Druid snapshot 64 MB":64*2**20*8,"R18-3 Druid snapshot 256 MB":256*2**20*8,"K4 Kache IGZO 4 GB (V1 Kache size)":4*2**30*8,"K4 Kache IGZO 12 GB (missing-tiles r51 V2 room)":12*2**30*8}
pjs=(0.01,0.03,0.1,0.3); t=0.2
print("mW at one refresh per 0.2 s:"); print(f"{'case':48s}"+"".join(f"{p:>9}" for p in pjs))
for n,b in cases.items():
    print(f"{n:48s}"+"".join(f"{b*p*1e-12/t*1e3:9.2f}" for p in pjs))
print("\nImpact on the ledgers (K4 line was 5 mW):")
for n in ("K4 Kache IGZO 4 GB (V1 Kache size)","K4 Kache IGZO 12 GB (missing-tiles r51 V2 room)"):
    b=cases[n]
    lo,hi=b*0.01e-12/t, b*0.3e-12/t
    print(f"  {n}: {lo*1e3:.1f}-{hi*1e3:.0f} mW; 0.8 W route base 0.41 W -> {0.405+lo:.2f}-{0.405+hi:.2f} W; Supersaver C65 0.248 W -> {0.243+lo:.2f}-{0.243+hi:.2f} W")
