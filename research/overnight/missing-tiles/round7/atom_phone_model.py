"""Round 7: Atom / Atom Ultra lens: standby, verified boot time, thermal throttling. V1 = Atom SKU pages; A = assumption; G = source."""
import math
o = []; p = o.append
Wh = 18.5                                    # V1: representative phone pack
p("## Standby (V1: Supersaver 0.05 W is the assured minimum WITH the display active, ~370 h; it is not a screen-off state)")
parts = {"LPDDR6X self-refresh, 28 GB (A: ~0.3 mW/GB)": 28 * 0.3, "modem idle DRX (A)": 6.0, "Wi-Fi 7 beacon listen (A)": 2.0,
         "LP Island retention + PSM always-on (A)": 2.0, "A2 sensor hub (round 3)": 0.5}
tot = sum(parts.values())
for k, v in parts.items(): p(f"- {k}: {v:.1f} mW")
p(f"L1 screen-off 'Doze' floor today (est.): {tot:.1f} mW -> {Wh/tot*1000/24:.0f} days on 18.5 Wh")
pasr = dict(parts); pasr["LPDDR6X self-refresh, 28 GB (A: ~0.3 mW/GB)"] = 4 * 0.3; pasr["LP Island retention + PSM always-on (A)"] = 0.5
t2 = sum(pasr.values())
p(f"L2 + partial-array self-refresh (only 4 GB live) + C7 MRAM retention for LP Island state: {t2:.1f} mW -> {Wh/t2*1000/24:.0f} days. Biggest remaining item: the modem's DRX.")
p("Correction to round 3: A2's '+20-54 % standby' used the 0.05 W display-on floor as if it were screen-off standby; in the screen-off Doze budget above the hub's value is keeping sensors from waking LPE at all (wake cost, not floor), so the gain is real but should be restated against Doze, not Supersaver.")

p("\n## Verified boot time (V1: Boot Guard + Pluton 2.1 + EGP measurement chain + anti-rollback; no boot-time figure)")
img_mb = 96                                   # A: firmware + kernel + initramfs
ufs = 7.0                                     # A/V1-class: UFS 5.0 ~7 GB/s sequential
sha = 2.0                                     # A: hardware SHA-384 GB/s
sigs, t_sig = 6, 0.1e-3                        # A: 6 ML-DSA verifies in the chain; ~0.1 ms each in on-die hardware (FPGA at 100 MHz measured 1.273 ms, G)
train_cold, train_cached = 0.200, 0.010         # A: LPDDR training cold vs restored from stored values
load = img_mb / 1000 / ufs; hash_serial = img_mb / 1000 / sha
p(f"L1 serial: load {load*1e3:.0f} ms + hash {hash_serial*1e3:.0f} ms + {sigs} PQ verifies {sigs*t_sig*1e3:.1f} ms + LPDDR training {train_cold*1e3:.0f} ms = {(load+hash_serial+sigs*t_sig+train_cold)*1e3:.0f} ms")
p(f"L2 hash-on-read (inline hash in the UFS host path, overlapped with load) + training values kept in C7 MRAM: {(max(load,hash_serial)+sigs*t_sig+train_cached)*1e3:.0f} ms to a verified kernel. Crypto is never the bottleneck; memory training is.")

p("\n## Thermal throttling (V1 Performance 10 W: 'Phone vapor chamber, throttles under sustained load'; Tj max 105 C)")
C = 150 * 0.9                                 # A: 150 g phone, ~0.9 J/gK -> J/K
R = 4.0                                       # A: skin-to-ambient K/W (5 W sustained -> +20 K)
amb, skin_max = 25, 45                        # A: 25 C ambient, ~45 C skin limit
tau = R * C
for W in (6, 8, 10):
    rise = W * R
    if rise <= skin_max - amb: p(f"- {W} W: steady skin {amb+rise:.0f} C, never throttles")
    else:
        t = -tau * math.log(1 - (skin_max - amb) / rise)
        p(f"- {W} W: steady would be {amb+rise:.0f} C; skin limit reached after {t:.0f} s ({t/60:.1f} min) from cold")
p(f"L1 sustainable phone power at 45 C skin: {(skin_max-amb)/R:.1f} W. Balanced (6 W) sits just above it; Performance (10 W) lasts ~6 min (on charger, plus charger heat, A).")
p(f"L2 predictive throttle: HWTD integrates the same RC model (tau = {tau:.0f} s) from tile DTS + board thermistors, so it ramps 10 W -> 5 W smoothly over the last ~60 s instead of a step drop. Package Tj is not the limit: 10 W over 12x10 mm = {10/1.2:.1f} W/cm2.")
s = "\n".join(o); print(s); open("atom_phone_model.out", "w").write(s + "\n")
