# GNA 5.0 V2 — per-tile report (Intel 14A-E)

Slide deck: https://claude.ai/artifact/WupkyxhiefYt9VvrS4miGo (source in deck/).

Status: Dec 18 2026, own thread. Every V2 item is **PROPOSED**; nothing is Kept or locked until Francis decides. The combined-thread work (`../README.md`, `../ROUND2.md`, `../ROUND3.md`, `../REPORT.md`, rejected as a pitch) was used as material and is not regressed: every figure it reached is carried here or superseded with a reason. Figures come from `budget.py` (run it; it self-checks). Sources: `SOURCES.md`. V1 quotes: `V1-FRAMING.md`.

## 1. V1 reference (headlines and wording are Francis's to reorient for V2)

"The Engine That Never Sleeps." "GNA 5.0 is the ultra-low-power Gaussian and neural inference co-processor dedicated to continuous audio and speech workloads." "The intelligence backbone of the Klangkerne audio stack—always-on, always-listening, always-aware." 45 mW max active, <1 mW idle, INT8 and BF16, GMM plus 1D and 2D convolution, OpenVINO 5.0 GNA plugin.

V1 gives GNA three jobs, and V2 deepens all three:
1. **Audio and speech AI for Klangkerne**: noise, wake word, speaker ID, acoustic context (tile page).
2. **The standing watch**: "microwatt-class signal classification — telemetry, audio events, sensor streams — so prediction never sleeps even when the LPNPU does" (Thread Director page).
3. **Always-on speech recognition** (hub: "GNA handles always-on speech recognition").

## 2. V2 in one paragraph

GNA 5.0 V2 listens for **under 30 µW** in a quiet room, more than 30× under V1's "<1 mW". It does that by hearing before it samples: an analog sound detector keeps the ADC off until something is there, and every model sits in non-volatile memory, so nothing leaks while it waits. When sound arrives it runs a cascade (energy, V1's GMM voice gate, wake word, commands) at about **0.3 mW**. A four-mic call with echo cancellation, noise suppression and an "only you" voice filter runs at about **1.4 mW**. With the 45 mW ceiling barely touched, GNA also writes down what it hears: **live captions on the tile at about 2.3 mW**, which delivers the hub's "always-on speech recognition" without waking an NPU. Everything fits the X9 floorplan's existing **8.7 mm²** GNA slot with no floorplan change.

## 3. Spec sheet

| Item | V1 | V2 (proposed) |
|---|---|---|
| Headline | "The Engine That Never Sleeps" | Francis leads the V2 headline; no proposal here |
| Node, placement | 14A-E; tile page says "Klangkerne tile (direct coupling on uncore)", hub says "Direct hardware path to Klangkerne" | Own 14A-E tile, direct path to Klangkerne (default, §7) |
| Precision | INT8, BF16 | Kept; INT4 and INT2 added for resident models |
| Operations | GMM, 1D conv, 2D conv | Kept; GMM gets a V2 job as the voice gate (T3) |
| Peak compute | not stated | ~2 TOPS INT8 at ~44 TOPS/W (CIM cores) |
| Max active | 45 mW | 45 mW, kept as the ceiling |
| Quiet-room idle | <1 mW | **~28 µW** tile (+18 µW mic) |
| Listening for the wake word | — | **~0.29 mW** tile (+0.15 mW mic) |
| Four-mic call | — | **~1.4 mW** |
| Live captions | — | **~2.3 mW** |
| Latency | not stated | noise path <5 ms mic to ear; wake word <50 ms; speaker ID <200 ms; captions <250 ms word to text |
| Memory | not stated | 2.5 MB SRAM working set + 21 MB MRAM (audio set 4.1 MB, captions 17 MB) |
| Area | not stated | ~8.5 mm², inside the floorplan's 8.7 mm² slot |
| Cores | — | 6 kinds, all HWTD-gated (T9) |
| Software | OpenVINO 5.0 GNA plugin | Kept |

## 4. Technologies (all PROPOSED, product voice)

Each entry: what it is, the figure, and what it is based on.

**T1. Hear-Before-Sample front end.** An analog energy and voice detector on 14A-E's MIM capacitors watches the microphone before any ADC runs. The ADC and every digital core stay off until sound crosses the threshold. The microphone itself sits in wake-on-sound mode. Figure: quiet-room tile power ~28 µW (detector 5, always-on domain 10, 64 KB retained state 13). Onset loss under 1 ms: the mic reaches normal mode within 200 µs. Based on Aspinity's analog detect-before-digitise (AML100, always-on system under 100 µA) and the Vesper VM1010 wake-on-sound mic (10 µA).

**T2. Never-Forget Weights.** Every model lives in embedded STT-MRAM on the tile, so weights cost zero power while GNA waits and survive a full power-cut. On sound, the active set is copied into the compute-in-memory SRAM in about 40 µs for about 33 µJ. Figure: removes the ~0.4 mW SRAM leakage that set the combined thread's 0.6–0.8 mW idle. Based on Intel 22FFL STT-MRAM (0.0486 µm² cell, 10.6 Mb/mm², 4 ns read, 10-year retention) and Samsung's MRAM in-memory computing (Nature 2022).

**T3. Listening Cascade (GMM revived).** Four stages, each waking the next: analog energy (T1) → V1's GMM voice gate (20k-parameter class, 0.1 µW) → wake word (300k INT8, 1.4 µW) → commands (4M INT2, 4.6 µW) → event to the LPNPU Sentinel. V1's "GMM + DNN Dual Pipeline" becomes the gate that keeps the DNN asleep through non-speech sound. Based on V1's GMM path and Xylo Audio 2 (291 µW keyword spotting) as the bar GNA beats.

**T4. Charge-domain compute-in-memory cores.** The multiply-accumulate happens as charge sharing on capacitors beside the SRAM weight cells. Figure: ~44 TOPS/W INT8, ~2 TOPS at 45 mW, two cores of ~1 TOPS. Carried from the combined thread. Based on EnCharge and the Princeton charge-domain line; PSCNN (886 TOPS/W digital CIM keyword spotting) shows the headroom.

**T5. Echo-Free Capture.** A joint echo and noise model (2M INT4, 2 ms frames, 45 µW) uses Klangkerne's sample-aligned speaker reference (Klangkerne V2 K5, proposed there). Every capture, whether a call, dictation or the wake word, stays clean while music or a game plays. Noise path <5 ms mic to ear, carried. Based on DTLN-aec (1.8M params at 8 ms shift) and RNNoise (88k weights).

**T6. Only You.** A target-speaker filter (2.2M params at INT4, 10 µW) uses the speaker-ID template enrolled on GNA to keep only the owner's voice in a call, a step past V1's "Speaker ID & Separation". Templates never leave GNA's memory. Based on Google VoiceFilter-Lite (2.2 MB, streaming).

**T7. Live Captions on GNA.** A 34M-parameter streaming speech model at INT4 sits in 17 MB of MRAM and streams through a dedicated weight-streaming core, four 20 ms frames per weight pass to match its 80 ms look-ahead. Figure: ~2.3 mW total, 1.7 Gb/s MRAM read, <250 ms word to text. That is V1's "always-on speech recognition" done on the tile, with the 1.4 W LPNPU left asleep. Text stays on the tile until an app asks for it. Based on Moonshine streaming tiny (34M, 4.49% WER LibriSpeech clean).

**T8. The Watch core (standing watch).** A small scalar core runs Thread Director's fallback predictor whenever the LPNPU is gated: V1's "so prediction never sleeps even when the LPNPU does". It also pre-filters telemetry, audio events and sensor streams. Figure: 0.05–0.15 mW at 20 active threads and near zero with none (Thread Director V2 sizing, §3f). During the tickless OS pause it is the "GNA standing watch" (V1) that raises the resume event. Based on the TD thread's round-6 predictor.

**T9. Scalability through cores.** GNA has six core kinds, each gated by HWTD on its own: Hear (analog, one per mic), Gate (GMM), two Audio CIM cores, Stream (captions), and Watch. HWTD gates everything; the always-on domain (latch, 32 kHz timer, Watch state) is the only fixed one.

**T10. Level 0 of the escalation ladder.** Audio climbs GNA → LPNPU Sentinel → LPNPU → HNPU only when it has to. GNA's event line reaches a running Sentinel in under 1 µs (LPNPU V2 Sentinel). Carried from the combined thread.

**T11. Acoustic context to HWTD.** Scene class (meeting, music, quiet, outdoor, car), voice activity and talker count feed HWTD as advisory telemetry. Carried, widened with talker count.

**T12. Talker Focus (audio-visual, call-time only).** V1 charters "Vision inference for audio-visual context detection". When the camera is already on for a call, GNA's 2D-convolution path reads a small, low-rate frame stream to tell which face is speaking and steers the beam (T6) to it. The camera is never turned on for GNA. Based on GNA 3.1 (Clover Falls), which added vision for proximity and face authentication.

**T13. Acoustic presence (reach item).** Inaudible ultrasound from the speakers, heard by the mics, gives presence and approach when Wi-Fi SONAR is unavailable. It feeds the LPNPU Sentinel; it does not take SONAR's role. Based on Elliptic Labs' Virtual Smart Sensor shipping on laptops. Speaker drive is on Klangkerne (cross-tile).

## 5. Power by mode (tile only; mics listed apart)

| Mode | Tile | Mic | What runs |
|---|---|---|---|
| Quiet room | 28 µW | 18 µW (wake-on-sound) | T1 detector, always-on domain, 64 KB retained |
| Listening | 0.29 mW | 0.15 mW | one ADC, GMM gate, wake word |
| Four-mic call | 1.4 mW | 4 × 0.15 mW | T5, T6, wake word, gate |
| Live captions | 2.3 mW | 0.15 mW | listening + T7 |
| Max active | 45 mW | — | V1 ceiling |

V1's "<1 mW" idle is beaten by ~36×; every mode stays under V1's 45 mW. The microphone ADC (0.2 mW per channel, assumed) is now the largest item when listening.

## 6. Area (fits the existing slot)

| Block | mm² |
|---|---|
| Logic and CIM macros | 2.00 |
| 2.5 MB SRAM working set | 0.59 |
| MRAM, audio set (4.1 MB) | 1.12 |
| MRAM, captions (17 MB) | 4.63 |
| Analog front end, 4 channels | 0.15 |
| **Total** | **~8.5** (floorplan slot 8.7) |

The combined thread proposed cutting the slot to 2.6 mm². This report uses the slot instead, so the floorplan does not change. Without T7 the tile is ~3.9 mm², and the cut stays available.

## 7. V1 conflicts and the defaults taken (proposed)

| Conflict | Default |
|---|---|
| Wake-on-voice and noise suppression on both GNA and LPNPU pages | GNA runs them; LPNPU receives the event (T3, T10) |
| "Klangkerne tile (direct coupling on uncore)" vs own 14A-E tile (catalogue, SKU lithography, hub) | Own tile with a direct path |
| Timeline "Meteor Lake (2023) GNA 3.5" vs "Arrow Lake (GNA 3.5)" | History lines only; current tile is GNA 5.0 (Francis ruling, Dec 16) |
| 45 mW (tile) vs <100 mW typical (SKU generator) | 45 mW max |
| Hub says "sub-milliwatt" for all tasks including speech recognition | Captions run at ~2.3 mW: sub-mW for wake, gate and quiet; captions are above it. Flag |
| Idle ledger books the GNA wake path at 0.1 mW | 28 µW quiet, 0.29 mW listening (ledger to update) |

## 8. What has to come true

1. Francis gives the go-ahead to add MRAM to locked 14A-E, and 14A-E offers embedded STT-MRAM at about twice 22FFL density (~20 Mb/mm²). At 22FFL density the captions store alone is 9.3 mm² and T7 would not fit the slot.
2. An analog detector on 14A-E reaches about 5 µW with a false-wake rate low enough that the ADC stays off in a quiet room.
3. Charge-domain CIM holds ~44 TOPS/W INT8 on 14A-E with temperature calibration triggered by HWTD.
4. A 34M streaming model reads well at INT4 and holds its accuracy when its weights stream four frames at a time.
5. MRAM read energy of about 1 pJ/bit including periphery (sets the captions power).
6. Klangkerne's K5 reference path (proposed on that thread) has fixed, known delay.

## 9. Questions for Francis (none blocks work; defaults taken)

1. Live captions on GNA (T7), using the existing 8.7 mm² slot. Default: yes.
2. MRAM weights on a 14A-E tile (T2), a new memory type on the node roster. **14A-E is locked, so this needs Francis's explicit go-ahead before T2 and T7 can stand.** Default until then: proposed, not adopted.
3. GNA owns wake-on-voice and noise suppression; LPNPU gets the event. Default: yes.
4. Level 0 of the ladder. Default: yes.
5. Talker Focus uses the camera only when it is already on. Default: yes.
6. Acoustic presence (T13) as a SONAR complement, or left out. Default: proposed, reach item.
7. Showing TOPS on the page (V1 shows none). Default: show ~2 TOPS.

## 10. Rules applied

HWTD gates everything (no envelope gating). 30-year design life with ageing monitors and SRAM upset counters reporting to HWTD; no runtime derating, no spare cores. ECC on SRAM and MRAM. Security at zero cost: audio, templates and caption text stay on the tile; SRAM is cleared by power-cut; MRAM speaker templates sit behind the PSM key (TME-MK covers memory, not this on-tile store, so the key path is PSM's). No page plans, no SKU pages.
