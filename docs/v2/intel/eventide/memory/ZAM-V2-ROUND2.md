# ZAM memory tile V2: round 2, every number pushed (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


> **Superseded in later rounds (audit, round 10).** The text below is kept as written; these items have newer figures:
> - Z6's 14× is withdrawn; the sourced figure is 8× at ≤45 °C and 4× at 85–105 °C (round 3 §1).
> - §2 'X9 idle refresh power' and §6 per-family idle (10–43 mW) use the decided 0.161 W basis. They are superseded by round 5 §1.4 and round 7 §3 (≤45 °C 1.7–7.3 mW; 85 °C conditional).
> - Z4 tok/s figures are without TME-MK. With V1's always-on TME-MK: ~2,100 rated, ~3,540 stretch (round 6 §3; summary §2).

Status: PROPOSED. Docs only. Nothing here is decided. Francis decides.
Builds on `ZAM-V2-ROUND1.md` and the decided facts in `NOTES.md`. Nothing decided is re-proposed. Items that would change a decided V2 figure are marked **CHANGES DECIDED** and are offered as options.

## 0. What stays (V1 framing, verbatim)
- "ZAM is bandwidth-optimised, not latency-optimised" and "bandwidth is the bottleneck, not latency". Every push below is a bandwidth or energy push first. The latency item (Z5) speeds up only rows that HWTD picks and leaves the tile's bandwidth-first point alone.
- "Intel Z-Angle Memory is a proprietary vertical-stack memory architecture purpose-built for bandwidth and density". The capacity and TSV items keep the vertical stack.
- "photonic-proximity mounting" over FOveros 2.0. The link term uses the V2 FOveros figure.
- "The Hardware Thread Director's workload classification feeds directly into the memory scheduler" and "power states per channel". Refresh and power items are HWTD-driven. No stack is ever gated (Francis).

## 1. Real-world anchors (read Dec 17 2026)
| Anchor | Figure | Source |
|---|---|---|
| Intel + SAIMEMORY ZAM (HB3DM) | 9 layers (8 DRAM + 1 base), ~1.125 GB/layer, ~10 GB/stack, ~5.3 TB/s per stack, 171 mm² die, ~0.25 Tb/s/mm², ~13,700 TSVs per layer, ~3 µm silicon between layers, hybrid bonded, ~40% less power than HBM; VLSI 2026 paper, prototype FY2027, product FY2029 | TrendForce Apr 30 2026; TechRadar |
| HBM4 / HBM4E | 10 µm bond pitch; HBM4E >13 Gb/s/pin, 3.25 TB/s per stack; energy per bit 30–40% below earlier HBM | SemiEngineering |
| Hybrid bonding vs microbumps | "an order of magnitude lower energy per bit" | SemiEngineering |
| IGZO 2T0C gain cell | >400 s retention (2020), >1,000 s (2021), >4.5 h (2023); 10¹¹ cycles; <10 ns write; 7 ks at 85 °C cited (IEDM 2022 title) | imec |
| SK hynix AiM | internal bandwidth 16× external (GDDR6-AiM, 512 vs 32 GB/s per die); 8× on LPDDR-AiM | Hot Chips 2024 |
| FOveros 2.0 V2 (decided) | 1 Pbps aggregate (125 TB/s), 10 fJ/bit (0.01 pJ/bit) | `foveros-2/DECISIONS.md` D4, P10 |

**Correction to round 1, P7:** round 1 priced the link at the V1 figure of 0.08 pJ/bit (about 27 W at 42 TB/s). The decided V2 FOveros figure is 0.01 pJ/bit, so the link costs **about 3.4 W at 42 TB/s**. The conclusion holds and grows stronger: the energy is in the stack, not the link.

## 2. Headline figures (all PROPOSED)
| Metric | V1 | V2 decided | Round 2 rated | Round 2 stretch |
|---|---|---|---|---|
| Energy per moved bit | ~1.1 pJ/bit (from V1's ZAM-vs-GDDR7 table, "Memory power draw −75%") | 1.2 pJ/bit | **0.57 pJ/bit** | **0.32 pJ/bit** |
| Energy per user bit (kept 1.3× compression) | — | 0.92 | **0.44** | **0.25** |
| Watts per TB/s | — | 9.6 W | **4.6 W** | **2.6 W** |
| Bandwidth per stack, external | 2–3 TB/s per controller | 5.25 TB/s | **8 TB/s** (CHANGES DECIDED) | 8 TB/s |
| X9 external peak (8 stacks) | 5–6 TB/s | ~42 TB/s | **64 TB/s** (CHANGES DECIDED) | 64 TB/s |
| X9 ZAM power at peak | — | ~403 W at 42 TB/s | **~292 W at 64 TB/s** | **~164 W at 64 TB/s** |
| Same 42 TB/s, power | — | ~403 W | **~192 W** | **~108 W** |
| In-stack bandwidth (Z4), peak | — | — | 64 TB/s per stack, 512 TB/s X9 | same |
| Capacity per stack | — | 256 GB | 342 GB | **512 GB** (X9 4 TB, CHANGES DECIDED) |
| X9 idle refresh power | — | ~1.3 W (0.161 W × 8) | **~0.09 W** (bins only, Z6) | **~0.04 W** (bins + free-page skip + 5 mW/stack periphery floor, Z7) |
| Refresh share of bandwidth, ≤85 °C | ~10% upper bound at 64 ms | ~1% at 640 ms | **~0.07%** | same |
| Array time, HWTD-pinned rows | — | — | **−50%** | same |

Peak figures are full-bandwidth only. Typical use runs far below peak. No duty-cycle figure exists yet (open question 6).

## 3. The per-bit energy budget
Model split of the decided 1.2 pJ/bit (round 2 model, built so that the terms add up to the decided figure; it is not a measurement):

| Term | Decided 1.2 | Rated | Stretch | Lever |
|---|---|---|---|---|
| Row activation, per bit delivered | 0.45 | 0.20 | 0.10 | Z1 Mini-Row Activation |
| On-die datapath (bank to TSV landing) | 0.35 | 0.15 | 0.08 | Z2 Z-Path Banks |
| TSV and hybrid-bond vertical | 0.15 | 0.06 | 0.03 | Z3 Whisper TSVs |
| Base die (controller, ECC, compression, XTS, PHY) | 0.24 | 0.15 | 0.10 | 06E base die, P2 lanes, compression |
| FOveros 2.0 link | 0.01 | 0.01 | 0.01 | decided (10 fJ/bit) |
| **Total** | **1.20** | **0.57** | **0.32** | |

Goal check: the coordinator's "1 TB/s per 10 W" needs ≤1.25 pJ/bit. Decided 1.2 meets it with 4% margin. Rated gives 2.2× margin. Stretch gives 3.9×.

## 4. Technologies (PROPOSED, product voice)

### Z1. Mini-Row Activation
_Round 3: activation model and a 0.21 pJ/bit stretch. See `ZAM-V2-ROUND3.md` section 3._
Each activation opens a 128 B mini-row in place of a full 1 KB page. A 64 B request wakes 8× fewer cells.
- Figures: activation term 0.45 → 0.20 pJ/bit (rated) or 0.10 (stretch). It is not a full 8× gain, because the wordline and decoder cost per activation stays fixed.
- Streaming reads (texture, weights) still open full pages, so row-hit streams lose nothing.
- Based on: fine-grained DRAM activation research (Fine-Grained DRAM, MICRO 2017; Half-DRAM, ISCA 2014). Precedents recalled, not re-read for this round.

### Z2. Z-Path Banks
Each bank sits directly above its own TSV bundle. Data falls straight down the Z axis, the "Z-angle" of the name, without a trip along the die to a central spine. On-die lines run at 0.3 V low swing.
- Figures: on-die datapath term 0.35 → 0.15 (rated) or 0.08 (stretch). Wire length drops from millimetres to about 100 µm per bank.
- Fits the real ZAM layout: 13,700 TSVs per layer is enough for per-bank bundles (about 214 TSVs per bank at 64 banks per layer).

### Z3. Whisper TSVs
Low-swing signalling on the stack's vertical links. The ~3 µm layer spacing of the real ZAM stack keeps each via short, so its capacitance is small.
- Figures: CV² energy goes down by the swing squared. 0.8 V → 0.4 V gives 4×; 0.8 V → 0.3 V gives 7×. Term 0.15 → 0.06 (rated) or 0.03 (stretch).
- Reliability: the margin lost is covered by the ECC and scrub already decided on ZAM. No new hardware.
- Needs the stack vendor's via capacitance before the figure is final.

### Z4. In-Stack Decode (develops overnight idea Z3 "ZAM decode engines"; extends the kept "logic in the ZAM base die")
_Round 3: one figure set with the HNPU thread, and the Rubin wording corrected. See `ZAM-V2-ROUND3.md` section 2._
Each stack's base die carries a GEMV engine for LLM decode. Weights never cross the FOveros link; only the small activation vectors do.
- Internal bandwidth: 8× external (SK hynix AiM shows 8–16×), so 64 TB/s per stack and 512 TB/s across X9 at peak.
- Power bounds the sustained rate. In-stack bits cost only Z1+Z2+Z3: 0.41 pJ/bit rated or 0.21 stretch. At ~290 W (the rated 64 TB/s external budget), in-stack decode sustains **~88 TB/s rated, ~173 TB/s stretch**.
- Effect on the AI decode gap (NOTES open issue 1): XMX5 305 PF FP4 against 173 TB/s gives **~1,770 ops/byte (stretch)** or ~3,450 (rated), against ~7,000 today and Rubin R200's ~2,300. The stretch beats Rubin's balance.
- Compute needed: FP4 GEMV is about 4 ops per byte, so 86 TOPS per stack (stretch) or 44 TOPS (rated). Area is not sized; it competes with the kept blend/BVH/ray-cull logic for the 171 mm² base die.

### Z5. Near Rows
Each bank keeps a short-bitline segment of fast rows. HWTD pins latency-critical CPU pages (pointer chasing, small working sets that miss Kache) there.
- Figures: array time −50% for pinned rows. Based on Tiered-Latency DRAM (HPCA 2013, recalled), which cut near-segment access time by about half.
- Scope: fast rows are a small share of each bank. ZAM stays bandwidth-first as V1 says. This only narrows V1's "raw access latency is approximately 40% higher than GDDR7" for the pages HWTD chooses.

### Z6. Deep Retention Bins
_Round 3: the 14× below is withdrawn. Sourced bins give 8× at ≤45 °C and 4× from 85 °C up. See `ZAM-V2-ROUND3.md` section 1._
Rows are binned at test by measured retention into 0.64 s, 2.56 s and 10.24 s classes on the decided 06E-M cells. Each bin is refreshed at its own rate. HWTD moves bins with temperature from the P3 telemetry (DRAM leakage roughly doubles per +10 °C).
- Figures: if 99% of rows bin at 10.24 s and 1% at 0.64 s, refreshes drop **14×** against a flat 640 ms. Self-refresh 0.161 → **0.012 W per stack**, X9 ~0.09 W. Refresh share of active bandwidth ~1% → **~0.07%** at ≤85 °C, ~0.3% at 105 °C.
- Based on: retention-aware refresh (RAIDR, ISCA 2012, recalled about 75% fewer refreshes at 64 ms baseline). The 99/1 split is an assumption that the 06E-M retention measurement must confirm (NOTES open issue 3).

### Z7. Free-Page Refresh Skip
Only pages that hold data are refreshed. HWTD and the controller know which pages are free. Free pages are not refreshed because they hold nothing.
- Figures: at idle with 64 GB of 2 TB in use (3%), refresh falls to ~0.35 mW per stack. With a periphery floor design point of ≤5 mW per stack on 06E, X9 idle ZAM is **~43 mW**, against ~1.3 W decided and ~6.4 W in the earliest estimate.
- Rule check: no stack, channel or capacity is gated. All 2 TB stays addressable at all times. This is the standard LPDDR partial-array self-refresh, made page-exact. Needs Francis's confirmation that it fits "stacks never gated" (open question 4).
- Supports the V1 0.5 W Supersaver floor with ZAM at under a tenth of it.

### Z8. Quad-Tier Layers (CHANGES DECIDED capacity, offered as option)
Each bonded layer carries four monolithic 4F² DRAM tiers. Sixteen layers per stack.
- Figures: at 0.25 Gb/mm² per tier, 16 × 4 × 0.25 × 171 mm² = 2,736 Gb = **342 GB per stack** (rated; matches the ~335 GB route in NOTES). At 0.375 Gb/mm² per tier, **513 GB per stack**, **X9 4 TB ZAM** (stretch). Intel's stated ZAM goal is up to 512 GB per chip (NOTES).
- Decided 256 GB per stack fits inside the rated figure with 34% margin. The stretch doubles X9 to 4 TB.
- Conflict to flag: V1 Elementalist says "up to 2 TB on-package ZAM plus up to 2 TB DDR6 = up to 4 TB". A 4 TB ZAM X9 plus 2 TB external makes a 6 TB pool.

### Z9. Fast TSV lanes (CHANGES DECIDED bandwidth, offered as option)
Per stack external bandwidth 5.25 → 8 TB/s.
- Basis: the real stack gives ~5.3 TB/s from ~13,700 TSVs per layer, about 3.1 Gb/s per TSV if every via carried data. 8 TB/s needs either 4.7 Gb/s per via at today's count, or 1.5× the via count at today's rate (finer hybrid-bond pitch below HBM4's 10 µm).
- X9: 64 TB/s external peak, 51% of the decided 125 TB/s FOveros fabric. Room stays for Kache and tile traffic.
- Power: ~292 W at rated energy, below the decided ~403 W at 42 TB/s. **1.5× the bandwidth for about 0.7× the power.**

### P2 update. Encryption lanes at 8 TB/s per stack
Wider lanes: each lane runs XTS on a whole 64 B line per clock (four AES blocks in parallel) at 2 GHz, which is 128 GB/s.
- 8 TB/s per stack needs ~63 lanes; X9 needs ~500 (against 1,312 narrow lanes in round 1).

## 5. V1 and decided-figure flags
1. Z8 and Z9 change decided V2 figures (256 GB per stack, 42 TB/s X9). Options only.
2. Z8 stretch (X9 4 TB ZAM) goes past V1's X9 SKU figure (2 TB) and the Elementalist page's 2 TB ZAM.
3. Z5 does not change the V1 latency line (+~40% vs GDDR7), which stays the general figure.
4. Round 1 P7 link figure is corrected (section 1).

## 6. ZAM standby and retention power per family (for the hub roll-up)
_Superseded by `ZAM-V2-ROUND3.md` section 1.6 (sourced bins, three-way split)._
Basis: the decided self-refresh of 0.161 W per 256 GB stack at 640 ms works out to 0.63 mW per GB. Refresh scales with capacity held. Capacities are the V1 SKU-page figures; V2 per-SKU capacity is decided only for X9 (2 TB). Stack counts follow the decided ladder (C/low-U 2, mid 4, U9/X7 6, X9 8). Idle footprint assumed for Z7: 8 GB on Core 500, 16 GB on Core Ultra, 64 GB on Xeon. Periphery floor is a design point of ≤5 mW per stack on the 06E base die (not measured).

| Family / SKU | ZAM | Stacks | Decided refresh (flat 640 ms) | Z6 bins | Z6 + Z7 (used pages only) | Periphery floor | **Idle total, Z6 + Z7 + floor** |
|---|---|---|---|---|---|---|---|
| Core 500, C3 | 32 GB | 2 | 20 mW | 1.4 mW | 0.4 mW | 10 mW | **~10 mW** |
| Core 500, C9 | 72 GB | 2 | 45 mW | 3.3 mW | 0.4 mW | 10 mW | **~10 mW** |
| Core Ultra 500, U3 | 64 GB | 2 | 40 mW | 2.9 mW | 0.7 mW | 10 mW | **~11 mW** |
| Core Ultra 500, U7 | 256 GB | 4 | 161 mW | 11.6 mW | 0.7 mW | 20 mW | **~21 mW** |
| Core Ultra 500, U9 | 512 GB | 6 | 322 mW | 23.1 mW | 0.7 mW | 30 mW | **~31 mW** |
| Core Xeon 500, X7 | 1 TB | 6 | 644 mW | 46.3 mW | 2.9 mW | 30 mW | **~33 mW** |
| Core Xeon 500, X9 | 2 TB | 8 | 1,288 mW | 92.6 mW | 2.9 mW | 40 mW | **~43 mW** |
| Core i500 | none (external DDR6) | 0 | — | — | — | — | not ZAM; external DRAM path, cut by P1 when idle |
| Atom 500 / Atom Ultra 500 | none (LPDDR6X) | 0 | — | — | — | — | not ZAM |

- Every Eventide family's ZAM idle falls below 50 mW at the Z6 + Z7 design point, under a tenth of V1's 0.5 W Supersaver floor.
- The decided periphery floor is not recorded. If it is above 5 mW per stack, the floor column dominates.
- Temperature: values are at ≤85 °C. Refresh roughly doubles per +10 °C above that. The floor does not.
- **Kache retention is not included.** Kache Kore (SRAM hot tier on 04A, IGZO tiers on 06E) belongs to the Kache thread, so those figures should come from there. The IGZO precedent (imec: >400 s retention, 7 ks at 85 °C cited) suggests the IGZO tiers' refresh is small next to ZAM's; the SRAM hot tier's leakage is the larger term.

## 7. C-series bandwidth: 10.5 TB/s vs V1's 5–6 TB/s
- V1: every ZAM SKU page, Core 500 included, says "2× dual-channel ZAM controllers, 2–3 TB/s each". The tile page badge says "5–6 TB/s Total Bandwidth".
- V2: the decided ladder gives C-series 2 stacks. At 5.25 TB/s per stack, that is 10.5 TB/s peak (16 TB/s with Z9).
- Power at full rate on a 5–15 W Core 500: 10.5 TB/s costs ~101 W at decided energy, ~48 W rated, ~27 W stretch. 5.5 TB/s costs ~53 W, ~25 W or ~14 W. Neither rate can be sustained inside a Core 500's power, at any energy tier.
- What a Core 500 can sustain: with a 3 W memory share, ~0.31 TB/s (decided), ~0.66 TB/s (rated), ~1.2 TB/s (stretch). HWTD's DVFS sets the rate. Peaks are short bursts.
- Two ways to state it on the page (Francis's choice):
  1. Keep V1's "5–6 TB/s" for Core 500 as the rated peak (stacks clocked at about half rate). This needs no V1 change and matches V1 wording on every C-series SKU page.
  2. State 10.5 TB/s as the V2 peak and flag it as a change to V1.
- Option 1 keeps V1's words and costs nothing. The extra peak on a fanless part can only be used in bursts.

## 8. Open questions (for Francis's morning list)
1. Take the rated energy figure (0.57 pJ/bit) as the V2 ZAM figure, or keep 1.2?
2. Raise per-stack bandwidth to 8 TB/s (X9 64 TB/s), or keep 42 TB/s?
3. Raise capacity to 342 GB or 512 GB per stack (X9 2.7 or 4 TB), or keep 256 GB?
4. Does Free-Page Refresh Skip fit "stacks never gated"? It never gates a stack or makes capacity unaddressable.
5. In-Stack Decode: put a GEMV engine in each ZAM base die, sized ~44–86 TOPS FP4 per stack?
6. A typical-use duty cycle for ZAM (none exists), so that typical power can be stated beside peak.
7. Are the retention bins (99% at 10.24 s) the measurement goal for 06E-M?
8. C-series bandwidth on the page: V1's "5–6 TB/s" (half-rate stacks, no V1 change) or 10.5 TB/s (V2 peak, flagged change)?
9. ZAM periphery floor per stack: is ≤5 mW the design point for the hub roll-up?
