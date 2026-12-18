> **REJECTED (Francis, Dec 18 2026):** every proposal in this file is rejected for now, pending the verbatim V1 audit in `V1-AUDIT.md`. Nothing here is decided.

# HNPU V2 report (per-tile thread, Intel 04A)

Status: Dec 18 2026. **Every V2 item is PROPOSED.** Nothing is kept or locked until Francis decides. This is the HNPU's own V2, done as a single-tile thread. The earlier combined NPU report (`../REPORT.md`) is a rejected pitch and is used only as material; everything taken from it was re-checked (`02-RESEARCH.md` §2.3).

Files: `01-V1-FRAMING.md` (V1 verbatim) · `02-RESEARCH.md` (precedent, sources) · `03-TECHNOLOGIES.md` (roster) · `tools/hnpu_v2_model.py` + `tools/model_out.json` (every figure) · deck source `deck/`.

## 1. What V1 says the HNPU does

V1: "The HNPU is the primary AI compute engine for on-device LLM inference, Copilot+ compliance, real-time upscaling, and heavy background AI workloads." Headlines and taglines for V2 are Francis's to set; this report proposes none.

This V2 covers all four jobs. It adds the detail V1 left out: how the cores are organised, where the weights come from, how one weight read turns into many tokens, how the gaming passes meet their deadlines, and how small the tile can go on Core 500.

## 2. V2 in one paragraph

The V2 HNPU is 32 identical 04A matrix cores that HWTD wakes, partitions and clocks one by one. Several jobs share the tile at once: a hard real-time Frame Lane for XeLL Pro+ edge regeneration, the resident XeSS 5.0 model computing inside the scratchpad, and an LLM streaming its weights from on-package ZAM through a 1 TB/s port. For language models the tile turns each weight read into many tokens, three ways: self-speculation, block decoding for diffusion LLMs, and batching agents. Llama 3.1 8B runs at 665–745 tokens per second at published acceptance, at V1's 7 W class power; about 1,000 is a fitted-tree stretch. Core 500 gets the same core, six of them.

## 3. Spec sheet

| Item | V1 | V2 (proposed) |
|---|---|---|
| Node, area | Intel 04A | 04A; 7.1 mm² (X9 floorplan model). Core 500: ~1.9 mm² |
| Tiles | "distributed tile-array", "independent compute island" | V1 restored: tile-array of independent compute islands; Core 500 "HNPU present in a low-power configuration" (no size) |
| Partitions | — | Core Partitions + Frame Lane (hard real-time) |
| Peak | 256 INT2 / 180 INT4 / 120 INT8 / 96 FP8 / 48 BF16 / 48 FP16 (spec table "64 TOPS (FP16)") / ~12 FP32 | V1 restored, both FP16 figures as V1 states them; INT2 "4× the effective throughput of INT4" kept as V1 words it |
| Precision modes | 7 | V1 restored: 7 (MXFP4/6 and ternary withdrawn) |
| Power | ~6–8 W sustained, ~12–14 W turbo | Same. Vmin ladder: 110 TOPS at 0.93 W (0.25 V) to 282 TOPS at 9.5 W (0.50 V) |
| Scratchpad | 32 MB | 32 MB working set; 8 MB of it Compute-in-Scratchpad |
| Weight path | not stated | ZAM Direct 1 TB/s (HWTD can trim to 0.25 TB/s) |
| 8B decode | "real-time token generation for 7B–13B" | **665–745 tok/s** (published τ); stretch ~1,000 (fitted 30-token tree, greedy) |
| Agents | "local AI agents" | 16 agents ~2,400 tok/s aggregate (8B, 4k context) |
| XeSS 5.0 | "~0.5–1.2 ms per frame" | V1 restored: ~0.5–1.2 ms per frame; model ~32–48 MB, "under 64 MB, fitting entirely in tile SRAM for zero-copy execution" |
| XeLL Pro+ edge regen | "HNPU AI border inpainting" | ~0.08 ms on a 4-core Frame Lane, straight to the display tile |
| Transcription | "enterprise-grade" | An hour of audio in under 10 s (Whisper large-v3-turbo class) |
| Image | "Image generation" | 512² one-step ~0.06 s; 1024² four-step ~0.7 s |
| Against Lunar Lake | "+112%" vs 120 TOPS | V1 restored: "+112%" vs Lunar Lake 120 TOPS; 3× perf/W |

## 4. Decisions taken in this pass and why (all proposed)

| Decision | Why |
|---|---|
| WITHDRAWN (V1 restored, see V1-AUDIT.md §3): Keep 32 cores × 8 TOPS (from earlier work) | Matches V1's island wording and the "scalability through cores" principle; a family's TOPS is cores × clock |
| WITHDRAWN (V1 restored, see V1-AUDIT.md §3): Size Core 500 as 6 cores + 8 MB (new) | V1's family page says "low-power configuration" with no size, and the SKU-page figures are dropped (Francis). Six cores (48 TOPS, 1.3 W, ~1.9 mm²) is the smallest count that clears Copilot+'s 40 TOPS alone |
| Add Core Partitions + Frame Lane (new) | V1 has gaming, Copilot+ and LLMs on one tile. XeLL edge regen has a per-frame deadline that a shared queue cannot promise |
| Add Band-Raced Upscaling and Edge Regen Lane (new) | Turns V1's "zero render latency overhead" and "≤ native w/ 4× MFG" into a mechanism. Pairs with the GPU threads' band-raced and scan-order rendering |
| Add Block Decode and Agent Batching (new) | Research shows the HNPU's limit is the weight read (§2.2). Speculation was the only lever before; diffusion LLMs and multi-agent use are two more |
| WITHDRAWN (V1 restored, see V1-AUDIT.md §3): Add MXFP4/6 and ternary (new) | Real open models ship in MXFP4 (gpt-oss) and ternary (BitNet). Fewer bytes per weight is the cheapest speed-up |
| Add Compute-in-Scratchpad (new) | Resident models (XeSS, edge regen, Copilot+) never need their weights moved |
| 8B figure carried as a range (changed from earlier work) | Published τ gives 665–745; "up to 1,000" rests on a fitted tree ratio and greedy decoding. Both are stated; 780-class figures stop being "retired" |
| Moonshot Model Stack (new) | The Taalas lesson: put the weights next to the MACs. ~5,000 tok/s 8B inside V1 turbo, still any model |

## 5. V1 restored (coordinator, Dec 18, after the V1 audit)

The earlier defaults here overrode V1 and are withdrawn. V1 stands on each:

| # | V1 restored | Source |
|---|---|---|
| C1 | "Eventide HNPU vs Lunar Lake 120 TOPS: +112% uplift"; "~35 TOPS/W vs Lunar Lake ~12 TOPS/W" | HNPU page |
| C2 | "5th-gen AI upscaler powered by HNPU XMX5"; "Acceleration: HNPU XMX5 units" | Hub XeSS 5.0 card |
| C3 | "the HNPU achieves 4× the effective throughput of INT4 at the same silicon area" | HNPU page |
| C4 | "64 TOPS (FP16)" (spec table) and "FP16 48T" (precision table), both as V1 states them | HNPU page |
| C5 | Xe-MFG 2.0 "AI engine: HNPU + Xe5 XMX5" (clashes with a Francis pick; see §5a) | Hub |
| C6 | "Level 3: GPU XMX5 … Unrestricted power envelope; driven by OS scheduling." | HNPU page |
| C7 | "Host Copilot+, private AI assistants, and local language models directly on silicon. 256 TOPS enables real-time token generation for 7B–13B parameter models with full context windows." | HNPU page |
| C8 | "distributed tile-array architecture"; "Each tile operates as an independent compute island" | HNPU page |
| C9 | Model Footprint "~32–48 MB (INT2 quantized, on-die SRAM resident)"; "model size stays under 64 MB, fitting entirely in tile SRAM for zero-copy execution" | HNPU page |
| C10 | "7 Precision Modes" | HNPU page |
| C11 | Core 500 "HNPU present in a low-power configuration" (no size given) | Core500 family page |
| C12 | Balanced "Shared HNPU + LPNPU"; Performance "Full 256 TOPS"; Unleashed "Full 344 TOPS" | Hub AFFINITY table |
| C13 | Frame Rate Impact "~0.5–1.2 ms per frame (independent of GPU load)" | HNPU page |
| C14 | Core i500 "No NPU — HNPU and LPNPU both disabled" | CoreI500 family page |

Kept from V1 as V1 states it: Escalation "~6–12 W sustained" (Level 2) alongside "~6–8 W sustained; ~12–14 W turbo" (spec table).

### 5a. V1 clashes with Francis's own picks (for Francis; no recommendation)

| Francis pick | V1 quote |
|---|---|
| 04A Vmin ladder, 0.25 V headline floor (04A V2, Dec 16, `nodes/04A/DECISIONS-LOG.md`) | Hub 04A card: "Voltage scaling: 0.35V min operating; sub-threshold Vt control ±2mV" |
| Elementalist V2 (locked Dec 17): "XMX5 inference runs on the rendering GPU" for frame generation (`gpu/architecture/elementalist/api-feature-audit.md`) | Hub Xe-MFG 2.0: "AI engine: HNPU + Xe5 XMX5"; hub AI Rendering: "Powered by HNPU + Xe5" |
| Family pages win over SKU pages (Dec 18) | SKU pages: "XeSS 3 (XMX5-accelerated)" vs hub/HNPU page "XeSS 5.0" on the HNPU (family/hub wording used) |

## 6. What has to come true

1. τ at a 30-token tree ≥ 4.4 at W4A8 on Llama 3.1 8B (for the "up to 1,000" figure). Not measured; fitted from EAGLE-2 70B data. Below that, the figure is the published-τ 665–745.
2. ZAM Direct reaches 1 TB/s per HNPU (ZAM thread confirmed it fits its QoS class).
3. Matched draft heads are trained per shipped model.
4. XeSS 5.0's cost is near the assumed 4 kMAC per input pixel (XeSS op counts are not public). At 4× that, it is still ~0.8 ms, inside V1's window.
5. Partition preemption within one GEMM tile (microseconds).
6. Digital CIM at 04A for 8 MB of the scratchpad, at a cost that fits the 7.1 mm².
7. Moonshots: see `03-TECHNOLOGIES.md` §G.

## 7. Questions for Francis (none blocks work; defaults are in place)

1. 8B figure: the fitted "up to ~1,000 tok/s" (greedy) or the published-τ "~700 tok/s"?
2. WITHDRAWN (V1 restored, see V1-AUDIT.md §3): Core 500 stays V1's unsized "low-power configuration".
3. WITHDRAWN (V1 restored, see V1-AUDIT.md §3); V1/Francis-pick clash listed in §5a.
4. Model Stack moonshot: may one ZAM-class stack sit on the HNPU, inside ZAM's one pool?
5. WITHDRAWN (V1 restored, see V1-AUDIT.md §3): V1 restored in §5.
6. Druid borrow: allowed at its floor with no 3D work?

## 8. Not done here

No page plans, no family or SKU-page edits, no SKU-page figures (family pages win, Francis Dec 18), no Umbra/Penumbra. No node changes (04A is locked; everything here uses its existing rungs).
