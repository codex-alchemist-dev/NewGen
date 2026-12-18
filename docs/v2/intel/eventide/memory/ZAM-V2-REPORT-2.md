# Intel Z-Angle Memory (ZAM): the V2 report, edition 2 (family audit)

Dec 18 2026. Francis rejected all current V2 pitches, because many assumed Atom SKUs use ZAM. This edition replaces `ZAM-V2-REPORT.md` (now marked REJECTED). Every family assumption has been checked against the V1 SKU pages (`Intel/Eventide/SKU/skus.json` and all 107 SKU pages on `main`) and against Francis's recorded decisions. Everything beyond V1 and decided V2 is **PROPOSED**. Defaults are marked **default (proposed)**. The IGZO Access Cell is Francis's decision (Dec 18) and is kept.

Deck (edition 2): https://claude.ai/artifact/3Nd4u2qrjux6kUZsWB5F5U

---

## 0. Family audit against the V1 SKU pages (new in edition 2)
### 0.1 What each family carries in V1 (skus.json and SKU pages, read Dec 18)
| Family | V1 memory | ZAM capacity | V1 ZAM bandwidth (by suffix) | Kache Kore bLLC | Kache latency |
|---|---|---|---|---|---|
| **Atom 500** (A3–A9) | LPDDR6X on package, 8–48 GB. "no ZAM, no DDR6" | **none** | — | **none** ("Not present") | — |
| **Atom Ultra 500** (P3–P9) | LPDDR6X on package, 12–56 GB. "no ZAM, no DDR6" | **none** | — | **none** | — |
| **Core i500** (I3–I9) | DDR6 up to 256 GB. "conventional — no ZAM" | **none** | — | 1 / 2 / 3 / 4 GB, "in front of DDR6" | 9 ns |
| **Core 500** (C3–C9) | ZAM only, "no DDR6" | 32 / 40 / 56 / 72 GB | U 3,713 · V 3,575 · H 4,125 GB/s | 0.5 / 1 / 2 / 3 GB | 12 ns |
| **Core Ultra 500** (U3–U9) | ZAM + up to 1 TB DDR6 | 64 / 128 / 256 / 512 GB | U 3,713 · V 3,575 · H 4,125 · HX 4,813 · HK 5,088 GB/s | 2 / 3 / 3 / 4 GB | 9 ns |
| **Xeon 500** (X7, X9) | ZAM + up to 1 TB DDR6 | 1 TB / 2 TB | HX 4,813 · HK 5,088 · HKX 5,500 GB/s | 3 / 4 GB | 9 ns |

Every ZAM SKU page says "2× dual-channel ZAM controllers, 2–3 TB/s each" and "+ inline ECC".

V1 gives the reason Atom has no ZAM, word for word: "with no Kache Kore bLLC to mask ZAM's higher raw latency, on-package Z-Angle Memory loses its usual advantage at phone scale, so this line runs conventional LPDDR6X directly instead."

### 0.2 Result of the audit
- **Atom, Atom Ultra and Core i500:** no figure in this report, in rounds 1–11 or in the rejected edition assumed ZAM on these families. Every ZAM figure covers **Core 500, Core Ultra 500 and Xeon 500 only**. Nothing in this report applies to LPDDR6X or to DDR6-only parts.
- **Four family assumptions were wrong or unsupported and are fixed here:**
  1. **Core 500 bandwidth.** The rejected edition kept "5–6 TB/s (V1)". That is the tile page. The SKU pages give **3,575–4,125 GB/s** by suffix. Fixed: Core 500 keeps the SKU-page figures (§5).
  2. **Controller count.** The rejected edition defaulted to one controller per stack and flagged it as a V1 change. Francis recorded that the ZAM controller is **two units, the second optional** (FRANCIS-DECISIONS, Dec 16 23:15 PH). Fixed: V1's two controllers are kept (§7).
  3. **Bandwidth by suffix.** V1 scales ZAM bandwidth by suffix (U, V, H, HX, HK, HKX), not only by family. The rejected edition gave one figure per family. Fixed: V2 peaks keep V1's suffix ratios (§5).
  4. **Memory Hand-Off Gate scope.** It only acts where external RAM is fitted next to ZAM. Fixed: it is scoped to those builds (§4).
- **One ladder ambiguity, defaulted:** the decided ladder (targets.md) reads "X9 8, X7/U9/I9 6, mid 4, C/low-U 2, Atom LPDDR". Core i500 has no ZAM in V1, so **"I9" is read as the Core Ultra 9 rung (U9)**. Default (proposed).
- **Resolved V1 conflict:** Kache latency per family is in the SKU pages: 12 ns on Core 500, 9 ns on Core i500, Core Ultra and Xeon. The ZAM tile page's "~8 ns" is the outlier.

## 1. Identity (V1, kept word for word)
- "Eventide breaks from convention — the base configuration uses no DDR memory at all."
- "ZAM is bandwidth-optimised, not latency-optimised — raw access latency is approximately 40% higher than GDDR7."
- "for AI inference, GPU texture streaming, and large working-set workloads, bandwidth is the bottleneck, not latency."
- "every byte of ZAM and DDR6 is accessible by every tile".
- Atom SKU pages: "with no Kache Kore bLLC to mask ZAM's higher raw latency, on-package Z-Angle Memory loses its usual advantage at phone scale". ZAM depends on Kache; no Kache, no ZAM.
- Badges: "5–6 TB/s Total Bandwidth", "Up to 2 TB Unified", "Intel 14A-E Controller", "−75% Power vs GDDR7".

The tile's point is unchanged in V2: one unified, bandwidth-first pool on the package. HWTD schedules it and cuts its power.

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
| SKU | ZAM (V1) | Stacks (ladder) | GB per stack | V2 peak bandwidth, top suffix | V2 bandwidth by suffix (V1 ratios kept) | Idle ≤45 °C (IGZO cell) | Idle 85 °C (IGZO cell) | 85 °C fallback |
|---|---|---|---|---|---|---|---|---|
| C3 / C5 / C7 / C9 | 32 / 40 / 56 / 72 GB | 2 | 16 / 20 / 28 / 36 | **4.1 TB/s (V1 kept)** | V 3.6 · U 3.7 · H 4.1 TB/s (V1 SKU pages, unchanged) | 1.6 mW | 1.6 mW | 3.6 mW |
| U3 / U5 | 64 / 128 GB | 2 | 32 / 64 | 9.7 TB/s (HK) | V 6.8 · U 7.1 · H 7.9 · HX 9.2 · HK 9.7 | 1.6 mW | 1.6 mW | 5.5 mW |
| U7 | 256 GB | 4 | 64 | 19.4 TB/s (HK) | V 13.7 · U 14.2 · H 15.8 · HX 18.4 · HK 19.4 | 3.3 mW | 3.3 mW | 7.2 mW |
| U9 | 512 GB | 6 | ~85 | 29.1 TB/s (HK) | V 20.5 · U 21.3 · H 23.6 · HX 27.6 · HK 29.1 | 4.9 mW | 5.0 mW | 8.8 mW |
| X7 | 1 TB | 6 | ~171 | 31.5 TB/s (HKX) | HX 27.6 · HK 29.1 · HKX 31.5 | 4.9 mW | 5.0 mW | 20.5 mW |
| X9 | 2 TB | 8 | 256 | **42 TB/s (HKX)** | HX 36.8 · HK 38.9 · HKX 42 | 6.6 mW | 6.9 mW | 22.3 mW |
| Core i500 | **no ZAM** (DDR6 up to 256 GB) | — | — | — | — | — | — | — |
| Atom 500, Atom Ultra 500 | **no ZAM** (LPDDR6X) | — | — | — | — | — | — | — |

- **Suffix ratios (default, proposed):** V1's own SKU-page ratios to the top part (5,500 GB/s): V 0.65, U 0.675, H 0.75, HX 0.875, HK 0.925, HKX 1.0. Applied to each family's stack peak (5.25 TB/s per stack). Core Ultra has no HKX part, so its top is HK.
- **Core 500 (default, proposed):** keeps V1's SKU-page bandwidth unchanged. Full-rate 10.5 TB/s on two stacks would cost 2–7× its power budget (NOTES.md §6), so its stack peak is a burst figure only and not quoted.
- **In-Stack Decode by family:** 70B INT4 (35.3 GB of weights) fits on C7, C9 and every Core Ultra and Xeon part. It does not fit C3 (32 GB) and leaves no KV room on C5 (40 GB). The decode figures in §6.6 are X9 figures.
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
| Energy figure on the page | **0.16 pJ/bit all-in** as the headline pitch. 0.57 is the rated floor |
| Idle basis | Split figure (refresh by temperature plus a floor). Stretch floor 0.81 mW per stack |
| Row-hammer | Hammer Shield, T = 512 |
| Two-Rung Base Die area (≈1.3% of the base die) | Adopt. It buys about 2× energy at 0% performance |
| AES key length | Keep AES-256-XTS. The 128-bit option is not used |
| Z8 / Z9 (capacity, bandwidth) | Keep the decided 256 GB per stack and 42 TB/s. Both are listed as options only |
| In-Stack Decode precision | Native W4A8, 44 TOPS per stack rated |
| ECC | Layer-Kill striped on streams, a parity layer on CPU-random regions. ZAM FIT share 0.2 of 06E's 1.2 |
| Core 500 bandwidth | V1's SKU-page figures kept: V 3.6, U 3.7, H 4.1 TB/s |
| Bandwidth by suffix | V1's suffix ratios kept on every V2 stack peak (§5) |
| Ladder "I9" rung | Read as U9 (Core Ultra 9); Core i500 has no ZAM |
| Controller mapping | V1's two ZAM controller units kept (Francis: second unit optional). On X9 each serves 4 stacks, 21 TB/s (flagged V1 change: V1 says 2–3 TB/s each) |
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

## 9. V1 conflicts the page must flag
- 8 stacks on V1's 2 controllers: per-controller rate 21 TB/s on X9 against V1's 2–3 TB/s.
- ZAM bandwidth: the tile page's "5–6 TB/s" against the SKU pages' 3.6–5.5 TB/s by suffix. V2 keeps the SKU pages' suffix ratios.
- X9 capacity: 1 TB on the tile page and hub against 2 TB on the SKU pages.
- Kache latency: the tile page's ~8 ns against the SKU pages' 12 ns (Core 500) and 9 ns (others). The SKU pages are taken.
- Core 500 external RAM: V1 SKU pages say "Not present"; Francis's third controller is on every SKU. Boards decide.
- DDR6 speed grades.
- The hub's name and its third-controller badge.
- The ZAM cell: IGZO access transistor on 06E-M (decided Dec 18). V1's "DRAM dies" still holds, since the cell is 1T1C DRAM.

## Sources
- V1 `Intel/Eventide/SKU/skus.json` and SKU pages on `main` (all 107), read Dec 18.
- FRANCIS-DECISIONS.md (Dec 16 23:11 and 23:15 PH); `gpu/architecture/elementalist/targets.md` (ladder).
- Rounds 1–11 of this series and their source lists.
- Liu, ISCA 2013; Kim, ISCA 2020; PVAC (arXiv 2604.20576); Chronus (arXiv 2502.12650); Graphene (MICRO 2020).
- Kioxia OCTRAM (Dec 2024); arXiv 2604.23205 (AES at 28 nm); MIT DSpace 1721.1/55146 (54.12 pJ per encryption at 0.35 V).
- Micron LPDDR5 IDD6 datasheet.
- Model: `tools/rh_sim2.c`.
