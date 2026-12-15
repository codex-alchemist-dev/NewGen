"""Round 31: speculation loop 3 on the brief's top 5 (B1, C2, A3+MF1, C6, TH2). Small checks only. (A)=assumption."""
L=["# Round 31 numbers\n"]
# B1: tags ride with the line on the photonic fabric (16 tag bits per 64 B line = 3.1 %)
bw=5.5e12; ebit=10e-15
L.append(f"B1 fabric: tag bits on X9 ZAM traffic at V1 5.5 TB/s cost {bw*8*16/512*ebit*1e3:.1f} mW at 10 fJ/bit; at 42 TB/s {42e12*8*16/512*ebit*1e3:.0f} mW.")
L.append(f"B1 carve-out alternative at 2 TB: {2048*16/512:.0f} GB of tags (ECC-bit route = 0 GB).")
# A3+MF1: daily in-field scan energy on idle cores
for name,cores in (('X9',288+16),('594H',40),('Atom Ultra',9)):
    s=cores*0.2; L.append(f"A3+MF1 {name}: {cores} cores x 0.2 s scan/day (A) = {s:.0f} core-s; at 1 W/core {s/3600*1e3:.1f} mWh/day.")
# TH2: detectability of a 10 % degradation
for label,R,P in (('canon dock chain 0.0023 K/W at 2 kW',0.0023,2000),('same chain at 176 W undocked-scale power',0.0023,176),
                  ('thermal ping: 20 W step on one small tile, die->VC 0.15 K/W (A)',0.15,20),('thermal ping on ZAM stack, 0.4 K/W (A)',0.4,20)):
    L.append(f"TH2 {label}: dT {R*P:.2f} K, 10 % degradation = {R*P*0.1:.3f} K (sensor res ~0.1 K, A) -> {'detectable' if R*P*0.1>=0.1 else 'not detectable'}")
open('loop3_top5.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
