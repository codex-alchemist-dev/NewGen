# Klangkerne V2 round 4: the 140 dB moonshot rung and the headphone side

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: **Proposed, awaiting Francis.** Figures are this thread's estimates for the coordinator's check. Both topics add detail to V1's Hallraum ("renders that field faithfully to whatever transducer is actually on your head") and to the analog output V1 claims. The point of the tile is unchanged.

## 1. 140 dB: the moonshot rung

Full scale stays 2.53 V rms (200 mW into 32 Ω). A 140 dB range puts the noise floor at **0.253 µV**.

| Term | Round 3 (µV) | 140 dB rung (µV) | What would have to come true |
|---|---|---|---|
| Output stage | 0.3 | **0.10** | Sixteen interleaved loops per channel instead of four. Uncorrelated noise falls by √4 again, the same principle ESS uses to go from 132 dB (8-channel mode) to 140 dB (mono mode) on the ES9039PRO by paralleling channels. Feedback resistors drop to about 100 Ω (about 0.18 µV each before averaging). |
| Digital coupling | 0.2 | **0.10** | "Quiet playback": the Klang Cores run the audio pipeline in bursts a few blocks ahead into a FIFO, and HWTD clock-stops them between bursts. The output stage reads from the FIFO, and bursts are timed into PWM dead zones. Digital activity then sits outside most of each output period. A local backside isolation trench under the analog island (an SOI-like island using 14A-E backside processing) is also needed. |
| Supply and reference | 0.2 | **0.10** | Four paralleled bandgap references averaged (noise falls by √4), behind cascaded LDOs with an RC filter of several hundred nF of Omni MIM. Reference noise must reach a few nV in band. |
| Jitter | 0.05 | **0.03** | ≤30 fs rms. Needs an on-package crystal or MEMS reference plus a jitter-cleaner PLL. Best shipping clock cleaners are about 40–50 fs, so 30 fs is beyond current parts. |
| Headphone load's own thermal noise | — | 0.10 (fixed) | A 32 Ω load makes √(4kTRB) ≈ 0.10 µV over 20 kHz at 300 K. It cannot be designed away, and it is listed so the budget stays honest. |
| **Root sum of squares** | 0.42 µV ≈ 135.6 dB | **≈0.20 µV ≈ 142 dB** at the drive point. The load term caps the delivered figure at about 141–142 dB. | |

**Cost over round 3 (estimates).**

| Lever | Area | Power while playing |
|---|---|---|
| Sixteen loops per channel | +0.6–0.9 mm² | +3–5 mW |
| Backside isolation trench | ~0 | 0 (process step) |
| Paralleled references | +0.05 mm² | 0 |
| Burst playback | 0 | 0 (it can save power: cores sleep longer between bursts) |
| Extra MIM | +0.1 mm² | 0 |

- **Totals vs V1:** about **+1.4–2.2 mm²** on the 18 mm² die, about +6–9 mW while playing.

**Must come true (moonshot list).**
1. Output devices for the ~4.2 V bridge on 14A-E (already in Francis's report).
2. A backside isolation trench on 14A-E (Francis's report; no node change proposed).
3. A 30 fs clock, which is beyond shipping clock-cleaner parts.
4. Sixteen-loop interleaving keeps the loops' noise uncorrelated. Shared supply or reference noise does not average down, so items 2 and 3 must hold first.
5. Burst playback adds latency equal to the FIFO depth. It is allowed only in the bit-perfect or direct path (K14), never in the raw or ray-traced path, so V1's 2.9 ms and 6.5 ms are untouched.

**Stated ladder (proposed).**

| Rung | Status |
|---|---|
| **140 dB** | Moonshot: 30 fs and the isolation trench |
| **130 dB** | Headline: round 3, coordinator-checked |
| **125 dB** | Round 2 levers |
| **120 dB** | Fallback |

## 2. Headphone side: sensing and impedance-adaptive drive

**V1 baseline.**
- "Headphone drive 200mW @ 32Ω"
- "Output impedance <100Ω line-level analog"
- Hallraum tiers:
  - first-party signed profiles
  - "Third-party known — USB/BT-identified, community-measured"
  - "Unknown — Generic fallback"
- Wired analog headphones have no identification path in V1.

### H1. Load sensing at plug-in and live

- **At plug-in.** A −60 dBFS chirp of about 50 ms measures |Z(f)| and phase from 20 Hz to 20 kHz through current and voltage sense on each output leg. This is the same I/V sense as K6 Speaker Guard, now on the headphone outputs.
- **While playing.** Z(f) is tracked continuously from the programme signal itself, with no test tones.
- **What it detects:**
  - Load range from 8 Ω IEMs to 600 Ω studio headphones.
  - Balanced vs single-ended wiring.
  - Shorts, open circuits and DC faults, for protection.
  - Impedance curve shape: dynamic-driver resonance peak, multi-driver IEM crossover swings, planar's flat curve.
- **Cost.** Sense ADCs about 0.3 mW while active, about 0.05 mm². The chirp is not audible above about 25 dB SPL on typical headphones.

### H2. Impedance fingerprint for wired headphones

- The measured Z(f) curve is matched against a community-measured library, so wired third-party headphones reach V1's "Third-party known" tier and get a Harman-target fit.
- Today only USB and Bluetooth devices get that tier.
- Unmatched curves still get load-aware drive (H3, H4).
- Purpose check: extends an existing V1 Hallraum tier to the analog jack. Detail, not a shift.

### H3. Impedance-adaptive drive

The class-G rail, the gain range and the current limit are set from the sensed load. Maximum output on the balanced bridge (≈2.97 V rms ceiling):

| Load | Mode | Ceiling | Power at ceiling | Noise floor at the jack (target) |
|---|---|---|---|---|
| 600 Ω studio | High | 2.97 V rms | ≈15 mW | ≈0.42 µV → **137 dB** |
| 300 Ω | High | 2.97 V rms | ≈29 mW | ≈0.42 µV → **137 dB** |
| 32 Ω (V1 spec point) | Mid | 2.53 V rms | 200 mW (current limit) | ≈0.42 µV → **135.6 dB** |
| 16 Ω planar or IEM | Low | 1.0 V rms | ≈63 mW (current limit) | ≈0.15 µV → 136 dB |
| Sensitive IEM (≥110 dB/mW) | IEM | 0.1 V rms | ≈0.6 mW at 16 Ω | **≈0.03 µV** |

- **Low and IEM modes** shrink the PWM swing and use a lower rail step. Output-stage noise then scales down with the full scale.
- **Inaudible hiss in IEM mode:** 0.03 µV into 16 Ω is about 6×10⁻¹⁷ W, which a 110 dB/mW IEM turns into roughly −32 dB SPL, far below the threshold of hearing.
- **Loudness stays the same across mode changes.** Switching happens only at plug-in or in silence.

### H4. Output impedance: near zero, or a chosen value

- **Default: below 0.1 Ω across the band.** Closed-loop feedback is taken after the output filter. That gives a damping factor of about 320 at 32 Ω and about 80 at 8 Ω, so multi-driver IEM crossovers are not coloured.
- **"Virtual source impedance."** The loop can also present a chosen output impedance (for example 10 Ω or 120 Ω) for headphones voiced on such sources, and the fingerprint (H2) can pick it.
- **Precedent:** amplifier impedance switches and IEM adapters (iFi IEMatch, FiiO output-impedance settings).
- **V1 check:** V1's "<100Ω" stays as the line-level figure. The headphone output gets its own number.

### H5. Load-aware Hallraum correction

- Hallraum's FIR inversion includes the measured electrical interaction between the source and that headphone's impedance curve. It is applied only when the virtual source impedance is not near zero.
- Purpose check: more detail in V1's "transducer inversion". No shift.

### Precedent for H1–H5

- Smart-amp I/V sensing (TI TAS2764).
- Impedance-measuring headphone amplifiers in some portable players and measurement rigs.
- Class-G headphone drivers that switch rails by signal level (Cirrus, TI).
- ESS paralleled-channel noise reduction (datasheet).

### Cost, H1–H5 together

| | Estimate |
|---|---|
| Area | +0.1–0.15 mm² |
| Power while sensing | +0.3 mW |
| Power at idle | 0 (gated) |

### Must come true

- Current sense on the output bridge stays accurate across the 8–600 Ω range.
- The fingerprint library exists. Hallraum's community-measured tier already assumes one.

## 3. Roll-up after round 4 (on top of V1's 18 mm²)

| Rung | Area | Power while playing |
|---|---|---|
| 130 dB headline (round 3) | +0.6–1.1 mm² | +2.5–3.5 mW |
| 130 dB headline + headphone side | +0.7–1.25 mm² | +2.8–3.8 mW |
| 140 dB moonshot + headphone side | +1.5–2.35 mm² | +6.3–9.3 mW |

Idle stays V1's 1.8 mW in every case.

## 4. Review fixes (coordinator challenges on round 3; this section supersedes the cost figures in §1 and round 3 §1 where they differ)

### 4a. Basis of every DR figure
- All figures in rounds 2–4 are **unweighted, 20 Hz–20 kHz**, at the full-scale load of **2.53 V rms into 32 Ω** (200 mW). The budgets use √(20 kHz) bandwidth and no weighting.
- A-weighting adds about +2 dB, so the headline reads **"≥130 dB unweighted (≈132 dB A-weighted), 20 Hz–20 kHz, 2.53 V rms into 32 Ω"**.
- V1's own figure ">125 dB A-weighted" is A-weighted. Compare like with like: V1 125 dB(A) ≈ 123 dB unweighted.

### 4b. Feedback power: the round-3 figure was wrong
- A resistive feedback network dissipates V²/R. At 2.53 V rms and 250 Ω that is about **25 mW per loop**, about 100 mW for four loops. At the ~60–100 Ω a resistive 140 dB rung needs, it is several hundred mW.
- The round-3 cost line "+2.5–3.5 mW" did not include this. The trade is fixed by physics: P_fb × e_n² = V_FS² × 4kTB. Paralleling loops does not escape it.
- **Fix: reactive (capacitive) feedback divider.**
  - The loop senses the output through a capacitor divider, using Omni MIM.
  - The capacitors store and return energy instead of dissipating it, and they add no thermal noise.
  - A very-high-value DC servo (a pseudo-resistor, noise shaped below 20 Hz) sets the operating point.
  - Precedent: capacitively-coupled chopper instrumentation amplifiers (JSSC-class designs for biopotential and sensors).
  - Reactance is about 8 kΩ at 20 kHz for 1 nF, a negligible load after the output filter. Area ≈0.03–0.05 mm² of MIM.
- **Resistive 250 Ω feedback is kept only on the Low and IEM paths.** There the swing is ≤1 V rms, so it costs at most 4 mW, and ≈0.04 mW in IEM mode.
- **Real remaining cost: the loop front-end's own noise.**
  - The divider attenuates by a ratio R; R = 3 keeps the front-end input below 1.2 V peak on 1.8 V devices.
  - Output-referred noise is the front-end noise × R. A CMOS differential pair at gm/Id ≈ 20 needs gm ≈ 2.2×10⁻²⁰ / e_n².

| Target (output-stage term) | Front-end e_n needed | Bias power per channel | Stereo |
|---|---|---|---|
| 130 dB headline: 0.3 µV → 2.1 nV/√Hz at output, 0.71 nV/√Hz at input | 0.71 nV/√Hz | ≈7.9 mW | **≈16 mW** |
| 140 dB moonshot at 2.53 V full scale: 0.1 µV | 0.24 nV/√Hz | ≈71 mW | **≈142 mW** (not viable as a fixed cost) |

### 4c. Bias that follows the analog volume
- V1 has "Hardware Attenuation Control … 0.1 dB granularity — no digital attenuation distortion". The volume step therefore sets the analog full scale.
- The front-end bias follows full scale squared. The divider ratio ladder follows the volume and the sensed load (H1), so noise stays a fixed fraction of the current full scale, and **DR holds at every volume step**.

| Analog volume | 130 dB bias (stereo) | 140 dB bias (stereo) |
|---|---|---|
| 0 dB (200 mW into 32 Ω) | ≈16 mW | ≈142 mW |
| −10 dB | ≈1.6 mW | ≈14 mW |
| −20 dB (typical listening, ~2 mW) | ≈0.16 mW | ≈1.4 mW |

- **This keeps V1's "31 mW raw mode" intact at normal listening.**
- **Restated 140 dB rung: 140 dB at every volume step from −10 dB down; 130 dB at full volume.** The 140 dB bias above −10 dB volume is enabled by HWTD only when the user selects a studio setting and HWTD's power and thermal telemetry allows it. That is an HWTD decision.

### 4d. Correlated and uncorrelated noise, split
**Uncorrelated between loops, so averaging by √N applies:**
- each loop's front-end thermal noise and chopper residue
- per-loop modulator quantisation

**Correlated, shared by every loop, so averaging does not apply:**
- supply ripple through PSRR
- the reference
- clock jitter
- substrate coupling

Rounds 3 and 4 already carry these terms outside the averaging. Round-4 §1's "four paralleled references averaged" is valid only because the four references are independent of each other.

**Per-channel auto-zeroed discrete-time reference (adopted into the 140 dB rung).**
- Each channel samples its reference onto a capacitor, auto-zeroing out offset and 1/f noise, and holds it between samples.
- Residual noise is kT/C. With C = 1 nF and an oversampling ratio of about 150 at the loop rate, in-band noise is about 0.16 µV before the multiplicative reduction described below (estimate).
- Left and right references are uncorrelated, so reference noise cannot pull the stereo image.

**Reference and supply noise are mostly multiplicative.**
- In a bridged PWM stage, output ≈ duty × rail. At the −60 dBFS tone used to measure DR, rail and reference noise is scaled down with the signal, and at idle the two half-bridges cancel it.
- To first order, these terms limit THD+N near full scale, not DR.
- So the 0.10 µV supply/reference allocation in §1 is conservative for DR; it matters for the THD+N target.

### 4e. Corrected roll-up (supersedes §3)

| Rung | Area over V1 | Power at typical listening (−20 dB) | Power at full volume |
|---|---|---|---|
| 130 dB headline + headphone side | +0.7–1.25 mm² | +≈0.5 mW | +≈18 mW plus drive (≈280 mW drawn for 200 mW) |
| 140 dB moonshot (from −10 dB down) + headphone side | +1.5–2.35 mm² | +≈2 mW | 130 dB at full volume (+≈18 mW), or +≈145 mW for 140 dB under HWTD in the studio setting |

Idle stays V1's 1.8 mW.
