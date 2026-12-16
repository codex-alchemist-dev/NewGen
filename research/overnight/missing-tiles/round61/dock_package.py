# Round 61: "Start here" set on the X9 dock case (2 kW, canon VC-fin dock).
# Inputs are earlier-round numbers (see 66-...md). Assumptions marked (A).
P=2000.0; Tj_base=94.7; Tj_max=105.0
# 1. A4+PW2 with tile-tech R4-5 (one chain)
eff=0.946; loss=P/eff-P; k=0.034       # K per W of on-package regulator loss
Tj_a4=Tj_base+loss*k
print(f"1 A4 chain: loss {loss:.0f} W, input {P/eff/48:.1f} A at 48 V, Tj {Tj_a4:.1f} C, margin {Tj_max-Tj_a4:.1f} K")
# 2. B1 tags at 42 TB/s ZAM
bw=42e12; line=64; lines=bw/line; e_cmp=0.1e-12   # (A) 0.1 pJ per 16-bit tag compare
print(f"2 B1: {lines/1e9:.0f} G lines/s, extra ZAM traffic 0 B/s (tags in ECC bits), compare power {lines*e_cmp*1e3:.0f} mW = {lines*e_cmp/410*100:.3f} % of ZAM 410 W")
kache_tag_ovh=16/(64*8)
print(f"  Kache must carry tags too: {kache_tag_ovh*100:.1f} % of capacity unless Kache ECC holds them")
# 3. MF1 scans across 372 cores while docked
cores=372; uhp=8; core_s=74.0; hold=0.2
scans=core_s/hold; gap=86400/scans; uhp_scans=scans*uhp/cores
print(f"3 MF1: {scans:.0f} scans/day (one per {gap:.0f} s), throughput cost {core_s/(cores*86400)*1e6:.1f} ppm, UHP scans/day {uhp_scans:.1f}")
print(f"  a 200 ms hold vs an 8-40 ms V8 window: 5-25x longer -> never scan an armed UHP core")
# 4. TH2 contact measurement on the thermal-gate ramp
R=0.0023
for name,tj in (("no A4 loss",Tj_base),("with A4 loss",Tj_a4)):
    extra=(Tj_max-tj)/P; print(f"4 TH2 {name}: abort if R > {R+extra:.4f} K/W = {(R+extra)/R:.1f}x nominal")
for step in (176,500,1000,2000):
    print(f"  ramp step {step:4d} W: nominal dT {step*R:.2f} K, a +50 % fault shows as {step*R*0.5:.2f} K")
# 5. DBG1 trace
tr=8e9; ring=64*2**20
print(f"5 DBG1: ring holds {ring/tr*1e3:.1f} ms of trace; photonic energy {tr*8*10e-15*1e3:.2f} mW (10 fJ/bit)")
