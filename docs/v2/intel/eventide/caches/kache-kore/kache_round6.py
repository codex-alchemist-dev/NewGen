"""Kache Kore round 6: answers to the coordinator's review (Dec 18).
1. Retention 220 mW vs X9 53/59 mW   2. Where cold data goes on step 2, and the refill cost
3. Hot-tier hit toward 3 ns            4. Max context and 70B KV at 48 TB/s
Tags in ROUND6.md. Inputs are the earlier rounds' figures unless marked A (assumption made here)."""
GB = 1e9
X9 = 16e9; HOT = X9/3.5; IGZO = X9 - HOT          # hot tier 1/3.5 of capacity (A, round 1)
EZ_DEC, EZ_RAT = 1.21e-12, 0.58e-12               # ZAM decided 1.2 / rated 0.57, + 0.01 fabric
EI = (0.13e-12, 0.36e-12); E_PLAN = 0.4e-12       # IGZO-tier hit (derived), planning figure
print(f"X9 hot tier {HOT/GB:.2f} GB, IGZO tiers {IGZO/GB:.2f} GB")

print("\n== 2. Step 2: where the hot tier's 4,571 MB goes, and the refill ==")
KEPT = 64e6; MOVED = HOT - KEPT
def mj(b, e): return b*8*e*1e3
for dirty in (0.1, 0.3):
    print(f"\n dirty share of moved lines {dirty:.0%} (A)")
    # Route R1 'Demote': every moved line goes to IGZO; IGZO makes room by dropping its coldest CLEAN lines
    # (ZAM holds them) and writing back its coldest DIRTY lines to ZAM.
    w_igzo = [mj(MOVED, e) for e in EI]
    wb = mj(MOVED*dirty, EZ_DEC)
    print(f"  R1 demote to IGZO: write {w_igzo[0]:.1f}-{w_igzo[1]:.1f} mJ + displaced dirty write-back {wb:.1f} mJ (1.2)")
    # Route R2 'Drop clean, demote dirty': clean hot lines are dropped (ZAM holds them); only dirty go to IGZO
    w2 = [mj(MOVED*dirty, e) for e in EI]
    print(f"  R2 drop clean, demote dirty: write {w2[0]:.1f}-{w2[1]:.1f} mJ, displaced write-back {mj(MOVED*dirty*dirty,EZ_DEC):.1f} mJ")
for frac in (0.05, 0.25, 1.0):
    b = MOVED*frac
    print(f"\n refill on wake, {frac:.0%} of moved lines touched again ({b/GB:.2f} GB):")
    print(f"   from IGZO: {mj(b,EI[0]):.1f}-{mj(b,EI[1]):.1f} mJ, first touch 8.6-13.0 ns, bulk {b/48e12*1e6:.0f} us at 48 TB/s")
    print(f"   from ZAM:  {mj(b,EZ_DEC):.1f} mJ decided / {mj(b,EZ_RAT):.1f} mJ rated, first touch 31-59 ns (ZAM r5), bulk {b/42e12*1e6:.0f} us at 42 TB/s")
# what step 2 saves at 85 C vs step 1 (RETENTION: 18.0 -> 0.38 mW)
for t in (10, 60, 600):
    print(f"   step 2 saving after {t:>3} s at 85 C: {(18.0-0.38)*t:.0f} mJ")

print("\n== 3. Hot-tier hit, CPU circuit path (ACTIVE.md budget) ==")
WIRE = 1.1/16                                     # ns per mm, from 2 x 8 mm = 1.1 ns
base = dict(detect=0.5, hop=0.10, tag=1.0, route=2*8*WIRE, bank=1.0, back=0.10, fill=0.3)
steps = [
 ("today (round 2)", {}),
 ("L1 Alloyed Tags: tag read with the data, compare overlaps the burst", dict(tag=0.1)),
 ("L2 Near-Port Banks: CPU-hot lines in banks <=2 mm from the port", dict(tag=0.1, route=2*2*WIRE)),
 ("L3 Early Probe: Kache request issued on L3 miss-predict, beside the L3 tag", dict(tag=0.1, route=2*2*WIRE, detect=0.25)),
 ("L4 fast near-port macro (short bitlines, 04A)", dict(tag=0.1, route=2*2*WIRE, detect=0.25, bank=0.6)),
]
for name, ch in steps:
    d = {**base, **ch}; print(f"  {sum(d.values()):.2f} ns  {name}")
# GPU path: packet router 0.5 ns per hop -> circuit-switched reserved path for GPU Kache traffic
g = 0.79-0.5
for name, hop in (("GPU packet path", 0.79), ("GPU circuit path (L5)", g)):
    d = {**base, 'hop': hop, 'back': hop, 'tag': 0.1}
    near = {**d, 'route': 2*2*WIRE, 'detect': 0.25, 'bank': 0.6}
    print(f"  {name}: Alloyed only {sum(d.values()):.2f} ns, all levers {sum(near.values()):.2f} ns")
pitch = (553/2)/384                                # mm^2 per bank, 06E footprint 553 mm^2 over 2 tiers, 384 banks
nb = 3.1416*2**2/2/pitch
print(f"  near-port region: {nb:.0f} banks per port within 2 mm (bank {pitch:.2f} mm^2), ~{nb*12:.0f} MB at 12 MB/bank (A)")

print("\n== 4. Max context and 70B at 48 TB/s (X9, ZAM 42 TB/s, FP4 paged KV, INT4 weights) ==")
Z, K = 42e12, 48e12
models = {"8B (Llama-3-8B shape)": (32, 8e9), "70B (Llama-3-70B shape)": (80, 70e9)}
for name, (L, P) in models.items():
    per_tok = 2*L*8*128*0.5; W = P*0.5
    print(f"\n {name}: KV {per_tok/1024:.0f} KB/token FP4, weights {W/GB:.0f} GB INT4")
    for cap_name, cap in (("IGZO tiers 11.4 GB", IGZO), ("whole X9 Kache 16 GB", X9), ("12 GB Kache (X7, Ultra, i500 top)", 12e9)):
        print(f"   max context in {cap_name}: {cap/per_tok/1000:,.0f}k tokens")
    print(f"   KV keeps pace with the weight stream up to {W*K/Z/per_tok/1000:,.0f}k tokens")
    for ctx in (128_000, 256_000, int(IGZO/per_tok), int(X9/per_tok)):
        kv = per_tok*ctx
        if kv > X9: continue
        base_t = (W+kv)/Z; t = max(W/Z, kv/K)
        e0 = (W+kv)*8*EZ_DEC*1e3; e1 = [(W*8*EZ_DEC + kv*8*e)*1e3 for e in EI]
        print(f"   ctx {ctx/1000:>4.0f}k KV {kv/GB:5.2f} GB: all-ZAM {1/base_t:6,.0f} tok/s {e0:4.0f} mJ | KV in Kache {1/t:6,.0f} tok/s ({base_t/t:.2f}x) {e1[0]:.0f}-{e1[1]:.0f} mJ ({1-e1[1]/e0:.0%}-{1-e1[0]/e0:.0%} lower)")
