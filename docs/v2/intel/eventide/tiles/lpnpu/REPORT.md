REJECTED pitch (Francis, Dec 18): combined-thread report, superseded by the per-tile V2 report.

# LPNPU V2 report (Intel 06E)

Slide deck (all three tiles): https://claude.ai/artifact/YD7mpdg93e5hoz26xcwzj1 (source in ../deck/).

Status: final V2 report, Dec 18 2026. Every V2 item is PROPOSED. Nothing is Kept or locked until Francis decides. Where a question was not a node decision, I took a default and listed it in §7 and §9. Detail is in the round files (§10).

## 1. Identity (V1, verbatim, kept)

- "88 TOPS. Under One and a Half Watts."
- "Always-On Intelligence · LPNPU · Intel 06E"
- "The LPNPU is Eventide's intelligence layer that never sleeps."
- "Running on the same LP Island as the LPE cores and 2DKR tile, this dedicated neural processor delivers 88 TOPS of inference power while consuming less than 1.4W at peak—enabling always-on keyword detection, presence sensing, and hardware thread orchestration without touching the main CPU."
- V1 roles: "Always-On Inference", "Hardware Thread Director Co-Pilot" ("sub-100ns arbitration advantage over OS scheduler latency"), and "System Intelligence Layer".

## 2. V2 in one paragraph

V2 keeps the 88 TOPS and the three roles, and takes the always-on floor from V1's "<0.3W" tile idle down to about **22 µW**. A Sentinel core sleeps until an event arrives. Four 22-TOPS main cores stay power-cut until HWTD wakes them, which takes under 100 µs. A prediction table lets HWTD read the LPNPU's forecasts in 1–2 cycles, so V1's "sub-100ns" holds by construction. At 06E's 0.2 V rung the LPNPU runs at **318 TOPS/W**. Two new roles are proposed: drafting for the HNPU's speculation, and an always-on voice assistant at about **3 mW while it talks**.

## 3. Spec sheet

| Item | V1 | V2 (proposed) |
|---|---|---|
| Node, area | 06E LP island; area not stated | 06E; 4.0 mm² with 8 MB SRAM (X9 floorplan model), 22 TOPS/mm² |
| Peak | 88 TOPS, "<1.4W" | Same. 63 TOPS/W at 0.45 V |
| Low-voltage | — | **31 TOPS at 0.10 W (318 TOPS/W) at 0.2 V**; 47 TOPS at 0.23 W at 0.25 V |
| Idle | "<0.3W" | Tile idle keeps V1's "<0.3W". **Always-on path ~22 µW typical, ~60 µW hot** |
| Cores | one block | 1 Sentinel core + **4 main cores × 22 TOPS** |
| Wake | SONAR "Wake Latency <100ms" | Event to Sentinel **<1 µs**; to all four main cores **<100 µs** |
| HWTD co-pilot | "sub-100ns" | **Prediction table**: reflex model <50 ns, forecaster ~0.5 µs refreshed every 10 µs |
| Memory port | not stated | **0.5 TB/s Kache/ZAM port** |
| SONAR | ~3 m, <100 ms, Doppler, "Privacy Impact Zero imaging" | Kept. Compute ~5 µW at 1 kHz CSI; 1 Hz scan, 10 Hz after motion |
| Combined | "344 TOPS Combined" | Kept (with the HNPU) |

Per-family LPNPU sizes are V1 SKU-page figures and are unchanged: 88 TOPS on Atom, Atom Ultra, Pro, Core 500 and Xeon; 20/24/28/32 TOPS on Core Ultra U3/U5/U7/U9. Core i500 has none.

## 4. Technologies (all PROPOSED, product voice)

| # | Technology | What it does | Figure |
|---|---|---|---|
| L1 | **Sentinel core** | One always-on core at the 0.2 V rung for presence, heartbeat and the prediction table | ~1 TOPS; ~3 mW only while active |
| L2 | **Event-driven wake** | The Sentinel sleeps until GNA, SONAR or HWTD raises an event | ~22 µW floor; <1 µs to a running Sentinel |
| L3 | **Retain-what-matters** | Only the Sentinel's 0.5 MB is retained; the main cores' 7.5 MB is retained or reloaded by HWTD policy | Reload 24–72 µJ, ~15 µs at 0.5 TB/s |
| L4 | **Vault Ferro state** | Sentinel state that must survive a full power-down sits in 06E non-volatile flops | — |
| L5 | **Prediction table** | Forecasts written ahead of time so HWTD reads them in 1–2 cycles | Reflex <50 ns (~40k params, weight-stationary); forecaster ~0.5 µs per update (~2M params) |
| L6 | **0.2 V always-on mode** | Runs the whole LPNPU on 06E's lowest rung | 318 TOPS/W, 31 TOPS |
| L7 | **Scalable cores** | "Scalability through cores": HWTD wakes one main core at a time | 4 × 22 TOPS |
| L8 | **Wake chain** | GNA keyword → Sentinel → HWTD → LPE cluster ("<1 ns power gating", V1 LPE) | ~20 ms from keyword end to awake LPE cores |
| L9 | **SONAR presence, duty-cycled** | 1 Hz scan, 10 Hz within 1 s of motion | ~5 µW compute; the radio is the real cost |
| L10 | **Draft engine for the HNPU** (role 4) | Drafts ahead while the HNPU verifies | 8B: +9% (1,117–1,249 tok/s) |
| L11 | **Always-on assistant** (role 5) | A 1B-class model woken by the Sentinel; speech in, speech out | ~0.9 mJ/token; **~3 mW while talking**; ~0.45 mW averaged over a busy hour |
| L12 | **0.5 TB/s memory port** | One port for reloads, drafting and the assistant | Burst 1B at ~685 tok/s without speculation |

## 5. Always-on power, in detail

### 5.1 What is retained at ~22 µW

| Item | 25 °C | 85 °C |
|---|---|---|
| Always-on wake domain (latch, 32 kHz timer, HWTD event inputs) | 20 µW (assumed) | 20 µW |
| 0.5 MB Sentinel SRAM at 0.2 V | 0.2 µW | 19 µW |
| Heartbeat 10 Hz × 10 µs, plus SONAR compute | 0.6 µW | 0.6 µW |
| Gated logic leakage | ~1 µW | ~20 µW |
| **Total** | **~22 µW** | **~60 µW** |

### 5.2 The 7.5 MB of main-core SRAM: retain or reload

| Reload from | Energy | Time at 0.5 TB/s |
|---|---|---|
| Kache (0.4 pJ/bit) | ~24 µJ | ~15 µs |
| ZAM rated (0.57 pJ/bit) | ~34 µJ | ~15 µs |
| ZAM decided (1.2 pJ/bit) | ~72 µJ | ~15 µs |

- Retaining the 7.5 MB costs ~2.8 µW at 25 °C, or ~0.28 mW at 85 °C.
- The break-even idle time is therefore ~9–26 s at 25 °C and ~0.1–0.26 s at 85 °C.
- HWTD retains when its predictor expects the cores back sooner than that, and reloads otherwise.

### 5.3 Always-on assistant

| Model, weights in Kache | mJ/token (τ 3.5) | While talking (3.3 tok/s) | Busy hour (20 voice exchanges) |
|---|---|---|---|
| Qwen3 0.6B | 0.53 | 1.7 mW | — |
| **Llama 3.2 1B (default)** | 0.86 | **2.8 mW** | **~0.45 mW** |
| Llama 3.2 3B (shares the HNPU's pinned slice) | 2.25 | 7.4 mW | ~1.1 mW |

- First spoken word under 100 ms after speech ends (1B).
- A busy hour costs about 0.1% of a laptop's 0.5 W browsing floor.

## 6. Operating rules

- **HWTD gates everything.** The Sentinel never polls. Main cores, reloads, the assistant and drafting are all woken by HWTD. AFFINITY is an input to HWTD.
- **Sensors to HWTD:** core utilisation, temperature, ageing monitors, SRAM upset counters, and the prediction table itself.
- **Reliability (30-year design life):**
  - Covered by 06E margin and idle self-healing while the main cores are cut, with ageing monitors reporting to HWTD.
  - When an island ages, back-bias is re-tuned first, and a Vmin step-up is the fallback (06E rule).
  - No runtime derating and no spare cores.
- **Soft errors:** ECC and scrub on the 8 MB, with upset counters to HWTD. DICE latches only in HWTD, regulator and PLL control.
- **Temperature:** 105 °C Tj cap held by HWTD; the tile works across −55 to 125 °C ambient. Hot retention is the main temperature effect, and it is handled by the retain-or-reload policy.
- **Security (zero-cost):**
  - The SONAR path keeps V1's "Privacy Impact Zero imaging".
  - Assistant audio never leaves the package.
  - Weights in ZAM are covered by TME-MK.
  - The SRAM is cleared by power-cut.

## 7. V1 conflicts and the defaults taken (proposed)

| V1 conflict | Default |
|---|---|
| Wake-on-voice on both the LPNPU and GNA pages | GNA owns the keyword. The Sentinel acts on GNA's event. A 1M-parameter keyword model on the Sentinel is optional (+0.6 µW, <0.1 mW total) |
| Noise suppression on both pages | GNA |
| HNPU page "~0.3–0.5 W continuous" vs "<0.3W" idle | Tile idle "<0.3W" (V1). The always-on path is ~22 µW |
| GMM keyword at 88 TOPS | The 88 TOPS serves the co-pilot, presence and the new roles. The keyword is GNA's |
| IPU page: "LPNPU real-time scene classification, <40 ms inference" | Kept as LPNPU work for the IPU. No vision block is added |
| Killer S1 page: SONAR "<10 mW continuously" | Compute is µW-scale. The mW are the radio's |

## 8. What has to come true

1. The always-on wake domain fits in about 20 µW (assumed; the number to size next).
2. 06E SRAM leakage holds at ~0.3 µm of leaking width per bit (assumed; it sets the hot figures).
3. A 0.5 TB/s Kache/ZAM port on a 4 mm² tile.
4. τ about 3.5 for EAGLE-style heads on 1B targets (assumed; small targets accept less than 8B).
5. The ZAM self-refresh exit time, which adds to a wake only when weights come from ZAM.

## 9. Morning list for Francis (none blocks work)

1. Wake-on-voice and noise suppression go to GNA.
2. Role 4 (HNPU drafting) and role 5 (always-on assistant), both HWTD-optional.
3. The 1B assistant in its own Kache slice, or the 3B sharing the HNPU pin (3 mW against 7 mW while talking).

## 10. Source files

`README.md` (round 1, V1 framing), `ROUND2.md` (prediction table, 0.2 V, Sentinel + cores, SONAR), `ROUND3.md` (leakage, wake chain, clocks, drafting), `SENTINEL.md` (22 µW), `ROUND8-ASSISTANT.md`, `../hnpu/ROUND3-REVIEW.md` §4–5, `../hnpu/ROUND11-W4A8-PAST-1000.md` (0.5 TB/s port), `../hnpu/ROUND12-REVIEW.md` §4, and `../NPU-V2-SUMMARY.md`.
