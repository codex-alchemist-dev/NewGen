"""Round 3: loop 2 on the top 5 by value per mm2 (A9, C2, B1, A3, A2) + the H1 ZAM row-grain estimate. G = grounded, A = assumption."""
o = []; p = o.append
p("## A9 camera privacy engine")
px = 3840 * 2160 * 30; cov = 0.10; taps = 25
p(f"L2 4K30 = {px/1e6:.0f} Mpx/s; blur {cov:.0%} of pixels with a 5x5 kernel = {px*cov*taps/1e9:.2f} GMAC/s (A); a 16-lane MAC at 1 GHz gives 16 GMAC/s -> 0.08 mm2 is ample, adds < 1 frame")
p("   Face boxes come from the LPNPU (V1 presence sensing), so A9 itself is only the redaction datapath + a signed 'frames never left IPU' flag in the PSM.")
p("\n## C2 PQC engine")
cyc = {"ML-KEM-768 keygen+encaps+decaps": 100e3, "ML-DSA-65 verify": 120e3, "ML-DSA-65 sign": 400e3}   # A: AVX2 software order of magnitude
nj = 0.5                                       # A: ~0.5 nJ per cycle on a UHE-class core
for k, c in cyc.items(): p(f"L2 software {k}: ~{c/1e3:.0f}k cycles = ~{c*nj/1e3:.0f} uJ; hardware NTT/Keccak core ~1-5 uJ (A)")
p("   1,000 TLS handshakes an hour cost <0.01 % of a core in software, so laptop throughput is NOT the case for C2.")
p("   The case is (1) constant-time hardware (no timing/power side channel on the PSM's long-term keys), (2) PQ secure boot + attestation at ~1.3 ms verify, (3) Xeon TDX attestation volume.")
p("\n## B1 memory tagging")
p(f"L2 4-bit tags: a random mismatch is caught with p = 15/16 = {15/16:.2%}; sync mode SPEC geomean -7.6 % (AmpereOne, G); async mode ~1-2 % (A)")
p("   memory-safety bugs ~70 % of high-severity security bugs (Microsoft, Chromium reports, G). Proposed default: async for apps, sync for browser/kernel/hypervisor processes; HWTD routes tag faults (file 05).")
p("\n## A3 silicon lifecycle monitor")
for eol in (0.03, 0.05):                       # A: end-of-life ageing margin reserved at time zero, as a share of Vdd
    p(f"L2 releasing a {eol:.0%} ageing margin while the part is young: ~{eol:.0%} clock or ~{1-(1-eol)**2:.0%} dynamic power, reclaimed gradually as agents see real ageing")
p("   plus healthiest-octet +3.7 % V8 Fmax on X9 and ~24 % less NBTI ageing from rotation (round 2 loops). Every family benefits from the margin release; only X7/X9 from octet picking.")
p("\n## A2 sensor hub (Atom phone standby)")
Wh = 5.0 * 3.87                                # A: 5,000 mAh phone
for share in (0.18, 0.36):                     # round 1: LPE sensor wakes = 18-36 % of the 0.05 W Supersaver floor
    base = 0.05; hub = base - base * share + 0.0005
    p(f"L2 sensor wakes {share:.0%} of 50 mW: standby {Wh/base:.0f} h -> {Wh/hub:.0f} h with the hub (+{Wh/hub/(Wh/base)-1:.0%})")
p("\n## H1 ZAM row-grain activation (AMD US 12,763,111 B2 precedent)")
zamW, rnd, act, grain = 192, 0.5, 0.4, 64 / 1024   # G: ZAM 1.2 pJ/bit at 20 TB/s = 192 W (V2 input); A: half the traffic row-miss random, 40 % of its energy is activation, 64 B grain of a 1 KB row
save = zamW * rnd * act * (1 - grain)
p(f"L1 saving at 20 TB/s: {zamW} W x {rnd:.0%} random x {act:.0%} activation x (1 - 64/1024) = {save:.0f} W (~{save/zamW:.0%} of ZAM power); area ~1 % of the ZAM logic die (AMD: 1.01 % routing cost)")
p("   At 176 W undocked ZAM runs ~1.5 TB/s (scenario), so the saving there is ~1.5 W; the payoff is docked GPU/RT work with scattered BVH access.")
s = "\n".join(o); print(s); open("loop2_top5.out", "w").write(s + "\n")
