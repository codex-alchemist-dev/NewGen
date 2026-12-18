# Klangkerne V2 round 5: THD+N and left–right crosstalk

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: **Proposed, awaiting Francis.** All figures are this thread's estimates for the coordinator's check.

Basis (as in round 4 §4a): unweighted, 20 Hz–20 kHz, full scale 2.53 V rms into 32 Ω (200 mW), unless a row says otherwise.

V1 baseline:
- "Total harmonic distortion <0.005% THD+N @ 1kHz, −3dBFS" (−86 dB)
- No crosstalk figure.

Purpose check: both topics add detail to V1's analog output specs. No shift.

## 1. THD+N

### Where each error lands at full scale

| Source | Open-loop level | After the loop / fix (1 kHz) | After the loop / fix (20 kHz) |
|---|---|---|---|
| Dead-time and switching distortion in the bridge | ≈ −50 dB (classic class-D); ≈ −60 dB with the 3-level, 4-phase interleaved bridge (round 3) | −60 dB − 90 dB loop gain ≈ **−150 dB** | −60 dB − 50 dB ≈ **−110 dB** |
| Output-filter inductor non-linearity | ≈ −70 dB | Inside the loop, because feedback is taken after the filter (round 4 H4): ≈ **−160 dB** | ≈ **−120 dB** |
| Rail noise (multiplicative: output ≈ duty × rail) | Rail noise after cascaded LDOs ≈ 2 µV on 2.1 V ≈ −120 dB | Loop rejects it as well: ≈ **−170 dB** | ≈ **−170 dB** |
| Reference noise (multiplicative, not rejected by the loop) | Auto-zeroed reference: 0.16 µV on about 1.2 V ≈ **−137 dB** | −137 dB | −137 dB |
| Capacitive feedback divider (MIM voltage coefficient) | Single-ended ≈ −100 dB | Differential matched capacitor pairs cancel even-order terms; residual ≈ **−130 dB** | ≈ **−130 dB** |
| Noise floor (round 3, 0.42 µV) | — | **−135.6 dB** | −135.6 dB |
| Modulator and digital path | Seventh-order noise shaping, 32-bit path | ≈ −160 dB | ≈ −160 dB |

**Loop gain assumed.** The fourth-order loop's unity-gain frequency is about 0.5–1 MHz. That is possible because 4-phase interleaving at a 1.5 MHz carrier puts the effective ripple at 6 MHz. The resulting loop gain is about 90 dB at 1 kHz and about 50 dB at 20 kHz.

### Sums (root sum of squares of the rows)
- **1 kHz:** about −128 dB. The divider residual and the reference dominate, with the noise floor close behind.
- **20 kHz:** about −110 dB. Bridge distortion dominates there, because loop gain falls with frequency.

### Proposed figures

| Condition | Figure |
|---|---|
| 1 kHz, full scale (200 mW / 32 Ω) | **≤ −120 dB (0.0001%)**, with a design point near −128 dB |
| 1 kHz, −3 dBFS (V1's own condition) | **≤ −120 dB**, against V1's < −86 dB |
| 20 kHz, full scale | ≤ −105 dB |
| IEM and Low modes | ≤ −120 dB at 1 kHz. The smaller swing lowers the divider and dead-time terms. |
| Moonshot | −130 dB at 1 kHz. Needs 100 dB of loop gain at 1 kHz and a reference at ≤ 0.05 µV (four auto-zeroed references per channel). |

**Precedent.**
- Purifi Eigentakt class-D modules: about −115 to −120 dB THD+N with high-order loops.
- ESS ES9039PRO: −120 dB (8-channel mode) and −122 dB (mono mode) THD+N (datasheet).
- −120 dB from an integrated amplifier would match the best discrete parts.

**Cost.**
- A higher-order loop and differential capacitor pairs: about +0.05 mm².
- Power is already inside the round-4 front-end figures.

**Must come true.**
- A fourth-order loop stays stable across 8–600 Ω loads. The H1 load sensing picks the loop compensation.
- MIM capacitor pairs match to about 0.1%.

## 2. Left–right crosstalk

### Sources and fixes

1. **Shared ground return on single-ended (3.5 mm TRS) outputs.** This is the largest term.
   - Right-channel current flows through the common return, so the left channel sees crosstalk of about R_common ÷ R_load.
   - 50 mΩ of board and jack return into 32 Ω gives 0.05 ÷ 32 ≈ **−56 dB**.
   - A headphone cable with a shared ground conductor adds 0.1–0.3 Ω more, which outside the chip gives −40 to −50 dB.
   - **Fix A, ground sense.** A separate sense line to the jack sleeve brings the on-board return inside the loop, so the board-and-jack part drops to the loop's rejection, about −110 dB. Precedent: ground-sense inputs on shipping headphone-amplifier ICs.
   - **Fix B, common-impedance cancellation (new).** H1's I/V sensing measures the shared return impedance live, beyond the jack and into the cable, by driving one channel and sensing the other. Crosstalk through a shared resistance is linear (v = I_other × R_common), so the loop adds the inverse to the other channel.
     - Measured to 1%, crosstalk drops by about 40 dB: **−56 dB → about −96 dB**. Cable-ground crosstalk also drops, to about −80 to −90 dB.
     - Cost: a few MACs per sample on a Klang Core (<0.05 mW).
2. **Balanced (4.4 mm) outputs.** No common return, so only the on-chip and package terms below remain.
3. **On-chip and package coupling.**
   - Per-channel analog islands, per-channel LDOs and the per-channel auto-zeroed references (round 4).
   - L and R PWM phases are staggered, so switching edges never line up.
   - Capacitive coupling rises 6 dB per octave, so allow −130 dB at 1 kHz and −110 dB at 20 kHz.
4. **Shared class-G charge pump.** One channel's current draw moves the shared rail, and the other channel sees that as multiplicative rail noise. The fixes are the per-channel LDOs plus the loop's rejection: ≤ −140 dB at 1 kHz.
5. **Intentional DSP crosstalk is excluded.** B&O's interaural crosstalk correction (V1) and K7's speaker crosstalk cancellation are deliberate processing. They are excluded from the electrical figure.

### Proposed figures

| Output | 1 kHz | 20 kHz |
|---|---|---|
| Balanced 4.4 mm | **≤ −130 dB** | ≤ −110 dB |
| Single-ended at the jack, Fix A + Fix B | ≤ −110 dB | ≤ −100 dB |
| Single-ended through a shared-ground cable, Fix B | about −80 to −90 dB (typical −40 to −56 dB without it) | — |

**Cost.**
- Per-channel island and LDO duplication: about +0.05 mm².
- One ground-sense ball.
- The cancellation runs on a Klang Core at under 0.05 mW.

**Must come true.**
- Return-impedance measurement through H1 is accurate to about 1% and stays stable as the cable flexes. It is tracked live.

## 3. Updated output-spec set (proposed, replaces nothing in V1 until Francis decides)

| Spec | V1 | V2 proposed |
|---|---|---|
| Dynamic range | 125 dB A-weighted | ≥130 dB unweighted (≈132 dB A-weighted) at every volume step; 140 dB moonshot from −10 dB volume down |
| THD+N, 1 kHz | <0.005% at −3 dBFS | ≤0.0001% (−120 dB) at full scale and at −3 dBFS |
| THD+N, 20 kHz | — | ≤ −105 dB |
| Crosstalk, balanced | — | ≤ −130 dB at 1 kHz |
| Crosstalk, single-ended at the jack | — | ≤ −110 dB at 1 kHz |
| Headphone output impedance | (line out <100 Ω) | <0.1 Ω, or a chosen virtual impedance |
| Headphone drive | 200 mW @ 32 Ω | 200 mW @ 32 Ω balanced; adaptive from 8 to 600 Ω |

## 4. K16. Late HOA sound-field rotation (cross-tile ask from Sonoral V2, "Acoustic Timewarp", PR 537)

**What.** Just before binaural render, Klangkerne rotates the higher-order Ambisonic (HOA) sound field to the newest head pose. The rotation is applied at the Klang Core micro-block rate (K3), not at SoRT's 2.67 ms block, so a head turn reaches the ear without waiting for a new trace.

**V1 check.**
- Sonoral's resolver "Ambisonic / HOA Encode … Emits scene-agnostic soundfield components for downstream mixers and the codec bridge". The HOA field therefore already arrives at Klangkerne.
- V1 gives no order and no late rotation.
- Purpose check: detail of the mixer and Hallraum path. No shift.

**Sizing at 7th order (N = 7).**

Channels: (N + 1)² = **64**.

**Rotation.** A rotation matrix in the spherical-harmonic domain is block-diagonal by order. MACs per sample = Σ(2l + 1)² for l = 0…7 = 1 + 9 + 25 + 49 + 81 + 121 + 169 + 225 = **680 MAC per sample**.
- At 48 kHz: **32.6 MMAC/s**, about **0.065 mW** at 2 pJ/MAC.
- Cross-fading old and new matrices across a micro-block, to avoid zipper noise, at most doubles it: about **0.13 mW**.
- Matrix build per pose update uses the Ivanic–Ruedenberg recursion: a few thousand operations. At a 1 kHz pose rate that is a few MFLOP/s, negligible.

**Binaural decode of the 64-channel field** (needed after rotation; the cost depends on the method):

| Method | Load | Power |
|---|---|---|
| Direct: 64 × 2 ears × 256-tap SH-domain HRTF filters | 32,768 MAC/sample ≈ 1.57 GMAC/s | ≈3.1 mW |
| Partitioned (K4): 64 forward FFTs + 128 spectral multiplies + 2 inverse FFTs per block | ≈2,300 MAC/sample ≈ 110 MMAC/s | **≈0.22 mW** |

This replaces per-source HRTF work for everything carried in the HOA bed. It does not add to it.

**Klangkerne total for K16:** about **0.3–0.35 mW** at 7th order. Area: none beyond the Klang Cores and K4 units already proposed.

**Latency, head pose to ear, Klangkerne side.**
- The rotation itself adds no algorithmic delay (a per-sample matrix multiply).
- The new pose takes effect at the next micro-block boundary: **0.33 ms** at 16 samples, 0.67 ms at 32.
- The K4 head FIR has no delay.
- Hallraum output: 1.9 ms in V1's default; 0.95 ms with the minimum-phase, short-block profile (round 2 §6).

| Budget item | Default Hallraum | Low-latency Hallraum |
|---|---|---|
| Pose sensing and transport (IMU at 1 kHz plus link; Sonoral or K12 to confirm) | ~1.0 ms | ~1.0 ms |
| Micro-block | 0.33 ms | 0.33 ms |
| Hallraum | 1.9 ms | 0.95 ms |
| **Total** | **≈3.2 ms** (misses 3.0 ms) | **≈2.3 ms** (meets 3.0 ms with ~0.7 ms margin) |

**So Acoustic Timewarp needs the Hallraum low-latency profile.** That profile is the minimum-phase 1,024-tap inversion the coordinator ruled on in round 2, running in short blocks.

**Boundary.**
- Direct sound and first-order reflections are forked per ear in SoRT's BDU (Woodworth ITD / ILD) and do not pass through the HOA field. Their late pose update is on the SoRT side (PR 537).
- Klangkerne rotates the HOA field: the diffuse field, higher-order reflections and any HOA content from apps.

**Precedent.**
- Head-tracked spatial audio that rotates the sound field (Apple and Sony headphone spatial audio).
- Ambisonic rotation by Ivanic–Ruedenberg recursion.
- 7th-order HOA in production tools (the IEM Plug-in Suite supports up to 7th order).

**Must come true.**
- Head pose reaches Klangkerne at about 1 kHz with ≤1 ms latency: from the headset over K12's direct Killer S1 path, or from the IPU for speakers (K7).
- The Hallraum low-latency profile is kept.
