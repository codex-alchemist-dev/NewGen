# Intel Z-Angle Memory (ZAM): the V2 report, edition 2 (family audit, family pages win)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


Dec 18 2026. Francis rejected all current V2 pitches, because many assumed Atom SKUs use ZAM. This edition replaces `ZAM-V2-REPORT.md` (now marked REJECTED). Francis then ruled that the SKU pages were generated and partly wrong: **where they conflict, the V1 family pages win** (`Intel/Eventide/Family/*` and the hub's family cards). Every family assumption below is checked against those. Everything beyond V1 and decided V2 is **PROPOSED**. Defaults are marked **default (proposed)**. The IGZO Access Cell is Francis's decision (Dec 18) and is kept.

Deck (edition 2): https://claude.ai/artifact/3Nd4u2qrjux6kUZsWB5F5U

---

## 0. Family audit (V1 family pages first; SKU pages only where the family pages are silent)
### 0.1 What each family carries in V1
| Family | Memory (family page / hub card) | ZAM | Kache Kore (family page) |
|---|---|---|---|
| **Atom 500** | "LPDDR6X primary memory (8-24 GB)" · "no ZAM, no DDR6" | **none** | "no Kache Kore" |
| **Atom Ultra 500** | "LPDDR6X primary memory (12-28 GB)", "higher capacity than Atom 500" | **none** | "no Kache Kore" |
| **Core i500** | "Conventional DDR6 — no Z-Angle Memory" | **none** | not stated |
| **Core 500** | "Z-Angle Memory (ZAM), on-package, fanless" | yes | not stated |
| **Core Ultra 500** | "Z-Angle Memory + optional DDR6 expansion" | yes | not stated |
| **Xeon 500** | ZAM; "Built From … Kache Kore" | yes | yes |

Hub memory section (all ZAM families): "Base configurations ship with 2× dual-channel ZAM controllers for 5–6 TB/s effective bandwidth", "Up to 1 TB ZAM", and "the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency".

### 0.2 Result of the audit
- **Atom, Atom Ultra and Core i500:** no figure in this report assumes ZAM on them. Every ZAM figure covers Core 500, Core Ultra 500 and Xeon 500 only.
- **Taken from the family pages over the SKU pages:**
  1. **ZAM bandwidth is one family-level figure, 5–6 TB/s effective** (hub). The SKU pages' per-suffix figures (3.6–5.5 TB/s) are generated and are **not used**. The suffix-ratio proposal of the first edition-2 draft is withdrawn.
  2. **Core 500 bandwidth: 5–6 TB/s**, the hub figure.
  3. **Atom memory:** 8–24 GB (Atom 500) and 12–28 GB (Atom Ultra 500), LPDDR6X. Not a ZAM figure; recorded so no ZAM work uses the SKU pages' 8–48 / 12–56 GB.
  4. **Kache latency:** the family pages give no per-family figure. The SKU pages' 9 / 12 ns are dropped; the tile page's "~8 ns" stands as the V1 figure, still flagged against the other pages (§9).
- **Silent on the family pages, so taken from the SKU pages and marked unconfirmed:** per-SKU ZAM capacities (C 32–72 GB, U 64–512 GB, X7 1 TB; X9 2 TB is Francis's decided figure) and Kache sizes on Core 500, Core i500 and Core Ultra. Idle figures do not depend on capacity, only on the stack ladder and footprint.
- **Kept from the first edition-2 pass (not from SKU data):** two ZAM controller units, the second optional (Francis, and the hub's "2× dual-channel"); Memory Hand-Off Gate scoped to builds with external RAM next to ZAM; ladder "I9" read as U9.

## 1. V1 source wording (reference only; V2 headlines are Francis's to set)
- "Eventide breaks from convention — the base configuration uses no DDR memory at all."
- "ZAM is bandwidth-optimised, not latency-optimised — raw access latency is approximately 40% higher than GDDR7."
- "for AI inference, GPU texture streaming, and large working-set workloads, bandwidth is the bottleneck, not latency."
- "every byte of ZAM and DDR6 is accessible by every tile".
- Hub: "the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency". The Atom family pages list "no Kache Kore" and "no ZAM".
- Badges: "5–6 TB/s Total Bandwidth", "Up to 2 TB Unified", "Intel 14A-E Controller", "−75% Power vs GDDR7".


## 1A. V1 technologies restored (coordinator-approved, Dec 18; source quotes in `V1-AUDIT.md`)
These V1 technologies carry into V2. Where a decision by Francis replaces one, the replacement is named. Nothing here is a new proposal. Every V2 idea in §3–§8 that touched one of these stays REJECTED.

**The stack**
- **Intel Z-Angle Memory.** "a proprietary vertical-stack memory architecture purpose-built for bandwidth and density". It is designed "from the ground up for client APU workloads".
- **Z-angle TSV topology.** Dies are "stacked using through-silicon vias (TSVs) at optimised angles that minimise signal path length while maximising the number of parallel data channels per unit area".
- **Multi-die wide I/O DRAM stacks.** *Replaced in part* by Francis's IGZO Access Cell (M1) on 06E-M. The dies stay 1T1C DRAM.
- **Photonic-proximity mounting.** Stacks sit "directly on the FOveros 2.0 photonic substrate rather than through a traditional DIMM socket".
- **Near-memory compute (V1).** The hub describes "a near-memory solution combining compute logic with DRAM stacks on the FOveros 2.0 base tile". This is V1's own technology. Any later in-stack compute builds on it and is not new.

**Memory controller tile, Intel 14A-E (V1, kept)**
- **14A-E controller tile.** "fabricated on Intel's 14A-E efficiency process node … lower leakage current and lower power per transistor". It stays on 14A-E, the most locked node, and no controller work moves to 06E.
- **Silicon photonic waveguide link to the stacks.** It has "sub-nanosecond signalling overhead". The FOveros 2.0 link energy is Francis's 10 fJ/bit, replacing V1's ~0.08 pJ/bit.
- **Two dual-channel ZAM controllers.** In V1, "each managing one ZAM memory stack". *Replaced* by Francis's decisions:
  - The controller is two units, and the second is optional.
  - X9 has 8 stacks, 256 GB per stack.
  - The stack-to-controller mapping for more than two stacks is on Francis's list.
- **Hardware scheduling by source tile and workload class.** "GPU texture fetches get bandwidth priority; CPU cache-line fills get latency priority".
- **HWTD workload classification feeds the memory scheduler.**
- **Per-channel power states.** "unused channels … enter deep sleep independently". This sits alongside Francis's "stacks never gated (DVFS only)": the stacks stay up, and channels may sleep. Whether both hold together is on Francis's list.
- **Write-coalescing buffers.** These aggregate "small writes into full-width ZAM bursts".
- **Comparison figures.** Against a DDR5 controller: aggregate BW +~8×, controller power −60%, HW scheduling per tile.

**Reliability and security**
- **Inline ECC, Xeon 500 class.** It works "without bandwidth overhead". Layer-Kill is rejected.
- **Full ECC on the DDR6 tier.**
- **TME-MK.** "Full-memory AES-XTS encryption across ZAM and DDR6 paths" (SKU pages).
- **Signed controller firmware.** "All tile firmware (compute, I/O, memory controllers) is cryptographically signed and verified by CSME" (PSM).

**DDR6 / LPDDR6X tier**
- **Third dual-channel controller.** DDR6-9600+ / LPDDR6X-10400, role "Staging + capacity", "lower latency than ZAM" for small CPU working sets. *Availability replaced* by Francis's decisions:
  - There is one fixed third controller on every SKU.
  - External DDR, LPDDR, CAMM and LPCAMM are OEM-fitted and optional, except on APUs with no ZAM.

**Unified memory**
- **True unified memory with hardware coherency over FOveros 2.0.** "<2 ns signalling", zero copy, "Page migration Transparent", memory utilisation +~40%, AI model load −90%.
- **Hot / warm / cold tier placement by the HW scheduler.** Kache Kore, then ZAM, then DDR6.
- **Smart Memory Tiling.** It pins "frequently-accessed texture mipmap levels and shader constants in Kache Kore".
- **Kache Kore bLLC masks ZAM latency** (~8 ns on the tile page).

**DirectStorage 2.0**
- **Four tiers.** NVMe at ~32 GB/s, then DDR6 staging at ~150 GB/s, then ZAM runtime, then Kache Kore (~8 ns), then L2/L1.
- **Coordination.** HWTD predictive pre-fetch, zero CPU staging and zero driver copies.
- **Figures against DirectStorage 1.x:** asset load −85%, shader stalls −95%.

**V1 figures (kept as V1 statements)**
- **Against GDDR7:** peak BW +~3×, BW density/mm² +~2.5×, raw latency +~40%, power −75%.
- **Bandwidth:** 2–3 TB/s per controller, 5–6 TB/s effective. *Replaced on X9* by Francis's 42 TB/s.

**Lineage**
- **Lightmatter × Intel.** "Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted". Eventide's memory subsystem is "built around Lightmatter's photonic fabric".
- **Sony α0 (ILCE-0).** "32GB stacked Intel ZAM, 512 GB/s" beneath the sensor's logic layer, with a "ZAM INTERFACE · 128 GB/s" and "INTEL 0.6nm 06E EFFICIENT NODE · SONY × INTEL CO-DESIGN". ZAM already ships outside Eventide.

**ZAM consumers named in V1**
- **Sonoral and Klangkerne.** Transducer profiles load "from ZAM in under 0.2 ms". HRTF sets and IR history "ride the central memory controller and ZAM bandwidth".
- **Elementalist.** It addresses "terabyte-class ZAM" as VRAM.

## 2. Decided V2 baseline (not re-decided here)
- **Stacks and bandwidth:** 8 stacks on X9 at ~42 TB/s (5.25 TB/s per stack); 256 GB per stack, 2 TB on X9. Ladder (targets.md): X9 8, X7/U9 6, mid 4, C/low-U 2; Atom stays LPDDR6X. Other SKUs keep their V1 capacities across their stacks.
- **Controllers (Francis, Dec 16 23:15 PH):** the ZAM controller is two units, and the second is optional. The third (external RAM) controller is one fixed unit on every SKU.
- **External RAM (Francis, Dec 16 23:11 PH):** DDR, LPDDR, CAMM and LPCAMM are OEM-fitted and off-package, fully optional except on APUs with no ZAM (Core i500 and Atom).
- **Stack ladder:** X9 8; X7 / U9 6; mid 4; C and low-U 2.
- **Cells and base die:** cells on Intel 06E-M with ≥10× JEDEC retention (≥640 ms), plus active power-down. **Access device (Francis, Dec 18 2026): the IGZO Access Cell (M1)**, a vertical 06E IGZO transistor over the storage capacitor, OCTRAM-style. It is a post-lock change to the 06E-M cell. Hot retention on IGZO is modelled, not yet measured (§6.6b). 06E base die. 0.4 µm hybrid bonding. FOveros 2.0 at 10 fJ/bit.
- **Power and energy:** DVFS only; stacks are never gated. 1.2 pJ/bit.
- **Kept from Elementalist V2:** lossless compression (~1.3×) and logic in the base die.
- **Controllers:** the third controller is fixed on every SKU. External DRAM is standard OEM RAM.
- **Reliability and temperature:** 30-year life (3.8 FIT chip-wide; 06E share 1.2). External −55 to 125 °C; Tj ≤ 105 °C under HWTD.

## 3. V2 spec sheet (proposed)
| Metric | V1 | V2 decided | **V2 report** |
|---|---|---|---|
| Energy per moved bit, all-in with TME-MK | ~1.1 pJ/bit | 1.2 (no TME-MK term) | **0.57 rated; 0.158 with the full route** (§6.5) |
| X9 ZAM power at 42 TB/s | — | ~403 W | **~53 W** at 0.158 pJ/bit |
| Latency per class (unloaded, at the tile) | "~40% higher than GDDR7" | — | Row hit 31 ns · closed 45 ns · conflict 59 ns. **Near Rows:** 24 / 31 / 38 ns |
| X9 idle, ≤45 °C | — | 1,288 mW (0.161 W × 8) | **6.6 mW** (IGZO Access Cell; 7.3 mW on the silicon-FET cell) |
| X9 idle, 85 °C | — | — | **6.9 mW** (IGZO Access Cell, decided Dec 18; hot retention to be measured) · 22.3 mW if it measures only 640 ms |
| Row-hammer cost | — | "disturb weak" (does not fit a 1T1C cell) | **0%** performance on every workload modelled (§6.3) |
| 70B INT4 decode on X9, TME-MK on | — | — | **~2,100 tok/s** rated · ~3,540 stretch · ceiling ~11,400 (all single stream, batch 1) · ~10,900 batch 6 total via the 64 TB/s link (§6.6) |
| Encryption | TME-MK, AES-XTS | — | 48 line-rate engines on X9, ~2 ns |

## 4. Technologies (product voice)
**Energy**
- **Mini-Row Activation.** A cache-line miss opens only the 128 B it needs, not a 1 KB page.
- **Z-Path Banks.** Every bank gets its own vertical lane, so data travels about 100 µm, not millimetres.
- **Whisper TSVs and Hush Bonds.** Vertical I/O runs at a whisper: 0.1 V across hybrid bonds.
- **Two-Rung Base Die.** Streams run the controller and encryption on 06E's 0.30 V rung. CPU fills keep the fast rung.
- **Compress, then encrypt.** Data is stored compressed, so every later stage moves fewer bits.
- **Bank-Edge XTS.** Data is decrypted where it leaves the bank, so clear data never crosses the base die.

**Bandwidth and compute**
- **In-Stack Decode.** GEMV lanes in every base die run LLM decode next to the weights. Only activations leave the stack.
- **Near Rows.** HWTD pins the CPU's hottest pages into a fast segment of each bank: −50% array time.
- **Four-class QoS.**
  - A real-time reserve for display and audio.
  - A capped latency class for CPU fills.
  - Weighted bandwidth for the GPU and NPU.
  - Background work only when idle.

**Idle**
- **IGZO Access Cell** (decided Dec 18). Each ZAM cell's access transistor is a vertical IGZO device over the capacitor, so a cell holds its charge for hours, not milliseconds. Refresh shrinks to a guard band, and idle stays nearly flat from 45 °C to 105 °C.
- **Deep Retention Bins.** Each row is refreshed only as often as it needs. With the IGZO cell they screen weak cells.
- **Free-Page Refresh Skip.** Pages that hold nothing are not refreshed.
- **Pulse Pumps, Whisper Island, Dark Park, Weak-Row Repair.** These bring the stack's idle floor to 0.81 mW.
- **Memory Hand-Off Gate.** On builds that fit external RAM next to ZAM (Core Ultra, Xeon, and any Core 500 board that adds it), HWTD switches off the external RAM path whenever ZAM covers the load. It does nothing on Atom or Core i500, which have no ZAM.

**Reliability and security**
- **Hammer Shield.** A disturb count per victim row that every activation resets. Victim refreshes run in refresh time the bins already freed.
- **Three-tier ECC with Layer-Kill.** Correction on the die, on the line and on the layer: a whole failed layer is rebuilt inline.
- **TME-MK at line rate.** Full-memory AES-XTS with 64K keys, decrypted in about 2 ns.

**Telemetry**
- **ZAM telemetry tap.** Counters stream into HWTD.
- **In-pool page migration.** Pages move inside the pool, which Near Rows and Hammer Shield use.

## 5. Per family (proposed figures; ZAM families only)
| SKU | ZAM capacity (SKU pages, unconfirmed) | Stacks (ladder) | V2 peak bandwidth | Idle ≤45 °C (IGZO cell) | Idle 85 °C (IGZO cell) | 85 °C fallback |
|---|---|---|---|---|---|---|
| C3 / C5 / C7 / C9 | 32 / 40 / 56 / 72 GB | 2 | **5–6 TB/s** (hub figure; power-capped) | 1.6 mW | 1.6 mW | 3.6 mW |
| U3 / U5 | 64 / 128 GB | 2 | 10.5 TB/s | 1.6 mW | 1.6 mW | 5.5 mW |
| U7 | 256 GB | 4 | 21 TB/s | 3.3 mW | 3.3 mW | 7.2 mW |
| U9 | 512 GB | 6 | 31.5 TB/s | 4.9 mW | 5.0 mW | 8.8 mW |
| X7 | 1 TB | 6 | 31.5 TB/s | 4.9 mW | 5.0 mW | 20.5 mW |
| X9 | 2 TB (decided) | 8 | **42 TB/s** | 6.6 mW | 6.9 mW | 22.3 mW |
| Core i500 | **no ZAM** (DDR6) | — | — | — | — | — |
| Atom 500 / Atom Ultra 500 | **no ZAM** (LPDDR6X, 8–24 / 12–28 GB) | — | — | — | — | — |

- **Peak bandwidth** is the stack ladder × 5.25 TB/s per stack. One figure per family, as the family pages and hub give one.
- **Core 500 (default, proposed):** stays at the hub's 5–6 TB/s. Full-rate 10.5 TB/s on two stacks would cost 2–7× its power budget (NOTES.md §6), so its stack peak is a burst figure only and not quoted.
- **In-Stack Decode by family:** with the SKU-page capacities, 70B INT4 (35.3 GB) fits C7, C9 and every Core Ultra and Xeon part, not C3, and leaves no KV room on C5. The decode figures in §6.6 are X9 figures.
- **Single-controller builds:** a SKU that takes only one of the two ZAM controller units reaches half its stacks and half the bandwidth above.

## 6. Answers to the review challenges
### 6.1 "−28%": against which baseline?
- **The baseline** is ZAM's own closed-row (bank-idle) access of **45 ns**, measured unloaded at the requesting tile: fabric 2 + controller 5 + tRCD 14 + tCL 14 + burst 2 + base die 6 + fabric 2 (round 5 §2).
- **The calculation:** with Near Rows, if 90% of latency-critical Kache misses land on pinned rows (31 ns), the average is 0.9 × 31 + 0.1 × 45 ≈ 32 ns. That is −28% against ZAM's 45 ns closed-row class.
- **What it is not compared with:** GDDR7, DDR6 or V1. V1's "~40% higher than GDDR7" stays the general line.

### 6.2 Where does free-page information come from?
There are two sources. Both are proposed, and the hardware path is the default.
1. **Hardware, with no software needed (default).** The base-die compressor already flags all-zero lines.
   - A row written entirely with zeros is marked zero in the Hammer Shield counter mat (one bit per row). It is skipped by refresh, and a read returns zeros.
   - Operating systems already zero freed pages in the background. Windows keeps a zeroed-page list. Linux can zero on free (`init_on_free`).
   - So free memory turns into zero rows with no new interface.
2. **OS hint, which is faster.** The HWTD driver passes the OS free-page list (2 MB granules) to the controller. This is the page-exact form of LPDDR partial-array self-refresh.
- In both cases no stack, channel or byte stops being addressable, which keeps the decided "stacks never gated".

### 6.3 Row-hammer folded into the refresh bins: half-double and many-sided
**The rules (model `tools/rh_sim2.c`):**
- Every activation resets the activated row's own disturb count. That includes a Z6 bin refresh and a Hammer Shield victim refresh.
- Every activation adds to its neighbours: ±1 counts 1, ±2 counts ¼.
- A victim at the threshold is refreshed, and that refresh disturbs its own neighbours in turn.

So the bins and the shield are one mechanism, and a mitigation's own refreshes are counted. That second rule is what defeats half-double.

**Run conditions:** one bank kept 100% busy for 22.2 M activations, with Z6 bin refreshes running throughout. T = 512.

| Pattern | Victim refreshes | Bank time | Highest count reached |
|---|---|---|---|
| Random misses | 0 | **0%** | 47 |
| LLM weight sweep | 0 | **0%** | 150 |
| Double-sided | 97,705 | 0.44% | 512.8 |
| 16-sided | 108,606 | 0.49% | 512.8 |
| 64-sided, dense | 86,994 | 0.39% | 512.8 |
| **Half-double** (single far aggressor) | 108,698 | 0.49% | 512.8 |
| Half-double with rare near touches | 65,173 | 0.29% | 512.8 |
| Feinting mix | 97,706 | 0.44% | 512.8 |

- **No row ever passes the threshold** in any pattern. 512.8 is the threshold plus one ¼ step. Each count is tied to its own victim, so many-sided and half-double patterns cannot hide behind a sampling table.
- **0% performance:** the worst attack uses 0.49% of bank time, and Z6 bins free 2.8–3.2% of bank time from the decided refresh budget. Victim refreshes take no data cycles, even under attack. Normal traffic triggers none.
- **What has to hold:** the real hammer threshold of a 06E-M cell must be above 512 activations. Commodity worst case today is 4.8k (Kim, ISCA 2020). T = 256 also fits the freed time (0.88% worst case).

### 6.4 X9 idle is quoted as 0.8, 7 and 22 mW: reconciled
| Figure | What it is |
|---|---|
| **0.81 mW** | The idle floor of **one stack** (stretch), with no refresh (round 4) |
| **6.6 mW** | **All of X9** at ≤45 °C with the IGZO Access Cell: 8 × 0.81 floor + 0.09 scrub + <0.05 guard-band refresh |
| **6.9 mW** | **All of X9 at 85 °C** with the IGZO Access Cell: 8 × 0.81 + 0.35 hot scrub + <0.05 refresh |
| 7.3 mW | X9 at ≤45 °C on the silicon-FET cell (before Dec 18): 8 × 0.81 + 0.74 refresh + 0.09 scrub |
| 22.3 mW | X9 at 85 °C if hot retention measures only 640 ms: 8 × 0.81 + 15.5 refresh + 0.35 hot scrub. Now the fallback line, not the plan |

With the IGZO cell, idle is nearly flat with temperature: 6.6 mW typical, 6.9 mW hot.

### 6.5 Sourcing 0.16 pJ/bit with AES included
| Term (moved bit) | Value | Source chain |
|---|---|---|
| Activation | 0.020 streams / 0.044 random | Round 3 model: 230 pJ per 1 KB activation, from the decided 1.2 pJ/bit split, with a 0.8 V array and local wordline drivers |
| Datapath | 0.03 | 0.1 V swing on ~100 µm Z-Path lines (round 11 L4) |
| Vertical | 0.005 | 0.1 V hybrid bonds. Hybrid bonding gives "an order of magnitude lower energy per bit" than microbumps (SemiEngineering) |
| Base die | 0.035 | 0.08 × (0.30/0.45)² on the decided 06E Vmin Ladder |
| **AES-XTS** | **0.035** | Two independent anchors: (a) AES-256 at ~0.5 pJ/bit in 28 nm (arXiv 2604.23205), scaled to 06E (÷6) and to 0.30 V (×0.44); (b) an MIT low-voltage AES core at **54.12 pJ per 128-bit block at 0.35 V** = 0.42 pJ/bit (DSpace 1721.1/55146; the node is not given in the abstract), scaled ~12× for 06E |
| Link | 0.01 | Decided FOveros 2.0 |
| **Total** | **0.135 streams / 0.159 random; 0.158 blended** | 80% bandwidth class, 20% latency class at 0.249 |

These are models built on real anchors. None is measured silicon at 06E. The page figure is a pitch figure.

### 6.6 70B at ~11,000 tok/s needs ~385–400 TB/s, not 64: the decode math
- **Where the bandwidth comes from.** 64 TB/s is the **external** rate. In-Stack Decode reads weights **inside** each stack.
  - The internal row bandwidth is ~64 TB/s per stack, so ~512 TB/s across X9 (round 2). That is about 12× the external rate; SK hynix AiM shows 8–16× internal bandwidth.
  - The power limit sets the rate: 290 W ÷ (0.09 pJ/bit × 8) ≈ 400 TB/s, which is below 512.
  - 400 TB/s ÷ 35.3 GB = **~11,400 tok/s at batch 1, no speculation**. This is the ceiling and needs every round 11 condition.
- **Without In-Stack Decode (external 64 TB/s):** 64 TB/s ÷ 35.3 GB = **1,813 weight passes per second**.
  - **Batching:** one weight pass serves B sequences. Batch 6 gives 6 × 1,813 ≈ **10,900 tok/s aggregate**, but only 1,813 per stream.
  - **Speculative decoding:** a 1B INT4 draft (~0.5 GB) proposes k = 4 tokens and the 70B model verifies them in one pass.
    - With acceptance α = 0.8, the expected tokens per pass are (1 − α^(k+1)) / (1 − α) = 3.36.
    - Draft cost is 4 × 0.5 GB = 2 GB per pass, a 6% overhead.
    - Single stream: 1,813 × 3.36 ÷ 1.06 ≈ **5,700 tok/s**.
  - **In-Stack Decode plus speculation:** 11,400 × 3.36 ÷ 1.06 ≈ **36,000 tok/s** single stream. This is the extreme case. The deck quotes the batch-1, no-speculation figures.
- **Bytes per token against bandwidth (review pass 2).** 70B at INT4 reads **~35.3 GB of weights per pass** (70 B params × 0.5 byte, plus scales). Each mode below is GB read per output token × tok/s = bandwidth used.

| Mode | GB read per output token | Bandwidth used | tok/s |
|---|---|---|---|
| Through the link, one stream, batch 1 | 35.3 | 64 TB/s (link, full) | 1,813 |
| Through the link, batch 6 | 35.3 ÷ 6 = 5.9 | 64 TB/s | ~10,900 total (1,813 per stream) |
| Through the link, speculation, α = 0.8 | (35.3 + 2.0) ÷ 3.36 = 11.1 | 64 TB/s | ~5,700 one stream |
| Through the link, speculation, α = 0.54 (measured pair) | (35.3 + 2.0) ÷ 2.07 = 18.0 | 64 TB/s | ~3,550 one stream |
| **In-Stack Decode, batch 1, no speculation** | **35.3** | **~402 TB/s inside the stacks** (power-bound at 290 W; 512 TB/s internal peak) | **~11,400** |

- **11,400 does not rest on speculation or batching.** It is one stream at batch 1. Every byte of every token is read; the reads happen inside the stacks at ~402 TB/s, which never crosses the 64 TB/s link.
- **Speculation inputs, stated.** Default draft model (proposed): a ~1B-parameter INT4 sibling of the target with the same tokenizer (~0.5 GB), k = 4 tokens per round. Acceptance α = 0.8 is an assumption for a matched draft. The only measured figure in hand is lower: TinyLlama-1.1B drafting for 4-bit Llama-2-7B averages **α = 0.54** across chat, code, reasoning and maths (arXiv 2604.14682, Tables I–II; chat 0.565, maths 0.518). At α = 0.54 a round yields 2.07 tokens, so one stream gets ~3,550 tok/s through the link. The deck shows both.

### 6.6b Hot retention with the IGZO Access Cell (decided Dec 18; measurement still open)
Francis adopted the IGZO Access Cell (M1, round 8) on Dec 18 2026. The silicon-FET planning figure of review pass 2 becomes the fallback.

- **Modelled retention:** Kioxia OCTRAM reports <1 aA OFF current per cell (temperature not stated). With a 100× allowance for 85 °C that is ~0.1 fA, so 8 fF × 0.2 V ÷ 0.1 fA ≈ **1.6 × 10⁴ s at 85 °C**, about 25,000× the 640 ms target.
- **Refresh becomes a guard band:** one refresh per 10³ s at 85 °C (16× under the model), under 0.05 mW on X9 after free-page skip. Deep Retention Bins stay as a weak-cell screen.
- **Temperature-tracked refresh (proposed):** the decided 06E Heat-Aware Refresh Ladder, extended to ZAM, halves the guard window per +10 °C above 85 °C (500 s at 95 °C, 250 s at 105 °C). It is still microwatts.
- **Still to measure (flagged):** the IGZO OFF current and the storage capacitor's dielectric leakage at 85–105 °C. The 10× margin needs total leakage ≤ 2.5 fA; the model's margin rests on dielectric leakage staying ≤ 0.25 fA.

| Stack temperature | Guard refresh window | **X9 idle, IGZO cell** | X9 if hot retention measures only 640 ms at 85 °C |
|---|---|---|---|
| ≤45 °C | ≥10³ s | **6.6 mW** | 7.3 mW |
| 85 °C | 10³ s | **6.9 mW** | 22.3 mW |
| 95 °C | 500 s | **~6.9 mW** | ~38 mW |
| 105 °C (self-heating cap) | 250 s | **~6.9 mW** | ~69 mW |

Arithmetic: X9 = 8 × 0.81 mW floor + scrub (0.09 cool, 0.35 hot) + refresh. The right column is the review pass 2 ladder (refresh 15.5 mW at 85 °C, doubling per +10 °C), kept as the fallback if the measurement comes in at only 10× JEDEC.

### 6.7 The IGZO Access Cell: decided by Francis (Dec 18 2026)
V1 says "DRAM dies". A 1T1C cell with an IGZO access transistor is still DRAM, so V1's wording holds. It is a post-lock, node-level change to 06E-M, and **Francis adopted it on Dec 18 2026**. The report's idle figures now use it. Hot retention stays flagged until measured (§6.6b).

## 7. Defaults taken (proposed; Francis can overturn any)
| Question | Default |
|---|---|
| Energy figure | 0.16 pJ/bit all-in; 0.57 rated floor. Headline wording is Francis's |
| Idle basis | Split figure (refresh by temperature plus a floor). Stretch floor 0.81 mW per stack |
| Row-hammer | Hammer Shield, T = 512 |
| Two-Rung Base Die area (≈1.3% of the base die) | Adopt. It buys about 2× energy at 0% performance |
| AES key length | Keep AES-256-XTS. The 128-bit option is not used |
| Z8 / Z9 (capacity, bandwidth) | Keep the decided 256 GB per stack and 42 TB/s. Both are listed as options only |
| In-Stack Decode precision | Native W4A8, 44 TOPS per stack rated |
| ECC | Layer-Kill striped on streams, a parity layer on CPU-random regions. ZAM FIT share 0.2 of 06E's 1.2 |
| Core 500 bandwidth | 5–6 TB/s (hub), power-capped |
| Per-SKU ZAM capacity | SKU-page figures used, marked unconfirmed; family pages give none |
| Ladder "I9" rung | Read as U9 (Core Ultra 9); Core i500 has no ZAM |
| Controller mapping | V1's two ZAM controller units kept (Francis: second unit optional). On X9 each serves 4 stacks, 21 TB/s (flagged V1 change: the hub gives 5–6 TB/s from two controllers) |
| Name | "Intel Z-Angle Memory" everywhere. The hub's "Zettascale" is flagged for correction |
| QoS | Four classes. The 70% decode cap is kept but never binds |
| Free-page source | Hardware zero-row path, plus the OS hint when the driver offers it |

## 8. Francis's list (only what the report could not default)
1. ~~Node: the 06E-M access device.~~ **Decided Dec 18 2026: the IGZO Access Cell.**
2. **Node: the hot retention measurement** on the IGZO cell (OFF current and capacitor leakage at 45, 85, 95 and 105 °C). It confirms X9's 85 °C line at 6.9 mW; the fallback is 22.3 mW.
3. **Decided figures:**
   - Replace 1.2 pJ/bit with the proposed figures?
   - Replace the 0.161 W per stack idle figure with the split basis?
   - Retire "disturb weak" for ZAM? The DECISIONS.md and FRANCIS-DECISIONS grouping still lists it.
4. **His rule on area:** is ≈1.3% of the base die acceptable for the Two-Rung Base Die?

## 8A. V1 self-conflicts for Francis (no recommendation)
1. **ZAM capacity.** Tile and hub say "Up to 1 TB". Elementalist says X9 has "2 TB on-package ZAM". The X9 SKU page says 2 TB.
2. **DDR6 capacity.** Tile, hub and SKU pages say 1 TB. Elementalist says "up to 2 TB DDR6" (X9 total "up to 4 TB").
3. **Kache Kore latency.** Tile and Elementalist say "~8 ns". Sonoral says "9 ns bLLC round-trip". The SKU Kache rows say 9 ns (U, X, I) and 12 ns (C).
4. **Kache Kore size.** The hub, tile and Elementalist give a blanket "4 GB". The SKU pages give 0.5–4 GB. The Core 500 family page lists no Kache.
5. **Name.** The tile page uses "Intel Z-Angle Memory". The hub uses "Zettascale Attached Memory".
6. **Third controller.** The tile page says "Higher SKUs only" (Core Ultra 500 and Xeon 500). The hub says "3× (higher SKU)". The C-line SKU pages say "Not present". The Core Ultra family page says "optional DDR6 expansion".
7. **ECC scope.** The tile page and hub say "Xeon 500 class" inline ECC. Every ZAM SKU page says "+ inline ECC". The i500 and Atom SKU pages say "In-band ECC".
8. **DDR6 speed.** Tile and hub say DDR6-9600+ / LPDDR6X-10400. The SKU pages say DDR6-7800 to 9400 and LPDDR6X-8600 to 10200.
9. **Xeon 500 family page.** It has no ZAM line. The hub and the X7/X9 SKU pages carry ZAM.
10. **Atom capacity.** The hub cards say 8–24 GB (Atom) and 12–28 GB (Atom Ultra). skus.json goes up to 48 / 56 GB.
11. **Controller-to-stack mapping.** V1 has one controller per stack. Francis decided 8 stacks on X9.
12. **Per-channel deep sleep (V1) next to "stacks never gated" (Francis).** Do both hold?

## 9. V1 conflicts the page must flag
- 8 stacks on V1's 2 controllers: per-controller rate 21 TB/s on X9 against the hub's 5–6 TB/s from two.
- ZAM bandwidth: the generated SKU pages' 3.6–5.5 TB/s by suffix against the hub's 5–6 TB/s. Family pages win.
- X9 capacity: 1 TB on the tile page and hub; Francis decided 2 TB (Dec 15).
- Kache latency: the tile page's ~8 ns against the generated SKU pages' 9 / 12 ns. No family-page figure; ~8 ns stands.
- Atom LPDDR6X capacity: family cards 8–24 / 12–28 GB against generated SKU pages 8–48 / 12–56 GB. Family cards win.
- Core 500 external RAM: the family page lists ZAM only; Francis's third controller is on every SKU. Boards decide.
- DDR6 speed grades.
- The hub's name and its third-controller badge.
- The ZAM cell: IGZO access transistor on 06E-M (decided Dec 18). V1's "DRAM dies" still holds, since the cell is 1T1C DRAM.

## Sources
- V1 family pages `Intel/Eventide/Family/*` and the hub's family cards and memory section (win on conflict, Francis Dec 18); SKU pages and skus.json only where those are silent.
- FRANCIS-DECISIONS.md (Dec 16 23:11 and 23:15 PH); `gpu/architecture/elementalist/targets.md` (ladder).
- Rounds 1–11 of this series and their source lists.
- Liu, ISCA 2013; Kim, ISCA 2020; PVAC (arXiv 2604.20576); Chronus (arXiv 2502.12650); Graphene (MICRO 2020).
- Kioxia OCTRAM (Dec 2024); arXiv 2604.23205 (AES at 28 nm); MIT DSpace 1721.1/55146 (54.12 pJ per encryption at 0.35 V).
- Micron LPDDR5 IDD6 datasheet.
- Model: `tools/rh_sim2.c`.
