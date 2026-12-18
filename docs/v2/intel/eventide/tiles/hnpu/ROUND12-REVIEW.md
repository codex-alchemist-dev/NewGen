# NPU round 12: answers to the final review challenges

Status: PROPOSED, docs only. These answer the coordinator's review of Dec 18. Every choice below is the default I took so the work could finish without waiting. None of them is a node decision. Francis can overrule any of them on the morning list. Script: inline (`r12.py`), using the same model as rounds 4–11.

## 1. One 8B headline

**Headline: "Llama 3.1 8B at up to 1,000 tokens per second."**
- Basis: the full 256-TOPS HNPU (X7, X9 and the top U9), W4A8, the 1 TB/s ZAM port, EAGLE-3-class self-speculation, and an HWTD-matched 30-token tree. The model gives 1,028–1,149 tok/s, and "up to 1,000" sits under the low end.
- Every other figure becomes a supporting line or is retired:

| Figure | What it was | Status now |
|---|---|---|
| 665–745 tok/s | 60-token tree on the full HNPU (round 7) | **Retired as a headline.** Its tree was too large. It reappears only as the U3-class family figure (table below) |
| 780 tok/s | Rounds 4–6, with W4A16 acceptance on INT4 rates | **Retired.** W4A16 runs at the FP16 rate (round 7 §0) |
| 1,000–1,150 tok/s | Round 11 route A | **The headline**, quoted as "up to 1,000" |
| 1,500–1,700 tok/s | W4A8 2:4 (round 11 F) | Internal stretch only. Not quoted on pages until a 2:4 model ships |
| ~2,000 tok/s | INT2 + 2:4 (round 6) | Internal moonshot only. Not quoted (see §3 for INT2's accuracy cost) |

8B tok/s by HNPU size, all on the V1 SKU-page TOPS. These are family figures and change no SKU page.

| HNPU (V1 SKU-page INT2 TOPS) | W4A8 TOPS | ZAM port 1 TB/s (plugged in) | 0.25 TB/s (battery port, round 2) |
|---|---|---|---|
| Core 500, 16–36 | 11–25 | ~260–510 | ~180–230 |
| Core Ultra U3, 62–89 | 44–63 | ~660–730 | ~270–290 |
| U5, 104–148 | 73–104 | ~790–870 | ~305–320 |
| U7, 135–192 | 95–135 | ~870–960 | ~320 |
| U9, 166–237 | 117–167 | ~920–1,000 | ~320 |
| Xeon X7/X9, 224–256 | 158–180 | **~970–1,030** | ~320 |

- On battery the 0.25 TB/s port is the limit on every family from U5 up, at about 320 tok/s. HWTD chooses the port from the workload; there is no fixed tier.
- On small HNPUs, HWTD picks trees of 4–12 tokens. τ for trees that small comes from extrapolating the fit, so it is the least certain number in this table.

## 2. Why 70B at 2,100 tok/s "beats" 8B at 1,000

They are different engines at different power, so the comparison is not like for like:

| | 8B headline | 70B headline |
|---|---|---|
| Engine | HNPU tile, with weights streamed from ZAM | ZAM In-Stack Decode (GEMV lanes in the ZAM base dies), HNPU orchestrates |
| Parts | every HNPU family | X9 only (8 stacks) |
| Bandwidth used | 1 TB/s port | ~74 TB/s inside the stacks |
| Power | ~11.6 W (HNPU 7 W + ZAM reads 4.6 W) | ~290 W of ZAM stack power |
| Bytes per output token | 4.04 GB ÷ τ 4.5–5.0 = **0.80–0.90 GB** | 35.3 GB (no speculation) |
| Energy per token | **~10–11 mJ (~90–100 tok/J)** | **~138 mJ (~7 tok/J)** |

- The 70B line is faster because X9 spends about 25× the power on it, and its bandwidth comes from inside the memory.
- Per joule, the 8B headline is about **13× more efficient**.
- The same In-Stack Decode would run 8B on X9 at about **18,000 tok/s** (74 TB/s ÷ 4.04 GB), at about 16 mJ per token. That is an X9 figure, not the HNPU's.
- Rule for pages: 70B is quoted as an X9 In-Stack Decode figure, and 8B is quoted as the HNPU's own figure. The two are never put side by side as if they were one engine.

## 3. Acceptance, bytes per token and INT2's accuracy cost

**Acceptance.**
- Measured anchor: EAGLE-3 on Llama 3.1 8B, τ = 6.23 accepted tokens per verify on MT-bench, 60-token tree (arXiv 2503.01840). An equivalent chain acceptance of α ≈ 0.90 per token (depth 8) reproduces that τ.
- At a 30-token tree with the 5–15% W4A8 loss: **τ ≈ 4.5–5.0, equivalent α ≈ 0.81–0.85.**
- Must come true: τ(30) ≥ 4.4 at W4A8. It is not measured on 8B; the fit comes from the EAGLE-2 70B tree data (2505.22179).

**Bytes per token against bandwidth.**
- Each verify pass reads all 4.04 GB of W4A8 weights once. At a 1 TB/s port that is 4.04 ms, and each pass emits τ tokens, so **0.80–0.90 GB per output token**.
- 1,028 tok/s × 0.90 GB ≈ 0.93 TB/s of "dense-equivalent" demand, served from a 1 TB/s port because of speculation. Without speculation the same port gives about 250 tok/s.
- KV at a 4k context (FP4) adds about 0.13 GB per pass, about 3%. At 32k and above it is read from Kache in parallel (round 11 §2E).

**INT2's accuracy cost (real data, why INT2 is only the moonshot).**
- Source: Huang et al., "How Good Are Low-bit Quantized LLaMA3 Models?" (arXiv 2404.14047), Table 1, Llama 3 8B, WikiText2 perplexity and the commonsense average.

| Weights | Method | WikiText2 PPL | Commonsense avg |
|---|---|---|---|
| FP16 | — | 6.1 | 68.6 |
| 4-bit, g128 | GPTQ | 6.5 | 67.3 (98%) |
| 4-bit, g128 | AWQ | 6.6 | 68.2 (99%) |
| 2-bit, g128 | GPTQ | 210 | 36.2 (collapse) |
| 2-bit, g128 | DB-LLM (best 2-bit in the study) | 13.6 | 51.8 (**76%**) |

- 4-bit keeps about 98–99% of accuracy. Post-training 2-bit loses about a quarter even with the best method in that study.
- So INT2 stays a moonshot until quantisation-aware 2-bit training closes the gap. The stretch is W4A8 2:4: Sparse-Llama-3.1-8B-2of4 recovers 98.4% (OpenLLM v1).

## 4. LPNPU: what stays retained at 22 µW, and what a reload costs

Retained at the ~22 µW floor (`lpnpu/SENTINEL.md` §2):
- The always-on wake domain: event latch, 32 kHz timer, HWTD event inputs. 20 µW, assumed.
- **0.5 MB of Sentinel SRAM** at 0.2 V: the Sentinel's models (presence, heartbeat, HWTD prediction table seed) and its state. 0.2 µW at 25 °C, 19 µW at 85 °C.
- The heartbeat (10 Hz × 10 µs) and SONAR compute: 0.6 µW.
- Gated logic leakage: about 1 µW.
- Not retained: the four main cores' **7.5 MB**. State that must survive a full power-down goes to Vault Ferro non-volatile flops (06E roster).

Reload of the 7.5 MB, at the 0.5 TB/s LPNPU port (round 11 ruling):

| Source | Energy | Time |
|---|---|---|
| Kache, 0.4 pJ/bit | ~24 µJ | ~15 µs |
| ZAM, 0.57 pJ/bit (rated) | ~34 µJ | ~15 µs |
| ZAM, 1.2 pJ/bit (decided) | ~72 µJ | ~15 µs |

- Retaining the 7.5 MB would cost about 2.8 µW at 25 °C, or about 0.28 mW at 85 °C.
- Break-even idle time is reload energy ÷ retention power: **about 9–26 s at 25 °C, about 0.1–0.26 s at 85 °C.**
- **Policy (default, proposed):**
  - HWTD keeps the 7.5 MB retained when its predictor expects the main cores back within the break-even time for the current temperature. Otherwise it powers them off and reloads.
  - Wake to all four main cores: under 100 µs (SENTINEL.md §3). With the 0.5 TB/s port the reload part drops from 75 µs to about 15 µs.

## 5. HNPU + Druid: tok/J both ways, and Druid's power-cut savings

The HNPU stays the AI owner, as V1 says. It holds the model, the draft, the tree and the schedule. Druid only lends XMX4E cycles for part of the verify, and only when it has no 3D work (Druid thread, Lunar rule).

Best tree for each case, at the 15% / 5% W4A8 loss:

| Case | Tree | tok/s | tok/J | mJ/token | Power |
|---|---|---|---|---|---|
| A: HNPU alone | 30 | 1,028 / 1,149 | **92 / 103** | 10.9 / 9.7 | 7 W + ZAM |
| C: HNPU + Druid at its 0.20 V floor (172 TOPS, ~1.3 W) | 60 | 1,205 / 1,346 | **96 / 108** | 10.4 / 9.3 | 8.3 W + ZAM |
| C: HNPU + Druid at 1.68 GHz (276 TOPS, ~3 W) | 60 | 1,205 / 1,346 | 85 / 95 | 11.8 / 10.5 | 10 W + ZAM |

- At the floor, Druid adds **+17% speed and +4–5% tok/J**. Druid's extra MACs let the tree grow back to 60 tokens inside the same 4.04 ms read, so each pass emits more tokens for the same ZAM bytes.
- At full clock, Druid gives no more speed than at the floor, because the pass is limited by the weight read, and tok/J falls 8%. **Default: Druid lends only at its 0.20 V floor.**
- Druid's power-cut savings:
  - When cut, Druid draws 1.7 mW (deep) to 3.7 mW (warm) (Druid round 3 §5).
  - A borrow wakes it in about 104 ns warm or 1.6 µs deep, for about 0.5 µJ. It draws about 1.3 W for the burst, and HWTD cuts it again when the burst ends.
  - Over a 500-token answer (about 0.42 s with Druid, 0.49 s without): Druid uses about 0.54 J, and the shorter run plus the larger tree save about 0.8 J of HNPU and ZAM energy. **The net is about 0.25 J saved (5.2 J against 5.45 J).** The energy per token above already counts both.
  - **The borrow does not eat Druid's power-cut savings.** Druid is awake only while the user is waiting on text, and back to 1.7–3.7 mW right after.
- Rule (default, proposed): HWTD borrows Druid at its floor for interactive 8B generation when Druid has no 3D work, on battery or plugged in. A 3D request takes Druid back at the next one-GEMM sub-pass (about 15–25 µs, round 11 §6).
- The headline stays the HNPU-alone figure ("up to 1,000"). The Druid borrow is a supporting line: "up to about 1,200 with Druid's help".

## 6. Defaults taken on the open questions (all proposed, none are node decisions)

1. The 8B headline is "up to 1,000 tok/s" (§1).
2. Wake-on-voice and noise suppression belong to GNA. The LPNPU Sentinel acts on GNA's event.
3. GNA is Level 0 of the escalation ladder.
4. LPNPU roles 4 (draft model) and 5 (always-on assistant) are kept as proposed, HWTD-optional.
5. V1's INT4/INT2 rates read as W4A8/W2A8.
6. The V1 spec table wins over body text: INT2 is 1.42× INT4, not "4×"; FP16 is 48 TOPS.
7. "XMX5" stays Elementalist's name. The HNPU's units are "HNPU matrix cores".
8. The Lunar Lake comparison uses NPU 4 at 48 TOPS: 256 ÷ 48 = 5.3×.
9. HNPU power stays V1: ~6–8 W sustained, ~12–14 W turbo. The floorplan's 20 W is headroom only.
10. The XeSS 5.0 model is up to 32 MB INT2 and resident. Anything larger streams from Kache.
11. GNA area is about 2.6 mm². Compute-in-memory comes out of the freed space.
12. GNA shows ~2 TOPS at 45 mW. Its max stays V1's 45 mW.
13. LPNPU idle stays V1's "<0.3W" for the whole tile. The always-on path is ~22 µW.
14. IPU scene AI runs on the LPNPU (V1). Vision and XR stay off the NPU tiles.
15. LPNPU Kache port: 0.5 TB/s. Druid borrow: at its floor only.
