# HNPU (Intel 04A) — V2 notes, round 1

Status: round 1 for the coordinator. Docs only. Nothing here is decided. Every V2 item is PROPOSED, in product voice, and sits on top of V1.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- §3 P1 decode at 100–200 GB/s placeholders → ZAM Direct 1 TB/s port (`ROUND2.md` §1); 8B is now about 665–780 tok/s grounded and about 2,000 tok/s stretch (`ROUND4`–`ROUND7`).
- §3 P1 prefill ceiling of about 11,000 tok/s → 4k time to first token of 0.57 s at W4A8 and 0.24 s at W2A8 + 2:4 (`ROUND7-70B-TTFT.md` §2).
- §3 P3 example of 16 tiles × 16 TOPS → 32 cores × 8 TOPS (`ROUND2.md` §7).
- §2 conflict 6 (Lunar Lake): the coordinator ruled that the comparison is NPU 4 at 48 TOPS, not 120.
- Area estimate → 7.1 mm² floorplan model (`ROUND2.md` §0), about 7.5–7.7 mm² with the LLM engine (`ROUND7-70B-TTFT.md` §5).
Scope: the High-performance NPU tile, the AI compute engine on Intel 04A. V1 page: `Intel/Eventide/Tile/HNPU/index.html`.
Sibling notes: `../lpnpu/README.md`, `../gna/README.md`.

## 1. V1 framing (verbatim, from the V1 HNPU page)

Hero and identity lines (keep these wordings):
- "256 TOPS. On the World's Most Advanced Node."
- "AI Compute · HNPU · Intel 04A"
- "The HNPU is the primary AI compute engine for on-device LLM inference, Copilot+ compliance, real-time upscaling, and heavy background AI workloads."
- "Manufactured on Intel 04A—the same cutting-edge node as the HPiGPU—the HNPU delivers unprecedented neural network density and power efficiency for next-generation client compute."

Architecture:
- "The HNPU employs a distributed tile-array architecture optimized for sustained AI inference and model execution. Each tile operates as an independent compute island, enabling fine-grained parallelism..."
- "The 32 MB on-die scratchpad SRAM eliminates external memory round-trips for model weight staging and temporary activations..."
- "The Hardware Thread Director coordinates task routing between HNPU and LPNPU, escalating background AI workloads upward only when power budget and thermal headroom permit sustained execution."

Spec table (V1): 256 TOPS (INT2); 180 TOPS (INT4); 64 TOPS (FP16). Power "~6–8 W sustained; ~12–14 W turbo". Precision table: INT2 256T, INT4 180T, INT8 120T, FP8 96T, BF16 48T, FP16 48T, FP32 ~12T. Copilot+: "256 TOPS = 6.4× minimum 40 TOPS requirement". "344 TOPS w/ LPNPU".

XeSS 5.0 pipeline (V1): "~0.5–1.2 ms per frame (independent of GPU load)"; "~32–48 MB (INT2 quantized, on-die SRAM resident)"; "The HNPU's INT2 quantization pipeline ensures model size stays under 64 MB, fitting entirely in tile SRAM for zero-copy execution."

Escalation (V1): Level 1 LPNPU "~0.3–0.5 W continuous"; Level 2 HNPU "~6–12 W sustained"; Level 3 GPU XMX5 "Unrestricted power envelope; driven by OS scheduling."

Generation-on-generation (V1): "Eventide HNPU vs Lunar Lake 120 TOPS: +112% uplift"; "Eventide HNPU: ~35 TOPS/W vs Lunar Lake ~12 TOPS/W".

Use cases (V1): on-device LLM ("7B–13B parameter models with full context windows"), XeSS 5.0 neural upscaling, background diffusion, real-time transcription and translation.

## 2. V1 conflicts found (for the coordinator to rule on; not fixed here)

1. **Model size vs scratchpad.** V1 says the scratchpad is 32 MB, the XeSS model is "~32–48 MB ... SRAM resident", and "under 64 MB, fitting entirely in tile SRAM". A 48 MB model does not fit 32 MB. The "7B–13B ... with full context windows" claim cannot hold on-die: 7B at INT4 is about 3.5 GB of weights, and at INT2 about 1.75 GB. Weights must stream from memory. V1 never says where from.
2. **INT2 vs INT4 ratio.** V1 body text says INT2 gives "4× the effective throughput of INT4". V1's own table says 256 TOPS INT2 vs 180 TOPS INT4, which is 1.42×.
3. **FP16 figure.** Headline spec says "64 TOPS (FP16)". Precision table says FP16 48T.
4. **Power vs escalation.** Spec says "~6–8 W sustained". Escalation level 2 says "~6–12 W sustained".
5. **Naming: XMX5.** The HNPU page says "freeing GPU XMX5 matrix units". The V1 hub also calls the HNPU's units "HNPU XMX5 units". XMX5 is the Elementalist GPU's matrix unit. Needs a naming ruling; the Elementalist thread should see it too.
6. **Lunar Lake baseline (real-world fact, not overruled here).** V1 says Lunar Lake NPU 4.0 is 120 TOPS. Public coverage of Lunar Lake (The Register, June 2024) reports 120 TOPS as the whole platform figure (CPU + GPU + NPU). Intel's NPU 4 figure is about 48 TOPS. The coordinator should verify before the +112% and "3×" claims stay in any V2 page: https://www.theregister.com/on-prem/2024/06/04/intel-details-how-lunar-lake-pc-chips-deliver-120-tops/340601
7. **LPNPU idle or continuous.** HNPU escalation says LPNPU "~0.3–0.5 W continuous". LPNPU page says "<0.3W Idle" and "<1.4W Peak". Probably both can be true; the page should say which is which.

## 3. V2 proposals (PROPOSED, product voice, figures attached)

Throughput ceilings are peak. Tokens/s use the stated formulas so the coordinator can re-run them with V1 memory numbers.

### P1. On-package ZAM as the weight store, with a working-set scratchpad (addresses conflict 1)
- Wording for the page: 7B–13B models run from on-package ZAM, with hot layers and KV held in tile SRAM.
- The 32 MB scratchpad stays the working set: activations, KV tiles, and the current weight block.
- Weights stream from on-package ZAM through a dedicated HNPU read port, double-buffered per tile.
- Decode throughput is bandwidth-bound: tokens/s ≈ effective BW ÷ weight bytes per token.
  - 8B at INT4 (about 4.0 GB): at 100 GB/s effective, about 25 tok/s; at 200 GB/s, about 50 tok/s.
  - 8B at INT2 (about 2.0 GB): at 100 GB/s, about 50 tok/s; at 200 GB/s, about 100 tok/s.
  - The 100 and 200 GB/s values are placeholders. Take the real figure from the ZAM V2 thread when it lands.
- Prefill is compute-bound. 8B needs about 16 GOP per token. Ceiling at 180 TOPS (INT4) is about 11,000 tok/s; at 50% utilisation, about 5,600 tok/s.
- Cost: one extra read port per tile plus a double-buffer. Area not sized (see open items).

### P2. Structured 2:4 sparsity in the INT2 and INT4 paths
- Skips half the MACs on 2:4-pruned weights.
- Effective: about 512 TOPS INT2 and about 360 TOPS INT4 on pruned models, peak, same array.
- Dense models see no gain. The 256 and 180 headline numbers stay as dense figures.
- Cost: index metadata at 2 bits per kept weight. At INT4 a 2:4 group stores 12 bits (two 4-bit values plus two 2-bit indices) against 16 bits dense, so the compressed weight block is 75% of dense.

### P3. Per-tile power islands, so HWTD gates the HNPU by tile
- Each tile gets its own power switch and clock gate. HWTD (not an envelope rule) decides how many tiles are live.
- Gating is driven by utilisation and the memory-bound stall counter (a V2 addition on the HWTD telemetry bus).
- Scaling: the array is N identical tiles, so more tiles means more throughput with the same scheduler. This follows the Eventide core principle ("scalability through cores").
- Tile count is a design choice. Example: 16 tiles × 16 TOPS INT2 = 256 TOPS. Coordinator to choose.

### P4. Efficiency
- Peak 256 TOPS INT2 at 6–8 W gives 32–43 TOPS/W. V1 states about 35 TOPS/W, which sits in that range.
- P2 with 2:4 pruning: 512 TOPS at the same 6–8 W gives 64–85 TOPS/W on pruned models.
- Both are peak, system-level numbers would be lower.

### P5. XeSS frame path, latency
- Keep V1's 0.5–1.2 ms per frame. Add a per-frame budget: at 120 fps a frame is 8.33 ms, so 0.5–1.2 ms is 6–14% of the frame.
- Weight block for the upscaler stays resident; the model is streamed per frame in P1, so the upscaler's 32–48 MB footprint is re-stated as "weights streamed, working set under 32 MB" (to confirm with XeSS thread).

### P6. Hero line (withdrawn)
- Hero line withdrawn: by the project's order rule, a hero line is written only after the tile's specs are locked by Francis. The V1 identity lines in section 1 stay as the reference.

## 4. Boundary with LPNPU and GNA
- HNPU owns large inference (LLM, XeSS, diffusion, transcription at scale).
- LPNPU owns always-on work and HWTD co-pilot.
- GNA owns audio-path DSP. V1 has an overlap on wake-word and noise suppression. See the GNA note.

## 5. Open items and questions for the coordinator
1. Which memory bandwidth figure applies to HNPU weight streaming (P1)? Needs the ZAM/DDR6 number.
2. Tile count (P3): 16 × 16 TOPS, or another split?
3. Area: V1 gives no HNPU area. Sizing method is needed before any area claim. Area not proposed here.
4. Does V1 accept 2:4 structured sparsity as a new HNPU precision option (P2)? It is an addition, so no V1 spec changes, but it adds a claim.
5. Fix the V1 conflicts in section 2 (items 1–5) or leave them for Francis to rule.
6. Verify the Lunar Lake baseline (section 2, item 6) before any comparison card.

## 6. Round 1 rulings (coordinator, Dec 17) and area estimate

Rulings:
- Conflict 1: kept as P1, worded as on-package ZAM (section 3). V1 is not declared impossible.
- Conflicts 2 and 3 (INT2 "4×" vs table 1.42×; FP16 64 vs 48): logged as V1-vs-V1 conflicts for Francis. Not fixed here.
- Conflict 3 (XMX5 naming, HNPU units called XMX5): logged as a naming conflict for Francis. Not renamed.
- Conflict 6 (Lunar Lake): V1 error. Lunar Lake NPU 4 is up to 48 TOPS; 120 TOPS is the whole platform (CPU + GPU + NPU). Sources: AnandTech Lunar Lake deep dive, "New NPU: Intel NPU 4, Up to 48 Peak TOPS" (https://at-web1.www.anandtech.com/show/21425/intel-lunar-lake-architecture-deep-dive-lion-cove-xe2-and-npu4/4); The Register, June 2024 (https://www.theregister.com/on-prem/2024/06/04/intel-details-how-lunar-lake-pc-chips-deliver-120-tops/340601). No comparison on any page may use 120 TOPS for Lunar Lake.

Area estimate (ESTIMATE, not precedent): the search did not return a published NPU die-area figure to derive TOPS/mm² from, so this uses an assumed INT2 array density of about 4 TOPS/mm² including local routing, plus about 8 to 12 mm² for 32 MB of scratchpad SRAM. Result: about 70 to 90 mm² for the HNPU at 256 TOPS. Replace with a real precedent when the coordinator has one.

Withdrawn in round 2: the X9 floorplan model gives 7.1 mm² on 04A. See ROUND2.md §0.
