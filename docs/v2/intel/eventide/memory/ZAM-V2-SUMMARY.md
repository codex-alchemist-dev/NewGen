# ZAM memory tile V2: summary of rounds 1–8 (for the morning)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


Refreshed after round 11 (Dec 17); the thread is holding here until Francis rules. Status: everything here is PROPOSED unless it is marked decided. Francis decides. Detail and sources are in `ZAM-V2-ROUND1.md` to `ROUND11.md`, in this folder.

## 1. What stays from V1 (verbatim anchors)
- "Intel Z-Angle Memory". "Each ZAM stack contains multiple DRAM dies connected via wide I/O interfaces".
- 2–3 TB/s per controller. "Up to 1 TB" of ZAM plus 1 TB of DDR6.
- Inline ECC on every ZAM SKU. TME-MK (AES-XTS) over ZAM and DDR6 on every family.
- HWTD scheduling and power-cutting are V1 givens. Round 1 has the full V1 framing.

## 2. Headline figures
| Metric | V1 | V2 decided | Proposed, rated | Proposed, stretch |
|---|---|---|---|---|
| Energy per moved bit | ~1.1 pJ/bit | 1.2 pJ/bit | **0.57** | **0.32** (0.21 with sub-row activation) |
| + TME-MK at line rate (R6) | — | — | +0.08 pJ/bit | +0.08 |
| All-in with TME-MK, over-engineered route (R11) | — | — | — | **~0.158 pJ/bit** blended (0.135 streams); ~0.12 per user bit. X9 ≈ 53 W at 42 TB/s. Coordinator checked the arithmetic. |
| X9 bandwidth | 5–6 TB/s | ~42 TB/s (8 stacks) | 64 TB/s option (R2 Z9, changes a decided figure) | — |
| X9 ZAM power at 42 TB/s | — | ~403 W | ~192 W | ~108 W |
| In-Stack Decode, 70B INT4, X9, TME-MK on (R3, R8 reply to HNPU) | — | — | **~2,100 tok/s** (74 TB/s at 290 W) | **~3,540 tok/s**; ceiling with every round 11 lever: **~11,400 tok/s** (0.09 pJ/bit in-stack, ~400 TB/s at 290 W; sent to the NPU thread) |
| Latency (R5): row hit / closed / conflict | "raw access latency is approximately 40% higher than GDDR7" | — | 31 / 45 / 59 ns | 24 / 31 / 38 ns on near rows |
| Idle per stack, refresh basis (R5) | — | 161 mW (commodity basis, no temperature) | 28 mW all-in at ≤45 °C, flat 640 ms | — |
| ZAM idle per family, ≤45 °C (R5–R6) | — | — | C 1.7 · U3 1.8 · U7 3.4 · U9 5.0 · X7 5.6 · X9 7.3 mW (stretch floor + Z6/Z7 + scrub) | — |
| ZAM idle per family, 85 °C (R7) | — | — | C 3.6 · U3 5.5 · U7 7.2 · U9 8.8 · X7 20.5 · X9 22.3 mW, **conditional** on 06E-M's 10× margin holding at 85 °C | With M1: 1.6–6.9 mW (R8) |
| Refresh reduction end to end, X9 idle (R6 §5) | — | — | ~179× (1,288 → 7.3 mW). The first ~7× is a basis correction, not new technology | — |
| Row-hammer cost (R7) | — | "disturb weak" (does not fit ZAM, see §4) | **0% performance**, 0.12% capacity | — |

## 3. Technology roster (all proposed)
| Code | Name | What it does | Round |
|---|---|---|---|
| P1 | Memory Hand-Off Gate | HWTD cuts the external DDR path when ZAM covers the load | R1 |
| P2 | Encryption lanes | TME-MK sized for the pool: 6 engines per stack, 48 on X9, ~2 ns | R1, R6 |
| P3 | ZAM telemetry tap | Counters into HWTD | R1 |
| P4 | Page migration engine | Moves pages inside the pool (also used by Z5 and S4) | R1 |
| P5 | Interleave map | 256 B granule across 8 stacks | R1 |
| P8, P9 | Low-swing TSVs, near-stack compute | Folded into Z3 and Z4 | R1 |
| Z1 | Mini-Row Activation | 128 B rows for random misses (0.45 → 0.135 pJ/bit activation) | R2, R3 |
| Z2 | Z-Path Banks | Per-bank TSV bundles; datapath 0.35 → 0.15 pJ/bit | R2 |
| Z3 | Whisper TSVs | Vertical 0.15 → 0.06 pJ/bit | R2 |
| Z4 | In-Stack Decode | GEMV lanes in each base die, native W4A8, 44 TOPS per stack rated; shared with the HNPU thread | R2, R3, R8 |
| Z5 | Near Rows | HWTD-pinned 1/8 of each bank, array time −50% | R2, R5 |
| Z6 | Deep Retention Bins | Sourced 8× at ≤45 °C, 4× at 85–105 °C (round 2's 14× withdrawn) | R2, R3 |
| Z7 | Free-Page Refresh Skip | Refresh only pages in use (~32× on X9 idle) | R2 |
| Z8, Z9 | Quad-Tier Layers, Fast TSV lanes | Options that **change decided** capacity and bandwidth | R2 |
| F1–F4 | Pulse Pumps, Whisper Island, Dark Park, Weak-Row Repair | Stretch periphery floor of 0.81 mW per stack | R4 |
| QoS | Four classes | 0.25 TB/s real-time reserve; 20% latency cap; In-Stack Decode capped at 70% of bank time (it never binds, since decode is power-bound) | R5 |
| E1 | Three-tier ECC with Layer-Kill | On-die SEC, line symbol code, a layer erasure across 8+1 layers; 30-year FIT plan | R6 |
| S1–S5 | **Hammer Shield** | Restore-aware per-victim counters; victim refreshes in freed refresh slots; Kache Shield and Sweep Pass; HWTD telemetry; Activation Credit. Accepted by the coordinator as proposed | R7 |
| L1–L6 | Two-Rung Base Die, compress-then-encrypt, Hush Bonds, 0.1 V Z-Path, Bank-Edge XTS, AES-128 option | Route to ~0.158 pJ/bit all-in with TME-MK; L1 costs ≈1.3% base-die area (flagged) | R11 |
| M1 | IGZO Access Cell | 06E IGZO vertical FET as the 1T1C cell transistor (OCTRAM-style). Closes the 85 °C retention question by design | R8 |

## 4. Corrections and findings Francis should know
1. **The FOveros link** in round 1 P7 used V1's 0.08 pJ/bit. The decided figure is 10 fJ/bit, so the link is ~3.4 W rather than 27 W (corrected in R2).
2. **The decided 0.161 W per stack** traces to an HBM4E-class placeholder (commit 447600e), scaled ×2 in PR 213. It has no temperature and predates 06E-M. The corrected split is in R5.
3. **ZAM's cell is 1T1C.** V1 says DRAM dies, and DEC16 §5 says access transistors and a 10× JEDEC target. The "no shared plate" disturb basis covers the IGZO Kache tiers only, and the plate is not the hammer mechanism anyway. 06E SECURITY.md is corrected (PR 638). DECISIONS.md line 53 and FRANCIS-DECISIONS "Disturb" still group ZAM with the gain cells; they are left for Francis.
4. **The 06E docs leave the 85 °C retention margin open** (DEC16 §5, which waits on a measurement). R7's 85 °C idle row is conditional until Francis picks.
5. **TME-MK at line rate** costs ~0.08 pJ/bit (~27 W at 42 TB/s). That is the reason In-Stack Decode is ~2,100 tok/s, not ~2,500.

## 5. V1 conflicts (flag on the page, none silently fixed)
- 8 stacks against V1's 2 controllers, and the per-controller bandwidth (R1 §3.1–2).
- C-series bandwidth: 10.5 TB/s against "5–6 TB/s". Core 500 keeps 5–6 TB/s with a footnote (R3).
- X9 capacity: the tile page and hub say 1 TB; the SKU pages say 2 TB.
- Kache latency: ~8 ns, 9 ns or 12 ns depending on the page.
- DDR6 speed grades: 9600+ against 9000 and 9400.
- The hub's "Zettascale" name, and its third-controller badge.

## 6. Francis's list, consolidated (deduplicated; superseded items dropped)
1. **Energy figure:** adopt 0.57 pJ/bit rated (0.32 stretch) in place of 1.2? Add TME-MK's 0.08 on top?
2. **Idle basis:** replace 0.161 W per stack with the split (0.092 mW per GB at 640 ms and ≤45 °C, plus a floor)? Floor at the stretch 0.81 or the rated 2.5 mW per stack?
3. **06E-M access device:** silicon FET with negative wordline (85 °C margin unproven) or **M1 IGZO (recommended)**?
4. **Hammer Shield** in place of the decided "disturb weak, scrub and ECC" for ZAM. Threshold 512 or 256? Fix the DECISIONS "Disturb" grouping?
5. **Z8 and Z9:** raise capacity (512 GB per stack) or bandwidth (64 TB/s X9)? Both change decided figures.
6. **In-Stack Decode:** a native W4A8 GEMV engine in each base die, 44–86 TOPS per stack?
7. **ECC:** Layer-Kill layout, and a ZAM FIT share of 0.2 inside 06E's 1.2?
8. **C-series page figure:** 5–6 TB/s (no V1 change) or 10.5 TB/s (flagged)?
9. **Measurements:** 06E-M retention distribution at 45, 85, 95 and 105 °C; capacitor leakage if M1 is chosen.
10. **Controller mapping** for 8 stacks.
12. **Round 11:** adopt the Two-Rung Base Die (≈1.3% base-die area)? 128-bit XTS keys? Headline 0.158 per moved bit or 0.12 per user bit?
11. **The ZAM name** on the hub ("Z-Angle" against "Zettascale").

Resolved since the rounds were written: the cell-type question (R6 Q1) is answered by R7 and R8. H1 counters (R6 Q2) are superseded by Hammer Shield. The 0.161 W question (R3 Q2, R4 Q1) is answered by R5.

## 7. Audit (round 10)
- **V1 quotes:** every quote in rounds 1–8 was checked against the text of the V1 Eventide pages. Fixed:
  - Round 1: five sentences cut mid-way now end in "…", and the photonic line now reads "448 Tbps of aggregate bandwidth at 0.08 pJ/bit".
  - Round 2: two paraphrases presented as quotes now use V1's own words: "Memory power draw −75%" and "raw access latency is approximately 40% higher than GDDR7".
  - The quotes that remain are V1 text or are attributed to their own source (decisions, papers).
- **Stale figures:** rounds 1–7 now carry a "Superseded in later rounds" banner under the title. Each banner names the newer figure and the round that has it. The text below each banner is unchanged.
- **Product voice:** the technology rosters contain no speculative or TRL wording. "Target" appears only when quoting the decided 06E-M retention target.
- **Decode stretch with TME-MK:** 0.21 + 0.08 = 0.29 pJ/bit, because INT4 weights barely compress. Round 6's ~0.25 assumes compression first.

