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
| Cores | "distributed tile-array", "independent compute island" | 32 matrix cores × 8 TOPS INT2; Core 500: 6 cores (48 TOPS) |
| Partitions | — | Core Partitions + Frame Lane (hard real-time) |
| Peak | 256 INT2 / 180 INT4 / 120 INT8 / 96 FP8 / 48 BF16 / 48 FP16 / ~12 FP32 | Same table, plus MXFP4 (180) and MXFP6; ternary on the INT2 path; 512 effective INT2 on 2:4 models |
| Precision modes | 7 | 9 (+ MXFP4, MXFP6), ternary as an INT2 sub-mode |
| Power | ~6–8 W sustained, ~12–14 W turbo | Same. Vmin ladder: 110 TOPS at 0.93 W (0.25 V) to 282 TOPS at 9.5 W (0.50 V) |
| Scratchpad | 32 MB | 32 MB working set; 8 MB of it Compute-in-Scratchpad |
| Weight path | not stated | ZAM Direct 1 TB/s (HWTD can trim to 0.25 TB/s) |
| 8B decode | "real-time token generation for 7B–13B" | **665–745 tok/s** (published τ); stretch ~1,000 (fitted 30-token tree, greedy) |
| Agents | "local AI agents" | 16 agents ~2,400 tok/s aggregate (8B, 4k context) |
| XeSS 5.0 | "~0.5–1.2 ms per frame" | Band-Raced: ~0.2 ms compute for 1080p → 4K, ~0.01 ms after the last band |
| XeLL Pro+ edge regen | "HNPU AI border inpainting" | ~0.08 ms on a 4-core Frame Lane, straight to the display tile |
| Transcription | "enterprise-grade" | An hour of audio in under 10 s (Whisper large-v3-turbo class) |
| Image | "Image generation" | 512² one-step ~0.06 s; 1024² four-step ~0.7 s |
| Against Lunar Lake | "+112%" vs 120 TOPS | NPU 4 is 48 TOPS: 5.3× |

## 4. Decisions taken in this pass and why (all proposed)

| Decision | Why |
|---|---|
| Keep 32 cores × 8 TOPS (from earlier work) | Matches V1's island wording and the "scalability through cores" principle; a family's TOPS is cores × clock |
| Size Core 500 as 6 cores + 8 MB (new) | V1's family page says "low-power configuration" with no size, and the SKU-page figures are dropped (Francis). Six cores (48 TOPS, 1.3 W, ~1.9 mm²) is the smallest count that clears Copilot+'s 40 TOPS alone |
| Add Core Partitions + Frame Lane (new) | V1 has gaming, Copilot+ and LLMs on one tile. XeLL edge regen has a per-frame deadline that a shared queue cannot promise |
| Add Band-Raced Upscaling and Edge Regen Lane (new) | Turns V1's "zero render latency overhead" and "≤ native w/ 4× MFG" into a mechanism. Pairs with the GPU threads' band-raced and scan-order rendering |
| Add Block Decode and Agent Batching (new) | Research shows the HNPU's limit is the weight read (§2.2). Speculation was the only lever before; diffusion LLMs and multi-agent use are two more |
| Add MXFP4/6 and ternary (new) | Real open models ship in MXFP4 (gpt-oss) and ternary (BitNet). Fewer bytes per weight is the cheapest speed-up |
| Add Compute-in-Scratchpad (new) | Resident models (XeSS, edge regen, Copilot+) never need their weights moved |
| 8B figure carried as a range (changed from earlier work) | Published τ gives 665–745; "up to 1,000" rests on a fitted tree ratio and greedy decoding. Both are stated; 780-class figures stop being "retired" |
| Moonshot Model Stack (new) | The Taalas lesson: put the weights next to the MACs. ~5,000 tok/s 8B inside V1 turbo, still any model |

## 5. V1 conflicts and the defaults taken (proposed)

| V1 conflict | Default |
|---|---|
| XeSS model "~32–48 MB" vs a 32 MB scratchpad | Up to 32 MB INT2 and resident; anything larger streams from Kache |
| "7B–13B ... full context" on silicon | "7B–13B models run from on-package ZAM, with hot layers and KV in tile SRAM" |
| INT2 "4× INT4" vs 256/180 | Table wins: 1.42× |
| FP16 64 vs 48 | 48 |
| "HNPU XMX5 units" | XMX5 stays Elementalist's; the HNPU has "HNPU matrix cores" |
| Lunar Lake "120 TOPS" | NPU 4 = 48 TOPS; 5.3× |
| Escalation "~6–12 W" vs "~6–8 W" | 6–8 W sustained, 12–14 W turbo |
| SKU pages "XeSS 3 (XMX5-accelerated)" vs hub "XeSS 5.0" on the HNPU (new) | XeSS 5.0 (family/hub pages win over generated SKU pages, Francis); the HNPU runs the upscaler, XMX5 runs frame generation (Elementalist V2 kept frame-gen inference on the rendering GPU) |
| Level 3 "driven by OS scheduling" vs HWTD "without driver round-trip" (new) | HWTD routes all three levels; the OS sets intent through AFFINITY |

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
2. Core 500 HNPU = 6 cores, 8 MB, ~1.9 mm², 48 TOPS at 1.3 W, so it is a Copilot+ part on its own. Or smaller, with Copilot+ counted with the LPNPU?
3. XeSS 5.0 split: upscaler on the HNPU (V1), frame generation on XMX5 (Elementalist V2)?
4. Model Stack moonshot: may one ZAM-class stack sit on the HNPU, inside ZAM's one pool?
5. Carried V1-vs-V1 fixes in §5 (INT2 1.42×, FP16 48, XMX5 name, Lunar Lake 5.3×, XeSS model size).
6. Druid borrow: allowed at its floor with no 3D work?

## 8. Not done here

No page plans, no family or SKU-page edits, no SKU-page figures (family pages win, Francis Dec 18), no Umbra/Penumbra. No node changes (04A is locked; everything here uses its existing rungs).
