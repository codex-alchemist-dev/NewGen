# Klangkerne V2 round 3: a 130 dB on-tile headline, convolution pushed further, K14–K15

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: **Proposed, awaiting Francis.** Figures are this thread's estimates for the coordinator's check unless a source is named. Every item passes the V1 purpose check (it adds detail to, or improves, the audio DSP base die's job). Nothing changes the point of the tile.

## 1. Noise floor: 130 dB stated, about 135 dB design point

Full scale stays 2.53 V rms (200 mW into 32 Ω). Floors at that full scale:

| Stated DR | Noise floor |
|---|---|
| 125 dB | 1.42 µV |
| 130 dB | 0.80 µV |
| 135 dB | 0.45 µV |

| Term | Round 2 §8 (µV) | Round 3 (µV) | Lever |
|---|---|---|---|
| Output stage | 0.6 | **0.3** | Four interleaved class-D loops per channel (multiphase, as in VRMs), on a 3-level flying-capacitor bridge. Uncorrelated loop noise averages down by √4 = 2. Ripple cancels between phases, so the output filter and feedback network can use lower impedances: about 250 Ω feedback resistors (0.29 µV over 20 kHz) instead of about 1 kΩ (0.57 µV). The chopper-stabilised integrator from round 2 stays. |
| Digital coupling | 0.3 | **0.2** | The analog island sits on the part of the 18 mm² base die **outside the 7.2 mm² SoRT footprint**, so no 04A digital logic is stacked above it. Plus the round-2 deep-trench ring, own supply bump, and Klang Core clocks phase-locked to the PWM carrier. |
| Supply and reference | 0.3 | **0.2** | Cascaded LDOs after the class-G pump (PSRR of the two stages multiplies). The voltage reference gets an RC filter on Omni MIM capacitance, taking reference noise to tens of nV. |
| Jitter | 0.1 | **0.05** | Audio PLL at **≤50 fs rms** (jitter-cleaner class) |
| **Root sum of squares** | 0.74 → 130.7 dB | **≈0.42 µV → ≈135.6 dB** | |

**Stated figures (proposed).**
- **Headline: ≥130 dB dynamic range on the tile**, with a ~135 dB design point, so the headline carries about 5 dB of margin.
- THD+N target stays ≤0.003% at 200 mW. The multilevel bridge should do better, since it produces less switching distortion.
- **Fallback ladder:** 130 dB (headline) → 125 dB (round 2 levers only) → 120 dB (round 1). The external line output carries the figure if the tile falls short.

**For scale (real parts).**
- ESS ES9039PRO, a discrete flagship DAC chip: 132 dB per channel in 8-channel mode, 140 dB in mono mode (datasheet v0.3.2).
- A 130 dB headline on a logic tile with no external codec would put Klangkerne at discrete-flagship level. This builds on V1's "Studio Monitoring … zero external codec coloration".

**Costs over round 2.**

| Lever | Area | Power while playing |
|---|---|---|
| Four interleaved loops | +0.2–0.3 mm² | +1–1.5 mW |
| Placement outside the SoRT footprint | 0 | 0 (floorplan only) |
| Cascaded LDO | +0.05 mm² | ~+2% at the 200 mW peak, about +5 mW |
| Reference filter (Omni MIM) | +0.05 mm² | 0 |

- **Totals vs V1:** about **+0.6–1.1 mm²** on the 18 mm² die, and about +2.5–3.5 mW while playing.
- **Peak:** about 280 mW drawn for 200 mW delivered, about 72% efficient.
- **Idle:** unchanged. The analog island is gated.

**Must come true.**
- Everything from round 2: output devices for the ~4.2 V bridge, and deep-trench isolation on 14A-E. Both are for Francis's report; no node change is proposed.
- The flying-capacitor bridge's capacitors fit in Omni MIM or in the package.
- A transistor-level design confirms the four allocations.

## 2. K4 pushed further: frequency-domain mixing and the longest IRs

**What's new.** Sources that share an ear are summed in the frequency domain, before the inverse FFT.
- Each source still needs its forward FFT and its spectral multiplies (IR × HRTF).
- Only **one inverse FFT per ear per partition** is needed, instead of one per source.

**Per-source cost, 2,048-tap SoRT IR, 128-sample partitions on FFT-256** (round-2 §3 basis):

| Method | MAC-equivalent per sample per ear |
|---|---|
| Round 2 | ≈230 |
| Round 3 (inverse FFT shared) | ≈150 |

**Fold the HRTF into the IR.** The BDU's per-ear fork already gives per-ear paths. The 256-tap HRTF (round-2 direct cost ~3 mW at 64 sources) is multiplied in the spectral domain into the same partitions, so its separate cost disappears.

**Totals at 2 pJ/MAC** (the overnight assumption, unverified):

| Tier | Round 3 | Round 2 (conv + HRTF) |
|---|---|---|
| Core 500 (64 sources) | **≈1.8 mW** | ~5.8 mW |
| Laptop (128) | **≈3.7 mW** | ~11 mW |
| Xeon 500 (256) | **≈7.4 mW** | ~22 mW |

**Longest IRs Klangkerne should take** (beyond V1's 2,048-tap staging):
- **Real-room IR (K8 Room Fit), 2 s = 96,000 taps per channel.** Non-uniform partitions give ~600 MAC/sample, about 0.06 mW per channel (round 2).
- **Hall-class convolution reverb, 8 s = 384,000 taps at 48 kHz.** About 700 MAC/sample (non-uniform cost grows with log N), about 34 MMAC/s, about 0.07 mW per channel.
- Partition storage: about 3 MB per 8 s stereo IR at FP16 spectra, streamed from ZAM (DDR on Core i500).

**Precision.** FP32 accumulate with FP16 stored spectra. The convolution noise floor sits about 140 dB below full scale, so it stays under the 130 dB analog headline (estimate; FP16 spectra with FP32 accumulation is the bound).

**Zero added delay.** A 64-tap head FIR covers the first 1.33 ms, matching the short-block mode. The 128-tap head stays the default (2.67 ms blocks).

## 3. K14. Native DSD and bit-perfect 384 kHz through S-Master Drive

**What.**
- DSD (DSD64 to DSD512) plays natively: the 1-bit stream is noise-shaped straight into the PWM output stage (K10), with no PCM conversion.
- PCM up to 384 kHz / 32-bit gets a bit-perfect path: the mixer and Hallraum are bypassed when the user picks "direct", and HWTD gates them.

**V1 check.**
- V1 already covers "PCM sample rates 44.1kHz – 384kHz · up to 32-bit" and "Audiophile Playback … vinyl simulation, and studio-mastered audio".
- V1's codec list has no DSD, and V1 has no stated bypass.
- Purpose check: improves the audiophile path. No shift.

**Precedent.**
- Sony Walkman with S-Master HX plays DSD natively (Sony lineage).
- ESS and AKM DACs take DSD512.

**Cost.** A DSD input mode in the K10 modulator, plus a bypass switch. Estimate under 0.05 mm².

**Must come true.** K10 (full-digital output stage) is kept.

## 4. K15. Hardware asynchronous sample-rate converter, ≥150 dB

**What.**
- Every stream Klangkerne mixes is converted to the mix rate by a fixed-function asynchronous SRC: different file rates, Bluetooth and USB clocks, and Wi-Fi headsets on K12's audio clock.
- The same unit applies SoRT's Doppler. Sonoral: "Doppler is its time derivative mapped to a resample ratio", and the resampling itself happens downstream on Klangkerne.
- Target THD+N ≤ −150 dB, so the SRC never limits the 130 dB headline.

**V1 check.**
- V1 states Doppler as a resample ratio and the I/O tile's "Jitter-protected" audio streams.
- V1 does not say where resampling happens or at what quality.
- Purpose check: detail of the mixer. No shift.

**Precedent.**
- TI SRC4392 (about −140 dB THD+N class), AKM and Analog Devices hardware ASRCs.
- Polyphase sinc ASRC is standard.

**Cost.**
- A polyphase filter of about 64 taps × 2 channels at 48 kHz is about 6 MMAC/s per stereo stream.
- For 64 streams, about 0.4 GMAC/s, about 0.8 mW at 2 pJ/MAC.
- Estimate 0.1–0.2 mm².

**Must come true.** The ratio tracker holds rate lock across Doppler sweeps without audible modulation.

## 5. Remaining open items: status

| Item | Status |
|---|---|
| Q1 bond naming | Francis's report (coordinator) |
| Q2 SoRT boundary | Resolved with SoRT V2: IR handoff, changed-partition flag, Room Fit ownership; K8 traces only when no title holds SoRT |
| Q3 GNA location | Answered from V1 (14A-E; own tile everywhere except the GNA page's integration line). Recommendation unchanged: own tile with K5's direct path |
| Q4 Tiefton wording | Recommendation: the page's modal-correction definition. Wording only, Francis's report |
| Q5 Smart Sound / HDA rows | Recommendation: compatibility interfaces Klangkerne presents to the OS. Francis's report |
| Q6 Sonica vs Sound API | Francis's report (naming) |
| Q7 micro-steps on 14A-E | Francis's report (coordinator) |
| Q8 analog route | Now K10 + round 3: 130 dB headline, 125/120 dB fallbacks; device voltage and deep-trench isolation to Francis's report |
| Q9 core count | 8 Klang Cores on every SKU; coordinator OK; Proposed |
| Q10 node for the DSP | No change (14A-E) |
| Q11 latency numbers | 6.5 ms kept as V1 (waterfall sum); 3.7 ms only in the opt-in short-block mode |
| Q12 mic-mute switch | Held under the zero-cost security rule |
| Power | Joint table with SoRT through the coordinator; drive power stated separately from 412 mW |

## 6. Power roll-up, Klangkerne side (Core 500, round 3, estimates)

| State | Digital | Analog | Total |
|---|---|---|---|
| Idle | ≤1.8 mW (V1, tile) | gated | ≤1.8 mW |
| Raw playback | ~24 mW | ~7 mW (normal listening) | **≈31 mW, matching V1** |
| Full ray-traced, 64 sources | ~35–50 mW (convolution and HRTF now ~1.8) | ~7 mW normal; ~280 mW at the 200 mW headphone peak | 42–57 mW plus drive |

**Family correction (round 17, Dec 18):** long-IR partitions stream from ZAM (Core 500, Ultra, Xeon), LPDDR6X (Atom) or DDR6/Kache (Core i500). See round-17.md F11.
