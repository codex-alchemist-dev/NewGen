# NPU tiles V2: morning summary (HNPU, LPNPU, GNA 5.0)

**Final reports (Dec 18):** `hnpu/REPORT.md`, `lpnpu/REPORT.md`, `gna/REPORT.md`. The review answers are in `hnpu/ROUND12-REVIEW.md`. The single 8B headline is now **"Llama 3.1 8B at up to 1,000 tokens per second"**: full HNPU, W4A8. The other 8B figures are a family ladder or internal stretch and moonshot lines (ROUND12 §1). Where the reports differ from the tables below, the reports win.

Status: summary of rounds 1–8. Every V2 item is PROPOSED. Nothing below is decided until Francis rules. Detail and sources are in each tile folder: `hnpu/`, `lpnpu/`, `gna/`.

## 1. V1 vs V2 at a glance

### HNPU (Intel 04A)

| Item | V1 | V2 proposed |
|---|---|---|
| Identity | "256 TOPS. On the World's Most Advanced Node." | Kept word for word |
| Peak | 256 TOPS INT2, 180 INT4, 48 FP16 (table) | Same dense figures; **512 effective INT2** with 2:4 sparsity |
| Precision reading | not stated | INT4/INT2 rates read as **W4A8 / W2A8** (W4A16 runs at FP16, 48 TOPS) |
| Power | ~6–8 W sustained, ~12–14 W turbo | Unchanged. Vmin curve: 282 TOPS / 9.5 W at 0.5 V, 256 / 7 W at 0.45 V, **110 TOPS / 0.93 W at 0.25 V (118 TOPS/W)** |
| Scratchpad | 32 MB | Kept as the working set (hot layers, hot KV, current weight block) |
| Where weights live | not stated ("7B–13B with full context") | "Run from on-package ZAM, hot layers and KV in tile SRAM" (coordinator wording); 3B pinned in Kache |
| Cores | "distributed tile-array" | 32 cores × 8 TOPS, gated per core by HWTD |
| 8B decode | not stated | Headline **~1,000–1,150 tok/s** at W4A8, with an HWTD-matched 30-token tree; conservative floor ~665–745. Stretch **~1,500–1,700 tok/s** with W4A8 2:4 (sourced recovery). Moonshot ~2,000 tok/s with W2A8 + 2:4, 177–205 tok/J |
| 8B prefill, 4k prompt | not stated | TTFT **0.57 s** W4A8, **0.24 s** W2A8 + 2:4 |
| 70B | "7B–13B" only | Via ZAM In-Stack Decode on X9: **~2,100 tok/s rated, ~3,540 stretch** (memory encryption on). The HNPU's own path is ~390–445 tok/s |
| Long context | "full context windows" | FP4 paged KV; 8B at 128k: ~250 tok/s with KV in Kache vs ~120 from ZAM only |
| Area | not stated | 7.1 mm² (floorplan model), ~7.5–7.7 mm² with the LLM-engine additions |

### LPNPU (Intel 06E)

| Item | V1 | V2 proposed |
|---|---|---|
| Identity | "88 TOPS. Under One and a Half Watts." / "intelligence layer that never sleeps" | Kept word for word |
| Peak | 88 TOPS, <1.4 W, <0.3 W idle | Same; 63 TOPS/W at 0.45 V; **31 TOPS at 0.10 W (318 TOPS/W) at 0.2 V** |
| Always-on floor | <0.3 W idle | **Sentinel ~22 µW typical, ~60 µW hot** (event-driven; 0.5 MB retained) |
| Wake | SONAR "<100ms" | Event → Sentinel **<1 µs**; → all four main cores **<100 µs** |
| HWTD co-pilot | "sub-100ns arbitration advantage" | Prediction table: reflex model **<50 ns**, forecaster ~0.5 µs every 10 µs |
| Cores | one block | 1 Sentinel core + 4 main cores × 22 TOPS |
| SONAR compute | "Negligible" | ~5 µW (the radio is the real cost) |
| New role 4 | — | Draft model for HNPU speculation: **600–990 tok/s** of drafts |
| New role 5 | — | Always-on assistant: 1B model, **~3 mW while talking, ~0.45 mW averaged over a busy hour** |
| Area | not stated | 4.0 mm², 8 MB SRAM (floorplan model) |

### GNA 5.0 (Intel 14A-E)

| Item | V1 | V2 proposed |
|---|---|---|
| Identity | "The Engine That Never Sleeps" | Kept word for word |
| Power | 45 mW max active, <1 mW idle | Kept. Idle (1 mic, wake word) **0.6–0.8 mW**; four mics with noise suppression **1.5–2 mW** |
| Compute | no TOPS given | Charge-domain compute-in-memory: **~44 TOPS/W, ~2 TOPS INT8** at 45 mW |
| Latency | not stated | Noise suppression **<5 ms** mic to speaker; wake word <50 ms; speaker ID <200 ms |
| SRAM | not stated | 2 MB, with wake-word, noise and command models resident (noise model 1.6M INT4) |
| Placement | "Klangkerne tile (direct coupling on uncore)" | Own 14A-E tile coupled to Klangkerne |
| Area | not stated | Floorplan has 8.7 mm²; recommend **~2.6 mm²** |

## 2. All proposals, one line each

HNPU
1. ZAM as the weight store; 32 MB scratchpad as the working set (R1 P1, coordinator wording).
2. ZAM Direct: a 1 TB/s weight port (0.25 TB/s on battery) (R2 §1).
3. FP4 paged KV for long context (R2 §2).
4. Kache-resident models: 3B HWTD-pinned slice by default; 8B INT2 only while the GPU sleeps; 8B INT4 never (R3-review §1).
5. Sparsity stack: 2:4 structured, 512 effective TOPS; TEAL activation sparsity cuts bytes, not MACs (R2 §4, R3-review §2).
6. Self-speculative decoding with EAGLE-3-class heads, matched to the shipped quantised model, HWTD-adaptive tree (R2 §5, R4–R6).
7. Vmin efficiency curve on the 04A ladder, down to 0.25 V (R2 §6, R3-review §4).
8. 32 × 8 TOPS cores gated per core by HWTD (R2 §7).
9. 70B decode handed to ZAM In-Stack Decode; HNPU does prefill and sharding (R3 §2, R7, R8).
10. W4A8/W2A8 as the reading of V1's INT4/INT2 rates (R7 §0).
11. LLM engine additions, ~0.35–0.6 mm² (R7 §5).

LPNPU
1. Prediction table for HWTD so "sub-100ns" holds (R2 §1).
2. 0.2 V always-on mode, 318 TOPS/W (R2 §2, R3 §4).
3. Sentinel core plus four gated main cores (R2 §3).
4. Event-driven Sentinel at ~22 µW (SENTINEL.md).
5. Wake chain using V1's LPE "<1 ns power gating", ~20 ms keyword to awake (R3 §2).
6. Duty-cycled SONAR at 1–10 Hz (R1 P4, R2 §5).
7. Draft model for HNPU speculation, a fourth role (R3 §5).
8. Always-on assistant, a fifth role (R8).

GNA 5.0
1. Charge-domain compute-in-memory macros at ~44 TOPS/W (R2 §1).
2. Always-on audio budget and latency targets (R2 §2–3).
3. Domain gating to 0.6–0.8 mW idle (R2 §4).
4. GNA as Level 0 of the escalation ladder (R2 §5).
5. 2 MB SRAM with resident models (R3 §1).
6. Area cut to ~2.6 mm² (R7 §3).
7. Acoustic context class feeds HWTD as an advisory input (R1 P6).

## 3. Francis list, with recommendations

| # | Question | Recommendation | Why |
|---|---|---|---|
| 1 | Who owns wake-on-voice and noise suppression: GNA or LPNPU? (V1 lists both) | **GNA** owns them; the LPNPU Sentinel acts on GNA's event | GNA has the mic ADCs; the 14A-E roster already maps Wake-on-Voice to GNA; it keeps the Sentinel at µW |
| 2 | GNA as Level 0 of the escalation ladder? | **Yes** | Audio stays on 45 mW silicon; V1's three levels are unchanged above it |
| 3 | LPNPU fourth role: draft model for HNPU speculation? | **Yes, HWTD-optional** | Drafts at 600–990 tok/s from silicon that is already awake |
| 4 | LPNPU fifth role: always-on assistant? | **Yes; default a 1B model in its own Kache slice** | ~3 mW while talking; a 3B sharing the HNPU pin is ~7 mW |
| 5 | Read V1's INT4/INT2 rates as W4A8/W2A8? | **Yes** | Otherwise 4-bit models run at the FP16 rate (48 TOPS) and the LLM figures fall below the baseline |
| 6 | V1 body says INT2 is "4× INT4"; the table says 256 vs 180 (1.42×) | **Keep the table**, drop "4×" | The table is the spec |
| 7 | FP16: headline 64 TOPS vs table 48 | **48** | Matches BF16 48 in the same table |
| 8 | "XMX5" used for HNPU units | **Keep XMX5 for Elementalist only**; HNPU says "matrix tiles" | Avoids two units with one name |
| 9 | Lunar Lake comparison (V1 uses 120 TOPS, which is the platform figure) | **Compare to NPU 4's 48 TOPS: 256 ÷ 48 = 5.3×** | Coordinator already ruled 120 is a V1 error |
| 10 | Floorplan books the HNPU at 20 W in the 2 kW scenario; V1 turbo is 12–14 W | **Keep V1's 12–14 W** | The V/f model gives 282 TOPS at 9.5 W at 0.5 V; 20 W is unused headroom |
| 11 | HNPU escalation power "~6–12 W" vs spec "~6–8 W" | **6–8 W sustained, 12–14 W turbo** | One figure set |
| 12 | XeSS model "~32–48 MB, SRAM resident" vs a 32 MB scratchpad | **Model up to 32 MB INT2 resident**; anything larger streams from Kache | 48 MB cannot fit 32 MB |
| 13 | GNA area: 8.7 mm² (larger than the HNPU) | **Cut to ~2.6 mm²**; compute-in-memory comes out of the freed space if kept | 8.7 mm² is an oversized input for a 45 mW engine |
| 14 | Does the GNA page show TOPS (V1 shows none)? | **Show ~2 TOPS at 45 mW** only if compute-in-memory is kept | It is a strong efficiency figure, but new |
| 15 | GNA power: 45 mW (V1 page) vs <100 mW (SKU generator) | **45 mW** | The tile page is the spec |
| 16 | LPNPU power: "~0.3–0.5 W continuous" (HNPU page) vs "<0.3 W idle" | **<0.3 W tile idle (V1); always-on path ~22 µW** | The V2 Sentinel makes the continuous figure obsolete |
| 17 | 70B headline | **~2,100 tok/s rated, ~3,540 stretch, memory encryption on** | V1 runs TME-MK on every family; the encryption-off figures (2,500 / 4,890) mislead |
| 18 | IPU page puts "scene AI" on the LPNPU | **Keep it as LPNPU work for the IPU; vision and XR stay off the NPU tiles** | V1 has no NPU vision block; XR is BionzXR |

## 4. Headline figures (latest)

- **HNPU:**
  - 256 TOPS INT2 dense (V1), 512 effective with 2:4.
  - 118 TOPS/W at 0.25 V.
  - 8B: headline ~1,000–1,150 tok/s at W4A8 (round 11 route A). For that to hold, τ at a 30-token tree must be ≥ 4.4 at W4A8.
  - 8B floor: ~665–745 tok/s (conservative).
  - 8B stretch: ~1,500–1,700 tok/s with W4A8 2:4. Accuracy recovery is sourced from Sparse-Llama-3.1-8B-2of4, 98.4%.
  - 8B moonshot: ~2,000 tok/s with INT2 + 2:4.
  - 3B from Kache at ~2,500 tok/s.
  - 4k-prompt first token in 0.24–0.57 s.
- **70B on X9** (ZAM In-Stack Decode, HNPU sharding): ~2,100 tok/s rated, ~3,540 stretch, ~1,770 during a 10 TB/s game; ZAM round 11 ceiling ~11,400 (the stretch of the stretch, proposed).
- **LPNPU:**
  - 88 TOPS under 1.4 W (V1).
  - 318 TOPS/W at 0.2 V.
  - Always-on Sentinel ~22 µW; wake under 1 µs.
  - Assistant ~3 mW while talking, under 0.5 mW averaged over a busy hour.
- **GNA 5.0:**
  - 45 mW max and <1 mW idle (V1).
  - ~2 TOPS at ~44 TOPS/W.
  - Noise suppression under 5 ms.
  - 0.6–0.8 mW listening for the wake word.

Assumed and still to size: the LPNPU Kache port, now proposed at 0.5 TB/s (round 11). It serves the parallel drafting and the assistant; round 8 had assumed 0.1 TB/s. Also: speculation acceptance on small models, ZAM self-refresh exit time, Kache bandwidth (Kache thread proposes 48 TB/s).

## 5. Round 10 self-audit (Dec 17)

- **V1 quotes.** Every quoted V1 string in the three V1-framing sections and in the round notes was checked by script against the V1 page text: HNPU, LPNPU and GNA, plus the IPU and BionzXR pages quoted in HNPU round 7. All match. The only differences are spacing and the page's own punctuation.
- **Superseded figures.** Each older file now opens with a "Superseded figures (round 10 audit)" list that points to the newer figure: 12 files. The main replacements:
  - 70B: 2,500 / 4,890 → 2,100 / 3,540 with TME-MK on.
  - 8B grounded: 782 → 665–745 as W4A8.
  - tok/J: 220 → 186.
  - LPNPU always-on floor: 50 mW and 5 mW → about 22 µW.
  - LPE resume: 50 µs → under 1 ns.
  - GNA: 0.5 → about 2 TOPS, 8.7 → about 2.6 mm² recommended.
  - HNPU cores: 16 × 16 → 32 × 8 TOPS.
- **Product voice.** Removed "target" and "speculative" wording from proposal lines in 11 places. A rule note that read "envelope gated" now reads "HWTD gates everything". "Speculative decoding", the name of the technique, is kept.
- This summary now gives the grounded 8B line as 665–745 tok/s, the W4A8 figure from round 7. It previously said 665–780.

## 6. Round 11 rulings (coordinator, Dec 17, all proposed)

1. 8B headline: ~1,000–1,150 tok/s (route A). Condition: "τ at 30 tokens ≥ 4.4 at W4A8". The conservative floor stays at 665–745.
2. LPNPU Kache port: proposed at 0.5 TB/s.
3. Druid as a second verify engine was sent to the Druid thread. It applies only when Druid has no 3D work.
4. W4A8 2:4 becomes the stretch at ~1,500–1,700. INT2 + 2:4 at ~2,000 becomes the moonshot.
