# ZAM memory tile V2: round 6, reliability and security at the stack level (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


> **Superseded in later rounds (audit, round 10).** The text below is kept as written; these items have newer figures:
> - §1.2 cell-type flag is resolved: ZAM is 1T1C (round 7 §1, round 8).
> - §1.3 H1 Hammer Counters are superseded by the Hammer Shield (round 7 §2, 0% performance).
> - §3's 'stretch ~0.25 pJ/bit with TME-MK' assumes compression first. For In-Stack Decode (INT4 weights barely compress), the stretch is 0.21 + 0.08 = 0.29 pJ/bit.

Status: PROPOSED. Docs only. Nothing here is decided. Francis decides.
Covers row-hammer with Z5 near rows, ECC beyond SEC-DED for the decided 30-year life, and TME-MK at line rate. Section 0 is the hand-off of the per-family idle figures to the hub roll-up.

## 0. Hub roll-up hand-off: ZAM idle per family (from round 5 §1.4)
≤45 °C, corrected refresh basis (0.092 mW per GB at 640 ms), Z6 bins and Z7 free-page skip, floor per stack as stated. All PROPOSED.

| Family / SKU | ZAM | Stacks | Base floor (4.9 mW/stack) | Rated floor (2.5) | **Stretch floor (0.81)** |
|---|---|---|---|---|---|
| Core 500 (C3–C9) | 32–72 GB | 2 | 9.9 mW | 5.1 mW | **1.7 mW** |
| Core Ultra 500, U3 | 64 GB | 2 | 10.0 mW | 5.2 mW | **1.8 mW** |
| Core Ultra 500, U7 | 256 GB | 4 | 19.8 mW | 10.2 mW | **3.4 mW** |
| Core Ultra 500, U9 | 512 GB | 6 | 29.6 mW | 15.2 mW | **5.0 mW** |
| Core Xeon 500, X7 | 1 TB | 6 | 30.1 mW | 15.7 mW | **5.6 mW** |
| Core Xeon 500, X9 | 2 TB | 8 | 39.9 mW | 20.7 mW | **7.2 mW** |
| Core i500, Atom 500, Atom Ultra 500 | no ZAM | 0 | — | — | — |

Kache retention is not included (Kache thread).

## 1. Row-hammer

### 1.1 The exposure (why refresh no longer protects)
Anchor: Kim et al., ISCA 2020 ("Revisiting RowHammer", 1,580 chips): the most vulnerable chips flip a bit after **as few as 4.8k activations per aggressor row**, and newer chips are more vulnerable.

| Refresh window | Max activations of one row per window (tRC 45 ns) | Near rows (tRC −50%, 22.5 ns) |
|---|---|---|
| 64 ms (commodity) | 1.4 M | 2.8 M |
| 640 ms (decided 06E-M) | 14.2 M | 28.4 M |
| 5.12 s (Z6 bin, ≤45 °C) | 114 M | 228 M |

- Even commodity refresh allows 300× the 4.8k threshold, which is why industry added activation counting. ZAM's longer retention (decided) and Z6 bins raise the exposure another 10–80×. **Refresh cannot be the defence on ZAM.**
- Z5 makes it sharper: HWTD pins the hottest CPU pages onto near rows, and near rows cycle twice as fast.
- Z1 mini-rows raise activations per byte for random traffic. Each activation still counts once.

### 1.2 V1 and decided basis (flag)
- Decided (Francis, Dec 16, 06E security): "IGZO and ZAM gain cells hold charge on isolated nodes, with no shared plate, so hammer-style disturb is weak. Mitigation: the planned scrub and ECC, with no new hardware."
- But the decided 06E-M text (nodes/06E/DEC16.md §5) says "ZAM's cell access transistors are built on 06E's low-leak devices", which reads as a capacitor cell (1T1C), and capacitor cells have a shared plate. **If ZAM is 1T1C, the "no shared plate" basis does not hold for ZAM**, and scrub plus ECC alone is not enough at 114 M activations per window. This needs the 06E thread or Francis to state the cell type.

### 1.3 H1. Hammer Counters (if ZAM is 1T1C)
Per-row activation counters held in each row (the JEDEC DDR5 Per Row Activation Counting scheme, PRAC), checked by the Z2 per-bank logic. When a row reaches the threshold, its neighbours (±2 rows) are refreshed.
- Threshold **512** activations: about 1/9 of the 4.8k worst case, leaving margin for near rows and future scaling. Real-hardware PRAC data set at 1,024 reports negligible alert-refresh overhead.
- Victim refresh cost, worst case: 4 refreshes per 512 activations, **0.8% of bank time** on a row hammered continuously. Normal traffic triggers almost none.
- Storage: 16-bit counter per 8,192-bit row = **0.2% of capacity**.
- **Timing cost (flag against Francis's "no performance cost" rule):** DDR5 PRAC raises tRP from 16 to 36 ns (tRC 48 → 52 ns). Measured on real Intel systems: **1.06% average, 3.77% maximum** slowdown (SPEC CPU2017, arXiv 2507.05556); simulators report up to 9.7%. Streams with row hits pay nothing; random CPU traffic pays. Hiding the counter update inside the Z2 bank logic's own cycle could remove most of it, but that is not shown.
- Options for Francis: (a) H1 with about 1% cost; (b) keep the decided scrub-and-ECC defence if ZAM cells are confirmed plate-free gain cells; (c) H1 only on HWTD-pinned near rows, where hammering concentrates.

## 2. ECC beyond SEC-DED for a 30-year life

### 2.1 Budget and raw fault rate
- Decided: 30-year life, ≤0.1% cumulative failure, about 3.8 FIT chip-wide, with 06E's share 1.2 FIT. **ZAM has no FIT allocation yet.** Proposed: **0.2 FIT** for ZAM uncorrectable errors, inside 06E's 1.2.
- Field anchor: Sridharan et al., ASPLOS 2015: **25 FIT per DRAM device** (Hopper) and **40 FIT per device** (Cielo), most of it single-bit.
- X9 model: 8 stacks × 8 layers = 64 DRAM dies. At 30 FIT per die, about **1,900 FIT of raw faults**. ECC must turn nearly all of them into corrected errors.
- Assumption (mine): 5% of faults are large (a whole bank, layer or TSV group), so about 1.5 FIT per die, **96 FIT on X9**. SEC-DED and line ECC cannot correct these. Over 30 years (262,980 hours) that is about a **2.5% chance an X9 sees an uncorrectable memory error**, 25× over the whole chip's 0.1% budget.

### 2.2 E1. Three-tier ECC
| Tier | Code | Covers | Overhead |
|---|---|---|---|
| 1, on-die | SEC per 128 data bits (+8) | Single bits: weak cells from Z6 bins, VRT, transients | 6.25%, inside each layer |
| 2, line | Symbol code on the 64 B line in the base die, single-symbol correct, double-symbol detect | A failed mat or TSV group inside one line | 6.25% |
| 3, layer | **Layer-Kill**: each 64 B line striped over 8 layers, plus 1 check layer; a layer that fails is an erasure, flagged by its tier-1 code, and rebuilt inline | A whole layer or bank lost | 12.5% (one extra layer per 8), or folds into tiers 1–2 |

- With tier 3, an uncorrectable error needs a second large fault in the same stack before the first is rebuilt. Rebuilding a 32 GB layer at background rate takes well under a minute, so this term is negligible against 0.2 FIT. Residual: miscorrection on double faults, expected well under 0.2 FIT (not computed).
- Patrol scrub (decided) walks every line within 24 hours, so single-bit errors never pair up.

### 2.3 The cost of Layer-Kill (Francis's call)
- **Striped (inline):** every line touches 9 layers. Streams are unaffected, since rows stay open in every layer. A random 64 B access opens 9 small segments in place of one, so the fixed activation cost is paid 9 times: about 414 pJ at today's 46 pJ fixed, or 135 pJ at round 3's 15 pJ stretch. **Random-access energy goes up**, which is in tension with the "no efficiency cost" rule.
- **Parity layer (read-modify-write):** data stays in one layer; the check layer is updated on every write. Costs write bandwidth (up to 2× on writes) and 12.5% capacity.
- **No layer protection:** poison and retire a failed layer's pages (overnight idea R1–R7). Fails the 0.1% budget by about 25× on X9 under the 5% assumption.
- Recommendation: striped Layer-Kill on HWTD's streaming regions (GPU, XMX5 weights, In-Stack Decode, 2DKR), where it costs nothing, plus parity-layer protection on the CPU-random region. Xeon 500 parts get both everywhere, matching V1's "Inline ECC · Xeon 500 Class" framing.

## 3. TME-MK at line rate

### 3.1 V1 given
V1 SKU pages: "Full-memory AES-XTS encryption across ZAM and DDR6 paths, keyed per boot; multi-key variant isolates VM/container memory domains."

### 3.2 Engine sizing (supersedes round 1 P2 and the round 2 update)
- Anchor: Synopsys ultra-high-performance AES-XTS IP scales **up to 4,096 bits per cycle**, with **latency as low as 4 cycles** and **up to 64K keys**.
- At 512 B per cycle and 2 GHz, one engine does about 1.02 TB/s. Per stack: **6 engines at 5.25 TB/s** (8 with Z9's 8 TB/s). X9: **48 engines** (64 with Z9). Round 1's 1,312 narrow lanes was the wrong building block.
- Latency: 4 cycles at 2 GHz is about **2 ns**, inside round 5's 3 ns budget for decryption.
- Keys: 64K contexts covers multi-key TME for VMs and containers.

### 3.3 Energy and area (model; flagged as significant)
- Anchor: AES-256 in 28 nm at about **0.5 pJ/bit**, about 0.04 mm² per 179 Gbps (arXiv 2604.23205, projected from ASIC synthesis benchmarks, not measured).
- Scaled to the 06E base die (assumed about 6× lower energy, 15–20× denser than 28 nm): **about 0.08 pJ/bit**, about **0.5–0.6 mm² per stack**, about 4–5 mm² on X9.
- Power: about **28 W at 42 TB/s** on X9, or about 14 W at a near-threshold stretch (0.04 pJ/bit).
- **Effect on the energy budget:** round 2 and round 3 base-die terms (0.15 rated, 0.10 and 0.08 stretch) must hold controller, ECC, compression **and** XTS. XTS alone at 0.08 pJ/bit uses all of round 3's 0.08 base-die stretch. Two fixes:
  1. Encrypt after compression (the kept 1.3× compression), so XTS works on 1.3× fewer bits: about 0.06 pJ per user bit.
  2. In-Stack Decode decrypts inside the stack's base die, so weights are encrypted at rest and decrypted next to the GEMV. The cost is the same per bit, but no clear data crosses FOveros.
- The round 3 stretch total of 0.21 pJ/bit becomes about **0.25 pJ/bit with TME-MK on**, unless the XTS energy comes in below 0.04 pJ/bit.

### 3.4 Integrity (noted, not proposed)
XTS gives confidentiality only. Cryptographic integrity (a MAC per line, as some server platforms do) would take bits from the ECC tiers above. Not proposed here; listed so it isn't lost.

## 4. Patrol scrub energy (answers: does the 0.81 mW floor include scrub?)
**No.** Round 4's floor covers retention only. Patrol scrub (decided) reads every line, checks it and writes back only lines that need correction (rare). Scrub happens inside the stack: no FOveros link, no PHY. Energy per bit scrubbed uses the in-stack terms (activation, datapath, TSV) plus base-die ECC.

| Scrub period | Energy per bit | X9 (2 TB) | Per stack |
|---|---|---|---|
| 24 h (≤85 °C) | 0.95 pJ (decided split) | 0.19 mW | 24 µW |
| 24 h | 0.43 pJ (rated) | **0.09 mW** | **11 µW** |
| 24 h | 0.22 pJ (stretch) | 0.05 mW | 6 µW |
| 6 h (hot, ≥85 °C; weak cells fail sooner) | 0.43 pJ (rated) | **0.35 mW** | **44 µW** |
| 6 h | 0.22 pJ (stretch) | 0.18 mW | 22 µW |

- Scrub scales with capacity, so Core 500 (32–72 GB) pays 1.6–3.5% of X9's figure: a few microwatts.
- Effect on the idle totals at the stretch floor: X9 7.2 → **7.3 mW** at ≤45 °C (24 h scrub). When hot, the refresh figures dominate (round 3 §1.4), and scrub adds about 0.35 mW on X9.
- In idle, scrub runs in short bursts with the base die's ECC block woken briefly. The wake cost is inside the averages above, assuming bursts of at least a few milliseconds.

## 5. One story: the refresh-reduction figure, end to end (for the morning deck)
| Step | Claim | Baseline | Ratio | Status |
|---|---|---|---|---|
| Round 2, Z6 | Bins: 1% of rows at 0.64 s, 99% at 10.24 s | Flat 640 ms (decided 06E-M) | **13.9×** | **Withdrawn.** The 99/1 split was assumed, not sourced. |
| Coordinator review | Same bins, weak bin read as 64 ms | JEDEC flat 64 ms | 62× | Baseline mismatch. Against 64 ms, the round 2 bins give 139×. Neither is used. |
| Round 3, sourced | Liu ISCA 2013 + RAIDR, 06E-M = 10× shift, SEC-DED, 2× guard band | Flat 640 ms, temperature-matched (JEDEC halving above 85 °C) | **8× at ≤45 °C, 4× at 85–105 °C** | **Current proposal.** |
| Rounds 4–5, decided figure | Decided 0.161 W per stack is all-in, commodity basis, set before 06E-M | LPDDR5 IDD6 refresh ÷ 10 for 06E-M | **~7×** (X9 flat refresh 1,288 → ~190 mW); 5.7× all-in per stack (161 → 28 mW) | **Proposed correction, for Francis.** The decided figure stands until he picks. |
| Round 3–4, Z7 free-page skip | Refresh only pages in use (64 GB of 2 TB idle on X9) | After Z6 | ~32× on X9 | Proposed. |
| Rounds 4–6, floor and scrub | Floor 0.81 mW per stack (stretch) + scrub | — | Sets the total | Proposed. |
| **End to end, X9 idle at ≤45 °C** | Decided 1,288 mW flat → corrected basis (~190 mW) → Z6 8× (~24 mW) → Z7 (~0.7 mW) + floor 6.5 mW + scrub 0.1 mW | Decided figure | **~179×** (1,288 → 7.3 mW) | The first ~7× comes from correcting the basis, not from new technology. |

## 6. Open questions (for Francis's morning list)
1. ZAM cell type: 1T1C (shared plate) or a plate-free gain cell? The decided "disturb is weak" basis depends on it.
2. Hammer Counters at threshold 512: accept about 1% average CPU slowdown (real-hardware PRAC figure), or only on near rows, or rely on scrub and ECC?
3. ZAM FIT allocation: 0.2 FIT inside 06E's 1.2?
4. Layer-Kill: striped on streaming regions plus parity layer on CPU-random, or a single scheme?
5. TME-MK energy: accept about 0.08 pJ/bit (about 28 W at 42 TB/s) and the stretch total of about 0.25 pJ/bit with encryption on?

## Sources
- Kim et al., "Revisiting RowHammer", ISCA 2020, arXiv 2005.13121 (abstract).
- "Per-Row Activation Counting on Real Hardware: Demystifying Performance Overheads", arXiv 2507.05556 (DDR5-4800 timing table; SPEC CPU2017 overheads).
- Sridharan et al., "Memory Errors in Modern Systems", ASPLOS 2015 (25 and 40 FIT per device).
- Synopsys, "Memory Security and Ultra High-Performance AES-XTS Encryption/Decryption" (engine width, latency, contexts).
- "Tessera: Secure, Near-Line-Rate Weight Streaming for UMA Edge Accelerators", arXiv 2604.23205 (AES-256 0.5 pJ/bit and area at 28 nm, projected).
- Decided: FRANCIS-DECISIONS.md (Dec 16 06E security; reliability 30 years, 3.8 FIT); nodes/06E/DEC16.md §5.
