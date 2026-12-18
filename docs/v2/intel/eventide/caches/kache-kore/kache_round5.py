"""Kache Kore round 5: reconcile round 4 (KV energy) with missing-tiles round 18 C1 (KV speed).
One model for both metrics. Decode at batch 1, 8B-class model (Llama-3-8B shape), 128,000-token context.
Streams run in parallel: ZAM serves weights (+ any KV left in ZAM), Kache serves the KV placed in it.
Inputs (tags: F Francis/kept, C coordinator, D derived in ACTIVE.md, O overnight research, A assumption):
  weights INT4, 4.0 GB, always streamed from ZAM (kept XMX5: weight streams bypass caches)      F
  KV FP4 paged (kept XMX5 engine) 32 KB/token -> 4.19 GB; FP8 shown as the round-4 case           F / A
  ZAM pool on X9: 42 TB/s (floorplan-x9, as used by round 18); V1 'effective' 6 TB/s also shown     C / V1
  Kache: 10 TB/s (today's floorplan demand, round 18) and 48 TB/s (proposed peak, ACTIVE.md)        C
  energy: ZAM 1.2 pJ/bit decided (0.57 rated, proposed) + 0.01 fabric; Kache IGZO 0.13-0.36 (D)
"""
W = 8e9 * 0.5
KV = {"FP4 (kept engine)": 2*32*8*128*0.5*128_000, "FP8 (round 4)": 2*32*8*128*1*128_000}
EZ = {"1.2": 1.2e-12 + 0.01e-12, "0.57": 0.57e-12 + 0.01e-12}
EK = (0.13e-12, 0.36e-12)

def run(Z, K, kv, f):
    t = max((W + (1-f)*kv)/Z, f*kv/K)
    return 1/t

def energy(kv, f, ez, ek):
    return ((W + (1-f)*kv)*8*ez + f*kv*8*ek)*1e3   # mJ/token

def fstar(Z, K, kv):
    return min(1.0, (W+kv)*K/(kv*(K+Z)))

for kvname, kv in KV.items():
    print(f"\n=== KV {kvname}: {kv/1e9:.2f} GB at 128k; weights {W/1e9:.1f} GB ===")
    for Z in (42e12, 6e12):
        base = run(Z, 1, kv, 0.0)
        print(f"ZAM {Z/1e12:.0f} TB/s | all-ZAM: {base:,.0f} tok/s, "
              f"{energy(kv,0,EZ['1.2'],0):.1f} mJ (1.2) / {energy(kv,0,EZ['0.57'],0):.1f} mJ (0.57)")
        print(f"   break-even Kache BW for all-in-Kache: {Z*kv/(W+kv)/1e12:.1f} TB/s")
        for K in (10e12, 24e12, 48e12):
            for label, f in (("all-Kache", 1.0), ("balanced", fstar(Z, K, kv))):
                s = run(Z, K, kv, f)
                e12 = [energy(kv, f, EZ['1.2'], ek) for ek in EK]
                e57 = [energy(kv, f, EZ['0.57'], ek) for ek in EK]
                b12 = energy(kv, 0, EZ['1.2'], 0); b57 = energy(kv, 0, EZ['0.57'], 0)
                print(f"   Kache {K/1e12:>2.0f} | {label:9s} f={f:.2f} | {s:7,.0f} tok/s ({s/base:.2f}x) | "
                      f"{e12[0]:.0f}-{e12[1]:.0f} mJ ({1-e12[1]/b12:.0%}-{1-e12[0]/b12:.0%} lower) @1.2 | "
                      f"{e57[0]:.0f}-{e57[1]:.0f} mJ ({1-e57[1]/b57:.0%}-{1-e57[0]/b57:.0%} lower) @0.57")
