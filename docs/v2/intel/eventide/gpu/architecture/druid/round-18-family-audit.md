# Druid V2 round 18: family audit against the V1 SKU pages (Dec 18 2026, all proposed)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


> Re-checked in round 19 against the V1 family pages, which win over the SKU pages: all facts here hold except the Atom 500 top die (D360 proposed, D390 on Atom Ultra only) and memory speed (now a range, LPDDR6X-9800 to 10400, DDR6-9000 to 9600). See round-19-family-pages.md.

**Why.** Francis rejected the earlier pitches (Dec 18) because some of them assumed that Atom SKUs use ZAM. They do not. This round checks every family assumption against the V1 SKU pages (`Intel/Eventide/SKU/skus.json` and the 107 SKU deep dives on main) and re-runs every figure that depends on memory. Script: `round18/round18.py`, output `round18/results.txt`.

## 1. What V1 says, family by family

| Family | Druid dies (V1) | Memory (V1) | Kache Kore bLLC | NPU | Package power (V1) |
|---|---|---|---|---|---|
| Atom 500 A3/A5/A7/A9 | D310/D330/D360/D390 | **LPDDR6X-9800, dual-channel, on-package. No ZAM, no DDR6** | **none** | LPNPU only, **no HNPU** | 1 W base / 2 W max (A3, A5); 2 / 3 W (A7, A9) |
| Atom Ultra 500 P3–P9 | D330/D360/D390/D390 | **LPDDR6X-9800, dual-channel. No ZAM** | **none** | LPNPU only, **no HNPU** | 3–7 W base, 5–12 W max |
| Core 500 C3–C9 | D310/D330/D360/D390 | ZAM on-package, 4,125 GB/s | 0.5–3 GB | LPNPU + low-power HNPU | 3–9 W base, 5–15 W max |
| Core i500 I3–I9 | D310/D330/D360/D390 (none on F) | **DDR6-9000 / LPDDR6X-9800, dual-channel, off-package. No ZAM** | 1–4 GB | **no NPU** | 14–72 W base |
| Core Ultra 500 U3–U9 | D310/D330/D360/D390 | ZAM 4,125 GB/s + optional DDR6 | 2–4 GB | HNPU 256 TOPS + LPNPU | 5–24 W base |
| Core Xeon 500 X7/X9 | D390 | ZAM 4,125 GB/s + optional DDR6 | 3–4 GB | HNPU + LPNPU | 34–55 W base |

V1 also gives the Atom Druid envelope as "Min 0.3W standby, max ~3W active", and phone battery figures on "a representative 18.5Wh phone pack".

**Bus widths, sourced.** An LPDDR6 channel is 24 bits wide, made of two 12-bit sub-channels ([Power Systems Design](https://www.powersystemsdesign.com/articles/lpddr6-bandwidth-math-what-you-gain-what-you-pay-what-you-measure/22/23664)). A DDR6 DIMM is 96 bits wide ([ServeTheHome](https://www.servethehome.com/jedec-previews-ddr6-memory-standard-2-35x-more-bandwidth-44-narrower-dimms?type=Enterprise)). Reading V1's "dual-channel" literally gives:
- Atom: **58.8 GB/s** peak.
- i500: **216 GB/s** peak.

**Energy assumptions [A].**
- ZAM: 1.2 pJ/bit (V1).
- LPDDR6X: ~3.4 pJ/bit. This is LPDDR5X at ~4.5 pJ/bit, less JEDEC's ~25% saving.
- DDR6 off-package: ~6 pJ/bit.

## 2. Errors found in my earlier rounds

| Where | What it said | Correct |
|---|---|---|
| round-16-review.md §1, round16.py | "On Atom … the refill comes from ZAM at 400 GB/s" (41.9 µs) | Atom refills from **LPDDR6X**. See §4. |
| round-15-cold-wake.md | "~3–42 µs on Atom with D23" (ZAM burst basis) | See §4 (D29). |
| round-13-low-end.md | Atom A3/A5/A7/A9 "3/4/5/6 W", Atom Ultra "5/6/6/8 W" (generator) | V1 SKU pages: A3/A5 **1/2 W**, A7/A9 **2/3 W**; P-series 3–7 W base, 5–12 W max |
| round-13 §3 phone battery | 19.4 Wh, no memory power | V1's **18.5 Wh**, plus LPDDR6X traffic (§5) |
| round-3 §4 ZAM allocation | stated for Druid generally | Holds on **Core, Core Ultra and Xeon only** |
| HNPU verify assist | stated for Druid generally | Not on Atom (no HNPU) and not on i500 (no NPU) |
| RT compression into Kache ×1.03 | already marked "not on Atom" | Correct; also holds on i500 (it has Kache) |

## 3. Druid's traffic by family (Cyberpunk 2077 Ultra 1080p, median band, ~2.06 GB per frame)

| Druid point | Traffic | ZAM | LPDDR6X (Atom) | DDR6 (i500) |
|---|---|---|---|---|
| D390 at 22 W | 222 GB/s | 2.1 W | not reachable (378% of the bus) | 10.7 W, **103% of the bus** |
| D390 at 8 W | 124 GB/s | 1.2 W | not reachable | 6.0 W, 58% |
| D390 at 3 W (Atom A9 ceiling) | 47 GB/s | 0.45 W | 1.27 W, 79% | 2.2 W |
| D390 at 1.5 W | 23 GB/s | 0.22 W | 0.63 W, 40% | 1.1 W |

- **Atom.** V1 caps Druid at ~3 W, so it needs at most 47 GB/s of the 58.8 GB/s bus. It fits, but it is 80% of the bus at the ceiling. D1's 16 MB L2 and D4 binning save *more* system energy on Atom than on ZAM parts, because every byte costs ~3× more.
- **Core i500.** At 22 W Druid alone would need more than the whole DDR6 bus, which it shares with the CPU. Kache's 1–4 GB bLLC must absorb it. At a 50% hit rate [A], DDR6 sees 111 GB/s and draws ~5.3 W.
  - **Proposed:** on i500, HWTD caps Druid at the point where DDR6 traffic stays ≤ ~60% of the bus after Kache hits.
  - Proposed i500 lead point: 22 W with Kache, otherwise 15 W.
- **Core, Core Ultra, Xeon.** No change: ZAM 256 GB/s sustained and 400 GB/s burst, ~2.1 W.

## 4. Cold wake on Atom: D29 Whole-L2 retention (proposed)

Atom has no Kache, so D25 parking and the D27/D28 refill come from LPDDR6X instead. Druid gets about half the bus while the CPU runs, so ~26 GB/s of payload.

| First frame on Atom | 2 MB slice (D27 + D28) | Whole L2 retained (D29) |
|---|---|---|
| WebGL canvas (1 MB) | +0.4 µs | +0.4 µs |
| Light game (4 MB) | +4.5 µs (80 µs background stream) | +0.4 µs |
| AAA at 3 W (16 MB) | +14 µs (560 µs background stream) | +0.4 µs |

- **D29.** On Atom, keep the **whole L2** in retention after a cut. Retaining 16 MB costs ~1.0 mW at 25 °C (1.7 mW at 85 °C). A refill from LPDDR6X costs 0.46 mJ. HWTD therefore drops the L2 only after **~0.5 s** (0.28 s hot).
- A phone frame gap is far shorter than 0.5 s, so a game never sees a cold L2. This follows Francis's "power cutting stuff like memory is bad".
- **Long idle.** After the drop, Atom returns to ~0.05 mW. The next wake is the 2 MB-slice case: 4.5–14 µs, still under 0.2% of a 120 Hz frame.

## 5. Phone battery, re-run (Atom Ultra P7/P9, D390, casual 3D at 60 fps)

- V1 pack: 18.5 Wh. LPDDR6X traffic is now counted.
- Rest of the phone (unchanged): display 0.9 W, plus CPU, modem and other 0.8 W.

| Load | GPU | LPDDR6X | Hours (was) |
|---|---|---|---|
| Browser WebGL | 0.08 W | 0.03 W | **10.2 h** (10.9) |
| Light 3D | 0.24 W | 0.10 W | **9.1 h** (10.0) |
| Mobile-class 3D | 0.64 W | 0.27 W | **7.1 h** (8.3) |
| Older AAA at low | 1.19 W | 0.50 W | **5.5 h** (6.7) |

## 6. Atom A3 low end, re-run (D310, 1 W base / 2 W max turbo)

| Package | Druid budget [A: CPU 0.4–0.5 W] | Cyberpunk Ultra 1080p | LPDDR6X |
|---|---|---|---|
| 1 W | ~0.6 W | 4.5 fps native, ~7.5 with XeSS Quality | 9 GB/s, 0.25 W |
| 2 W | ~1.5 W | 11.2 fps native, ~18.8 with XeSS Quality | 23 GB/s, 0.63 W |

- A3 is a casual-3D part. WebGL (0.08 W), light 3D (0.24 W) and mobile-class 3D (0.64 W) at 60 fps all fit at base power. An older AAA game at low settings (1.19 W) fits only in turbo.
- The 7.6 fps/W low-end curve itself is unchanged: it is GPU-tile power. Below its 3.6 W knee, D310 sits on the same line as D390.

## 7. What stands, family by family

| Item | Holds on | Changes |
|---|---|---|
| PPW chain 4.03× (GPU tile, 22 W) | Core Ultra, Xeon, Core; i500 within the DDR6 cap | Atom never runs 22 W. Its own figure is V2 vs V1 at 1–3 W: ~1.7–1.8× (round 13) |
| RT compression into Kache ×1.03 | Core, i500, Core Ultra, Xeon | Atom ×1.00 |
| ZAM allocation 256/400 GB/s | Core, Core Ultra, Xeon | Atom ≤ 47 GB/s LPDDR6X; i500 DDR6 behind Kache |
| D25, D27, D28 (cold wake 0.4–3.2 µs) | Core, i500, Core Ultra, Xeon | Atom: D29 |
| HNPU verify assist | Core (low-power HNPU), Core Ultra, Xeon | none on Atom or i500 |
| Laptop battery 4.7 h (ZAM 1.0 W) | Core Ultra, Core | i500 laptops not quoted (DDR6 costs ~2–3 W more) |
| D26, D14, D10, D17/D18, D19–D24, rendering items | all families | none |

## 8. V1 conflicts noted (not changed)
- The i500 SKU pages say "no LP Island on Core i500", but the shared LP Island text says it "is present on every Eventide SKU".
- The Atom and i500 DirectStorage line reads "from DDR6 through ZAM to the Kache Kore bLLC", but neither family has ZAM, and Atom has no Kache.
