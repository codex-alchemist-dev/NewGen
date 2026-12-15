"""C1 re-run against the KEPT Elementalist XMX5 baseline (xmx5.md, Francis Dec 15):
 - hardware-paged KV cache + FP8/FP4 KV quantisation  -> baseline KV is 4-bit, paged, lives in ZAM
 - weight streams bypass caches (weights always from ZAM; games keep L3/Kache)
C1 adds only: (1) importance eviction (keep fraction), (2) KV pages placed in Kache gain-cell tiers,
(3) importance/bit-aware refresh governor (energy only, not modelled here).
Inputs: ZAM 6 TB/s effective (V1), 1.2 pJ/bit ZAM + 0.08 pJ/bit fabric (kept V2 / V1).
Kache bandwidth: no V1 figure; floorplan-x9.md fabric budget uses ~10 TB/s for Kache -> swept 4/10/16.
Kache read energy: 0.15 pJ/bit (SRAM/IGZO tier on package, assumption) + 0.08 fabric."""
ZAM_BW=6e12; E_ZAM=1.2e-12; E_FAB=0.08e-12; E_K=0.15e-12
models={'8B GQA':(32,8,128,8e9),'70B GQA':(80,8,128,70e9)}
def kvb(L,H,D,bits,ctx): return 2*L*H*D*bits/8*ctx
out=[]
def row(*a): s=" | ".join(str(x) for x in a); out.append("| "+s+" |")
out.append("| Model, ctx | Case | KV GB | where KV lives | Kache TB/s | tok/s | mJ/token | x vs kept |")
out.append("|---|---|---|---|---|---|---|---|")
for name,(L,H,D,P) in models.items():
  w=P*0.5
  for ctx in (32_000,128_000):
    kv4=kvb(L,H,D,4,ctx)
    base_t=(w+kv4)/ZAM_BW; base_tps=1/base_t; base_e=(w+kv4)*8*(E_ZAM+E_FAB)*1e3
    row(f"{name} {ctx//1000}k","kept XMX5 (paged FP4 KV in ZAM)",f"{kv4/1e9:.2f}","ZAM","-",f"{base_tps:.0f}",f"{base_e:.1f}","1.00")
    cases=[("C1a eviction only (keep 20%)",0.2,False),("C1b Kache placement only",1.0,True),("C1 full (evict 20% + Kache)",0.2,True)]
    for label,keep,inK in cases:
      kv=kv4*keep
      for kbw in ((4e12,10e12,16e12) if inK else (None,)):
        if inK:
          t=max(w/ZAM_BW, kv/kbw); e=(w*8*(E_ZAM+E_FAB)+kv*8*(E_K+E_FAB))*1e3; where="Kache"
        else:
          t=(w+kv)/ZAM_BW; e=(w+kv)*8*(E_ZAM+E_FAB)*1e3; where="ZAM"
        row(f"{name} {ctx//1000}k",label,f"{kv/1e9:.2f}",where,f"{kbw/1e12:.0f}" if kbw else "-",f"{1/t:.0f}",f"{e:.1f}",f"{(1/t)/base_tps:.2f}")
s="\n".join(out); print(s); open("c1_rerun.out","w").write(s+"\n")
# capacity check: does the 128k FP4 KV fit the gain-cell tiers? (SRAM GB x3 IGZO, loop3)
print()
for fam,g in {"Core 500 low":0.5,"Core 500 top":3,"Core i500/Ultra/X9":4}.items():
  room=g*3
  print(f"{fam}: IGZO room {room:.1f} GB | 8B 128k FP4 KV 4.19 GB full -> {'fits' if room>=4.19 else 'no'}; 20% keep 0.84 GB -> {'fits' if room>=0.84 else 'no'}; 70B 128k 20% 2.10 GB -> {'fits' if room>=2.10 else 'no'}")

# X9 V2 case: kept floorplan input ZAM ~42 TB/s peak (whole pool, model sharded over 4 tiles per xmx5.md)
print("\nX9 V2 (ZAM 42 TB/s pool), 8B 128k:")
w=4e9; kv4=kvb(32,8,128,4,128_000)
b=1/((w+kv4)/42e12); print(f"  kept baseline {b:.0f} tok/s")
for kbw in (10e12,16e12,30e12):
  for keep in (1.0,0.2):
    t=max(w/42e12, kv4*keep/kbw); print(f"  Kache {kbw/1e12:.0f} TB/s keep {keep:.0%}: {1/t:.0f} tok/s ({(1/t)/b:.2f}x)")
  t=(w+kv4*0.2)/42e12; 
print(f"  eviction only in ZAM: {1/((w+kv4*0.2)/42e12):.0f} tok/s ({(1/((w+kv4*0.2)/42e12))/b:.2f}x)")
