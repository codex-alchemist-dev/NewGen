REJECTED pitch (Francis, Dec 18): combined-thread report, superseded by the per-tile V2 report.

# HNPU V2 report (Intel 04A)

Slide deck (all three tiles): https://claude.ai/artifact/YD7mpdg93e5hoz26xcwzj1 (source in ../deck/).

Status: final V2 report, Dec 18 2026. Every V2 item is PROPOSED. Nothing here is Kept or locked until Francis decides. Where a question was not a node decision, I took the best default so the report could be finished; those defaults are listed in §7 and on the morning list in §9. Detail and working are in the round files indexed in §10.

## 1. Identity (V1, verbatim, kept)

- "256 TOPS. On the World's Most Advanced Node."
- "AI Compute · HNPU · Intel 04A"
- "The HNPU is the primary AI compute engine for on-device LLM inference, Copilot+ compliance, real-time upscaling, and heavy background AI workloads."
- "The 32 MB on-die scratchpad SRAM eliminates external memory round-trips for model weight staging and temporary activations..."
- "The Hardware Thread Director coordinates task routing between HNPU and LPNPU, escalating background AI workloads upward only when power budget and thermal headroom permit sustained execution."

V2 keeps all of this. The HNPU stays Eventide's AI owner. V2 adds the memory path, the speculation engine and the efficiency curve that turn the 256 TOPS into real tokens per second.

## 2. V2 in one paragraph

The V2 HNPU is 32 identical matrix cores (8 TOPS each, 256 TOPS INT2) that HWTD gates one by one. Weights stream from on-package ZAM over a dedicated 1 TB/s port. Hot layers and the hot KV stay in the 32 MB scratchpad. Long-context KV spills to Kache Kore. A built-in self-speculation engine drafts with EAGLE-3-class heads trained on the shipped model, and verifies a tree whose size HWTD matches to the memory read each pass. The result is **Llama 3.1 8B at up to 1,000 tokens per second** at V1's 7 W class power, about 10 mJ per token. On X9 the HNPU also shards 70B-class models into ZAM's In-Stack Decode engines, at about 2,100 tok/s.

## 3. Spec sheet

| Item | V1 | V2 (proposed) |
|---|---|---|
| Node, area | Intel 04A; area not stated | 04A; 7.1 mm² (X9 floorplan model), ~7.5–7.7 mm² with the LLM engine |
| Cores | "distributed tile-array" | **32 matrix cores × 8 TOPS (INT2)**, gated per core by HWTD |
| Peak | 256 INT2, 180 INT4, 120 INT8, 96 FP8, 48 BF16, 48 FP16, ~12 FP32 | Same table. INT4/INT2 read as **W4A8/W2A8**. **512 effective INT2 TOPS** on 2:4-sparse models |
| Power | ~6–8 W sustained, ~12–14 W turbo | Same. V/f curve: 256 TOPS / 7 W at 0.45 V; 282 / 9.5 W at 0.5 V; **110 TOPS / 0.93 W at 0.25 V (118 TOPS/W)** |
| Efficiency | "~35 TOPS/W" | 37 TOPS/W at 0.45 V up to 118 TOPS/W at the 0.25 V rung |
| Scratchpad | 32 MB | 32 MB working set: activations, hot layers, hot KV, current weight block (double-buffered) |
| Weight path | not stated | **ZAM Direct port, 1 TB/s** (0.25 TB/s when HWTD trims for battery); 4 TB/s proposed on X9 |
| KV cache | not stated | FP4 paged KV; long-context pages spill to Kache Kore |
| 8B decode | not stated | **Up to 1,000 tok/s** (W4A8, self-speculation), ~90–100 tok/J |
| 8B first token, 4k prompt | not stated | 0.57 s (W4A8); 0.24 s with W2A8 + 2:4 |
| 70B | "7B–13B ... full context" | X9: ~2,100 tok/s via ZAM In-Stack Decode (TME-MK on); HNPU prefill and sharding |
| Copilot+ | "256 TOPS = 6.4× minimum 40 TOPS requirement" | Kept |
| Against Lunar Lake | "+112%" vs 120 TOPS | NPU 4 is 48 TOPS: **5.3×** (120 is the platform figure) |

Per-family HNPU sizes are V1 SKU-page figures and are unchanged: Core 500 16–36, U3 62–89, U5 104–148, U7 135–192, U9 166–237, X7/X9 224–256 TOPS INT2. Core i500, Atom, Atom Ultra and Pro have no HNPU.

## 4. Technologies (all PROPOSED, product voice)

| # | Technology | What it does | Figure |
|---|---|---|---|
| H1 | **ZAM Direct** | A dedicated, double-buffered HNPU read port into on-package ZAM | 1 TB/s; 2.4% of X9's 42 TB/s |
| H2 | **Working-set scratchpad** | The 32 MB holds what is hot; weights stream past it | "7B–13B models run from on-package ZAM, with hot layers and KV in tile SRAM" |
| H3 | **Self-speculation engine** | EAGLE-3-class draft heads plus tree verify, in hardware | 8B: ~250 → up to 1,000 tok/s on the same port |
| H4 | **Matched draft heads** | Heads trained on the shipped quantised model, on their own rollouts | Recovers 50–67% of quantisation's acceptance loss (estimate) |
| H5 | **HWTD-matched tree** | HWTD sizes the verify tree each pass from the memory-bound stall counter | 60 → 30 tokens on the full HNPU: 665–745 → 1,028–1,149 tok/s |
| H6 | **2:4 structured sparsity** | Skips half the MACs on 2:4-pruned weights | 512 effective INT2 TOPS; W4A8 2:4 8B at ~1,500–1,700 tok/s (stretch) |
| H7 | **Mixed-precision W4A8 / W2A8 MACs** | 4- or 2-bit weights × 8-bit activations | Runs V1's 180 / 256 TOPS rates on real LLM formats |
| H8 | **FP4 paged KV** | Shared format with XMX5; pages placed by HWTD | 8B at 128k: ~250 tok/s with KV in Kache against ~120 from ZAM alone |
| H9 | **Kache-pinned model** | An HWTD-pinned 1.6 GB slice holds a 3B model | Llama 3.2 3B at ~2,500 tok/s; evicted first when the GPU needs Kache |
| H10 | **Vmin ladder** | The HNPU runs down to 04A's 0.25 V rung | 110 TOPS at 0.93 W, 118 TOPS/W |
| H11 | **32 gated cores** | "Scalability through cores": HWTD wakes as many as the work needs | 8 TOPS per core |
| H12 | **In-Stack Decode partner** | The HNPU shards the model; ZAM base-die lanes decode | 70B on X9 at ~2,100 rated, ~3,540 stretch, ceiling ~11,400 (ZAM round 11) |
| H13 | **LPNPU drafting** (with the LPNPU) | The LPNPU drafts ahead while the HNPU verifies | +9% (1,117–1,249 tok/s) |
| H14 | **Druid borrow** (with Druid) | Druid's XMX4E verifies part of the tree at its 0.20 V floor, only when it has no 3D work | ~1,200–1,350 tok/s, +4–5% tok/J |

## 5. LLM performance

### 5.1 The headline and the family ladder

**"Llama 3.1 8B at up to 1,000 tokens per second."** This is the full 256-TOPS HNPU with W4A8, the 1 TB/s port and a 30-token tree.
- Acceptance: τ ≈ 4.5–5.0 accepted tokens per verify (equivalent α ≈ 0.81–0.85), from EAGLE-3's measured τ 6.23 at 60 tokens.
- Bytes: 4.04 GB per verify pass, or 0.80–0.90 GB per output token.

| HNPU (INT2 TOPS) | 8B tok/s, 1 TB/s port | 0.25 TB/s port |
|---|---|---|
| Core 500, 16–36 | ~260–510 | ~180–230 |
| U3, 62–89 | ~660–730 | ~270–290 |
| U5, 104–148 | ~790–870 | ~305–320 |
| U7, 135–192 | ~870–960 | ~320 |
| U9, 166–237 | ~920–1,000 | ~320 |
| X7/X9, 224–256 | ~970–1,030 | ~320 |

### 5.2 Other lines

| Line | Figure | Status |
|---|---|---|
| With LPNPU drafting | ~1,100–1,250 tok/s | proposed |
| With Druid borrow (floor) | ~1,200–1,350 tok/s, 96–108 tok/J | proposed |
| Stretch: W4A8 2:4 | ~1,500–1,700 tok/s | internal (Sparse-Llama-3.1-8B-2of4 recovers 98.4%) |
| Moonshot: W2A8 + 2:4 | ~2,000 tok/s | internal. Post-training 2-bit Llama 3 8B keeps 76% of commonsense accuracy at best (arXiv 2404.14047) |
| 8B first token, 4k prompt | 0.57 s (W4A8) | proposed |
| 8B at 32k | holds ~1,030–1,150 with KV from Kache | proposed |
| 3B from Kache | ~2,500 tok/s | proposed |
| 70B on X9 | ~2,100 rated / ~3,540 stretch / ~11,400 ceiling | ZAM thread figures, TME-MK on |

70B and 8B are never compared as one engine. The 70B figure is X9's In-Stack Decode at about 290 W of ZAM power and about 138 mJ per token. The 8B headline is the HNPU at about 11.6 W and about 10 mJ per token, about 13× more efficient per token.

### 5.3 Energy

| Case | mJ per token | tok/J |
|---|---|---|
| 8B headline, ZAM rated 0.57 pJ/bit | 9.7–10.9 | 92–103 |
| Same at ZAM decided 1.2 pJ/bit | ~15 | ~65 |
| 8B with Druid borrow at floor | 9.3–10.4 | 96–108 |
| 70B In-Stack Decode, rated | ~138 | ~7 |

## 6. Operating rules (project rules applied to the HNPU)

- **HWTD gates everything.** HWTD wakes cores, picks the port rate and the tree size, borrows Druid and evicts the Kache pin. Nothing is gated by a fixed power tier. AFFINITY is an input to HWTD.
- **Sensors to HWTD:** per-core utilisation, the memory-bound stall counter, per-core temperature, ageing monitors, SRAM upset counters, and acceptance (τ) per pass.
- **Reliability (30-year design life):** 04A margin, idle self-healing while cores are power-cut, ageing monitors reporting to HWTD. No runtime derating and no spare cores (Francis's rule).
- **Soft errors:** ECC and scrub on the 32 MB scratchpad, with upset counters to HWTD. DICE latches only in HWTD, regulator and PLL control.
- **Temperature:** 105 °C self-heating Tj cap held by HWTD. The tile works across −55 to 125 °C ambient.
- **Security (zero-cost items only):**
  - Weights at rest in ZAM are covered by V1's TME-MK. In-Stack Decode decrypts inside the base die.
  - The scratchpad's contents are gone when a core is power-cut.
  - HWTD sensor data feeds the security tile.
  - Per-island regulators mask the power signature.

## 7. V1 conflicts and the defaults taken (proposed)

| V1 conflict | Default |
|---|---|
| XeSS model "~32–48 MB" vs a 32 MB scratchpad | The model is up to 32 MB INT2 and resident. Anything larger streams from Kache |
| "7B–13B with full context windows" on-die | "Run from on-package ZAM, hot layers and KV in tile SRAM" (coordinator wording) |
| INT2 "4× INT4" (body) vs 256/180 (table) | The table wins: 1.42× |
| FP16 64 (headline) vs 48 (table) | 48 |
| "XMX5" used for HNPU units | XMX5 stays Elementalist's. The HNPU's units are "HNPU matrix cores" |
| Lunar Lake "120 TOPS" | NPU 4 = 48 TOPS; 5.3× |
| Escalation "~6–12 W" vs spec "~6–8 W" | 6–8 W sustained, 12–14 W turbo |
| Floorplan books 20 W | V1's 12–14 W turbo. 20 W is headroom only |
| Activation width not stated | INT4/INT2 rates read as W4A8/W2A8 |

## 8. What has to come true

1. τ at a 30-token tree is at least 4.4 at W4A8 on Llama 3.1 8B. Not measured; fitted from EAGLE-2 70B tree data.
2. The ZAM Direct port reaches 1 TB/s per HNPU. The ZAM thread confirms 1 TB/s fits its QoS class 2.
3. Matched EAGLE-3 heads are trained per shipped model.
4. Mixed-precision W4A8/W2A8 MACs fit in the 04A core at V1's rates (narrow-weight multipliers are cheaper than INT8 × INT8).
5. For the borrow: a Druid fabric receive of at least 1 TB/s and a one-GEMM handback (15–25 µs).
6. For 70B: the ZAM thread's In-Stack Decode conditions (its rounds 3, 6 and 11).

## 9. Morning list for Francis (none blocks work)

1. The 8B headline "up to 1,000 tok/s" (W4A8, full HNPU). The family ladder is §5.1.
2. W4A8/W2A8 as the reading of V1's INT4/INT2 rates.
3. The V1-vs-V1 fixes in §7: INT2 1.42×, FP16 48, XMX5 name, Lunar Lake 5.3×, XeSS model size.
4. Whether the Druid borrow (H14) is allowed at all, at its floor, with no 3D work.
5. The HNPU at 20 W in the floorplan's 2 kW case, against V1's 12–14 W.

## 10. Source files

`README.md` (round 1, V1 framing), `ROUND2.md` (ZAM Direct, KV, Kache pin, sparsity, Vmin, cores), `ROUND3.md` + `ROUND3-REVIEW.md` (energy, clocks, pinning, LPNPU draft), `ROUND4-SPECULATION.md`, `ROUND5-QUANT-ACCEPTANCE.md`, `ROUND6-MATCHED-DRAFT.md`, `ROUND7-70B-TTFT.md` (W4A8 correction, TTFT, area), `ROUND8-Z4-RECONCILE.md`, `ROUND11-W4A8-PAST-1000.md`, `ROUND12-REVIEW.md`, and the shared summary `../NPU-V2-SUMMARY.md`.
