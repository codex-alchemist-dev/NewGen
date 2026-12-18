> **REJECTED (Francis, Dec 18 2026):** every proposal in this file is rejected for now, pending the verbatim V1 audit in `V1-AUDIT.md`. Nothing here is decided.

# HNPU V2 (per-tile) — 3. Technologies

Status: **every item is PROPOSED.** Product voice. Figures come from `tools/hnpu_v2_model.py` (output in `tools/model_out.json`). "Carried" means the item came from the earlier combined NPU work (rejected as a pitch, used here as material) and was re-checked in this pass. "New" means first proposed here.

Each item is tagged with the V1 job it serves (see `01-V1-FRAMING.md` §1.7): **LLM**, **Copilot+**, **Gaming** (XeSS 5.0, Xe-MFG 2.0, XeLL Pro+ edge regen), **Background** (diffusion, interpolation, style transfer, transcription, translation), or **All**.

## V1. V1 technologies (written in; V1 stands unless a Francis decision supersedes it)

Quoted sources and page references are in `V1-AUDIT.md` §1. Where a V2 item below conflicts with a row here, this row wins until Francis decides.

| # | V1 technology | V1 wording / figures | Superseded by |
|---|---|---|---|
| V1-1 | Intel 04A (CMOS) | "Manufactured on Intel 04A—the same cutting-edge node as the HPiGPU"; hub 04A card: ASSI 2.0 0.4 µm hybrid bond, GaNSi lateral spreading | Hub "0.35V min operating" → 04A V2 Vmin ladder, 0.25 V headline (Francis, Dec 16, `nodes/04A/DECISIONS-LOG.md`) |
| V1-2 | Tile-Array NPU Architecture | "distributed tile-array"; "Each tile operates as an independent compute island" | — |
| V1-3 | INT2 matrix multiplication | "4× the effective throughput of INT4 at the same silicon area" | — (V1 table 256/180 conflict is a Francis question) |
| V1-4 | 32 MB scratchpad SRAM | "unified working memory for tile-to-tile data movement"; "tile-to-tile coherency" | — |
| V1-5 | 7 precision modes | INT2 256T · INT4 180T · INT8 120T · FP8 96T · BF16 48T · FP16 48T (spec table 64) · FP32 ~12T | — |
| V1-6 | Frameworks | OpenVINO 5.0, ONNX Runtime, TensorFlow Lite, PyTorch Export | — |
| V1-7 | Power | ~6–8 W sustained; ~12–14 W turbo; ~35 TOPS/W | — |
| V1-8 | Copilot+ | "256 TOPS = 6.4× minimum 40 TOPS requirement" | — |
| V1-9 | HNPU × XeSS 5.0 pipeline | dedicated HNPU path; INT2 quantization pipeline; model ~32–48 MB, "under 64 MB, fitting entirely in tile SRAM for zero-copy execution"; ~0.5–1.2 ms per frame, independent of GPU load | — |
| V1-10 | XeSS 5.0 APIs and engines | DirectX 12, Vulkan (XeSS 5.0 extensions), OpenXeSS 5.0 API, Unreal Engine 5.5+, OpenVINO custom pipelines; 1440p→4K, 1080p→4K, 720p→1440p; up to 3.5× framerate; "powered by HNPU XMX5" | — |
| V1-11 | Xe-MFG 2.0 | "AI engine: HNPU + Xe5 XMX5"; 4× with XeSS 5.0; 2–4 frames per render | — |
| V1-12 | XeFG 3.0 | up to 2× per frame; up to 7× effective fps with XeSS; part of the "Powered by HNPU + Xe5" suite | — |
| V1-13 | XeLL Pro+ edge regeneration | "HNPU edge-regeneration pass to AI-inpaint the newly revealed screen borders"; "≤ native w/ 4× MFG" | — |
| V1-14 | HWTD escalation model | Level 1 LPNPU ~0.3–0.5 W; Level 2 HNPU ~6–12 W, "Activated by app demand or thermal headroom"; Level 3 GPU XMX5 "driven by OS scheduling" | — |
| V1-15 | NPU offload | "Identifies AI and graphics tasks in CPU instruction stream; offloads to HNPU or Arc E1080 without driver round-trip"; <100 ns decisions | — |
| V1-16 | Tile sleep/wake | "Powers down entire compute tiles in microseconds. Wakes GPU, NPU, BionzXR tiles on-demand — below OS visibility"; wake from LPNPU predictions | — |
| V1-17 | Unified coherent memory | single coherent address space over ZAM + DDR6; Kache hot / ZAM warm / DDR6 cold; "the HNPU can access the same model weights the CPU prepared without any data movement"; <2 ns coherency | — |
| V1-18 | AFFINITY modes | Balanced "Shared HNPU + LPNPU"; Performance "Full 256 TOPS"; Unleashed "Full 344 TOPS"; Supersaver → Unleashed; Battery / Adapter / Dock contexts | — |
| V1-19 | Druid workload split | "Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5" | — |
| V1-20 | Use cases | LLM 7B–13B "with full context windows"; XeSS; diffusion, frame interpolation, style transfer; transcription and translation | — |
| V1-21 | Lunar Lake comparison | "+112%" vs 120 TOPS; 3× perf/W (~35 vs ~12 TOPS/W) | — (real-world 48 TOPS conflict is a Francis question) |
| V1-22 | Sole Intel IP | badge | — |
| V1-23 | Family configurations | Core 500 "HNPU present in a low-power configuration"; Core Ultra "HNPU up to 256 TOPS"; Xeon "HNPU 256 TOPS"; i500 "HNPU and LPNPU both disabled"; Atom/Atom Ultra no HNPU | — |
| V1-24 | AMX complement (SKU pages only) | "AMX-INT8 / AMX-BF16 matrix acceleration on UHP/DP cores, complementing HNPU and XMX5" | — |
| V1-25 | TME-MK (SKU pages, every family) | memory encryption of weights at rest | — |

## A. The array: "Tile-Array NPU Architecture", scaled as cores

| # | Technology | What it does | Figure | Job | Why |
|---|---|---|---|---|---|
| A1 | **[WITHDRAWN (V1 restored, see V1-AUDIT.md §3)]** **32 HNPU Matrix Cores** (carried) | V1's "independent compute islands" become 32 identical matrix cores, 8 TOPS INT2 each. HWTD wakes as many as the work needs. A family's TOPS are active cores × clock rung | 32 × 8 = 256 TOPS (Xeon 500, top Core Ultra 500); Core 500 = 6 cores | All | V1's island wording, Eventide's "scalability through cores" principle |
| A2 | **Core Partitions** (new) | HWTD splits the 32 cores into isolated partitions that run different jobs at the same time, each with its own scratchpad slice and memory keys | e.g. 4 cores for XeLL edge regen + 12 for XeSS + 16 for an LLM, all live together | All | V1 runs gaming, Copilot+ and LLM on one tile. Without partitions one job would stall another |
| A3 | **Frame Lane** (new) | A partition that HWTD can mark hard real-time: it preempts at core level, within one GEMM tile (microseconds), and never waits behind a background job | XeLL edge regen always gets its cores before scan-out | Gaming | V1's "zero render latency overhead" needs a guarantee, not a best effort |
| A4 | **W4A8 / W2A8 MACs** (carried) | V1's INT4 and INT2 rates run with 4- or 2-bit weights × 8-bit activations, the format real LLMs ship in | 180 / 256 TOPS on real LLM formats | LLM | 4-bit weights keep 98–99% of accuracy; 2-bit post-training keeps ~76% (arXiv 2404.14047) |
| A5 | **[WITHDRAWN (V1 restored, see V1-AUDIT.md §3)]** **Block-scaled FP4 / FP6 / FP8 (MXFP)** (new) | Adds MXFP4 and MXFP6 to V1's 7 modes, with FP8 already there. Shares the FP4 format with Elementalist's XMX5 | MXFP4 at the INT4 rate (180 TOPS); 9 precision modes | LLM, Copilot+ | Open models now ship in MXFP4 (gpt-oss) |
| A6 | **[WITHDRAWN (V1 restored, see V1-AUDIT.md §3)]** **Ternary mode** (new) | Weights of −1/0/+1 run on the INT2 datapath as add/subtract with 8-bit activations | A natively ternary 8B is 1.66 GB: ~500 tok/s with no speculation, ~2,000 with a 16-token tree (model) | LLM | BitNet b1.58 shows ternary models trained from scratch hold quality. Cuts the weight read 2.4× against W4 |
| A7 | **2:4 Sparsity** (carried) | Skips half the MACs and half the weight bytes on 2:4-pruned models | 512 effective INT2 TOPS | LLM | Sparse-Llama-3.1-8B-2of4 keeps 98.4% |
| A8 | **Compute-in-Scratchpad** (new) | Part of the 32 MB scratchpad is built as digital compute-in-memory: weights that live in SRAM are multiplied where they sit, never moved | Proposed 8 MB of the 32 MB; saves the SRAM-read energy on resident models (XeSS, edge regen, Copilot+ vision, Whisper encoder blocks) | Gaming, Copilot+ | d-Matrix Corsair and ISSCC digital CIM macros ship this today |
| A9 | **p-bit Sampler** (new, from Elementalist V2) | Small probabilistic-bit blocks next to the matrix cores for sampling-heavy models | Diffusion and energy-based models, uncertainty estimates | Background | Sent to this tile by the Elementalist V2 "quantum-inspired" pass |
| A10 | **Vmin Ladder** (carried) | The HNPU runs down to 04A's 0.25 V rung | 110 TOPS at 0.93 W (118 TOPS/W); 256 TOPS at 7 W (37 TOPS/W) | All | V1 "~35 TOPS/W" is the top rung; low rungs make the tile a battery engine |
| A11 | **[WITHDRAWN (V1 restored, see V1-AUDIT.md §3)]** **Core 500 HNPU: 6 cores** (new; sizes V1's "HNPU present in a low-power configuration") | The same 04A matrix core, 6 of them, with an 8 MB scratchpad. Clocked from the Vmin ladder like the full tile | ~1.9 mm² (vs 7.1 mm² full tile). 48 TOPS INT2 at 1.3 W (0.45 V); 21 TOPS at 0.17 W (0.25 V); 53 TOPS at 1.8 W (0.50 V). Clears Copilot+'s 40 TOPS on its own. 8B W4A8 on the 1 TB/s port: ~420–680 tok/s | All | V1 gives Core 500 an HNPU with no size; the SKU-page figures are dropped (Francis). Six cores is the smallest count that makes a fanless Core 500 a Copilot+ PC without the LPNPU |

## B. Memory: feeding the cores

| # | Technology | What it does | Figure | Job | Why |
|---|---|---|---|---|---|
| B1 | **ZAM Direct** (carried) | A dedicated, double-buffered HNPU read port into on-package ZAM. Every HNPU family has on-package ZAM (V1 family pages) | 1 TB/s; HWTD trims it to 0.25 TB/s when the work allows | LLM | Decode is a weight-read problem (§2.2) |
| B2 | **[WITHDRAWN (V1 restored, see V1-AUDIT.md §3)]** **Working-set Scratchpad** (carried) | The 32 MB holds what is hot: activations, hot layers, hot KV, the current weight block, resident small models | "7B–13B models run from on-package ZAM, with hot layers and KV in tile SRAM" | All | Fixes V1's 7B–13B-on-die conflict while keeping V1's scratchpad wording |
| B3 | **FP4 Paged KV** (carried) | KV cache in FP4 pages, placed by HWTD between scratchpad, Kache Kore and ZAM | 8B at 4k context: 0.14 GB of KV per stream | LLM | Long context without blowing the read budget |
| B4 | **Kache-pinned Model** (carried) | HWTD pins a small model (3B class) in Kache Kore; evicted first when the GPU needs Kache | Llama 3.2 3B at ~2,500 tok/s | LLM, Copilot+ | V1 hub: Kache Kore is a 4 GB L4 shared by CPU, GPU and NPU |
| B5 | **Expert Streamer** (new) | For mixture-of-experts models: the router's choice for the next layer starts the expert fetch before the current layer ends | gpt-oss-20b (MXFP4, 3.6 B active): 1.9 GB per token, ~440 tok/s with no speculation | LLM | MoE is how big models fit laptops; only active experts cost bandwidth |

## C. LLM decode: more tokens per weight read

| # | Technology | What it does | Figure | Job | Why |
|---|---|---|---|---|---|
| C1 | **Self-speculation Engine** (carried; H3–H5 merged) | EAGLE-3-class draft heads, matched to the shipped quantised model, draft a token tree; the HNPU verifies it in one pass. HWTD sizes the tree from the memory-bound stall counter | Llama 3.1 8B W4A8: **~665–745 tok/s** at the published τ (tree 60); **up to ~1,000** at a 30-token tree (fitted, greedy) | LLM | One weight read, several tokens |
| C2 | **Block Decode** (new) | Native support for diffusion LLMs: the HNPU refines a whole block of tokens in parallel per pass, with HWTD choosing block size and step count | Same read-bound class as C1: ~1,000 tok/s for an 8B dLLM at 32-token blocks, ~4 tokens per step (model) | LLM | Mercury 2 runs at 1,009 tok/s; diffusion LLMs are shipping and need this mode |
| C3 | **Agent Batching** (new) | Several agents or assistant tasks share one weight read per pass; each keeps its own KV | 8B W4A8, 4k context: 4 agents ~800, 8 agents ~1,450, 16 agents ~2,400 tok/s aggregate (model, no speculation) | LLM | Local agents run many threads at once; V1 lists "local AI agents" at Level 2 |
| C4 | **LPNPU Drafting** (carried, partner) | The LPNPU drafts ahead while the HNPU verifies | +9% on C1 | LLM | Uses the always-on tile V1 already has |
| C5 | **Druid Borrow** (carried, partner) | Druid's XMX4E verifies part of the tree at its 0.20 V floor, only when Druid has no 3D work | ~1,200–1,350 tok/s, +4–5% tok/J | LLM | The Druid thread set the "no 3D work only" rule |

## D. Gaming: XeSS 5.0, Xe-MFG 2.0, XeLL Pro+

| # | Technology | What it does | Figure | Job | Why |
|---|---|---|---|---|---|
| D1 | **[WITHDRAWN (V1 restored, see V1-AUDIT.md §3)]** **Band-Raced Upscaling** (new) | The HNPU upscales each horizontal band of the frame as soon as the GPU finishes it, instead of waiting for the whole frame. Pairs with the GPU's band-raced rendering (Druid D19) and scan-order sliced rendering (Elementalist) | 1080p → 4K in ~0.2 ms on the full HNPU (assumed 4 kMAC per input pixel), inside V1's "~0.5–1.2 ms"; with 16 bands the upscale adds ~0.01 ms after the last band | Gaming | Makes V1's "zero render latency overhead" literally true |
| D2 | **Edge Regen Lane** (new) | V1's XeLL Pro+ "HNPU edge-regeneration pass" runs in a 4-core Frame Lane and writes the regenerated border straight to the display tile's late-warp engine | 5% border strip at 4K: ~0.08 ms on 4 cores | Gaming | Edge regen must finish between the input read and scan-out, every frame |
| D3 | **[WITHDRAWN (V1 restored, see V1-AUDIT.md §3)]** **Resident XeSS Model** (carried default, now with A8) | The XeSS 5.0 model lives in the scratchpad (up to 32 MB INT2) and runs in Compute-in-Scratchpad. Anything larger streams from Kache | Zero weight traffic per frame; ~100 MB of frame data per 1080p → 4K frame over FOveros 2.0 | Gaming | Fixes V1's 48 MB vs 32 MB conflict while keeping "on-die SRAM resident" |

## E. Background AI

| # | Technology | What it does | Figure | Job | Why |
|---|---|---|---|---|---|
| E1 | **Hour-in-Seconds Transcription** (new) | Whisper large-v3-turbo class at batch: 30 s chunks run side by side, encoder on INT8, decoder weights streamed once per pass | ~23 ms per 30 s chunk at INT8 (model): an hour of audio in **under 10 s** (model gives ~3 s compute) | Background | V1 "enterprise-grade transcription without cloud round-trips". Live captions stay on the LPNPU (V1 Level 1) |
| E2 | **Instant Image** (new) | One-step and few-step image models at FP8 | 512² one-step (SDXL-Turbo class): ~0.06 s; 1024² four-step (SDXL class): ~0.7 s (model, assumed op counts) | Background | V1 "Background Diffusion & Generative AI" |
| E3 | **Direct Dispatch** (new) | Apps and HWTD submit HNPU jobs through user-mode queues in shared virtual memory: no driver round-trip, no copies | Job launch in microseconds | All | The hub promises AI offload "without driver round-trip"; this is that path for the HNPU |

## F. Operating rules (carried, re-applied to the single tile)

- **AFFINITY HNPU states (V1 restored):** Balanced "Shared HNPU + LPNPU", Performance "Full 256 TOPS", Unleashed "Full 344 TOPS". "No fixed power tiers" is withdrawn.
- **HWTD gates everything** (Francis rule): cores, partitions, port rate, tree size, Druid borrow, Kache pin. AFFINITY is an input to HWTD. 
- **Sensors to HWTD:** per-core utilisation, memory-bound stall counter, per-core temperature, ageing monitors, SRAM upset counters, τ per pass, frame-lane deadline misses (new).
- **Reliability (30-year design life):** 04A margin, idle self-healing while cores are power-cut, ageing monitors to HWTD. No runtime derating, no spare cores.
- **Soft errors:** ECC and scrub on the scratchpad, upset counters to HWTD; DICE latches only in HWTD, regulator and PLL control.
- **Security (zero-cost items):** TME-MK covers weights at rest in ZAM (V1); partitions get separate keys (new, A2); scratchpad contents are gone when a core is power-cut; HWTD sensor data feeds the security tile.

## G. Crazy heights (moonshots, internal; never quoted on a page until they come true)

| # | Moonshot | What it is | Figure (model) | What has to come true |
|---|---|---|---|---|
| G1 | **Model Stack** | A ZAM-class 3D DRAM stack hybrid-bonded directly onto the HNPU, holding the resident model and its KV. It stays inside ZAM's one address space; the HNPU just has the shortest path to it | Llama 3.1 8B W4A8 at **~5,000 tok/s inside V1's 12–14 W turbo** (4-token tree, 16 TB/s, 0.1 pJ/bit): 12.7 W, **2.5 mJ per token**, 4× better than the ~1,000 tok/s self-speculation case. Without speculation ~3,300 tok/s | 3D DRAM at ~3 Gb/mm² over a ~20 mm² footprint (ZAM V2 already plans 3D DRAM layers); 16 TB/s at 0.1 pJ/bit through hybrid bonds; ZAM's "one pool, all chips interleaved" rule must allow one HNPU-near stack (Francis question) |
| G2 | **Ternary 8B** | A natively ternary 8B model on A6 | ~2,000 tok/s at a 16-token tree | A ternary 8B trained from scratch at W4-class quality (BitNet b1.58 is 2B today) |
| G3 | **W2A8 + 2:4** (carried) | INT2 plus sparsity | ~2,000 tok/s | 2-bit quality needs quantisation-aware training |
| G4 | **Model Stack + Ternary** | G1 holding a ternary model | Read drops to ~0.1 ms; the tile becomes compute-bound near its ~7,900 tok/s ceiling (180 TOPS ÷ 16 GOP × 0.7) | G1 and G2 both |

Taalas HC1 reaches ~17,000 tok/s on 8B by casting the model into an 815 mm² chip. G1 reaches a third of that from a 7 mm² tile that can still run any model: the HNPU's version of the same idea.
