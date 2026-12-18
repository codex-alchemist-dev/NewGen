REJECTED pitch (Francis, Dec 18): combined-thread report, superseded by the per-tile V2 report.

# GNA 5.0 V2 report (Intel 14A-E)

Slide deck (all three tiles): https://claude.ai/artifact/YD7mpdg93e5hoz26xcwzj1 (source in ../deck/).

Status: final V2 report, Dec 18 2026. Every V2 item is PROPOSED. Nothing is Kept or locked until Francis decides. Where a question was not a node decision, I took a default and listed it in §7 and §9. Detail is in the round files (§10).

## 1. Identity (V1, verbatim, kept)

- "Audio Intelligence · GNA 5.0 · Intel 14A-E"
- "The Engine That Never Sleeps"
- "GNA 5.0 is the ultra-low-power Gaussian and neural inference co-processor dedicated to continuous audio and speech workloads."
- "The intelligence backbone of the Klangkerne audio stack—always-on, always-listening, always-aware."
- "Real-time audio AI processing: no CPU in the loop."
- V1 spec: INT8 and BF16; GMM, 1D and 2D convolution; "Max Power (Active) 45 mW (sustained audio processing)"; "Idle Power <1 mW (always-on standby)"; OpenVINO 5.0 GNA plugin.

## 2. V2 in one paragraph

GNA 5.0 stays the audio engine that never sleeps, inside V1's 45 mW and under 1 mW. V2 moves its neural path into **charge-domain compute-in-memory** on 14A-E's analog-friendly capacitors, reaching about **44 TOPS/W and about 2 TOPS** within the same 45 mW. That pays for noise suppression from mic to ear in **under 5 ms**, a wake word decided **under 50 ms** after it ends, and speaker ID under 200 ms, all at about **0.6–0.8 mW** while it listens. GNA becomes **Level 0** of Eventide's escalation ladder: audio never wakes anything bigger unless it has to.

## 3. Spec sheet

| Item | V1 | V2 (proposed) |
|---|---|---|
| Node, placement | 14A-E; "Klangkerne tile (direct coupling on uncore)" | Its own 14A-E tile with a direct path to Klangkerne |
| Area | not stated | ~2.6 mm² (2 mm² N3B-equivalent logic plus 2 MB SRAM). The floorplan model's 8.7 mm² was an oversized input |
| Precision | INT8, BF16 | Same |
| Compute | no TOPS given | **~2 TOPS INT8 at ~44 TOPS/W** (compute-in-memory macros) |
| Max active | 45 mW | 45 mW (kept) |
| Idle | <1 mW | **0.6–0.8 mW** (one mic, wake word only) |
| Typical listening | — | **1.5–2 mW** (four mics, wake word plus noise suppression) |
| SRAM | not stated | 2 MB: wake word 0.3 MB + noise suppression 0.8 MB + commands 1.0 MB |
| Cores | — | 2 audio cores, gated per core by HWTD |
| Latency | not stated | Noise suppression **<5 ms** mic to speaker; wake word **<50 ms**; speaker ID **<200 ms** |
| Software | OpenVINO 5.0 GNA plugin | Kept |

GNA is on every V1 family, including Core i500, Atom and Pro.

## 4. Technologies (all PROPOSED, product voice)

| # | Technology | What it does | Figure |
|---|---|---|---|
| G1 | **Charge-domain compute-in-memory** | The multiply-accumulate happens as charge sharing on 14A-E capacitors inside the SRAM array (Princeton/EnCharge line of work) | ~44 TOPS/W; ~2 TOPS at 45 mW, 4× round 1 |
| G2 | **Resident audio models** | All three always-on models stay in 2 MB with no reloads | Wake word 300k INT8; noise 1.6M INT4; commands 4M INT2 |
| G3 | **5 ms noise path** | 2 ms frames with one frame of look-ahead | <5 ms mic to speaker; fast enough for hearing pass-through and calls |
| G4 | **Domain gating** | The wake path stays on; the DNN engine and the second core are cut between frames | 0.6–0.8 mW idle |
| G5 | **Level 0 escalation** | GNA handles audio, then raises an event to the LPNPU Sentinel, which escalates to the LPNPU, then the HNPU | Keeps the LPNPU at µW until a keyword lands |
| G6 | **Two audio cores** | "Scalability through cores": one for the wake word, one for noise, or both on one with the other cut | ~1 TOPS each |
| G7 | **Acoustic context to HWTD** | Scene class (meeting, music, quiet, outdoor) as an advisory input | HWTD advisory only |
| G8 | **Owner of wake-on-voice and noise suppression** | One owner for both, as the 14A-E roster already maps it | <50 ms decision; ~20 ms to awake LPE cores |

## 5. Always-on audio budget

| Mode | Power | Basis |
|---|---|---|
| Idle, one mic, wake word | 0.6–0.8 mW | ROUND2 §4 |
| Four mics, wake word plus noise suppression | 1.5–2 mW | ROUND2 §4 |
| Full active, every model | ≤45 mW | V1 max |
| Compute share of a 10 ms frame (wake word, 0.6 MOP at ~2 TOPS) | ~0.3 µs | ROUND1 sizing, rescaled to 2 TOPS |

## 6. Operating rules

- **HWTD gates everything.** GNA's second core and DNN engine are cut between frames by HWTD. The always-on wake path is the only fixed domain.
- **Sensors to HWTD:** acoustic context class, voice-activity events, temperature, ageing monitors and SRAM upset counters.
- **Reliability (30-year design life):** 14A-E margin and ageing monitors reporting to HWTD. No runtime derating and no spare cores.
- **Soft errors:** ECC and scrub on the 2 MB, with upset counters to HWTD.
- **Temperature:** works across −55 to 125 °C ambient. Compute-in-memory gain drift with temperature is corrected by a per-macro calibration that HWTD triggers on a temperature step.
- **Security (zero-cost):**
  - Audio stays inside the package; "no CPU in the loop" (V1).
  - Speaker-ID templates stay in GNA SRAM.
  - SRAM is cleared by power-cut.

## 7. V1 conflicts and the defaults taken (proposed)

| V1 conflict | Default |
|---|---|
| Wake-on-voice and noise suppression on both the GNA and LPNPU pages | GNA owns both |
| "Klangkerne tile (direct coupling on uncore)" vs a 14A-E tile | Its own 14A-E tile, with a direct path to Klangkerne |
| "Vision inference for audio-visual context" | Kept as a V1 charter line. It feeds audio context only, and no vision block is added |
| GNA 45 mW (tile page) vs <100 mW (SKU generator) | 45 mW |
| No TOPS in V1 | ~2 TOPS shown, only with compute-in-memory |
| Floorplan's 8.7 mm² | ~2.6 mm² |

## 8. What has to come true

1. Charge-domain compute-in-memory reaches ~44 TOPS/W INT8 on 14A-E. It is based on published charge-domain macros, and not yet sized for 14A-E.
2. The 2 MB holds all three models, with the noise model at 1.6M INT4.
3. A 2 ms frame noise suppressor with one frame of look-ahead meets call quality.
4. Calibration holds compute-in-memory accuracy across −55 to 125 °C.

## 9. Morning list for Francis (none blocks work)

1. GNA owns wake-on-voice and noise suppression.
2. GNA as Level 0 of the escalation ladder.
3. Showing ~2 TOPS on the page (V1 shows no TOPS).
4. GNA area cut to ~2.6 mm².

## 10. Source files

`README.md` (round 1, V1 framing), `ROUND2.md` (compute-in-memory, latency, power, Level 0), `ROUND3.md` (SRAM set, leakage, area), `../hnpu/ROUND3-REVIEW.md` §3 and `../hnpu/ROUND7-70B-TTFT.md` §3 (area), and `../NPU-V2-SUMMARY.md`.
