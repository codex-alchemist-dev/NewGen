REJECTED (Francis, Dec 18 11:03 PH): every proposal in this report is rejected for now, pending the verbatim V1 audit (`V1-AUDIT.md`). Francis's own rulings still stand: no change to 14A-E (no MRAM), and the family page wins over SKU pages.

## 0. V1 positions restored (Dec 18, after the V1 audit). These override anything below.

- **Compute:** 4–8 TOPS by series, as the SKU pages give it (4: A3/A5/C3/C5/I3/I5 · 5: A7/A9/C7/C9/I7/I9/P3/P5/U3 · 6: P7/P9/U5/U7 · 7: U9 · 8: X7/X9). The ~2 TOPS figure is withdrawn.
- **Wake-on-voice:** stays on the LPNPU, as the LPNPU page and every SKU page give it ("LPNPU-powered"). GNA keeps V1's "Wake-Word Detection" use case, running alongside the LPNPU.
- **Placement:** as V1 states it: "Integration: Klangkerne tile (direct coupling on uncore)", "Direct hardware path to Klangkerne". No separate-tile default.
- **Pipeline:** V1's "GMM + DNN Dual Pipeline", with GMM and DNN running in parallel. The serial voice-gate cascade (T3) is withdrawn.
- **Acoustic context:** V1's classes "office, car, outdoors, music playback", used "to tune processing parameters dynamically".
- **Vision:** V1's full "Vision inference for audio-visual context detection" and "Audio-visual context awareness enables personalization". T12's call-only limit is withdrawn.
- **Supersaver:** "LPNPU + GNA managed" (hub).
- **Thread Director:** "LPNPU Co-Pilot · GNA Assist", telemetry pre-filter, "GNA keeps watch at microwatt cost while tiles sleep", "with the GNA standing watch".
- **Power:** "Sub-mW" idle, "<1 mW (always-on standby)", "45 mW (sustained audio processing)". The hub's "all at sub-milliwatt power" stands, so nothing in V2 may state an always-on task above 1 mW. The 1.45 mW captions figure is withdrawn.
- **Families:** GNA is on every family, i500 included. The i500 family page disables only "HNPU and LPNPU" (PR 784 reverted).
- **History:** "Ice Lake (GNA 1.0) through Arrow Lake (GNA 3.5)" and "Meteor Lake (2023) GNA 3.5" do not conflict. Web check: Intel's Meteor Lake PS datasheet lists "Intel® GNA 3.5". Arrow Lake was not confirmed by the web check, but it does not contradict V1.
- **Headline:** none proposed. Francis leads it.

# GNA 5.0 V2 — per-tile report (Intel 14A-E)

Slide deck: https://claude.ai/artifact/WupkyxhiefYt9VvrS4miGo (source in deck/).

Status: Dec 18 2026, own thread. Every V2 item is **PROPOSED**; nothing is Kept or locked until Francis decides. The combined-thread work (`../README.md`, `../ROUND2.md`, `../ROUND3.md`, `../REPORT.md`, rejected as a pitch) was used as material and is not regressed: every figure it reached is carried here or superseded with a reason. Figures come from `budget.py` (run it; it self-checks). Sources: `SOURCES.md`. V1 quotes: `V1-FRAMING.md`.

## 1. V1 reference (headlines and wording are Francis's to reorient for V2)

"The Engine That Never Sleeps." "GNA 5.0 is the ultra-low-power Gaussian and neural inference co-processor dedicated to continuous audio and speech workloads." "The intelligence backbone of the Klangkerne audio stack—always-on, always-listening, always-aware." 45 mW max active, <1 mW idle, INT8 and BF16, GMM plus 1D and 2D convolution, OpenVINO 5.0 GNA plugin.

V1 gives GNA three jobs, and V2 deepens all three:
1. **Audio and speech AI for Klangkerne**: noise, wake word, speaker ID, acoustic context (tile page).
2. **The standing watch**: "microwatt-class signal classification — telemetry, audio events, sensor streams — so prediction never sleeps even when the LPNPU does" (Thread Director page).
3. **Always-on speech recognition** (hub: "GNA handles always-on speech recognition").

## 1a. V1 technologies, all carried into V2 unless a V2 item supersedes them

Francis (Dec 18): every V2 doc carries its V1 technologies, including node and core architecture, unless V2 supersedes them. Superseding items are proposals and were rejected on Dec 18, so until Francis approves a replacement the V1 entry stands as written.

| V1 technology (verbatim source) | V2 status |
|---|---|
| GNA 5.0, "Gaussian and neural inference co-processor" (tile page) | Carried |
| Intel 14A-E, "enhanced for minimum leakage" (tile page) | Carried; locked node, unchanged |
| "GMM + DNN Dual Pipeline" (tile page) | Carried. T3 (GMM as a serial voice gate) would change it: rejected, so the dual pipeline stands |
| Precision "INT8, BF16" (tile page) | Carried; INT4 and INT2 were additions (rejected) |
| "GMM (Gaussian Mixture Model), 1D Convolution, 2D Convolution" (tile page) | Carried |
| "Vision inference for audio-visual context detection" (tile page) | Carried in full. T12 would limit it to calls: rejected |
| "Klangkerne integration", "Klangkerne tile (direct coupling on uncore)" (tile page); "Direct hardware path to Klangkerne" (hub) | Carried as V1 states it; placement is a Francis question (V1-AUDIT B3) |
| "OpenVINO 5.0 GNA Plugin (optimized kernel library)" (tile page) | Carried |
| "Neural Noise Cancellation", DNN models (tile page) | Carried; T5 Echo-Free Capture adds to it (rejected) |
| "Wake-Word Detection", "waking the CPU only when activated" (tile page) | Carried; the GNA-vs-LPNPU split for wake-on-voice is a Francis question (V1-AUDIT B2) |
| "Speaker ID & Separation", "personalization without high power cost" (tile page) | Carried; T6 Only You adds to it (rejected) |
| "Acoustic Context Awareness: office, car, outdoors, music playback … to tune processing parameters dynamically" (tile page) | Carried as stated; T11 (HWTD telemetry) adds to it (rejected) |
| "always-on speech recognition" (hub) | Carried; T7 captions add to it (rejected) |
| "HW Offload / Zero CPU Cost", "no CPU in the loop" (tile page, hub) | Carried |
| "Max Power (Active) 45 mW", "Idle Power <1 mW", "Sub-mW" (tile page) | Carried; V2 figures were rejected |
| "Peak Throughput" 4–8 TOPS by series (SKU pages) | Carried; V2's ~2 TOPS was below it and is withdrawn |
| TD co-pilot: "pre-filters low-rate telemetry streams", "standing watch", "GNA Assist", "Predictive AI Co-Pilot (LPNPU + GNA)" (Thread Director page) | Carried; T8 Watch core adds to it (rejected) |
| "SUPERSAVER … LPNPU + GNA managed" (hub) | Carried |
| "Intel® Smart Sound Technology … accelerated by the GNA tile" (SKU pages) | Carried |

## 2. V2 in one paragraph

GNA 5.0 V2 listens for **under 30 µW** in a quiet room, more than 30× under V1's "<1 mW". It does that by hearing before it samples: an analog sound detector keeps the ADC off until something is there, and every model sits on a 06E IGZO gain-cell die stacked on the tile, which holds its data at near-zero cost, so nothing leaks while it waits. When sound arrives it runs a cascade (energy, V1's GMM voice gate, wake word, commands) at about **0.3 mW**. A four-mic call with echo cancellation, noise suppression and an "only you" voice filter runs at about **1.4 mW**. With the 45 mW ceiling barely touched, GNA also writes down what it hears: **live captions on the tile at about 1.45 mW**, which delivers the hub's "always-on speech recognition" without waking an NPU. GNA itself stays on 14A-E, unchanged. The stack's footprint is **~7.1 mm²**, inside the X9 floorplan's existing 8.7 mm² GNA slot.

## 3. Spec sheet

| Item | V1 | V2 (proposed) |
|---|---|---|
| Headline | "The Engine That Never Sleeps" | Francis leads the V2 headline; no proposal here |
| Node, placement | 14A-E; tile page says "Klangkerne tile (direct coupling on uncore)", hub says "Direct hardware path to Klangkerne" | As V1 (§0) |
| Precision | INT8, BF16 | Kept; INT4 and INT2 added for resident models |
| Operations | GMM, 1D conv, 2D conv; "GMM + DNN Dual Pipeline" | Kept, dual pipeline in parallel (§0) |
| Peak compute | 4–8 TOPS by series (SKU pages) | As V1 (§0); ~2 TOPS withdrawn |
| Max active | 45 mW | 45 mW, kept as the ceiling |
| Quiet-room idle | <1 mW | **~28 µW** tile (+18 µW mic) |
| Listening for the wake word | — | **~0.29 mW** tile (+0.15 mW mic) |
| Four-mic call | — | **~1.4 mW** |
| Live captions | — | Withdrawn: above V1's "sub-milliwatt" (§0) |
| Latency | not stated | noise path <5 ms mic to ear; wake word <50 ms; speaker ID <200 ms; captions <250 ms word to text |
| Memory | not stated | 2.5 MB SRAM working set on the GNA die + 21 MB IGZO on a stacked 06E die (audio set 4.1 MB, captions 17 MB) |
| Area | not stated | 14A-E GNA die ~2.7 mm² under a ~7.1 mm² 06E IGZO die; footprint ~7.1 mm² in the 8.7 mm² slot |
| Cores | — | 6 kinds, all HWTD-gated (T9) |
| Software | OpenVINO 5.0 GNA plugin | Kept |

## 4. Technologies (all PROPOSED, product voice)

Each entry: what it is, the figure, and what it is based on.

**T1. Hear-Before-Sample front end.** An analog energy and voice detector on 14A-E's MIM capacitors watches the microphone before any ADC runs. The ADC and every digital core stay off until sound crosses the threshold. The microphone itself sits in wake-on-sound mode. Figure: quiet-room tile power ~28 µW (detector 5, always-on domain 10, 64 KB retained state 13). Onset loss under 1 ms: the mic reaches normal mode within 200 µs. Based on Aspinity's analog detect-before-digitise (AML100, always-on system under 100 µA) and the Vesper VM1010 wake-on-sound mic (10 µA).

**T2. Weight Shelf (IGZO, stacked).** A 06E die carrying one layer of the IGZO 2T0C gain cell, the cell already decided for Kache's 06E tiers and the LPNPU's Warm Shelf, is hybrid-bonded on top of the 14A-E GNA die. It holds every model while GNA waits, and the GNA's SRAM is simply switched off. On sound, the active set is copied into the compute-in-memory SRAM in about 4 µs for about 16 µJ. Refresh costs ~0.0002 µW at 25 °C and ~0.18 µW even at 1 s hot retention. Figure: removes the ~0.4 mW SRAM leakage that set the combined thread's 0.6–0.8 mW idle. No node changes: 14A-E is untouched, and 06E uses only its decided cell. A newer-node die bonded onto a 14A-E die is how V1 already builds Klangkerne (04A SoRT on the 14A-E base die). Based on imec IGZO 2T0C (>10³ s retention, BEOL-stackable) and the Kache and LPNPU V2 figures (0.4 pJ/bit planning read).

**T3. Listening Cascade (GMM revived).** Four stages, each waking the next: analog energy (T1) → V1's GMM voice gate (20k-parameter class, 0.1 µW) → wake word (300k INT8, 1.4 µW) → commands (4M INT2, 4.6 µW) → event to the LPNPU Sentinel. V1's "GMM + DNN Dual Pipeline" becomes the gate that keeps the DNN asleep through non-speech sound. Based on V1's GMM path and Xylo Audio 2 (291 µW keyword spotting) as the bar GNA beats.

**T4. Charge-domain compute-in-memory cores.** The multiply-accumulate happens as charge sharing on capacitors beside the SRAM weight cells. Figure: ~44 TOPS/W INT8, ~2 TOPS at 45 mW, two cores of ~1 TOPS. Carried from the combined thread. Based on EnCharge and the Princeton charge-domain line; PSCNN (886 TOPS/W digital CIM keyword spotting) shows the headroom.

**T5. Echo-Free Capture.** A joint echo and noise model (2M INT4, 2 ms frames, 45 µW) uses Klangkerne's sample-aligned speaker reference (Klangkerne V2 K5, proposed there). Every capture, whether a call, dictation or the wake word, stays clean while music or a game plays. Noise path <5 ms mic to ear, carried. Based on DTLN-aec (1.8M params at 8 ms shift) and RNNoise (88k weights).

**T6. Only You.** A target-speaker filter (2.2M params at INT4, 10 µW) uses the speaker-ID template enrolled on GNA to keep only the owner's voice in a call, a step past V1's "Speaker ID & Separation". Templates never leave GNA's memory. Based on Google VoiceFilter-Lite (2.2 MB, streaming).

**T7. Live Captions on GNA.** A 34M-parameter streaming speech model at INT4 sits in 17 MB of the IGZO shelf (T2) and streams through a dedicated weight-streaming core, four 20 ms frames per weight pass to match its 80 ms look-ahead. Figure: ~1.45 mW total, 1.7 Gb/s IGZO read across the bond, <250 ms word to text. That is V1's "always-on speech recognition" done on the tile, with the 1.4 W LPNPU left asleep. Text stays on the tile until an app asks for it. Based on Moonshine streaming tiny (34M, 4.49% WER LibriSpeech clean).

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
| Live captions | 1.45 mW | 0.15 mW | listening + T7 |
| Max active | 45 mW | — | V1 ceiling |

V1's "<1 mW" idle is beaten by ~36×; every mode stays under V1's 45 mW. The microphone ADC (0.2 mW per channel, assumed) is now the largest item when listening.

## 6. Area (fits the existing slot)

| Die | Block | mm² |
|---|---|---|
| 14A-E GNA (bottom) | Logic and CIM macros | 2.00 |
| | 2.5 MB SRAM working set | 0.59 |
| | Analog front end, 4 channels | 0.15 |
| | **GNA die** | **2.74** |
| 06E shelf (top) | IGZO, 21 MB at ~0.03 µm² per cell, one layer | **7.10** |
| Stack | **Footprint** | **~7.1** (floorplan slot 8.7) |

The combined thread proposed cutting the slot to 2.6 mm². This report uses the slot instead, so the floorplan does not change. Without T7 the shelf holds only the 4.1 MB audio set (~1.4 mm²), the footprint is the 2.74 mm² GNA die, and the cut stays available.

## 7. V1 conflicts (no defaults taken; V1 positions per §0)

| Conflict | Status |
|---|---|
| Wake-on-voice on the LPNPU (LPNPU page, all SKU pages) vs "Wake-Word Detection" on GNA (tile page, hub) | Both carried as V1 writes them; the split is Francis's |
| "Klangkerne tile (direct coupling on uncore)" (tile page) vs GNA listed apart in SKU lithography | V1 tile-page wording carried; Francis's |
| 45 mW (tile) vs <100 mW typical (SKU generator) | Tile page wins: 45 mW max |
| Idle ledger books the GNA wake path at 0.1 mW | Under V1's "<1 mW"; no change proposed |

## 8. What has to come true

1. The 06E IGZO cell reaches ~0.03 µm² stacked (the LPNPU thread's assumption) and holds at least ~1 s at 85–125 °C (the open 06E retention gate). At twice the cell area the shelf is ~14 mm², over the slot, and T7 would need a second IGZO layer.
2. An analog detector on 14A-E reaches about 5 µW with a false-wake rate low enough that the ADC stays off in a quiet room.
3. Charge-domain CIM holds ~44 TOPS/W INT8 on 14A-E with temperature calibration triggered by HWTD.
4. A 34M streaming model reads well at INT4 and holds its accuracy when its weights stream four frames at a time.
5. IGZO read at the Kache planning figure of 0.4 pJ/bit, plus at most 0.08 pJ/bit across the hybrid bond (sets the captions power).
6. Klangkerne's K5 reference path (proposed on that thread) has fixed, known delay.

## 9. Questions for Francis

1. Wake-on-voice split: the LPNPU (LPNPU page, SKU pages) or the GNA's "Wake-Word Detection" (tile page, hub), or both as V1 writes it? No default taken.
2. Placement: inside the Klangkerne tile (tile page) or a tile of its own beside it (SKU lithography list)? No default taken.

## 10. Rules applied

HWTD gates everything (no envelope gating). 30-year design life with ageing monitors and SRAM upset counters reporting to HWTD; no runtime derating, no spare cores. ECC and scrub on SRAM and IGZO. Security at zero cost: audio, templates and caption text stay on the tile; SRAM and the IGZO shelf lose their contents on a power-cut, and the shelf is refilled from storage at boot. Speaker templates on the shelf sit behind the PSM key (TME-MK covers main memory, not this on-tile store). No page plans, no SKU pages.

## 11. Weight store after Francis's MRAM ruling (Dec 18)

Francis: "14a-e is the MOST locked since it's an already existing Intel node. Find another solution, or move to another node which may be more receptive of the change." Options compared (`budget.py`):

| Option | Quiet room | Captions | Area | Every family? | Verdict |
|---|---|---|---|---|---|
| **B. 06E IGZO shelf die stacked on the 14A-E GNA (default)** | 28 µW (28.3 hot) | **1.45 mW** | footprint 7.1 mm² | yes | No node change. Same cell as Kache and the LPNPU shelf |
| A. Whole GNA moved to 06E, IGZO in its own BEOL | ~28 µW | ~1.45 mW | ~7.1 mm² | yes | Changes V1's "Intel 14A-E" node spec, and the mic ADCs, MIM caps and SoundWire stay on 14A-E (roster) anyway |
| C. Borrow Kache's IGZO tiers or the LPNPU shelf | ~28 µW | ~1.45 mW, with Kache awake | none | **no** | Atom has no Kache; i500 has no LPNPU; the LPNPU shelf is full with its own 8 MB |
| D. No new memory: SRAM off, reload from main memory | 92 µW (wake-word set kept in SRAM) | 1.6 mW from ZAM; 5.9 mW from Atom's LPDDR6X | none | yes | Fallback. Keeps the memory system awake during captions |

B keeps every figure but one: captions drop from 2.3 to 1.45 mW, because an IGZO read (0.4 pJ/bit) costs less than the MRAM read assumed before (1 pJ/bit). What changes is that the shelf is not non-volatile: it needs refresh and empties on a power-cut.
