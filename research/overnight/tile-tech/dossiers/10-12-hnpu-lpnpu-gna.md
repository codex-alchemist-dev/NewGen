# 10–12 · HNPU, LPNPU, GNA 5.0

Overnight research dossier, product research only. **G** grounded, **S** speculation.

## V1 baselines

**HNPU (Tile/HNPU, Intel 04A)** · "256 TOPS. On the World's Most Advanced Node." Tile-array NPU, 32 MB scratchpad ("tile-to-tile coherency"), throughput ladder INT2 256T / INT4 180T / INT8 120T / FP8 96T / BF16 48T / FP16 48T / FP32 ~12T, ~6–8 W sustained, ~12–14 W turbo, ~35 TOPS/W vs Lunar Lake ~12, Copilot+ "6.4×". XeSS 5.0 path "~0.5–1.2 ms per frame", model "~32–48 MB (INT2) SRAM resident". Escalation ladder LPNPU (0.3–0.5 W) → HNPU (6–12 W) → GPU XMX5. Use cases: 7B–13B LLMs "with full context windows", diffusion, transcription.

**LPNPU (Tile/LPNPU, Intel 06E)** · "88 TOPS. Under One and a Half Watts." <1.4 W peak, <0.3 W idle, three roles (always-on inference with GMM wake-word, HWTD co-pilot, system intelligence layer), WiFi **SONAR** Doppler presence (~3 m, <100 ms wake, WiFi 6/6E, "Zero imaging").

**GNA 5.0 (Tile/GNA, Intel 14A-E)** · "The Engine That Never Sleeps." GMM + DNN dual pipeline, INT8/BF16, 1D/2D conv, 45 mW active, <1 mW idle, Klangkerne coupling, vision inference for audio-visual context, lineage Ice Lake GNA 1.0 → GNA 3.5.

Wording nits for whoever rewrites pages (not flaws in the product): LPNPU page labels "DP Cores (Data Path (UHP Solar Eclipse))" and "signals the UHP Solar Eclipse cores" (V1 elsewhere: DP = Sunset Cove); GNA timeline says "Eventide (2026)" while the hub says 2028.

## Scan
| Item | Numbers | Link |
|---|---|---|
| Lightmatter photonic processor (Nature, Apr 2025) | 6 chips, four 128×128 photonic tensor cores, **65.5 T ABFP16 ops/s at 78 W electrical + 1.6 W optical** (~0.84 TOPS/W), ResNet/BERT/Atari at electronic-level accuracy | [Physics World](https://physicsworld.com/a/photonic-computer-chips-perform-as-well-as-purely-electronic-counterparts-say-researchers/) |
| Digital SRAM CIM (ISSCC 2021–2024) | 89 TOPS/W (22 nm), 36.5 TOPS/W INT8 (28 nm), 32.5 TOPS/W INT12 (3 nm); analog current-mode up to 351 TOPS/W (7 nm) | [review](https://arxiv.org/pdf/2411.06079) |
| EAGLE-3 (NeurIPS 2025) | speculative decoding **4.1–5.5× (up to 6.5×)**, acceptance length ~6 | [arXiv](https://arxiv.org/html/2503.01840v3) |
| IEEE 802.11bf-2025 | WLAN sensing standard (sub-7 GHz and 60 GHz sensing procedures) | [ANSI](https://webstore.ansi.org/standards/ieee/ieee80211bf2025), [overview](https://arxiv.org/pdf/2310.17661) |
| Intel Loihi 2 (Intel 4) | Intel's own neuromorphic core; event-driven, sparse, µJ-class inference | Intel lineage |

## Speculation loops

### Loop 1 · Is the LPNPU's 63 TOPS/W believable? (88 TOPS / 1.4 W)
Published digital SRAM CIM already reaches 32–89 TOPS/W at 3–22 nm at higher precision; INT4 roughly doubles to quadruples that. **V1's LPNPU efficiency is consistent with a digital CIM design (G).** HNPU at ~35 TOPS/W on 04A is conservative by the same yardstick, which leaves room.

**N1 · CIM Weight Banks for the LPNPU (G/S).** State the mechanism the number implies: the always-on models (wake word, TD predictor, presence) live permanently in digital compute-in-memory SRAM banks, so weights never move. Zero weight traffic is also what makes "never sleeps" cheap.

### Loop 2 · Should NewGen put Lightmatter photonic compute in the HNPU? (borrowing a partner's tech)
Real numbers say no for client AI: 65.5 TOPS at ~80 W is ~0.84 TOPS/W, about 40× worse than the HNPU's V1 35 TOPS/W. Photonics wins on **moving** data (FOveros), not yet on **multiplying** it at client power. **Rejected in-loop**, with the reason recorded so it is not re-proposed.

### Loop 3 · Make both NPUs work on one answer
LLM decode is bandwidth-bound. 13B INT4 ≈ 6.5 GB of weights per token. HNPU compute (256 TOPS INT2 / 180 INT4) could do thousands of tokens/s; bandwidth sets the real rate (e.g. 2 TB/s share of Kache/ZAM ≈ 300 tokens/s).

**N2 · Draft & Verify across NPUs (S, grounded method).** The always-on LPNPU runs an EAGLE-style draft head (small, INT4, stays CIM-resident), the HNPU verifies ~6 drafted tokens per pass. EAGLE-3 reports 4.1–5.5× speedups. Because the drafter is already awake (V1: LPNPU never sleeps), first-token latency on battery drops too. Uses two V1 engines together instead of adding silicon.

**N3 · Prefill on HNPU, decode in ZAM (S).** Compute-bound prefill stays on the HNPU; bandwidth-bound decode runs on the ZAM Decode Engines (05 dossier Z3). V1's escalation ladder gains a sideways step.

**N4 · Block-scaled formats (G).** Add OCP MX formats (MXFP4/6/8) and ternary (BitNet b1.58) with LUT GEMM to the HNPU's seven precisions, matching what the Elementalist thread kept for XMX5 so models quantized once run on both.

### Loop 4 · Below the LPNPU: event-driven always-on
**N5 · Loihi Lane (S, Intel lineage).** A small cluster of Loihi-2-class neuromorphic cores beside GNA for sparse event streams (sensor deltas, telemetry spikes, audio onsets). Event-driven cores spend energy only when inputs change, so the always-on layer can drop from LPNPU milliwatts to tens of microwatts for most of the day. Intel's own neuromorphic program is the lineage.

### Loop 5 · SONAR 2.0
**N6 · 802.11bf SONAR (G/S).** Move SONAR from proprietary Doppler on WiFi 6/6E to the IEEE 802.11bf-2025 sensing procedures, add breathing/gesture detection, and use the dual Killer S1's eight bands (Atom Ultra DX, X500) for multi-band diversity (wider combined bandwidth → finer range resolution). Keeps V1's "Zero imaging" privacy promise.

### Loop 6 · GNA 5.0
**N7 · Analog Feature Front-End (S, grounded parts).** Mic-side analog band-energy extraction (analog filter banks, published "analog ML" wake chips run in the ~10–100 µW range) so GNA's GMM/DNN only wakes on acoustic events, not on every audio frame. Takes GNA's <1 mW idle toward ~0.1 mW.

**N8 · Anti-spoof voice ID (S).** Liveness/anti-replay model on GNA for Speaker ID, results signed into the PSM tile so voice can be a real authentication factor.

## Verdicts (proposals, Francis decides)
| # | Item | Type | Strength |
|---|---|---|---|
| N1 | CIM Weight Banks (LPNPU) | G/S | Strong, grounds V1's 63 TOPS/W |
| — | Photonic tensor cores in HNPU | rejected | 0.84 TOPS/W real-world |
| N2 | Draft & Verify across NPUs | S (G method) | Strong |
| N3 | Prefill HNPU / decode ZAM | S | Strong |
| N4 | MX + ternary formats | G | Strong |
| N5 | Loihi Lane | S | Medium-strong, Intel lineage |
| N6 | 802.11bf SONAR | G/S | Strong |
| N7 | Analog feature front-end | S | Medium |
| N8 | Anti-spoof voice ID | S | Medium |
