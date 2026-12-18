# ZAM memory tile V2: round 7, zero-cost row-hammer defence, the cell-type question, idle at 85 °C (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


> **Superseded in later rounds (audit, round 10).** The text below is kept as written; these items have newer figures:
> - §3's 85 °C idle depends on 06E-M keeping its 10× margin at 85 °C. The 06E docs leave this open (round 8 §1). With M1 (round 8 §4) the 85 °C line is 1.6–6.9 mW.

Status: PROPOSED. This is a docs-only round and nothing in it is decided. Francis decides.

This round covers three things:
1. It replaces round 6's H1 Hammer Counters, which cost about 1% performance, with a defence that costs 0% performance on standard traffic.
2. It settles from the repo whether ZAM's cell fits the decided "disturb weak, no shared plate" basis.
3. It gives per-family idle at 85 °C, with hot scrub included, for the hub roll-up.

## 1. Cell type: does "disturb weak, no shared plate" cover ZAM?

### 1.1 What the repo says
- **V1, ZAM page:** "Each ZAM stack contains multiple DRAM dies connected via wide I/O interfaces". V1 calls ZAM DRAM and never names a gain cell.
- **The decided 06E-M text** (nodes/06E/DEC16.md §5, Francis card Dec 16):
  - "ZAM's cell access transistors are built on 06E's low-leak devices."
  - "Target: retention at least 10× the JEDEC requirement" (≥640 ms).
  - This is capacitor-DRAM language: an access transistor and a JEDEC-relative refresh target.
- **The gain-cell label.** nodes/06E/SECURITY.md §1 and DECISIONS.md list "ZAM 06E-M" among the "isolated-node gain cells (IGZO 2T0C)". Their only source is DEC16.md §3, and that section covers the **Kache** IGZO tiers, not ZAM.
- **Retention.** An IGZO 2T0C cell is already cited at above 100 s (array) and above 10³ s (single device). A 640 ms target would mean nothing for such a cell. The 10× JEDEC target only makes sense for a capacitor cell.
- **The real-world anchor.** The Intel and SAIMEMORY ZAM / HB3DM disclosures describe stacked DRAM dies (round 1 sources).

**Finding:** in the repo, the ZAM 06E-M cell is a **1T1C capacitor DRAM cell on 06E low-leak access transistors**. Grouping ZAM with the 2T0C gain cells is a cross-reference slip in the security text. It was never a separate decision about ZAM's cell. The Kache IGZO tiers keep the decided basis unchanged.

### 1.2 What actually drives disturb (so the basis can be restated correctly)
The shared plate is not the hammer mechanism.
- Device-level studies name two mechanisms:
  - **Trap-assisted electron migration** from the neighbouring wordline, the "major error mechanism".
  - The **passing-gate effect**.
- In those studies the plate appears only as a constant bias of about Vcore/2 ([arXiv 2503.16749](https://arxiv.org/pdf/2503.16749)).

So:
- **For ZAM (1T1C):** the decided "weak disturb" claim has no basis today. ZAM needs a defence that does not rely on it. Section 2 gives one at zero performance cost.
- **For the IGZO 2T0C Kache tiers:** the decided claim stands, and a better reason backs it. A BEOL IGZO device has no shared silicon substrate, which is the path trap-assisted migration uses, and its gate-node storage leaks very little. This is design reasoning and is still unmeasured, as SECURITY.md already says.
- **Proposed wording for Francis**, as an addition that leaves the IGZO decision as it is: "IGZO gain cells: disturb weak (no shared substrate, isolated gate node). ZAM: 1T1C DRAM; protected by Restore-Aware Counters (§2)."

## 2. Zero-cost row-hammer defence: Hammer Shield (replaces H1)
Why H1 cost about 1%:
- PRAC-style per-row counters are read, modified and written back inside the precharge, which raises tRP from 16 to 36 ns.
- They also count activations issued, so with ZAM's 640 ms to 5.12 s windows, normal hot rows would reach the threshold.

Hammer Shield fixes both problems with four parts.

### 2.1 S1. Restore-Aware Counters (victim-centric, in a counter mat)
- **How it counts.** Each row has a 10-bit disturb count D, held in a narrow **counter mat** beside each bank. It does not sit in the data row.
  - On every activation of row r: D[r] = 0, because an activation fully restores the row. Then D[r±1] += 1 and D[r±2] += ¼, which covers half-double.
  - A regular or bin refresh of row v also sets D[v] = 0.
  - When D[v] reaches **T = 512**, row v is refreshed. That is one row, not two.
- **Why it is free in time.**
  - The counter mat has its own sense amps. The five counts for r-2 to r+2 sit in one 64-cell counter word, so a single read-modify-write runs alongside the data row's tRCD and tRAS.
  - Nothing is added to tRP or tRC.
  - Real precedent:
    - Chronus (HPCA 2025) updates counters "concurrently while serving accesses by separating counters from the data", with "near-zero" overhead ([arXiv 2502.12650](https://arxiv.org/abs/2502.12650v1)).
    - PVAC (2026) counts per victim row and resets the activated row, which is exactly S1. Its counter update takes 35.1 ns, inside a 48 ns tRC, and the counter subarray area is under 0.01% per bank ([arXiv 2604.20576](https://arxiv.org/pdf/2604.20576)).
- **Why long retention stops mattering.** D counts disturbance since the victim was last restored, whatever the window. A 640 ms window and a 5.12 s Z6 bin give exactly the same protection. Round 6's exposure table no longer limits anything.
- **Why normal traffic never triggers it.** Hot rows are themselves activated, so they keep restoring. A row's count only climbs while its neighbours are hammered and the row itself sits idle.
- **Storage.** 10 bits per 8,192-bit row is **0.12% of capacity**, below round 6's 0.2%. PVAC reports under 0.1% capacity for its counter subarray.

### 2.2 S2. Shadow Slots (victim refreshes use refresh time that Z6 already freed)
- **The decided baseline.** Under flat 640 ms refresh, each bank (about 524,000 rows at 45 ns) spends **3.7% of its time** refreshing. That time is already in the decided timing budget.
- **What Z6 frees.** Z6 bins free 7/8 of it at ≤45 °C (**3.2%** of bank time) and 3/4 at 85–105 °C (**2.8%**).
- **What victim refreshes need.** S1's victim refreshes go into these freed slots. The worst attack in §2.5 needs 0.49% at T = 512, or 0.88% at T = 256. That is 3 to 6 times less than the freed time.
- **Result.** Against the decided baseline, a victim refresh **never takes a data cycle**, even under attack. The attack only spends refresh savings, and only while it runs.

### 2.3 S3. Kache Shield and Sweep Pass (cut counter work on normal traffic)
- **Kache Shield.** Every ZAM access from every agent passes through Kache Kore as a memory-side cache, including DMA and GPU fills. Rows that hit in Kache never activate ZAM.
  - The Kache set index is keyed and re-keyed at boot, so no one can build eviction sets cheaply. This is real precedent: CEASER and ScatterCache.
  - This is defence in depth. S1 does not depend on it.
- **Sweep Pass.** HWTD registers sequential sweep engines, such as In-Stack Decode, XMX5 weight streaming and 2DKR scanout. The controller checks that each activation arrives in sweep order. If it does, the counter update is skipped, because every row in the region is restored on each pass, so D cannot exceed 2.
  - Any out-of-order activation, or any activation from another agent, is counted normally.
  - Only the two edge rows of a region are counted.

### 2.4 S4. HWTD hammer telemetry
- Victim-refresh events go to the security tile over the decided HWTD sensor path (06E SECURITY.md).
- HWTD can move the offending pages with the existing P4 migration engine, or fence the offending process.
- This needs no new block.

### 2.5 Model: one bank, saturated, no regular refresh, T = 512
Conditions are deliberately pessimistic: 22.2 M activations, which is one second of a bank kept 100% busy at tRC 45 ns, with regular refresh switched off. Model: `memory/tools/rh_sim.c` (`gcc -O2 rh_sim.c -lm`; args: workload, activations, T, zipf α, rows held in Kache).

| Traffic | Stands in for | Victim refreshes | Bank time | Inside freed slots (2.8–3.2%)? |
|---|---|---|---|---|
| Uniform random misses | GUPS, random CPU misses | **0** | **0%** | n/a |
| LLM weight sweep, counters on (no Sweep Pass) | In-Stack Decode, 70B INT4 | **0** | **0%** | n/a |
| Zipf α 0.99, top 1% of rows held in Kache | SPEC / graph-style skew | 105 | **0.0005%** | yes |
| Zipf α 1.2, top 1% in Kache | Heavy skew | 778 | 0.0035% | yes |
| Zipf α 0.99, **no Kache at all** | Worst case, hot rows beside cold rows | 46,032 | 0.21% | yes |
| Double-sided hammer | Attack | 97,555 | 0.44% | yes |
| 16-sided hammer | TRRespass-style attack | 108,352 | 0.49% | yes |
| Hammer hidden in a stream | Attack | 13,336 | 0.06% | yes |
| Double-sided hammer, T = 256 | Margin for a weaker cell | 195,114 | 0.88% | yes |

- **Standard benchmark traffic: 0% slowdown.**
  - Counter updates add no timing.
  - Victim refreshes are zero or close to zero, and they come out of refresh time the decided baseline already spends.
  - This matches Graphene's measured result: zero victim refreshes on SPEC-high, mixes, MICA, PageRank, RADIX, FFT and Canneal ([MICRO 2020](https://taejunham.github.io/data/graphene_micro20.pdf)).
- **Under attack: also 0% data-cycle loss** against the decided baseline, because the attacker's refreshes fit inside the freed slots.

### 2.6 Energy (the one remaining cost, and how it is cancelled)
- **Counter word cost (model):** about **3.5 pJ** per activation. That is 64 cells × 22.5 fJ, plus a small decoder and write-back.
  - Streams: +0.0004 pJ/bit (0.07%) before Sweep Pass, and **0 with it**.
  - Random CPU misses on Z1 mini-rows: +0.007 pJ/bit (about 1.2% of the 0.57 pJ/bit rated figure).
- **S5. Activation Credit cancels it.** A row that was activated in its current retention interval is already restored, so its scheduled refresh is skipped. The counter mat holds the bit. This is real precedent: Smart Refresh (MICRO 2007).
  - Each skipped refresh saves about 230 pJ.
  - Random-miss traffic, the only traffic that pays the counter cost, breaks even once **1.5%** of its activations are a row's first in its interval. Random misses over a large footprint are nearly all firsts.
  - Net cost on that traffic: **≤ 0**.
- **Flag.** PVAC measures +19.8% normal-access energy for its optimized counter subarray, which uses wide rows. The 3.5 pJ figure depends on a 64-cell counter word, and that is a model. If silicon lands near PVAC's figure, the defence is not energy-free on random traffic, and Francis should know before choosing.

### 2.7 Options for Francis
- (a) **Hammer Shield, S1–S5 (recommended).** 0% performance, about 0.12% capacity, energy net zero on the model, no V1 change.
- (b) Round 6's H1. Simpler, but about 1% slower.
- (c) Keep scrub and ECC only. Not enough for 1T1C ZAM (§1).

## 3. Idle at 85 °C, for the hub roll-up (replaces round 3/4 conservative values)

### 3.1 Does round 5's corrected refresh basis hold at 85 °C?
- **Yes, with one dependency.** The method holds: LPDDR5 IDD6 at that temperature, minus the temperature-flat floor, ÷10 for 06E-M. At 85 °C it gives **0.969 mW per GB** at flat 640 ms (round 5 table: 248 mW per 256 GB stack).
- **The dependency:** the ÷10 credit assumes 06E-M keeps its 10× margin at 85 °C. DEC16.md §5 leaves the temperature for the 640 ms target "not yet stated", pending an 85–105 °C retention measurement.
  - The last column below shows each family if the margin collapsed to JEDEC at 85 °C.
- **Inputs:**
  - Z6 hot bin: 4× (round 3).
  - Z7 free-page skip: idle footprint of 8 GB on C, 16 GB on U and 64 GB on X (round 5 §1.4).
  - Hot scrub at a 6 h period, at the rated 0.43 pJ/bit, over **all** capacity. This is conservative, since free pages hold no data.
  - Floors are held temperature-flat, per the round 4 LPDDR5 split.

### 3.2 Per-family ZAM idle at 85 °C
| SKU | Flat 640 ms refresh (no Z6/Z7) | Z6 4× + Z7 refresh | Hot scrub | **Stretch floor total** | Rated floor total | Base floor total | If 06E-M has no 10× margin at 85 °C (stretch) |
|---|---|---|---|---|---|---|---|
| C3 (32 GB) | 31 mW | 1.94 mW | 5 µW | **3.6 mW** | 6.9 mW | 11.7 mW | 21 mW |
| C9 (72 GB) | 70 mW | 1.94 mW | 12 µW | **3.6 mW** | 7.0 mW | 11.8 mW | 21 mW |
| U3 (64 GB) | 62 mW | 3.88 mW | 11 µW | **5.5 mW** | 8.9 mW | 13.7 mW | 40 mW |
| U7 (256 GB) | 248 mW | 3.88 mW | 44 µW | **7.2 mW** | 13.9 mW | 23.5 mW | 42 mW |
| U9 (512 GB) | 496 mW | 3.88 mW | 87 µW | **8.8 mW** | 19.0 mW | 33.4 mW | 44 mW |
| X7 (1 TB) | 992 mW | 15.5 mW | 0.18 mW | **20.5 mW** | 30.7 mW | 45.1 mW | 160 mW |
| X9 (2 TB) | 1,984 mW | 15.5 mW | 0.35 mW | **22.3 mW** | 35.9 mW | 55.1 mW | 162 mW |
| i500, Atom, Atom Ultra | no ZAM | — | — | — | — | — | — |

- **Summary.** At 85 °C every family idles at **3.6–22 mW** at the stretch floor. At ≤45 °C it was 1.7–7.3 mW. The rise is all refresh on the used footprint.
- **The 85 °C line.** An idle chip rarely sits at 85 °C. The hub should present 85 °C as a worst-case line, with ≤45 °C as the typical figure.

## 4. Open questions (for Francis's morning list)
1. Accept §1.1's finding that ZAM 06E-M is a 1T1C cell, and §1.2's split wording for the security basis? The IGZO decision is unchanged.
2. Hammer Shield (S1–S5) in place of round 6's H1?
3. Threshold: T = 512, or T = 256 for margin? Either fits the freed slots.
4. The 85 °C dependency: does 06E-M's 10× margin hold at 85 °C? This is DEC16.md §5's pending measurement.

## Sources
- V1 Intel/Eventide/Tile/ZAM/index.html ("multiple DRAM dies").
- docs/v2/intel/nodes/06E/DEC16.md §3 and §5; SECURITY.md §1; DECISIONS.md; FRANCIS-DECISIONS.md.
- Revisiting DRAM Read Disturbance, [arXiv 2503.16749](https://arxiv.org/pdf/2503.16749): mechanisms are trap-assisted electron migration and the passing-gate effect.
- Chronus, HPCA 2025, [arXiv 2502.12650](https://arxiv.org/abs/2502.12650v1).
- PVAC, [arXiv 2604.20576](https://arxiv.org/pdf/2604.20576): per-victim counting, 35.1 ns update inside tRC, counter area <0.01% per bank, +19.8% access energy.
- Graphene, MICRO 2020, [paper](https://taejunham.github.io/data/graphene_micro20.pdf): zero victim refreshes on benign workloads.
- Smart Refresh, Ghosh and Lee, MICRO 2007 (recalled; abstract not opened).
- CEASER (MICRO 2018) and ScatterCache (USENIX Security 2019) keyed cache indexing (recalled).
- Rounds 3–6 of this series (bins, floor, scrub, refresh basis).
