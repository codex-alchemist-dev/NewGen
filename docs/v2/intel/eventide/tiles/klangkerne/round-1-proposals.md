# Klangkerne V2 round 1: proposals (awaiting coordinator check, then Francis)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status of every item: **Proposed, awaiting Francis.** Nothing here is decided.
Each item names the V1 line it builds on (v1-framing.md), its precedent, its cost and what must come true. Items run from the most grounded to the boldest. Area and power figures marked "estimate" are this thread's estimates, not derived from a model; physics checks belong to the coordinator.

Klangkerne's V1 identity stays the frame: "The base of Eventide's audio stack — DSP first, ray tracing bonded on top.", "the codec that ended codecs", "The shortest distance between app and ear.", and "nothing wakes unless it is addressed."

## Purpose check (Francis rule: follow V1, add detail, improve, never change the point of the tile)

Klangkerne's V1 point: the in-package audio DSP base die that ended the external codec, with the shortest path from app to ear, B&O tuning, and Hallraum output fidelity; SoRT ray tracing bonded on top.

| Item | Kind | Shifts the point? |
|---|---|---|
| K1 Klang Cores | Detail of V1's "mixer/DSP grid" | No |
| K2 Deadline scheduling | Detail of "nothing wakes unless it is addressed" | No |
| K3 Micro-block raw path | Detail that explains V1's 1.0 ms mixer path | No |
| K4 Partitioned convolution | Detail of V1's "convolution engines" | No |
| K5 Echo reference tap | Improvement on V1's GNA coupling | No |
| K6 Speaker Guard | Improvement to Hallraum output fidelity (speakers) | No |
| K7 Speaker crosstalk cancellation | Improvement to V1's crosstalk correction, extended to speakers | No |
| K8 Room Fit | Improvement: Tiefton's modal correction applied to the real room | No, minor extension of Tiefton's input |
| K9 Haptics | Adds a non-audio output | **Flagged: borders on a new job for the tile. Recommend parking unless Francis wants it.** |
| K10 S-Master Drive | Detail that makes V1's "No External Codec" and analog specs true | No |
| K11 Full object counts | Improvement on V1's Atmos/DTS:X numbers | No |
| K12 Audio clock master | Improvement on V1's "shortest distance" and jitter protection | No |
| K13 Tiefton Live | Improvement: answers V1's stale-bake debt in Tiefton's own form | No |

---

### V1 contradiction flags (after full re-read of Sonoral and AcoustX, Dec 17)
- **K8 Room Fit, SoRT tracing candidate rooms "as a lower HWTD class"** (agreed with SoRT V2) contradicts Sonoral: "SoRT never arbitrates: its scheduling domain is the audio block, alone, always." Fix proposed: candidate-room traces run only when no AcoustX title holds SoRT (the TE is otherwise ungated idle), never as a second class beside live audio; or the fit runs on Klang Cores alone.
- **SoRT's S8 short-block mode (64 samples, 1.33 ms)**, which round-2 §6 builds on, changes V1's stated contract "an impulse-response update is due every 2.67 ms" and "IR lands within one audio block". Fix proposed: 2.67 ms stays the default contract; short-block is an opt-in listener.h mode. The 3.7 ms waterfall applies only in that mode.
- **K1 Klang Cores** must keep V1's four named power domains ("mixer/DSP · TE+DU · BDU+IRA · Hallraum"); per-core gating sits inside the mixer/DSP domain, it does not replace the four.
- No other proposal contradicts V1.

## K1. Klang Cores: the DSP grid as scalable audio cores
- **What.** V1's "mixer/DSP grid" becomes an array of identical audio DSP cores (wide-SIMD, VLIW, 24/32-bit fixed point plus FP32), each with its own small local memory, power gate and clock. HWTD places every audio stream, effect chain, Atmos/DTS:X render and Tiefton bank on cores as jobs, gates idle cores, and adds cores to a job when a mix grows. The fixed-function engines (K4 convolution, Tiefton biquads, FIR inversion) are also built as repeatable units that HWTD schedules the same way.
- **V1 check.** V1 names a "mixer/DSP grid" and "FDN and convolution engines" but gives no core count, no structure and no tier scaling; the Klangkerne SKU section is identical on every SKU. HWTD scheduling each unit independently, with any unit running its own work whenever the OS needs it, is V1 behaviour since day 1 (Francis, Dec 17); K1 does not claim that as new. New here is only the grid's inner structure as identical cores.
- **Why.** "Scalability through cores": audio load ranges from one notification sound to hundreds of objects, studio chains and several zones. A core array lets HWTD wake exactly as much DSP as the moment needs.
- **Precedent.** Intel's own audio DSP block (Smart Sound / ACE, Xtensa-based DSP cores running the open SOF firmware); Cadence HiFi 5 audio DSP; Qualcomm Hexagon ADSP; Sony PS5 Tempest Engine (a modified GPU compute unit dedicated to 3D audio).
- **Cost.** Estimate 0.3–0.5 mm² per core on 14A-E including local memory; 8 cores ≈ 3–4 mm² of the 18 mm² die. One die design for all SKUs; tier differences come from how many cores HWTD wakes, not from fused-off silicon (count is Q9).
- **Must come true.** An HWTD audio job class with hard deadlines (K2); one core's wake time well under one audio block.

## K2. Deadline scheduling for audio in HWTD
- **What.** Every audio stream carries its own deadline (its block period). HWTD runs earliest-deadline-first across the Klang Cores and sets each core's clock and voltage so its job finishes just before the deadline, then gates it until the next block. A miss is treated as a fault (V1: "a miss is an audible glitch").
- **V1 check.** V1 states the 2.67 ms SoRT block deadline and "nothing wakes unless it is addressed". HWTD scheduling every unit independently is V1 behaviour since day 1 (Francis, Dec 17), not new. K2 adds only detail: the deadline-first policy HWTD uses for audio jobs with different block sizes.
- **Precedent.** Linux SCHED_DEADLINE (EDF); PipeWire's graph scheduling by quantum; deadline-driven DVFS in phone audio DSPs.
- **Cost.** HWTD logic only. Fine clock and voltage steps need Q7 (micro-steps on 14A-E).
- **Must come true.** Per-job cycle estimates good enough that the guard band stays small.
- **Coordinator ruling (Dec 17).** Nodes are locked: K2 does not propose any 14A-E electrical change. It uses whatever clock and voltage steps 14A-E already has; extending the 04A/06E micro-steps is a Francis question (Q7, in his report).

## K3. Micro-block raw path
- **What.** The raw path (mixer → Hallraum) runs in small blocks (8–32 samples) or per sample, separate from the 128-sample SoRT block. Monitoring, music production and system sounds get sub-millisecond mixer latency; the ray-traced path keeps its 2.67 ms contract.
- **V1 check.** V1 gives raw mode as "Mixer / DSP path 1.0 ms", which is shorter than one 128-sample block (v1-conflicts #12). This item states how the 1.0 ms is reached. It makes V1's number concrete; it does not change it.
- **V1 line it makes true.** "Raw mode — for titles that never invoke SoRT — closes the same distance in 2.9 ms" with "Mixer / DSP path 1.0 ms" (round-2-numbers.md §4).
- **Precedent.** RME TotalMix FX hardware mixer; Universal Audio Apollo console DSP (low single-digit ms round trip with plug-ins); Cirrus/TI codecs with per-sample DSP sidetone paths.
- **Cost.** Scheduling overhead per small block on the Klang Cores; no new hardware.
- **Must come true.** Hallraum's 1.9 ms stage also supports a low-latency profile, or the raw total stays near 2.9 ms (Q11).
- **Coordinator ruling (Dec 17).** v1-conflicts #12 is only consistent if this micro-block path exists. K3 and conflict #12 stand or fall together.

## K4. Zero-delay partitioned convolution units
- **What.** V1's "convolution engines" are built as fixed-function partitioned-convolution units: a direct FIR head of 64–128 taps per channel, then uniform partitions, then non-uniform partitions of growing size for the tail (Gardner 1995; coordinator-checked Dec 17). Long impulse responses (seconds of real-room reverb, full-length measured IRs, SoRT's assembled IRs) run with no added input-to-output delay.
- **V1 check.** V1 names "FDN and convolution engines" and a "2,048-tap staging buffer" (SoRT IRA) but not the method or maximum IR length. New detail.
- **Precedent.** Gardner, "Efficient convolution without input-output delay" (JAES 1995); non-uniform partitioned convolution used in convolution reverbs (Altiverb, Waves IR) and game engines.
- **Cost.** A 2-second IR at 48 kHz is 96,000 taps: about 4.6 GMAC/s per channel direct, versus tens of MFLOP/s partitioned (estimate). FFT datapath plus partition memory streamed from ZAM. Estimate 0.5–1 mm² for a unit.
- **Must come true.** ZAM bandwidth for long-IR partitions stays small next to other clients (it is a few MB/s per channel).
- **SoRT handoff (agreed with SoRT V2, Dec 17).** One parametric IR per block (delay taps + per-band gains) staged in V1's 2,048-tap IR Assembler, every 2.67 ms or 1.33 ms in short-block mode. SoRT flags which tap range changed (early, late or both); Klangkerne re-transforms only the changed partitions and owns the crossfade. Load numbers: round-2-numbers.md §3.

## K5. Echo reference tap for every capture
- **What.** Klangkerne hands GNA the exact final signal sent to each speaker, sample-aligned, as an echo-cancellation reference. Every microphone capture (calls, dictation, wake word) is echo-free while music or a game plays. When speaker feeds are strongly correlated, a small decorrelation stage keeps the canceller converging.
- **V1 check.** V1 GNA does "acoustic noise suppression" with "results fed directly to the Klangkerne"; the reverse path (speaker reference to GNA) is not stated. Credit: overnight research AUD1 (rank 4).
- **Precedent.** Windows requires a loopback stream for AEC; Windows Voice Clarity runs AEC/NS on the CPU today; phone audio DSPs run AEC on-chip.
- **Cost.** A reference path between two existing tiles, plus decorrelation on a Klang Core. Overnight estimate: AEC 0.08–4.2 mW on a laptop part.
- **Must come true.** GNA's location is settled (Q3); the path's added delay is fixed and known.

## K6. Speaker Guard in Hallraum
- **What.** Hallraum protects the built-in speakers: current and voltage sensing on each speaker, a live excursion and voice-coil temperature model, and a limiter driven by that model instead of a fixed safe level. Small laptop and phone speakers play louder and lower without damage. Per-model speaker calibration is signed through the PSM so software cannot override it.
- **V1 check.** V1 Hallraum covers headphones and earbuds ("whatever transducer is actually on your head"). The wH105 page credits Klangkerne with "Driver-Aware DSP … thermal state and excursion of each driver" inside the headphone. Built-in speaker protection on the APU tile is new. Credit: overnight AUD2.
- **Precedent.** TI smart amplifiers with I/V sense (e.g. TAS2764); Apple's host-side speaker protection; TI technical articles on smart amplifiers (e.g. SSZT700, SSZT848) describe roughly doubling loudness from small speakers with protection (about +3–6 dB; paraphrase).
- **Cost.** Sense inputs from the amplifier and a model per speaker on a Klang Core (estimate under 1 mW). Signed models fit the zero-cost security rule.
- **Must come true.** The amplifier stage reports current and voltage (on-die per K10, or via a smart amp).

## K7. Sweet Spot Follow: head-tracked crosstalk cancellation on speakers
- **What.** A Hallraum stage that cancels the crosstalk between left speaker and right ear (and the reverse), steered by the listener's head position. Full binaural rendering, SoRT's included, reaches the listener over the built-in speakers, not only headphones, and the sweet spot moves with the head.
- **V1 check.** V1's B&O Spatial Audio Engine is "interaural crosstalk correction … optimized for headphone reproduction". Speaker crosstalk cancellation with head tracking is new. Credit: overnight dossier 19, S5.
- **Precedent.** BACCH filters (Choueiri, Princeton); Apple MacBook spatial audio on built-in speakers; head-tracked XTC in research.
- **Cost.** A 2×2 filter set updated per head pose on a Klang Core. Head pose from the IPU always-on path (dossier estimate ~1 mW).
- **Must come true.** Head pose arrives within a few ms; speaker placement per chassis is calibrated at the factory.

## K8. Room Fit: Tiefton for the real room
- **What.** The machine plays a short sweep, records it on its microphones, extracts the room's impulse response and fits the room's low modes and per-band absorption. Hallraum uses the fit for room-correct speaker EQ, and Tiefton's resonator bank uses the fitted modes for the real listening room, not only for game rooms baked offline.
- **V1 check.** V1 Tiefton modes come from "an offline FEM solve … per reverb zone" for content. Measuring the actual room is new. Credit: overnight dossier 19, S4. **Ownership (agreed with SoRT V2, Dec 17):** Klangkerne owns the measurement and the fit; it reads SoRT's .ablx proxy directly from bLLC, and SoRT traces candidate rooms Klangkerne hands it as a lower HWTD class.
- **Precedent.** Sonos Trueplay; Apple Room-Aware EQ; Dirac Live room correction.
- **Cost.** About 1 s of measurement; a small least-squares fit on a Klang Core or the LPNPU.
- **Must come true.** Mic and speaker responses are known per chassis (same factory calibration as K6).

## K9. Haptics on the audio path (flagged: may change the point of the tile, recommend parking)
- **What.** Klangkerne drives haptic actuators (trackpad, controller, phone body) as audio-rate waveforms, mixed and timed with sound. Low-frequency parts of SoRT's impulse responses can drive spatial haptics, so a hit from the left is felt from the left. B&O tunes the mapping.
- **V1 check.** Not in V1. Credit: overnight B6/AUD3.
- **Precedent.** Sony DualSense audio-driven haptics; Apple Taptic Engine; Cirrus Logic CS40L-series haptic drivers.
- **Cost.** A haptic job class on the Klang Cores plus an actuator-amplifier interface (overnight estimate ~0.2–0.3 mm²); the power stage stays off-package.
- **Must come true.** Haptic actuators on the platform; an AcoustX or Sonica call for haptic content.

## K10. S-Master Drive: a quiet, fully digital analog stage
- **What.** The output stage that makes "No External Codec" true. Klangkerne generates a closed-loop, noise-shaped PWM stream and drives the headphone and line outputs through a full-digital amplifier, in the Sony S-Master lineage. The stage sits in an isolated corner of the base die: its own regulator, its own low-jitter audio clock, guard rings and deep-trench isolation, backside power for a quiet rail. The output stage runs from a charge pump or boost rail of about 4 V; 200 mW into 32 Ω needs about 3.58 V peak (coordinator check: a bridge-tied load from a 1.8 V rail gives only 1.8² ÷ (2 × 32) ≈ 50 mW). A balanced 4.4 mm output (Sony Pentaconn) fits the lineage. The >125 dB figure from a logic tile is a stretch, stated as an estimate.
- **V1 check.** V1 states "analog output on one tile", "No External Codec", ">125 dB", "200mW @ 32Ω", "<100Ω". It does not say how. v1-conflicts #13 and #14 explain why this needs a stated route.
- **Precedent.** Sony S-Master HX full-digital amplifier in Walkman players; ESS and Cirrus DACs with class-G/H headphone stages; bridge-tied loads in balanced portable players; 14A-E accepted items G2 (Omni MIM), G3 (quiet rail via backside power), G4 (high-Vt analog set).
- **Cost.** Estimate 1–2 mm² for modulator, charge pump, output devices and isolation (estimate).
- **Must come true.** Output devices that tolerate the ~4 V rail (stacked devices or a high-voltage option). No 14A-E electrical change is proposed here, since the nodes are locked; whether 14A-E has such devices is for Francis's report. Fallback: an external amplifier (Q8), which would weaken "No External Codec".

## K11. Atmos to the full object count
- **What.** The hardware Atmos and DTS:X renderers take the full object counts of the cinema formats (Dolby Atmos cinema: up to 128 audio tracks), not V1's "up to 32 discrete audio objects" for DTS:X and "up to 7.1.4" for Atmos. Rendering targets any speaker layout, headphones (through Hallraum) and the K7 speaker path.
- **V1 check.** V1 numbers are quoted above. Raising them is new.
- **Precedent.** Dolby Atmos cinema (128 tracks); Atmos Renderer in DAWs at 118 objects plus a 10-channel bed.
- **Cost.** More Klang Core time when many objects are active; zero when they are not.
- **Must come true.** Licensing terms with Dolby and DTS allow full-count hardware rendering on a consumer part.

## K12. Klangkerne as the system's audio clock master
- **What.** Klangkerne owns one low-jitter audio clock for the whole package. Display, I/O, Killer S1 wireless audio and SoRT all time-stamp audio against it, so lip-sync, multi-zone playback and wireless headsets stay sample-aligned without resampling. A direct Killer S1 → Klangkerne path carries wireless headset audio and head pose without crossing the OS.
- **V1 check.** V1 has "Klangkerne Protocol … Jitter-protected" on the I/O tile and wH105's "Wi-Fi 7 Direct … sub-2 ms". A package-wide audio clock and the direct S1 path are not stated. Credit: overnight XB6.
- **Precedent.** Apple's audio clock domain in Core Audio; AVB/Milan gPTP media clocks; Qualcomm XPAN (lossless audio over Wi-Fi).
- **Cost.** One audio PLL (twin at the choke point per the reliability rule) and time-stamp registers in the client tiles.
- **Must come true.** The client tiles accept the time stamps; the Wi-Fi link meets its latency (overnight XB6 keeps sub-2 ms as uncertain: shipping Wi-Fi audio is about 42 ms).

---

## K13. Tiefton Live: event-driven modal re-solve
- **What.** When geometry changes (a door opens, a wall breaks), Klangkerne re-solves the affected zone's low modes on the Klang Cores and swaps the new frequencies, Q and gains into Tiefton's resonator bank, cross-faded over a block. Cheaper tier: bake a few discrete states per zone (door open / closed) and interpolate. SoRT parked its live wave solver; this keeps Tiefton's modal form and answers V1's own debt ("Fully dynamic geometry … inherits stale acoustic proxies until the next bake").
- **V1 check.** V1 Tiefton is a bake ("About four seconds of bake per zone"). Runtime updates are new. Purpose check: improves Tiefton, does not change it.
- **Sizing (estimate, for coordinator check).** 100 m³ room, 200 Hz top, mesh spacing λ/6 ≈ 0.29 m → about 4,200 nodes. A Lanczos solve for 48 modes: about 100 iterations of a sparse mat-vec (~0.1 MFLOP each) plus re-orthogonalisation (~40 MFLOP) ≈ 50 MFLOP, a few ms on one DSP core. Run on events, not per block. Compare SoRT's live wave solver at about 38 M cell updates per simulated second, continuously.
- **Correction (round 8):** 48 modes reach only about 140 Hz in 100 m³; the round 8 K19 bank (discrete modes below the Schroeder frequency + cluster resonators) replaces this sizing.
- **Precedent.** Lanczos eigen-solvers in FEM modal analysis; Microsoft Project Acoustics (baked wave simulation); modal room models in game audio.
- **Cost.** Klang Core time on geometry events; mesh data streamed from ZAM or Kache.
- **Must come true.** SoRT or the game reports geometry-change events (shared with SoRT's dynamic-proxy work); a coarse mesh gives modes close enough to the full bake.

## Considered, not proposed
- **Moving the Klang Cores to 06E.** 06E is the efficiency node and the DSP is always-on, but Klangkerne's 14A-E assignment is part of the approved node assignments; raised as Q10 instead of proposed.
- **Wave Lane (live low-frequency wave solver).** Overnight dossier 19 S1. It targets SoRT and Tiefton together; listed for the SoRT thread (Q2).
- **A neural acoustic field replacing Tiefton.** Breaks V1's deterministic, feature-uniform contract and needs per-scene training.
- **Hardware mic-mute and privacy indicator on Klangkerne.** Costs area; per the zero-cost security rule it is listed as awaiting Francis (Q12), not added.

**Family correction (round 17, Dec 18):** Atom and Atom Ultra have no ZAM and no Kache Kore (LPDDR6X only); Core i500 has no ZAM (DDR6) and no NPU. K8 reads the .ablx proxy from LPDDR6X on Atom, and its fit runs on a Klang Core on every family. K4 and K13 stream from the family's main memory. See round-17.md F4, F6, F11.
