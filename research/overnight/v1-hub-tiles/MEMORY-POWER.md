# Memory power at V1's stated bandwidths vs V1's envelopes (reference only)

This is overnight research, not V2. Nothing here is a decision.

## Energy per bit
- **GDDR7 ≈ 4.5 pJ/bit** ([Faceofit table](https://www.faceofit.com/hbm3-vs-hbm4-vs-gddr7/); secondary source, B-grade).
- **V1 ZAM = "−75% vs GDDR7"** (ZAM page), which gives **≈1.1 pJ/bit**. This lands almost exactly on the **V2 input of 1.2 pJ/bit** (floorplan notes: 192 W at 20 TB/s). **V1 and V2 agree here.**
- **HBM3E / HBM4:** the sources conflict. One report gives "3–5 pJ/bit" for current HBM and 7–9 or "below 5" for HBM3E/HBM4 ([PatSnap Eureka](https://eureka.patsnap.com/report-hbm4-energy-metrics-bandwidth-per-watt-and-pj-bit-benchmarks)). Either way, ZAM at about 1.1 pJ/bit is 3–4× better than today's HBM. That is a claim to keep, and it matches the "below HBM" framing.
- **LPDDR5X ≈ 6.5–7.5 pJ/bit** (same PatSnap report, C-grade). **LPDDR6 is about 20% more power-efficient** than LPDDR5X (SK hynix, via [Tom's Hardware](https://www.tomshardware.com/pc-components/dram/sk-hynix-introduces-turbocharged-lpddr6-33-percent-faster-and-20-percent-more-power-efficient-than-lpddr5x-16gb-chips-deliver-10-7-gbps-uses-10nm-node)). That gives roughly 5.2–6 pJ/bit for LPDDR6-class memory. V1's LPDDR6X is assumed similar.

## ZAM power at full bandwidth, per family (≈1.125 pJ/bit)
ZAM GB/s and Performance TDP both come from the sibling `sku-matrix.csv`.

| Family | ZAM bandwidth | ZAM power at full rate | Performance TDP | ZAM ÷ TDP |
|---|---|---|---|---|
| Core 500 | 3,575–4,125 GB/s | **32–37 W** | 5–15 W | **2.1–7.4×** |
| Core Ultra 500 | 3,575–5,088 GB/s | 32–46 W | 9–53 W | 0.6–5.1× |
| Core Xeon 500 (X9 etc.) | 4,813–5,500 GB/s | 43–50 W | 87–176 W | 0.25–0.57× |
| X9 hub figure | "5–6 TB/s effective" | 45–54 W | 176 W | 26–31% |
| V2 X9 input (context) | ~42 TB/s peak | ~400 W | 2,000 W docked | ~20% |

## Atom and Atom Ultra (LPDDR6X, about 5.2–6 pJ/bit)
V1 states **no LPDDR6X bandwidth** for Atom. The sibling matrix's Atom "ZAM GB/s" values are a model artifact; the pages say "no ZAM" (see FAMILY-TECH-MAP). For scale:

| Bandwidth | Power |
|---|---|
| 50 GB/s | 2.1–2.4 W |
| 100 GB/s | 4.2–4.8 W |
| 200 GB/s | 8.3–9.6 W |

Against Atom's 2–3 W Performance envelope, **even 50 GB/s of sustained traffic would use most of the budget.**

## Findings (reference only)
1. **V1's "−75% vs GDDR7" and V2's 1.2 pJ/bit are the same number** (≈1.1 vs 1.2). There is nothing to reconcile.
2. **Core 500's ZAM bandwidth can't run flat out inside its own envelope.** Full-rate ZAM is 32–37 W against a 5–15 W Performance TDP, which is 2–7× over. This is fine as a peak or burst figure, but V1 never says "peak". The same holds for the low-TDP Core Ultra parts.
3. **On Xeon/X9, ZAM at full rate is 26–31% of 176 W.** That is significant but workable, and it sits alongside the fabric's up to 20% (FABRIC-LOAD). Together, memory and fabric at full load would take about half of the 176 W Performance envelope before any compute.
4. **Atom's memory power is unbudgeted,** and at phone bandwidths it alone could use Atom's whole envelope. This adds to [ATOM-POWER](ATOM-POWER.md).

Caveats: full-rate figures are upper bounds; real traffic is bursty. The pJ/bit sources are secondary, and the HBM figures conflict. Self-refresh and idle power are not included (V2 notes give ZAM SR 0.161 W per stack).
