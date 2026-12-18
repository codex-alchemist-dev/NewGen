# ZAM memory tile V2: round 3, reconcile and source (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


> **Superseded in later rounds (audit, round 10).** The text below is kept as written; these items have newer figures:
> - §2 In-Stack Decode figures (1,190 / 2,500 / 4,890 tok/s) are without TME-MK. With it: ~2,100 rated and ~3,540 stretch (round 6 §3; summary §2). Lanes are native W4A8.
> - §1 idle totals use the decided 0.161 W basis. They are superseded by round 5 §1.4.

Status: PROPOSED. Docs only. Nothing here is decided. Francis decides.
Answers the coordinator's round 3 review of `ZAM-V2-ROUND2.md`. Where a round 2 figure changes, this doc supersedes it, and round 2 points here.

## 1. Z6 retention bins, now sourced

### 1.1 What round 2 actually computed (reconciling the ratios)
- Round 2's baseline was the **decided 06E-M interval of 640 ms**, not JEDEC's 64 ms. Its bins were 1% of rows at 0.64 s and 99% at 10.24 s. That gives 0.01/0.64 + 0.99/10.24 = 0.112 refreshes per second against 1.5625 per second flat, which is **13.9×**. The coordinator's 62× reads the weak bin as 64 ms against a 64 ms flat baseline. Against JEDEC 64 ms (15.6 per second), the round 2 bins would be 139×.
- The round 2 X9 idle went from 1,288 mW to 43 mW (30×). The refresh part fell 1,288 → 92.6 mW (Z6, 13.9×) → 2.9 mW (Z7, used pages only). The remaining 40 mW is the assumed 5 mW per stack periphery floor. So the 30× is floor-limited, and the floor needs a real figure (open question 3).
- Assumption made explicit: the decided 0.161 W per stack is taken as refresh only, at 640 ms. If it already includes the periphery, the floor column double counts.

### 1.2 Sources
| Source | Finding used |
|---|---|
| Liu et al., ISCA 2013, "An Experimental Study of Data Retention Behavior in Modern DRAM Devices" (CMU) | Commodity DDR3 at 45 °C: **no cell failed below 1.5 s**; cumulative failing cells at 6.1 s stay below about 8 × 10⁻⁵ (upper bound read from the y-axis of Fig. 8); retention falls **39.2% per 10 °C (typical)** and **46.5% per 10 °C (tail)**; at 85 °C the 1.5 s minimum maps to about 126 ms. VRT: some cells change retention by more than 4×; 87% of cells never failed in at least one round. |
| Liu et al., ISCA 2012, "RAIDR" (CMU), data from Kim and Lee, IEEE EDL 2009 | 32 GB: about 30 cells below 128 ms and about 1,000 cells below 256 ms, out of over 10¹¹; refresh operations cut 74.6% with two bins. |
| Decided (NOTES, Francis Dec 16) | 06E-M cells hold at least 10× JEDEC (≥640 ms). |

### 1.3 How the bins are built
Three assumptions, each stated so it can be tested:
1. **06E-M shifts the whole commodity distribution by 10×**, matching the decided "≥10× JEDEC". At 45 °C the minimum moves from 1.5 s to about 15 s. At 85 °C it moves from about 126 ms to about 1.26 s, and the 6.1 s (45 °C) point maps to about 5 s.
2. **SEC-DED on every 64-bit word** (the decided ECC on ZAM). With at most 8 × 10⁻⁵ weak cells, a 72-bit word sees two weak cells with probability about 1.6 × 10⁻⁵. Across a 1 KB row (128 words), **99.8% of rows** have no uncorrectable word at the 5 s point. Without ECC, only about 52% would.
3. **A 2× guard band on every bin**, the same guard Liu et al. apply. VRT is covered by that guard band, by scrub (decided), and by online demotion (section 1.5).

### 1.4 Bin table by temperature (replaces round 2's 99% at 10.24 s)
JEDEC halves the refresh interval per +10 °C above 85 °C, so the flat 06E-M baseline is 640 ms up to 85 °C, 320 ms at 95 °C and 160 ms at 105 °C. Bins scale with the tail figure (−46.5% per 10 °C).

| Temperature | Flat 06E-M interval | Bins (share of rows at interval) | Refreshes vs flat | X9 refresh, flat | X9 refresh, Z6 | X9 refresh, Z6 + Z7 (64 GB used) |
|---|---|---|---|---|---|---|
| ≤45 °C | 640 ms | 100% at 5.12 s | **8×** | 1,288 mW | 161 mW | 5.0 mW |
| 85 °C | 640 ms | 0.2% at 0.64 s, 99.8% at 2.56 s | **4×** | 1,288 mW | 324 mW | 10.1 mW |
| 95 °C | 320 ms | 0.2% at 0.32 s, 99.8% at 1.28 s | **4×** | 2,576 mW | 648 mW | 20.2 mW |
| 105 °C | 160 ms | 0.2% at 0.16 s, 99.8% at 0.64 s | **4×** | 5,152 mW | 1,296 mW | 40.5 mW |

- **Round 2's 14× is withdrawn.** The sourced figure is 8× when cool and 4× from 85 °C up.
- Refresh share of active bandwidth (≤85 °C): about 1% flat at 640 ms, about 0.25% with bins.

### 1.5 Re-binning on temperature, and its cost
- **No re-profiling on temperature.** Row bins are set once, at test, at a reference temperature. HWTD multiplies every bin's interval by one temperature factor per stack, read from the P3 telemetry sensors. The update is a table write per stack within the V1 10–100 ns decision class. No data moves.
- **Online demotion for VRT.** When a row's ECC-corrected count rises (P3 counters), the controller moves it to the faster bin and never back. The cost is one counter per row region.
- **Bin storage.** Only weak rows are listed: 0.2% of about 268 million 1 KB rows per 256 GB stack, about 537,000 rows. A Bloom filter at a 1% false-positive rate needs about 9.6 bits per row, so **about 0.64 MB of SRAM per stack** (about 5.1 MB on X9) in the 06E base die. A false positive only refreshes a row more often than needed. This is the RAIDR mechanism.

### 1.6 Idle power per family, split three ways (replaces round 2 section 6)
Refresh basis 0.63 mW per GB at 640 ms. Floor is the ≤5 mW per stack design point (not measured). Idle footprint: 8 GB (Core 500), 16 GB (Core Ultra), 64 GB (Xeon).

| SKU | ZAM | Stacks | Flat refresh | ≤45 °C: Z6 | Z6 + Z7 | Floor | **Total** | 85 °C: Z6 | Z6 + Z7 | **Total** |
|---|---|---|---|---|---|---|---|---|---|---|
| C3 | 32 GB | 2 | 20 mW | 2.5 | 0.6 | 10 | **10.6 mW** | 5.0 | 1.3 | **11.3 mW** |
| C9 | 72 GB | 2 | 45 mW | 5.7 | 0.6 | 10 | **10.6 mW** | 11.3 | 1.3 | **11.3 mW** |
| U3 | 64 GB | 2 | 40 mW | 5.0 | 1.3 | 10 | **11.3 mW** | 10.1 | 2.5 | **12.5 mW** |
| U7 | 256 GB | 4 | 161 mW | 20.1 | 1.3 | 20 | **21.3 mW** | 40.2 | 2.5 | **22.5 mW** |
| U9 | 512 GB | 6 | 322 mW | 40.2 | 1.3 | 30 | **31.3 mW** | 80.5 | 2.5 | **32.5 mW** |
| X7 | 1 TB | 6 | 644 mW | 80.5 | 5.0 | 30 | **35.0 mW** | 161 | 10.1 | **40.1 mW** |
| X9 | 2 TB | 8 | 1,288 mW | 161 | 5.0 | 40 | **45.0 mW** | 322 | 10.1 | **50.1 mW** |

- Ratio check for X9 at ≤45 °C: Z6 gives 8× (1,288 → 161). Z7 gives 32× more (161 → 5.0, because 64 GB of 2 TB is used). The floor (40 mW) then sets the total, so the whole chain is 29×.
- Core i500 and Atom carry no ZAM. Kache retention is the Kache thread's.

## 2. Z4 In-Stack Decode, one figure set with the HNPU thread
The HNPU thread's round 2 (`tiles/hnpu/ROUND2.md` §8) proposes the same engine: GEMV lanes in each ZAM base die, the HNPU shards the model and hands each stack its slice, only activations leave the stack. Its figures use in-stack bandwidth equal to the external rate. Z4 adds the higher internal rate, limited by power. One name proposed: **In-Stack Decode**. The HNPU owns the model and sharding; the ZAM base die owns the GEMV lanes, bandwidth and energy.

Basis: batch-1 decode, short context, model bytes = weights (Llama 3.1 70B INT4 with scales ≈ 35.3 GB; 8B INT4 ≈ 4.04 GB). Tokens per second = in-stack bandwidth ÷ model bytes. Long context adds KV bytes and lowers these figures.

| Tier | X9 in-stack sustained | ZAM energy in-stack | ZAM power | 70B INT4, X9 | GEMV compute needed |
|---|---|---|---|---|---|
| Base (HNPU §8: in-stack = external rate) | 42 TB/s | 0.95 pJ/bit decided split, 0.41 rated | ~319 W decided, ~138 W rated | **~1,190 tok/s** | ~167 TOPS INT4 (~21 per stack) |
| Rated Z4 | ~88 TB/s | 0.41 pJ/bit | ~290 W | **~2,500 tok/s** | ~351 TOPS (~44 per stack) |
| Stretch Z4 | ~173 TB/s | 0.21 pJ/bit | ~290 W | **~4,890 tok/s** | ~685 TOPS (~86 per stack) |

- 2-stack part (HNPU §8): 8B INT4 at 10.5 TB/s ≈ **2,600 tok/s**, about 34 W of ZAM at rated energy. Not sustainable on a Core 500 (see section 4); this is a Core Ultra 2-stack figure.
- The HNPU's question 6 ("Does §8 go to the ZAM V2 thread as a request?") is answered: yes, taken here as Z4.

### What "better than Rubin" means (round 2 wording corrected)
- Round 2 compared ops per byte: XMX5 305 PF FP4 ÷ in-stack bandwidth gives ~1,770 (stretch). Rubin: **50 PF NVFP4 inference ÷ 22 TB/s HBM4 ≈ 2,270 ops/byte** (NVIDIA Vera Rubin NVL72 page, per-GPU figures, marked preliminary; NVIDIA does not say whether 50 PF is dense or sparse, while XMX5's 305 PF is dense).
- Lower ops per byte means **more bytes of bandwidth for each operation**. Batch-1 decode needs only about 4 ops per byte, so it is bandwidth-bound on both machines. A lower ratio means less compute sits idle waiting for memory. "Better" in round 2 meant "less bandwidth-starved", nothing more.
- The clearer comparison is the batch-1 bound itself. One Rubin GPU at 22 TB/s gives 70B INT4 at about **620 tok/s**. X9 In-Stack Decode gives ~1,190 / ~2,500 / ~4,890 tok/s, about **1.9× / 4.0× / 7.8×**. Rubin wins at large batch sizes, which this comparison does not cover.

## 3. Activation energy, attacked (Z1 revised)

### 3.1 Model (mine, not measured)
The decided split gives 0.45 pJ/bit for a 64 B random access on a 1 KB page, so one activation costs about 230 pJ. Assumed split: 80% bitline charge (about 22.5 fJ per cell opened, 8,192 cells) and 20% fixed (wordline drivers and decoders, about 46 pJ).

### 3.2 Granule sweep (per bit delivered, 64 B request unless stated)
| Activation size | Cells opened | pJ/bit |
|---|---|---|
| 1 KB page (decided) | 8,192 | 0.45 |
| 128 B mini-row (round 2 Z1) | 1,024 | 0.135 |
| 2 × 32 B segments | 512 | 0.113 |
| 32 B segment, for a 32 B request | 256 | 0.20 |

- With today's fixed cost, going below a 128 B row gains little: the fixed 46 pJ dominates. A 32 B request is worse per bit than a 64 B one.
- So a 32 B granule pays only if the fixed term shrinks with the segment.

### 3.3 Stretch below 0.25 pJ/bit, and what has to come true
| Term | Round 2 stretch | Round 3 stretch | What has to come true |
|---|---|---|---|
| Activation | 0.10 | **0.044** | (a) Local wordline drivers per 32 B segment cut the fixed term from 46 to about 15 pJ. (b) The array runs at 0.8 V in place of 1.0 V, cutting bitline CV² by 36% (about 14.4 fJ per cell). Then a 64 B request opening two 32 B segments costs about 22 pJ, or 0.044 pJ/bit. |
| On-die datapath | 0.08 | **0.06** | 0.2 V swing on the Z-Path bank lines (round 2: 0.3 V). |
| TSV | 0.03 | **0.02** | Stack vendor via capacitance at or below about two-thirds of the round 2 assumption, at 0.3 V swing. |
| Base die | 0.10 | **0.08** | Controller, ECC, XTS and compression on 06E at the decided low-leakage point. |
| Link | 0.01 | 0.01 | Decided FOveros 2.0 figure. |
| **Total** | 0.32 | **0.21 pJ/bit** | |

- At 0.21 pJ/bit: about **1.7 W per TB/s**, ~71 W at 42 TB/s, ~108 W at 64 TB/s. Per user bit with the kept 1.3× compression: about 0.16.
- Streaming traffic (texture, weights) keeps full-page opens, where activation is already amortized. HWTD picks the mode per request class (V1: "prioritises requests based on source tile and workload class").
- The biggest uncertainty is the 80/20 split. If the fixed term is larger, (a) matters more.

## 4. Core 500 bandwidth: V1's 5–6 TB/s kept
Coordinator direction (Dec 17), going on Francis's list for confirmation: Core 500 keeps V1's "5–6 TB/s" on the page. Proposed footnote, in product voice:

> "5–6 TB/s is peak bandwidth. Sustained bandwidth follows the power the chip is running at, set moment to moment by the Hardware Thread Director."

Figures behind the footnote: a 3 W memory share sustains about 0.31 TB/s at the decided 1.2 pJ/bit, about 0.66 TB/s at the rated 0.57, and about 1.2 TB/s at the round 2 stretch. The decided 2-stack hardware can peak at 10.5 TB/s; the page states the V1 figure.

## 5. Open questions (for Francis's morning list)
1. The 10× retention shift for 06E-M: measure the full distribution at 45, 85, 95 and 105 °C, not only the worst cell.
2. Is the decided 0.161 W per stack refresh only, or refresh plus periphery?
3. The ZAM periphery floor per stack: it now sets the idle total on every family.
4. In-Stack Decode: one engine shared with the HNPU thread, sized 21–86 TOPS INT4 per stack?
5. Sub-row activation with local wordline drivers (32 B segments): accept as the stretch route?
6. Core 500 footnote wording above.
